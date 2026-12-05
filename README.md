**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 특허 연구실 — 주판봇과 초파리의 특허 만담

박사(안상선)가 단독으로, 또는 (주)M-Robo 연구진의 대표로 함께 개발한 특허 5건을 **연구실 해설 스킬(ai-lab-explainer-plain 1.6)** 로 쉽게 소개하는 저장소입니다.

- **형식:** 만담 — 주판봇(큰소리) × 초파리 연구원(짚기), 질문석 하루·시아·모아, 진행 박사, 방청객 X1·X2·X3
- **원리 설명:** 특허마다 움직이는 대시보드(블록도 흐름, 단계별 실험 4~6개, 대결)
- **모든 페이지:** 흰 배경, 외부 라이브러리 없음, 지식 색인(#kg)·온톨로지·서지 꾸러미(#export) 포함

| 번호 | 페이지 | 특허 이름 | 번호·상태 | 날짜 |
|---|---|---|---|---|
| 01 | [기사가 되는 공시, 버려지는 공시](01_stock_article_robot/index.html) | 주식 기사 생성 장치 및 방법 | 등록특허 10-2135712 | 출원 2017-12-29 · 등록 2020-07-14 |
| 02 | [뉴스 반응으로 코인의 흔들림을 읽다](02_crypto_robot_journalism/index.html) | 로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법 | 등록특허 10-2618473 | 출원 2018-04-30 · 등록 2023-12-21 |
| 03 | [블록체인 마을의 야간 경비원](03_blockchain_anomaly/index.html) | 블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법 | 등록특허 10-2555652 | 출원 2018-11-29 · 등록 2023-07-11 |
| 04 | [햇빛 발전소가 알려 주는 폭염](04_solar_heatwave/index.html) | 태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법 | 등록특허 10-2486672 | 출원 2018-11-29 · 등록 2023-01-05 |
| 05 | ["수출 급감"에 오르는 그래프는 안 돼요](05_image_recommend/index.html) | 이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램 | 등록특허 10-2666665 | 출원 2021-05-10 · 등록 2024-05-13 |

특별 무대: [06 가상 제품 「로보 뉴스룸」](06_virtual_product_robonewsroom/index.html) — 특허 5건을 묶은 가상 서비스의 운영 대시보드와 설계도 3장(시스템 구성도·특허 대응표·머신러닝/딥러닝 설계도). 모델 자리마다 [딥러닝 설계도면 연구실 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/) 도면으로 연결됩니다.

시작 페이지: [index.html](index.html)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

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

- 다섯 건 모두 **등록특허**입니다. 본문 설명은 명세서를, 청구항 지도는 등록 청구항을 따랐습니다(02·04·05는 공개 공보 명세서와 등록 청구항을 함께 참고).
- 페이지 속 회사·코인·거래소·도시·기사 제목과 숫자는 원문에 적힌 통계(04번 [0046])를 빼고 모두 가상입니다. 투자 권유나 법률 의견이 아닙니다.
- 공보에 적힌 발명자 주소 등 개인 정보는 옮기지 않았습니다.
- 표지·대결 장면 그림은 `python3 tools/gen_images.py`(OpenAI GPT 이미지 API, `OPENAI_API_KEY` 필요)로 만들고, `python3 tools/build.py && python3 tools/meta_build.py`로 페이지에 반영합니다. 지시문은 폴더마다 `IMG_spec.md`에 있습니다.

글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표

---

<a id="en"></a>

# Patent Lab — AbaBot and the Fruit Fly's patent comedy show

This repository introduces, in plain terms using the **lab explainer skill (ai-lab-explainer-plain 1.6)**, 5 patents the Doctor (Ahn Sangsun) developed alone or together as representative of the M-Robo Inc. research team.

- **Format:** Comedy duo — AbaBot (the big talker) × Fruit Fly Researcher (the fact-checker), Haru, Sia and Moa in the question seats, hosted by the Doctor, with audience members X1, X2 and X3
- **How it works:** A live dashboard for each patent (block diagram flow, 4–6 step-by-step experiments, Showdown)
- **Every page:** White background, no external libraries, includes a Knowledge index (#kg) and Ontology & bibliography package (#export)

| No. | Page | Patent title | Number · status | Dates |
|---|---|---|---|---|
| 01 | [Disclosures that become articles, disclosures that get tossed](01_stock_article_robot/index.en.html) | Apparatus and method for generating stock articles | Registered patent 10-2135712 | Filed 2017-12-29 · registered 2020-07-14 |
| 02 | [Reading coin swings from news reactions](02_crypto_robot_journalism/index.en.html) | System and method for a cryptocurrency analysis news content service using robot journalism | Registered patent 10-2618473 | Filed 2018-04-30 · registered 2023-12-21 |
| 03 | [The night guard of Blockchain Village](03_blockchain_anomaly/index.en.html) | System and method for detecting anomalies by monitoring blockchain data | Registered patent 10-2555652 | Filed 2018-11-29 · registered 2023-07-11 |
| 04 | [Heat waves told by solar power plants](04_solar_heatwave/index.en.html) | System and method for predicting heat wave damage using solar data | Registered patent 10-2486672 | Filed 2018-11-29 · registered 2023-01-05 |
| 05 | [No rising graphs for "exports plunge"](05_image_recommend/index.en.html) | Image recommendation method, apparatus, computer-readable recording medium and computer program | Registered patent 10-2666665 | Filed 2021-05-10 · registered 2024-05-13 |

Special stage: [06 Fictional product “Robo Newsroom”](06_virtual_product_robonewsroom/index.en.html) — an operations dashboard and three blueprints (system diagram, patent mapping table, machine learning/deep learning blueprint) for a fictional service that bundles 5 patents. Each model slot links to a drawing in [Deep Learning Blueprint Lab 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/).

Start page: [index.html](index.en.html)

## Languages

This series is available in the Korean original and 6 translated editions.

- How to choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Automatic switching: the first time you open a Korean page, you're moved to the matching edition if your browser language is supported. If you open a translated edition's address, it opens as is.
- Add something like `?lang=en` to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Languages | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Folder structure

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## Rebuilding

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## Notes

- All five are **registered patents**. Explanations follow the specifications and claim maps follow the registered claims (for 02, 04 and 05, the published specification and the registered claims were read together).
- All companies, coins, exchanges, cities, headlines and numbers on these pages are fictional, except the statistics quoted in the original text (04 [0046]). This is not investment advice or a legal opinion.
- Personal information listed in the gazettes, such as inventors' addresses, has not been reproduced.
- Cover and Showdown scene images are generated with `python3 tools/gen_images.py` (OpenAI GPT image API, requires `OPENAI_API_KEY`) and applied to the pages with `python3 tools/build.py && python3 tools/meta_build.py`. The prompts are in `IMG_spec.md` in each folder.

Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.

---

<a id="zh"></a>

# 专利研究室 —— 算盘宝与果蝇的专利相声

本仓库用**研究室讲解技能（ai-lab-explainer-plain 1.6）**通俗介绍博士（Ahn Sangsun）单独开发、或作为 M-Robo 公司研究团队代表共同开发的5项专利。

- **形式：**相声 —— 算盘宝（夸口）× 果蝇研究员（挑刺），提问席 Haru·西娅·茉雅，主持 博士，观众 X1·X2·X3
- **原理讲解：**每项专利配动态仪表盘（框图流程、分步实验4~6个、对决）
- **所有页面：**白色背景，无外部库，包含知识索引（#kg）·本体·文献包（#export）

| 编号 | 页面 | 专利名称 | 编号·状态 | 日期 |
|---|---|---|---|---|
| 01 | [成为文章的公告，被丢弃的公告](01_stock_article_robot/index.zh.html) | 股票文章生成装置及方法 | 授权专利 10-2135712 | 申请 2017-12-29 · 授权 2020-07-14 |
| 02 | [用新闻反应读懂加密货币的波动](02_crypto_robot_journalism/index.zh.html) | 利用机器人新闻的加密货币分析新闻内容服务系统及其服务方法 | 授权专利 10-2618473 | 申请 2018-04-30 · 授权 2023-12-21 |
| 03 | [区块链村的夜间守卫](03_blockchain_anomaly/index.zh.html) | 通过监控区块链数据的异常征兆检测系统及方法 | 授权专利 10-2555652 | 申请 2018-11-29 · 授权 2023-07-11 |
| 04 | [太阳能电站告诉你的热浪](04_solar_heatwave/index.zh.html) | 利用太阳能数据的热浪受害预测系统及方法 | 授权专利 10-2486672 | 申请 2018-11-29 · 授权 2023-01-05 |
| 05 | [“出口骤减”可不能配上升的图表](05_image_recommend/index.zh.html) | 图像推荐方法、装置、计算机可读记录介质及计算机程序 | 授权专利 10-2666665 | 申请 2021-05-10 · 授权 2024-05-13 |

特别舞台：[06 虚拟产品「Robo新闻室」](06_virtual_product_robonewsroom/index.zh.html) —— 合并5项专利的虚拟服务的运营仪表盘与三张设计图（系统构成图·专利对应表·机器学习/深度学习设计图）。每个模型位置都连接到[深度学习设计图纸研究室 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/)的图纸。

起始页面：[index.html](index.zh.html)

## 语言

本系列可以阅读韩语原版和6个外语版。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会跳转到该语言版本。通过翻译版地址进入时则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件采用 `名称.语言代码.html` 的形式。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹结构

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## 重新生成

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## 须知

- 五项全部是**授权专利**。正文说明依据说明书，权利要求地图依据授权权利要求（02·04·05 同时参考了公开公报说明书和授权权利要求）。
- 页面中的公司、加密货币、交易所、城市、文章标题和数字，除原文所载统计（04号 [0046]）外均为虚拟。不构成投资建议或法律意见。
- 未转载公报中所载发明人地址等个人信息。
- 封面·对决场景图片用 `python3 tools/gen_images.py`（OpenAI GPT 图像 API，需要 `OPENAI_API_KEY`）生成，并用 `python3 tools/build.py && python3 tools/meta_build.py` 反映到页面上。指令文本在各文件夹的 `IMG_spec.md` 中。

文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo 公司 CEO

---

<a id="ja"></a>

# 特許研究室 — アバボットとショウジョウバエの特許漫才

博士（Ahn Sangsun）が単独で、または株式会社M-Robo研究陣の代表として共同で開発した特許5件を、**研究室解説スキル（ai-lab-explainer-plain 1.6）** でやさしく紹介するリポジトリです。

- **形式：** 漫才 — アバボット（大口をたたく）× ショウジョウバエ研究員（ツッコミ）、質問席にハル・シア・モア、司会は博士、観客にX1・X2・X3
- **原理の説明：** 特許ごとに動くダッシュボード（ブロック図の流れ、段階ごとの実験4〜6個、対決）
- **すべてのページ：** 白い背景、外部ライブラリなし、知識索引（#kg）・オントロジー・書誌パッケージ（#export）を含む

| 番号 | ページ | 特許の名称 | 番号・状態 | 日付 |
|---|---|---|---|---|
| 01 | [記事になる公示、捨てられる公示](01_stock_article_robot/index.ja.html) | 株式記事生成装置及び方法 | 登録特許 10-2135712 | 出願 2017-12-29 · 登録 2020-07-14 |
| 02 | [ニュースの反応でコインの揺れを読む](02_crypto_robot_journalism/index.ja.html) | ロボットジャーナリズムを用いた暗号通貨の分析ニュースコンテンツサービスシステム及びそのサービス方法 | 登録特許 10-2618473 | 出願 2018-04-30 · 登録 2023-12-21 |
| 03 | [ブロックチェーン村の夜間警備員](03_blockchain_anomaly/index.ja.html) | ブロックチェーンデータのモニタリングによる異常兆候検知システム及び方法 | 登録特許 10-2555652 | 出願 2018-11-29 · 登録 2023-07-11 |
| 04 | [太陽光発電所が知らせる猛暑](04_solar_heatwave/index.ja.html) | 太陽光データを用いた猛暑被害予測システム及び方法 | 登録特許 10-2486672 | 出願 2018-11-29 · 登録 2023-01-05 |
| 05 | [「輸出急減」に上がるグラフはダメです](05_image_recommend/index.ja.html) | 画像推薦方法、装置、コンピュータ読み取り可能な記録媒体及びコンピュータプログラム | 登録特許 10-2666665 | 出願 2021-05-10 · 登録 2024-05-13 |

特別ステージ：[06 架空の製品「ロボ・ニュースルーム」](06_virtual_product_robonewsroom/index.ja.html) — 特許5件をまとめた架空サービスの運用ダッシュボードと設計図3枚（システム構成図・特許対応表・機械学習/ディープラーニング設計図）。モデルの場所ごとに[ディープラーニング設計図面研究室01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/)の図面へつながります。

スタートページ：[index.html](index.ja.html)

## 言語

このシリーズは、韓国語の原本と6つの外国語版で読めます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めてアクセスしたとき、ブラウザの言語が対応言語であれば、その言語版へ移動します。翻訳版のアドレスからアクセスした場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐに開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐに見る |
|---|---|---|
| 한국어 | `index.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐに見る](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ構成

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## 作り直し方

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## お知らせ

- 5件すべて**登録特許**です。本文の説明は明細書に、請求項マップは登録請求項に従いました（02・04・05は公開公報の明細書と登録請求項をあわせて参照）。
- ページ内の会社・コイン・取引所・都市・記事タイトルと数字は、原文に記載された統計（04番 [0046]）を除き、すべて架空です。投資の勧誘や法的意見ではありません。
- 公報に記載された発明者の住所などの個人情報は転載していません。
- 表紙・対決場面の画像は `python3 tools/gen_images.py`（OpenAI GPT画像API、`OPENAI_API_KEY` が必要）で作成し、`python3 tools/build.py && python3 tools/meta_build.py` でページに反映します。指示文はフォルダごとの `IMG_spec.md` にあります。

文 · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · 株式会社M-Robo 代表

---

<a id="uz"></a>

# Patent laboratoriyasi — AbaBot va Meva pashshasining patent hajviy suhbati

Doktor (Ahn Sangsun) yakka oʻzi yoki M-Robo kompaniyasi tadqiqotchilari vakili sifatida birga ishlab chiqqan 5 ta patentni **laboratoriya tushuntirish skilli (ai-lab-explainer-plain 1.6)** yordamida oson tanishtiruvchi repozitoriy.

- **Shakl:** hajviy suhbat — AbaBot (baland gapiradi) × Meva pashshasi tadqiqotchisi (aniqlashtiradi), savol oʻrindigʻida Haru, Sia va Moa, boshlovchi — Doktor, tomoshabinlar X1·X2·X3
- **Tamoyilni tushuntirish:** har bir patent uchun harakatlanuvchi dashbord (blok-sxema oqimi, bosqichma-bosqich 4~6 ta tajriba, Bellashuv)
- **Barcha sahifalar:** oq fon, tashqi kutubxonalarsiz, Bilimlar indeksi (#kg) va Ontologiya va bibliografiya toʻplami (#export) bilan

| Raqam | Sahifa | Patent nomi | Raqam·holat | Sana |
|---|---|---|---|---|
| 01 | [Maqolaga aylanadigan eʼlon va tashlab yuboriladigan eʼlon](01_stock_article_robot/index.uz.html) | Aksiya maqolasi yaratish qurilmasi va usuli | Roʻyxatdan oʻtgan patent 10-2135712 | Ariza 2017-12-29 · roʻyxatdan oʻtgan 2020-07-14 |
| 02 | [Yangiliklarga munosabat orqali kripto tebranishini oʻqish](02_crypto_robot_journalism/index.uz.html) | Robot jurnalistikadan foydalangan holda kriptovalyuta tahliliy yangiliklar kontenti xizmati tizimi va uning xizmat koʻrsatish usuli | Roʻyxatdan oʻtgan patent 10-2618473 | Ariza 2018-04-30 · roʻyxatdan oʻtgan 2023-12-21 |
| 03 | [Blokcheyn mahallasining tungi qoʻriqchisi](03_blockchain_anomaly/index.uz.html) | Blokcheyn maʼlumotlarini monitoring qilish orqali anomaliya belgilarini aniqlash tizimi va usuli | Roʻyxatdan oʻtgan patent 10-2555652 | Ariza 2018-11-29 · roʻyxatdan oʻtgan 2023-07-11 |
| 04 | [Quyosh elektr stansiyasi xabar beradigan jazirama](04_solar_heatwave/index.uz.html) | Quyosh energiyasi maʼlumotlaridan foydalangan holda jazirama zararini bashorat qilish tizimi va usuli | Roʻyxatdan oʻtgan patent 10-2486672 | Ariza 2018-11-29 · roʻyxatdan oʻtgan 2023-01-05 |
| 05 | ["Eksport keskin kamaydi" sarlavhasiga koʻtarilayotgan grafik toʻgʻri kelmaydi](05_image_recommend/index.uz.html) | Rasm tavsiya qilish usuli, qurilmasi, kompyuter oʻqiy oladigan yozuv vositasi va kompyuter dasturi | Roʻyxatdan oʻtgan patent 10-2666665 | Ariza 2021-05-10 · roʻyxatdan oʻtgan 2024-05-13 |

Maxsus sahna: [06 «Robo Newsroom» virtual mahsuloti](06_virtual_product_robonewsroom/index.uz.html) — 5 ta patentni birlashtirgan virtual xizmatning boshqaruv dashbordi va 3 ta chizma (tizim tuzilishi chizmasi · patent moslik jadvali · mashinali oʻrganish/chuqur oʻrganish chizmasi). Har bir model oʻrni [Chuqur oʻrganish chizmalari laboratoriyasi 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/) chizmalariga bogʻlangan.

Boshlangʻich sahifa: [index.html](index.uz.html)

## Til

Bu turkumni koreyscha asl nusxada va 6 ta xorijiy til nashrida koʻrish mumkin.

- Tanlash usuli: ekranning eng yuqorisidagi menyudagi 🌐 til tanlash oynasidan yoki oʻng pastdagi 🌐 bannerdan tanlanadi. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi marta kirganda, agar brauzer tili qoʻllab-quvvatlanadigan tillardan biri boʻlsa, shu til nashriga oʻtkaziladi. Tarjima nashri manzili orqali kirilsa, oʻsha sahifa shundayligicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, sahifa darhol shu tilda ochiladi.
- Til nashri fayllari `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar tuzilishi

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## Qayta yaratish

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## Eslatmalar

- Beshtasi ham **roʻyxatga olingan patent**. Izoh tavsifnomaga, talablar xaritasi roʻyxatga olingan talablarga asoslangan (02, 04 va 05 uchun eʼlon byulletenidagi tavsifnoma va roʻyxatga olingan talablar birga koʻrib chiqilgan).
- Sahifalardagi kompaniyalar, koinlar, birjalar, shaharlar, maqola sarlavhalari va raqamlar asl matnda keltirilgan statistikadan (04 [0046]) tashqari hammasi virtual. Bu investitsiya tavsiyasi yoki yuridik xulosa emas.
- Byulletenda koʻrsatilgan ixtirochi manzili kabi shaxsiy maʼlumotlar koʻchirilmagan.
- Muqova va Bellashuv sahnalari rasmlari `python3 tools/gen_images.py` (OpenAI GPT image API, `OPENAI_API_KEY` kerak) bilan yaratiladi va `python3 tools/build.py && python3 tools/meta_build.py` bilan sahifalarga qoʻshiladi. Koʻrsatmalar har bir papkadagi `IMG_spec.md` faylida.

Matn · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari

---

<a id="ru"></a>

# Патентная лаборатория — патентный комедийный дуэт АбаБота и дрозофилы

Репозиторий, в котором с помощью **навыка лабораторных разборов (ai-lab-explainer-plain 1.6)** просто представлены 5 патентов, разработанных Доктором (Ahn Sangsun) самостоятельно или совместно в качестве руководителя исследовательской группы M-Robo.

- **Формат:** комедийный дуэт — АбаБот (громкие заявления) × Исследователь-дрозофила (поправки), места для вопросов — Хару, Сия, Моа, ведущий — Доктор, зрители — X1, X2, X3
- **Объяснение принципов:** живая панель для каждого патента (поток по блок-схеме, 4~6 пошаговых экспериментов, Поединок)
- **Все страницы:** белый фон, без внешних библиотек, есть Указатель знаний (#kg) и Пакет онтологии и библиографии (#export)

| № | Страница | Название патента | Номер · статус | Даты |
|---|---|---|---|---|
| 01 | [Раскрытия, которые становятся статьями, и раскрытия, которые отбрасываются](01_stock_article_robot/index.ru.html) | Устройство и способ генерации биржевых статей | Зарегистрированный патент 10-2135712 | Заявка 2017-12-29 · регистрация 2020-07-14 |
| 02 | [Читаем колебания монеты по реакции на новости](02_crypto_robot_journalism/index.ru.html) | Система сервиса аналитического новостного контента о криптовалютах с использованием робожурналистики и способ предоставления этого сервиса | Зарегистрированный патент 10-2618473 | Заявка 2018-04-30 · регистрация 2023-12-21 |
| 03 | [Ночной сторож блокчейн-деревни](03_blockchain_anomaly/index.ru.html) | Система и способ обнаружения признаков аномалий посредством мониторинга данных блокчейна | Зарегистрированный патент 10-2555652 | Заявка 2018-11-29 · регистрация 2023-07-11 |
| 04 | [Жара, о которой предупреждает солнечная электростанция](04_solar_heatwave/index.ru.html) | Система и способ прогнозирования ущерба от жары с использованием данных солнечной генерации | Зарегистрированный патент 10-2486672 | Заявка 2018-11-29 · регистрация 2023-01-05 |
| 05 | [К «резкому спаду экспорта» растущий график не подходит](05_image_recommend/index.ru.html) | Способ и устройство рекомендации изображений, машиночитаемый носитель записи и компьютерная программа | Зарегистрированный патент 10-2666665 | Заявка 2021-05-10 · регистрация 2024-05-13 |

Специальная сцена: [06 Вымышленный продукт «Робо Ньюсрум»](06_virtual_product_robonewsroom/index.ru.html) — панель управления вымышленного сервиса, объединяющего 5 патентов, и 3 чертежа (схема системы, таблица соответствия патентам, чертёж машинного/глубокого обучения). Каждое место для модели связано с чертежом [Лаборатории чертежей глубокого обучения 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/).

Стартовая страница: [index.html](index.ru.html)

## Языки

Эту серию можно читать в корейском оригинале и в 6 версиях на других языках.

- Как выбрать: в поле выбора языка 🌐 в верхнем меню или на баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереключение: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на этом языке. Если зайти по адресу переведённой версии, она открывается как есть.
- Если добавить в конец адреса, например, `?lang=en`, страница сразу откроется на этом языке.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура папок

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## Пересборка

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## Примечания

- Все пять — **зарегистрированные патенты**. Пояснения следуют описаниям, карты формулы — зарегистрированной формуле (для 02, 04 и 05 описание из публикации заявки сверено с зарегистрированной формулой).
- Компании, монеты, биржи, города, заголовки статей и числа на страницах вымышлены, кроме статистики, приведённой в тексте патента (04 [0046]). Это не инвестиционная рекомендация и не юридическое заключение.
- Личные данные из публикаций, например адреса изобретателей, не переносились.
- Картинки обложек и сцен Поединка создаются командой `python3 tools/gen_images.py` (OpenAI GPT image API, нужен `OPENAI_API_KEY`) и вносятся в страницы командой `python3 tools/build.py && python3 tools/meta_build.py`. Инструкции к картинкам лежат в каждой папке в `IMG_spec.md`.

Текст · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo

---

<a id="vi"></a>

# Phòng thí nghiệm sáng chế — Tấu hài sáng chế của AbaBot và Ruồi giấm

Kho lưu trữ giới thiệu dễ hiểu, bằng **kỹ năng giải thích phòng thí nghiệm (ai-lab-explainer-plain 1.6)**, 5 bằng sáng chế mà Tiến sĩ (Ahn Sangsun) phát triển một mình hoặc cùng phát triển với tư cách đại diện nhóm nghiên cứu M-Robo.

- **Hình thức:** tấu hài — AbaBot (nói to) × Nhà nghiên cứu Ruồi giấm (bắt bẻ), hàng ghế đặt câu hỏi Haru·Sia·Moa, dẫn chương trình Tiến sĩ, khán giả X1·X2·X3
- **Giải thích nguyên lý:** mỗi sáng chế có bảng điều khiển chuyển động (luồng sơ đồ khối, 4~6 thí nghiệm từng bước, Đối đầu)
- **Mọi trang:** nền trắng, không dùng thư viện ngoài, có Chỉ mục tri thức (#kg)·Gói bản thể học · thư mục (#export)

| Số | Trang | Tên sáng chế | Số·trạng thái | Ngày |
|---|---|---|---|---|
| 01 | [Công bố thành bài báo, công bố bị bỏ đi](01_stock_article_robot/index.vi.html) | Thiết bị và phương pháp tạo bài báo chứng khoán | Sáng chế đã đăng ký 10-2135712 | Nộp đơn 2017-12-29 · đăng ký 2020-07-14 |
| 02 | [Đọc độ dao động của coin qua phản ứng tin tức](02_crypto_robot_journalism/index.vi.html) | Hệ thống dịch vụ nội dung tin tức phân tích tiền mã hóa sử dụng báo chí robot và phương pháp dịch vụ đó | Sáng chế đã đăng ký 10-2618473 | Nộp đơn 2018-04-30 · đăng ký 2023-12-21 |
| 03 | [Người bảo vệ ca đêm của làng blockchain](03_blockchain_anomaly/index.vi.html) | Hệ thống và phương pháp phát hiện dấu hiệu bất thường thông qua giám sát dữ liệu blockchain | Sáng chế đã đăng ký 10-2555652 | Nộp đơn 2018-11-29 · đăng ký 2023-07-11 |
| 04 | [Nắng nóng được nhà máy điện mặt trời báo trước](04_solar_heatwave/index.vi.html) | Hệ thống và phương pháp dự báo thiệt hại do nắng nóng sử dụng dữ liệu điện mặt trời | Sáng chế đã đăng ký 10-2486672 | Nộp đơn 2018-11-29 · đăng ký 2023-01-05 |
| 05 | ["Xuất khẩu giảm mạnh" mà gắn biểu đồ đi lên là không được](05_image_recommend/index.vi.html) | Phương pháp, thiết bị đề xuất hình ảnh, phương tiện ghi đọc được bằng máy tính và chương trình máy tính | Sáng chế đã đăng ký 10-2666665 | Nộp đơn 2021-05-10 · đăng ký 2024-05-13 |

Sân khấu đặc biệt: [06 Sản phẩm giả định «Robo Newsroom»](06_virtual_product_robonewsroom/index.vi.html) — bảng điều khiển vận hành và 3 bản thiết kế (sơ đồ cấu trúc hệ thống·bảng đối chiếu sáng chế·bản thiết kế học máy/học sâu) của dịch vụ giả định gộp 5 bằng sáng chế. Mỗi vị trí mô hình đều liên kết tới bản vẽ của [Phòng thí nghiệm bản vẽ thiết kế học sâu 01](https://adminmrobo.github.io/deep_learning_model_design_lab_01/).

Trang bắt đầu: [index.html](index.vi.html)

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp chọn ngôn ngữ 🌐 trên menu đầu màn hình hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì trang chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở nguyên bản đó.
- Thêm `?lang=en` vào cuối địa chỉ thì mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/patent_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thư mục

```
NN_slug/index.html      해설 페이지(한 파일로 완결)
NN_slug/README.md       그 특허 요약
NN_slug/IMG_spec.md     표지·장면 그림 지시문(16비트 픽셀아트)
tools/                  페이지를 만드는 빌드 도구 (python3 tools/build.py)
```

## Tạo lại

```
python3 tools/build.py          # 다섯 페이지 모두
python3 tools/build.py 03       # 한 페이지만
python3 tools/meta_build.py     # 목차·README·그림 명세서
```

## Lưu ý

- Cả năm đều là **bằng sáng chế đã cấp**. Phần giải thích theo bản mô tả, bản đồ yêu cầu bảo hộ theo yêu cầu đã cấp bằng (với 02, 04 và 05, đã đối chiếu bản mô tả trong công báo công bố với yêu cầu đã cấp bằng).
- Tên công ty·coin·sàn giao dịch·thành phố·tiêu đề bài báo và số liệu trong trang đều là giả định, trừ số liệu thống kê ghi trong văn bản gốc (số 04 [0046]). Đây không phải lời khuyên đầu tư hay ý kiến pháp lý.
- Không đưa vào các thông tin cá nhân như địa chỉ nhà sáng chế ghi trong công báo.
- Ảnh bìa·cảnh Đối đầu được tạo bằng `python3 tools/gen_images.py` (OpenAI GPT image API, cần `OPENAI_API_KEY`), và đưa vào trang bằng `python3 tools/build.py && python3 tools/meta_build.py`. Câu lệnh mô tả ảnh nằm trong `IMG_spec.md` ở từng thư mục.

Bài viết · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
