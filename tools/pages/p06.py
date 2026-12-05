# -*- coding: utf-8 -*-
# 06 가상 제품 — 특허 5건을 하나로 묶은 「로보 뉴스룸」 (가상 서비스)
from lab import *

PG = '06_virtual_product_robonewsroom'
NUM = '06'
TITLE = '특허 다섯 건이 한 제품이 되면 — 가상 서비스 「로보 뉴스룸」 설계도'
DL = 'https://adminmrobo.github.io/deep_learning_model_design_lab_01/'

PAT = [
 ('01', '01_stock_article_robot', '주식 기사 생성', '등록 10-2135712', '#13733a'),
 ('02', '02_crypto_robot_journalism', '코인 분석 뉴스', '등록 10-2618473', '#1e55c8'),
 ('03', '03_blockchain_anomaly', '블록체인 경비원', '등록 10-2555652', '#c9302c'),
 ('04', '04_solar_heatwave', '폭염 알림', '등록 10-2486672', '#a35c00'),
 ('05', '05_image_recommend', '그림 추천', '등록 10-2666665', '#9b3fb5'),
]

hero = hero_html(NUM, '특허 다섯 건이 한 제품이 되면',
    '앞의 다섯 무대에서 본 특허를 하나로 묶은 <b>가상 서비스 「로보 뉴스룸」</b>입니다. 공시·코인·블록체인·태양광 데이터를 받아 기사와 알림을 만들고, 어울리는 그림을 붙이고, 장부를 지킵니다. 움직이는 운영 화면으로 돌려 보고, <b>어느 특허가 어느 부품이 되었는지</b> 설계도로 확인합니다.',
    [('a', '가상 제품 · 실제 출시 제품 아님'), ('g', '특허 5건 결합'), ('i', '딥러닝 설계도면 연구실과 연결'), ('', '설계: 특허 연구실')],
    ['다섯 특허를 모듈 다섯 개로 나눠 하나의 데이터 뉴스 서비스로 조립하고, 그 설계도를 시스템 · 특허 대응 · 머신러닝/딥러닝 세 장으로 보여 줍니다.',
     '특허는 "부품의 생각"입니다. 제품이 되려면 부품을 어떤 순서로 잇고, 어디에 어떤 AI 모델을 끼울지 정해야 합니다. 그 연결이 보여야 특허의 쓸모가 보입니다.',
     '신규 서비스 기획서, 특허 활용 보고서, 투자·지원 사업 발표에서 "특허 → 제품 구성도"를 그리는 연습이 됩니다.'],
    [('ML', '머신러닝. 데이터에서 규칙을 배우는 방법'), ('DL', '딥러닝. 여러 층의 신경망으로 배우는 머신러닝'), ('API', '다른 프로그램이 기능을 불러 쓰는 통로'), ('SLA', '서비스 품질 약속(응답 시간 등)')])

why = sec('why', '?', '왜 다섯 특허를 하나로 묶나', '상황: 따로 있으면 기능, 묶으면 제품', talk([
    ('doc', 'think', '언론사 대표가 이렇게 물었다고 해 봅시다. "주식 기사도, 코인 기사도, 폭염 알림도 자동으로 되나요? 사진도 붙고요?"'),
    ('robo', 'wow', '특허가 다섯 개니까 프로그램 다섯 개를 따로 팔면 되지! 다섯 배 매출!'),
    ('fly', 'point', '고객은 화면 다섯 개를 원하지 않아. 수집기도, 기사 틀도, 그림 붙이기도 겹치잖아. 겹치는 건 하나로 쓰고, 특허마다 고유한 판단만 모듈로 끼우는 게 제품이야.'),
    ('moa', 'think', '어떤 부분이 겹쳐요?'),
    ('doc', 'board', '수집(크롤링·봇), 기사 틀(로봇 저널리즘), 내보내기(웹·메일·알림)가 겹칩니다. 그리고 01·02번이 쓴 기사에 05번 그림 추천이 붙고, 03번 경비원이 데이터 장부를 지켜요. 이번 페이지는 <b>특허 원문에 있는 것</b>과 <b>제품을 위해 새로 정한 것</b>을 꼭 나눠 표시합니다.'),
]) + '<div class="explain"><h4>읽기 전에 — 이 페이지의 약속</h4><p>「로보 뉴스룸」은 설명을 위해 만든 <b>가상 제품</b>입니다. 실제로 출시된 제품이나 회사의 사업 계획이 아닙니다.</p><p>설계도의 초록 꼬리표 <span class="chip g">원문 근거</span>는 특허 청구항·본문에 있는 내용, 주황 꼬리표 <span class="chip a">제품 설계 선택</span>은 이 페이지가 제품을 위해 정한 내용입니다. 특히 머신러닝·딥러닝 모델 종류는 대부분 원문이 정하지 않아 주황입니다.</p></div>')

console = sec('console', '▶', '제품 소개 — 로보 뉴스룸 운영 화면', '동적 대시보드: 가상의 하루를 빨리 돌려 보기', talk([
    ('asst', 'smile', '운영 화면부터 볼까요? 왼쪽에서 데이터가 들어오고, 가운데 모듈 다섯 개를 지나, 오른쪽으로 기사와 알림이 나가요.'),
    ('robo', 'happy', '속도를 최대로! 하루를 1분에 끝내자!'),
    ('fly', 'magnify', '좋아. 대신 "사건 넣기" 단추로 공시 폭주, 코인 급변, 노드 공격, 폭염을 하나씩 일으켜 봐. 어떤 모듈이 반응하는지 보는 게 핵심이야.'),
]) + panel('pc', '로보 뉴스룸 · 가상의 하루 (06시 → 24시)', rng_in('pc_sp', '시간 속도', 1, 8, 3, 1, '배') + btn('▶ 하루 시작', 'primary', 'id="pc_go"') +
    '<div class="group"><span class="glabel">사건 넣기</span>' + btn('📈 공시 폭주', '', 'data-ev="0"') + btn('🪙 코인 급변', '', 'data-ev="1"') + btn('⛓ 노드 공격', '', 'data-ev="2"') + btn('☀ 폭염', '', 'data-ev="3"') + '</div>', 380,
    extra='<div class="twocol"><div class="art"><h5>실시간 처리 기록</h5><ul id="pc_log" style="list-style:none;padding:0;margin:0;font-size:14px;max-height:210px;overflow:auto"></ul></div><div><canvas id="pc_mix" data-h="230" class="wide" style="min-width:0" role="img" aria-label="시간대별로 모듈마다 처리한 건수를 쌓은 막대"></canvas></div></div>',
    aria='데이터 다섯 갈래가 모듈 다섯 개를 지나 기사·알림으로 나가는 운영 화면',
    kpis=[('pc_k1', '오늘 쓴 기사', 'g'), ('pc_k2', '걸러 낸 소식', 'a'), ('pc_k3', '보안 경보', 'r'), ('pc_k4', '폭염 알림 문자', 'm')]) +
    explain('풀이', '<p>가운데 다섯 모듈이 특허 하나씩입니다. 모듈 아래 작은 그림이 그 특허의 핵심 판단(기준선·연결망·임계값·색깔 지도·방향 맞춤)을 축소해 보여 줍니다.</p><p>"공시 폭주"를 넣으면 01 모듈의 탈락 수가 크게 늘어요. 거르는 장치가 없으면 기사도 같이 폭주했을 겁니다. "노드 공격"은 03 모듈만 빨갛게 반응하고, 다른 모듈은 평소대로 일합니다.</p><p>업무에서는: 모듈마다 "평소 처리량"과 "사건 때 처리량"을 따로 보여 주는 운영 화면이 장애 대응의 출발점입니다.</p>') + quiz('q1') +
    sec('screens', '◫', '고객 화면 세 가지', '동적 대시보드: 누가 무엇을 보나', panel('ps', '고객별 화면 미리보기', '<div class="group">' + btn('뉴스 앱 (독자)', 'tog', 'data-s="0" aria-pressed="true"') + btn('지자체 상황판 (공무원)', 'tog', 'data-s="1" aria-pressed="false"') + btn('노드 운영판 (보안 담당)', 'tog', 'data-s="2" aria-pressed="false"') + '</div>', 330, aria='고객 종류에 따라 바뀌는 화면 예시') +
        '<p class="note">세 화면은 같은 엔진의 결과를 고객에 맞게 다르게 보여 줍니다. 숫자와 기사 제목은 모두 가상입니다.</p>'))

bp1 = sec('bp1', 'A', '설계도 A — 시스템 구성도', '특허 단추를 누르면 그 특허가 들어간 부품이 빛납니다', talk([
    ('sia', 'think', '설계도에서 특허가 어디에 들어갔는지 한눈에 볼 수 있어요?'),
    ('doc', 'board', '부품마다 특허 번호 꼬리표를 달았습니다. 위 단추로 특허 하나를 고르면 그 특허의 부품만 진하게 보이고, 오른쪽에 청구항 대응이 나옵니다.'),
]) + panel('pb', '로보 뉴스룸 시스템 구성도 (가상)', '<div class="group"><span class="glabel">특허</span>' + btn('전체', 'tog', 'data-p="all" aria-pressed="true"') + ''.join(btn(p[0] + ' ' + p[2], 'tog', 'data-p="%s" aria-pressed="false"' % p[0]) for p in PAT) + '</div>', 470,
    extra='<div class="art" id="pb_side"><h5>부품을 누르거나 특허를 고르세요</h5></div>', aria='수집·분석·생성·배포 네 층으로 된 시스템 구성도. 부품마다 특허 번호가 붙어 있다.') +
    explain('도면 읽는 법', '<p>① 위에서 아래로 <b>수집 → 분석 → 생성 → 배포</b> 네 층입니다. ② 테두리 색이 특허 번호 색입니다(회색은 여러 특허가 함께 쓰는 공용 부품). ③ 점선 화살표는 데이터가 흐르는 길, 굵은 보라 화살표는 05번 그림 추천이 01·02번 기사에 붙는 길, 빨간 화살표는 03번 경비원이 지키는 길입니다.</p><p>④ 부품 오른쪽 위의 작은 표시 <b>ML</b>은 머신러닝·딥러닝 모델이 들어가는 자리입니다. 설계도 C에서 자세히 봅니다.</p>'))

rows = [
 ('01', '데이터 수집부(크롤링·파싱)', '공용 수집기 · 공시 파서', '원문 근거', '청구항 1·2·8'),
 ('01', '평가 지수(명성·이벤트·시장 파급력·테마)', '평가 지수 엔진 + 기준선 문', '원문 근거', '청구항 1·11'),
 ('01', '기사 생성부 · 메일 발송', '공용 기사 생성기 · 배포 허브', '원문 근거', '청구항 1, 도면 3·4'),
 ('01', '평가 지수 비율 학습', '독자 반응으로 비율을 맞추는 FNN', '제품 설계 선택', '원문은 비율 미정'),
 ('02', '봇 수집(정보·반응)', '공용 수집기 · 코인 봇', '원문 근거', '청구항 1~4'),
 ('02', '단순 빈도 → N-gram → 연결망 → 지표', '키워드 연결망 엔진', '원문 근거', '청구항 1·8 (등록 때 6·10이 합쳐짐)'),
 ('02', '인공지능을 적용한 지표 산출', '변동성 지표용 LSTM/GRU, 문맥용 Transformer', '원문 근거 + 선택', '청구항 1 (모델 종류는 선택)'),
 ('02', '작성 빈도 조절', '배포 허브의 발행 일정기', '원문 근거', '청구항 11'),
 ('03', '노드 주소 데이터베이스', '노드 레지스트리', '원문 근거', '청구항 1'),
 ('03', '패턴 생성(생성량·소요시간·사용량)', '노드 감시기', '원문 근거', '청구항 1'),
 ('03', '특이점 임계값 탐지', '이상 탐지 엔진(기준선) + 오토인코더 보조', '원문 근거 + 선택', '청구항 1 (오토인코더는 선택)'),
 ('03', '보안 위험 메시지·수신 응답', '배포 허브의 경보 채널', '원문 근거', '청구항 4·8'),
 ('04', '위치·기상·지역 특징 수집', '공공 데이터 수집기', '원문 근거', '청구항 1·3·4'),
 ('04', '태양광 발전량 → 폭염 강도', '폭염 강도 계산기', '원문 근거', '청구항 1·2'),
 ('04', 'Y = f(X₁, X₂, X₃) 피해 모델', '격자 지도 CNN + 시간 GRU', '제품 설계 선택', '원문은 f 미정'),
 ('04', '색상 지도 · 챗봇 메시지', '지자체 상황판 · 버튼형 챗봇', '원문 근거', '종속항(챗봇·색상 표시)'),
 ('05', '키워드·방향성 단어 추출(NLP)', '공용 문장 분석기(Transformer)', '원문 근거 + 선택', '청구항 1 (모델 종류는 선택)'),
 ('05', '정보 행렬 매칭', '그림 매칭기', '원문 근거', '청구항 1'),
 ('05', '유해 이미지 기계학습 필터', '유해 그림 CNN 분류기', '원문 근거 + 선택', '청구항 3 (CNN은 선택)'),
 ('05', '선택 가중치 업데이트', '편집자 선택 학습기', '원문 근거', '청구항 4'),
]
tbl = '<div class="tw"><table class="tb" id="bp2_tb"><tr><th>특허</th><th>특허 속 요소</th><th>제품 부품</th><th>구분</th><th>근거</th></tr>' + ''.join(
    '<tr data-p="%s"><td><a href="../%s/index.html#claims">%s</a></td><td>%s</td><td>%s</td><td><span class="chip %s">%s</span></td><td>%s</td></tr>' % (
        r[0], [p[1] for p in PAT if p[0] == r[0]][0], r[0] + ' ' + [p[2] for p in PAT if p[0] == r[0]][0], r[1], r[2], 'g' if r[3] == '원문 근거' else 'a', r[3], r[4]) for r in rows) + '</table></div>'

bp2 = sec('bp2', 'B', '설계도 B — 특허 요소 → 제품 부품 대응표', '20개 요소를 하나씩 어디에 썼나', talk([
    ('robo', 'happy', '특허 요소가 전부 제품에 들어갔으니 이 제품은 특허 덩어리야!'),
    ('fly', 'point', '반대로 읽어야 해. 주황 줄은 특허에 없는 걸 우리가 새로 정한 거야. 그 부분은 특허가 지켜 주지 않아.'),
    ('doc', 'judge', '좋은 지적입니다. 제품 기획서에서 이 구분이 흐려지면, 특허가 보호하는 범위를 실제보다 크게 말하게 됩니다.'),
]) + tbl + aicheck(say('robo', 'wow', '대응표를 보니 우리 제품의 AI 부분은 전부 특허로 보호받는 거지?') + '<p><b>확인 질문:</b> 표의 "구분"을 보세요. 02번 청구항 1은 "인공지능을 적용한다", 05번 청구항 3은 "기계학습 모델로 판단한다"까지 적었고, 어떤 모델(LSTM, CNN 등)인지는 정하지 않았습니다. 01·03·04번은 모델 종류를 아예 말하지 않아요. 모델 선택은 <b>제품의 설계 결정</b>이지 특허 내용이 아닙니다. 권리 범위는 변리사와 확인해야 합니다.</p>') + quiz('q2'))

ml = [
 ('fnn', 'FNN (순방향 신경망)', '01_fnn.html', '01', '평가 지수 비율 학습', '명성·이벤트·시장 파급력·테마 점수 네 개를 넣고 "독자가 많이 읽었나"를 맞히도록 배워, 특허가 정하지 않은 비율을 데이터로 정합니다.', '입력 4 → 은닉 8 → 출력 1', '제품 설계 선택', '01 대결 코너의 숙제(비율은 독자 반응으로)를 푸는 자리'),
 ('lstm', 'LSTM · GRU (순서·기억)', '04_lstm.html', '02 · 04', '뉴스 반응 → 변동성 지표 · 시간별 발전량', '날마다의 키워드 연결 세기·버즈·클릭을 순서대로 읽어, 다음 날 흔들림 크기를 설명하는 지표를 냅니다. 부품이 적은 GRU로도 시험합니다.', '하루치 특징 12개 × 30일 → 지표 1', '원문 근거 + 선택', '02 청구항 1 "인공지능 적용" 자리'),
 ('tf', 'Transformer (주의 집중)', '09_transformer.html', '02 · 05', '문장 분석기(공용)', '"가상 화폐"와 "가상 현실"처럼 문맥으로 뜻을 가리고, "감소세가 멈췄다"처럼 방향성 단어가 뒤집히는 문장을 바로잡습니다.', '단어 토큰 → 키워드·방향성·문맥 벡터', '원문 근거 + 선택', '05 청구항 1 "자연어 처리" 자리 · 02·05 사전 방식의 한계 보완'),
 ('ae', '오토인코더 (압축·복원)', '06_autoencoder.html', '03', '노드 패턴 이상 탐지 보조', '평소 노드 패턴만으로 배워 두고, 복원이 잘 안 되는(재구성 오차가 큰) 패턴을 수상하다고 봅니다. 기준선 탐지(원문)를 보조합니다.', '패턴 24시간 × 3값 → 압축 8 → 복원', '제품 설계 선택', '03 단계 3 "다른 노드가 모두 오염되면" 한계 보완'),
 ('rnn', 'RNN (순서)', '03_rnn.html', '03', '노드 기록 순서 읽기', '시간 순서로 쌓인 노드 기록을 읽는 가장 기본 구조. 오토인코더와 묶어 순서 있는 이상 탐지로 확장합니다.', '시간별 기록 → 숨은 상태 → 다음 값 예측', '제품 설계 선택', '03 단계 2 "평소 모습 기록"을 모델로'),
 ('cnn', 'CNN (합성곱)', '02_cnn.html', '04 · 05', '폭염 격자 지도 · 유해 그림 분류', '16×10 구역 지도를 그림처럼 읽어 이웃 구역의 열섬을 함께 보고(04), 그림 속 광고·연령 제한 표지를 찾아 유해 예측값을 냅니다(05).', '격자/그림 → 필터 → 특징 지도 → 점수', '원문 근거 + 선택', '05 청구항 3 기계학습 필터 자리 · 04 Y = f( ) 자리'),
 ('gan', 'GAN (생성·감별)', '08_gan.html', '05 (예비)', '맞는 그림이 없을 때 (예비 기능)', '정보 행렬에 어울리는 그림이 하나도 없을 때 새 그림을 만드는 예비 기능입니다. 사람 검수 없이 기사에 붙이지 않습니다.', '잡음 → 생성기 ↔ 감별기', '제품 설계 선택', '원문에 없음 · 생성 그림 표시 의무 등 별도 검토 필요'),
]
mlcards = '<div class="mlgrid">' + ''.join(
    '<div class="mlc" id="ml-%s" data-m="%s"><div class="mlh"><b>%s</b><span class="chip %s">%s</span></div><p class="note">모듈 %s · %s</p><p>%s</p><p class="mono note">%s</p><p class="note">%s</p><a class="dl" href="%s%s" target="_blank" rel="noopener">딥러닝 설계도면 연구실에서 이 도면 보기 →</a></div>' % (
        k, k, t, 'g' if c == '원문 근거' else 'a', c, mod, role, d, shp, why, DL, page) for k, t, page, mod, role, d, shp, c, why in ml) + '</div>'

bp3 = sec('bp3', 'C', '설계도 C — 머신러닝·딥러닝 설계도', '모델 일곱 자리와 「딥러닝 설계도면 연구실 01」 연결', talk([
    ('doc', 'think', '이제 AI 모델이 들어가는 자리입니다. 각 모델의 안쪽 구조는 「딥러닝 설계도면 연구실 01」에 하루·모아·시아가 그린 도면이 있어요. 여기서는 <b>어느 모듈의 어느 자리에</b> 그 도면을 끼우는지를 봅니다.'),
    ('robo', 'wow', '모델은 크고 깊을수록 좋으니까 전부 Transformer로!'),
    ('fly', 'arms', '노드 기록 몇 줄 보는 데 Transformer는 과해. 자리마다 입력 모양이 달라. 표처럼 생긴 건 FNN, 순서는 LSTM·GRU, 지도·그림은 CNN, 평소만 배워 다름을 찾는 건 오토인코더.'),
    ('asst', 'spark', '입력 모양이 모델을 고른다! 연구실 도면 목록이랑 똑같이 나뉘네요.'),
]) + panel('pm', '모듈 × 모델 연결도 (모델을 누르면 그 자리가 빛나고 작동 모습이 움직입니다)', '<div class="group">' + ''.join(btn(n, 'tog', 'data-m="%s" aria-pressed="%s"' % (k, 'true' if k == 'fnn' else 'false')) for k, n in [('fnn', 'FNN'), ('lstm', 'LSTM·GRU'), ('tf', 'Transformer'), ('ae', '오토인코더'), ('rnn', 'RNN'), ('cnn', 'CNN'), ('gan', 'GAN')]) + '</div>', 400,
    aria='왼쪽에 모듈 다섯 개, 오른쪽에 모델 일곱 개가 선으로 이어지고, 고른 모델의 작동 모습이 아래에 움직인다') + mlcards +
    explain('풀이', '<p>위 그림의 선은 "이 모듈의 이 자리에 이 모델을 쓴다"는 설계 결정입니다. 초록 선은 특허 원문이 머신러닝·딥러닝 자리를 마련한 곳(02 청구항 1 인공지능 적용, 05 청구항 1 자연어 처리·청구항 3 기계학습 필터), 주황 선은 제품을 위해 새로 정한 곳입니다.</p><p>카드 맨 아래 링크를 누르면 「딥러닝 설계도면 연구실 01」의 해당 도면(FNN·RNN·LSTM·오토인코더·GAN·Transformer 등)으로 갑니다. 그 연구실은 도면마다 구조도·부품 명세·실험대·감수 메모를 갖추고 있어, 여기서 정한 자리의 안쪽을 그대로 이어서 볼 수 있습니다.</p><p>업무에서는: 모델을 먼저 고르지 말고 "입력이 표인가, 순서인가, 그림인가"를 먼저 적으면 후보가 자연스럽게 줄어듭니다.</p>') +
    lim('이 설계는 교육용입니다. 실제 제품이라면 모델마다 학습 데이터 확보·성능 검증·운영 비용·설명 책임을 따로 따져야 합니다. 특히 GAN 예비 기능은 생성 그림 표시와 저작권 검토 없이 쓰면 안 됩니다.') + quiz('q3'))

outro = sec('outro', '끝', '정리 — 특허 → 제품 → 모델', '세 장의 설계도로 다시 보기', '''<table class="tb"><tr><th>설계도</th><th>무엇을 보여 주나</th><th>업무에서는</th></tr>
<tr><td>운영 화면</td><td>다섯 모듈이 한 하루를 어떻게 나눠 처리하나</td><td>사건별 처리량 감시</td></tr>
<tr><td>A 시스템 구성도</td><td>수집·분석·생성·배포 네 층과 특허 꼬리표</td><td>공용 부품과 특허 고유 부품 나누기</td></tr>
<tr><td>B 대응표</td><td>특허 요소 20개 → 제품 부품, 원문 근거 vs 설계 선택</td><td>특허 활용 보고서·권리 범위 과장 막기</td></tr>
<tr><td>C ML·DL 설계도</td><td>입력 모양에 맞춘 모델 일곱 자리와 도면 링크</td><td>모델 선택 근거 문서</td></tr></table>
<p>각 특허 무대로 돌아가기: ''' + ' · '.join('<a href="../%s/index.html">%s %s</a>' % (p[1], p[0], p[2]) for p in PAT) + ''' · <a href="''' + DL + '''">딥러닝 설계도면 연구실 01</a></p>''' + stage('st_out', 280))

extra_css = '''<style>.mlgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px;margin:14px 0}.mlc{border:1px solid var(--rule);border-radius:12px;padding:12px 14px;background:#fff;transition:box-shadow .2s,border-color .2s}.mlc.on{border-color:var(--info);box-shadow:0 0 0 3px var(--info-soft)}.mlc p{margin:6px 0}.mlh{display:flex;justify-content:space-between;gap:8px;align-items:center;flex-wrap:wrap}.mlc a.dl{font-size:14px;font-weight:600}#bp2_tb tr.dim{opacity:.3}</style>'''

body = extra_css + hero + cast_section() + why + console + bp1 + bp2 + bp3 + outro

PATJS = '[' + ','.join('{n:"%s",f:"%s",t:"%s",k:"%s",c:"%s"}' % p for p in PAT) + ']'

js = r'''
var PAT=__PAT__;
Stage('st_hero',[
 {w:'doc',m:'front',t:'특별 무대! 오늘은 특허 다섯 건을 하나로 묶은 가상 서비스 「로보 뉴스룸」을 소개합니다. 가상 제품이라는 점, 꼭 기억해 주세요!',c:'cheer'},
 {w:'robo',m:'wow',t:'특허 다섯 개면 프로그램 다섯 개! 따로따로 팔면 다섯 배!',r:'cheer'},
 {w:'fly',m:'point',t:'잠깐! 수집기도 기사 틀도 겹치잖아. 겹치는 건 하나로, 특허만의 판단은 모듈로 끼워야 제품이지.',r:'sad',f:'point_left'},
 {w:'asst',m:'shock',t:'그럼 어느 특허가 어느 부품이 됐는지 설계도로 볼 수 있어요?'},
 {w:'doc',m:'board',t:'설계도 세 장을 준비했어요. 시스템 구성도, 특허 대응표, 그리고 머신러닝·딥러닝 설계도.'},
 {w:'sia',m:'think',t:'딥러닝 부분은 「딥러닝 설계도면 연구실」 도면이랑 연결돼요?'},
 {w:'fly',m:'arms',t:'그래. 모델 카드마다 그 연구실의 도면으로 가는 길을 달아 뒀어.',f:'point_right'},
 {w:'moa',m:'cheer',t:'먼저 운영 화면부터 돌려 봐요!',c:'cheer'},
 {w:'x2',m:'hint',t:'(방청석에서) 오~ 하루를 1분 만에?'},
 {w:'doc',m:'judge',t:'속도 막대만 올리면 됩니다. 시작!',c:'cheer'}
]);
Stage('st_out',[
 {w:'doc',m:'judge',t:'오늘의 판정: 특허는 부품의 생각, 제품은 그 생각을 잇는 설계!',c:'cheer'},
 {w:'robo',m:'sigh',t:'모델은 크면 좋은 줄 알았는데, 입력 모양이 먼저였구나…',r:'sad',f:'point_left'},
 {w:'fly',m:'arms',t:'그리고 원문 근거와 설계 선택은 꼭 나눠 적기. 그게 정직한 기획서야.',r:'sad'},
 {w:'asst',m:'report',t:'모델 안쪽이 궁금하면 딥러닝 설계도면 연구실로! 링크는 설계도 C에 있어요.'},
 {w:'moa',m:'cheer',t:'특허 무대 다섯 개도 다시 보러 가요!',r:'cheer',c:'cheer'}
]);
/* ── 운영 화면 ── */
(function(){var cv=$('#pc_cv'),mix=$('#pc_mix'),R=rng(606),t=6,run=false,P=[],ev=[0,0,0,0],K={art:0,drop:0,sec:0,heat:0},hist=[],cnt=[0,0,0,0,0],log=$('#pc_log'),nodes=[];for(var i=0;i<10;i++)nodes.push(0);
var src=[['공시·뉴스',0],['코인 뉴스·댓글',1],['노드 기록',2],['태양광·기상',3],['그림 창고',4]];
function addLog(h,s,c){var li=document.createElement('li');li.style.cssText='padding:3px 0;border-bottom:1px dashed var(--rule)';li.innerHTML='<span class="mono" style="color:var(--muted)">'+String(Math.floor(h)).padStart(2,'0')+':'+String(Math.floor((h%1)*60)).padStart(2,'0')+'</span> <b style="color:'+c+'">'+s+'</b>';log.insertBefore(li,log.firstChild);while(log.children.length>40)log.removeChild(log.lastChild)}
function kp(){$('#pc_k1').textContent=K.art+'건';$('#pc_k2').textContent=K.drop+'건';$('#pc_k3').textContent=K.sec+'건';$('#pc_k4').textContent=K.heat+'통'}
$('#pc_go').onclick=function(){if(t>=24||!run){if(t>=24){t=6;K={art:0,drop:0,sec:0,heat:0};hist=[];log.innerHTML=''}}run=!run;this.textContent=run?'⏸ 멈춤':'▶ 이어서'};
$('#pc_sp').oninput=function(){$('#pc_sp_v').textContent=this.value+'배'};
var EVN=['공시 폭주','코인 급변','노드 공격','폭염'];
$$('#pc [data-ev]').forEach(function(b){b.onclick=function(){var k=+b.dataset.ev;ev[k]=3;addLog(t,'⚡ 사건: '+EVN[k],C.eye);if(!run){run=true;$('#pc_go').textContent='⏸ 멈춤'}}});
kp();$('#pc_say').textContent='▶ 하루 시작을 누르고, 사건 단추를 하나씩 눌러 보세요.';
function mod(i){return {x:.45,y:.12+i*.19}}
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 제품 · 가상 데이터');var sp=+$('#pc_sp').value;
 if(run&&t<24){var d=dt*sp*0.35;t+=d;ev=ev.map(function(e){return Math.max(0,e-d)});
  var day=Math.max(0,Math.sin(Math.PI*(t-6)/18));
  var rate=[2+day*3+(ev[0]?14:0),1.5+day*2+(ev[1]?9:0),3,(t>10&&t<18?2:0.5)+(ev[3]?6:0),0];
  rate.forEach(function(r,i){if(R()<r*d*3)P.push({i:i,k:0,ok:true})});
  if(t>=24){run=false;$('#pc_go').textContent='▶ 다시';addLog(24,'하루 끝 · 기사 '+K.art+'건, 보안 경보 '+K.sec+'건, 폭염 문자 '+K.heat+'통',C.gfp)}
  var hb=Math.floor(t);if(!hist[hb])hist[hb]=[0,0,0,0,0];}
 var L=W*0.03,LW=W*0.17,MX=W*0.36,MW=W*0.3,OX=W*0.79,OW=W*0.19;
 src.forEach(function(s,i){var Y=H*(.1+i*.19);rr(x,L,Y-16,LW,32,8,'#fff',C.info);T(x,s[0],L+LW/2,Y,{a:'center',s:12,b:1,c:C.info})});
 PAT.forEach(function(p,i){var Y=H*(.1+i*.19),hot=(i<4&&ev[i]>0);rr(x,MX,Y-26,MW,52,10,hot?'#fff4f3':'#fff',p.c,hot?3:2);T(x,p.n+' '+p.t,MX+10,Y-12,{s:12,b:1,c:p.c});T(x,p.k,MX+10,Y+4,{s:10,c:C.muted});
  var gx=MX+MW-90,gy=Y-18,gw=80,gh=36;x.fillStyle='#f6f8fa';x.fillRect(gx,gy,gw,gh);
  if(i===0){x.fillStyle=C.amber;x.fillRect(gx+gw*0.55,gy,3,gh);for(var k=0;k<6;k++){var q=(t*3+k*0.37)%1,ok=(k%3===0);x.fillStyle=ok?C.gfp:'#b7c0ca';x.fillRect(gx+q*gw*(q<0.55?1:ok?1:0.55),gy+4+k*5+(q>0.55&&!ok?(q-0.55)*30:0),5,4)}}
  if(i===1){for(var k=0;k<5;k++){var a=k/5*6.28+t,cx=gx+gw/2+18*Math.cos(a),cy=gy+gh/2+12*Math.sin(a);x.strokeStyle='rgba(30,85,200,.4)';x.beginPath();x.moveTo(gx+gw/2,gy+gh/2);x.lineTo(cx,cy);x.stroke();x.fillStyle=k===1&&ev[1]?C.eye:C.info;x.beginPath();x.arc(cx,cy,3,0,7);x.fill()}}
  if(i===2){nodes.forEach(function(v,k){var a=k/10*6.28;x.fillStyle=(k===6&&ev[2])?C.eye:C.gfp;x.beginPath();x.arc(gx+gw/2+26*Math.cos(a),gy+gh/2+14*Math.sin(a),3.5,0,7);x.fill()})}
  if(i===3){for(var a2=0;a2<8;a2++)for(var b2=0;b2<4;b2++){var y=50+25*Math.sin(a2*.8+b2+t*.3)+(ev[3]?30:0)*Math.max(0,1-Math.abs(a2-4)/4);x.fillStyle=y>=68?'#c9302c':y>=58?'#e07b1a':y>=48?'#e3c341':'#6dbb7c';x.fillRect(gx+a2*10,gy+b2*9,9,8)}}
  if(i===4){[[0,1],[1,-1],[2,0]].forEach(function(o,k){var X=gx+6+k*26;x.strokeStyle=k===Math.floor(t*0.7)%3?C.stain:C.rule;x.lineWidth=2;x.strokeRect(X,gy+6,20,24);x.strokeStyle=o[1]>0?C.gfp:o[1]<0?C.eye:C.muted;x.beginPath();x.moveTo(X+4,gy+(o[1]>0?26:o[1]<0?12:19));x.lineTo(X+16,gy+(o[1]>0?12:o[1]<0?26:19));x.stroke()})}
 });
 [['웹·앱 기사',C.gfp],['SNS·메일',C.gfp],['노드 경보',C.eye],['지자체·챗봇',C.amber],['기사 그림',C.stain]].forEach(function(o,i){var Y=H*(.1+i*.19);rr(x,OX,Y-16,OW,32,8,'#fff',o[1]);T(x,o[0],OX+OW/2,Y,{a:'center',s:12,b:1,c:o[1]})});
 x.strokeStyle=C.stain;x.lineWidth=2.5;x.setLineDash([2,3]);x.beginPath();x.moveTo(OX+OW/2,H*(.1+4*.19)-16);x.lineTo(OX+OW/2,H*.1+16);x.stroke();x.setLineDash([]);T(x,'그림이 기사에 붙음',OX-4,H*.5,{a:'right',s:10,c:C.stain});
 P.forEach(function(p){p.k+=dt*sp*0.7;var Y=H*(.1+p.i*.19),X;if(p.k<1){X=lerp(L+LW,MX,p.k)}else if(p.k<2){X=lerp(MX,MX+MW,p.k-1);if(!p.dec){p.dec=1;var hb=Math.floor(t);hist[hb]=hist[hb]||[0,0,0,0,0];
   if(p.i===0){var pass=R()<(ev[0]?0.12:0.3);if(pass){K.art++;hist[hb][0]++;if(R()<.25)addLog(t,'01 공시 기사 발행 (평가 지수 통과)',C.gfp)}else{K.drop++;p.ok=false}}
   else if(p.i===1){var pass=R()<(ev[1]?0.6:0.25);if(pass){K.art++;hist[hb][1]++;if(R()<.4)addLog(t,'02 코인 브리핑 발행 (흔들림 지표 '+(10+R()*8+(ev[1]?6:0)).toFixed(1)+')',C.info)}else{K.drop++;p.ok=false}}
   else if(p.i===2){if(ev[2]&&R()<.35){K.sec++;hist[hb][2]++;addLog(t,'03 노드 N7 이상 징후 → 보안 위험 메시지',C.eye)}else p.ok=false}
   else if(p.i===3){if(ev[3]&&R()<.7||R()<.08){K.heat+=Math.round(20+R()*180);hist[hb][3]++;addLog(t,'04 폭염 경고 구역 알림 발송',C.amber)}else p.ok=false}
   kp()}}else{X=lerp(MX+MW,OX,Math.min(1,p.k-2))}
  if(p.k>=3||(!p.ok&&p.k>=2)){p.dead=1;return}x.fillStyle=p.k>=2?(p.ok?PAT[p.i].c:'#b7c0ca'):C.info;x.fillRect(X-4,Y-4+(p.k>2?0:(p.i*3)%9-4),8,8)});
 P=P.filter(function(p){return !p.dead});
 x.fillStyle='#16212b';rr(x,W/2-56,H-26,112,22,6,'#16212b');T(x,(String(Math.floor(Math.min(t,24))).padStart(2,'0'))+':'+String(Math.floor((t%1)*60)).padStart(2,'0'),W/2,H-15,{a:'center',b:1,s:13,c:'#fff'});
 var hot=ev.map(function(e,i){return e>0?EVN[i]:null}).filter(Boolean);$('#pc_say').innerHTML=hot.length?'지금 사건 진행 중: <b>'+hot.join(', ')+'</b>. 해당 모듈 테두리가 빨갛게 바뀌었어요.':'평소 운영 중. 기사 '+K.art+'건을 쓰는 동안 '+K.drop+'건을 걸렀습니다.';
});
Loop.add(mix,function(){var f=fit(mix),x=f.x,W=f.W,H=f.H;x.fillStyle='#fff';x.fillRect(0,0,W,H);T(x,'시간대별 모듈 처리 건수',8,12,{s:12,b:1});var bw=(W-30)/18,mx=4;hist.forEach(function(h){if(h)mx=Math.max(mx,h.reduce(function(a,b){return a+b},0))});
 for(var hh=6;hh<24;hh++){var h=hist[hh]||[0,0,0,0,0],X=20+(hh-6)*bw,Y=H-20;h.forEach(function(v,i){var hgt=(H-46)*v/mx;x.fillStyle=PAT[i].c;x.fillRect(X+1,Y-hgt,bw-2,hgt);Y-=hgt});if(hh%3===0)T(x,hh+'시',X+bw/2,H-8,{a:'center',s:10,c:C.muted})}});
})();
/* ── 고객 화면 ── */
(function(){var cv=$('#ps_cv'),s=0,t=0;$$('#ps [data-s]').forEach(function(b){b.onclick=function(){s=+b.dataset.s;$$('#ps [data-s]').forEach(function(q){q.setAttribute('aria-pressed',q===b)});t=0;say()}});
function say(){$('#ps_say').innerHTML=['<b>뉴스 앱</b>: 01·02 모듈이 쓴 기사에 05 모듈이 고른 그림이 붙습니다. "수출 급감" 기사에는 내려가는 그래프가 붙었죠.','<b>지자체 상황판</b>: 04 모듈의 색깔 지도와 챗봇 발송 현황. 빨간 구역부터 방문 순서를 정합니다.','<b>노드 운영판</b>: 03 모듈이 노드별 사용량과 임계값을 보여 주고, 경보 수신 응답을 셉니다.'][s]}say();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;t+=dt;grid(x,W,H);stamp(x,W,'가상 화면');var pw=Math.min(300,W*0.4),px=W/2-pw/2;rr(x,px,10,pw,H-20,22,'#16212b');rr(x,px+10,26,pw-20,H-52,12,'#fff');var X=px+22,Y=46;
 if(s===0){[['[실적] 다온전자, 영업이익 25% 증가',1,C.gfp,'01 + 05'],['[코인 브리핑] 가상 코인 A 흔들림 지표 14.2',0,C.info,'02 + 05'],['[무역] 반도체 수출 급감… 회복 지연',-1,C.gfp,'01 + 05']].forEach(function(a,i){var yy=Y+i*86,k=Math.min(1,Math.max(0,t*1.5-i*.4));x.globalAlpha=k;rr(x,X,yy,pw-44,74,8,'#f6f8fa');x.strokeStyle=a[1]>0?C.gfp:a[1]<0?C.eye:C.info;x.lineWidth=3;x.strokeRect(X+8,yy+10,54,54);x.beginPath();x.moveTo(X+16,yy+(a[1]>0?56:a[1]<0?20:38));x.lineTo(X+54,yy+(a[1]>0?20:a[1]<0?56:38));x.stroke();var words=a[0];T(x,words.slice(0,13),X+70,yy+24,{s:12,b:1});T(x,words.slice(13),X+70,yy+42,{s:12,b:1});T(x,'모듈 '+a[3],X+70,yy+60,{s:10,c:C.muted});x.globalAlpha=1})}
 if(s===1){var cs=(pw-44)/10;for(var i=0;i<10;i++)for(var j=0;j<8;j++){var y=50+22*Math.sin(i*.7+j*.5+t*.4)+(Math.abs(i-5)+Math.abs(j-4)<4?10:0);x.fillStyle=y>=68?'#c9302c':y>=58?'#e07b1a':y>=48?'#e3c341':'#6dbb7c';x.fillRect(X+i*cs,Y+j*cs,cs-1,cs-1)}T(x,'14시 폭염 피해 예측',X,Y-8,{s:11,b:1});rr(x,X,Y+8*cs+10,pw-44,60,8,'#fdf3e1');T(x,'챗봇 발송 '+(120+Math.floor(t*7)%80)+'통 · 대피 안내 포함',X+8,Y+8*cs+30,{s:12,b:1,c:C.amber});T(x,'빨간 구역 방문 순서 정하기',X+8,Y+8*cs+50,{s:11,c:C.muted})}
 if(s===2){for(var i=0;i<10;i++){var v=10+3*Math.sin(i+t)+(i===6?9+2*Math.sin(t*3):0),th=15;x.fillStyle=v>th?C.eye:C.info;var h=(v/22)*120;x.fillRect(X+i*((pw-44)/10)+2,Y+130-h,(pw-44)/10-4,h)}x.strokeStyle=C.eye;x.setLineDash([4,3]);x.beginPath();x.moveTo(X,Y+130-(15/22)*120);x.lineTo(X+pw-44,Y+130-(15/22)*120);x.stroke();x.setLineDash([]);T(x,'노드별 사용량 · 임계값',X,Y-8,{s:11,b:1});rr(x,X,Y+146,pw-44,58,8,'#fcebea');T(x,'⚠ N7 이상 징후 · 경보 발송',X+8,Y+166,{s:12,b:1,c:C.eye});T(x,'수신 응답 '+Math.min(11,Math.floor(t*2))+' / 11',X+8,Y+186,{s:11,c:C.muted})}
});})();
/* ── 설계도 A ── */
(function(){var cv=$('#pb_cv'),sel='all',hov=null,pick=null,t=0;
var LAY=['수집 계층','분석 계층','생성 계층','배포 계층'];
var B=[
 {id:'col',l:'공용 수집기',s:'크롤러·파서·봇',x:.2,y:0,p:['01','02'],ml:0,d:'공시·뉴스 문서를 가져오고(크롤링) 숫자를 꺼내며(파싱), 코인 뉴스·댓글·클릭을 봇으로 실시간 수집합니다.',c:'01 청구항 2·8 · 02 청구항 1~4'},
 {id:'node',l:'노드 감시기',s:'주소·패턴 기록',x:.5,y:0,p:['03'],ml:0,d:'노드 주소 레지스트리와 시간별 생성량·생성 소요시간·사용량 기록.',c:'03 청구항 1(데이터베이스·패턴 생성부)'},
 {id:'pub',l:'공공 데이터 수집기',s:'태양광·기상·지역',x:.8,y:0,p:['04'],ml:0,d:'공공 데이터 포털의 태양광 발전량, 기상, 지역 특징을 위치와 함께 모읍니다.',c:'04 청구항 1~4'},
 {id:'val',l:'평가 지수 엔진',s:'명성·이벤트·파급력·테마',x:.1,y:1,p:['01'],ml:1,d:'네 지수로 평가 지수를 계산하고 기준선으로 거릅니다. 비율은 FNN으로 독자 반응에 맞춥니다(제품 설계 선택).',c:'01 청구항 1·11'},
 {id:'net',l:'키워드 연결망 엔진',s:'빈도·N-gram·연결망',x:.3,y:1,p:['02'],ml:1,d:'단순 빈도 → 동시 출현 → 연결망으로 변동성 설명 지표를 만듭니다. 지표 학습에 LSTM/GRU(선택).',c:'02 청구항 1·8'},
 {id:'ano',l:'이상 탐지 엔진',s:'특이점·임계값',x:.5,y:1,p:['03'],ml:1,d:'특이점에서 사용량·소요시간이 임계값을 넘으면 이상 징후. 오토인코더가 보조(선택).',c:'03 청구항 1'},
 {id:'heat',l:'폭염 모델',s:'Y = f(X₁,X₂,X₃)',x:.7,y:1,p:['04'],ml:1,d:'태양광 기반 폭염 강도와 지역 특징·기상으로 피해 예측. 격자 CNN + 시간 GRU(선택).',c:'04 청구항 1'},
 {id:'img',l:'그림 매칭·필터',s:'정보 행렬·유해 분류',x:.9,y:1,p:['05'],ml:1,d:'키워드·방향성으로 후보를 고르고, 유해 그림을 기계학습으로 거르고, 크기를 맞춥니다.',c:'05 청구항 1~4'},
 {id:'nlp',l:'공용 문장 분석기',s:'키워드·방향성·문맥',x:.2,y:2,p:['02','05'],ml:1,d:'Transformer로 문맥을 보고 키워드·방향성 단어를 뽑습니다. 02·05가 함께 씁니다.',c:'05 청구항 1 · 02 청구항 1'},
 {id:'gen',l:'공용 기사 생성기',s:'기사 틀·그래프',x:.45,y:2,p:['01','02'],ml:0,d:'걸러진 데이터와 지표를 기사 틀에 넣고 비교 그래프를 붙입니다.',c:'01 청구항 1 · 02 청구항 7'},
 {id:'bot',l:'버튼형 챗봇',s:'예방 메시지',x:.7,y:2,p:['04'],ml:0,d:'정해진 질문 버튼에 예측 결과로 만든 예방 메시지와 대피 정보를 답합니다.',c:'04 종속항(챗봇)'},
 {id:'learn',l:'선택 학습기',s:'가중치 ↑',x:.9,y:2,p:['05'],ml:0,d:'편집자가 고른 그림의 가중치를 높여 정보 행렬을 고칩니다.',c:'05 청구항 4'},
 {id:'hub',l:'배포 허브',s:'웹·SNS·메일·발행 일정',x:.3,y:3,p:['01','02'],ml:0,d:'기사를 웹·SNS·메일로 내보내고, 구독자·공유·버즈에 따라 작성 빈도를 조절합니다.',c:'01 도면 3·4 · 02 청구항 11'},
 {id:'alarm',l:'경보 채널',s:'보안 위험 메시지',x:.55,y:3,p:['03'],ml:0,d:'이상 노드 정보를 모든 노드에 보내고 수신 응답을 받습니다.',c:'03 청구항 4·8'},
 {id:'board',l:'지자체 상황판',s:'색깔 지도',x:.8,y:3,p:['04'],ml:0,d:'피해 예측을 색으로 구분해 보여 줍니다.',c:'04 종속항(색상 표시)'}];
var E=[['col','val'],['col','net'],['node','ano'],['pub','heat'],['val','gen'],['net','gen'],['net','nlp'],['nlp','img'],['gen','img','img2'],['img','learn'],['learn','img'],['heat','bot'],['heat','board'],['gen','hub'],['ano','alarm'],['bot','board'],['img','hub','img2'],['ano','col','guard']];
function pos(b,W,H){var top=34,lh=(H-60)/4;return {X:b.x*W,Y:top+lh*b.y+lh/2,w:Math.min(150,W*0.17),h:46}}
function on(b){return sel==='all'||b.p.indexOf(sel)>=0}
function col(b){return b.p.length>1?'#5b6874':PAT.filter(function(p){return p.n===b.p[0]})[0].c}
function side(b){var el=$('#pb_side');if(!b){var rows=sel==='all'?'다섯 특허가 부품 15개에 나뉘어 들어갔습니다. 회색 테두리는 공용 부품입니다.':'특허 '+sel+'이 들어간 부품: <b>'+B.filter(function(z){return z.p.indexOf(sel)>=0}).map(function(z){return z.l}).join(', ')+'</b>';el.innerHTML='<h5>'+(sel==='all'?'전체 보기':'특허 '+sel)+'</h5><p>'+rows+'</p>';return}
 el.innerHTML='<h5>'+b.l+(b.ml?' <span class="chip i">ML 자리</span>':'')+'</h5><p>'+b.d+'</p><p class="note">대응: '+b.c+'</p><p>'+b.p.map(function(n){var p=PAT.filter(function(q){return q.n===n})[0];return '<a href="../'+p.f+'/index.html">'+n+' '+p.t+' 무대 보기 →</a>'}).join(' · ')+(b.ml?' · <a href="#bp3">설계도 C에서 모델 보기 ↓</a>':'')+'</p>'}
$$('#pb [data-p]').forEach(function(btn){btn.onclick=function(){sel=btn.dataset.p;pick=null;$$('#pb [data-p]').forEach(function(q){q.setAttribute('aria-pressed',q===btn)});side(null);$$('#bp2_tb tr[data-p]').forEach(function(tr){tr.classList.toggle('dim',sel!=='all'&&tr.dataset.p!==sel)});$('#pb_say').innerHTML=sel==='all'?'전체 부품을 보고 있습니다.':'특허 <b>'+sel+'</b> 부품만 진하게 표시했어요. 아래 대응표(설계도 B)도 같이 걸러졌습니다.'}});
function hit(e){var b=cv.getBoundingClientRect(),mx=e.clientX-b.left,my=e.clientY-b.top,r=null;B.forEach(function(z){var q=pos(z,b.width,b.height);if(Math.abs(mx-q.X)<q.w/2&&Math.abs(my-q.Y)<q.h/2)r=z});return r}
cv.addEventListener('pointermove',function(e){hov=hit(e);cv.style.cursor=hov?'pointer':'default'});cv.addEventListener('click',function(e){pick=hit(e);side(pick)});
side(null);$('#pb_say').textContent='부품을 누르면 오른쪽 아래에 설명과 청구항 대응이 나옵니다.';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;t+=dt;x.fillStyle='#fff';x.fillRect(0,0,W,H);x.strokeStyle='rgba(30,85,200,.07)';for(var i=0;i<W;i+=16){x.beginPath();x.moveTo(i+.5,0);x.lineTo(i+.5,H);x.stroke()}for(var j=0;j<H;j+=16){x.beginPath();x.moveTo(0,j+.5);x.lineTo(W,j+.5);x.stroke()}
 var lh=(H-60)/4;LAY.forEach(function(l,i){x.fillStyle=i%2?'rgba(30,85,200,.03)':'rgba(30,85,200,.06)';x.fillRect(0,34+lh*i,W,lh);T(x,l,8,34+lh*i+12,{s:11,b:1,c:C.info})});
 rr(x,W-230,H-24,222,20,0,'#fff',C.info);T(x,'도면 RN-00 · 로보 뉴스룸 구성도 · 가상',W-119,H-14,{a:'center',s:10,c:C.info});
 E.forEach(function(e){var a=B.filter(function(z){return z.id===e[0]})[0],b=B.filter(function(z){return z.id===e[1]})[0],A=pos(a,W,H),Bq=pos(b,W,H),act=on(a)&&on(b);x.globalAlpha=act?1:.15;var c=e[2]==='img2'?C.stain:e[2]==='guard'?C.eye:'#7c8fb0';x.strokeStyle=c;x.lineWidth=e[2]?2.5:1.5;x.setLineDash(e[2]==='guard'?[6,4]:[4,4]);x.lineDashOffset=-t*20;x.beginPath();var y1=A.Y+(Bq.Y>A.Y?A.h/2:Bq.Y<A.Y?-A.h/2:0),y2=Bq.Y-(Bq.Y>A.Y?Bq.h/2:Bq.Y<A.Y?-Bq.h/2:0);x.moveTo(A.X,y1);x.bezierCurveTo(A.X,(y1+y2)/2,Bq.X,(y1+y2)/2,Bq.X,y2);x.stroke();x.setLineDash([]);x.globalAlpha=1});
 B.forEach(function(b){var q=pos(b,W,H),a=on(b);x.globalAlpha=a?1:.22;var c=col(b);rr(x,q.X-q.w/2,q.Y-q.h/2,q.w,q.h,8,(hov===b||pick===b)?'#fff8e6':'#fff',c,(pick===b)?3:2);T(x,b.l,q.X,q.Y-7,{a:'center',s:12,b:1,c:c});T(x,b.s,q.X,q.Y+10,{a:'center',s:10,c:C.muted});
  b.p.forEach(function(n,k){var pc=PAT.filter(function(p){return p.n===n})[0].c;rr(x,q.X-q.w/2+4+k*24,q.Y-q.h/2-9,22,14,4,pc);T(x,n,q.X-q.w/2+15+k*24,q.Y-q.h/2-2,{a:'center',s:9,b:1,c:'#fff'})});
  if(b.ml){rr(x,q.X+q.w/2-26,q.Y-q.h/2-9,24,14,4,'#fff',C.info);T(x,'ML',q.X+q.w/2-14,q.Y-q.h/2-2,{a:'center',s:9,b:1,c:C.info})}x.globalAlpha=1});
});})();
/* ── 설계도 C ── */
(function(){var cv=$('#pm_cv'),sel='fnn',t=0;
var MOD=[['01 평가 지수','fnn'],['02 연결망·지표','lstm tf'],['03 이상 탐지','ae rnn'],['04 폭염 모델','cnn lstm'],['05 그림 추천','tf cnn gan']];
var ML=[['fnn','FNN','01_fnn',1],['lstm','LSTM·GRU','04_lstm',0],['tf','Transformer','09_transformer',0],['ae','오토인코더','06_autoencoder',1],['rnn','RNN','03_rnn',1],['cnn','CNN','02_cnn',0],['gan','GAN (예비)','08_gan',1]];
var ORIG={'02|lstm':1,'02|tf':1,'05|tf':1,'05|cnn':1};
function pick(m){sel=m;$$('#pm [data-m]').forEach(function(q){q.setAttribute('aria-pressed',q.dataset.m===m)});$$('.mlc').forEach(function(c){c.classList.toggle('on',c.dataset.m===m)});var mods=MOD.filter(function(r){return r[1].split(' ').indexOf(m)>=0}).map(function(r){return r[0]});var M=ML.filter(function(r){return r[0]===m})[0];
 $('#pm_say').innerHTML='<b>'+M[1]+'</b>이(가) 들어가는 자리: '+mods.join(', ')+'. 안쪽 구조는 <a href="__DL__'+M[2]+'.html" target="_blank" rel="noopener">딥러닝 설계도면 연구실 · '+M[1]+' 도면</a>에서 이어 볼 수 있어요.'}
$$('#pm [data-m]').forEach(function(b){b.onclick=function(){pick(b.dataset.m)}});
cv.addEventListener('click',function(e){var b=cv.getBoundingClientRect(),my=e.clientY-b.top,mx=e.clientX-b.left;if(mx>b.width*0.55&&my<230){var i=Math.floor((my-18)/30);if(ML[i])pick(ML[i][0])}});
pick('fnn');
function net(x,X,Y,W,H){x.save();x.translate(X,Y);var c=C.info;
 if(sel==='fnn'){var L=[4,8,1];L.forEach(function(n,i){for(var k=0;k<n;k++){var px=W*(.15+i*.35),py=H*(k+1)/(n+1);if(i<2)for(var q=0;q<L[i+1];q++){var nx=W*(.15+(i+1)*.35),ny=H*(q+1)/(L[i+1]+1);var ph=(t*1.2-i*0.5)%1.5;x.strokeStyle='rgba(30,85,200,'+(0.1+0.5*Math.max(0,1-Math.abs(ph-0.5)))+')';x.beginPath();x.moveTo(px,py);x.lineTo(nx,ny);x.stroke()}x.fillStyle=i===2?C.gfp:c;x.beginPath();x.arc(px,py,7,0,7);x.fill()}});['명성·사건·파급력·테마','은닉 8','많이 읽힘?'].forEach(function(s,i){T(x,s,W*(.15+i*.35),H-2,{a:'center',s:10,c:C.muted})})}
 else if(sel==='lstm'||sel==='rnn'){var n=6;for(var k=0;k<n;k++){var px=W*(k+.5)/n,py=H*.5,on=Math.floor(t*2)%n===k;rr(x,px-22,py-18,44,36,8,on?'#e6eefb':'#fff',c,2);T(x,sel==='lstm'?'게이트':'h',px,py,{a:'center',s:10,b:1,c:c});if(k<n-1)arrow(x,px+22,py,px+W/n-22,py,c,1.5);if(sel==='lstm'){x.strokeStyle=C.gfp;x.lineWidth=2;x.beginPath();x.moveTo(px-22,py-26);x.lineTo(px+22,py-26);x.stroke()}arrow(x,px,H*.92,px,py+18,C.muted,1);T(x,'D'+(k+1),px,H-2,{a:'center',s:10,c:C.muted})}if(sel==='lstm')T(x,'초록 = 오래 기억하는 길(셀 상태)',4,10,{s:10,c:C.gfp});T(x,'날짜 순서대로 읽기 →',W-4,10,{a:'right',s:10,c:C.muted})}
 else if(sel==='tf'){var w=['가상','화폐','거래','급감'];w.forEach(function(s,k){var px=W*(k+.5)/4;rr(x,px-26,H*.7,52,24,6,'#fff',c);T(x,s,px,H*.7+12,{a:'center',s:11,b:1})});var a=Math.floor(t)%4;w.forEach(function(s,k){if(k===a)return;var px=W*(a+.5)/4,qx=W*(k+.5)/4,wt=(a===0&&k===1)||(a===1&&k===0)?1:0.3;x.strokeStyle='rgba(155,63,181,'+wt+')';x.lineWidth=1+wt*4;x.beginPath();x.moveTo(px,H*.7);x.quadraticCurveTo((px+qx)/2,H*.7-60*Math.abs(k-a)/2-20,qx,H*.7);x.stroke()});T(x,'한 단어가 모든 단어를 동시에 봄 (굵을수록 주목)',4,10,{s:10,c:C.stain})}
 else if(sel==='ae'){var L=[6,3,1.2,3,6];L.forEach(function(n,i){var px=W*(.1+i*.2),h=H*.12*n;rr(x,px-14,H/2-h/2,28,h,6,i===2?'#f6ecfa':'#fff',i===2?C.stain:c,2);if(i<4)arrow(x,px+14,H/2,px+W*.2-14,H/2,C.muted,1)});var err=0.15+0.35*Math.max(0,Math.sin(t*1.5));T(x,'평소 패턴 → 압축 → 복원',4,10,{s:10,c:C.muted});T(x,'재구성 오차 '+err.toFixed(2)+(err>0.4?' → 수상!':''),W-4,H-4,{a:'right',s:11,b:1,c:err>0.4?C.eye:C.gfp})}
 else if(sel==='cnn'){var g=8,cs=Math.min(W*.4,H*.9)/g;for(var i=0;i<g;i++)for(var j=0;j<g;j++){var y=50+22*Math.sin(i*.7+j*.6);x.fillStyle=y>=68?'#c9302c':y>=58?'#e07b1a':y>=48?'#e3c341':'#6dbb7c';x.fillRect(4+i*cs,4+j*cs,cs-1,cs-1)}var fx=Math.floor(t*2)%(g-2),fy=Math.floor(t*2/(g-2))%(g-2);x.strokeStyle=C.info;x.lineWidth=3;x.strokeRect(4+fx*cs,4+fy*cs,cs*3,cs*3);arrow(x,4+g*cs+10,H/2,W*.62,H/2,C.info,2);rr(x,W*.64,H*.25,W*.3,H*.5,8,'#e6eefb',C.info);T(x,'특징 지도 → 위험 점수',W*.79,H*.5,{a:'center',s:11,b:1,c:C.info});T(x,'3×3 필터가 지도를 훑음',4,H-2,{s:10,c:C.muted,bl:'bottom'})}
 else if(sel==='gan'){rr(x,W*.05,H*.3,W*.3,H*.4,8,'#fff',C.gfp,2);T(x,'생성기',W*.2,H*.5,{a:'center',b:1,c:C.gfp});rr(x,W*.65,H*.3,W*.3,H*.4,8,'#fff',C.eye,2);T(x,'감별기',W*.8,H*.5,{a:'center',b:1,c:C.eye});var p=(t*.8)%1;x.fillStyle=C.stain;x.fillRect(lerp(W*.35,W*.65,p)-6,H*.5-6,12,12);arrow(x,W*.65,H*.75,W*.35,H*.75,C.eye,1.5);T(x,'진짜 같나?',W*.5,H*.88,{a:'center',s:10,c:C.eye});T(x,'예비 기능 · 사람 검수 필수',4,10,{s:10,c:C.amber})}
 x.restore()}
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;t+=dt;grid(x,W,H);stamp(x,W,'가상 제품 설계');var mx0=W*.08,mx1=W*.6;
 MOD.forEach(function(m,i){var Y=30+i*36;var act=m[1].split(' ').indexOf(sel)>=0;rr(x,mx0,Y-13,W*.3,26,6,act?'#e6eefb':'#fff',act?C.info:C.rule,act?2:1);T(x,m[0],mx0+10,Y,{s:12,b:1,c:act?C.info:C.muted})});
 ML.forEach(function(m,i){var Y=30+i*30;var act=m[0]===sel;rr(x,mx1,Y-12,W*.3,24,6,act?'#e6eefb':'#fff',act?C.info:C.rule,act?2:1);T(x,m[1],mx1+10,Y,{s:12,b:1,c:act?C.info:C.muted});T(x,'도면 '+m[2].slice(0,2)+' ↗',mx1+W*.3-8,Y,{a:'right',s:10,c:C.muted})});
 MOD.forEach(function(m,i){m[1].split(' ').forEach(function(k){var j=ML.map(function(r){return r[0]}).indexOf(k),y1=30+i*36,y2=30+j*30,act=k===sel,o=ORIG[m[0].slice(0,2)+'|'+k];x.globalAlpha=act?1:.25;x.strokeStyle=o?C.gfp:C.amber;x.lineWidth=act?3:1.5;x.beginPath();x.moveTo(mx0+W*.3,y1);x.bezierCurveTo(W*.5,y1,W*.5,y2,mx1,y2);x.stroke();x.globalAlpha=1})});
 T(x,'초록 선 = 원문이 ML·DL 자리를 둔 곳 · 주황 선 = 제품 설계 선택',mx0,H*.57-6,{s:11,c:C.muted});
 rr(x,mx0,H*.57,W*.84,H*.4,10,'#fff',C.info,1.5);net(x,mx0+12,H*.57+8,W*.84-24,H*.4-16);
});})();
'''.replace('__PAT__', PATJS).replace('__DL__', DL)

quizd = {
 'q1': {'q': '운영 화면에서 "노드 공격"을 넣었을 때 주로 반응하는 모듈은?', 'o': ['01 주식 기사', '03 블록체인 경비원', '05 그림 추천'], 'a': 1, 'why': '노드 패턴의 임계값 초과를 보는 03 모듈이 이상 징후를 잡고 경보 채널로 보안 위험 메시지를 보냅니다.'},
 'q2': {'q': '대응표에서 "제품 설계 선택"으로 표시된 것은?', 'o': ['01 평가 지수의 네 가지 재료', '04 피해 모델에 CNN과 GRU를 쓰는 것', '03 보안 위험 메시지 전송'], 'a': 1, 'why': '04 원문은 Y = f(X₁, X₂, X₃)의 모양을 정하지 않았습니다. CNN·GRU는 이 가상 제품이 정한 설계입니다.'},
 'q3': {'q': '16×10 구역 폭염 지도처럼 격자 모양 입력에 가장 먼저 떠올릴 모델은?', 'o': ['CNN', 'GAN', 'RNN'], 'a': 0, 'why': '격자·그림처럼 이웃끼리 관계가 있는 입력은 필터로 훑는 CNN이 기본입니다. 딥러닝 설계도면 연구실 02 CNN 도면에서 구조를 이어 볼 수 있어요.'},
}

P = 'lab:'
kgn = [
 node(P+'product/robo-newsroom', 'Concept', '로보 뉴스룸(가상 제품)', 'Robo Newsroom (fictional product)', PG, '#console', '특허 5건을 모듈 다섯 개로 묶은 가상 데이터 뉴스 서비스.'),
 node(P+'concept/system-architecture', 'Concept', '시스템 구성도(수집·분석·생성·배포)', 'system architecture', PG, '#bp1', '제품을 네 층으로 나누고 부품마다 특허 꼬리표를 단 설계도.'),
 node(P+'concept/patent-component-map', 'Concept', '특허 요소 → 제품 부품 대응표', 'patent-to-component mapping', PG, '#bp2', '청구항 요소마다 제품 부품과 원문 근거/설계 선택을 나눈 표.'),
 node(P+'concept/input-shape-model-choice', 'Concept', '입력 모양에 따른 모델 고르기', 'model choice by input shape', PG, '#bp3', '표는 FNN, 순서는 RNN·LSTM·GRU, 격자·그림은 CNN, 평소 학습은 오토인코더, 문맥은 Transformer.'),
 node(P+'method/fnn', 'Method', 'FNN(순방향 신경망)', 'feedforward neural network', PG, '#ml-fnn', '평가 지수 비율 학습 자리.', domain=('ml',)),
 node(P+'method/lstm-gru', 'Method', 'LSTM·GRU', 'LSTM / GRU', PG, '#ml-lstm', '뉴스 반응 시계열로 변동성 지표를 내는 자리.', domain=('ml',)),
 node(P+'method/transformer', 'Method', 'Transformer', 'Transformer', PG, '#ml-tf', '문맥으로 키워드·방향성 단어를 가리는 공용 문장 분석기.', domain=('ml',)),
 node(P+'method/autoencoder', 'Method', '오토인코더', 'autoencoder', PG, '#ml-ae', '재구성 오차로 노드 이상을 보조 탐지하는 자리.', domain=('ml',)),
 node(P+'method/cnn', 'Method', 'CNN', 'convolutional neural network', PG, '#ml-cnn', '폭염 격자 지도와 유해 그림 분류 자리.', domain=('ml',)),
 node(P+'method/gan', 'Method', 'GAN(예비)', 'GAN (optional)', PG, '#ml-gan', '어울리는 그림이 없을 때의 예비 생성 기능. 사람 검수 필수.', domain=('ml',), conf='mid'),
 node(P+'limit/design-vs-patent', 'Limitation', '설계 선택은 특허 범위가 아니다', 'design choices are not claimed', PG, '#bp2', '모델 종류 등 제품을 위해 정한 내용은 특허가 보호하지 않는다.'),
]
kge = [
 edge(P+'concept/system-architecture', 'partOf', P+'product/robo-newsroom', '#bp1'),
 edge(P+'concept/patent-component-map', 'partOf', P+'product/robo-newsroom', '#bp2'),
 edge(P+'concept/input-shape-model-choice', 'prerequisiteOf', P+'method/fnn', '#bp3'),
 edge(P+'concept/input-shape-model-choice', 'prerequisiteOf', P+'method/lstm-gru', '#bp3'),
 edge(P+'concept/input-shape-model-choice', 'prerequisiteOf', P+'method/cnn', '#bp3'),
 edge(P+'concept/input-shape-model-choice', 'prerequisiteOf', P+'method/autoencoder', '#bp3'),
 edge(P+'concept/input-shape-model-choice', 'prerequisiteOf', P+'method/transformer', '#bp3'),
 edge(P+'concept/patent-component-map', 'hasLimitation', P+'limit/design-vs-patent', '#bp2'),
 edge(P+'method/gan', 'relatedTo', P+'product/robo-newsroom', '#ml-gan'),
]
refs = [patent_ref('kr102135712', '주식 기사 생성 장치 및 방법', '10-2135712', '등록특허', 2020, '(주)엠로보', '발명자 안상선'),
        patent_ref('kr1020190134874', '로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법', '10-2618473', '등록특허', 2023, '특허권자 안상선', '발명자 안상선'),
        patent_ref('kr102555652', '블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법', '10-2555652', '등록특허', 2023, '안상선', '발명자 안상선'),
        patent_ref('kr1020200064428', '태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법', '10-2486672', '등록특허', 2023, '(주)엠로보', '발명자 안상선 외 5명'),
        patent_ref('kr1020220070170', '이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램', '10-2666665', '등록특허', 2024, '(주)엠로보', '발명자 6명(안상선 포함)'),
        {'id': 'dlblueprint01', 'type': 'webpage', 'title': '딥러닝 설계도면 연구실 01', 'author': [{'family': '안상선', 'given': ''}], 'issued': {'date-parts': [[2026]]}, 'URL': DL,
         'lab': {'work': 'lab:work/dlblueprint01', 'role': 'related', 'supports': [], 'locs': [], 'verified': {'title': True, 'author': True, 'year': False}}}]

PAGE = {
 'num': NUM, 'title': TITLE,
 'desc': '특허 5건(주식 기사·코인 뉴스·블록체인 이상 탐지·폭염 예측·이미지 추천)을 하나로 묶은 가상 서비스 「로보 뉴스룸」을 움직이는 운영 화면과 설계도 세 장(시스템 구성도, 특허 대응표, 머신러닝·딥러닝 설계도)으로 소개하고, 딥러닝 설계도면 연구실 01과 연결합니다.',
 'nav': [('why', '왜'), ('console', '운영 화면'), ('screens', '고객 화면'), ('bp1', '설계도 A'), ('bp2', '설계도 B'), ('bp3', '설계도 C'), ('outro', '정리'), ('kg', '색인')],
 'body': body, 'js': js, 'quiz': quizd,
 'footnote': '「로보 뉴스룸」은 설명을 위한 가상 제품이며 실제 출시 제품이나 사업 계획이 아닙니다. 특허 대응은 각 특허 공보 기준이고, 모델 종류 등 "제품 설계 선택"은 특허 원문에 없는 이 페이지의 설계입니다. 모든 데이터·화면·숫자는 가상입니다.',
 'kg': {'version': '1.0', 'page': PG, 'nodes': kgn, 'edges': kge}, 'refs': refs,
 'meta': meta_dict(TITLE, NUM, [P+'product/robo-newsroom', P+'concept/patent-component-map', P+'concept/input-shape-model-choice'], ['kr102135712', 'kr1020190134874', 'kr102555652', 'kr1020200064428', 'kr1020220070170', 'dlblueprint01']),
}
