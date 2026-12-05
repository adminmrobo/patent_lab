# -*- coding: utf-8 -*-
# 02 로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템 (등록특허 10-2618473)
from lab import *

PG = '02_crypto_robot_journalism'
NUM = '02'
TITLE = '뉴스 반응으로 코인의 흔들림을 읽다 — 로봇 저널리즘 암호화폐 분석 뉴스 (등록특허 10-2618473)'

hero = hero_html(NUM, '뉴스 반응으로 코인의 흔들림을 읽다',
    '기초 자산이 없어 가격 차트만으로는 설명이 어려운 암호화폐. <b>뉴스와 댓글의 반응</b>을 봇으로 모아 흔들림(가격 변동성)을 설명하는 지표를 만들고, 로봇 기자가 기사를 씁니다.',
    [('g', '등록특허 10-2618473'), ('', '출원 2018-04-30 · 등록 2023-12-21'), ('', '특허권자 안상선'), ('i', '발명자 안상선 (등록 공보 기준)'), ('a', '청구항 1~4·7·8·9·11 유지')],
    ['봇(자동 수집 프로그램)이 코인 관련 뉴스·거래소 가격·클릭·댓글을 모으고, 단어의 빈도·짝꿍·연결망을 분석해 지표를 만든 뒤 기사를 자동으로 씁니다.',
     '코인은 주식과 달리 회사 실적 같은 기초 자산이 없어서, 사람들의 관심과 반응이 가격 흔들림을 설명하는 몇 안 되는 단서입니다.',
     '여론 모니터링, 브랜드 평판 분석, 위기 신호 감지처럼 "말의 흐름을 숫자로" 바꾸는 일에 그대로 쓰입니다.'],
    [('Bot', '봇. 사람 대신 정해진 일을 자동으로 반복하는 프로그램'), ('N-gram', '엔그램. 붙어서 나오는 단어 묶음(2개면 2-gram)'), ('buzz', '버즈량. 인터넷에서 오가는 말의 양'), ('Textom', '텍스톰. 원문이 키워드 연결망 분석에 쓴다고 적은 텍스트 분석 도구')])

why = sec('why', '?', '왜 이런 장치가 필요했나', '상황: 흔들림은 큰데 설명할 근거가 없다', talk([
    ('doc', 'think', '친구가 코인을 샀는데 하루에 10%씩 오르내린대요. "왜 이렇게 흔들려?" 하고 물으면 뭐라고 답하겠어요?'),
    ('robo', 'wow', '차트를 보면 되지! 선이 올라가면 오르는 거고!'),
    ('fly', 'arms', '선이 왜 올라갔는지는 차트에 안 써 있어. 주식은 회사 실적이라도 있지만 코인은 그런 기초 자산이 없어.'),
    ('sia', 'think', '그럼 무엇으로 설명해요?'),
    ('doc', 'board', '원문은 사람들의 <b>관심과 반응</b>에 주목했어요. 뉴스가 얼마나 나오고, 얼마나 클릭되고, 댓글이 얼마나 달리는지요. 먼저 흔들림이 얼마나 큰지부터 봅시다.'),
]) + panel('p0', '실험 0 · 세 자산의 흔들림 비교 (원문 도면 1의 생각을 모형으로)', btn('▶ 120일 다시 그리기', 'primary', 'id="p0_go"'), 260, aria='금, 외환, 가상 코인의 가격 흐름과 하루 변동 폭 비교',
         kpis=[('p0_k1', '금 하루 흔들림(표준편차)', 'a'), ('p0_k2', '외환 하루 흔들림', 'g'), ('p0_k3', '가상 코인 하루 흔들림', 'r'), ('p0_k4', '코인 ÷ 외환', 'm')]) +
    pair('같은 바람에도 큰 나무는 조금, 풍선은 크게 흔들린다.', '원문 도면 1은 암호화폐의 변동성이 금·외환보다 지나치게 크다고 보여 줍니다([0009]). 아래 숫자는 설명용 모형입니다.', '이 특허에서는'))

big = sec('big', '◎', '큰 그림 — 특허 기계를 돌려 봅시다', '도면 2 블록도: 수집부(10) → 분석부(20: 21·22·23) → 콘텐츠 생성부(30) → 고객사(40)',
    '<div class="panel"><div class="ptitle">분석 뉴스 콘텐츠 서비스 시스템 — 말이 기사가 되기까지</div><div class="cwrap"><canvas class="wide" id="pipe_cv" data-h="300" role="img" aria-label="뉴스·거래소·댓글에서 봇이 모은 정보가 세 분석부를 거쳐 기사가 되고 고객사로 가는 흐름"></canvas></div>'
    '<div class="insight">네모를 누르면 해당 단계로 갑니다. 분석부(20)는 단순 빈도(21) → 확률 빈도(22) → 네트워크(23) 순서로 단어를 점점 깊게 봅니다.</div></div>'
    '<div class="flow"><span class="s" data-go="#lv1">1 봇 수집</span><i>→</i><span class="s" data-go="#lv2">2 단순 빈도</span><i>→</i><span class="s" data-go="#lv3">3 짝꿍 단어</span><i>→</i><span class="s" data-go="#lv4">4 연결망과 지표</span><i>→</i><span class="s" data-go="#lv5">5 로봇 기사</span><i>→</i><span class="s" data-go="#duel">대결</span></div>'
    '<p class="note">개념정리: 많이 모아도 세기만 하면 속는다(2의 한계) → 함께 나오는 단어를 본다(3) → 연결의 세기로 지표를 만든다(4) → 지표로 기사를 쓴다(5).</p>')

lv1 = step('lv1', '1', '봇 수집 — 정보와 반응을 함께', '방법: 자동 수집 봇 · 청구항 1·2·3·4',
    talk([
        ('doc', 'think', '봇이 모으는 재료는 두 바구니예요. "코인에 관한 정보"와 "그 정보에 대한 사람들의 반응".'),
        ('robo', 'happy', '정보 바구니엔 가격! 반응 바구니엔… 음, 그것도 가격!'),
        ('fly', 'point', '틀렸어. 원문 청구항 2·3을 봐. 정보는 발행 기관의 평판, 포스팅 빈도, 거래소끼리의 가격 차이와 등락 폭. 반응은 뉴스 클릭 수와 댓글 버즈량이야.'),
        ('moa', 'think', '거래소끼리 가격이 달라요? 같은 코인인데요?'),
    ]) +
    why_math('<p><b>문제 상황:</b> 코인 소식은 뉴스·게시판·거래소에 흩어져 있고, 밤낮없이 바뀝니다.</p><p><b>앞 방법의 한계:</b> 사람이 검색해 모으면 늦고, 반응(클릭·댓글)은 거의 놓칩니다.</p><p><b>해법:</b> 키워드와 연관어(원문 예: 암호, 화폐, 가상, 디지털)가 든 뉴스·댓글을 ' + jt('스크립트', '정해진 순서대로 자동 실행되는 작은 프로그램') + '로 실시간 수집합니다(청구항 4).</p><p class="easy">쉽게 말하면: 시장 골목마다 기자를 세워 두고 "무슨 말이 오가나"와 "사람들이 얼마나 몰렸나"를 함께 적어 오게 하는 것.</p>',
             say('asst', 'shock', '거래소 가격 차이는 어떻게 숫자로 만들어요?') + '<p><b>학교 수학으로 보면:</b> 최댓값·최솟값과 비율.</p><div class="eq">가격 차이율 = (<b>가장 비싼 곳</b> − <em>가장 싼 곳</em>) ÷ <em>가장 싼 곳</em></div>'
             '<p><b>숫자로 한 번 해 보기:</b> 가상 코인 A가 가 거래소 1,020원, 나 거래소 1,005원, 다 거래소 1,000원이면 (1,020 − 1,000) ÷ 1,000 = <b>2.0%</b>. 같은 날 최고 1,080원·최저 950원이면 등락 폭은 130원, 최저가 기준 약 <b>13.7%</b>.</p>'
             + say('asst', 'spark', '가격 차이가 벌어지면 시장이 들썩인다는 신호겠네요!')) +
    pair('운동회 날 운동장 둘레를 돌며 "어느 줄이 제일 시끄러운가"와 "무슨 말을 하나"를 함께 적는 기록 담당.', '봇이 뉴스·댓글·거래소를 돌며 정보(평판·빈도·가격 차이)와 반응(클릭·버즈)을 함께 모은다(원문 [0043]).', '이 특허에서는') +
    talk([('robo', 'calc', '봇 속도를 최대로! 전부 다 긁어 와!'), ('fly', 'magnify', '좋아, 대신 아래에서 키워드가 든 카드만 바구니에 담기는지 봐. 아무거나 담으면 쓰레기통이 돼.')]) +
    panel('p1', '실험 1 · 봇이 뉴스 골목을 돈다', rng_in('p1_s', '봇 속도', 1, 5, 2) + btn('▶ 수집 시작', 'primary', 'id="p1_go"'), 300, aria='뉴스 카드가 흘러가고 봇이 키워드가 든 카드를 수집하며, 세 거래소 가격이 실시간으로 흔들린다',
          kpis=[('p1_k1', '수집한 뉴스', 'g'), ('p1_k2', '누적 클릭 수', 'a'), ('p1_k3', '누적 댓글(버즈)', 'm'), ('p1_k4', '거래소 가격 차이율', 'r')]) +
    explain('풀이', '<p>위쪽 띠에 흘러가는 카드가 뉴스입니다. 키워드가 든 카드만 초록 테두리로 바뀌며 바구니로 들어갑니다.</p><p>아래쪽 세 막대는 같은 가상 코인의 거래소별 가격입니다. 막대 높이가 벌어질수록 가격 차이율이 커져요.</p><p>업무에서는: "무슨 말이 나왔나"와 "얼마나 반응했나"를 따로 저장해 두어야 나중에 둘을 견줄 수 있습니다.</p>') +
    lim('키워드가 들어 있다고 다 코인 이야기는 아닙니다. "가상"은 가상현실 게임 기사에도, "화폐"는 나라 돈 이야기에도 나와요. 세기만 하면 속는 문제는 단계 2·3에서 다룹니다.') +
    code([("re.search('암호|화폐|가상|디지털', title)", '키워드가 든 기사만 고른다'), ('(max(p) - min(p)) / min(p)', '거래소 가격 차이율')]) + quiz('q1'))

lv2 = step('lv2', '2', '단순 빈도 분석 — 어떤 말이 많이 나왔나', '방법: 출현 빈도 · 청구항 1·8 (b1)',
    talk([
        ('doc', 'think', '모은 기사에서 어떤 단어가 몇 번 나왔는지부터 셉니다. 가장 기본이죠.'),
        ('robo', 'wow', '세는 건 내 전문! 많이 나온 단어가 곧 정답!'),
        ('fly', 'point', '많이 나온 건 "요즘 관심사"라는 뜻이지, 가격과 관련 있다는 뜻은 아니야.'),
        ('asst', 'smile', '그래도 시작은 세는 거군요.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 하루 수백 건 기사를 사람이 다 읽을 수 없습니다.</p><p><b>해법:</b> 주제 키워드와 연관 키워드가 몇 번 나왔는지 세어 오늘의 관심 지도를 그립니다(청구항 1 단순 빈도 분석부 21).</p><p class="easy">쉽게 말하면: 교실 칠판에 오늘 가장 많이 들린 말을 바를 정(正) 자로 세는 것.</p>',
             say('asst', 'shock', '출현 빈도는 그냥 개수예요?') + '<p><b>학교 수학으로 보면:</b> 도수분포표와 상대도수.</p><div class="eq">상대도수 = <b>그 단어가 나온 기사 수</b> ÷ <em>전체 기사 수</em></div>'
             '<p><b>숫자로 한 번 해 보기:</b> 기사 50건 중 "규제"가 든 기사가 20건이면 20 ÷ 50 = <b>0.4</b>, 곧 40%. "해킹"이 5건이면 0.1.</p>' + say('asst', 'spark', '개수를 전체로 나누면 날마다 기사 수가 달라도 비교할 수 있네요!')) +
    pair('급식 설문에서 "맛있다"가 몇 번 나왔는지 세기.', '주제 키워드(코인)와 연관 키워드(규제·해킹·거래소·상장…)의 출현 빈도를 센다(원문 [0045]).', '이 특허에서는') +
    talk([('sia', 'think', '오늘이 "규제 소식이 쏟아진 날"로 바뀌면 막대가 어떻게 바뀌나요?'), ('doc', 'front', '아래 "오늘의 분위기"를 바꿔 보세요. 같은 세기 방법이 날마다 다른 그림을 그립니다.')]) +
    panel('p2', '실험 2 · 기사가 들어올 때마다 자라는 빈도 막대', '<div class="group"><span class="glabel">오늘의 분위기</span>' + btn('평온한 날', 'tog', 'data-m="0" aria-pressed="true"') + btn('규제 소식', 'tog', 'data-m="1" aria-pressed="false"') + btn('해킹 사고', 'tog', 'data-m="2" aria-pressed="false"') + '</div>' + btn('▶ 기사 60건 흘려보내기', 'primary', 'id="p2_go"'), 300, aria='단어별 출현 빈도 막대가 기사가 들어올 때마다 자라는 그림') +
    explain('풀이', '<p>막대 길이는 그 단어가 든 기사 수, 옆 숫자는 상대도수입니다.</p><p>"해킹 사고"를 고르면 해킹·보안 막대가 자랍니다. 그런데 "가상"처럼 코인과 상관없는 기사에서도 자주 나오는 단어도 함께 자라요.</p><p>업무에서는: 빈도 1등은 "오늘의 화제"로 쓰고, 원인 해석은 다음 단계에 맡깁니다.</p>') +
    lim('단순 빈도는 단어가 <b>어떤 단어와 함께</b> 나왔는지 모릅니다. "가상"이 100번 나와도 절반이 가상현실 게임 기사라면 코인과 무관하죠. 그래서 다음 단계에서 짝꿍 단어를 봅니다.') +
    code([('Counter(words)', '단어별로 개수를 센다'), ('count / n_articles', '상대도수로 바꾼다')]) + quiz('q2'))

lv3 = step('lv3', '3', '확률 빈도(N-gram) — 누가 누구와 함께 나오나', '방법: 동시 출현과 밀집 · 청구항 1·8 (b2)',
    talk([
        ('doc', 'think', '이제 "함께 나오는가"를 봅니다. 원문은 이것을 동시 출현과 밀집 정도라고 불러요.'),
        ('robo', 'happy', '"가상"과 "화폐"가 둘 다 많으면 둘이 친한 거겠지!'),
        ('fly', 'point', '둘 다 많다고 같은 기사에 나온 건 아니야. 같은 기사, 아니 바로 옆자리에 붙어 나와야 짝꿍이지. 그게 N-gram이야.'),
        ('moa', 'smile', '"가상 화폐"와 "가상 현실"처럼요?'),
    ]) +
    why_math('<p><b>문제 상황:</b> 같은 단어도 짝에 따라 뜻이 바뀝니다. "가상 화폐"와 "가상 현실".</p><p><b>앞 방법의 한계:</b> 단순 빈도는 짝을 구분하지 못합니다.</p><p><b>해법:</b> 주제 키워드와 연관 키워드가 <b>같은 기사에 함께 나온 비율</b>, 바로 붙어 나온 묶음(' + jt('N-gram', '붙어서 나오는 N개 단어 묶음. 2-gram은 두 단어 묶음') + ')을 셉니다(분석부 22).</p><p class="easy">쉽게 말하면: 누가 인기 많은지(단순 빈도)보다 누가 누구랑 같이 다니는지(동시 출현)를 보는 것.</p>',
             say('asst', 'shock', '"함께 나온 비율"은 어떻게 계산해요?') + '<p><b>학교 수학으로 보면:</b> 조건부 확률.</p><div class="eq">P(<b>B</b> | <em>A</em>) = <b>A와 B가 함께 나온 기사 수</b> ÷ <em>A가 나온 기사 수</em></div>'
             '<table class="tb"><tr><th>조각</th><th>읽는 법 · 뜻</th></tr><tr><td>P( )</td><td>"피" — 확률</td></tr><tr><td>B | A</td><td>"A일 때 B" — A가 나온 기사들 안에서 B가 나올 비율</td></tr></table>'
             '<p><b>숫자로 한 번 해 보기:</b> "코인"이 든 기사 40건 중 "규제"도 든 기사가 18건이면 18 ÷ 40 = <b>0.45</b>. 반대로 "가상"이 든 기사 30건 중 "화폐"가 바로 뒤에 붙은 것이 12건이면 0.4 — 나머지 18건은 다른 짝(현실·공간 등)이었다는 뜻.</p>' + say('asst', 'spark', '짝꿍 비율을 보면 "가상"이 어떤 뜻으로 쓰였는지 알 수 있군요!')) +
    pair('친구 사진첩에서 "누가 누구랑 같이 찍혔나"를 세면 진짜 단짝이 보인다.', '주제 키워드와 연관 키워드의 동시 출현·밀집 정도를 분석한다(원문 [0046]).', '이 특허에서는') +
    talk([('robo', 'calc', '격자판에서 제일 진한 곳이 정답!'), ('fly', 'magnify', '진한 곳을 누르면 그 짝이 든 기사 제목이 떠. 진짜 코인 기사인지 직접 확인해.')]) +
    panel('p3', '실험 3 · 동시 출현 격자판 (누를 수 있어요)', btn('▶ 기사 80건으로 다시 세기', 'primary', 'id="p3_go"') + '<span class="note">격자를 누르면 아래에 그 짝이 함께 나온 기사 예시가 나옵니다.</span>', 340, aria='단어 짝마다 함께 나온 비율을 색 진하기로 보여 주는 격자') +
    explain('풀이', '<p>가로줄 단어(A)가 나온 기사 가운데 세로줄 단어(B)도 나온 비율이 P(B|A)입니다. 진할수록 단짝입니다.</p><p>"가상"줄을 보면 "현실·게임" 쪽도 진합니다. 단순 빈도가 왜 속았는지 한눈에 보여요.</p><p>업무에서는: 브랜드 이름이 어떤 단어와 함께 언급되는지가 평판 보고서의 핵심입니다.</p>') +
    lim('짝꿍 비율은 두 단어씩만 봅니다. 여러 단어가 얽힌 큰 흐름(규제 → 거래소 → 해킹 …)은 다음 단계의 연결망으로 봅니다.') +
    code([("ngrams(tokens, 2)", '붙어 나온 두 단어 묶음'), ('both[a][b] / count[a]', 'P(B|A) 계산')]) + quiz('q3'))

lv4 = step('lv4', '4', '연결망과 변동성 지표 — 말의 지도를 숫자 하나로', '방법: 키워드 연결망 → 지표 · 청구항 1·8 (b3)',
    talk([
        ('doc', 'think', '짝꿍 관계를 모두 이으면 단어들의 연결망이 됩니다. 원문은 이 연결망을 분석해 "가격 변동성을 설명하는 지표"를 만든다고 했어요.'),
        ('robo', 'wow', '지표가 오르면 가격도 오른다! 이제 미래가 보인다!'),
        ('fly', 'arms', '스톱. 원문은 "변동성을 설명한다"고 했지, 방향을 맞힌다고 하지 않았어. 흔들림의 크기와 오르내림의 방향은 달라.'),
        ('sia', 'think', '그럼 지표가 정말 흔들림을 설명하는지는 어떻게 확인해요?'),
        ('doc', 'judge', '지표와 실제 흔들림을 나란히 놓고 함께 움직이는지 봅니다. 상관계수라는 숫자로요.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 단어 짝이 수십 개면 사람이 한눈에 판단할 수 없습니다.</p><p><b>해법:</b> 짝꿍 비율을 선 굵기로 이은 연결망을 만들고, 걱정 신호 단어(규제·해킹·폐쇄 등)로 이어진 연결의 세기를 더해 하루 지표 하나로 만듭니다. <span class="note">(어떤 단어 묶음을 쓸지는 원문이 정하지 않아 이 페이지가 정한 예시입니다.)</span></p><p class="easy">쉽게 말하면: 반 전체의 수군거림 지도에서 "걱정 쪽 줄이 얼마나 굵어졌나"를 매일 재는 것.</p>',
             say('asst', 'shock', '상관계수 r은 뭐예요? 무서운 기호 같아요.') + '<p><b>학교 수학으로 보면:</b> 산점도와 상관관계(통계 단원).</p><div class="eq">r = 두 값이 <b>함께 오르내리는 정도</b> (−1 ~ +1)</div>'
             '<table class="tb"><tr><th>r 값</th><th>뜻</th></tr><tr><td>+1에 가까움</td><td>하나가 크면 다른 것도 큼</td></tr><tr><td>0 근처</td><td>함께 움직이지 않음</td></tr><tr><td>−1에 가까움</td><td>하나가 크면 다른 것은 작음</td></tr></table>'
             '<p><b>숫자로 한 번 해 보기:</b> 사흘 동안 지표가 1, 2, 3이고 흔들림이 2%, 4%, 6%였다면 점 세 개가 한 직선 위에 있으니 <b>r = 1</b>. 흔들림이 4%, 2%, 6%처럼 뒤섞이면 r = 0.5로 줄어듭니다.</p>' + say('asst', 'spark', '점들이 줄을 잘 설수록 r이 1에 가까워지는군요!')) +
    pair('교실 소음계 바늘과 선생님 표정이 함께 움직이는지 몇 주 동안 기록해 보기.', '연결망에서 만든 지표와 실제 가격 변동성을 견주어, 지표가 흔들림을 설명하는지 확인한다.', '이 특허에서는') +
    talk([('robo', 'happy', '"며칠 앞서 보기" 막대를 움직여서 r이 제일 큰 날을 찾을래!'), ('fly', 'magnify', '찾으면 꼭 반대 방향도 봐. 가격이 먼저 흔들리고 뉴스가 뒤따라온 건 아닌지.')]) +
    panel('p4', '실험 4 · 키워드 연결망과 지표 vs 흔들림', rng_in('p4_lag', '지표를 며칠 앞서 보기', -3, 3, 1, 1, '일') + btn('▶ 연결망 흔들기', 'primary', 'id="p4_go"'), 340,
          extra='<div class="cwrap"><canvas class="wide" id="p4_ts" data-h="200" role="img" aria-label="날짜별 지표와 가격 흔들림 두 선 그래프"></canvas></div>', aria='키워드들이 선으로 이어진 연결망. 걱정 신호 단어는 빨간색.',
          kpis=[('p4_k1', '오늘의 지표', 'm'), ('p4_k2', '상관계수 r', 'g'), ('p4_k3', '가장 큰 r의 앞섬', 'a'), ('p4_k4', '분석 기간', 'r')]) +
    explain('풀이', '<p>위 그림은 단어 연결망입니다. 빨간 점이 걱정 신호 단어, 선이 굵을수록 자주 함께 나온 짝입니다.</p><p>아래 그래프에서 보라 선(지표)과 빨간 선(흔들림)이 겹칠수록 r이 큽니다. "며칠 앞서 보기"가 +1일 때 r이 가장 크다면, 이 모형에서는 말이 하루 먼저 움직였다는 뜻이에요.</p><p>업무에서는: "r = 0.6"을 보고서에 쓸 때는 기간·데이터 출처·앞섬 일수를 함께 적습니다.</p>') +
    aicheck(say('robo', 'happy', 'r이 0.6이야! 이 지표로 내일 가격이 오를지 내릴지 다 맞힐 수 있어!') + '<p><b>확인 질문 세 가지:</b> ① r은 <b>흔들림의 크기</b>와의 관계지 방향(오름·내림)이 아닙니다. ② 함께 움직인다고 원인은 아닙니다 — 가격이 먼저 흔들려 기사가 쏟아진 것일 수도 있어요(앞섬을 −로 돌려 확인). ③ 이 그래프는 우리가 만든 모형 데이터입니다. 실제 데이터로 다시 재야 합니다.</p>') +
    lim('원문은 지표를 만드는 구체 공식을 정하지 않고 "머신러닝 또는 딥러닝"을 쓸 수 있다고만 적었습니다. 이 페이지의 "걱정 신호 연결 세기 합"은 원리를 보여 주려고 단순하게 정한 예시예요.') +
    code([('nx.Graph(); G.add_edge(a, b, weight=p)', '짝꿍 비율로 연결망을 만든다'), ('np.corrcoef(index[:-k], vol[k:])', '며칠 앞선 지표와 흔들림의 상관계수')]) + quiz('q4'))

lv5 = step('lv5', '5', '로봇 기사 — 지표로 쓰고, 반응 따라 자주 쓴다', '방법: 기사 틀 + 작성 빈도 조절 · 청구항 1·7·11',
    talk([
        ('doc', 'think', '마지막은 기사입니다. 지표와 계량화된 가격 정보를 넣어 기사를 쓰고, 방송·언론·포털·전광판·증권사 같은 고객사에 보냅니다.'),
        ('robo', 'happy', '하루 100번 쓰자! 많이 쓸수록 구독자가 좋아해!'),
        ('fly', 'point', '청구항 11은 구독자 수, 공유 건수, 버즈량에 따라 작성 빈도를 <b>바꾼다</b>고 했어. 조용한 날 100번 쓰면 아무도 안 읽어.'),
        ('moa', 'cheer', '그럼 시끄러운 날엔 자주, 조용한 날엔 가끔이네요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 지표는 숫자라서 일반 독자에게 바로 전달되지 않습니다.</p><p><b>해법:</b> 정해진 기사 틀에 지표·가격 차이·등락 폭을 넣어 문장으로 만들고(콘텐츠 생성부 30), 구독자·공유·버즈에 맞춰 얼마나 자주 쓸지 조절합니다([0049]).</p><p class="easy">쉽게 말하면: 손님이 많은 시간엔 빵을 자주 굽고, 한산할 땐 덜 굽는 빵집.</p>',
             say('asst', 'shock', '작성 빈도는 어떤 식으로 정해요?') + '<p><b>학교 수학으로 보면:</b> 일차함수와 최댓값 제한.</p><div class="eq">하루 작성 횟수 = <b>2</b> + <em>구독자(만 명)</em> × 1 + <i>버즈 지수</i> ÷ 50 &nbsp;(최대 12회)</div>'
             '<p><b>숫자로 한 번 해 보기:</b> 구독자 3만 명, 버즈 지수 100이면 2 + 3 + 2 = <b>하루 7회</b>. 버즈가 600으로 폭발하면 2 + 3 + 12 = 17이지만 최대 12회로 멈춥니다.</p><p class="note">이 식은 이 페이지가 정한 예시입니다. 원문은 세 요소에 따라 빈도를 바꾼다는 것까지만 적었습니다.</p>' + say('asst', 'spark', '최대 횟수를 두면 기사가 쏟아져도 독자가 질리지 않겠네요!')) +
    pair('손님 수에 맞춰 빵 굽는 횟수를 바꾸는 동네 빵집.', '구독자 수·공유 건수·버즈량에 따라 분석 뉴스의 작성 빈도를 바꿔 맞춤형으로 제공한다(청구항 11).', '이 특허에서는') +
    panel('p5', '실험 5 · 24시간 로봇 기자 책상', rng_in('p5_sub', '구독자(만 명)', 0, 10, 3) + rng_in('p5_buzz', '버즈 지수', 0, 600, 100, 10) + btn('▶ 하루 돌려 보기', 'primary', 'id="p5_go"'), 260,
          extra='<div class="art" id="p5_art"><h5>최근 기사</h5><p class="note">하루를 돌리면 기사가 써집니다.</p></div>', aria='24시간 시계 위에 기사가 써지는 시각이 점으로 찍히고, 고객사로 배달된다',
          kpis=[('p5_k1', '하루 작성 횟수', 'g'), ('p5_k2', '기사 간격', 'a'), ('p5_k3', '오늘 지표', 'm'), ('p5_k4', '배달 고객사', 'r')]) +
    explain('풀이', '<p>시계 둘레의 초록 점이 기사가 써지는 시각입니다. 구독자와 버즈를 올리면 점이 촘촘해집니다.</p><p>기사 문장 속 숫자(지표·가격 차이·등락 폭)는 앞 단계에서 계산한 값이 그대로 들어갑니다. 사람 기자는 이 틀을 설계하고 검수합니다.</p><p>업무에서는: 자동 기사는 "언제·무엇을·얼마나 자주"를 규칙으로 문서화해 두는 것이 품질 관리의 시작입니다.</p>') +
    lim('자동 기사는 틀 밖의 사건(거래소 해킹의 피해 규모, 규제 발표의 세부 내용)을 해석하지 못합니다. 큰 사건 때는 사람 기자의 확인이 꼭 필요합니다. 또한 기사는 정보 제공이지 투자 권유가 아닙니다.') +
    code([("tpl.format(index=k, gap=g, range=r)", '기사 틀에 숫자를 넣는다'), ('min(12, 2 + subs + buzz/50)', '하루 작성 횟수')]) + quiz('q5'))

claims = sec('claims', '§', '청구항 지도 — 이 특허가 지키는 것', '등록 공보 기준: 청구항 1~4·7·8·9·11 유지, 5·6·10 삭제', talk([
    ('sia', 'think', '처음 출원했을 때와 등록됐을 때 청구항이 달라요?'),
    ('doc', 'board', '네. 심사 중 거절 이유를 받고 고치면서 5·6·10번이 삭제됐어요. 대신 단순 빈도·N-gram·Textom 연결망 세 분석이 청구항 1 안으로 들어갔습니다. 그래서 등록된 청구항 1이 더 구체적이에요.'),
]) + claimmap([
    ('청구항 1', '봇으로 코인 정보와 반응 정보를 실시간 자동 수집하는 <b>데이터 수집부</b>', '#lv1', '단계 1'),
    ('청구항 1', '인공지능을 적용해 <b>가격 변동성을 설명하는 지표</b>를 산출하는 <b>데이터 분석부</b>', '#lv4', '단계 4'),
    ('청구항 1', '분석부 = <b>단순 빈도 분석</b> + <b>확률 빈도(N-gram) 분석</b> + <b>Textom 네트워크 분석</b>', '#lv2', '단계 2~4'),
    ('청구항 1', '지표를 바탕으로 로봇 저널리즘으로 <b>실시간 반응형 뉴스</b>를 만드는 <b>콘텐츠 생성부</b>', '#lv5', '단계 5'),
    ('청구항 2', '정보 = 발행 기관 <b>평판</b> · <b>포스팅 빈도</b> · 거래소 <b>공시 가격 차이와 등락 폭</b>', '#lv1', '단계 1'),
    ('청구항 3', '반응 = <b>뉴스 클릭 수</b> · 뉴스 댓글의 <b>버즈량</b>', '#lv1', '단계 1'),
    ('청구항 4', '키워드·연관 검색어가 든 뉴스와 댓글을 뽑는 <b>스크립트 봇</b>', '#lv1', '단계 1'),
    ('청구항 7', '분석 정보로 뉴스를 쓰는 로봇 저널리즘 프로그램', '#lv5', '단계 5'),
    ('청구항 8·9', '같은 내용의 <b>방법</b> 청구항 (a)수집 → (b)세 분석·지표 → (c)생성', '#big', '큰 그림'),
    ('청구항 11', '구독자 수·공유 건수·버즈량에 따라 <b>작성 빈도</b>를 바꾸는 맞춤형 뉴스', '#lv5', '단계 5'),
]) + talk([('robo', 'happy', '청구항이 줄었으니 권리도 줄어든 거지?'), ('fly', 'point', '개수가 아니라 내용이야. 세 분석 단계가 청구항 1에 들어가 범위는 좁아졌지만 더 단단해졌어.'), ('doc', 'think', '여기서는 단순하게 봤어요. 권리 범위 해석은 등록 공보와 전문가 의견을 따르세요.')]))

duel = sec('duel', 'VS', '대결 — 단어 세기 vs 짝꿍 보기', '질문: 기사 24건 중 진짜 코인 기사를 누가 더 정확히 골라낼까?', duel_html(
    '"가상·화폐·암호·디지털 중 하나라도 나오면 코인 기사! 많이 잡는 게 최고!"', '"짝꿍 단어(가상+화폐, 암호+화폐, 코인+거래소)가 붙어 나와야 진짜야."',
    '▶ 기사 24건 분류 대결', '기사 제목은 모두 가상으로 만든 예시입니다. 정답(진짜 코인 기사 여부)은 사람이 미리 붙여 둔 이름표입니다.',
    '<div class="tw"><table class="tb" id="duel_tb"><tr><th>가상 기사 제목</th><th>정답</th><th>주판봇</th><th>초파리</th></tr></table></div>'))

outro = sec('outro', '끝', '정리 — 오늘의 만담 한 줄', '수집 → 세기 → 짝꿍 → 연결망 → 기사', '''<table class="tb"><tr><th>단계</th><th>한 줄</th><th>업무에서는</th></tr>
<tr><td>1 봇 수집</td><td>정보와 반응을 함께 모은다</td><td>여론·평판 모니터링의 원재료</td></tr>
<tr><td>2 단순 빈도</td><td>많이 나온 말 = 오늘의 화제</td><td>일일 화제어 보고</td></tr>
<tr><td>3 짝꿍 단어</td><td>함께 나온 비율로 뜻을 가린다</td><td>브랜드가 어떤 말과 함께 언급되나</td></tr>
<tr><td>4 연결망·지표</td><td>연결의 세기로 지표를 만들고 흔들림과 견준다</td><td>위기 신호 대시보드 (원인 단정은 금물)</td></tr>
<tr><td>5 로봇 기사</td><td>지표로 쓰고, 반응 따라 빈도를 바꾼다</td><td>알림·리포트 자동화</td></tr></table>''' + stage('st_out', 280))

body = hero + cast_section() + why + big + lv1 + lv2 + lv3 + lv4 + lv5 + claims + duel + outro

js = r'''
Stage('st_hero',[
 {w:'doc',m:'front',t:'두 번째 무대! 2018년 출원, 2023년 등록된 「로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템」입니다. 이름이 길죠? 박수!',c:'cheer'},
 {w:'robo',m:'wow',t:'코인 가격은 내 주판으로 다 맞힐 수 있어! 차트만 보면 돼!',r:'cheer'},
 {w:'fly',m:'point',t:'잠깐! 코인은 회사 실적 같은 기초 자산이 없어. 차트만 봐서는 왜 흔들리는지 몰라.',r:'sad',f:'point_left'},
 {w:'robo',m:'sigh',t:'그럼 뭘 봐? 하늘의 별자리?',r:'sad'},
 {w:'fly',m:'arms',t:'사람들의 말! 뉴스가 몇 건 나왔는지, 몇 번 클릭됐는지, 댓글이 얼마나 달렸는지.',f:'point_left'},
 {w:'asst',m:'shock',t:'그걸 누가 다 모아요? 밤에도 뉴스가 나오잖아요.'},
 {w:'doc',m:'think',t:'봇이 모읍니다. 그리고 단어를 세고, 짝꿍을 찾고, 연결망을 그려서 지표를 만들어요.'},
 {w:'sia',m:'think',t:'그 지표로 가격이 오를지 내릴지 맞히는 거예요?'},
 {w:'fly',m:'point',t:'아니! 흔들림이 얼마나 클지를 "설명"하는 거야. 방향을 맞힌다는 말은 원문 어디에도 없어.',f:'point_right'},
 {w:'moa',m:'think',t:'그럼 그 지표는 어디에 쓰여요?'},
 {w:'robo',m:'happy',t:'로봇 기자가 기사를 써서 방송국, 포털, 전광판까지 배달!',r:'cheer',c:'cheer'},
 {w:'x2',m:'hint',t:'(방청석에서) 오~ 그럼 로봇 기자는 하루에 몇 번 써요?'},
 {w:'doc',m:'judge',t:'그건 단계 5에서! 자, 시작합니다.',c:'cheer'}
]);
Stage('st_out',[
 {w:'doc',m:'judge',t:'오늘의 판정: 많이 나온 말보다, 함께 나온 말이 진실에 가깝다!',c:'cheer'},
 {w:'robo',m:'sigh',t:'"가상"이 게임 기사에도 나올 줄이야…',r:'sad',f:'point_left'},
 {w:'fly',m:'arms',t:'세는 건 출발점이야. 짝꿍을 보고, 연결망을 보고, 그래도 원인은 함부로 단정하지 않기.',r:'sad'},
 {w:'asst',m:'report',t:'오늘 배운 수학: 상대도수, 조건부 확률, 상관계수. 셋 다 교과서에 있는 거예요!'},
 {w:'moa',m:'cheer',t:'다음 무대는 블록체인 경비원 이야기래요!',r:'cheer',c:'cheer'}
]);
Pipe('pipe_cv',{seed:5,rate:4,speed:.6,nodes:[
 {id:'s1',label:'뉴스',x:.08,y:.2,src:1,col:'#1e55c8',w:.1},{id:'s2',label:'댓글·클릭',x:.08,y:.5,src:1,col:'#1e55c8',w:.1},{id:'s3',label:'거래소 가격',x:.08,y:.8,src:1,col:'#1e55c8',w:.1},
 {id:'a',label:'데이터 수집부 10',sub:'봇·스크립트',x:.25,y:.5,col:'#9b3fb5',go:'#lv1',w:.14},
 {id:'b1',label:'단순 빈도 21',x:.43,y:.22,col:'#a35c00',go:'#lv2',w:.13,filter:.75},{id:'b2',label:'확률 빈도 22',sub:'N-gram',x:.43,y:.5,col:'#a35c00',go:'#lv3',w:.13},{id:'b3',label:'네트워크 23',sub:'연결망',x:.43,y:.78,col:'#a35c00',go:'#lv4',w:.13},
 {id:'ix',label:'변동성 지표',x:.6,y:.5,col:'#c9302c',go:'#lv4',w:.12},
 {id:'c',label:'콘텐츠 생성부 30',sub:'로봇 저널리즘',x:.77,y:.5,col:'#13733a',go:'#lv5',w:.14},
 {id:'o1',label:'방송·언론',x:.94,y:.2,col:'#13733a',w:.1},{id:'o2',label:'포털·전광판',x:.94,y:.5,col:'#13733a',w:.1},{id:'o3',label:'증권사',x:.94,y:.8,col:'#13733a',w:.1}],
 edges:[['s1','a'],['s2','a'],['s3','a'],['a','b1'],['b1','b2'],['b2','b3'],['b3','ix'],['ix','c'],['c','o1'],['c','o2'],['c','o3']],caption:'원문 도면 2 · 고객사(40)'});
$$('.flow .s').forEach(function(s){s.onclick=function(){location.hash=s.dataset.go}});
/* 실험 0 */
(function(){var cv=$('#p0_cv'),S=[],shown=0;function gen(){var R=rng(9+Math.floor(Math.random()*5)),sd=[.009,.005,.045];S=sd.map(function(s){var p=100,a=[p],r=[];for(var d=1;d<120;d++){var q=s*gauss(R);p*=1+q;a.push(p);r.push(q)}var m=r.reduce(function(u,v){return u+v},0)/r.length;var v=Math.sqrt(r.reduce(function(u,v){return u+(v-m)*(v-m)},0)/(r.length-1));return {a:a,sd:v}});
 $('#p0_k1').textContent=(S[0].sd*100).toFixed(1)+'%';$('#p0_k2').textContent=(S[1].sd*100).toFixed(1)+'%';$('#p0_k3').textContent=(S[2].sd*100).toFixed(1)+'%';$('#p0_k4').textContent=(S[2].sd/S[1].sd).toFixed(1)+'배';
 $('#p0_say').innerHTML='이 모형에서 가상 코인의 하루 흔들림은 외환의 약 <b>'+(S[2].sd/S[1].sd).toFixed(0)+'배</b>입니다. 흔들림이 크면 "가치를 저장하는 돈"의 역할을 하기 어렵다는 것이 원문의 문제의식이에요.';shown=RM?120:0}
$('#p0_go').onclick=gen;gen();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W);shown=Math.min(120,shown+dt*40);var L=60,R2=W-20,mn=1e9,mx=0;S.forEach(function(s){s.a.forEach(function(v){mn=Math.min(mn,v);mx=Math.max(mx,v)})});
 var cols=[C.amber,C.gfp,C.eye],nm=['금','외환','가상 코인'];S.forEach(function(s,k){x.strokeStyle=cols[k];x.lineWidth=2;x.beginPath();for(var d=0;d<Math.floor(shown);d++){var X=L+(R2-L)*d/119,Y=H-24-(H-50)*(s.a[d]-mn)/(mx-mn);d?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke();T(x,nm[k],8,30+k*20,{s:12,b:1,c:cols[k]})});T(x,'120일',R2,H-8,{a:'right',s:11,c:C.muted})})})();
/* 실험 1: 봇 */
(function(){var cv=$('#p1_cv'),R=rng(21),heads=['가상 화폐 거래소 신규 상장 소식','디지털 카메라 신제품 공개','암호 화폐 규제안 국회 논의','가상현실 게임 대회 개막','코인 가격 하루 만에 급등','지역 축제 먹거리 소개','디지털 화폐 시범 사업 발표','거래소 해킹 의혹 제기','날씨: 내일 전국 비','암호 화폐 발행 기관 평판 논란','가상 화폐 포스팅 급증','주말 영화 순위'],kw=/암호|화폐|가상|디지털|코인|거래소/;
var cards=[],t=0,run=false,got=0,clicks=0,buzz=0,ex=[1000,1005,1020],bot=0;
$('#p1_go').onclick=function(){run=!run;this.textContent=run?'⏸ 수집 멈춤':'▶ 수집 시작'};$('#p1_s').oninput=function(){$('#p1_s_v').textContent=this.value};
function kp(){$('#p1_k1').textContent=got+'건';$('#p1_k2').textContent=fmt(clicks);$('#p1_k3').textContent=fmt(buzz);var mn=Math.min.apply(0,ex),mx=Math.max.apply(0,ex);$('#p1_k4').textContent=((mx-mn)/mn*100).toFixed(1)+'%'}
kp();$('#p1_say').textContent='▶ 수집 시작을 누르면 봇이 움직입니다. 키워드 카드만 바구니로 들어가는지 보세요.';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H,sp=+$('#p1_s').value;grid(x,W,H);stamp(x,W,'가상 뉴스 · 가상 거래소');
if(run){t+=dt*sp;if(t>0.9){t=0;var h=heads[Math.floor(R()*heads.length)];cards.push({h:h,x:W,k:kw.test(h),y:36+Math.floor(R()*3)*34,taken:0})}
 ex=ex.map(function(v,i){return clamp(v+(R()-.5)*8*sp+(1005-v)*.02,950,1080)})}
var botX=W*0.55;rr(x,botX-22,10,44,22,6,'#fff',C.stain,2);T(x,'봇',botX,21,{a:'center',b:1,s:12,c:C.stain});x.strokeStyle='rgba(155,63,181,.25)';x.fillStyle='rgba(155,63,181,.06)';x.fillRect(botX-40,30,80,110);
rr(x,W-120,30,104,110,10,'#e7f5ec',C.gfp,2);T(x,'수집 바구니',W-68,46,{a:'center',b:1,s:12,c:C.gfp});T(x,got+'건',W-68,90,{a:'center',b:1,s:22,c:C.gfp});
cards.forEach(function(c){if(run)c.x-=dt*90*sp;if(c.k&&c.x<botX+40&&c.x>botX-200&&!c.taken){c.taken=1;got++;clicks+=Math.round(200+R()*3000);buzz+=Math.round(5+R()*120);kp();var mn=Math.min.apply(0,ex),mx=Math.max.apply(0,ex);$('#p1_say').innerHTML='수집: <b>'+c.h+'</b> · 거래소 가격 차이율 '+((mx-mn)/mn*100).toFixed(1)+'%'}
 if(c.taken){c.x=lerp(c.x,W-110,dt*3);c.y=lerp(c.y,80,dt*3)}
 var w=Math.min(220,W*0.3);rr(x,c.x,c.y-13,w,26,6,'#fff',c.taken?C.gfp:c.k?C.info:C.rule,c.taken?2:1);T(x,c.h,c.x+8,c.y,{s:12,c:c.k?C.text:C.muted})});
cards=cards.filter(function(c){return c.x>-260&&!(c.taken&&Math.abs(c.x-(W-110))<4)});
var base=H-20,mx=1080,mn=940;['가 거래소','나 거래소','다 거래소'].forEach(function(n,i){var X=80+i*120,h=(base-170)*(ex[i]-mn)/(mx-mn)+10;x.fillStyle=[C.info,C.amber,C.eye][i];x.fillRect(X,base-h,60,h);T(x,Math.round(ex[i])+'원',X+30,base-h-10,{a:'center',s:12,b:1});T(x,n,X+30,base+10,{a:'center',s:11,c:C.muted})});
T(x,'같은 가상 코인 A의 거래소별 가격',80,158,{s:12,b:1,c:C.muted});
});})();
/* 실험 2: 빈도 막대 */
(function(){var cv=$('#p2_cv'),mode=0,W0=['코인','규제','거래소','해킹','보안','상장','가상','게임','디지털'],cnt=W0.map(function(){return 0}),n=0,t=0,run=false,R;
var prof=[[.7,.15,.4,.05,.05,.3,.45,.3,.25],[.75,.65,.55,.08,.1,.15,.45,.28,.25],[.75,.2,.6,.6,.55,.1,.45,.28,.25]];
$$('#p2 [data-m]').forEach(function(b){b.onclick=function(){mode=+b.dataset.m;$$('#p2 [data-m]').forEach(function(z){z.setAttribute('aria-pressed',z===b)});go()}});
function go(){R=rng(30+mode);cnt=cnt.map(function(){return 0});n=0;t=0;run=true}$('#p2_go').onclick=go;
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 기사 60건');if(run){t+=dt*(RM?1000:1);while(t>0.08&&n<60){t-=0.08;n++;prof[mode].forEach(function(p,i){if(R()<p)cnt[i]++})}if(n>=60){run=false;var o=W0.map(function(w,i){return [w,cnt[i]]}).sort(function(a,b){return b[1]-a[1]});$('#p2_say').innerHTML='기사 60건 중 1등 <b>'+o[0][0]+'</b>('+o[0][1]+'건, '+(o[0][1]/60).toFixed(2)+'), 2등 <b>'+o[1][0]+'</b>. 그런데 "가상"은 '+cnt[6]+'건으로 늘 상위권이에요. 게임 기사에서도 나오기 때문입니다.'}}
 var mx=60;W0.forEach(function(w,i){var Y=26+i*29,bw=(W-200)*cnt[i]/mx;T(x,w,20,Y+10,{b:1,s:13});x.fillStyle=i===6||i===7||i===8?'#c9b3d3':C.info;x.fillRect(90,Y,bw,20);T(x,cnt[i]+'건 · '+(n?(cnt[i]/n).toFixed(2):'0.00'),96+bw,Y+10,{s:12,c:C.muted})});T(x,'들어온 기사 '+n+' / 60',W-14,H-12,{a:'right',s:12,b:1});
});})();
/* 실험 3: 동시 출현 격자 */
(function(){var cv=$('#p3_cv'),Wd=['코인','가상','화폐','규제','거래소','해킹','현실','게임'],M=[],CNT=[],sel=null,seed=3,ex={'가상|화폐':'가상 화폐 거래량 사상 최대','가상|현실':'가상 현실 헤드셋 신제품 출시','가상|게임':'가상 공간 게임 대회 개막','코인|규제':'코인 규제안 발표 임박','코인|거래소':'코인 거래소 신규 상장 공지','거래소|해킹':'거래소 해킹 의혹 조사 착수','화폐|규제':'디지털 화폐 규제 논의 본격화'};
var topics=[[0,1,2,4],[0,3,4],[0,4,5],[1,6,7],[1,7],[0,2,3],[1,2,0],[6,7]];
function gen(){var R=rng(seed++);M=Wd.map(function(){return Wd.map(function(){return 0})});CNT=Wd.map(function(){return 0});for(var a=0;a<80;a++){var tp=topics[Math.floor(R()*topics.length)],ws=[];tp.forEach(function(i){if(R()<.85)ws.push(i)});if(R()<.3)ws.push(Math.floor(R()*8));ws=ws.filter(function(v,i){return ws.indexOf(v)===i});ws.forEach(function(i){CNT[i]++;ws.forEach(function(j){if(i!==j)M[i][j]++})})}}
$('#p3_go').onclick=gen;gen();
cv.addEventListener('click',function(e){var b=cv.getBoundingClientRect(),mx=e.clientX-b.left,my=e.clientY-b.top,cs=(Math.min(b.width-200,b.height-60))/8,i=Math.floor((my-40)/cs),j=Math.floor((mx-90)/cs);if(i>=0&&i<8&&j>=0&&j<8&&i!==j){sel=[i,j];var p=M[i][j]/Math.max(1,CNT[i]),k=Wd[i]+'|'+Wd[j],k2=Wd[j]+'|'+Wd[i];$('#p3_say').innerHTML='P(<b>'+Wd[j]+'</b> | '+Wd[i]+') = '+M[i][j]+' ÷ '+CNT[i]+' = <b>'+p.toFixed(2)+'</b>. 예시 기사: 「'+(ex[k]||ex[k2]||(Wd[i]+'·'+Wd[j]+'이 함께 나온 기사'))+'」'}});
$('#p3_say').textContent='격자 한 곳을 눌러 보세요. 예: "가상" 줄에서 "현실"과 "화폐"를 비교.';
Loop.add(cv,function(){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 기사 80건');var cs=Math.min(W-200,H-60)/8;
T(x,'A (가로줄) → 그 줄에서 B(세로줄)가 함께 나온 비율',90,18,{s:12,c:C.muted});
Wd.forEach(function(w,i){T(x,w,80,40+i*cs+cs/2,{a:'right',s:13,b:1});T(x,w,90+i*cs+cs/2,40+8*cs+14,{a:'center',s:12,b:1});Wd.forEach(function(v,j){var X=90+j*cs,Y=40+i*cs;if(i===j){x.fillStyle='#eef2f6';x.fillRect(X+1,Y+1,cs-2,cs-2);return}var p=M[i][j]/Math.max(1,CNT[i]);x.fillStyle='rgba(155,63,181,'+(0.06+0.9*p)+')';x.fillRect(X+1,Y+1,cs-2,cs-2);if(cs>34)T(x,p.toFixed(2),X+cs/2,Y+cs/2,{a:'center',s:11,c:p>.5?'#fff':C.text});if(sel&&sel[0]===i&&sel[1]===j){x.strokeStyle=C.amber;x.lineWidth=3;x.strokeRect(X+1,Y+1,cs-2,cs-2)}})});
var lx=100+8*cs;T(x,'진할수록 단짝',lx,60,{s:12,b:1});for(var k=0;k<5;k++){x.fillStyle='rgba(155,63,181,'+(0.06+0.9*k/4)+')';x.fillRect(lx,74+k*22,30,18);T(x,(k/4).toFixed(2),lx+38,83+k*22,{s:11})}
});})();
/* 실험 4: 연결망 + 지표 */
(function(){var cv=$('#p4_cv'),ts=$('#p4_ts'),R=rng(77),Wd=['코인','규제','해킹','거래소','폐쇄','상장','보안','투자','가격','뉴스'],bad={1:1,2:1,4:1,6:1},N=Wd.map(function(w,i){var a=i/10*Math.PI*2;return {w:w,x:.5+.3*Math.cos(a),y:.5+.32*Math.sin(a),vx:0,vy:0}}),E=[],D=90,IDX=[],VOL=[],shake=0;
for(var i=0;i<10;i++)for(var j=i+1;j<10;j++)if(R()<.35||(i===0))E.push([i,j,.2+R()*.8]);
(function(){var R2=rng(5),v=0,ix=0,base=[];for(var d=0;d<D+4;d++){base.push(Math.max(0,gauss(R2)))}for(var d=0;d<D;d++){var news=0.6*base[d+1]+0.2*base[d]+0.5*Math.abs(gauss(R2))*0.5;IDX.push(10+12*news);VOL.push(1.5+2.2*base[d+1]*0.8+0.6*Math.abs(gauss(R2))+0.25*(d>0?IDX[d-1]-10:0)/12*0)}
 for(var d=D-1;d>0;d--){VOL[d]=1.2+0.18*(IDX[d-1]-10)+1.6*Math.abs(gauss(R2))}})();
function corr(a,b){var n=a.length,ma=0,mb=0;for(var i=0;i<n;i++){ma+=a[i];mb+=b[i]}ma/=n;mb/=n;var s=0,sa=0,sb=0;for(i=0;i<n;i++){s+=(a[i]-ma)*(b[i]-mb);sa+=(a[i]-ma)*(a[i]-ma);sb+=(b[i]-mb)*(b[i]-mb)}return s/Math.sqrt(sa*sb)}
function rlag(k){var a=[],b=[];for(var d=0;d<D;d++){var e=d+k;if(e>=0&&e<D){a.push(IDX[d]);b.push(VOL[e])}}return corr(a,b)}
function upd(){var k=+$('#p4_lag').value;$('#p4_lag_v').textContent=(k>0?'+':'')+k+'일';var r=rlag(k),best=-9,bk=0;for(var q=-3;q<=3;q++){var v=rlag(q);if(v>best){best=v;bk=q}}
 $('#p4_k1').textContent=IDX[D-1].toFixed(1);$('#p4_k2').textContent=r.toFixed(2);$('#p4_k3').textContent=(bk>0?'+':'')+bk+'일';$('#p4_k4').textContent=D+'일';
 $('#p4_say').innerHTML='지표를 '+(k>=0?k+'일 앞서':(-k)+'일 늦게')+' 놓으면 r = <b>'+r.toFixed(2)+'</b>. 가장 큰 r은 '+(bk>0?'+':'')+bk+'일('+best.toFixed(2)+')일 때입니다. '+(k<0?'(지표를 늦게 놓아도 r이 꽤 나오면 "가격이 먼저, 뉴스가 나중"일 가능성도 따져야 해요.)':'')}
$('#p4_lag').oninput=upd;$('#p4_go').onclick=function(){shake=1.5;N.forEach(function(n){n.vx+=(Math.random()-.5)*.4;n.vy+=(Math.random()-.5)*.4})};upd();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 키워드 연결망');
N.forEach(function(a,i){var fx=(.5-a.x)*.3,fy=(.5-a.y)*.3;N.forEach(function(b,j){if(i===j)return;var dx=a.x-b.x,dy=(a.y-b.y)*.6,d2=dx*dx+dy*dy+.002;fx+=.03*dx/d2;fy+=.03*dy/d2});E.forEach(function(e){if(e[0]===i||e[1]===i){var o=N[e[0]===i?e[1]:e[0]];fx+=(o.x-a.x)*.25*e[2];fy+=(o.y-a.y)*.25*e[2]}});a.vx=(a.vx+fx*dt)*.9;a.vy=(a.vy+fy*dt)*.9;a.x=clamp(a.x+a.vx*dt*3,.06,.94);a.y=clamp(a.y+a.vy*dt*3,.1,.9)});
E.forEach(function(e){var a=N[e[0]],b=N[e[1]],bd=bad[e[0]]||bad[e[1]];x.strokeStyle=bd?'rgba(201,48,44,.55)':'rgba(30,85,200,.35)';x.lineWidth=1+e[2]*5;x.beginPath();x.moveTo(a.x*W,a.y*H);x.lineTo(b.x*W,b.y*H);x.stroke()});
N.forEach(function(a,i){x.fillStyle=bad[i]?C.eye:C.info;x.beginPath();x.arc(a.x*W,a.y*H,i===0?16:11,0,7);x.fill();T(x,a.w,a.x*W,a.y*H-22,{a:'center',b:1,s:13})});
T(x,'빨강 = 걱정 신호 단어 · 선 굵기 = 짝꿍 비율',12,H-12,{s:12,c:C.muted});});
Loop.add(ts,function(){var f=fit(ts),x=f.x,W=f.W,H=f.H,k=+$('#p4_lag').value;grid(x,W,H);stamp(x,W);var L=40,R2=W-14;function X(d){return L+(R2-L)*d/(D-1)}
 var mi=Math.min.apply(0,IDX),ma=Math.max.apply(0,IDX),mv=Math.min.apply(0,VOL),Mv=Math.max.apply(0,VOL);
 x.strokeStyle=C.stain;x.lineWidth=2;x.beginPath();IDX.forEach(function(v,d){var Y=H-20-(H-40)*(v-mi)/(ma-mi);d?x.lineTo(X(d+k),Y):x.moveTo(X(d+k),Y)});x.stroke();
 x.strokeStyle=C.eye;x.lineWidth=1.6;x.beginPath();VOL.forEach(function(v,d){var Y=H-20-(H-40)*(v-mv)/(Mv-mv);d?x.lineTo(X(d),Y):x.moveTo(X(d),Y)});x.stroke();
 T(x,'지표('+(k>=0?'+':'')+k+'일 이동)',L,14,{s:12,b:1,c:C.stain});T(x,'가격 흔들림',L+150,14,{s:12,b:1,c:C.eye});T(x,'90일',R2,H-8,{a:'right',s:11,c:C.muted})});
})();
/* 실험 5: 24시간 책상 */
(function(){var cv=$('#p5_cv'),t=0,run=false,times=[],written=0,cl=['방송국','언론사','포털','전광판','증권사'],dots=[];
function plan(){var s=+$('#p5_sub').value,b=+$('#p5_buzz').value;$('#p5_sub_v').textContent=s;$('#p5_buzz_v').textContent=b;var n=Math.min(12,Math.round(2+s+b/50));times=[];for(var i=0;i<n;i++)times.push(24*(i+.5)/n);
 $('#p5_k1').textContent=n+'회';$('#p5_k2').textContent=(24/n).toFixed(1)+'시간';$('#p5_k3').textContent=(10+b/40).toFixed(1);$('#p5_k4').textContent='5곳';
 $('#p5_say').innerHTML='2 + '+s+' + '+b+'÷50 = '+(2+s+b/50).toFixed(1)+' → '+(2+s+b/50>12?'<b>최대 12회</b>로 제한':'<b>하루 '+n+'회</b>')+'. 약 '+(24/n).toFixed(1)+'시간마다 기사가 나갑니다.';return n}
['p5_sub','p5_buzz'].forEach(function(i){$('#'+i).oninput=function(){plan();written=0;dots=[]}});plan();
$('#p5_go').onclick=function(){plan();t=0;written=0;dots=[];run=true};
function art(h){var b=+$('#p5_buzz').value,el=$('#p5_art'),ix=(10+b/40+Math.sin(h)*.8).toFixed(1),gap=(1.2+Math.abs(Math.sin(h*3))*1.6).toFixed(1);el.innerHTML='<h5></h5><p></p><p class="note">'+Math.floor(h)+'시 자동 작성 · 가상 코인 · 투자 권유 아님</p>';typer($('h5',el),'[코인 브리핑 '+Math.floor(h)+'시] 가상 코인 A, 흔들림 지표 '+ix);setTimeout(function(){typer($('p',el),'봇이 지난 몇 시간 동안 모은 기사와 댓글을 분석한 결과, 흔들림 지표는 '+ix+'로 집계됐다. 거래소 사이 가격 차이는 '+gap+'%, 버즈 지수는 '+b+'이다. 연결망에서는 "규제"와 "거래소"가 함께 언급되는 비율이 높았다. 이 기사는 정해진 틀로 자동 작성됐다.',12)},RM?0:700)}
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W);if(run){t+=dt*(RM?100:2.4);while(written<times.length&&t>=times[written]){art(times[written]);dots.push({h:times[written],k:0});written++}if(t>24){run=false}}
 var cx=W*0.25,cy=H/2,r=Math.min(H/2-30,110);x.strokeStyle=C.rule;x.lineWidth=10;x.beginPath();x.arc(cx,cy,r,0,7);x.stroke();for(var h=0;h<24;h+=3){var a=h/24*Math.PI*2-Math.PI/2;T(x,h+'시',cx+(r+22)*Math.cos(a),cy+(r+22)*Math.sin(a),{a:'center',s:11,c:C.muted})}
 times.forEach(function(h,i){var a=h/24*Math.PI*2-Math.PI/2;x.fillStyle=i<written?C.gfp:'#c4ccd6';x.beginPath();x.arc(cx+r*Math.cos(a),cy+r*Math.sin(a),7,0,7);x.fill()});
 var a=(t%24)/24*Math.PI*2-Math.PI/2;x.strokeStyle=C.text;x.lineWidth=3;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+(r-14)*Math.cos(a),cy+(r-14)*Math.sin(a));x.stroke();T(x,'로봇 기자',cx,cy+18,{a:'center',s:12,b:1,c:C.gfp});
 cl.forEach(function(c,i){var Y=30+i*(H-50)/4,X=W-110;rr(x,X,Y-14,96,28,6,'#fff',C.gfp);T(x,c,X+48,Y,{a:'center',s:12,b:1})});
 dots.forEach(function(d){d.k+=dt*.8;cl.forEach(function(c,i){var Y=30+i*(H-50)/4,p=Math.min(d.k,1);if(p<1){x.fillStyle=C.gfp;x.fillRect(lerp(cx+r,W-114,p)-4,lerp(cy,Y,p)-4,8,8)}})});
 T(x,'고객사(40)',W-62,H-8,{a:'center',s:11,c:C.muted});
});})();
/* 대결 */
(function(){var L=[['가상 화폐 거래소 신규 상장 공지',1],['가상 현실 헤드셋 할인 행사',0],['암호 화폐 규제안 국회 통과',1],['디지털 카메라 판매 순위',0],['코인 거래소 해킹 의혹',1],['화폐 개혁 50년 역사 특집',0],['가상 공간 게임 대회 결승',0],['디지털 화폐 시범 사업 시작',1],['암호 해독 퍼즐 대회',0],['가상 화폐 시세 급락',1],['디지털 교과서 도입 논의',0],['코인 발행 기관 평판 논란',1],['옛 화폐 수집가 인터뷰',0],['암호 화폐 지갑 보안 경고',1],['가상 캐릭터 가수 데뷔',0],['코인 거래소 수수료 인하',1],['디지털 미술 전시회 개막',0],['가상 화폐 투자 피해 상담 증가',1],['암호 설정 바꾸는 법',0],['디지털 화폐와 은행의 미래',1],['가상 체험 놀이공원 개장',0],['코인 상장 폐지 예고',1],['화폐 박물관 무료 관람',0],['암호 화폐 과세 기준 발표',1]];
var one=/가상|화폐|암호|디지털|코인/,pair=/가상 화폐|암호 화폐|디지털 화폐|코인 거래소|코인 상장|코인 발행|코인 거래/;
$('#duel_go').onclick=function(){var tb=$('#duel_tb');tb.innerHTML='<tr><th>가상 기사 제목</th><th>정답</th><th>주판봇</th><th>초파리</th></tr>';var rc=0,fc=0,rp=0,fp=0;
 L.forEach(function(o){var r=one.test(o[0])?1:0,f=pair.test(o[0])?1:0;if(r===o[1])rc++;if(f===o[1])fc++;var tr=document.createElement('tr');tr.innerHTML='<td>'+o[0]+'</td><td>'+(o[1]?'코인 기사':'아님')+'</td><td style="color:'+(r===o[1]?'var(--gfp)':'var(--eye)')+'">'+(r?'코인':'아님')+(r===o[1]?' ✓':' ✗')+'</td><td style="color:'+(f===o[1]?'var(--gfp)':'var(--eye)')+'">'+(f?'코인':'아님')+(f===o[1]?' ✓':' ✗')+'</td>';tb.appendChild(tr)});
 $('#duel_r').textContent=rc+' / 24';$('#duel_f').textContent=fc+' / 24';
 $('#duel_v').innerHTML='<b>하루:</b> 주판봇 '+rc+'건, 초파리 '+fc+'건 맞혔어요!<br><b>박사 판정:</b> '+(fc>rc?'초파리 연구원 승! 단어 하나만 세면 가상 현실·옛 화폐·암호 퍼즐 기사까지 코인으로 잘못 잡습니다. 짝꿍 단어가 뜻을 가려 줘요.':'주판봇 승!')+' 다만 짝꿍 규칙도 사람이 만든 목록이라, 새로운 표현이 나오면 다시 고쳐야 합니다.'}})();
'''

quizd = {
 'q1': {'q': '원문 청구항 3이 말하는 "반응 정보"는?', 'o': ['거래소 가격 차이와 등락 폭', '뉴스 클릭 수와 댓글 버즈량', '발행 기관의 평판'], 'a': 1, 'why': '정보(청구항 2)는 평판·포스팅 빈도·가격 차이이고, 반응(청구항 3)은 클릭 수와 버즈량입니다.'},
 'q2': {'q': '기사 50건 중 "규제"가 든 기사가 20건이면 상대도수는?', 'o': ['0.2', '0.4', '20'], 'a': 1, 'why': '20 ÷ 50 = 0.4. 기사 수가 날마다 달라도 비교할 수 있게 전체로 나눕니다.'},
 'q3': {'q': '"코인" 기사 40건 중 "규제"도 든 기사가 18건. P(규제 | 코인)은?', 'o': ['0.45', '0.18', '2.2'], 'a': 0, 'why': '18 ÷ 40 = 0.45. A가 나온 기사들 안에서 B가 나올 비율입니다.'},
 'q4': {'q': '지표와 흔들림의 상관계수 r = 0.6이 나왔다. 옳은 해석은?', 'o': ['지표가 흔들림의 원인이다', '내일 가격이 오른다', '둘이 꽤 함께 움직이지만 원인과 방향은 따로 확인해야 한다'], 'a': 2, 'why': '상관은 함께 움직이는 정도일 뿐 원인도, 가격 방향도 알려 주지 않습니다.'},
 'q5': {'q': '이 페이지의 예시 규칙에서 구독자 2만 명, 버즈 지수 150이면 하루 작성 횟수는?', 'o': ['5회', '7회', '12회'], 'a': 1, 'why': '2 + 2 + 150÷50 = 2 + 2 + 3 = 7회.'},
}

P = 'lab:'
kgn = [
 node(P+'method/news-bot', 'Method', '수집 봇', 'collection bot', PG, '#lv1', '키워드가 든 뉴스·댓글과 거래소 가격을 실시간으로 자동 수집하는 프로그램.'),
 node(P+'metric/exchange-gap', 'Metric', '거래소 가격 차이율', 'exchange price gap', PG, '#lv1', '(가장 비싼 거래소 가격 − 가장 싼 가격) ÷ 가장 싼 가격.', domain=('fin',)),
 node(P+'metric/buzz', 'Metric', '버즈량', 'buzz volume', PG, '#lv1', '뉴스 댓글 등 인터넷에서 오가는 말의 양.'),
 node(P+'method/term-frequency', 'Method', '단순 빈도 분석', 'term frequency analysis', PG, '#lv2', '키워드가 몇 건의 기사에 나왔는지 세는 분석.', domain=('data',)),
 node(P+'concept/relative-frequency', 'Concept', '상대도수', 'relative frequency', PG, '#lv2', '그 단어가 나온 기사 수 ÷ 전체 기사 수.', domain=('stats',)),
 node(P+'method/ngram-cooccurrence', 'Method', '확률 빈도(N-gram) 분석', 'n-gram co-occurrence', PG, '#lv3', '단어가 함께 나오거나 붙어 나오는 비율로 짝을 찾는 분석.', domain=('data',)),
 node(P+'concept/conditional-probability', 'Concept', '조건부 확률', 'conditional probability', PG, '#lv3', 'A가 나온 경우들 가운데 B도 나온 비율 P(B|A).', domain=('stats',)),
 node(P+'method/keyword-network', 'Method', '키워드 연결망 분석', 'keyword network analysis', PG, '#lv4', '단어 짝의 세기로 연결망을 그려 관계를 분석하는 방법.', domain=('data',)),
 node(P+'metric/volatility-index', 'Metric', '변동성 설명 지표', 'volatility explanatory index', PG, '#lv4', '뉴스·반응 분석으로 만든, 가격 흔들림을 설명하는 지표.', conf='mid'),
 node(P+'concept/correlation', 'Concept', '상관계수', 'correlation coefficient', PG, '#lv4', '두 값이 함께 오르내리는 정도를 −1~+1로 나타낸 수.', domain=('stats',)),
 node(P+'method/adaptive-frequency', 'Method', '작성 빈도 조절', 'adaptive publishing frequency', PG, '#lv5', '구독자 수·공유 건수·버즈량에 따라 기사 작성 빈도를 바꾸는 방법.'),
 node(P+'method/robot-journalism', 'Method', '로봇 저널리즘', 'robot journalism', PG, '#lv5', '분석 정보를 바탕으로 소프트웨어가 기사를 자동 작성하는 기술.'),
 node(P+'limit/word-ambiguity', 'Limitation', '같은 단어, 다른 뜻', 'word ambiguity', PG, '#lv2', '"가상"처럼 짝에 따라 뜻이 바뀌는 단어는 세기만으로 구분할 수 없다.'),
 node(P+'question/cause-or-effect', 'Question', '뉴스가 흔들림을 부르나, 흔들림이 뉴스를 부르나?', 'Does news drive volatility or vice versa?', PG, '#lv4', '상관만으로는 방향을 알 수 없어 앞섬·뒤처짐을 함께 확인해야 한다.', conf='mid'),
 node(P+'claim/kr10-2019-0134874-claim1', 'Claim', '봇 수집·세 분석·AI 지표·로봇 저널리즘으로 암호화폐 분석 뉴스를 만드는 시스템(청구항 1)', 'Claim 1 of KR 10-2618473', PG, '#claims', level=3, src=[{'ref': 'kr1020190134874', 'loc': '청구항 1'}]),
 node(P+'work/kr1020190134874', 'Work', '로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법', 'Crypto-currency analysis news service using robot journalism', PG, '#top'),
]
kge = [
 edge(P+'method/news-bot', 'prerequisiteOf', P+'method/term-frequency', '#lv1'),
 edge(P+'concept/relative-frequency', 'prerequisiteOf', P+'method/term-frequency', '#lv2'),
 edge(P+'method/term-frequency', 'hasLimitation', P+'limit/word-ambiguity', '#lv2'),
 edge(P+'limit/word-ambiguity', 'addressedBy', P+'method/ngram-cooccurrence', '#lv3'),
 edge(P+'concept/conditional-probability', 'prerequisiteOf', P+'method/ngram-cooccurrence', '#lv3'),
 edge(P+'method/ngram-cooccurrence', 'prerequisiteOf', P+'method/keyword-network', '#lv4'),
 edge(P+'method/keyword-network', 'prerequisiteOf', P+'metric/volatility-index', '#lv4'),
 edge(P+'concept/correlation', 'prerequisiteOf', P+'metric/volatility-index', '#lv4'),
 edge(P+'metric/volatility-index', 'raises', P+'question/cause-or-effect', '#lv4'),
 edge(P+'metric/volatility-index', 'prerequisiteOf', P+'method/robot-journalism', '#lv5'),
 edge(P+'method/adaptive-frequency', 'partOf', P+'method/robot-journalism', '#lv5'),
 edge(P+'metric/exchange-gap', 'partOf', P+'method/news-bot', '#lv1'),
 edge(P+'metric/buzz', 'partOf', P+'method/news-bot', '#lv1'),
 edge(P+'claim/kr10-2019-0134874-claim1', 'assertedIn', P+'work/kr1020190134874', '#claims'),
]
refs = [patent_ref('kr1020190134874', '로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법', '10-2618473', '등록특허 (등록 2023-12-21, 출원 10-2018-0050193, 2018-04-30, 공개 10-2019-0134874)', 2023, '특허권자 안상선', '발명자 안상선')]
refs[0]['lab']['supports'] = [P+'claim/kr10-2019-0134874-claim1']

PAGE = {
 'num': NUM, 'title': TITLE,
 'desc': '등록특허 10-2618473 「로봇 저널리즘을 이용한 암호 화폐의 분석 뉴스 콘텐츠 서비스 시스템과 그 서비스 방법」을 만담과 움직이는 대시보드로 소개합니다. 봇 수집, 단순 빈도, N-gram 동시 출현, 키워드 연결망, 변동성 설명 지표, 로봇 기사.',
 'nav': [('why', '왜'), ('big', '큰 그림'), ('lv1', '1 봇'), ('lv2', '2 빈도'), ('lv3', '3 짝꿍'), ('lv4', '4 연결망'), ('lv5', '5 기사'), ('claims', '청구항'), ('duel', '대결'), ('outro', '정리'), ('kg', '색인')],
 'body': body, 'js': js, 'quiz': quizd,
 'footnote': '원자료: 대한민국 등록특허 10-2618473 (2023-12-21 등록, 2023-12-27 공고; 출원 10-2018-0050193, 공개 10-2019-0134874), 특허권자·발명자 안상선. 본문 설명은 명세서를, 청구항 지도는 등록 청구항을 따랐습니다. 코인·거래소·기사 제목·숫자는 모두 가상입니다. 투자 권유가 아닙니다.',
 'kg': {'version': '1.0', 'page': PG, 'nodes': kgn, 'edges': kge}, 'refs': refs,
 'meta': meta_dict(TITLE, NUM, [P+'method/ngram-cooccurrence', P+'method/keyword-network', P+'metric/volatility-index', P+'method/robot-journalism'], ['kr1020190134874']),
}
