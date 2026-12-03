# 그림 명세서 — 특허 연구실 02 「뉴스 반응으로 코인의 흔들림을 읽다」

> 지침: 16비트 RPG 픽셀아트(고해상도, 세밀한 작은 픽셀), 흰 배경의 낮 연구실 무대, 그림 안에 글자 없음. 캐릭터는 캐릭터 팩 lab4 1.4 기준 그림을 참고 그림으로 함께 올립니다.

## 1. 필요한 그림

| 키 | 판 | 저장 이름 | 상태 |
|---|---|---|---|
| cover_02 | 표지 16:9 | `cover/cover_1600.webp` (1600×900, 220 KB 이하) | 새로 그림 |
| sc_02_duel | 장면 3:2 | `cover/scene_duel_1200.webp` (1200×800, 180 KB 이하) | 새로 그림 |
| 캐릭터 표정·동작 | — | 페이지에 내장(캐릭터 팩 lab4 1.4, 동작 팩 fight 1.2) | 재사용 |

## 2. 표지 지시문 (영문, 그대로 붙여 넣기)

```
A wide 16:9 cover illustration for a comedy-duo ("manzai") science explainer about a patent: "로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법".
Scene: 작은 수집 봇 드론들이 뉴스 카드와 말풍선(글자 없음)을 모아 오고, 주판봇이 흔들리는 동전 모양 그래프를 붙잡고 있으며, 초파리 연구원이 단어 연결망(점과 선)을 돋보기로 살피는 장면.
Characters (match the attached reference sheets exactly): the Doctor (host, white lab coat, thin teal square glasses, short ponytail, stands at the left like an MC), Jupanbot (boxy beige robot with green screen face and an abacus, height about 0.72 of the Doctor), the Fruit Fly Researcher (tiny fruit fly in a white coat over a black vest, black gloves, red compound eyes, height about 0.41 of the Doctor, standing on a small wooden box), Haru (long pink hair with two buns and a navy streak, jeans), Sia and Moa (interns) sitting at a small question desk on the right, and three secret audience members X1, X2, X3 shown only as dark silhouettes in the front row.
Style: high-resolution 16-bit RPG pixel art, drawn natively at 1600px width or more, with small and dense pixels so faces, hands and props stay detailed. Bright daytime laboratory stage on a clean white background, soft light. No text, no letters, no numbers, no logos anywhere in the image. Do not draw on a tiny grid and upscale; do not use large chunky square pixels.
Composition: Jupanbot center-left and the Fruit Fly Researcher center-right facing each other mid-joke, the Doctor at the far left holding a microphone, the question desk with Haru, Sia and Moa at the right, silhouette audience X1-X3 at the bottom edge. A red stage curtain trim at the top.
```

## 3. 대결 장면 지시문

```
A 3:2 scene: Jupanbot and the Fruit Fly Researcher face off on the lab stage like a quiz show, each behind a small podium, the Doctor in the middle as the judge raising a flag, Haru holding a scoreboard with blank panels (no digits).
Topic hint for props only (no text): 상대도수 · 조건부 확률 · 연결망 · 상관계수
Characters (match the attached reference sheets exactly): the Doctor (host, white lab coat, thin teal square glasses, short ponytail, stands at the left like an MC), Jupanbot (boxy beige robot with green screen face and an abacus, height about 0.72 of the Doctor), the Fruit Fly Researcher (tiny fruit fly in a white coat over a black vest, black gloves, red compound eyes, height about 0.41 of the Doctor, standing on a small wooden box), Haru (long pink hair with two buns and a navy streak, jeans), Sia and Moa (interns) sitting at a small question desk on the right, and three secret audience members X1, X2, X3 shown only as dark silhouettes in the front row.
Style: high-resolution 16-bit RPG pixel art, drawn natively at 1600px width or more, with small and dense pixels so faces, hands and props stay detailed. Bright daytime laboratory stage on a clean white background, soft light. No text, no letters, no numbers, no logos anywhere in the image. Do not draw on a tiny grid and upscale; do not use large chunky square pixels.
```

## 4. 받은 뒤 처리

1. 표지는 LANCZOS로 1600×900 WebP(220 KB 이하), 장면은 1200×800 WebP(180 KB 이하)로 줄여 `cover/`에 넣습니다.
2. 페이지 `<header class="hero">`에 표지 `<figure class="cover">`를 넣고 `og:image`를 표지 주소로 답니다.
3. `image-rendering:pixelated`는 직접 쓰지 않습니다(페이지에 px-fix v1 보정 코드가 이미 있음).
