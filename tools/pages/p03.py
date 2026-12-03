# -*- coding: utf-8 -*-
# 03 블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법 (등록특허 10-2555652)
from lab import *

PG = '03_blockchain_anomaly'
NUM = '03'
TITLE = '블록체인 마을의 야간 경비원 — 이상징후 탐지 시스템 (등록특허 10-2555652)'

hero = hero_html(NUM, '블록체인 마을의 야간 경비원',
    '탈중앙화된 블록체인에서도 일이 <b>한 노드에 몰리면</b> 공격받기 쉬워집니다. 노드마다 데이터 생성 패턴을 지켜보다가 기준선을 넘는 노드를 찾아 <b>모두에게 알리는</b> 장치입니다.',
    [('g', '등록특허 10-2555652'), ('', '출원 2018-11-29 · 등록 2023-07-11'), ('', '특허권자 안상선'), ('i', '발명자 안상선 (단독)'), ('a', '청구항 1·4·5·8 유지')],
    ['노드(참여 컴퓨터)마다 주소를 적어 두고, 데이터를 얼마나 만들고·얼마나 오래 걸리고·얼마나 쓰는지 시간별 패턴을 기록해 기준선을 넘으면 이상 징후로 봅니다.',
     '블록체인은 참여자 과반을 조작하기 어렵다는 점에 기대는데, 실제로는 블록 생성이 컴퓨팅 파워 큰 노드에 몰리는 현상이 생겨 그 믿음이 흔들립니다.',
     '서버 감시, 카드 부정 사용 탐지, 공장 설비 경보처럼 "평소 패턴과 다르면 알린다"는 모든 감시 업무와 같은 뼈대입니다.'],
    [('P2P', '중앙 서버 없이 참여자끼리 직접 주고받는 방식'), ('Node', '노드. 블록체인 네트워크에 참여한 컴퓨터 하나'), ('Hash', '해시. 데이터를 짧은 고유 값으로 바꾸는 함수. 원래 사용자 정보를 감춘다'), ('51% 공격', '참여자 과반의 계산 능력을 쥐고 기록을 조작하는 공격')])

why = sec('why', '?', '왜 이런 장치가 필요했나', '상황: 모두가 감시한다더니, 한 사람에게 일이 몰렸다', talk([
    ('doc', 'think', '마을 장부를 모든 집이 한 부씩 나눠 갖는다고 해 봅시다. 장부를 고치려면 절반 넘는 집을 동시에 속여야 하죠. 이게 블록체인의 안전 장치예요.'),
    ('robo', 'wow', '절반을 속이는 건 불가능! 그러니 블록체인은 100% 안전!'),
    ('fly', 'point', '원문 배경 기술은 반대 사례를 말해. 51% 공격이 실제로 공개되고 있고, 계산 능력이 큰 노드에 블록 생성이 몰린다고([0025]).'),
    ('moa', 'think', '일이 몰리면 왜 위험해요?'),
    ('doc', 'board', '한 노드가 너무 많은 블록을 만들면, 그 노드가 뚫릴 때 피해가 커지고, 그 노드가 과반에 가까워질 수 있어요. 또 데이터가 모든 노드에 동시에 기록되지 않아 생기는 <b>지연·병목</b>도 약점이 됩니다(도면 1).'),
]) + pair('모두가 돌아가며 당번을 서기로 했는데, 힘센 한 집이 당번을 거의 다 서고 있다.', '블록 생성 보상 때문에 컴퓨팅 파워가 큰 노드로 블록 생성이 집중된다(원문 [0023]~[0025], 도면 2).', '이 특허에서는'))

big = sec('big', '◎', '큰 그림 — 경비 시스템을 돌려 봅시다', '도면 5 블록도: 데이터베이스(110) · 패턴 생성부(120) · 이상징후 탐지부(130) · 보안이벤트 처리부(140)',
    '<div class="panel"><div class="ptitle">이상징후 탐지시스템(100) — 기록에서 경보까지</div><div class="cwrap"><canvas class="wide" id="pipe_cv" data-h="300" role="img" aria-label="노드들의 데이터가 패턴 생성부와 탐지부를 거치고 이상 노드 정보가 다시 모든 노드로 전송되는 흐름"></canvas></div>'
    '<div class="insight">작은 네모는 노드에서 나온 기록입니다. 탐지부(130)에서 대부분은 "평소대로"로 지나가고, 기준선을 넘은 기록만 경보가 되어 보안이벤트 처리부(140)로 갑니다.</div></div>'
    '<div class="flow"><span class="s" data-go="#lv1">1 노드 주소와 전파</span><i>→</i><span class="s" data-go="#lv2">2 패턴 기록</span><i>→</i><span class="s" data-go="#lv3">3 기준선 탐지</span><i>→</i><span class="s" data-go="#lv4">4 경보 전파</span><i>→</i><span class="s" data-go="#claims">청구항 지도</span><i>→</i><span class="s" data-go="#duel">대결</span></div>'
    '<p class="note">개념정리: 누가 누구인지 알아야 한다(1) → 평소 모습을 기록해야 다름을 안다(2) → 기준선으로 다름을 판정한다(3) → 혼자 알면 소용없으니 모두에게 알린다(4).</p>')

lv1 = step('lv1', '1', '노드 주소와 블록 전파 — 누가 어디에 있나', '설정: 데이터베이스(110) · 청구항 1·5 · 도면 1~3',
    talk([
        ('doc', 'think', '경비원의 첫 일은 마을 주민 명부 만들기입니다. 그런데 블록체인은 이름이 다 가려져 있어요.'),
        ('robo', 'happy', '그럼 명부를 못 만들지! 경비 끝!'),
        ('fly', 'point', '이름은 몰라도 <b>주소값</b>은 알 수 있어. 원문 예처럼 "홍길동"은 몰라도 "144444"라는 주소는 특정할 수 있지([0033]).'),
        ('asst', 'shock', '아, 문패 번호로 집을 구분하는 거군요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 블록체인 데이터는 해시로 감춰져 IP 같은 사용자 정보를 찾기 어렵습니다.</p><p><b>해법:</b> 노드마다 고유한 주소값을 데이터베이스에 저장하고, 이후 모든 기록을 그 주소에 붙입니다(청구항 1 데이터베이스).</p><p><b>왜 전파를 보나:</b> 블록은 모든 노드에 동시에 기록되지 않고 컴퓨터 성능·통신 속도에 따라 차례로 퍼집니다. 느린 노드에서 생긴 지연·병목이 보안 약점이 됩니다(도면 1).</p><p class="easy">쉽게 말하면: 동네 소식이 집집마다 퍼지는 속도가 달라서, 늦게 듣는 집이 틈이 된다.</p>',
             say('asst', 'shock', '"한 노드에 몰린다"는 걸 숫자로 어떻게 봐요?') + '<p><b>학교 수학으로 보면:</b> 비율(백분율).</p><div class="eq">점유율 = <b>그 노드가 만든 블록 수</b> ÷ <em>전체 블록 수</em></div>'
             '<p><b>숫자로 한 번 해 보기:</b> 블록 200개 중 노드 N7이 84개를 만들었다면 84 ÷ 200 = <b>42%</b>. 과반(50%)까지 8%포인트밖에 안 남았어요.</p>' + say('asst', 'spark', '점유율이 50%에 가까워질수록 위험 신호군요!')) +
    pair('반 단체 대화방 공지가 휴대폰마다 늦게 뜨는 친구가 있으면, 그 친구만 엉뚱한 정보를 믿을 수 있다.', '노드 주소를 특정해 저장하고, 블록이 노드에 퍼지는 지연과 블록 생성의 집중을 관찰한다(도면 1·2·3).', '이 특허에서는') +
    talk([('robo', 'calc', '"힘센 노드" 단추 누르면 블록을 혼자 다 만들 수 있지? 멋지다!'), ('fly', 'magnify', '멋진 게 아니라 위험한 거야. 점유율 막대가 50% 선에 다가가는 걸 봐.')]) +
    panel('p1', '실험 1 · 블록이 퍼지는 마을', '<button type="button" class="bt tog" id="p1_pow" aria-pressed="false">힘센 노드 N7 (계산 능력 몰기)</button><button type="button" class="bt tog" id="p1_slow" aria-pressed="false">느린 노드 N3 (병목)</button>' + btn('▶ 블록 만들기 시작', 'primary', 'id="p1_go"'), 320, aria='노드 12개가 연결된 네트워크에서 새 블록이 차례로 퍼지고, 노드별 블록 생성 점유율 막대가 쌓인다',
          kpis=[('p1_k1', '만든 블록 수', 'g'), ('p1_k2', 'N7 점유율', 'r'), ('p1_k3', '전체 전파 시간', 'a'), ('p1_k4', '가장 늦은 노드', 'm')]) +
    explain('풀이', '<p>노드 원 안의 글자가 주소(가상)입니다. 블록이 만들어지면 이웃을 따라 물결처럼 퍼지고, 늦게 받은 노드일수록 원이 늦게 초록으로 바뀝니다.</p><p>"힘센 노드"를 켜면 N7이 블록 대부분을 만들어 오른쪽 점유율 막대가 50% 선에 다가갑니다.</p><p>업무에서는: 분산 시스템이라도 실제로는 한쪽에 일이 몰릴 수 있으니, "몰림" 자체를 감시 지표로 둡니다.</p>') +
    lim('주소만으로는 그 노드가 정상인지 공격자인지 모릅니다. 평소에 어떻게 움직이는지 기록이 있어야 "다름"을 알 수 있어요.') +
    code([('db[address] = node_info', '노드 주소를 키로 저장'), ('share = blocks[n] / sum(blocks)', '블록 생성 점유율')]) + quiz('q1'))

lv2 = step('lv2', '2', '패턴 기록 — 평소 모습을 알아야 다름을 안다', '방법: 시간별 패턴 정보 · 패턴 생성부(120) · 청구항 1·5',
    talk([
        ('doc', 'think', '이제 노드마다 시간에 따른 기록을 쌓습니다. 원문은 세 가지를 콕 집었어요.'),
        ('robo', 'wow', '데이터 크기! 크면 수상해!'),
        ('fly', 'point', '하나 더, 하나 더. <b>데이터 생성량</b>, <b>생성 소요시간</b>, <b>데이터 사용량</b>. 이 세 가지를 시간 흐름에 따라 기록해서 주소에 붙여 저장해(청구항 1).'),
        ('sia', 'think', '셋 다 볼 필요가 있어요?'),
        ('doc', 'front', '공격 방식마다 튀는 숫자가 달라서예요. 많이 만드는 공격, 느리게 만드는 공격, 많이 쓰는 공격.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 한순간의 값만 보면 원래 큰 노드인지 갑자기 커진 노드인지 구분할 수 없습니다.</p><p><b>해법:</b> 노드마다 시간 경과에 따른 패턴 정보를 만들어 주소값에 매핑해 저장합니다([0034]). 그래야 "평소 대비"를 계산할 수 있어요.</p><p class="easy">쉽게 말하면: 체온 한 번 재는 것보다 일주일 체온 기록이 있어야 "오늘 열이 난다"를 알 수 있다.</p>',
             say('asst', 'shock', '"평소"는 어떻게 숫자로 정해요?') + '<p><b>학교 수학으로 보면:</b> 평균(대푯값).</p><div class="eq">평균 = <b>값들의 합</b> ÷ <em>개수</em></div>'
             '<p><b>숫자로 한 번 해 보기:</b> 노드 N2의 지난 5시간 생성 소요시간이 2, 3, 2, 4, 4초라면 (2+3+2+4+4) ÷ 5 = <b>3초</b>. 지금 9초가 걸렸다면 평소의 3배입니다.</p>' + say('asst', 'spark', '평소 평균이 있으니 "3배"라는 말이 나오네요!')) +
    pair('편의점 사장님은 단골이 평소 몇 시에 무엇을 사는지 알아서, 이상한 결제를 금방 알아챈다.', '각 노드의 생성량·소요시간·사용량을 시간별로 기록해 주소값에 붙여 저장한다(원문 [0034]).', '이 특허에서는') +
    panel('p2', '실험 2 · 노드 8개의 실시간 기록판', '<div class="group"><span class="glabel">보는 값</span>' + btn('생성량', 'tog', 'data-k="0" aria-pressed="true"') + btn('생성 소요시간', 'tog', 'data-k="1" aria-pressed="false"') + btn('사용량', 'tog', 'data-k="2" aria-pressed="false"') + '</div>' + btn('⚡ 한 노드에 이상 행동 넣기', 'primary', 'id="p2_go"'), 320, aria='노드 8개의 시간별 기록이 작은 선 그래프로 흘러간다') +
    explain('풀이', '<p>작은 그래프 하나가 노드 하나의 기록입니다. 회색 점선이 그 노드의 평소(최근 평균)입니다.</p><p>"이상 행동 넣기"를 누르면 한 노드만 한 가지 값이 튑니다. 보는 값을 바꿔 가며 어느 값에서 튀는지 찾아보세요. 다른 값만 보고 있으면 놓칩니다.</p><p>업무에서는: 감시 지표는 하나로 끝내지 말고, 공격 방식별로 튀는 값을 함께 둡니다.</p>') +
    lim('기록을 눈으로 보는 것은 노드가 수천 개면 불가능합니다. "얼마나 튀면 이상인가"를 정하는 기준선이 필요합니다.') +
    code([('log[addr].append((t, size, dur, use))', '주소별 시간 기록'), ('log[addr][-24:].mean()', '최근 24개 평균 = 평소')]) + quiz('q2'))

lv3 = step('lv3', '3', '기준선 탐지 — 특이점에서 선을 넘으면 이상 징후', '방법: 임계값 초과 판단 · 이상징후 탐지부(130) · 청구항 1·5 · 도면 6·7',
    talk([
        ('doc', 'judge', '이 특허의 핵심 판정입니다. 특정 시간, 특정 주소, 특정 보상 시점 같은 <b>특이점</b>에서, 데이터 사용량 또는 생성 소요시간이 <b>임계값</b>을 넘으면 이상 징후로 봅니다.'),
        ('robo', 'happy', '임계값은 내가 정할게! 10! 아니 100! 멋진 숫자로!'),
        ('fly', 'arms', '원문은 관리자가 정하거나, <b>다른 노드들의 평균</b>을 기준으로 정할 수 있다고 했어([0039]). 멋진 숫자가 아니라 남들과 비교한 숫자야.'),
        ('moa', 'think', '"보상 시점"은 왜 특이점이에요?'),
        ('doc', 'think', '블록을 만들면 보상을 받으니까, 보상 직전·직후에 무리한 행동이 몰리기 쉬워요. 그래서 그때를 더 주의해서 봅니다.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 노드는 원래 조금씩 다르게 움직입니다. 조금 다른 것과 수상하게 다른 것을 나눠야 합니다.</p><p><b>해법:</b> 다른 노드들의 평균을 기준으로 임계값을 정하고, 넘으면 이상 징후로 판단합니다(도면 6). 다른 노드와 일정값 이상 차이 나는 노드를 찾을 수도 있어요(도면 7).</p><p class="easy">쉽게 말하면: 반 평균 키보다 조금 큰 건 정상, 반 평균에서 한참 벗어나면 "어? 다시 재 보자".</p>',
             say('asst', 'shock', '"한참"이 얼마예요? 기준이 있어야죠!') + '<p><b>학교 수학으로 보면:</b> 평균과 표준편차(산포도).</p><div class="eq">임계값 = <b>다른 노드 평균</b> + <em>k</em> × <i>표준편차</i></div>'
             '<table class="tb"><tr><th>조각</th><th>읽는 법 · 뜻</th></tr><tr><td>표준편차</td><td>값들이 평균에서 평균적으로 얼마나 떨어져 있나</td></tr><tr><td>k</td><td>"케이" — 얼마나 엄격할지 정하는 배수(작으면 민감)</td></tr></table>'
             '<p><b>숫자로 한 번 해 보기:</b> 다른 노드 4개의 사용량이 10, 12, 8, 10이면 평균 10. 평균과의 차이 0, 2, −2, 0을 제곱하면 0, 4, 4, 0 → 평균 2 → 제곱근 약 <b>1.41</b>(표준편차). k = 2이면 임계값 = 10 + 2 × 1.41 ≈ <b>12.8</b>. 노드 N7의 사용량이 19면 선을 넘으니 <b>이상 징후</b>.</p>'
             '<p class="note">원문은 "다른 노드들의 평균 등을 기준으로" 정한다고까지만 적었습니다. 표준편차를 쓰는 방식은 이 페이지가 고른 흔한 예시입니다.</p>' + say('asst', 'spark', 'k를 키우면 기준선이 올라가서 덜 깐깐해지는 거군요!')) +
    pair('체온 37.5도를 넘으면 다시 재 보는 학교 보건실 규칙.', '특이점에서 노드의 사용량 또는 생성 소요시간이 임계값을 넘으면 이상 징후로 탐지한다(청구항 1).', '이 특허에서는') +
    talk([('robo', 'calc', 'k를 0.5로 내리면 수상한 노드를 하나도 안 놓치겠지!'), ('fly', 'magnify', '대신 멀쩡한 노드도 잔뜩 걸릴걸. 아래 "오경보" 숫자를 같이 봐.')]) +
    panel('p3', '실험 3 · 기준선을 넘는 노드 찾기', rng_in('p3_k', '엄격함 k', 0.5, 4, 2, 0.5) + '<div class="group"><span class="glabel">보는 값</span>' + btn('사용량', 'tog', 'data-k="0" aria-pressed="true"') + btn('생성 소요시간', 'tog', 'data-k="1" aria-pressed="false"') + '</div>' + '<button type="button" class="bt tog" id="p3_rw" aria-pressed="false">보상 시점(특이점)</button>' + btn('▶ 새 시각 관측', 'primary', 'id="p3_go"'), 300, aria='노드 12개의 값 막대와 임계값 가로선. 선을 넘은 노드는 빨간색.',
          kpis=[('p3_k1', '다른 노드 평균', 'a'), ('p3_k2', '임계값', 'm'), ('p3_k3', '이상 징후 노드', 'r'), ('p3_k4', '그중 실제 공격 노드', 'g')]) +
    explain('풀이', '<p>막대가 노드별 값, 빨간 점선이 임계값입니다. 각 노드는 <b>자기를 뺀 나머지 노드</b>의 평균·표준편차로 잰 선과 비교됩니다.</p><p>숨은 공격 노드(N7)는 사용량이 크게 튑니다. k를 낮추면 N7은 확실히 잡히지만 다른 노드까지 빨갛게 변하고, k를 높이면 조용해지지만 N7을 놓칠 수 있어요.</p><p>"보상 시점"을 켜면 모든 노드의 값이 출렁여 기준선도 같이 오릅니다. 특이점을 따로 보는 이유입니다.</p>') +
    aicheck(say('robo', 'happy', '탐지 결과 이상 노드 0개! 우리 네트워크는 완벽하게 안전해!') + '<p><b>확인 질문:</b> 0개는 "안전"일 수도, "기준선이 너무 높음"일 수도 있습니다. 결과를 믿기 전에 ① 그날의 k와 보는 값이 무엇이었나, ② 알려진 공격 기록을 넣었을 때 잡히는지(시험 데이터)를 확인하세요.</p>') +
    lim('노드 대부분이 한꺼번에 오염되면 "다른 노드 평균" 자체가 같이 올라가 기준선이 무력해집니다. 그때는 관리자가 정한 고정 기준선(원문 [0039]의 다른 선택지)이 보완이 됩니다.') +
    code([('mu, sd = np.mean(others), np.std(others)', '다른 노드 평균·표준편차'), ('alert = (use > mu + k*sd) or (dur > ...)', '사용량 또는 소요시간이 넘으면 경보')]) + quiz('q3'))

lv4 = step('lv4', '4', '경보 전파 — 혼자 알면 소용없다', '방법: 보안 위험 메시지 · 보안이벤트 처리부(140) · 청구항 4·8 · 도면 4',
    talk([
        ('doc', 'think', '이상 노드를 찾았으면 이제 모두에게 알립니다. 원문은 이상 노드 정보를 담은 <b>보안 위험 메시지</b>를 각 노드로 보낸다고 했어요.'),
        ('robo', 'wow', '한 번 크게 외치면 끝!'),
        ('fly', 'point', '느린 노드는 못 들을 수도 있어. 그래서 원문은 메시지를 주기적 또는 비주기적으로 보내고, <b>받았다는 응답</b>을 돌려 달라고 요청할 수 있게 했어([0041]).'),
        ('asst', 'smile', '택배 수령 확인 문자 같은 거네요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 경비원 한 명만 알고 있으면 나머지 노드는 계속 그 노드와 거래합니다.</p><p><b>해법:</b> 위험 노드 정보를 모두와 공유해 각자 더 주의 깊게 지켜보게 하고, 일이 한 노드에 몰리지 않게 하는 안전장치로 씁니다([0051]).</p><p class="easy">쉽게 말하면: 아파트 단체 문자 "수상한 사람 주의" + "읽음 확인".</p>',
             say('asst', 'shock', '응답을 못 받은 노드는 어떻게 해요?') + '<p><b>학교 수학으로 보면:</b> 확률과 독립 시행(여러 번 시도).</p><div class="eq">한 번 보내 못 받을 확률이 <b>p</b>면, n번 보내도 못 받을 확률 = <em>p</em><sup>n</sup></div>'
             '<p><b>숫자로 한 번 해 보기:</b> 느린 노드가 한 번에 못 받을 확률이 0.3이면, 세 번 다시 보내도 못 받을 확률은 0.3 × 0.3 × 0.3 = <b>0.027</b>, 곧 약 2.7%.</p><p class="note">각 시도가 서로 영향을 주지 않는다고 단순하게 봤습니다.</p>' + say('asst', 'spark', '다시 보내기를 몇 번만 해도 거의 다 받게 되는군요!')) +
    pair('반장이 "내일 준비물" 공지를 보내고, 확인 답장이 없는 친구에게만 다시 보내기.', '이상 노드 정보가 담긴 보안 위험 메시지를 각 노드로 보내고, 수신 응답을 요청할 수 있다(청구항 4·8, [0041]).', '이 특허에서는') +
    panel('p4', '실험 4 · 보안 위험 메시지와 수신 응답', rng_in('p4_p', '못 받을 확률', 0, 0.8, 0.3, 0.1) + btn('▶ 경보 보내기', 'primary', 'id="p4_go"'), 320, aria='가운데 탐지 시스템에서 노드 12개로 메시지가 날아가고 응답이 돌아온다. 응답이 없으면 다시 보낸다.',
          kpis=[('p4_k1', '보낸 메시지', 'a'), ('p4_k2', '응답 받은 노드', 'g'), ('p4_k3', '다시 보낸 횟수', 'm'), ('p4_k4', '모두 받기까지', 'r')]) +
    explain('풀이', '<p>주황 네모가 보안 위험 메시지, 초록 네모가 "받았어요" 응답입니다. 응답이 없는 노드에는 다음 회차에 다시 보냅니다.</p><p>못 받을 확률을 올리면 다시 보내는 횟수가 늘지만, 결국 대부분 받게 됩니다. 손계산의 0.3³ = 0.027과 같은 원리예요.</p><p>업무에서는: 중요한 공지는 "보냈다"가 아니라 "받았다는 확인"을 기준으로 완료 처리합니다.</p>') +
    lim('메시지를 받은 노드가 실제로 그 노드와의 거래를 줄이는지는 각 노드의 정책에 달려 있습니다. 경보는 "판단 재료"를 나눠 주는 것까지입니다.') +
    code([("send(node, {'type':'risk','addr':a,'ack':True})", '응답을 요청하는 경보'), ('while unacked: resend(unacked)', '응답 없는 노드에 다시 보내기')]) + quiz('q4'))

claims = sec('claims', '§', '청구항 지도 — 이 특허가 지키는 것', '등록 공보 기준: 청구항 1·4·5·8 유지, 2·3·6·7 삭제', talk([
    ('sia', 'think', '이 특허는 청구항이 네 개뿐이네요?'),
    ('doc', 'board', '등록 과정에서 몇 개가 삭제되고, 남은 청구항 1에 "세 가지 패턴 정보"와 "임계값 판단"이 구체적으로 들어가 있어요. 시스템(1·4)과 방법(5·8)이 짝을 이룹니다.'),
]) + claimmap([
    ('청구항 1', '각 노드의 고유정보를 저장하는 <b>데이터베이스</b>', '#lv1', '단계 1'),
    ('청구항 1', '노드별 <b>데이터 생성량 · 생성 소요시간 · 데이터 사용량</b>의 시간별 패턴을 만들어 <b>주소값에 매핑</b>하는 <b>데이터 패턴 생성부</b>', '#lv2', '단계 2'),
    ('청구항 1', '<b>특정시간 · 특정 주소 · 특정 보상 시점</b>의 특이점에서 특이 패턴을 검출하는 <b>이상징후 탐지부</b>', '#lv3', '단계 3'),
    ('청구항 1', '<b>사용량 또는 생성 소요시간이 임계값을 초과</b>하면 이상 징후로 탐지', '#lv3', '단계 3'),
    ('청구항 1', '이상 노드 정보를 각 노드로 전송하는 <b>보안이벤트 처리부</b>', '#lv4', '단계 4'),
    ('청구항 4·8', '이상 노드 정보를 담은 <b>보안 위험 메시지</b>를 각 노드로 전송', '#lv4', '단계 4'),
    ('청구항 5', '같은 내용의 <b>방법</b> 청구항 (저장 → 패턴 생성 → 탐지 → 전송)', '#big', '큰 그림'),
]) + talk([('robo', 'happy', '심사관이 찾은 비슷한 기술도 있었대!'), ('fly', 'point', '공보 선행기술 목록에 블록체인 이상 탐지 논문(BAD, 2018)이 있어. 그래서 무엇이 다른지가 청구항에 구체적으로 적혀야 했던 거야.'), ('doc', 'think', '여기서는 단순하게 봤어요. 권리 범위 해석은 변리사·법원의 몫입니다.')]))

duel = sec('duel', 'VS', '대결 — 민감한 경비원 vs 신중한 경비원', '질문: 노드 30개 × 20시각 관측에서 숨은 공격 6건. 누구의 기준선이 손해를 덜 낼까?', duel_html(
    '"k = 1! 조금만 튀어도 경보! 하나도 안 놓친다!"', '"k = 3. 오경보가 쌓이면 아무도 경보를 안 믿어."',
    '▶ 600번 관측으로 대결', '설명용 모형입니다. "손해 = 놓친 공격 × 놓침 비용 + 오경보 × 1"로 셉니다. 놓침 비용을 바꾸면 승자가 바뀔 수 있어요.',
    rng_in('duel_c', '놓친 공격 1건의 비용 (오경보 몇 건어치?)', 1, 40, 10)))

outro = sec('outro', '끝', '정리 — 오늘의 만담 한 줄', '주소 → 기록 → 기준선 → 공유', '''<table class="tb"><tr><th>단계</th><th>한 줄</th><th>업무에서는</th></tr>
<tr><td>1 주소와 전파</td><td>이름은 몰라도 주소로 구분하고, 몰림을 본다</td><td>분산 시스템의 부하 쏠림 감시</td></tr>
<tr><td>2 패턴 기록</td><td>평소를 알아야 다름을 안다</td><td>서버·설비 로그를 시간별로 저장</td></tr>
<tr><td>3 기준선</td><td>다른 노드 평균에서 얼마나 벗어났나</td><td>경보 기준(k)과 오경보·놓침의 균형</td></tr>
<tr><td>4 경보 전파</td><td>보냈다가 아니라 받았다가 기준</td><td>읽음 확인이 있는 공지 체계</td></tr></table>''' + stage('st_out', 280))

body = hero + cast_section() + why + big + lv1 + lv2 + lv3 + lv4 + claims + duel + outro

js = r'''
Stage('st_hero',[
 {w:'doc',m:'front',t:'세 번째 무대! 2018년 출원, 2023년 등록된 「블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템」입니다. 박사 혼자 낸 특허예요!',c:'cheer'},
 {w:'robo',m:'wow',t:'블록체인은 모두가 장부를 나눠 가지니까 해킹 불가! 경비원 필요 없음!',r:'cheer'},
 {w:'fly',m:'point',t:'잠깐! 블록 만드는 일이 힘센 노드 하나에 몰리면 이야기가 달라져. 과반을 쥐면 장부를 고칠 수 있어.',r:'sad',f:'point_left'},
 {w:'robo',m:'sigh',t:'그, 그럼 누가 몰렸는지 어떻게 알아? 다 익명인데…',r:'sad'},
 {w:'fly',m:'arms',t:'이름 대신 주소! 주소마다 데이터를 얼마나 만들고, 얼마나 오래 걸리고, 얼마나 쓰는지 기록하지.'},
 {w:'asst',m:'shock',t:'그 기록에서 "수상하다"는 건 누가 판단해요?'},
 {w:'doc',m:'think',t:'다른 노드들의 평균을 기준으로 임계값을 정하고, 넘으면 이상 징후. 특히 보상 시점 같은 특이점을 눈여겨봅니다.'},
 {w:'moa',m:'think',t:'찾고 나면요? 경비원만 알고 끝이에요?'},
 {w:'robo',m:'happy',t:'아니지! 모든 노드에게 "저 노드 조심!" 메시지 발송!',r:'cheer',c:'cheer'},
 {w:'sia',m:'think',t:'느린 노드가 못 받으면요?',f:'point_right'},
 {w:'fly',m:'point',t:'받았다는 응답을 요청하고, 못 받았으면 다시 보내. 그게 단계 4야.',f:'point_left'},
 {w:'x1',m:'hint',t:'(방청석에서) 기준선을 낮추면 다 잡히는 거 아니에요?'},
 {w:'doc',m:'judge',t:'그 질문, 대결 코너에서 숫자로 답하겠습니다. 시작!',c:'cheer'}
]);
Stage('st_out',[
 {w:'doc',m:'judge',t:'오늘의 판정: 좋은 경비원은 많이 외치는 사람이 아니라, 믿을 만하게 외치는 사람!',c:'cheer'},
 {w:'robo',m:'sigh',t:'경보를 많이 울리면 칭찬받을 줄 알았는데… 아무도 안 믿는구나.',r:'sad',f:'point_left'},
 {w:'fly',m:'arms',t:'놓침과 오경보, 둘의 값을 정하고 기준선을 고르는 거야. 정답은 상황마다 달라.',r:'sad'},
 {w:'asst',m:'report',t:'오늘 배운 수학: 점유율, 평균, 표준편차, 그리고 다시 보내기의 확률 p의 n제곱!'},
 {w:'moa',m:'cheer',t:'다음 무대는 햇빛으로 폭염 피해를 미리 보는 특허래요!',r:'cheer',c:'cheer'}
]);
Pipe('pipe_cv',{seed:8,rate:5,speed:.6,nodes:[
 {id:'n1',label:'노드 A',sub:'0x1444',x:.08,y:.18,src:1,col:'#1e55c8',w:.1},{id:'n2',label:'노드 B',sub:'0x7a21',x:.08,y:.5,src:1,col:'#1e55c8',w:.1},{id:'n3',label:'노드 C',sub:'0x93fe',x:.08,y:.82,src:1,col:'#1e55c8',w:.1},
 {id:'db',label:'데이터베이스 110',sub:'노드 주소',x:.27,y:.5,col:'#5b6874',go:'#lv1',w:.15},
 {id:'pg',label:'패턴 생성부 120',sub:'생성량·소요시간·사용량',x:.47,y:.5,col:'#9b3fb5',go:'#lv2',w:.17},
 {id:'ad',label:'이상징후 탐지부 130',sub:'임계값 판단',x:.67,y:.5,col:'#a35c00',filter:.12,go:'#lv3',w:.17},
 {id:'se',label:'보안이벤트 처리부 140',sub:'위험 메시지',x:.86,y:.5,col:'#c9302c',go:'#lv4',w:.18},
 {id:'b1',label:'→ 모든 노드',x:.86,y:.15,col:'#c9302c',w:.14},{id:'b2',label:'→ 응답 요청',x:.86,y:.85,col:'#c9302c',w:.14}],
 edges:[['n1','db'],['n2','db'],['n3','db'],['db','pg'],['pg','ad'],['ad','se'],['se','b1'],['se','b2']],caption:'원문 도면 5 · 도면 8 순서 S200 → S202 → S204 → S206'});
$$('.flow .s').forEach(function(s){s.onclick=function(){location.hash=s.dataset.go}});
/* 실험 1: 전파 */
(function(){var cv=$('#p1_cv'),R=rng(31),N=[],E=[],pow=false,slow=false,run=false,blocks=[],cnt=[],t=0,wave=null;
for(var i=0;i<12;i++){var a=i/12*Math.PI*2;N.push({x:.3+.22*Math.cos(a)+(R()-.5)*.05,y:.5+.36*Math.sin(a)+(R()-.5)*.06,addr:'0x'+Math.floor(4096+R()*61439).toString(16),got:-1});cnt.push(0)}
for(i=0;i<12;i++){E.push([i,(i+1)%12]);if(R()<.5)E.push([i,(i+5)%12])}
$('#p1_pow').onclick=function(){pow=!pow;this.setAttribute('aria-pressed',pow)};$('#p1_slow').onclick=function(){slow=!slow;this.setAttribute('aria-pressed',slow)};
$('#p1_go').onclick=function(){run=!run;this.textContent=run?'⏸ 멈춤':'▶ 블록 만들기 시작'};
function mine(){var w=N.map(function(n,i){return i===6&&pow?14:1}),s=w.reduce(function(a,b){return a+b}),r=R()*s,k=0;while(r>w[k]){r-=w[k];k++}cnt[k]++;N.forEach(function(n){n.got=-1});N[k].got=0;wave={src:k,t:0,dist:dist(k)}}
function dist(k){var d=N.map(function(){return 1e9});d[k]=0;for(var it=0;it<12;it++)E.forEach(function(e){var c=1+(slow&&(e[0]===3||e[1]===3)?4:0);if(d[e[0]]+c<d[e[1]])d[e[1]]=d[e[0]]+c;if(d[e[1]]+c<d[e[0]])d[e[0]]=d[e[1]]+c});return d}
function kp(){var s=cnt.reduce(function(a,b){return a+b},0);$('#p1_k1').textContent=s+'개';$('#p1_k2').textContent=s?(100*cnt[6]/s).toFixed(0)+'%':'–';if(wave){var mx=Math.max.apply(0,wave.dist);$('#p1_k3').textContent=(mx*0.4).toFixed(1)+'초';$('#p1_k4').textContent='N'+(wave.dist.indexOf(mx)+1)}
 $('#p1_say').innerHTML='N7 점유율 '+(s?(100*cnt[6]/s).toFixed(0):0)+'%'+(s&&cnt[6]/s>0.4?' — <b>과반에 가까워지고 있어요. 위험 신호!</b>':'.')+(slow?' 느린 노드 N3을 거치는 길은 전파가 늦어 병목이 생깁니다.':'')}
kp();$('#p1_say').textContent='▶ 시작을 누르고, "힘센 노드"와 "느린 노드"를 켜 보세요.';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 노드 12개');if(run){t+=dt;if(t>(RM?.2:1.6)){t=0;mine();kp()}}if(wave)wave.t+=dt*2.5;
 E.forEach(function(e){var a=N[e[0]],b=N[e[1]];x.strokeStyle=slow&&(e[0]===3||e[1]===3)?'rgba(201,48,44,.5)':'#c4ccd6';x.lineWidth=slow&&(e[0]===3||e[1]===3)?3:1.5;x.beginPath();x.moveTo(a.x*W,a.y*H);x.lineTo(b.x*W,b.y*H);x.stroke()});
 N.forEach(function(n,i){var on=wave&&wave.t>=wave.dist[i];x.fillStyle=on?(wave.src===i?C.amber:C.gfp):'#fff';x.strokeStyle=i===6&&pow?C.eye:i===3&&slow?C.amber:C.text;x.lineWidth=i===6&&pow?3:1.5;x.beginPath();x.arc(n.x*W,n.y*H,20,0,7);x.fill();x.stroke();T(x,'N'+(i+1),n.x*W,n.y*H-5,{a:'center',b:1,s:12,c:on?'#fff':C.text});T(x,n.addr,n.x*W,n.y*H+8,{a:'center',s:9,c:on?'#fff':C.muted})});
 var s=cnt.reduce(function(a,b){return a+b},0)||1,bx=W*0.66,bw=W*0.3;T(x,'노드별 블록 생성 점유율',bx,22,{b:1,s:13});cnt.forEach(function(c,i){var Y=38+i*20;T(x,'N'+(i+1),bx,Y+7,{s:11,c:C.muted});x.fillStyle=i===6?C.eye:C.info;x.fillRect(bx+34,Y,bw*c/s,14);T(x,(100*c/s).toFixed(0)+'%',bx+40+bw*c/s,Y+7,{s:11})});
 x.strokeStyle=C.eye;x.setLineDash([4,4]);x.beginPath();x.moveTo(bx+34+bw*.5,32);x.lineTo(bx+34+bw*.5,38+12*20);x.stroke();x.setLineDash([]);T(x,'50% 선',bx+34+bw*.5,38+12*20+10,{a:'center',s:11,c:C.eye,b:1});
});})();
/* 실험 2: 기록판 */
(function(){var cv=$('#p2_cv'),R=rng(52),k=0,H=[],bad=-1,badk=0,t=0;for(var i=0;i<8;i++){H.push([[],[],[]])}
var base=[[10,3,50],[12,2.5,60],[9,3.5,45],[11,3,55],[10,2,52],[13,3,58],[8,4,48],[11,2.8,50]];
function push(){for(var i=0;i<8;i++)for(var q=0;q<3;q++){var v=base[i][q]*(1+0.12*gauss(R));if(i===bad&&q===badk)v*=2.6;H[i][q].push(v);if(H[i][q].length>40)H[i][q].shift()}}
for(var z=0;z<40;z++)push();
$$('#p2 [data-k]').forEach(function(b){b.onclick=function(){k=+b.dataset.k;$$('#p2 [data-k]').forEach(function(q){q.setAttribute('aria-pressed',q===b)})}});
$('#p2_go').onclick=function(){bad=Math.floor(R()*8);badk=Math.floor(R()*3);$('#p2_say').innerHTML='어느 노드의 어떤 값이 튀었을까요? 보는 값을 바꿔 가며 찾아보세요. (정답: <span style="filter:blur(4px)" onclick="this.style.filter=\'none\'">N'+(bad+1)+' · '+['생성량','생성 소요시간','사용량'][badk]+'</span> ← 눌러서 확인)'};
$('#p2_say').textContent='⚡ 단추를 누르면 한 노드에 이상 행동이 생깁니다.';
var nm=['생성량(KB)','생성 소요시간(초)','사용량(KB)'];
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,Hh=f.H;grid(x,W,Hh);stamp(x,W,'가상 노드 기록');t+=dt;if(t>(RM?99:.35)){t=0;push()}
 T(x,'보는 값: '+nm[k],12,16,{b:1,s:13,c:C.stain});var cw=(W-20)/4,ch=(Hh-40)/2;
 for(var i=0;i<8;i++){var X=10+(i%4)*cw,Y=30+Math.floor(i/4)*ch,d=H[i][k],mn=Math.min.apply(0,d),mx=Math.max.apply(0,d),avg=d.slice(0,30).reduce(function(a,b){return a+b},0)/30,lo=Math.min(mn,avg*0.6),hi=Math.max(mx,avg*1.6);
  var last=d[d.length-1],hot=last>avg*1.8;rr(x,X+4,Y+4,cw-8,ch-8,8,hot?'#fcebea':'#fff',hot?C.eye:C.rule,hot?2:1);T(x,'N'+(i+1),X+14,Y+18,{b:1,s:12,c:hot?C.eye:C.text});T(x,last.toFixed(1),X+cw-14,Y+18,{a:'right',s:12,c:C.muted});
  function YY(v){return Y+ch-14-(ch-40)*(v-lo)/(hi-lo)}x.setLineDash([3,3]);x.strokeStyle=C.muted;x.beginPath();x.moveTo(X+10,YY(avg));x.lineTo(X+cw-10,YY(avg));x.stroke();x.setLineDash([]);
  x.strokeStyle=hot?C.eye:C.info;x.lineWidth=1.6;x.beginPath();d.forEach(function(v,j){var XX=X+10+(cw-20)*j/39;j?x.lineTo(XX,YY(v)):x.moveTo(XX,YY(v))});x.stroke()}
});})();
/* 실험 3: 기준선 */
(function(){var cv=$('#p3_cv'),k=0,rw=false,seed=1,V=[];
function gen(){var R=rng(70+seed);V=[];for(var i=0;i<12;i++){var u=10*(1+0.15*gauss(R)),d=3*(1+0.15*gauss(R));if(rw){u*=1.4+0.2*R();d*=1.3}if(i===6){u*=1.9;d*=1.15}V.push([u,d])}upd()}
function th(i){var o=V.filter(function(v,j){return j!==i}).map(function(v){return v[k]}),m=o.reduce(function(a,b){return a+b},0)/o.length,s=Math.sqrt(o.reduce(function(a,b){return a+(b-m)*(b-m)},0)/o.length);return [m,m+(+$('#p3_k').value)*s]}
function upd(){$('#p3_k_v').textContent=$('#p3_k').value;var al=[];V.forEach(function(v,i){if(v[k]>th(i)[1])al.push(i)});var t6=th(6);$('#p3_k1').textContent=t6[0].toFixed(1);$('#p3_k2').textContent=t6[1].toFixed(1);$('#p3_k3').textContent=al.length+'개';$('#p3_k4').textContent=al.indexOf(6)>=0?'잡음 (N7)':'놓침';
 $('#p3_say').innerHTML='k = '+$('#p3_k').value+': 이상 징후 <b>'+al.length+'개</b>'+(al.length?' ('+al.map(function(i){return 'N'+(i+1)}).join(', ')+')':'')+'. 숨은 공격 노드 N7은 '+(al.indexOf(6)>=0?'<b>잡혔어요</b>':'<b>놓쳤어요</b>')+(al.length>1?'. N7이 아닌 노드는 오경보입니다.':'.')+(k===1?' (소요시간으로 보면 N7은 덜 튀어요. 보는 값이 중요합니다.)':'')}
$('#p3_k').oninput=upd;$('#p3_go').onclick=function(){seed++;gen()};$('#p3_rw').onclick=function(){rw=!rw;this.setAttribute('aria-pressed',rw);gen()};
$$('#p3 [data-k]').forEach(function(b){b.onclick=function(){k=+b.dataset.k;$$('#p3 [data-k]').forEach(function(q){q.setAttribute('aria-pressed',q===b)});upd()}});gen();
Loop.add(cv,function(){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 관측 · N7이 숨은 공격 노드');if(!V.length)return;var mx=Math.max.apply(0,V.map(function(v,i){return Math.max(v[k],th(i)[1])}))*1.1,bw=(W-80)/12;
 V.forEach(function(v,i){var X=50+i*bw,h=(H-60)*v[k]/mx,t=th(i)[1],ty=H-30-(H-60)*t/mx,al=v[k]>t;x.fillStyle=al?C.eye:C.info;x.fillRect(X+bw*.2,H-30-h,bw*.6,h);x.strokeStyle=C.eye;x.setLineDash([4,3]);x.beginPath();x.moveTo(X+2,ty);x.lineTo(X+bw-2,ty);x.stroke();x.setLineDash([]);T(x,'N'+(i+1),X+bw/2,H-16,{a:'center',s:12,b:i===6});T(x,v[k].toFixed(1),X+bw/2,H-38-h,{a:'center',s:11,c:al?C.eye:C.muted})});
 T(x,(k?'생성 소요시간(초)':'사용량(KB)')+(rw?' · 보상 시점':''),50,16,{b:1,s:13});T(x,'빨간 점선 = 그 노드의 임계값(나머지 노드 평균 + k×표준편차)',W-14,30,{a:'right',s:11,c:C.eye})});
})();
/* 실험 4: 경보 전파 */
(function(){var cv=$('#p4_cv'),N=[],M=[],round=0,sent=0,re=0,t=0,run=false,done=-1,R=rng(9);
for(var i=0;i<12;i++){var a=i/12*Math.PI*2;N.push({a:a,ack:false,i:i})}
$('#p4_p').oninput=function(){$('#p4_p_v').textContent=this.value};
function send(){var p=+$('#p4_p').value;round++;N.forEach(function(n){if(n.ack)return;sent++;if(round>1)re++;var lost=n.i===6?false:R()<p;M.push({n:n.i,k:0,lost:lost,back:false})});kp()}
function kp(){var a=N.filter(function(n){return n.ack}).length;$('#p4_k1').textContent=sent+'통';$('#p4_k2').textContent=a+' / 11';$('#p4_k3').textContent=re+'번';$('#p4_k4').textContent=done>0?done+'회차':'진행 중'}
$('#p4_go').onclick=function(){N.forEach(function(n){n.ack=n.i===6});M=[];round=0;sent=0;re=0;done=-1;t=0;run=true;send();$('#p4_say').textContent='1회차 발송! 응답이 없는 노드는 다음 회차에 다시 받습니다. (N7은 이상 노드라 받는 대상에서 뺐어요.)'};
kp();$('#p4_say').textContent='▶ 경보 보내기를 누르세요.';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W);var cx=W/2,cy=H/2,r=Math.min(W*0.36,H*0.4);
 if(run){t+=dt;if(t>(RM?.05:2.4)){t=0;if(N.every(function(n){return n.ack})){run=false;done=round;kp();$('#p4_say').innerHTML='<b>'+round+'회차</b>에 모든 노드가 받았어요. 보낸 메시지 '+sent+'통 중 다시 보낸 것 '+re+'통.'}else{send()}}}
 N.forEach(function(n){var X=cx+r*Math.cos(n.a),Y=cy+r*0.9*Math.sin(n.a);x.fillStyle=n.i===6?'#fcebea':n.ack?C.gfp:'#fff';x.strokeStyle=n.i===6?C.eye:C.text;x.lineWidth=1.5;x.beginPath();x.arc(X,Y,18,0,7);x.fill();x.stroke();T(x,n.i===6?'N7 ⚠':'N'+(n.i+1),X,Y,{a:'center',s:11,b:1,c:n.ack&&n.i!==6?'#fff':C.text})});
 rr(x,cx-60,cy-22,120,44,10,'#fff',C.eye,2);T(x,'탐지 시스템',cx,cy-6,{a:'center',b:1,s:12,c:C.eye});T(x,'보안이벤트 140',cx,cy+10,{a:'center',s:10,c:C.muted});
 M.forEach(function(m){m.k+=dt*(RM?99:1.1);var n=N[m.n],X=cx+r*Math.cos(n.a),Y=cy+r*0.9*Math.sin(n.a);if(!m.back){var p=Math.min(m.k,1);if(m.lost&&p>.6){m.dead=1;return}x.fillStyle=C.amber;x.fillRect(lerp(cx,X,p)-5,lerp(cy,Y,p)-5,10,10);if(p>=1){m.back=true;m.k=0}}else{var q=Math.min(m.k,1);x.fillStyle=C.gfp;x.fillRect(lerp(X,cx,q)-4,lerp(Y,cy,q)-4,8,8);if(q>=1){n.ack=true;m.dead=1;kp()}}});
 M=M.filter(function(m){return !m.dead});T(x,'주황 = 보안 위험 메시지 · 초록 = 수신 응답',12,H-12,{s:12,c:C.muted});
});})();
/* 대결 */
(function(){$('#duel_c').oninput=function(){$('#duel_c_v').textContent=this.value};
$('#duel_go').onclick=function(){var R=rng(404),obs=[];for(var i=0;i<600;i++){var atk=i%100===37;obs.push({z:atk?2+2.2*R():gauss(R),atk:atk})}
 function run(k){var miss=0,fa=0;obs.forEach(function(o){var al=o.z>k;if(o.atk&&!al)miss++;if(!o.atk&&al)fa++});return [miss,fa]}
 var c=+$('#duel_c').value,a=run(1),b=run(3),ca=a[0]*c+a[1],cb=b[0]*c+b[1];$('#duel_r').textContent=ca+'점';$('#duel_f').textContent=cb+'점';
 $('#duel_v').innerHTML='<b>하루:</b> 주판봇(k=1) 놓침 '+a[0]+'건·오경보 '+a[1]+'건 → 손해 '+ca+'점. 초파리(k=3) 놓침 '+b[0]+'건·오경보 '+b[1]+'건 → 손해 '+cb+'점.<br><b>박사(조건부 판정):</b> '+(cb<ca?'초파리 연구원 승!':cb>ca?'주판봇 승!':'무승부!')+' 단, 놓침 비용을 '+c+'으로 정했을 때의 결과예요. 공격 한 건이 치명적인 곳이라면 비용을 올려 다시 재 보세요. 기준선은 "얼마나 놓쳐도 되나"를 먼저 정해야 고를 수 있습니다.'}})();
'''

quizd = {
 'q1': {'q': '블록 200개 중 한 노드가 110개를 만들었다. 점유율과 의미는?', 'o': ['55% — 과반을 넘어 위험', '45% — 안전', '110% — 계산 오류'], 'a': 0, 'why': '110 ÷ 200 = 0.55. 과반을 넘으면 그 노드가 기록을 좌우할 위험이 커집니다.'},
 'q2': {'q': '원문 청구항 1의 패턴 정보 세 가지가 아닌 것은?', 'o': ['데이터 생성량', '데이터 생성 소요시간', '노드 운영자의 실명'], 'a': 2, 'why': '세 가지는 생성량·생성 소요시간·사용량입니다. 실명은 해시 때문에 알기 어렵고, 대신 주소값을 씁니다.'},
 'q3': {'q': '다른 노드 평균 20, 표준편차 2, k = 3이면 임계값은?', 'o': ['23', '26', '60'], 'a': 1, 'why': '20 + 3 × 2 = 26. 이 값을 넘는 노드를 이상 징후로 봅니다.'},
 'q4': {'q': '한 번에 못 받을 확률이 0.5인 노드에 세 번 보냈다. 세 번 다 못 받을 확률은?', 'o': ['0.125', '0.5', '1.5'], 'a': 0, 'why': '0.5 × 0.5 × 0.5 = 0.125. 시도가 서로 영향을 주지 않는다고 단순하게 본 값입니다.'},
}

P = 'lab:'
kgn = [
 node(P+'concept/node-address', 'Concept', '노드 주소값', 'node address', PG, '#lv1', '해시로 사용자 정보가 가려져도 노드를 특정할 수 있는 고유 주소.'),
 node(P+'concept/block-concentration', 'Concept', '블록 생성 집중', 'block production concentration', PG, '#lv1', '보상과 계산 능력 때문에 블록 생성이 특정 노드에 몰리는 현상.'),
 node(P+'concept/51-percent-attack', 'Concept', '51% 공격', '51% attack', PG, '#why', '참여자 과반의 계산 능력을 쥐고 기록을 조작하는 공격.'),
 node(P+'method/pattern-logging', 'Method', '시간별 패턴 기록', 'time-series pattern logging', PG, '#lv2', '노드별 생성량·생성 소요시간·사용량을 시간 흐름에 따라 기록해 주소에 붙이는 방법.'),
 node(P+'concept/mean', 'Concept', '평균', 'mean', PG, '#lv2', '값들의 합을 개수로 나눈 대푯값.', domain=('stats',)),
 node(P+'concept/standard-deviation', 'Concept', '표준편차', 'standard deviation', PG, '#lv3', '값들이 평균에서 얼마나 흩어져 있는지 나타내는 수.', domain=('stats',)),
 node(P+'method/threshold-detection', 'Method', '임계값 초과 탐지', 'threshold-based anomaly detection', PG, '#lv3', '특이점에서 사용량 또는 생성 소요시간이 임계값을 넘으면 이상 징후로 판단하는 방법.'),
 node(P+'concept/singular-point', 'Concept', '특이점(특정시간·주소·보상 시점)', 'singular points', PG, '#lv3', '이상 행동이 몰리기 쉬워 따로 살피는 시각·주소·보상 시점.'),
 node(P+'method/risk-broadcast', 'Method', '보안 위험 메시지 전파', 'security risk broadcast', PG, '#lv4', '이상 노드 정보를 담은 메시지를 모든 노드로 보내고 수신 응답을 요청하는 방법.'),
 node(P+'concept/repeated-trials', 'Concept', '독립 시행 확률', 'independent trials', PG, '#lv4', '한 번 실패 확률이 p일 때 n번 모두 실패할 확률 p^n.', domain=('stats',)),
 node(P+'limit/false-alarm', 'Limitation', '오경보와 놓침의 맞바꿈', 'false alarm vs miss trade-off', PG, '#duel', '기준선을 낮추면 오경보가, 높이면 놓침이 늘어난다.'),
 node(P+'limit/no-baseline', 'Limitation', '평소 기록 없이는 다름을 모른다', 'no baseline', PG, '#lv1', '주소만으로는 정상인지 이상인지 판단할 수 없다.'),
 node(P+'claim/kr10-2555652-claim1', 'Claim', '노드 패턴의 임계값 초과로 이상 징후를 탐지하고 전송하는 시스템(청구항 1)', 'Claim 1 of KR 10-2555652', PG, '#claims', level=3, src=[{'ref': 'kr102555652', 'loc': '청구항 1'}]),
 node(P+'work/kr102555652', 'Work', '블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법', 'Anomaly detection by monitoring blockchain data', PG, '#top'),
]
kge = [
 edge(P+'concept/block-concentration', 'relatedTo', P+'concept/51-percent-attack', '#why'),
 edge(P+'concept/node-address', 'hasLimitation', P+'limit/no-baseline', '#lv1'),
 edge(P+'limit/no-baseline', 'addressedBy', P+'method/pattern-logging', '#lv2'),
 edge(P+'concept/mean', 'prerequisiteOf', P+'method/threshold-detection', '#lv3'),
 edge(P+'concept/standard-deviation', 'prerequisiteOf', P+'method/threshold-detection', '#lv3'),
 edge(P+'method/pattern-logging', 'prerequisiteOf', P+'method/threshold-detection', '#lv3'),
 edge(P+'concept/singular-point', 'partOf', P+'method/threshold-detection', '#lv3'),
 edge(P+'method/threshold-detection', 'hasLimitation', P+'limit/false-alarm', '#duel'),
 edge(P+'method/threshold-detection', 'prerequisiteOf', P+'method/risk-broadcast', '#lv4'),
 edge(P+'concept/repeated-trials', 'prerequisiteOf', P+'method/risk-broadcast', '#lv4'),
 edge(P+'claim/kr10-2555652-claim1', 'assertedIn', P+'work/kr102555652', '#claims'),
]
refs = [patent_ref('kr102555652', '블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법', '10-2555652', '등록특허 (등록 2023-07-11, 출원 10-2018-0150559, 2018-11-29, 공개 10-2020-0064434)', 2023, '특허권자 안상선', '발명자 안상선'),
 {'id': 'signorini2018bad', 'type': 'article', 'title': 'BAD: a Blockchain Anomaly Detection solution', 'author': [{'family': 'Signorini', 'given': 'Matteo'}], 'issued': {'date-parts': [[2018]]},
  'note': '등록 공보의 선행기술조사문헌(심사관 인용)으로 이름만 확인', 'lab': {'work': 'lab:work/signorini2018bad', 'role': 'background', 'supports': [], 'locs': [], 'verified': {'title': True, 'author': True, 'year': True, 'container': False}}}]
refs[0]['lab']['supports'] = [P+'claim/kr10-2555652-claim1']

PAGE = {
 'num': NUM, 'title': TITLE,
 'desc': '등록특허 10-2555652 「블록체인 데이터의 모니터링을 통한 이상징후 탐지시스템 및 방법」을 만담과 움직이는 대시보드로 소개합니다. 노드 주소, 시간별 패턴, 임계값 탐지, 보안 위험 메시지 전파.',
 'nav': [('why', '왜'), ('big', '큰 그림'), ('lv1', '1 주소·전파'), ('lv2', '2 패턴'), ('lv3', '3 기준선'), ('lv4', '4 경보'), ('claims', '청구항'), ('duel', '대결'), ('outro', '정리'), ('kg', '색인')],
 'body': body, 'js': js, 'quiz': quizd,
 'footnote': '원자료: 대한민국 등록특허공보 10-2555652 (2023-07-17 공고), 특허권자·발명자 안상선. 노드 주소와 숫자는 모두 가상입니다.',
 'kg': {'version': '1.0', 'page': PG, 'nodes': kgn, 'edges': kge}, 'refs': refs,
 'meta': meta_dict(TITLE, NUM, [P+'method/pattern-logging', P+'method/threshold-detection', P+'method/risk-broadcast', P+'concept/block-concentration'], ['kr102555652']),
}
