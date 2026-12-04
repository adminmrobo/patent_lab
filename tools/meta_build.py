# -*- coding: utf-8 -*-
"""목차(index.html)·README·그림 명세서 생성"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(HERE,'..'); sys.path.insert(0,HERE)
from lab import CSS, PXFIX, AUTHOR, AUTHOR_SITE, AFFIL, SERIES, esc
P=[
 ('01_stock_article_robot','01','기사가 되는 공시, 버려지는 공시','주식 기사 생성 장치 및 방법','등록특허 10-2135712','출원 2017-12-29 · 등록 2020-07-14','특허권자 (주)엠로보 · 발명자 안상선(단독)','명성·이벤트·시장 파급력·테마 지수로 평가 지수를 만들어 중요한 공시만 기사로 쓰는 로봇 저널리즘.','평가 지수 · 순위 점수 · 변화율 · 기준선',
  '주판봇이 공시 서류 더미를 들고 "다 쓰자!"를 외치고, 초파리 연구원이 받침대 위에서 체(거름망)를 들어 중요한 종이만 골라내는 장면. 연구실 무대 위 작은 신문 인쇄기에서 기사 한 장이 나온다.'),
 ('02_crypto_robot_journalism','02','뉴스 반응으로 코인의 흔들림을 읽다','로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법','공개특허 10-2019-0134874','출원 2018-04-30 · 공개 2019-12-05','출원인 안상선 · 발명자 안상선 외 5명','봇이 뉴스·댓글·거래소 가격을 모아 단순 빈도 → N-gram 동시 출현 → 키워드 연결망으로 변동성 설명 지표를 만들고 기사를 자동 작성.','상대도수 · 조건부 확률 · 연결망 · 상관계수',
  '작은 수집 봇 드론들이 뉴스 카드와 말풍선(글자 없음)을 모아 오고, 주판봇이 흔들리는 동전 모양 그래프를 붙잡고 있으며, 초파리 연구원이 단어 연결망(점과 선)을 돋보기로 살피는 장면.'),
 ('03_blockchain_anomaly','03','블록체인 마을의 야간 경비원','블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법','등록특허 10-2555652','출원 2018-11-29 · 등록 2023-07-11','특허권자·발명자 안상선(단독)','노드별 생성량·생성 소요시간·사용량 패턴을 기록하고, 특이점에서 임계값을 넘으면 이상 징후로 보고 모든 노드에 보안 위험 메시지를 보낸다.','평균 · 표준편차 · 임계값 · 오경보와 놓침',
  '블록 모양 집들이 사슬로 이어진 밤 마을(배경은 흰 연구실 무대 위 미니어처 세트), 초파리 연구원이 손전등을 든 경비원 차림, 한 집에만 블록이 잔뜩 쌓여 빨갛게 빛나고 주판봇이 놀라 주판을 떨어뜨리는 장면.'),
 ('04_solar_heatwave','04','햇빛 발전소가 알려 주는 폭염','태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법','공개특허 10-2020-0064428','출원 2018-11-29 · 공개 2020-06-08','출원인 (주)엠로보 · 발명자 안상선 외 5명','태양광 발전량으로 폭염 강도를 계산하고 지역 특징·기상과 합쳐 Y = f(X1, X2, X3) 피해를 예측, 색깔 지도와 버튼형 챗봇으로 알린다.','0~100점 맞추기 · 가중 합 · 일차식 · 조건문',
  '연구실 무대 위 미니어처 도시 모형에 태양광 패널 지붕들이 반짝이고, 구역마다 초록·노랑·주황·빨강 타일이 깔려 있다. 주판봇이 커다란 온도계를, 초파리 연구원이 태양광 패널을 가리키며 대비되는 장면.'),
 ('05_image_recommend','05','"수출 급감"에 오르는 그래프는 안 돼요','이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램','공개특허 10-2022-0070170','출원 2021-05-10 · 공개 2022-05-30','출원인 (주)엠로보 · 발명자 6명(안상선 포함)','키워드와 긍정·부정 방향성 단어를 함께 뽑아 정보 행렬로 이미지 후보를 고르고, 유해 이미지를 거르고 크기를 맞추며, 사용자 선택으로 가중치를 높인다.','부호 있는 덧셈 · 교집합 · 비율 · 거듭제곱',
  '주판봇이 위로 오르는 화살표 그래프 액자를 내밀고, 초파리 연구원이 아래로 내려가는 화살표 액자를 들어 보이며, 둘 사이에 신문 한 장(글자 없음, 아래 화살표 기호만)이 놓인 장면. 옆에 액자들이 진열된 그림 선반.'),
]
def th(f):
    return '<img class="th" src="%s/cover/thumb_640.webp" width="640" height="360" loading="lazy" alt="">'%f if os.path.exists(os.path.join(ROOT,f,'cover','thumb_640.webp')) else '<span class="hexn">%s</span>'%f[:2]
PROD='<a class="pcard" href="06_virtual_product_robonewsroom/index.html" style="border:2px solid var(--amber)"><img class="th" src="06_virtual_product_robonewsroom/cover/thumb_640.webp" width="640" height="360" loading="lazy" alt=""><div><span class="chip a">가상 제품</span> <span class="chip">특허 5건 결합</span><h3>특허 다섯 건이 한 제품이 되면 — 로보 뉴스룸</h3><p class="t">가상 서비스 운영 화면 · 시스템 구성도 · 특허 대응표 · 머신러닝/딥러닝 설계도</p><p>다섯 특허를 모듈로 묶은 가상 데이터 뉴스 서비스를 움직이는 대시보드로 돌려 보고, 모델 자리마다 <b>딥러닝 설계도면 연구실 01</b>의 도면으로 이어 갑니다.</p><p class="note">원문 근거와 제품 설계 선택을 나눠 표시 · 실제 출시 제품 아님</p></div></a>'
cards=''.join('<a class="pcard" href="%s/index.html">%s<div><span class="chip %s">%s</span> <span class="chip">%s</span><h3>%s</h3><p class="t">%s</p><p>%s</p><p class="note">배우는 수학: %s · %s</p></div></a>'%(f,th(f),'g' if '등록' in k else 'i',k,d,h,t,s,m,w) for f,n,h,t,k,d,w,s,m,_ in P)
idx='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>특허 연구실 — 주판봇과 초파리의 특허 만담</title><meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta name="description" content="안상선 박사가 단독 또는 M-Robo 연구진 대표로 개발한 특허 5건을 주판봇과 초파리 연구원의 만담과 움직이는 대시보드로 쉽게 소개합니다.">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>%s
.pcard{display:flex;gap:16px;border:1px solid var(--rule);border-radius:14px;padding:16px 18px;margin:14px 0;text-decoration:none;color:var(--text);background:#fff}
.pcard:hover{border-color:var(--gfp);box-shadow:0 1px 6px rgba(22,33,43,.08)}.pcard h3{margin:8px 0 2px;font-size:21px}.pcard img.th{flex:0 0 220px;width:220px;height:124px;object-fit:cover;border-radius:10px;border:1px solid var(--rule)}@media(max-width:640px){.pcard{flex-direction:column}.pcard img.th{width:100%%;height:auto;flex-basis:auto}}.pcard .t{margin:0;color:var(--muted);font-size:14px}.pcard p{margin:6px 0}
.hexn{flex:0 0 auto;width:52px;height:58px;display:grid;place-items:center;background:var(--gfp);color:#fff;font-weight:700;font-size:18px;clip-path:polygon(50%% 0,100%% 25%%,100%% 75%%,50%% 100%%,0 75%%,0 25%%)}
</style>%s</head><body><div id="prog"></div><main>
<header class="hero"><div class="kicker">ahnboat 연구실 · 특허 연구실</div><h1>주판봇과 초파리의 특허 만담</h1>
<p class="sub">박사가 단독으로, 또는 M-Robo 연구진의 대표로 함께 개발한 특허 다섯 건을 쉽게 풀어 봅니다. 주판봇이 큰소리치면 초파리 연구원이 짚고, 하루·시아·모아가 묻고, 박사가 진행합니다. 방청석의 X1~X3도 함께해요.</p>
<div class="chips"><span class="chip g">등록 2건</span><span class="chip i">공개 3건</span><span class="chip a">움직이는 대시보드 25개 이상</span><span class="chip">코드·수식 몰라도 됨</span></div></header>
<div class="three"><h3>처음 오신 분께</h3><ol><li>무대마다 <b>만담 → 왜 필요했나 → 큰 그림(움직이는 블록도) → 단계별 실험 → 청구항 지도 → 대결</b> 순서입니다.</li>
<li>수식은 하루가 대신 묻고, 작은 숫자로 한 번 같이 풀어 봅니다.</li><li>공개특허는 출원 내용이 공개된 단계로, 권리가 생긴 것은 아닙니다. 현재 상태는 KIPRIS에서 확인하세요.</li></ol></div>
%s
<h2 style="margin-top:40px">특별 무대</h2>%s
<footer><p>글 · %s (<a href="%s">%s</a>) · %s</p><p class="note">숫자 예시는 설명용 모형이며 투자 권유·법률 의견이 아닙니다. 캐릭터 그림: 연구실 캐릭터 팩 lab4 1.4 · 동작 팩 fight 1.2.</p></footer>
</main><script>(function(){var p=document.getElementById('prog');function u(){var h=document.documentElement;p.style.width=(100*h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight))+'%%'}addEventListener('scroll',u,{passive:true});u()})();</script></body></html>'''%(CSS,PXFIX,cards,PROD,AUTHOR,AUTHOR_SITE,AUTHOR_SITE,AFFIL)
open(os.path.join(ROOT,'index.html'),'w',encoding='utf-8').write(idx)

rows='\n'.join('| %s | [%s](%s/index.html) | %s | %s | %s |'%(n,h,f,t,k,d) for f,n,h,t,k,d,w,s,m,_ in P)
readme='''# 특허 연구실 — 주판봇과 초파리의 특허 만담

박사(%s)가 단독으로, 또는 (주)M-Robo 연구진의 대표로 함께 개발한 특허 5건을 **연구실 해설 스킬(ai-lab-explainer-plain 1.6)** 로 쉽게 소개하는 저장소입니다.

- **형식:** 만담 — 주판봇(큰소리) × 초파리 연구원(짚기), 질문석 하루·시아·모아, 진행 박사, 방청객 X1·X2·X3
- **원리 설명:** 특허마다 움직이는 대시보드(블록도 흐름, 단계별 실험 4~6개, 대결)
- **모든 페이지:** 흰 배경, 외부 라이브러리 없음, 지식 색인(#kg)·온톨로지·서지 꾸러미(#export) 포함

| 번호 | 페이지 | 특허 이름 | 번호·상태 | 날짜 |
|---|---|---|---|---|
%s

특별 무대: [06 가상 제품 「로보 뉴스룸」](06_virtual_product_robonewsroom/index.html) — 특허 5건을 묶은 가상 서비스의 운영 대시보드와 설계도 3장(시스템 구성도·특허 대응표·머신러닝/딥러닝 설계도). 모델 자리마다 [딥러닝 설계도면 연구실 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/) 도면으로 연결됩니다.\n\n시작 페이지: [index.html](index.html)

## 폴더 구성

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## 고쳐 만들기

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## 알려 둘 것

- 공개특허 3건은 **공개 공보 기준**으로 설명했습니다. 등록 여부 등 현재 상태는 KIPRIS에서 확인하세요.
- 페이지 속 회사·코인·거래소·도시·기사 제목과 숫자는 원문에 적힌 통계(04번 [0046])를 빼고 모두 가상입니다. 투자 권유나 법률 의견이 아닙니다.
- 공보에 적힌 발명자 주소 등 개인 정보는 옮기지 않았습니다.
- 표지·대결 장면 그림은 `python3 tools/gen_images.py`(OpenAI GPT 이미지 API, `OPENAI_API_KEY` 필요)로 만들고, `python3 tools/build.py && python3 tools/meta_build.py`로 페이지에 반영합니다. 지시문은 폴더마다 `IMG_spec.md`에 있습니다.

글 · %s (%s) · %s
'''%(AUTHOR,rows,AUTHOR,AUTHOR_SITE,AFFIL)
open(os.path.join(ROOT,'README.md'),'w',encoding='utf-8').write(readme)

STYLE=('Style: high-resolution 16-bit RPG pixel art, drawn natively at 1600px width or more, with small and dense pixels so faces, hands and props stay detailed. '
 'Bright daytime laboratory stage on a clean white background, soft light. No text, no letters, no numbers, no logos anywhere in the image. '
 'Do not draw on a tiny grid and upscale; do not use large chunky square pixels.')
CAST=('Characters (match the attached reference sheets exactly): the Doctor (host, white lab coat, thin teal square glasses, short ponytail, stands at the left like an MC), '
 'Jupanbot (boxy beige robot with green screen face and an abacus, height about 0.72 of the Doctor), '
 'the Fruit Fly Researcher (tiny fruit fly in a white coat over a black vest, black gloves, red compound eyes, height about 0.41 of the Doctor, standing on a small wooden box), '
 'Haru (long pink hair with two buns and a navy streak, jeans), Sia and Moa (interns) sitting at a small question desk on the right, '
 'and three secret audience members X1, X2, X3 shown only as dark silhouettes in the front row.')
for f,n,h,t,k,d,w,s,m,scene in P:
    spec='''# 그림 명세서 — 특허 연구실 %s 「%s」

> 지침: 16비트 RPG 픽셀아트(고해상도, 세밀한 작은 픽셀), 흰 배경의 낮 연구실 무대, 그림 안에 글자 없음. 캐릭터는 캐릭터 팩 lab4 1.4 기준 그림을 참고 그림으로 함께 올립니다.

## 1. 필요한 그림

| 키 | 판 | 저장 이름 | 상태 |
|---|---|---|---|
| cover_%s | 표지 16:9 | `cover/cover_1600.webp` (1600×900, 220 KB 이하) | 새로 그림 |
| sc_%s_duel | 장면 3:2 | `cover/scene_duel_1200.webp` (1200×800, 180 KB 이하) | 새로 그림 |
| 캐릭터 표정·동작 | — | 페이지에 내장(캐릭터 팩 lab4 1.4, 동작 팩 fight 1.2) | 재사용 |

## 2. 표지 지시문 (영문, 그대로 붙여 넣기)

```
A wide 16:9 cover illustration for a comedy-duo ("manzai") science explainer about a patent: "%s".
Scene: %s
%s
%s
Composition: Jupanbot center-left and the Fruit Fly Researcher center-right facing each other mid-joke, the Doctor at the far left holding a microphone, the question desk with Haru, Sia and Moa at the right, silhouette audience X1-X3 at the bottom edge. A red stage curtain trim at the top.
```

## 3. 대결 장면 지시문

```
A 3:2 scene: Jupanbot and the Fruit Fly Researcher face off on the lab stage like a quiz show, each behind a small podium, the Doctor in the middle as the judge raising a flag, Haru holding a scoreboard with blank panels (no digits).
Topic hint for props only (no text): %s
%s
%s
```

## 4. 받은 뒤 처리

1. 표지는 LANCZOS로 1600×900 WebP(220 KB 이하), 장면은 1200×800 WebP(180 KB 이하)로 줄여 `cover/`에 넣습니다.
2. 페이지 `<header class="hero">`에 표지 `<figure class="cover">`를 넣고 `og:image`를 표지 주소로 답니다.
3. `image-rendering:pixelated`는 직접 쓰지 않습니다(페이지에 px-fix v1 보정 코드가 이미 있음).
'''%(n,h,n,n,t,scene,CAST,STYLE,m,CAST,STYLE)
    open(os.path.join(ROOT,f,'IMG_spec.md'),'w',encoding='utf-8').write(spec)
    rd='''# 특허 연구실 %s — %s

- **특허:** %s 「%s」
- **날짜:** %s
- **권리자·발명자:** %s
- **한 줄 요약:** %s
- **이 페이지에서 배우는 수학:** %s

[해설 페이지 열기](index.html) · [그림 명세서](IMG_spec.md) · [특허 연구실 목차](../index.html)

구성: 만담 무대 → 3줄 요약 → 등장인물 → 왜 필요했나 → 큰 그림(움직이는 블록도) → 단계별 실험 → 청구항 지도 → 대결 → 정리 → 지식 색인 → 온톨로지·서지 꾸러미

> 숫자 예시는 설명용 모형입니다. %s
'''%(n,h,k,t,d,w,s,m,'공개특허는 공개 공보 기준이며 현재 권리 상태는 KIPRIS에서 확인하세요.' if '공개' in k else '권리 범위 해석은 등록 공보와 전문가 의견을 따르세요.')
    open(os.path.join(ROOT,f,'README.md'),'w',encoding='utf-8').write(rd)
print('ok')
