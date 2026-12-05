# -*- coding: utf-8 -*-
# 04 태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법 (등록특허 10-2486672)
from lab import *

PG = '04_solar_heatwave'
NUM = '04'
TITLE = '햇빛 발전소가 알려 주는 폭염 — 태양광 데이터 폭염피해 예측 (등록특허 10-2486672)'

hero = hero_html(NUM, '햇빛 발전소가 알려 주는 폭염',
    '기온만으로는 "누가 얼마나 다칠지"를 알기 어렵습니다. 이미 곳곳에 있는 <b>태양광 발전소의 발전량</b>을 햇빛 에너지 측정기처럼 쓰고, 지역의 특징(도심·농촌·노인 주거)과 기상을 더해 <b>폭염 피해</b>를 미리 내다보는 장치입니다.',
    [('g', '등록특허 10-2486672'), ('', '출원 2018-11-29 · 등록 2023-01-05'), ('', '특허권자 (주)엠로보'), ('i', '발명자 안상선 외 5명 (M-Robo 연구진)'), ('a', '청구항 12개')],
    ['지역마다 태양광 발전량으로 폭염 강도를 계산하고, 기상 정보·지역 특징과 합쳐 피해 예측값을 만든 뒤 색깔 지도와 챗봇 메시지로 알립니다.',
     '기존 폭염 특보는 넓은 지역의 기온 위주라, 같은 날에도 쪽방촌·건설 현장·농가처럼 위험이 큰 곳을 따로 짚기 어려웠습니다.',
     '재난 알림, 취약 계층 돌봄 순서 정하기, 현장 작업 일정 조정처럼 "어디부터 챙길지" 정하는 일에 쓰입니다.'],
    [('GPS', '위성으로 위도·경도를 재는 위치 측정 장치'), ('kWh', '킬로와트시. 전기 에너지의 양'), ('챗봇', '정해진 질문에 자동으로 답하는 대화 프로그램')])

why = sec('why', '?', '왜 이런 장치가 필요했나', '상황: 같은 33℃라도 다치는 사람은 다르다', talk([
    ('doc', 'think', '폭염 특보가 내린 날, 시청 공무원이라면 어디부터 찾아가겠어요? 공원? 쪽방촌? 비닐하우스 농가?'),
    ('robo', 'wow', '기온이 제일 높은 곳부터! 온도계 숫자가 정답!'),
    ('fly', 'point', '원문 배경 기술은 바로 그 점을 짚어. 기상청 특보는 넓은 지역 기온과 열지수 위주라 장소별 체감 차이를 못 담고, 경보는 사후 조치에 가깝다고([0003]~[0005]).'),
    ('sia', 'think', '그럼 무엇을 더 봐야 해요?'),
    ('doc', 'board', '사람이 실제로 받는 <b>햇빛 에너지</b>, 그리고 <b>누가 사는 곳인지</b>입니다. 원문은 노년층이 폭염에 가장 취약하고, 농가는 고령자가 많고 야외 작업이 많아 피해가 크다고 적었어요([0031], [0047]).'),
]) + pair('같은 땡볕이라도 그늘 없는 운동장에서 뛰는 친구와 교실 안 친구는 다르다.', '기온 대신 직접적인 에너지 흡수량에 가까운 지표로 태양광 발전량을 쓰고, 지역 특징을 더해 피해를 예측한다([0044]~[0045]).', '이 특허에서는'))

big = sec('big', '◎', '큰 그림 — 예측 기계를 돌려 봅시다', '도면 1 블록도: 위치(120) · 기상(130) · 특징(140) · 폭염강도(150) → 피해모델(160) → 출력(170) · 챗봇(180)',
    '<div class="panel"><div class="ptitle">폭염피해 예측 시스템(100) — 데이터가 경고 문자가 되기까지</div><div class="cwrap"><canvas class="wide" id="pipe_cv" data-h="300" role="img" aria-label="위치·기상·지역 특징·태양광 데이터가 피해 모델로 모이고, 색깔 지도와 챗봇으로 나가는 흐름"></canvas></div>'
    '<div class="insight">네 갈래 데이터가 피해 모델(160)에서 만나 하나의 예측값이 됩니다. 네모를 누르면 해당 단계로 갑니다.</div></div>'
    '<div class="flow"><span class="s" data-go="#lv1">1 지역 정보</span><i>→</i><span class="s" data-go="#lv2">2 태양광 → 폭염 강도</span><i>→</i><span class="s" data-go="#lv3">3 피해 예측과 색깔 지도</span><i>→</i><span class="s" data-go="#lv4">4 챗봇 알림</span><i>→</i><span class="s" data-go="#claims">청구항 지도</span><i>→</i><span class="s" data-go="#duel">대결</span></div>'
    '<p class="note">개념정리: 어디에 누가 사나(1) → 그곳에 햇빛 에너지가 얼마나 쏟아지나(2) → 둘을 합쳐 피해를 점수로(3) → 점수를 사람에게 말로 전한다(4).</p>')

lv1 = step('lv1', '1', '지역 정보 — 어디에, 누가, 어떻게 사나', '설정: 위치·기상·특징 정보 수집 · 청구항 1·3·4',
    talk([
        ('doc', 'think', '먼저 지역 지도를 겹겹이 쌓습니다. 위치, 기상, 그리고 지역 특징.'),
        ('robo', 'happy', '지역 특징은 인구수 하나면 충분해!'),
        ('fly', 'point', '청구항 3은 도심 지역, 농촌 지역, 노인 주거 지역, 전력 사용량을 들어. 청구항 4는 도심을 더 잘게 — 건물 높이와 도로 너비 비율, 녹지, 불투수 피복의 열 방출량까지.'),
        ('moa', 'think', '불투수 피복이 뭐예요?'),
        ('doc', 'front', '빗물이 스며들지 못하는 아스팔트·콘크리트 바닥이에요. 낮에 열을 머금었다가 밤에 내뿜어서 도시를 더 덥게 만듭니다(열섬).'),
    ]) +
    why_math('<p><b>문제 상황:</b> 같은 시·구 안에서도 아스팔트 밀집 지역과 공원, 노인 주거지와 학교 주변은 위험이 다릅니다.</p><p><b>해법:</b> 위도·경도로 지역을 정하고(위치정보 검출부 120), 그 지역의 기상(일사·최고 기온, 130)과 특징 정보(140)를 함께 모읍니다.</p><p class="easy">쉽게 말하면: 동네 지도 위에 "덥게 만드는 바닥" 투명지, "취약한 분들이 사는 곳" 투명지를 겹쳐 보는 것.</p>',
             say('asst', 'shock', '이렇게 단위가 다른 정보를 어떻게 한 지도에 올려요?') + '<p><b>학교 수학으로 보면:</b> 비율과 백분율(0~100으로 맞추기).</p><div class="eq">맞춘 값 = (<b>그 구역 값</b> − <em>최솟값</em>) ÷ (<i>최댓값</i> − <em>최솟값</em>) × 100</div>'
             '<p><b>숫자로 한 번 해 보기:</b> 구역별 노인 인구 비율이 최소 5%, 최대 35%일 때, 어떤 구역이 23%면 (23 − 5) ÷ (35 − 5) × 100 = <b>60점</b>.</p>' + say('asst', 'spark', '모두 0~100점으로 맞추면 투명지를 겹쳐도 비교가 되겠네요!')) +
    pair('학교 안전 지도에 "공사장", "통학로", "보건실 거리"를 색연필로 겹쳐 그리기.', '도심·농촌·노인 주거·전력 사용량, 건물 높이와 도로 너비 비율, 불투수 피복 열 방출량 같은 지역 특징을 모은다(청구항 3·4).', '이 특허에서는') +
    panel('p1', '실험 1 · 가상 도시 겹쳐 보기 (구역을 눌러 보세요)', '<div class="group"><span class="glabel">투명지</span>' + btn('불투수 바닥', 'tog', 'data-l="0" aria-pressed="true"') + btn('농가', 'tog', 'data-l="1" aria-pressed="false"') + btn('노인 주거', 'tog', 'data-l="2" aria-pressed="false"') + btn('전력 사용량', 'tog', 'data-l="3" aria-pressed="false"') + btn('녹지', 'tog', 'data-l="4" aria-pressed="false"') + '</div>', 320, aria='가로 16, 세로 10 구역의 가상 도시 지도. 고른 투명지의 값이 색 진하기로 보인다.') +
    explain('풀이', '<p>네모 하나가 한 구역입니다. 색이 진할수록 그 투명지의 값(0~100점)이 큽니다.</p><p>"불투수 바닥"과 "노인 주거"를 번갈아 보세요. 도심 한가운데와 도시 가장자리 일부에 둘 다 높은 구역이 있습니다. 그런 곳이 폭염 피해에 특히 약합니다.</p><p>업무에서는: 지역 특징 자료는 대부분 공공 데이터로 받을 수 있어, 새 장비 없이도 지도를 만들 수 있습니다.</p>') +
    lim('지역 특징은 "누가 약한가"는 알려 주지만 "오늘 얼마나 더운가"는 모릅니다. 그날의 열 에너지를 재는 값이 필요합니다.') +
    code([('(v - v.min()) / (v.max() - v.min()) * 100', '0~100점으로 맞추기'), ('gdf.overlay(layers)', '여러 지도 정보를 겹치기')]) + quiz('q1'))

lv2 = step('lv2', '2', '태양광 발전량 → 폭염 강도', '방법: 시간대별 가중 합 · 폭염강도 산출부(150) · 청구항 1·2·10',
    talk([
        ('doc', 'judge', '이 특허의 가장 독특한 생각입니다. 폭염의 세기를 온도계 대신 <b>태양광 발전소</b>로 잽니다.'),
        ('robo', 'wow', '발전소가 온도계라고? 말도 안 돼!'),
        ('fly', 'arms', '말이 돼. 원문 [0045]: 온열 피해나 농작물 화상은 일조량·기온보다 <b>직접 흡수한 에너지량</b>으로 재는 게 더 정확한데, 측정 장비는 비싸고 관리가 어려워. 태양광 시설은 이미 관리되고 있고 시간대별 발전량이 공공 데이터로 나와.'),
        ('asst', 'shock', '이미 있는 걸 측정기로 재활용하는 거군요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 에너지 흡수량을 직접 재려면 장비를 새로 깔고 계속 관리해야 합니다.</p><p><b>해법:</b> 공공 데이터 포털의 태양광 발전량을 실시간으로 모아(청구항 2), 계절·월·요일·날짜·하루 중 시간대별로 <b>가중치</b>를 주어 폭염 강도를 계산합니다([0040]).</p><p class="easy">쉽게 말하면: 동네 곳곳의 태양광 패널이 "오늘 햇빛 얼마나 셌나"를 대신 적어 주는 일기장.</p>',
             say('asst', 'shock', '시간대별 가중치는 왜 붙여요?') + '<p><b>학교 수학으로 보면:</b> 가중 평균·합(시그마 Σ).</p><div class="eq">폭염 강도 X<sub>1</sub> = Σ ( <em>시간대 가중치</em> × <b>그 시간 발전량</b> )</div>'
             '<table class="tb"><tr><th>조각</th><th>읽는 법 · 뜻</th></tr><tr><td>Σ</td><td>"시그마" — 여러 개를 모두 더하라는 뜻</td></tr><tr><td>시간대 가중치</td><td>사람이 밖에서 가장 위험한 한낮일수록 크게</td></tr></table>'
             '<p><b>숫자로 한 번 해 보기</b> (네 시각만): 11시 300kWh × 0.8 = 240, 13시 420 × 1.0 = 420, 15시 380 × 1.0 = 380, 17시 150 × 0.6 = 90. 모두 더하면 <b>1,130</b>. 구름 낀 날 발전량이 절반이면 약 565로 떨어집니다.</p>'
             '<p class="note">가중치 0.8·1.0·0.6은 이 페이지의 예시값입니다. 원문은 시간대별 개별 가중치를 준다는 것까지 적었습니다.</p>' + say('asst', 'spark', '같은 햇빛이라도 한낮 것을 더 무겁게 세는 거군요!')) +
    pair('하루 동안 운동장에 세워 둔 물통이 얼마나 데워졌는지로 "오늘 햇빛 세기"를 재기.', '공공 데이터의 지역별 태양광 발전량에 시간대 가중치를 곱해 더한 값을 폭염 강도 정보로 쓴다([0039]~[0040]).', '이 특허에서는') +
    talk([('robo', 'calc', '구름 막대를 0으로! 발전량 최대! 폭염 강도 최대! 신난다!'), ('fly', 'magnify', '신날 일이 아니야. 그 숫자가 곧 사람이 받는 열이야. 그리고 달을 12월로 바꿔 봐.')]) +
    panel('p2', '실험 2 · 해가 지나가는 하루, 패널이 적는 일기', rng_in('p2_m', '달', 1, 12, 8, 1, '월') + rng_in('p2_c', '구름', 0, 9, 1, 1, '/10') + btn('▶ 하루 재생', 'primary', 'id="p2_go"'), 300, aria='해가 동쪽에서 서쪽으로 움직이고, 시간대별 발전량 막대와 가중치를 곱한 값이 쌓인다',
          kpis=[('p2_k1', '하루 발전량', 'a'), ('p2_k2', '가중 합 = 폭염 강도', 'r'), ('p2_k3', '한낮(12~16시) 몫', 'm'), ('p2_k4', '폭염 강도 단계', 'g')]) +
    explain('풀이', '<p>노란 막대가 시간별 발전량, 그 위 빨간 막대가 가중치를 곱한 몫입니다. 빨간 몫을 모두 더한 것이 폭염 강도입니다.</p><p>8월·맑음이면 한낮 몫이 크게 쌓이고, 12월이나 구름이 많으면 줄어듭니다. 원문이 계절·월·시간대 가중치를 둔 이유가 여기 있어요.</p><p>업무에서는: "새 센서를 사기 전에, 이미 공개된 데이터로 대신 잴 수 있나?"를 먼저 묻는 습관이 비용을 줄입니다.</p>') +
    lim('발전량은 패널 고장·청소 상태·설치 각도의 영향도 받습니다. 또 발전소가 없는 지역은 가까운 지역 값으로 대신해야 합니다. 원문도 태양광 발전량과 폭염 피해가 "양의 관계가 있는 것으로 판단된다"고 조심스럽게 적었습니다([0046]).') +
    code([('w = weights[month][hour]', '달·시간대 가중치'), ('X1 = (w * kwh).sum()', '가중 합 = 폭염 강도')]) + quiz('q2'))

lv3 = step('lv3', '3', '피해 예측과 색깔 지도 — Y = f(X₁, X₂, X₃)', '방법: 피해모델 생성부(160) · 출력부(170) · 청구항 1·6·7·12 · 수학식 1',
    talk([
        ('doc', 'think', '이제 세 가지를 합칩니다. X₁ 폭염 강도, X₂ 지역 특징, X₃ 기상 정보. 원문 수학식 1이 바로 Y = f(X₁, X₂, X₃)예요.'),
        ('robo', 'happy', 'Y가 피해! 셋 다 크면 피해도 크다! 끝!'),
        ('fly', 'point', '방향은 맞아. 근데 f를 어떻게 정하느냐가 일이야. 원문은 f의 모양을 정하지 않았어. 여기서는 가장 단순한 가중 합으로 보자.'),
        ('sia', 'think', '그 숫자를 사람들이 어떻게 봐요?'),
        ('doc', 'front', '청구항 6: 색상을 구분해 화면에 표시합니다. 위험 지도죠.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 햇빛이 세도 아무도 안 사는 곳은 피해가 작고, 햇빛이 보통이어도 취약 계층이 많은 곳은 피해가 큽니다.</p><p><b>해법:</b> 세 정보를 하나의 피해 예측값 Y로 합치고, 구역마다 색으로 칠해 보여 줍니다([0041]~[0049]).</p><p><b>근거 데이터:</b> 원문 [0046]은 2014→2015년 온열질환자 561명 → 1,056명(약 88% 증가), 온열 사망자 1명 → 11명, 폭염일수 2.7일 증가, 태양광 에너지 약 9.9% 증가를 함께 들어 둘 사이에 양의 관계가 있다고 봤습니다.</p><p class="easy">쉽게 말하면: "얼마나 덥나 × 누가 사나 × 오늘 날씨"를 합친 위험 온도계를 구역마다 세우는 것.</p>',
             say('asst', 'shock', 'Y = f(X₁, X₂, X₃)… 아래 작은 숫자 1, 2, 3은 뭐예요?') + '<p><b>학교 수학으로 보면:</b> 일차식(여러 변수의 가중 합).</p><table class="tb"><tr><th>조각</th><th>읽는 법 · 뜻</th></tr><tr><td>X₁</td><td>"엑스 일" — 폭염 강도(태양광)</td></tr><tr><td>X₂</td><td>"엑스 이" — 지역 특징(취약성)</td></tr><tr><td>X₃</td><td>"엑스 삼" — 기상 정보</td></tr><tr><td>Y</td><td>폭염 피해 예측값</td></tr></table>'
             '<p class="mono">이 페이지의 예시: Y = 0.5 × X₁ + 0.3 × X₂ + 0.2 × X₃ (모두 0~100점)</p>'
             '<p><b>숫자로 한 번 해 보기:</b> X₁ = 80, X₂ = 70, X₃ = 60이면 0.5×80 + 0.3×70 + 0.2×60 = 40 + 21 + 12 = <b>73점</b> → "경고" 색. 같은 날 X₂가 20인 구역은 40 + 6 + 12 = 58점 → "주의".</p>' + say('asst', 'spark', '같은 햇빛 아래서도 사는 사람에 따라 색이 달라지네요!')) +
    pair('같은 비 예보라도 반지하 집과 언덕 위 집에 다른 안내문을 보내는 것.', '폭염 강도·지역 특징·기상 정보로 구역별 피해 예측값을 만들고 색상을 구분해 표시한다(청구항 1·6).', '이 특허에서는') +
    talk([('robo', 'wow', '시간을 14시로 돌리면 지도가 새빨개질 거야!'), ('fly', 'magnify', '좋아, 근데 새빨간 구역이 기온이 제일 높은 곳과 같은지 꼭 비교해 봐. 다를걸.')]) +
    panel('p3', '실험 3 · 시간대별 폭염 피해 색깔 지도', rng_in('p3_h', '시각', 6, 20, 14, 1, '시') + rng_in('p3_w', '취약성 비중', 0, 6, 3, 1) + btn('▶ 하루 재생', 'primary', 'id="p3_go"'), 320,
          extra='<div class="cwrap"><canvas class="wide" id="p3_bar" data-h="170" role="img" aria-label="원문에 적힌 2014년과 2015년 온열질환자·사망자 비교 막대"></canvas></div>', aria='가상 도시 구역이 피해 예측값에 따라 초록·노랑·주황·빨강으로 칠해진다',
          kpis=[('p3_k1', '경고(빨강) 구역', 'r'), ('p3_k2', '주의(주황) 구역', 'a'), ('p3_k3', '가장 위험한 구역', 'm'), ('p3_k4', '그 구역의 기온 순위', 'g')]) +
    explain('풀이', '<p>네 가지 색은 피해 예측값 구간입니다(48 미만 초록, 48~58 노랑, 58~68 주황, 68 이상 빨강). 시각을 바꾸면 햇빛 에너지가 바뀌어 지도 전체 색이 달라집니다.</p><p>"취약성 비중"을 올리면 노인 주거·농가 구역이 더 빨리 빨개집니다. 비율 하나에 지도가 달라지니, 비율은 실제 피해 기록으로 맞춰야 해요.</p><p>아래 막대는 원문에 적힌 실제 숫자입니다(2014년 대비 2015년).</p>') +
    aicheck(say('robo', 'happy', '빨간 구역이 0개야! 오늘은 폭염 걱정 끝!') + '<p><b>확인 질문:</b> ① 지금 시각이 아침 6시나 저녁 8시는 아닌가? ② 색 구간(68점 이상 = 빨강)은 누가 어떤 근거로 정했나? ③ 발전소가 고장 나 발전량이 0으로 들어온 건 아닌가? 숫자가 "너무 좋을 때"도 확인이 필요합니다.</p>') +
    lim('예시 공식의 비율(0.5·0.3·0.2)은 이 페이지가 정한 값입니다. 실제로는 과거 온열질환자 기록과 맞춰 보며(회귀 분석 등) 정해야 하고, 원문도 해외 사례 데이터로 지표를 고도화할 수 있다고 적었습니다([0048]).') +
    code([('Y = .5*X1 + .3*X2 + .2*X3', '세 정보를 합친 피해 예측값'), ("pd.cut(Y, [0,48,58,68,100])", '색 구간 나누기')]) + quiz('q3'))

lv4 = step('lv4', '4', '챗봇 알림 — 숫자를 말로, 버튼 하나로', '방법: 챗봇 구동부(180) · 통신부(110) · 종속항 · 도면 9~13',
    talk([
        ('doc', 'think', '지도는 공무원에게 좋지만, 할머니 할아버지께는 문자 한 통이 더 빠릅니다. 마지막 단계는 챗봇이에요.'),
        ('robo', 'happy', '챗봇이면 아무 질문이나 다 받아 주는 거지? 똑똑하게!'),
        ('fly', 'point', '원문 [0052]은 반대로 갔어. 폭염 챗봇은 물어볼 내용이 대부분 정해져 있으니 <b>버튼을 누르는 형태</b>로 만든다고. "폭염 피해 예상 지역은?", "오늘 날씨는?", "오늘 주의 사항".'),
        ('moa', 'cheer', '버튼이면 휴대폰이 서툰 분들도 쉽게 쓰겠어요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 예측값이 있어도 사람에게 전달되지 않으면 피해를 막지 못합니다.</p><p><b>해법:</b> 피해 예측에 맞는 예방 메시지를 만들고(챗봇 구동부, 종속항), 통신부로 보냅니다. 문장은 로봇 저널리즘 기술로 데이터를 다시 글로 엮습니다([0050]). 대피 시설(지하도 등) 정보도 함께 줍니다([0053]).</p><p class="easy">쉽게 말하면: 엘리베이터 버튼처럼 누르면 정해진 층(답)으로 가는 안내 로봇.</p>',
             say('asst', 'shock', '어떤 메시지를 보낼지는 어떻게 정해요?') + '<p><b>학교 수학으로 보면:</b> 조건문(경우 나누기)과 구간.</p><div class="eq">만약 Y ≥ 68 → <b>경고 메시지</b> · 58 ≤ Y &lt; 68 → <em>주의 메시지</em> · 그 밖 → <i>정보 메시지</i></div>'
             '<p><b>숫자로 한 번 해 보기:</b> 내 구역 Y = 73 → 73 ≥ 68이므로 경고: "오후 2~4시 외출 자제, 가장 가까운 무더위 쉼터 ○○" 형태로 보냅니다.</p>' + say('asst', 'spark', '숫자 구간이 곧 문장 선택 규칙이군요!')) +
    pair('엘리베이터 버튼, 자판기 버튼처럼 고를 것이 정해진 곳에서는 버튼이 가장 빠르다.', '정해진 질문 버튼에 피해 예측 결과로 만든 답 메시지를 보내고, 대피 장소도 안내한다(도면 9~13).', '이 특허에서는') +
    panel('p4', '실험 4 · 폭염 챗봇 (버튼을 눌러 보세요)', rng_in('p4_cell', '내 구역 번호', 1, 160, 88) + '<span class="note">구역 번호는 실험 3 지도의 왼쪽 위부터 오른쪽으로 센 번호입니다.</span>', 220,
          extra='<div class="ctrl" id="p4_btns">' + btn('폭염 피해 예상 지역은?', '', 'data-q="0"') + btn('오늘 날씨는?', '', 'data-q="1"') + btn('오늘 주의 사항', '', 'data-q="2"') + btn('가까운 대피 장소', '', 'data-q="3"') + '</div><div class="art" id="p4_chat" aria-live="polite"><p class="note">버튼을 누르면 챗봇이 답합니다.</p></div>',
          aria='내 구역과 가장 가까운 대피 시설까지의 길을 보여 주는 작은 지도') +
    explain('풀이', '<p>챗봇의 답은 실험 3의 같은 지도·같은 시각에서 계산된 숫자로 채워집니다. 내 구역 번호를 바꾸면 답과 대피 장소가 달라집니다.</p><p>위 작은 지도의 초록 점이 대피 시설(지하도·쉼터 예시), 점선이 가장 가까운 길입니다.</p><p>업무에서는: 알림 문장은 "무엇을·언제·어디로"가 한 문장에 들어가야 행동으로 이어집니다.</p>') +
    lim('버튼형 챗봇은 쉬운 대신 예상하지 못한 질문에는 답하지 못합니다. 또 휴대폰이 없는 분들은 이웃·복지사 같은 사람의 연결이 여전히 필요합니다.') +
    code([("msg = WARN if Y >= 68 else CAUTION if Y >= 58 else INFO", '구간에 따라 문장 고르기'), ('min(shelters, key=dist)', '가장 가까운 대피 시설')]) + quiz('q4'))

claims = sec('claims', '§', '청구항 지도 — 이 특허가 지키는 것', '등록 공보 기준: 청구항 12개 (독립항 1·7)', talk([
    ('sia', 'think', '등록 과정에서 바뀐 게 있어요?'),
    ('doc', 'board', '심사 중 거절 이유를 받고 보정을 거쳐 2023년 1월에 등록됐어요. 시스템(1)과 방법(7)이 독립항이고, 나머지는 공공 데이터 실시간 수집, 지역 특징, 도심 세부 정보, 챗봇, 색상 표시를 구체화합니다.'),
]) + claimmap([
    ('청구항 1', '지역 위치정보를 검출하는 <b>위치정보 검출부</b>', '#lv1', '단계 1'),
    ('청구항 1', '그 지역의 <b>기상정보 수집부</b>와 <b>지역별 특징정보 수집부</b>', '#lv1', '단계 1'),
    ('청구항 1', '<b>태양광 발전량 데이터</b>로 <b>폭염 강도정보</b>를 산출하는 폭염강도 산출부', '#lv2', '단계 2'),
    ('청구항 1', '폭염 강도·기상·지역 특징으로 <b>폭염피해 예측모델정보</b>를 만드는 피해모델 생성부', '#lv3', '단계 3'),
    ('종속항', '공공 데이터 포털의 태양광 발전량을 <b>실시간</b> 수집', '#lv2', '단계 2'),
    ('종속항', '지역 특징 = <b>도심 · 농촌 · 노인 주거 · 전력 사용량</b>', '#lv1', '단계 1'),
    ('종속항', '도심 정보 = 건물 높이와 도로 너비 비, 녹지, <b>불투수 피복 열 방출량</b> 등', '#lv1', '단계 1'),
    ('종속항', '예측에 따른 <b>피해 예방 메시지</b>를 만드는 <b>챗봇 구동부</b>', '#lv4', '단계 4'),
    ('종속항', '예측 정보를 <b>색상으로 구분</b>해 화면에 표시', '#lv3', '단계 3'),
    ('청구항 7', '같은 내용의 <b>방법</b> 청구항', '#big', '큰 그림'),
]) + '<p class="note">종속항 번호는 등록 공보 원문에서 확인하세요. 이 지도는 등록 청구항의 구성을 요약했습니다.</p>' + talk([('robo', 'happy', '태양광 발전량을 쓴다는 게 제일 멋진 부분이지!'), ('fly', 'point', '그 점이 청구항 1에 들어가 있다는 게 중요해. 기온만 쓰는 방식과 갈라지는 지점이니까.'), ('doc', 'think', '여기서는 단순하게 봤어요. 권리 범위 해석은 등록 공보와 전문가 의견을 따르세요.')]))

duel = sec('duel', 'VS', '대결 — 기온 순 vs 피해 예측 순', '질문: 경고 문자를 20개 구역에만 보낼 수 있다면, 실제로 피해가 큰 구역을 누가 더 많이 챙길까?', duel_html(
    '"온도계가 가장 높은 20개 구역! 더운 곳이 위험한 곳!"', '"피해 예측값이 큰 20개 구역. 누가 사는지도 봐야지."',
    '▶ 가상 도시 160구역으로 대결', '설명용 모형입니다. "실제 피해"를 햇빛 에너지·취약성·기온과 우연으로 만들었습니다. 취약성의 영향이 클수록 예측 순이 유리한 세계이므로, 실제로는 온열질환 기록으로 검증해야 합니다.'))

outro = sec('outro', '끝', '정리 — 오늘의 만담 한 줄', '지역 → 햇빛 에너지 → 피해 점수 → 말로 전하기', '''<table class="tb"><tr><th>단계</th><th>한 줄</th><th>업무에서는</th></tr>
<tr><td>1 지역 정보</td><td>누가, 어떤 바닥 위에 사는지 겹쳐 본다</td><td>공공 데이터로 취약 지도 만들기</td></tr>
<tr><td>2 태양광 → 강도</td><td>이미 있는 발전소를 햇빛 측정기로</td><td>새 센서 전에 공개 데이터부터</td></tr>
<tr><td>3 피해 예측</td><td>Y = f(X₁, X₂, X₃)를 색깔 지도로</td><td>돌봄·방문 우선순위 정하기</td></tr>
<tr><td>4 챗봇</td><td>정해진 질문은 버튼으로, 답은 데이터로</td><td>행동으로 이어지는 알림 문장</td></tr></table>''' + stage('st_out', 280))

body = hero + cast_section() + why + big + lv1 + lv2 + lv3 + lv4 + claims + duel + outro

js = r'''
Stage('st_hero',[
 {w:'doc',m:'front',t:'네 번째 무대! 2018년 출원, 2023년 등록된 「태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법」입니다. 시원한 박수!',c:'cheer'},
 {w:'robo',m:'wow',t:'폭염? 온도계 하나면 끝! 33도 넘으면 경보 울리고 퇴근!',r:'cheer'},
 {w:'fly',m:'point',t:'잠깐! 같은 33도라도 그늘진 공원과 아스팔트 쪽방촌은 달라. 다치는 사람이 다르다고.',r:'sad',f:'point_left'},
 {w:'robo',m:'sigh',t:'그럼 동네마다 비싼 측정기를 다 깔아야 해? 예산이…',r:'sad'},
 {w:'fly',m:'arms',t:'이미 깔려 있어. 지붕마다 있는 태양광 패널! 발전량이 곧 햇빛 에너지 기록이야.'},
 {w:'asst',m:'shock',t:'발전소가 온도계 대신이라고요?'},
 {w:'doc',m:'think',t:'정확히는 "에너지 측정기" 대신이에요. 사람이 받는 열에 더 가까운 값이죠. 거기에 누가 사는 곳인지를 더합니다.'},
 {w:'sia',m:'think',t:'그다음엔요?'},
 {w:'robo',m:'happy',t:'색깔 지도로 그리고, 챗봇이 문자로 알려 준대! 버튼만 누르면 돼!',r:'cheer',c:'cheer'},
 {w:'moa',m:'think',t:'할머니께도 쉽게요?',f:'point_right'},
 {w:'x3',m:'hint',t:'(방청석에서) 그래서 기온 순이랑 뭐가 그렇게 달라요?'},
 {w:'doc',m:'judge',t:'대결 코너에서 숫자로 보여 드리죠. 출발!',c:'cheer'}
]);
Stage('st_out',[
 {w:'doc',m:'judge',t:'오늘의 판정: 가장 더운 곳보다, 가장 다치기 쉬운 곳을 먼저!',c:'cheer'},
 {w:'robo',m:'sigh',t:'온도계 숫자만 믿었던 내가 부끄럽다…',r:'sad',f:'point_left'},
 {w:'fly',m:'arms',t:'온도도 중요해. 다만 햇빛 에너지와 사는 사람을 함께 봐야 피해가 보여.',r:'sad'},
 {w:'asst',m:'report',t:'오늘 배운 수학: 0~100점 맞추기, 시그마 가중 합, 일차식, 조건문 구간!'},
 {w:'moa',m:'cheer',t:'마지막 무대는 기사에 어울리는 사진을 골라 주는 특허래요!',r:'cheer',c:'cheer'}
]);
Pipe('pipe_cv',{seed:4,rate:4,speed:.6,nodes:[
 {id:'s1',label:'위치 120',sub:'GPS·위경도',x:.08,y:.14,src:1,col:'#1e55c8',w:.12},{id:'s2',label:'기상 130',sub:'일사·최고기온',x:.08,y:.38,src:1,col:'#1e55c8',w:.12},
 {id:'s3',label:'지역 특징 140',sub:'도심·농촌·노인',x:.08,y:.62,src:1,col:'#1e55c8',w:.12,go:'#lv1'},{id:'s4',label:'태양광 발전량',sub:'공공 데이터',x:.08,y:.86,src:1,col:'#a35c00',w:.12},
 {id:'hs',label:'폭염강도 산출부 150',sub:'가중 합',x:.33,y:.86,col:'#a35c00',go:'#lv2',w:.17},
 {id:'m',label:'피해모델 생성부 160',sub:'Y = f(X1,X2,X3)',x:.55,y:.5,col:'#c9302c',go:'#lv3',w:.18},
 {id:'o',label:'출력부 170',sub:'색깔 지도',x:.8,y:.25,col:'#13733a',go:'#lv3',w:.14},{id:'c',label:'챗봇 구동부 180',sub:'예방 메시지',x:.8,y:.75,col:'#13733a',go:'#lv4',w:.15},
 {id:'u',label:'사용자 단말',x:.95,y:.75,col:'#13733a',w:.08}],
 edges:[['s1','m'],['s2','m'],['s3','m'],['s4','hs'],['hs','m'],['m','o'],['m','c'],['c','u']],caption:'원문 도면 1 · 도면 14 순서 S200 → S208'});
$$('.flow .s').forEach(function(s){s.onclick=function(){location.hash=s.dataset.go}});
/* 공용 가상 도시 */
var CITY=(function(){var R=rng(2018),G=[],NX=16,NY=10;for(var j=0;j<NY;j++)for(var i=0;i<NX;i++){var dx=(i-7.5)/8,dy=(j-4.5)/5,d=Math.sqrt(dx*dx+dy*dy);var urb=clamp(100*(1-d*0.95)+8*gauss(R),0,100),farm=clamp(100*(d-0.55)*1.6+8*gauss(R),0,100);
 var old=clamp(30+10*gauss(R)+(i<4&&j>5?45:0)+(i>10&&j<3?40:0)+farm*0.25,0,100),pow=clamp(urb*0.8+15*gauss(R),0,100),green=clamp(100-urb-farm*0.3+20*gauss(R),0,100),sol=0.95+0.06*Math.sin(i/2.5)*Math.cos(j/3);
 G.push({i:i,j:j,L:[urb,farm,old,pow,green],sol:sol,t0:31.5+urb*0.03+0.6*gauss(R),noise:gauss(R)})}
 var SH=[[3,2],[12,7],[8,4],[2,8],[13,1]];
 function solar(h,m,c){var day=Math.max(0,Math.sin(Math.PI*(h-6)/13));var season=0.55+0.45*Math.sin(Math.PI*(m-3)/6);return 520*day*Math.max(.15,season)*(1-c*0.08)}
 function wgt(h){return h>=12&&h<=16?1:h>=10&&h<=17?0.8:0.5}
 function X1(c,h){return clamp(100*solar(h,8,1)*c.sol/520,0,100)}
 function X2(c){return clamp(0.5*c.L[0]+0.5*c.L[2]+0.3*c.L[1]-0.15*c.L[4],0,100)}
 function temp(c,h){return c.t0-4+6*Math.max(0,Math.sin(Math.PI*(h-7)/14))}
 function X3(c,h){return clamp((temp(c,h)-26)*9,0,100)}
 function Y(c,h,wv){var a=0.5,b=0.3*(wv==null?1:wv/3),g=0.2,s=a+b+g;return (a*X1(c,h)+b*X2(c)+g*X3(c,h))/s}
 return {G:G,NX:NX,NY:NY,SH:SH,solar:solar,wgt:wgt,X1:X1,X2:X2,X3:X3,Y:Y,temp:temp}})();
function ycol(y){return y>=68?'#c9302c':y>=58?'#e07b1a':y>=48?'#e3c341':'#6dbb7c'}
/* 실험 1 */
(function(){var cv=$('#p1_cv'),L=0,sel=null,nm=['불투수 바닥','농가','노인 주거','전력 사용량','녹지'],col=['155,63,181','163,92,0','201,48,44','30,85,200','19,115,58'];
$$('#p1 [data-l]').forEach(function(b){b.onclick=function(){L=+b.dataset.l;$$('#p1 [data-l]').forEach(function(q){q.setAttribute('aria-pressed',q===b)});say()}});
function geo(W,H){var cs=Math.min((W-40)/CITY.NX,(H-40)/CITY.NY);return {cs:cs,ox:(W-cs*CITY.NX)/2,oy:28}}
cv.addEventListener('click',function(e){var b=cv.getBoundingClientRect(),g=geo(b.width,b.height),i=Math.floor((e.clientX-b.left-g.ox)/g.cs),j=Math.floor((e.clientY-b.top-g.oy)/g.cs);if(i>=0&&i<16&&j>=0&&j<10){sel=CITY.G[j*16+i];say()}});
function say(){if(!sel){$('#p1_say').innerHTML='지금 투명지: <b>'+nm[L]+'</b>. 구역을 누르면 다섯 값을 모두 보여 드려요.';return}$('#p1_say').innerHTML='구역 '+(sel.j*16+sel.i+1)+'번 — '+nm.map(function(n,k){return n+' <b>'+Math.round(sel.L[k])+'</b>'}).join(' · ')}
say();
Loop.add(cv,function(){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 도시 160구역');var g=geo(W,H);
 CITY.G.forEach(function(c){var X=g.ox+c.i*g.cs,Y=g.oy+c.j*g.cs;x.fillStyle='rgba('+col[L]+','+(0.06+0.9*c.L[L]/100)+')';x.fillRect(X+1,Y+1,g.cs-2,g.cs-2);if(sel===c){x.strokeStyle=C.amber;x.lineWidth=3;x.strokeRect(X+1,Y+1,g.cs-2,g.cs-2)}});
 T(x,nm[L]+' (진할수록 높음)',g.ox,14,{b:1,s:13});});})();
/* 실험 2 */
(function(){var cv=$('#p2_cv'),h=6,run=false;
function sums(){var m=+$('#p2_m').value,c=+$('#p2_c').value,tot=0,ws=0,mid=0;for(var t=6;t<=19;t++){var v=CITY.solar(t,m,c),w=CITY.wgt(t);tot+=v;ws+=v*w;if(t>=12&&t<=16)mid+=v*w}return [tot,ws,mid]}
function upd(){$('#p2_m_v').textContent=$('#p2_m').value+'월';$('#p2_c_v').textContent=$('#p2_c').value+'/10';var s=sums(),lv=s[1]>3200?'매우 강함':s[1]>2200?'강함':s[1]>1200?'보통':'약함';
 $('#p2_k1').textContent=fmt(Math.round(s[0]))+' kWh';$('#p2_k2').textContent=fmt(Math.round(s[1]));$('#p2_k3').textContent=Math.round(100*s[2]/Math.max(1,s[1]))+'%';$('#p2_k4').textContent=lv;
 $('#p2_say').innerHTML=$('#p2_m').value+'월, 구름 '+$('#p2_c').value+'/10: 폭염 강도(가중 합) <b>'+fmt(Math.round(s[1]))+'</b> → <b>'+lv+'</b>. 한낮 12~16시가 그중 '+Math.round(100*s[2]/Math.max(1,s[1]))+'%를 차지합니다.'}
['p2_m','p2_c'].forEach(function(i){$('#'+i).oninput=upd});$('#p2_go').onclick=function(){h=6;run=true};upd();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H,m=+$('#p2_m').value,c=+$('#p2_c').value;grid(x,W,H);stamp(x,W,'가상 발전소 · 가중치는 예시');if(run){h+=dt*(RM?99:1.6);if(h>19.99){h=19.99;run=false}}
 var L=50,R2=W-20,base=H-28,bw=(R2-L)/14,top=70,mx=560;
 var a=Math.PI*(1-(h-6)/14),sx=W/2+(W*0.36)*Math.cos(a),sy=base-10-(base-40)*Math.sin(a)*0.75;x.fillStyle='rgba(255,196,0,.9)';x.beginPath();x.arc(sx,sy,14,0,7);x.fill();for(var k=0;k<8;k++){var q=k/8*Math.PI*2;x.strokeStyle='rgba(255,170,0,.7)';x.beginPath();x.moveTo(sx+18*Math.cos(q),sy+18*Math.sin(q));x.lineTo(sx+25*Math.cos(q),sy+25*Math.sin(q));x.stroke()}
 for(var k=0;k<c;k++){x.fillStyle='rgba(150,160,175,.35)';x.beginPath();x.arc(80+k*(W-160)/9,40+(k%2)*12,22,0,7);x.fill()}
 for(var t=6;t<=19;t++){var X=L+(t-6)*bw,v=t<=h?CITY.solar(t,m,c):0,hh=(base-top)*v/mx,w=CITY.wgt(t);x.fillStyle='#f1c232';x.fillRect(X+bw*.15,base-hh,bw*.7,hh);x.fillStyle='rgba(201,48,44,.75)';x.fillRect(X+bw*.3,base-hh*w,bw*.4,hh*w);T(x,t+'',X+bw/2,base+12,{a:'center',s:11,c:C.muted});if(t%2===0)T(x,'×'+w,X+bw/2,base+24,{a:'center',s:10,c:C.eye})}
 T(x,'노랑 = 발전량 · 빨강 = 가중치를 곱한 몫',L,14,{s:11,c:C.muted,b:1});x.fillStyle='#2f4b7c';x.fillRect(W-80,base-16,40,10);T(x,'패널',W-60,base-24,{a:'center',s:10,c:C.muted});
});})();
/* 실험 3 */
(function(){var cv=$('#p3_cv'),bar=$('#p3_bar'),run=false,hh=14;
function upd(){var h=+$('#p3_h').value,w=+$('#p3_w').value;$('#p3_h_v').textContent=h+'시';$('#p3_w_v').textContent=w;var Ys=CITY.G.map(function(c){return CITY.Y(c,h,w)}),r=Ys.filter(function(y){return y>=68}).length,o=Ys.filter(function(y){return y>=58&&y<68}).length,bi=Ys.indexOf(Math.max.apply(0,Ys)),tr=CITY.G.map(function(c){return CITY.temp(c,h)}),rank=tr.filter(function(t){return t>tr[bi]}).length+1;
 $('#p3_k1').textContent=r+'개';$('#p3_k2').textContent=o+'개';$('#p3_k3').textContent=(bi+1)+'번';$('#p3_k4').textContent=rank+'위 / 160';
 $('#p3_say').innerHTML=h+'시: 경고 '+r+'개, 주의 '+o+'개 구역. 피해 예측이 가장 큰 '+(bi+1)+'번 구역은 기온으로는 <b>'+rank+'위</b>예요. '+(rank>10?'가장 더운 곳과 가장 위험한 곳이 다릅니다.':'')}
['p3_h','p3_w'].forEach(function(i){$('#'+i).oninput=upd});$('#p3_go').onclick=function(){hh=6;run=true};upd();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 도시 · 공식과 색 구간은 예시');if(run){hh+=dt*(RM?99:1.5);if(hh>=20){hh=20;run=false}$('#p3_h').value=Math.floor(hh);upd()}
 var h=+$('#p3_h').value,w=+$('#p3_w').value,cs=Math.min((W-200)/16,(H-40)/10),ox=20,oy=28;
 CITY.G.forEach(function(c,k){var y=CITY.Y(c,h,w);x.fillStyle=ycol(y);x.fillRect(ox+c.i*cs+1,oy+c.j*cs+1,cs-2,cs-2)});T(x,h+'시 폭염 피해 예측',ox,14,{b:1,s:13});
 var lx=ox+16*cs+24;[['68 이상 경고','#c9302c'],['58~68 주의','#e07b1a'],['48~58 관심','#e3c341'],['48 미만 낮음','#6dbb7c']].forEach(function(l,i){x.fillStyle=l[1];x.fillRect(lx,40+i*26,18,18);T(x,l[0],lx+26,49+i*26,{s:12})});
});
Loop.add(bar,function(){var f=fit(bar),x=f.x,W=f.W,H=f.H;x.fillStyle='#fff';x.fillRect(0,0,W,H);T(x,'원문 [0046]의 숫자: 온열질환자(명)와 온열 사망자(명)',10,14,{b:1,s:12});
 var data=[['온열질환자 2014',561,C.info],['온열질환자 2015',1056,C.eye]],mx=1200,bw=W*0.5;data.forEach(function(d,i){var Y=34+i*34;T(x,d[0],10,Y+10,{s:12});x.fillStyle=d[2];x.fillRect(140,Y,bw*d[1]/mx,20);T(x,fmt(d[1])+'명',146+bw*d[1]/mx,Y+10,{s:12,b:1})});
 [['온열 사망자 2014',1],['온열 사망자 2015',11]].forEach(function(d,i){var Y=106+i*28;T(x,d[0],10,Y+8,{s:12});x.fillStyle=i?C.eye:C.info;for(var k=0;k<d[1];k++)x.fillRect(140+k*16,Y,12,16);T(x,d[1]+'명',146+d[1]*16,Y+8,{s:12,b:1})});
 T(x,'+88%',W-60,46,{a:'center',b:1,s:16,c:C.eye});});
})();
/* 실험 4: 챗봇 */
(function(){var cv=$('#p4_cv'),log=$('#p4_chat'),h=function(){return +$('#p3_h').value},w=function(){return +$('#p3_w').value};
function me(){return CITY.G[(+$('#p4_cell').value)-1]}
function near(c){var b=null,bd=1e9;CITY.SH.forEach(function(s,k){var d=Math.abs(s[0]-c.i)+Math.abs(s[1]-c.j);if(d<bd){bd=d;b=k}});return [b,bd]}
var shn=['○○역 지하도','△△ 주민센터 쉼터','□□ 도서관','◇◇ 경로당 쉼터','☆☆ 지하상가'];
function add(who,text){var d=document.createElement('div');d.innerHTML=say_(who,text);log.appendChild(d);Cast.fill(log);if(log.children.length>8)log.removeChild(log.children[1])}
function say_(who,t){return '<div class="say" data-who="'+who+'"><img class="who" data-who="'+who+'" data-mood="'+(who==='asst'?'smile':'happy')+'" alt="" aria-hidden="true"><div><b class="name">'+(who==='asst'?'나 (하루가 대신 눌러요)':'폭염 챗봇')+'</b><p>'+t+'</p></div></div>'}
var Q=['폭염 피해 예상 지역은?','오늘 날씨는?','오늘 주의 사항','가까운 대피 장소'];
$$('#p4_btns [data-q]').forEach(function(b){b.onclick=function(){var q=+b.dataset.q,c=me(),y=CITY.Y(c,h(),w()),n=near(c),a;log.querySelector('.note')&&log.querySelector('.note').remove();
 if(q===0){var top=CITY.G.map(function(z,k){return [CITY.Y(z,h(),w()),k+1]}).sort(function(u,v){return v[0]-u[0]}).slice(0,3);a=h()+'시 기준 피해 예상이 큰 구역은 '+top.map(function(t){return t[1]+'번('+Math.round(t[0])+'점)'}).join(', ')+'입니다. 지도에서 빨간 구역을 확인하세요.'}
 else if(q===1){a='내 구역('+$('#p4_cell').value+'번) '+h()+'시 기온은 약 '+CITY.temp(c,h()).toFixed(1)+'℃, 햇빛 에너지 지수 '+Math.round(CITY.X1(c,h()))+'입니다.'}
 else if(q===2){a=y>=68?'⚠ 경고('+Math.round(y)+'점): 오후 2~4시 외출을 삼가고, 물을 자주 드세요. 혼자 계신 이웃 어르신께 안부를 전해 주세요.':y>=58?'주의('+Math.round(y)+'점): 한낮 야외 작업은 쉬는 시간을 늘리고 그늘에서 쉬세요.':'관심('+Math.round(y)+'점): 오늘은 비교적 덜 위험하지만, 물을 충분히 드세요.'}
 else{a='가장 가까운 대피 시설은 「'+shn[n[0]]+'」(가상)입니다. 구역 '+n[1]+'개 거리예요.'}
 add('asst',Q[q]);setTimeout(function(){add('robo',a)},RM?0:350)}});
$('#p4_cell').oninput=function(){$('#p4_cell_v').textContent=this.value};
$('#p4_say').textContent='챗봇의 숫자는 실험 3의 시각·취약성 설정을 그대로 씁니다.';
Loop.add(cv,function(){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 도시 · 가상 대피 시설');var cs=Math.min((W-40)/16,(H-30)/10),ox=(W-cs*16)/2,oy=20,c=me(),n=near(c);
 CITY.G.forEach(function(z){x.fillStyle=ycol(CITY.Y(z,+$('#p3_h').value,+$('#p3_w').value));x.globalAlpha=.35;x.fillRect(ox+z.i*cs+1,oy+z.j*cs+1,cs-2,cs-2);x.globalAlpha=1});
 CITY.SH.forEach(function(s){x.fillStyle=C.gfp;x.beginPath();x.arc(ox+(s[0]+.5)*cs,oy+(s[1]+.5)*cs,cs*.32,0,7);x.fill()});
 var s=CITY.SH[n[0]];x.strokeStyle=C.text;x.setLineDash([4,3]);x.lineWidth=2;x.beginPath();x.moveTo(ox+(c.i+.5)*cs,oy+(c.j+.5)*cs);x.lineTo(ox+(s[0]+.5)*cs,oy+(c.j+.5)*cs);x.lineTo(ox+(s[0]+.5)*cs,oy+(s[1]+.5)*cs);x.stroke();x.setLineDash([]);
 x.strokeStyle=C.eye;x.lineWidth=3;x.strokeRect(ox+c.i*cs+1,oy+c.j*cs+1,cs-2,cs-2);T(x,'■ 내 구역 · ● 대피 시설',ox,12,{s:11,c:C.muted});});
})();
/* 대결 */
(function(){$('#duel_go').onclick=function(){var h=14,G=CITY.G,dmg=G.map(function(c){return 0.35*CITY.X1(c,h)+0.45*CITY.X2(c)+0.2*CITY.X3(c,h)+8*c.noise}),idx=G.map(function(c,k){return k});
 var truth=idx.slice().sort(function(a,b){return dmg[b]-dmg[a]}).slice(0,20),byT=idx.slice().sort(function(a,b){return CITY.temp(G[b],h)-CITY.temp(G[a],h)}).slice(0,20),byY=idx.slice().sort(function(a,b){return CITY.Y(G[b],h,3)-CITY.Y(G[a],h,3)}).slice(0,20);
 function hit(s){return s.filter(function(k){return truth.indexOf(k)>=0}).length}var r=hit(byT),f=hit(byY);$('#duel_r').textContent=r+' / 20';$('#duel_f').textContent=f+' / 20';
 $('#duel_v').innerHTML='<b>하루:</b> 실제 피해 상위 20개 구역 중 주판봇(기온 순)은 '+r+'개, 초파리(피해 예측 순)는 '+f+'개를 챙겼어요!<br><b>박사(조건부 판정):</b> '+(f>r?'초파리 연구원 승!':f<r?'주판봇 승!':'무승부!')+' 다만 이 모형은 "취약성이 피해에 크게 작용한다"고 정해 둔 세계예요. 실제 도시에서는 지난 온열질환 기록으로 이 결과가 재현되는지 확인해야 합니다.'}})();
'''

quizd = {
 'q1': {'q': '노인 인구 비율이 최소 10%, 최대 30%인 도시에서 20%인 구역의 0~100점 값은?', 'o': ['20점', '50점', '67점'], 'a': 1, 'why': '(20 − 10) ÷ (30 − 10) × 100 = 50점.'},
 'q2': {'q': '이 특허가 폭염 강도를 재는 데 쓰는 주된 데이터는?', 'o': ['휴대폰 위치 기록', '태양광 발전량', '에어컨 판매량'], 'a': 1, 'why': '공공 데이터의 태양광 발전량을 실시간으로 모아 폭염 강도를 계산합니다(청구항 1·2).'},
 'q3': {'q': '예시 공식 Y = 0.5X₁ + 0.3X₂ + 0.2X₃에서 X₁ = 60, X₂ = 90, X₃ = 50이면?', 'o': ['67점', '57점', '200점'], 'a': 0, 'why': '30 + 27 + 10 = 67점 → "주의" 구간입니다.'},
 'q4': {'q': '원문이 폭염 챗봇을 버튼형으로 만들 수 있다고 한 이유는?', 'o': ['버튼이 더 화려해서', '물어볼 내용이 대부분 정해져 있어서', '문자를 보낼 수 없어서'], 'a': 1, 'why': '원문 [0052]: 폭염 예보 챗봇은 질문 내용이 사전에 대부분 정해져 있어 버튼 형태로 구현할 수 있습니다.'},
}

P = 'lab:'
kgn = [
 node(P+'concept/regional-features', 'Concept', '지역별 특징정보', 'regional features', PG, '#lv1', '도심·농촌·노인 주거·전력 사용량 등 폭염 피해에 영향을 주는 지역 정보.'),
 node(P+'concept/impervious-surface', 'Concept', '불투수 피복', 'impervious surface', PG, '#lv1', '빗물이 스며들지 못하는 아스팔트·콘크리트 바닥. 열을 머금었다 내뿜어 도시를 덥게 한다.'),
 node(P+'concept/min-max-scaling', 'Concept', '0~100점 맞추기', 'min-max scaling', PG, '#lv1', '(값 − 최솟값) ÷ (최댓값 − 최솟값) × 100으로 단위를 맞추는 방법.', domain=('stats',)),
 node(P+'metric/heatwave-intensity', 'Metric', '폭염 강도정보(태양광 기반)', 'solar-based heatwave intensity', PG, '#lv2', '지역 태양광 발전량에 계절·시간대 가중치를 곱해 더한 값.'),
 node(P+'concept/weighted-sum', 'Concept', '가중 합(Σ)', 'weighted sum', PG, '#lv2', '값마다 중요도(가중치)를 곱해 모두 더한 것.', domain=('math',)),
 node(P+'method/heat-damage-model', 'Method', '폭염피해 예측 모델 Y = f(X₁, X₂, X₃)', 'heat damage prediction model', PG, '#lv3', '폭염 강도·지역 특징·기상 정보로 구역별 피해 예측값을 만드는 모델.'),
 node(P+'method/color-risk-map', 'Method', '색상 구분 위험 지도', 'color-coded risk map', PG, '#lv3', '피해 예측값을 구간별 색으로 칠해 보여 주는 방법.'),
 node(P+'method/button-chatbot', 'Method', '버튼형 폭염 챗봇', 'button-based chatbot', PG, '#lv4', '정해진 질문 버튼에 예측 결과로 만든 예방 메시지와 대피 정보를 답하는 챗봇.'),
 node(P+'limit/no-today-heat', 'Limitation', '지역 특징은 오늘의 더위를 모른다', 'features lack daily heat', PG, '#lv1', '누가 약한지는 알려 주지만 그날 받는 열 에너지는 따로 재야 한다.'),
 node(P+'limit/weights-unknown', 'Limitation', '모델 비율은 기록으로 맞춰야 한다', 'weights need calibration', PG, '#lv3', '원문은 f의 모양을 정하지 않아 실제 피해 기록으로 비율을 정해야 한다.'),
 node(P+'claim/heat-stats-2015', 'Claim', '2014→2015 온열질환자 561→1,056명, 사망 1→11명, 태양광 에너지 약 9.9% 증가', 'Heat illness stats cited in the patent', PG, '#lv3', level=3, src=[{'ref': 'kr1020200064428', 'loc': '[0046]'}], conf='mid'),
 node(P+'claim/kr10-2020-0064428-claim1', 'Claim', '태양광 발전량으로 폭염 강도를 산출해 피해 예측모델을 만드는 시스템(청구항 1)', 'Claim 1 of KR 10-2486672', PG, '#claims', level=3, src=[{'ref': 'kr1020200064428', 'loc': '청구항 1'}]),
 node(P+'work/kr1020200064428', 'Work', '태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법', 'Heatwave damage prediction using solar power data', PG, '#top'),
]
kge = [
 edge(P+'concept/min-max-scaling', 'prerequisiteOf', P+'concept/regional-features', '#lv1'),
 edge(P+'concept/impervious-surface', 'partOf', P+'concept/regional-features', '#lv1'),
 edge(P+'concept/regional-features', 'hasLimitation', P+'limit/no-today-heat', '#lv1'),
 edge(P+'limit/no-today-heat', 'addressedBy', P+'metric/heatwave-intensity', '#lv2'),
 edge(P+'concept/weighted-sum', 'prerequisiteOf', P+'metric/heatwave-intensity', '#lv2'),
 edge(P+'metric/heatwave-intensity', 'partOf', P+'method/heat-damage-model', '#lv3'),
 edge(P+'concept/regional-features', 'partOf', P+'method/heat-damage-model', '#lv3'),
 edge(P+'method/heat-damage-model', 'hasLimitation', P+'limit/weights-unknown', '#lv3'),
 edge(P+'method/heat-damage-model', 'prerequisiteOf', P+'method/color-risk-map', '#lv3'),
 edge(P+'method/heat-damage-model', 'prerequisiteOf', P+'method/button-chatbot', '#lv4'),
 edge(P+'claim/heat-stats-2015', 'assertedIn', P+'work/kr1020200064428', '#lv3'),
 edge(P+'claim/kr10-2020-0064428-claim1', 'assertedIn', P+'work/kr1020200064428', '#claims'),
]
refs = [patent_ref('kr1020200064428', '태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법', '10-2486672', '등록특허 (등록 2023-01-05, 출원 10-2018-0150546, 2018-11-29, 공개 10-2020-0064428)', 2023, '특허권자 (주)엠로보', '발명자 안상선 외 5명')]
refs[0]['lab']['supports'] = [P+'claim/kr10-2020-0064428-claim1', P+'claim/heat-stats-2015']

PAGE = {
 'num': NUM, 'title': TITLE,
 'desc': '등록특허 10-2486672 「태양광 데이터를 이용한 폭염피해 예측 시스템 및 방법」을 만담과 움직이는 대시보드로 소개합니다. 지역 특징, 태양광 발전량 기반 폭염 강도, Y = f(X1,X2,X3) 피해 예측, 색깔 지도, 버튼형 챗봇.',
 'nav': [('why', '왜'), ('big', '큰 그림'), ('lv1', '1 지역'), ('lv2', '2 태양광'), ('lv3', '3 피해 지도'), ('lv4', '4 챗봇'), ('claims', '청구항'), ('duel', '대결'), ('outro', '정리'), ('kg', '색인')],
 'body': body, 'js': js, 'quiz': quizd,
 'footnote': '원자료: 대한민국 등록특허 10-2486672 (2023-01-05 등록, 2023-01-10 공고; 출원 10-2018-0150546, 공개 10-2020-0064428), 특허권자 (주)엠로보, 발명자 안상선 외 5명. 본문 설명은 명세서를, 청구항 지도는 등록 청구항을 따랐습니다. 도시·구역·대피 시설·숫자는 원문 [0046] 통계를 빼고 모두 가상입니다.',
 'kg': {'version': '1.0', 'page': PG, 'nodes': kgn, 'edges': kge}, 'refs': refs,
 'meta': meta_dict(TITLE, NUM, [P+'metric/heatwave-intensity', P+'method/heat-damage-model', P+'method/color-risk-map', P+'method/button-chatbot'], ['kr1020200064428']),
}
