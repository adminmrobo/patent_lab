# -*- coding: utf-8 -*-
"""특허 연구실 표지·장면 그림을 OpenAI GPT 이미지 API로 만든다.

준비 (내 컴퓨터에서 한 번만)
    pip install openai pillow
    export OPENAI_API_KEY="sk-..."        # Windows PowerShell: $env:OPENAI_API_KEY="sk-..."

실행 (저장소 맨 위 폴더에서)
    python3 tools/gen_images.py                 # 5건 모두, 표지 + 대결 장면
    python3 tools/gen_images.py 03              # 한 건만
    python3 tools/gen_images.py 03 --only cover # 표지만
    python3 tools/gen_images.py --model gpt-image-2.5-flare --quality medium   # 빠르고 싸게
    python3 tools/build.py && python3 tools/meta_build.py                      # 받은 그림을 페이지에 반영

- 각 폴더 IMG_spec.md 의 2절(표지)·3절(대결 장면) 지시문을 그대로 쓴다.
- 캐릭터 일관성을 위해 tools/refs/cast_sheet.png(캐릭터 팩 lab4 1.4 기본 표정 9장)를 참고 그림으로 함께 보낸다.
- 원본 PNG 는 NN/cover/raw_*.png 로 남기고, 페이지용은 LANCZOS 로 줄여
  cover_1600.webp(1600x900, 220KB 이하), scene_duel_1200.webp(1200x800, 180KB 이하) 로 저장한다.
"""
import argparse, base64, io, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FOLDERS = ['01_stock_article_robot', '02_crypto_robot_journalism', '03_blockchain_anomaly', '04_solar_heatwave', '05_image_recommend']
REF = os.path.join(HERE, 'refs', 'cast_sheet.png')


def prompts(folder):
    s = open(os.path.join(ROOT, folder, 'IMG_spec.md'), encoding='utf-8').read()
    blocks = re.findall(r'```\n(.*?)```', s, re.S)
    return {'cover': blocks[0].strip(), 'duel': blocks[1].strip()}


def save_webp(png_bytes, out, size, limit_kb):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert('RGB')
    W, H = size
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    for q in (90, 85, 80, 75, 70, 65, 60, 55, 50):
        buf = io.BytesIO(); im.save(buf, 'WEBP', quality=q, method=6)
        if buf.tell() <= limit_kb * 1024:
            break
    open(out, 'wb').write(buf.getvalue())
    return buf.tell() // 1024, q


def make(client, args, folder, kind, prompt):
    outdir = os.path.join(ROOT, folder, 'cover'); os.makedirs(outdir, exist_ok=True)
    size = '1536x1024'
    extra = ('\nUse the attached reference sheet only for character designs (left to right: Doctor, Jupanbot, '
             'Fruit Fly Researcher, Haru, Sia, Moa, audience X1, X2, X3). Do not copy the sheet layout.')
    for attempt in range(3):
        try:
            if args.no_ref:
                res = client.images.generate(model=args.model, prompt=prompt, size=size, quality=args.quality, n=1)
            else:
                with open(REF, 'rb') as f:
                    res = client.images.edit(model=args.model, image=[f], prompt=prompt + extra, size=size, quality=args.quality, n=1)
            data = base64.b64decode(res.data[0].b64_json)
            break
        except Exception as e:  # 일시 오류는 다시 시도
            print('  ! %s (%d/3)' % (str(e)[:200], attempt + 1)); time.sleep(5 * (attempt + 1))
    else:
        return False
    open(os.path.join(outdir, 'raw_%s.png' % kind), 'wb').write(data)
    if kind == 'cover':
        kb, q = save_webp(data, os.path.join(outdir, 'cover_1600.webp'), (1600, 900), 220)
        save_webp(data, os.path.join(outdir, 'thumb_640.webp'), (640, 360), 60)
    else:
        kb, q = save_webp(data, os.path.join(outdir, 'scene_duel_1200.webp'), (1200, 800), 180)
    print('  ✓ %s/%s  %d KB (q=%d)' % (folder, kind, kb, q))
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('nums', nargs='*', help='01~05 (비우면 전부)')
    ap.add_argument('--only', choices=['cover', 'duel'])
    ap.add_argument('--model', default='gpt-image-2.5-sunburst', help='예: gpt-image-2.5-sunburst, gpt-image-2.5-flare, gpt-image-2')
    ap.add_argument('--quality', default='high', choices=['low', 'medium', 'high', 'auto'])
    ap.add_argument('--no-ref', action='store_true', help='참고 그림 없이 글 지시문만으로 생성')
    ap.add_argument('--force', action='store_true', help='이미 있는 그림도 다시 생성')
    args = ap.parse_args()
    if not os.environ.get('OPENAI_API_KEY'):
        sys.exit('OPENAI_API_KEY 환경 변수가 없습니다. 위 준비 단계를 먼저 하세요.')
    from openai import OpenAI
    client = OpenAI()
    todo = [f for f in FOLDERS if not args.nums or f[:2] in args.nums]
    for folder in todo:
        P = prompts(folder)
        for kind in ('cover', 'duel'):
            if args.only and args.only != kind:
                continue
            target = os.path.join(ROOT, folder, 'cover', 'cover_1600.webp' if kind == 'cover' else 'scene_duel_1200.webp')
            if os.path.exists(target) and not args.force:
                print('  - %s/%s 이미 있음 (--force 로 다시)' % (folder, kind)); continue
            print('→ %s / %s (%s)' % (folder, kind, args.model))
            make(client, args, folder, kind, P[kind])
    print('끝. 이제 python3 tools/build.py && python3 tools/meta_build.py 로 페이지에 반영하세요.')


if __name__ == '__main__':
    main()
