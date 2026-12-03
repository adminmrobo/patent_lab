# -*- coding: utf-8 -*-
# 01 주식 기사 생성 장치 및 방법 (등록특허 10-2135712)
from lab import *

PG = '01_stock_article_robot'
NUM = '01'
TITLE = '기사가 되는 공시, 버려지는 공시 — 주식 기사 생성 장치 (등록특허 10-2135712)'

hero = '''
<header class="hero" id="top">
<div class="kicker">특허 연구실 01 · 주판봇과 초파리의 특허 만담</div>
<h1>기사가 되는 공시, 버려지는 공시</h1>
<p class="sub">하루에도 수백 건 쏟아지는 주식 정보 가운데 <b>독자에게 중요한 것만 골라</b> 기사로 자동으로 쓰는 장치 — 「주식 기사 생성 장치 및 방법」</p>
<div class="chips"><span class="chip g">등록특허 10-2135712</span><span class="chip">출원 2017-12-29 · 등록 2020-07-14</span><span class="chip">특허권자 (주)엠로보</span><span class="chip i">발명자 안상선 (단독)</span><span class="chip a">청구항 7개 유지</span></div>
''' + stage('st_hero', 300) + '''
</header>
<div class="three"><h3>처음 오신 분께 — 이 페이지를 3줄로</h3><ol>
<li><b>무엇을:</b> 공시·뉴스·거래 숫자를 모은 뒤, 정해 둔 계산법으로 <b>중요도 점수(평가 지수)</b>를 매겨 높은 것만 기사로 씁니다.</li>
<li><b>왜 중요한가:</b> 개인 투자자는 정보를 늦게, 또는 너무 많이 받습니다. 무엇이 중요한지 골라 주는 일이 기사보다 먼저입니다.</li>
<li><b>업무에서는:</b> 보고서 자동 작성, 알림 서비스, 사내 뉴스레터처럼 "많은 것 중 몇 개만 보여 줄 때" 같은 생각을 씁니다.</li></ol>
<p class="note">코드·수식을 몰라도 됩니다. 수식은 하루가 대신 물어보고, 박사가 숫자로 한 번 같이 풀어 봅니다.</p>
<details class="codefold"><summary>영어 약어 풀이 (펼치기)</summary><ul>
<li><code>KIND</code><span>한국거래소 공시 정보 서버. 회사가 낸 공시가 모이는 곳</span></li>
<li><code>DART</code><span>금융감독원 전자공시 시스템. 사업보고서 등을 볼 수 있는 곳</span></li>
<li><code>SNS</code><span>사회관계망 서비스. 기사를 자동으로 올릴 수 있는 곳</span></li></ul></details>
</div>
'''

cast = '''<section class="level" id="cast"><div class="lvhead"><span class="hex">人</span><div><h2>오늘의 무대에 서는 사람들</h2><span class="ltag">만담 · 질문석 · 방청석</span></div></div>
<p>이 연구실 특허 시리즈는 <b>만담</b> 형식입니다. 주판봇이 큰소리를 치면 초파리 연구원이 짚고, 질문석의 하루·시아·모아가 묻고, 박사가 정리합니다.</p>''' + cast_cards(DEFAULT_CAST) + '</section>'

why = '''<section class="level" id="why"><div class="lvhead"><span class="hex">?</span><div><h2>왜 이런 장치가 필요했나</h2><span class="ltag">상황: 정보는 많고 시간은 없다</span></div></div>''' + talk([
    ('doc', 'think', '여러분이 회사 홍보팀이라고 해 봅시다. 아침마다 거래소 공시 300건이 쏟아지면, 어떤 걸 사장님께 먼저 올리겠어요?'),
    ('robo', 'wow', '300건 전부요! 많이 올릴수록 성실해 보이잖아요!'),
    ('fly', 'arms', '사장님은 300건을 못 읽어. 결국 아무것도 안 읽게 돼.'),
    ('moa', 'think', '그럼 기존 로봇 기사는 어떻게 했어요?'),
    ('doc', 'board', '원문 배경 기술을 보면, 기존 방식은 <b>공시를 그대로 옮겨 배치만 바꾸는 수준</b>이었다고 적혀 있어요. 그래서 어느 정보가 믿을 만하고 중요한지 독자가 판단하기 어려웠죠.'),
]) + '''<div class="pair"><div class="pc"><span class="tag fly">문제</span><p>개인 투자자는 증권사·전문 투자자보다 정보를 늦게 받거나 아예 못 봅니다(원문 [0004]).</p></div>
<div class="pc"><span class="tag nn">이 특허의 답</span><p>모은 데이터마다 <b>평가 지수</b>를 계산해 걸러 낸 뒤 기사를 씁니다(원문 [0007], 청구항 1).</p></div></div></section>'''

big = '''<section class="level" id="big"><div class="lvhead"><span class="hex">◎</span><div><h2>큰 그림 — 특허 기계를 돌려 봅시다</h2><span class="ltag">도면 1·2 블록도를 움직이는 그림으로</span></div></div>
<p>원문 도면 2의 장치는 세 부분입니다. ① 데이터 수집부(110) → ② 필터링부(120) → ③ 기사 생성부(130). 아래 네모를 누르면 그 단계 설명으로 갑니다.</p>
<div class="panel"><div class="ptitle">주식 기사 생성 시스템(10) — 정보가 기사가 되기까지</div><div class="cwrap"><canvas class="wide" id="pipe_cv" data-h="300" role="img" aria-label="정보 제공 장치에서 수집부, 필터링부, 기사 생성부를 거쳐 출력 장치로 가는 흐름. 필터링부에서 일부 정보가 떨어진다."></canvas></div>
<div class="insight">작은 네모 하나가 정보 한 건입니다. 필터링부(120)에서 <b>평가 지수가 낮은 정보는 아래로 떨어지고</b>, 남은 것만 기사가 됩니다.</div></div>
<div class="flow" aria-label="개념정리 순서"><span class="s" data-go="#lv1">1 모으기</span><i>→</i><span class="s" data-go="#lv2">2 회사 점수</span><i>→</i><span class="s" data-go="#lv3">3 사건·시장 점수</span><i>→</i><span class="s" data-go="#lv4">4 거르고 쓰기</span><i>→</i><span class="s" data-go="#claims">청구항 지도</span><i>→</i><span class="s" data-go="#duel">대결</span></div>
<p class="note">개념정리: 모으기만 하면 너무 많다(1의 한계) → 그래서 점수가 필요하다(2·3) → 점수로 거르고 쓴다(4).</p></section>'''

lv1 = step('lv1', '1', '모으기 — 크롤링과 파싱', '방법: 자동 수집 · 청구항 2·8',
    talk([
        ('doc', 'think', '첫 단계는 재료 모으기입니다. 장보러 가는 거죠. 그런데 시장이 여러 곳이에요.'),
        ('robo', 'happy', '언론사, 거래소 공시, 금감원 공시, 공공 데이터! 전부 긁어 오면 끝!'),
        ('fly', 'point', '"긁어 오기"가 크롤링, 긁어 온 문서에서 매출·영업이익 숫자만 골라내는 게 파싱이야. 둘은 다른 일이야.'),
        ('asst', 'shock', '아, 문서를 통째로 가져오는 것과 숫자를 뽑는 것이 따로군요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 공시는 사람이 읽는 문서라서 숫자가 문장 속에 섞여 있습니다.</p><p><b>앞 방법의 한계:</b> 사람이 하나씩 옮기면 느리고 빠뜨립니다.</p><p><b>해법:</b> 정해진 목록의 문서를 자동으로 가져오고(' + jt('크롤링', '웹 문서를 프로그램이 자동으로 찾아 내려받는 일') + '), 정해진 자리의 숫자를 꺼냅니다(' + jt('파싱', '문서의 구조를 읽어 필요한 값만 꺼내는 일') + ').</p><p class="easy">쉽게 말하면: 전단지를 잔뜩 받아 온 뒤(크롤링) 가격표만 오려 내는(파싱) 일입니다.</p>',
             say('asst', 'shock', '여기도 수식이 있어요?') + '<p><b>학교 수학으로 보면:</b> 수식은 없고, 표 읽기(자료의 정리)입니다.</p><table class="tb"><tr><th>문서 속 문장</th><th>꺼낸 값</th></tr><tr><td>매출액 1,200억 원</td><td>매출 = 1200</td></tr><tr><td>영업이익 150억 원</td><td>영업이익 = 150</td></tr></table><p><b>숫자로 한 번 해 보기:</b> 영업이익률 = 150 ÷ 1,200 = 0.125, 곧 <b>12.5%</b>.</p>' + say('asst', 'spark', '문장을 표로 바꾸면 계산이 바로 되네요!')) +
    pair('신문 더미에서 오늘 할인 쿠폰만 가위로 오려 모으기.', '실적 공시 문서에서 매출·영업이익·순이익 숫자를 꺼내 데이터로 저장(원문 [0043]).', '이 특허에서는') +
    talk([('sia', 'think', '자동으로 꺼낸 숫자가 틀리면요?'), ('doc', 'front', '좋은 질문이에요. 아래 실험에서 "파싱하기"를 눌러 어떤 글자가 숫자로 바뀌는지 직접 확인해 보세요.')]) +
    panel('p1', '실험 1 · 공시 한 장 파싱해 보기', btn('▶ 파싱하기', 'primary', 'id="p1_go"') + btn('다른 공시', '', 'id="p1_next"'), 280, aria='가상 공시 문서에서 숫자가 하나씩 표로 옮겨지는 애니메이션') +
    explain('풀이', '<p>왼쪽 문서는 사람이 읽는 문장이고, 오른쪽 표는 기계가 계산할 수 있는 값입니다.</p><p>파싱은 "매출액", "영업이익" 같은 이름표 바로 뒤의 숫자를 찾아 옮깁니다.</p><p>이렇게 표가 되어야 다음 단계에서 점수를 매길 수 있어요.</p>') +
    lim('모으기만 하면 너무 많습니다. 하루 수백 건을 모두 기사로 쓰면 독자는 다시 길을 잃어요. 그래서 다음 단계에서 <b>점수</b>가 필요해집니다.') +
    code([('requests.get(url)', '문서를 내려받는다(크롤링)'), ("re.search('영업이익\\s*([\\d,]+)', doc)", '이름표 뒤 숫자를 찾는다(파싱)')]) + quiz('q1'))

lv2 = step('lv2', '2', '회사 점수 — 명성 지수(Fame)', '방법: 순위를 점수로 · 청구항 1 · 수학식 2',
    talk([
        ('doc', 'think', '같은 "영업이익 증가" 소식이라도, 어떤 회사의 소식이냐에 따라 독자 관심이 다르겠죠?'),
        ('robo', 'wow', '큰 회사가 최고! 시가총액만 보면 돼!'),
        ('fly', 'point', '오래된 회사인지(업력), 자기 시장에서 몇 %를 차지하는지(점유율)도 봐야지. 특허 원문도 세 가지를 같이 봐.'),
        ('moa', 'smile', '세 가지를 어떻게 하나로 합쳐요?'),
    ]) +
    why_math('<p><b>문제 상황:</b> 시가총액은 원 단위, 업력은 년, 점유율은 %라서 단위가 다릅니다.</p><p><b>앞 방법의 한계:</b> 단위가 다른 숫자를 그냥 더하면 큰 숫자 하나가 다 이깁니다.</p><p><b>해법:</b> 원문은 모든 상장사를 <b>순위로 줄 세운 뒤</b>, 맨 위 200점·가운데 100점·맨 아래 0점이 되게 점수를 줍니다([0053]).</p><p class="easy">쉽게 말하면: 키·몸무게·달리기 기록을 "반에서 몇 등"으로 바꾸면 같은 잣대로 비교할 수 있죠.</p>',
             say('asst', 'shock', '"Fame = f(Size, History, Sector Share)"… f는 뭐예요?') +
             '<p><b>학교 수학으로 보면:</b> 일차함수와 비율(가중 평균).</p><div class="eq">Fame = f(<b>Size</b>, <em>History</em>, <i>Sector Share</i>)</div>'
             '<table class="tb"><tr><th>조각</th><th>읽는 법 · 뜻</th></tr><tr><td>f( )</td><td>"에프" — 괄호 안 값들로 하나의 점수를 만드는 규칙</td></tr><tr><td>Size</td><td>시가총액 순위 점수</td></tr><tr><td>History</td><td>업력(회사 나이) 순위 점수</td></tr><tr><td>Sector Share</td><td>업종 안 점유율 순위 점수</td></tr></table>'
             '<p>순위 r을 점수로(회사 N곳): <span class="mono">점수 = 200 × (N − r) ÷ (N − 1)</span></p>'
             '<p><b>숫자로 한 번 해 보기</b>(N = 5): 1등 200, 2등 150, 3등 100, 4등 50, 5등 0. 가상 회사 「다온전자」가 시가총액 2등(150), 업력 4등(50), 점유율 1등(200)이고 비율을 0.5 : 0.2 : 0.3으로 정하면<br><b>0.5×150 + 0.2×50 + 0.3×200 = 75 + 10 + 60 = 145점</b>.</p>'
             + say('asst', 'spark', '등수로 바꾸니 단위 걱정이 없어졌어요!') + '<p class="note">원문은 세 점수를 "다양한 방식의 비율로 조합"한다고만 적었습니다. 0.5 : 0.2 : 0.3은 이 페이지가 정한 예시입니다.</p>') +
    pair('반 대표를 뽑을 때 성적·봉사·출석을 각각 등수로 바꾼 뒤 비율을 정해 합치기.', '상장사 전체를 시가총액·업력·점유율로 줄 세워 0~200점을 주고, 비율로 합쳐 명성 지수를 만든다.', '이 특허에서는') +
    talk([('robo', 'calc', '그럼 비율을 시가총액 100%로 바꾸면 내 말이 맞는 거지?'), ('fly', 'magnify', '그럼 업력 1등 회사가 소식을 내도 무시돼. 아래에서 비율 막대를 움직여 봐. 순위가 뒤집히는 걸 보게 될걸.')]) +
    panel('p2', '실험 2 · 비율을 바꾸면 회사 순위가 바뀐다', rng_in('p2_a', '시가총액', 0, 10, 5) + rng_in('p2_b', '업력', 0, 10, 2) + rng_in('p2_c', '점유율', 0, 10, 3) + btn('처음으로', '', 'id="p2_reset"'), 320, aria='가상 회사 5곳의 명성 지수 막대가 비율에 따라 다시 정렬되는 그림') +
    explain('풀이', '<p>막대 안의 세 색은 각 순위 점수가 비율만큼 얼마나 보탰는지입니다.</p><p>비율을 바꾸면 막대 길이와 줄 순서가 함께 바뀝니다. "누가 중요한가"는 계산법이 아니라 <b>비율을 정하는 사람의 판단</b>에도 달려 있다는 뜻이에요.</p><p>업무에서는: 비율을 정한 이유를 문서로 남겨야 나중에 설명할 수 있습니다.</p>') +
    lim('회사가 유명해도 사건이 사소하면 기사 가치가 낮습니다. 그래서 다음 단계에서 <b>사건과 시장 반응</b>을 따로 잽니다.') +
    code([('df.rank(ascending=False)', '줄 세워 등수를 매긴다'), ('200*(N-r)/(N-1)', '등수를 0~200점으로 바꾼다')]) + quiz('q2'))

lv3 = step('lv3', '3', '사건 점수와 시장 반응 — Event Weight · Market Shock · Theme', '방법: 빈도와 변화율 · 청구항 1·11 · 수학식 3·4',
    talk([
        ('doc', 'think', '이번엔 "무슨 일이 일어났나"와 "시장이 어떻게 반응했나"를 봅니다.'),
        ('robo', 'happy', '주가가 오르면 무조건 큰 사건! 간단하지!'),
        ('fly', 'point', '시장 전체가 다 같이 오른 날이면? 그 회사만의 사건이 아닐 수 있어. 원문도 시장 지수 변화와 30·60·90일 평균 대비 변화율을 같이 봐.'),
        ('sia', 'think', '거래량도 본다고 했죠? 가격은 그대로인데 거래만 폭발할 수도 있으니까요.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 같은 회사라도 "대표 교체"와 "사무실 이전"은 무게가 다릅니다.</p><p><b>해법 ① 사건 중요도(Event Weight):</b> 그 사건이 얼마나 자주 일어나고 얼마나 자주 기사가 되는지의 순위를 점수로([0057]).</p><p><b>해법 ② 시장 파급력(Market Shock):</b> 주가 변화도와 거래량 변화도로([0062]).</p><p><b>해법 ③ 테마(Theme):</b> 테마주이면 1, 아니면 0([0064]).</p><p class="easy">쉽게 말하면: 소문의 크기는 "몇 사람이 수군대나(거래량)"와 "얼굴색이 얼마나 변했나(가격)"로 잽니다.</p>',
             say('asst', 'shock', '변화율이라는 말이 계속 나와요. 그게 뭐예요?') +
             '<p><b>학교 수학으로 보면:</b> 백분율(증가율).</p><div class="eq">변화율 = (<b>오늘 값</b> − <em>평균값</em>) ÷ <em>평균값</em></div>'
             '<table class="tb"><tr><th>조각</th><th>뜻</th></tr><tr><td>오늘 값</td><td>오늘 주가(또는 거래량)</td></tr><tr><td>평균값</td><td>지난 30일 평균</td></tr></table>'
             '<p><b>숫자로 한 번 해 보기:</b> 30일 평균 주가 10,000원, 오늘 11,500원 → (11,500 − 10,000) ÷ 10,000 = <b>+15%</b>. 30일 평균 거래량 10만 주, 오늘 30만 주 → (30만 − 10만) ÷ 10만 = <b>+200%</b>. 같은 날 시장 지수가 +1%였다면 이 종목만의 움직임은 약 <b>15 − 1 = 14%포인트</b>.</p>'
             + say('asst', 'spark', '시장 전체 움직임을 빼야 그 회사만의 반응이 보이는군요!')) +
    pair('반 전체가 시끄러운 날 한 명이 떠든 것과, 조용한 날 한 명만 소리친 것은 다르다.', '종목 변화율에서 시장 지수 변화를 견주어 보고, 거래량 변화율도 함께 본다(원문 [0062]).', '이 특허에서는') +
    talk([('robo', 'wow', '사건 크기 막대를 끝까지 올려 볼게! 주가가 하늘로!'), ('fly', 'magnify', '"시장도 같이 오름"을 켜 봐. 파급력 점수가 어떻게 되는지.')]) +
    panel('p3', '실험 3 · 사건이 터진 날의 주가·거래량', rng_in('p3_e', '사건 크기', 0, 10, 6) + '<button type="button" class="bt tog" id="p3_m" aria-pressed="false">시장도 같이 오름</button>' + btn('▶ 다시 그리기', 'primary', 'id="p3_go"'), 300, aria='60일 동안의 가상 주가와 거래량 그래프. 40일째에 사건이 일어난다.',
          kpis=[('p3_k1', '주가 변화율(30일 평균 대비)', 'g'), ('p3_k2', '거래량 변화율', 'm'), ('p3_k3', '시장 지수 변화', 'a'), ('p3_k4', '종목만의 움직임', 'r')]) +
    explain('풀이', '<p>40일째 세로선이 사건이 공시된 날입니다. 그 뒤 주가선과 거래량 막대가 얼마나 튀는지가 파급력입니다.</p><p>"시장도 같이 오름"을 켜면 주가 변화율은 커 보여도 <b>종목만의 움직임</b>은 작아집니다.</p><p>업무에서는: "올랐다"보다 "시장보다 얼마나 더 올랐나"가 보고서의 핵심 문장이 됩니다.</p>') +
    aicheck(say('robo', 'happy', '테마주면 무조건 기사 가치가 높은 거지? 테마 지수가 1이니까!') + '<p><b>확인 질문:</b> 테마 여부(0 또는 1)는 "관심이 몰린다"는 신호일 뿐, 그 소식이 사실이고 중요하다는 뜻은 아닙니다. 계산된 점수를 보고 <b>"이 점수는 무엇을 재지 않았나?"</b>를 한 번 묻는 습관을 들이세요.</p>') +
    lim('원문은 사건 중요도에서 "빈도가 높을수록 중요한지, 드물수록 중요한지" 방향을 정하지 않았습니다. 이 페이지는 "자주 기사가 되는 종류의 사건일수록 높다"로 단순하게 봤어요.') +
    code([('(p_today - p.rolling(30).mean()) / p.rolling(30).mean()', '30일 평균 대비 변화율'), ('theme = 1 if code in theme_list else 0', '테마 여부를 0/1로')]) + quiz('q3'))

lv4 = step('lv4', '4', '거르고 쓰기 — 평가 지수(Value)와 기사 생성', '방법: 합친 점수로 필터링 · 청구항 1·7 · 수학식 1 · 도면 3·4',
    talk([
        ('doc', 'judge', '드디어 심장부입니다. 네 가지 점수를 합쳐 하나의 평가 지수를 만들고, 기준선을 넘은 것만 기사로 씁니다.'),
        ('robo', 'calc', '기준선을 0으로 하면 전부 통과! 기사 대량 생산!'),
        ('fly', 'arms', '그럼 거르는 장치가 없는 거랑 같잖아. 기준선을 올리면 적게, 내리면 많이 나와. 그 사이 어딘가를 정하는 게 일이지.'),
        ('moa', 'cheer', '통과한 기사는 어디로 가요?'),
        ('doc', 'front', '원문 도면 3은 인터넷 게시와 그래프가 든 기사를, 도면 4는 구독자 메일 발송을 보여 줘요.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 회사 점수, 사건 점수, 시장 점수, 테마가 따로 놀면 무엇을 쓸지 정할 수 없습니다.</p><p><b>해법:</b> 네 점수를 비율로 합친 <b>평가 지수(Value)</b> 하나로 줄 세워 거릅니다(청구항 1).</p><p><b>기사 쓰기:</b> 걸러진 데이터를 정해진 기사 틀에 넣고, 기존 실적과 새 실적을 비교하는 그래프를 붙입니다([0068]).</p><p class="easy">쉽게 말하면: 오디션 심사위원 네 명의 점수를 합쳐 합격선을 넘은 참가자만 무대에 세우는 일입니다.</p>',
             say('asst', 'shock', 'Value = f(fame, Event weight, Market Shock, Theme)… 넷을 어떻게 합쳐요?') +
             '<div class="eq">Value = f(<b>Fame</b>, <em>Event</em>, <i>Shock</i>, Theme)</div><p><b>학교 수학으로 보면:</b> 일차식(가중합). 이 페이지의 예시 규칙:</p><p class="mono">Value = 0.3×Fame + 0.3×Event + 0.3×Shock + 20×Theme</p>'
             '<p><b>숫자로 한 번 해 보기:</b> Fame 145, Event 120, Shock 170, 테마주(1)이면<br>0.3×145 + 0.3×120 + 0.3×170 + 20×1 = 43.5 + 36 + 51 + 20 = <b>150.5점</b>. 기준선이 120점이면 <b>기사로 씁니다</b>.</p>'
             + say('asst', 'spark', '점수 하나로 줄 세우니 기계가 매번 같은 기준으로 고르겠네요!') + '<p class="note">0.3과 20은 이 페이지의 예시값입니다. 원문은 비율을 정하지 않았습니다.</p>') +
    pair('뷔페에서 접시는 하나뿐이라 맛·양·건강을 합친 점수로 담을 음식을 고르기.', '평가 지수가 기준선을 넘은 정보만 기사 틀에 넣어 인터넷·SNS·메일로 내보낸다(도면 3·4).', '이 특허에서는') +
    talk([('robo', 'wow', '기준선 막대 내려서 전부 통과시킬래!'), ('fly', 'point', '해 봐. 대신 "오늘 쓴 기사 수"가 몇 개가 되는지 같이 봐.'), ('asst', 'report', '통과한 기사 중 1등은 오른쪽에서 실제 기사처럼 써 드릴게요.')]) +
    panel('p4', '실험 4 · 평가 지수로 거르고, 기사를 쓰고, 메일로 보내기', rng_in('p4_th', '기준선', 40, 180, 100) + rng_in('p4_w', '테마 가산점', 0, 40, 20) + btn('▶ 오늘 소식 12건 흘려보내기', 'primary', 'id="p4_go"'), 300,
          extra='<div class="twocol"><div class="art" id="p4_art"><h5>기사가 여기에 써집니다</h5><p class="note">위 버튼을 누르세요.</p></div><div><canvas id="p4_bar" data-h="170" class="wide" style="min-width:0" role="img" aria-label="기존 실적과 새 실적을 비교하는 막대그래프"></canvas><p class="note">원문 도면 3처럼 기존·새 실적 비교 그래프를 기사에 붙입니다.</p></div></div>',
          aria='가상 소식 12건이 왼쪽에서 들어와 평가 지수 기준선에서 통과 또는 탈락하는 애니메이션',
          kpis=[('p4_k1', '오늘 들어온 소식', 'a'), ('p4_k2', '기사로 쓴 수', 'g'), ('p4_k3', '버린 수', 'r'), ('p4_k4', '1등 평가 지수', 'm')]) +
    explain('풀이', '<p>소식 하나하나가 문을 지날 때 평가 지수를 계산해 기준선과 비교합니다. 초록은 통과, 회색은 탈락입니다.</p><p>기준선을 내리면 기사 수가 늘고, 올리면 줄어요. 정답 기준선은 없고 <b>독자가 하루에 읽을 수 있는 양</b>에 맞춰 정합니다.</p><p>업무에서는: "하루 기사 5건 이하"처럼 목표를 먼저 정하면 기준선이 거꾸로 정해집니다.</p>') +
    lim('평가 지수는 "중요해 보이는 정도"이지 "사실인지"를 검증하지 않습니다. 공시 원문의 오류나 정정 공시는 따로 확인해야 합니다.') +
    code([('value = .3*fame + .3*event + .3*shock + 20*theme', '네 점수를 합친다'), ('news[news.value >= th]', '기준선을 넘은 것만 남긴다'), ("template.format(**row)", '기사 틀에 값을 넣는다')]) + quiz('q4'))

claims = '''<section class="level" id="claims"><div class="lvhead"><span class="hex">§</span><div><h2>청구항 지도 — 이 특허가 지키는 것</h2><span class="ltag">등록 공보 기준: 청구항 1·2·7·8·11·13 유지, 3~6·9·10·12·14 삭제</span></div></div>''' + talk([
    ('sia', 'think', '특허는 결국 어떤 문장이 권리가 되나요?'),
    ('doc', 'board', '청구항입니다. 설명서 본문이 아무리 길어도, 지키는 범위는 청구항 문장으로 정해져요. 이 특허의 1번 청구항을 부품별로 나눠 볼게요.'),
]) + '''<div class="claimmap">
<div class="cl"><b>청구항 1</b><span>주식 관련 데이터를 수집하는 <b>데이터 수집부</b></span><a href="#lv1">단계 1 →</a></div>
<div class="cl"><b>청구항 1</b><span>정해 둔 평가 알고리즘으로 <b>평가 지수</b>를 계산해 걸러 내는 <b>데이터 필터링부</b></span><a href="#lv4">단계 4 →</a></div>
<div class="cl"><b>청구항 1</b><span>평가 지수 = <b>명성 지수 · 이벤트 중요도 지수 · 시장 파급력 지수 · 테마 지수</b>로 계산</span><a href="#lv2">단계 2·3 →</a></div>
<div class="cl"><b>청구항 1</b><span>시장 파급력 = 종목의 <b>주가 변화도 + 거래량 변화도</b></span><a href="#lv3">단계 3 →</a></div>
<div class="cl"><b>청구항 1</b><span>명성 지수 = <b>시가총액 · 업력 · 시장 점유율</b></span><a href="#lv2">단계 2 →</a></div>
<div class="cl"><b>청구항 1</b><span>걸러진 데이터로 기사를 쓰는 <b>기사 생성부</b></span><a href="#lv4">단계 4 →</a></div>
<div class="cl"><b>청구항 2·8</b><span>정보 제공 서버의 데이터를 <b>크롤링·파싱</b>해 수집</span><a href="#lv1">단계 1 →</a></div>
<div class="cl"><b>청구항 11</b><span>이벤트 중요도 = 이벤트 <b>발생 빈도 + 기사화 빈도</b></span><a href="#lv3">단계 3 →</a></div>
<div class="cl"><b>청구항 7·13</b><span>같은 내용의 <b>방법</b> 청구항과, 그 방법을 실행하는 프로그램을 담은 <b>기록매체</b></span><a href="#big">큰 그림 →</a></div>
</div>''' + talk([('robo', 'happy', '청구항이 길수록 권리가 넓은 거지?'), ('fly', 'point', '반대인 경우가 많아. 조건을 많이 붙일수록 범위는 좁아지고 대신 단단해져. 등록 공보를 보면 3~6번 등이 삭제되고, 명성 지수·시장 파급력의 계산 재료가 청구항 1 안에 들어가 있어.'), ('doc', 'think', '여기서는 단순하게 봤어요. 실제 권리 해석은 변리사·법원의 몫입니다.')]) + '</section>'

duel = '''<section class="level" id="duel"><div class="lvhead"><span class="hex">VS</span><div><h2>대결 — 최신순 5건 vs 평가 지수 상위 5건</h2><span class="ltag">질문: 독자가 실제로 많이 읽은 기사 5건을 누가 더 많이 맞힐까?</span></div></div>
<div class="duel" id="duelbox"><div class="duelhead"><div><img data-who="robo" data-mood="wow" alt="" aria-hidden="true"><b style="color:var(--c-robo)">주판봇</b><br><span class="note">"가장 최근 소식 5건이 제일 중요해! 빠른 게 최고!"</span></div><div class="vs">VS</div><div class="flyside"><img data-who="fly" data-mood="point" alt="" aria-hidden="true"><b style="color:var(--c-fly)">초파리 연구원</b><br><span class="note">"평가 지수로 거른 5건이 더 맞힐걸."</span></div></div>
<div class="ctrl">''' + btn('▶ 하루치 소식 30건으로 대결', 'primary', 'id="duel_go"') + rng_in('duel_seed', '다른 날', 1, 9, 1) + '''</div>
<div class="score"><div><span class="note">주판봇 (최신순)</span><b id="duel_r">–</b></div><div><span class="note">초파리 (평가 지수)</span><b id="duel_f">–</b></div></div>
<div class="verdict" id="duel_v" aria-live="polite">버튼을 누르면 하루가 숫자를 발표하고 박사가 판정합니다.</div></div>
<p class="note">설명용 모형: "독자가 많이 읽은 정도"를 회사·사건·시장 점수와 우연(잡음)으로 만들었습니다. 그래서 평가 지수가 유리한 세계입니다. 실제로는 독자 반응 데이터로 비율을 맞춰야 합니다.</p></section>'''

outro = '''<section class="level" id="outro"><div class="lvhead"><span class="hex">끝</span><div><h2>정리 — 오늘의 만담 한 줄</h2><span class="ltag">수집 → 점수 → 거르기 → 쓰기</span></div></div>
<table class="tb"><tr><th>단계</th><th>한 줄</th><th>업무에서는</th></tr>
<tr><td>1 모으기</td><td>문서를 가져오고(크롤링) 숫자를 꺼낸다(파싱)</td><td>보고서 원재료를 자동으로 표로</td></tr>
<tr><td>2 회사 점수</td><td>단위가 다른 값은 순위 점수로 바꿔 합친다</td><td>성과 평가·공급사 평가표</td></tr>
<tr><td>3 사건·시장</td><td>시장 전체 움직임과 견줘 그 회사만의 반응을 본다</td><td>"시장보다 얼마나 더"가 핵심 문장</td></tr>
<tr><td>4 거르고 쓰기</td><td>합친 점수가 기준선을 넘은 것만 기사로</td><td>알림 피로를 줄이는 기준선 정하기</td></tr></table>
''' + stage('st_out', 280) + '</section>'

body = hero + cast + why + big + lv1 + lv2 + lv3 + lv4 + claims + duel + outro

js = r'''
Stage('st_hero',[
 {w:'doc',m:'front',t:'특허 연구실 첫 무대! 2017년에 출원해 2020년에 등록된 「주식 기사 생성 장치 및 방법」입니다. 박수로 맞아 주세요!',c:'cheer',r:'idle',f:'idle'},
 {w:'robo',m:'wow',t:'기사는 많을수록 좋지! 공시가 하루 수백 건이면 수백 건 다 기사로 쓰자고!',r:'cheer',f:'idle'},
 {w:'fly',m:'point',t:'잠깐! 독자는 수백 건을 못 읽어. 중요한 것만 골라야 기사가 의미가 있지.',r:'sad',f:'point_left'},
 {w:'robo',m:'calc',t:'그럼 중요도는 내 주판으로 계산하지. 회사 크기, 사건 크기, 시장 반응, 테마까지!',r:'count',f:'idle'},
 {w:'fly',m:'point',t:'오, 그게 바로 이 특허의 심장인 "평가 지수"야. 네 점수를 합쳐 기준선을 넘은 것만 쓴다.',r:'idle',f:'point_left'},
 {w:'asst',m:'shock',t:'그 기준은 기자님이 매번 정해요?',r:'idle',f:'idle'},
 {w:'doc',m:'think',t:'정해 둔 계산법이 매번 똑같이 정합니다. 그래서 빠르고, 같은 소식엔 같은 판단을 내려요.',r:'idle',f:'idle'},
 {w:'moa',m:'think',t:'통과한 기사는 어디로 가요?',r:'idle',f:'idle'},
 {w:'robo',m:'happy',t:'인터넷, SNS, 그리고 구독자 메일함까지 배달 완료!',r:'cheer',f:'idle',c:'cheer'},
 {w:'sia',m:'think',t:'순서로 정리하면 모으기 → 점수 매기기 → 거르기 → 쓰기, 네 단계네요.',r:'idle',f:'idle'},
 {w:'x3',m:'hint',t:'(방청석에서) 그런데 그 점수, 틀릴 수도 있지 않아요?',r:'idle',f:'point_right'},
 {w:'doc',m:'judge',t:'좋은 질문! 그 답은 대결 코너에서 확인합시다. 자, 단계 1부터 갑니다!',r:'idle',f:'idle',c:'cheer'}
]);
Stage('st_out',[
 {w:'doc',m:'judge',t:'오늘의 판정: 많이 쓰는 것보다 잘 고르는 것이 먼저다!',r:'idle',f:'idle',c:'cheer'},
 {w:'robo',m:'sigh',t:'끄응… 주판은 많이 튕길수록 좋은 줄 알았는데.',r:'sad',f:'point_left'},
 {w:'fly',m:'arms',t:'주판은 좋아. 다만 무엇을 셀지부터 정해야지. 그게 평가 지수야.',r:'sad',f:'idle'},
 {w:'asst',m:'report',t:'오늘 배운 것: 순위 점수, 변화율, 가중합, 기준선. 네 개면 이 특허가 읽혀요!',r:'idle',f:'idle'},
 {w:'moa',m:'cheer',t:'다음 무대는 암호화폐 뉴스를 쓰는 로봇 기자래요!',r:'cheer',f:'idle',c:'cheer'}
]);
/* 큰 그림 */
Pipe('pipe_cv',{seed:3,rate:4,speed:.6,nodes:[
 {id:'s1',label:'언론사 서버',x:.09,y:.18,src:1,col:'#1e55c8',w:.14},{id:'s2',label:'거래소 공시',sub:'KIND',x:.09,y:.42,src:1,col:'#1e55c8',w:.14},
 {id:'s3',label:'금감원 공시',sub:'DART',x:.09,y:.66,src:1,col:'#1e55c8',w:.14},{id:'s4',label:'공공 데이터',x:.09,y:.88,src:1,col:'#1e55c8',w:.14},
 {id:'a',label:'데이터 수집부 110',sub:'크롤링·파싱',x:.34,y:.5,col:'#9b3fb5',go:'#lv1',w:.17},
 {id:'b',label:'필터링부 120',sub:'평가 지수 계산',x:.56,y:.5,col:'#a35c00',filter:.35,go:'#lv4',w:.16},
 {id:'c',label:'기사 생성부 130',sub:'기사 틀·그래프',x:.77,y:.5,col:'#13733a',go:'#lv4',w:.16},
 {id:'o1',label:'화면·SNS',x:.94,y:.25,col:'#13733a',w:.1},{id:'o2',label:'메일',x:.94,y:.5,col:'#13733a',w:.1},{id:'o3',label:'종이 신문',x:.94,y:.75,col:'#13733a',w:.1}],
 edges:[['s1','a'],['s2','a'],['s3','a'],['s4','a'],['a','b'],['b','c'],['c','o1'],['c','o2'],['c','o3']],caption:'정보 제공 장치(200) → 주식 기사 생성 장치(100) → 주식 기사 출력 장치(300)'});
$$('.flow .s').forEach(function(s){s.onclick=function(){location.hash=s.dataset.go}});
/* 실험 1: 파싱 */
(function(){var cv=$('#p1_cv'),docs=[
 {co:'다온전자',y:'2017년 3분기',L:[['매출액','1,200','억 원'],['영업이익','150','억 원'],['당기순이익','96','억 원']]},
 {co:'한별제약',y:'2017년 3분기',L:[['매출액','430','억 원'],['영업이익','-12','억 원'],['당기순이익','-20','억 원']]},
 {co:'가람조선',y:'2017년 3분기',L:[['매출액','8,750','억 원'],['영업이익','610','억 원'],['당기순이익','402','억 원']]}],d=0,k=-1,t=0,run=false;
function say(){var D=docs[d],a=+D.L[0][1].replace(/,/g,''),b=+D.L[1][1].replace(/,/g,'');$('#p1_say').innerHTML=k>=2?'<b>'+D.co+'</b> 영업이익률 = '+D.L[1][1]+' ÷ '+D.L[0][1]+' = <b>'+(100*b/a).toFixed(1)+'%</b>. 문장이 표가 되자 바로 계산할 수 있어요.':'공시 문장 속 "이름표 + 숫자"를 찾는 중…'}
$('#p1_go').onclick=function(){k=-1;t=0;run=true};$('#p1_next').onclick=function(){d=(d+1)%docs.length;k=-1;run=false;$('#p1_say').textContent='새 공시를 불러왔어요. ▶ 파싱하기를 눌러 보세요.'};
$('#p1_say').textContent='▶ 파싱하기를 누르면 문서의 숫자가 오른쪽 표로 옮겨집니다.';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 회사 · 설명용 공시');var D=docs[d];if(run){t+=dt;if(t>0.9){t=0;k++;if(k>=2){run=false;say()}}}if(RM&&run){k=2;run=false;say()}
rr(x,20,24,W*0.48,H-44,8,'#fff',C.rule);T(x,'[실적 공시] '+D.co+' · '+D.y,34,46,{b:1,s:14});
var lines=['당사는 '+D.y+' 연결 기준','매출액 '+D.L[0][1]+D.L[0][2]+', 영업이익 '+D.L[1][1]+D.L[1][2]+',','당기순이익 '+D.L[2][1]+D.L[2][2]+'을 기록하였다고','공시하였다. 자세한 사항은 첨부 참조.'];
lines.forEach(function(s,i){T(x,s,34,84+i*30,{s:14,c:C.text})});
for(var i=0;i<=k&&i<3;i++){var L=D.L[i];x.font='500 14px "IBM Plex Sans KR","Malgun Gothic",sans-serif';var line=i<2?1:2;var s=lines[line],idx=s.indexOf(L[0]+' '+L[1]);if(idx<0)continue;var pre=x.measureText(s.slice(0,idx)).width,wd=x.measureText(L[0]+' '+L[1]).width;x.strokeStyle=C.amber;x.lineWidth=2;x.strokeRect(34+pre-2,84+line*30-12,wd+4,24);
 arrow(x,34+pre+wd+4,84+line*30,W*0.56,86+i*44,C.amber,1.5)}
var tx=W*0.57;rr(x,tx,40,W*0.39,170,8,'#fff',C.rule);T(x,'항목',tx+14,58,{b:1,s:13,c:C.muted});T(x,'값(억 원)',tx+W*0.22,58,{b:1,s:13,c:C.muted});
D.L.forEach(function(L,i){var on=i<=k;T(x,L[0],tx+14,92+i*44,{s:15,c:on?C.text:'#c4ccd6',b:on});T(x,on?L[1]:'?',tx+W*0.22,92+i*44,{s:16,c:on?C.gfp:'#c4ccd6',b:1})});
});})();
/* 실험 2: 명성 지수 */
(function(){var cv=$('#p2_cv'),cos=[['다온전자',2,4,1],['한별제약',4,1,3],['가람조선',1,2,4],['새솔식품',3,3,2],['누리통신',5,5,5]],cur=null,N=5;
function sc(r){return 200*(N-r)/(N-1)}
function calc(){var a=+$('#p2_a').value,b=+$('#p2_b').value,c=+$('#p2_c').value,s=a+b+c||1;$('#p2_a_v').textContent=(a/s).toFixed(2);$('#p2_b_v').textContent=(b/s).toFixed(2);$('#p2_c_v').textContent=(c/s).toFixed(2);
 return cos.map(function(o){var p=[sc(o[1])*a/s,sc(o[2])*b/s,sc(o[3])*c/s];return {n:o[0],r:o.slice(1),p:p,v:p[0]+p[1]+p[2]}}).sort(function(u,v){return v.v-u.v})}
var tgt=calc(),pos={};tgt.forEach(function(o,i){pos[o.n]=i});
function upd(){tgt=calc();var top=tgt[0];$('#p2_say').innerHTML='1등은 <b>'+top.n+'</b> ('+top.v.toFixed(1)+'점). 다온전자는 '+tgt.filter(function(o){return o.n==='다온전자'})[0].v.toFixed(1)+'점 — 비율이 0.5 : 0.2 : 0.3일 때 손계산 값 145점과 같아집니다.'}
['p2_a','p2_b','p2_c'].forEach(function(i){$('#'+i).oninput=upd});$('#p2_reset').onclick=function(){$('#p2_a').value=5;$('#p2_b').value=2;$('#p2_c').value=3;upd()};upd();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 회사 5곳 · 순위는 예시');T(x,'명성 지수(0~200)',W-10,H-10,{a:'right',s:11,c:C.muted});
var x0=200,bw=W-x0-90,cols=['#1e55c8','#9b3fb5','#13733a'];
tgt.forEach(function(o,i){pos[o.n]=lerp(pos[o.n],i,RM?1:Math.min(1,dt*6));});
tgt.forEach(function(o){var y=30+pos[o.n]*50;T(x,o.n,20,y+12,{b:1,s:14});T(x,'시총 '+o.r[0]+'등 · 업력 '+o.r[1]+'등 · 점유 '+o.r[2]+'등',20,y+30,{s:11,c:C.muted});var X=x0;o.p.forEach(function(p,j){var w=bw*p/200;x.fillStyle=cols[j];x.fillRect(X,y+4,w,24);X+=w});T(x,o.v.toFixed(1),X+8,y+16,{b:1,s:14})});
[['시가총액',0],['업력',1],['점유율',2]].forEach(function(l,j){x.fillStyle=cols[j];x.fillRect(x0+j*110,H-24,12,12);T(x,l[0],x0+j*110+18,H-18,{s:12})});
});})();
/* 실험 3: 주가·거래량 */
(function(){var cv=$('#p3_cv'),P=[],V=[],M=[],shown=0,mk=false;
function gen(){var R=rng(11),e=+$('#p3_e').value;$('#p3_e_v').textContent=e;P=[];V=[];M=[];var p=10000,m=100;for(var d=0;d<60;d++){var mm=mk&&d>=40?0.012:0;m*=1+0.002*gauss(R)+mm;p*=1+0.008*gauss(R)+(mk&&d>=40?0.011:0)+(d===40?e*0.018:0)+(d>40&&d<44?e*0.002:0);P.push(p);M.push(m);V.push(100000*(1+0.25*Math.abs(gauss(R)))*(d>=40&&d<46?1+e*(0.5-0.07*(d-40)):1))}
 var a=0,b=0;for(var i=10;i<40;i++){a+=P[i];b+=V[i]}a/=30;b/=30;var pc=(P[45]-a)/a*100,vc=(V[40]-b)/b*100,mc=(M[45]-M[39])/M[39]*100;
 $('#p3_k1').textContent=(pc>=0?'+':'')+pc.toFixed(1)+'%';$('#p3_k2').textContent=(vc>=0?'+':'')+vc.toFixed(0)+'%';$('#p3_k3').textContent=(mc>=0?'+':'')+mc.toFixed(1)+'%';$('#p3_k4').textContent=(pc-mc>=0?'+':'')+(pc-mc).toFixed(1)+'%p';
 $('#p3_say').innerHTML='사건 뒤 주가는 30일 평균보다 <b>'+pc.toFixed(1)+'%</b>, 거래량은 <b>'+vc.toFixed(0)+'%</b> 변했어요. 시장 지수 변화('+mc.toFixed(1)+'%)를 빼면 종목만의 움직임은 <b>'+(pc-mc).toFixed(1)+'%포인트</b>입니다.'+(mk?' 시장이 함께 오른 날이라 "종목만의 움직임"이 줄었죠.':'');shown=RM?60:0}
$('#p3_e').oninput=gen;$('#p3_go').onclick=gen;$('#p3_m').onclick=function(){mk=!mk;this.setAttribute('aria-pressed',mk);gen()};gen();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W);shown=Math.min(60,shown+dt*18);var n=Math.floor(shown);
var L=50,R=W-20,top=24,mid=H*0.62,bot=H-24;var mn=Math.min.apply(0,P)*0.98,mx=Math.max.apply(0,P)*1.02,vm=Math.max.apply(0,V);
function X(d){return L+(R-L)*d/59}function Y(p){return mid-(mid-top)*(p-mn)/(mx-mn)}
x.strokeStyle=C.rule;x.beginPath();x.moveTo(L,mid);x.lineTo(R,mid);x.stroke();
var a=0;for(var i=10;i<40;i++)a+=P[i];a/=30;x.setLineDash([4,4]);x.strokeStyle=C.muted;x.beginPath();x.moveTo(X(10),Y(a));x.lineTo(X(39),Y(a));x.stroke();x.setLineDash([]);T(x,'30일 평균',X(10),Y(a)-10,{s:11,c:C.muted});
x.strokeStyle=C.gfp;x.lineWidth=2.2;x.beginPath();for(var d=0;d<=n&&d<60;d++){d?x.lineTo(X(d),Y(P[d])):x.moveTo(X(d),Y(P[d]))}x.stroke();
for(var d=0;d<=n&&d<60;d++){var h=(bot-mid-8)*V[d]/vm;x.fillStyle=d>=40&&d<46?C.stain:'#c9b3d3';x.fillRect(X(d)-3,bot-h,6,h)}
x.strokeStyle=C.eye;x.setLineDash([3,3]);x.beginPath();x.moveTo(X(40),top);x.lineTo(X(40),bot);x.stroke();x.setLineDash([]);T(x,'사건 공시',X(40)+4,top+6,{s:12,c:C.eye,b:1});
T(x,'주가',8,top+10,{s:12,c:C.gfp,b:1});T(x,'거래량',8,mid+16,{s:12,c:C.stain,b:1});T(x,'60일',R,H-8,{a:'right',s:11,c:C.muted});
});})();
/* 실험 4: 평가 지수로 거르기 + 기사 + 메일 */
(function(){var cv=$('#p4_cv'),bar=$('#p4_bar'),R=rng(42),names=['다온전자','한별제약','가람조선','새솔식품','누리통신','하늬화학','바름건설','도담게임','온새미로봇','미리내항공','라온바이오','슬기은행'],ev=['자사주 매입','대표 교체','실적 발표','신규 공장','사무실 이전','배당 확대','수주 공시','특허 등록','지분 변동','신제품 출시','공장 화재','합병 검토'];
var items=names.map(function(n,i){return {n:n,e:ev[i],fame:Math.round(20+R()*170),event:Math.round(20+R()*170),shock:Math.round(10+R()*180),theme:R()<0.3?1:0,old:Math.round(80+R()*400),neu:0}});items.forEach(function(o){o.neu=Math.round(o.old*(0.7+R()*0.8))});
var t=-1,env=-1,best=null;
function val(o){return .3*o.fame+.3*o.event+.3*o.shock+(+$('#p4_w').value)*o.theme}
function sum(){var th=+$('#p4_th').value;$('#p4_th_v').textContent=th;$('#p4_w_v').textContent=$('#p4_w').value;var pass=items.filter(function(o){return val(o)>=th});best=items.slice().sort(function(a,b){return val(b)-val(a)})[0];
 $('#p4_k1').textContent='12건';$('#p4_k2').textContent=pass.length+'건';$('#p4_k3').textContent=(12-pass.length)+'건';$('#p4_k4').textContent=val(best).toFixed(1);
 $('#p4_say').innerHTML='기준선 '+th+'점: 12건 중 <b>'+pass.length+'건</b>이 기사가 됩니다.'+(pass.length>8?' 거의 다 통과하네요. 거르는 의미가 줄었어요.':pass.length===0?' 하나도 통과하지 못했어요. 기준선이 너무 높습니다.':'')}
function article(){var o=best,ch=(o.neu-o.old)/o.old*100,el=$('#p4_art');el.innerHTML='<h5></h5><p></p><p class="note">자동 생성 · 평가 지수 '+val(o).toFixed(1)+'점 · 가상 회사</p>';
 typer($('h5',el),'['+o.e+'] '+o.n+', 영업이익 '+(ch>=0?'증가':'감소')+' 전환점 될까');
 setTimeout(function(){typer($('p',el),o.n+'(가상)가 오늘 '+o.e+' 공시를 냈다. 직전 분기 영업이익은 '+o.old+'억 원, 이번 분기는 '+o.neu+'억 원으로 '+Math.abs(ch).toFixed(1)+'% '+(ch>=0?'늘었다':'줄었다')+'. 회사 점수 '+o.fame+', 사건 점수 '+o.event+', 시장 반응 점수 '+o.shock+(o.theme?', 테마 관련 종목':'')+'이다. 이 기사는 정해진 평가 지수로 골라 자동으로 작성됐다.',14)},RM?0:900);env=0}
$('#p4_th').oninput=sum;$('#p4_w').oninput=sum;$('#p4_go').onclick=function(){t=0;env=-1;sum()};sum();
$('#p4_say').innerHTML+=' ▶ 버튼을 눌러 흘려보내 보세요.';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H,th=+$('#p4_th').value;grid(x,W,H);stamp(x,W,'가상 소식 12건 · 점수는 예시');
var gate=W*0.52;x.fillStyle=C.amber;x.fillRect(gate-3,30,6,H-80);T(x,'평가 지수 문 (기준선 '+th+')',gate,20,{a:'center',b:1,s:12,c:C.amber});
rr(x,W-150,H/2-60,130,120,10,'#e7f5ec',C.gfp,2);T(x,'기사 생성부',W-85,H/2-40,{a:'center',b:1,c:C.gfp});T(x,'통과 → 기사',W-85,H/2-20,{a:'center',s:11,c:C.muted});
T(x,'탈락(보관) ↓',14,H-104,{s:11,c:C.muted,b:1});
if(t>=0){t+=dt*(RM?100:1);var done=0;items.forEach(function(o,i){var s=t-i*0.55;if(s<0)return;var v=val(o),ok=v>=th,X,Y=40+(i%6)*34,p=Math.min(s/1.6,1);
 if(p<1){X=lerp(10,gate-70,p)}else{var q=Math.min((s-1.6)/1.2,1);var rj=items.slice(0,i).filter(function(z){return val(z)<th}).length;X=ok?lerp(gate-70,W-150,q):lerp(gate-70,14+(rj%4)*118,q);Y=ok?lerp(Y,H/2-50+(i%4)*24,q):lerp(Y,H-22-Math.floor(rj/4)*28,q);if(q>=1)done++}
 rr(x,X,Y-12,110,26,6,p<1?'#fff':ok?'#e7f5ec':'#eef2f6',p<1?C.rule:ok?C.gfp:'#b7c0ca');T(x,o.n,X+6,Y+1,{s:12,b:1,c:p<1||ok?C.text:'#9aa4af'});T(x,v.toFixed(0),X+104,Y+1,{a:'right',s:12,c:ok?C.gfp:C.muted})});
 if(done>=12&&env<0)article()}
else{T(x,'▶ 버튼을 누르면 소식 12건이 들어옵니다',W*0.26,H/2,{a:'center',s:14,c:C.muted})}
if(env>=0){env+=dt*(RM?10:0.5);var e=Math.min(env,1),ex=lerp(W-90,W-40,e),ey=lerp(H/2+30,H-40,e);rr(x,ex-16,ey-10,32,20,3,'#fff',C.info,1.5);x.strokeStyle=C.info;x.beginPath();x.moveTo(ex-16,ey-10);x.lineTo(ex,ey+2);x.lineTo(ex+16,ey-10);x.stroke();if(e>=1)T(x,'구독자 메일 발송(도면 4)',W-20,H-12,{a:'right',s:11,c:C.info,b:1})}
});
Loop.add(bar,function(){var f=fit(bar),x=f.x,W=f.W,H=f.H;x.fillStyle='#fff';x.fillRect(0,0,W,H);if(!best||env<0){T(x,'기사가 써지면 그래프가 나타나요',W/2,H/2,{a:'center',s:12,c:C.muted});return}
 var o=best,m=Math.max(o.old,o.neu)*1.15,bh=H-50;[[o.old,'직전 분기','#9aa4af'],[o.neu,'이번 분기',o.neu>=o.old?C.gfp:C.eye]].forEach(function(b,i){var h=bh*b[0]/m,X=W*0.25+i*W*0.3;x.fillStyle=b[2];x.fillRect(X,H-26-h,W*0.18,h);T(x,b[0]+'억',X+W*0.09,H-32-h,{a:'center',s:12,b:1});T(x,b[1],X+W*0.09,H-12,{a:'center',s:12,c:C.muted})});T(x,'영업이익 비교',8,12,{s:12,b:1})});
})();
/* 대결 */
(function(){$('#duel_seed').oninput=function(){$('#duel_seed_v').textContent=this.value};
$('#duel_go').onclick=function(){var R=rng(100+(+$('#duel_seed').value)),L=[];for(var i=0;i<30;i++){var o={fame:R()*200,event:R()*200,shock:R()*200,theme:R()<.3?1:0,time:R()};o.value=.3*o.fame+.3*o.event+.3*o.shock+20*o.theme;o.read=.35*o.fame+.2*o.event+.35*o.shock+15*o.theme+gauss(R)*18;L.push(o)}
 var truth=L.slice().sort(function(a,b){return b.read-a.read}).slice(0,5);function hit(s){return s.filter(function(o){return truth.indexOf(o)>=0}).length}
 var r=hit(L.slice().sort(function(a,b){return b.time-a.time}).slice(0,5)),f=hit(L.slice().sort(function(a,b){return b.value-a.value}).slice(0,5));
 var er=$('#duel_r'),ef=$('#duel_f');er.textContent='…';ef.textContent='…';$('#duel_v').textContent='하루가 숫자를 세는 중…';
 setTimeout(function(){er.textContent=r+' / 5';ef.textContent=f+' / 5';var v=f>r?'초파리 연구원 승! 평가 지수 상위 5건이 '+f+'건을 맞혔고, 최신순은 '+r+'건이었습니다.':f<r?'주판봇 승! 이번 날은 최신순이 더 맞혔네요. 우연도 크게 작용합니다.':'무승부! 둘 다 '+f+'건.';
 $('#duel_v').innerHTML='<b>하루:</b> 주판봇 '+r+'건, 초파리 '+f+'건이에요!<br><b>박사(조건부 판정):</b> '+v+' 단, 이 세계는 "독자 반응이 회사·사건·시장 점수를 따른다"고 우리가 정해 둔 모형입니다. 실제 서비스라면 독자 반응 기록으로 비율을 다시 맞춰야 해요.'},RM?0:700)}})();
'''

quizd = {
 'q1': {'q': '크롤링과 파싱의 차이로 맞는 것은?', 'o': ['둘은 같은 말이다', '크롤링은 문서를 가져오고, 파싱은 그 안에서 값을 꺼낸다', '파싱은 문서를 가져오고, 크롤링은 값을 꺼낸다'], 'a': 1, 'why': '원문 [0043]처럼 실적 공시 문서를 가져온 뒤(크롤링) 매출·영업이익 숫자를 꺼냅니다(파싱).'},
 'q2': {'q': '회사 5곳 중 3등의 순위 점수는? (맨 위 200, 맨 아래 0)', 'o': ['50점', '100점', '150점'], 'a': 1, 'why': '200 × (5 − 3) ÷ (5 − 1) = 100. 원문도 가운데 순위에 100점을 준다고 했어요.'},
 'q3': {'q': '종목 주가가 +12%, 같은 날 시장 지수가 +10%였다. "종목만의 움직임"에 가까운 것은?', 'o': ['+22%포인트', '+12%포인트', '+2%포인트'], 'a': 2, 'why': '시장 전체 움직임(10%)을 빼면 약 2%포인트만 그 종목의 몫입니다.'},
 'q4': {'q': '기준선을 낮추면 생기는 일은?', 'o': ['기사 수가 줄어든다', '기사 수가 늘고 거르는 효과가 약해진다', '평가 지수가 바뀐다'], 'a': 1, 'why': '평가 지수는 그대로이고, 통과하는 문턱만 낮아져 더 많은 소식이 기사가 됩니다.'},
}

P = 'lab:'
kgn = [
 node(P+'method/crawling-parsing', 'Method', '크롤링·파싱', 'crawling and parsing', PG, '#lv1', '문서를 자동으로 가져오고(크롤링) 그 안의 값을 꺼내는(파싱) 수집 방법.'),
 node(P+'metric/fame-index', 'Metric', '명성 지수', 'fame index', PG, '#lv2', '시가총액·업력·시장 점유율의 순위 점수를 비율로 합친 회사 점수.'),
 node(P+'concept/rank-score', 'Concept', '순위 점수', 'rank-based score', PG, '#lv2', '단위가 다른 값을 순위로 바꾸어 0~200점처럼 같은 잣대로 만드는 방법.', domain=('stats',)),
 node(P+'metric/event-weight', 'Metric', '이벤트 중요도 지수', 'event weight', PG, '#lv3', '사건의 발생 빈도와 기사화 빈도를 기초로 한 사건 점수.'),
 node(P+'metric/market-shock', 'Metric', '시장 파급력 지수', 'market shock index', PG, '#lv3', '종목의 주가 변화도와 거래량 변화도를 기초로 한 시장 반응 점수.', domain=('fin',)),
 node(P+'concept/change-rate', 'Concept', '변화율', 'rate of change', PG, '#lv3', '(오늘 값 − 평균값) ÷ 평균값으로 계산하는 증가·감소 비율.', domain=('stats',)),
 node(P+'metric/theme-index', 'Metric', '테마 지수', 'theme indicator', PG, '#lv3', '종목이 테마주이면 1, 아니면 0인 표시값.'),
 node(P+'metric/value-index', 'Metric', '평가 지수', 'evaluation value', PG, '#lv4', '명성·이벤트·시장 파급력·테마 지수를 합쳐 데이터의 중요도를 나타낸 점수.'),
 node(P+'method/threshold-filtering', 'Method', '기준선 필터링', 'threshold filtering', PG, '#lv4', '점수가 기준선을 넘은 항목만 남기는 거르기.'),
 node(P+'method/robot-journalism', 'Method', '로봇 저널리즘', 'robot journalism', PG, '#why', '컴퓨터 소프트웨어로 기사를 자동으로 생성하는 기술.'),
 node(P+'claim/kr10-2135712-claim1', 'Claim', '평가 지수로 걸러 주식 기사를 생성하는 장치(청구항 1)', 'Claim 1 of KR 10-2135712', PG, '#claims', level=3, src=[{'ref': 'kr102135712', 'loc': '청구항 1'}]),
 node(P+'limit/too-many-items', 'Limitation', '모으기만 하면 너무 많다', 'information overload', PG, '#lv1', '하루 수백 건을 모두 기사로 쓰면 독자가 중요한 것을 찾지 못한다.'),
 node(P+'limit/fame-only', 'Limitation', '회사 점수만으로는 사건의 무게를 모른다', 'fame ignores event size', PG, '#lv2', '유명한 회사의 사소한 소식도 높게 평가될 수 있다.'),
 node(P+'question/weight-choice', 'Question', '네 점수의 비율은 무엇으로 정해야 하나?', 'How to set the weights?', PG, '#duel', '원문은 비율을 정하지 않았다. 독자 반응 기록 등으로 맞추는 방법을 따로 정해야 한다.', conf='mid'),
 node(P+'work/kr102135712', 'Work', '주식 기사 생성 장치 및 방법', 'Apparatus and method for generating stock articles', PG, '#top'),
]
kge = [
 edge(P+'method/crawling-parsing', 'prerequisiteOf', P+'metric/value-index', '#lv1'),
 edge(P+'concept/rank-score', 'prerequisiteOf', P+'metric/fame-index', '#lv2'),
 edge(P+'concept/rank-score', 'prerequisiteOf', P+'metric/event-weight', '#lv3'),
 edge(P+'concept/change-rate', 'prerequisiteOf', P+'metric/market-shock', '#lv3'),
 edge(P+'metric/fame-index', 'partOf', P+'metric/value-index', '#lv4'),
 edge(P+'metric/event-weight', 'partOf', P+'metric/value-index', '#lv4'),
 edge(P+'metric/market-shock', 'partOf', P+'metric/value-index', '#lv4'),
 edge(P+'metric/theme-index', 'partOf', P+'metric/value-index', '#lv4'),
 edge(P+'metric/value-index', 'prerequisiteOf', P+'method/threshold-filtering', '#lv4'),
 edge(P+'method/threshold-filtering', 'partOf', P+'method/robot-journalism', '#lv4'),
 edge(P+'method/crawling-parsing', 'hasLimitation', P+'limit/too-many-items', '#lv1'),
 edge(P+'limit/too-many-items', 'addressedBy', P+'metric/fame-index', '#lv2'),
 edge(P+'metric/fame-index', 'hasLimitation', P+'limit/fame-only', '#lv2'),
 edge(P+'limit/fame-only', 'addressedBy', P+'metric/market-shock', '#lv3'),
 edge(P+'metric/value-index', 'raises', P+'question/weight-choice', '#duel'),
 edge(P+'claim/kr10-2135712-claim1', 'assertedIn', P+'work/kr102135712', '#claims'),
]
refs = [patent_ref('kr102135712', '주식 기사 생성 장치 및 방법', '10-2135712', '등록특허 (등록 2020-07-14, 출원 2017-12-29, 공개 10-2019-0081130)', 2020, '특허권자 (주)엠로보', '발명자 안상선')]
refs[0]['lab']['supports'] = [P+'claim/kr10-2135712-claim1']

PAGE = {
 'num': NUM, 'title': TITLE,
 'desc': '등록특허 10-2135712 「주식 기사 생성 장치 및 방법」을 주판봇과 초파리 연구원의 만담과 움직이는 대시보드로 쉽게 소개합니다. 명성 지수·이벤트 중요도·시장 파급력·테마 지수로 평가 지수를 만들어 기사를 고르는 원리.',
 'nav': [('why', '왜'), ('big', '큰 그림'), ('lv1', '1 모으기'), ('lv2', '2 회사 점수'), ('lv3', '3 사건·시장'), ('lv4', '4 거르고 쓰기'), ('claims', '청구항'), ('duel', '대결'), ('outro', '정리'), ('kg', '색인')],
 'body': body, 'js': js, 'quiz': quizd,
 'footnote': '원자료: 대한민국 등록특허공보 10-2135712 (2020-07-20 공고), 「주식 기사 생성 장치 및 방법」, 특허권자 (주)엠로보, 발명자 안상선. 페이지 속 회사 이름과 숫자는 모두 가상입니다.',
 'kg': {'version': '1.0', 'page': PG, 'nodes': kgn, 'edges': kge},
 'refs': refs,
 'meta': {'title': TITLE, 'number': NUM, 'series': SERIES, 'about': [P+'metric/value-index', P+'metric/fame-index', P+'metric/market-shock', P+'method/robot-journalism'],
          'basedOn': ['kr102135712'], 'educationalLevel': '입문', 'creator': [{'name': AUTHOR, 'role': 'author'}], 'contributor': [{'name': 'AI 보조 제작', 'role': 'assistant'}],
          'date': '2026-12-04', 'version': '1.0', 'language': ['ko'], 'license': '', 'url': '', 'registry': 'KG_00_registry 0.2', 'learningResourceType': 'interactive explainer', 'seeAlso': '',
          'suggestedCitation': '안상선 (2026). ' + TITLE + '. ' + SERIES + ' 01, v1.0.'},
}
