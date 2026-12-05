# -*- coding: utf-8 -*-
# 05 이미지 추천 방법, 장치, 기록매체 및 컴퓨터 프로그램 (등록특허 10-2666665)
from lab import *

PG = '05_image_recommend'
NUM = '05'
TITLE = '"수출 급감"에 오르는 그래프는 안 돼요 — 이미지 추천 방법 (등록특허 10-2666665)'

hero = hero_html(NUM, '"수출 급감"에 오르는 그래프는 안 돼요',
    '기사에 맞는 사진을 고를 때 <b>무엇에 관한 글인지(키워드)</b>뿐 아니라 <b>좋은 소식인지 나쁜 소식인지(방향성 단어)</b>까지 읽어 이미지를 추천하고, 해로운 그림은 거르고, 사람이 고른 그림은 다음에 더 잘 추천하는 방법입니다.',
    [('g', '등록특허 10-2666665'), ('', '출원 2021-05-10 · 등록 2024-05-13'), ('', '우선권 2020-11-20'), ('', '특허권자 (주)엠로보'), ('i', '발명자 6명 (안상선 포함, M-Robo 연구진)'), ('a', '청구항 1~4·6~8 유지')],
    ['기사 텍스트에서 키워드와 긍정·부정 방향성 단어를 뽑아, 저장된 이미지 중 맞는 것을 후보로 고르고, 유해 이미지를 거르고, 크기를 맞춰 추천합니다.',
     '로봇 기사는 빠르게 쓰지만 어울리는 사진을 붙이는 일은 사람이 하고 있었습니다. 주제만 맞고 분위기가 반대인 사진은 기사를 망칩니다.',
     '보도자료·블로그·쇼핑몰 상세 페이지·사내 소식지처럼 "글에 맞는 그림 붙이기"를 자동화할 때 같은 원리를 씁니다.'],
    [('NLP', '자연어 처리. 컴퓨터가 사람의 글을 분석하는 기술'), ('RPA', '로보틱 프로세스 자동화. 반복 업무를 소프트웨어 봇이 대신하는 기술'), ('PPL', '간접 광고. 상품을 슬쩍 보여 주는 광고')])

why = sec('why', '?', '왜 이런 장치가 필요했나', '상황: 글은 1초, 사진은 10분', talk([
    ('doc', 'think', '로봇 기자가 1초 만에 "반도체 수출 급감" 기사를 썼어요. 이제 사진을 붙여야 합니다. 편집자라면 어떤 사진을 고르겠어요?'),
    ('robo', 'wow', '반도체 기사니까 반도체 사진! 수출이니까 쭉쭉 오르는 그래프도 좋고!'),
    ('fly', 'point', '급감이라며! 오르는 그래프를 붙이면 독자가 정반대로 읽어. 주제만 맞으면 안 되고 분위기도 맞아야 해.'),
    ('sia', 'think', '그럼 컴퓨터가 "분위기"를 어떻게 알아요?'),
    ('doc', 'board', '이 특허는 그 분위기를 <b>긍정 또는 부정과 관련된 방향성 단어</b>로 잡습니다. "증가·호조"는 긍정, "급감·부진"은 부정. 키워드와 함께 보는 것이 청구항 1의 핵심이에요.'),
]) + pair('친구 생일 축하 글에 장례식 꽃 사진을 붙이면 주제(꽃)는 맞아도 큰일 난다.', '텍스트에서 키워드와 긍정·부정 방향성 단어를 함께 뽑아 그에 맞는 이미지를 추천 후보로 정한다(청구항 1).', '이 특허에서는'))

big = sec('big', '◎', '큰 그림 — 추천 기계를 돌려 봅시다', '도면 5 순서도: 추출(S10) → 후보 결정(S20) → 필터링·크기 조정 → 출력 → 선택 반영',
    '<div class="panel"><div class="ptitle">이미지 추천 장치(100) — 글이 그림을 만나기까지</div><div class="cwrap"><canvas class="wide" id="pipe_cv" data-h="300" role="img" aria-label="기사 글에서 키워드와 방향성 단어를 뽑고, 정보 행렬로 이미지 후보를 고르고, 유해 이미지를 걸러 크기를 맞춘 뒤 추천하고, 사용자 선택이 다시 가중치로 돌아가는 흐름"></canvas></div>'
    '<div class="insight">맨 오른쪽에서 사용자가 고른 그림의 정보가 다시 정보 행렬로 돌아갑니다. 쓸수록 똑똑해지는 고리예요.</div></div>'
    '<div class="flow"><span class="s" data-go="#lv1">1 키워드·방향성 뽑기</span><i>→</i><span class="s" data-go="#lv2">2 정보 행렬로 후보 고르기</span><i>→</i><span class="s" data-go="#lv3">3 거르고 크기 맞추기</span><i>→</i><span class="s" data-go="#lv4">4 선택을 배우기</span><i>→</i><span class="s" data-go="#claims">청구항 지도</span><i>→</i><span class="s" data-go="#duel">대결</span></div>'
    '<p class="note">개념정리: 글을 읽어야 한다(1) → 읽은 것을 그림과 맞춰 점수로(2) → 점수가 높아도 해로운 그림은 빼야 한다(3) → 사람의 선택으로 점수를 고친다(4).</p>')

lv1 = step('lv1', '1', '키워드와 방향성 단어 뽑기', '방법: 자연어 처리 · 청구항 1 · 도면 2',
    talk([
        ('doc', 'think', '첫 단계는 글 읽기입니다. 원문 도면 2는 기사 제목·부제목·본문에서 키워드는 <b>네모</b>로, 방향성 단어는 <b>동그라미</b>로 표시해 보여 줘요.'),
        ('robo', 'happy', '명사만 뽑으면 끝이지! 반도체, 수출, 기업!'),
        ('fly', 'point', '명사만 뽑으면 "급감"이 빠지잖아. 이 특허가 다른 점은 키워드와 함께 <b>긍정 또는 부정 방향성 단어</b>를 꼭 같이 뽑는다는 거야.'),
        ('moa', 'think', '방향성 단어는 몇 개나 있어요?'),
        ('doc', 'front', '분야마다 사전을 만듭니다. 경제 기사라면 "증가·상승·호조"와 "감소·하락·부진" 같은 말들이죠.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 같은 키워드라도 좋은 소식과 나쁜 소식에 어울리는 그림은 다릅니다.</p><p><b>해법:</b> 텍스트에 자연어 처리를 적용해 키워드와 방향성 단어를 함께 추출합니다(청구항 1). 제목·부제목·본문, 섹션 정보까지 봅니다([0036]).</p><p class="easy">쉽게 말하면: 형광펜 두 자루. 노랑은 "무엇에 관한 글", 빨강·초록은 "좋은 일인지 나쁜 일인지".</p>',
             say('asst', 'shock', '글 전체가 좋은 소식인지 나쁜 소식인지는 어떻게 하나로 정해요?') + '<p><b>학교 수학으로 보면:</b> 정수의 덧셈과 부호.</p><div class="eq">방향 점수 = (<b>긍정 단어 수</b>) − (<em>부정 단어 수</em>)</div>'
             '<p><b>숫자로 한 번 해 보기:</b> "반도체 수출 <u>급감</u>… 하반기 <u>회복</u> 기대도 <u>둔화</u>" → 긍정 1(회복) − 부정 2(급감·둔화) = <b>−1</b> → 부정 쪽 글.</p><p class="note">더하고 빼는 방식은 이 페이지가 고른 단순한 예시입니다. 원문은 추출까지 정하고 합치는 법은 정하지 않았습니다.</p>' + say('asst', 'spark', '부호가 마이너스면 어두운 그림을 찾으면 되겠네요!')) +
    pair('국어 시간에 글의 중심 낱말(네모)과 글쓴이의 감정 낱말(동그라미)에 표시하기.', '기사 텍스트에서 키워드(네모)와 긍정·부정 방향성 단어(동그라미)를 뽑는다(도면 2).', '이 특허에서는') +
    talk([('robo', 'calc', '제목을 내가 직접 써 볼래! "조선 수주 사상 최대"!'), ('fly', 'magnify', '좋아, 아래 입력 상자에 써 봐. 어떤 말이 네모가 되고 어떤 말이 동그라미가 되는지.')]) +
    panel('p1', '실험 1 · 형광펜 두 자루로 읽기', '<div class="group" style="flex:1 1 100%"><span class="glabel">기사 제목</span><input id="p1_in" type="text" value="반도체 수출 급감… 하반기 회복 기대도 둔화" style="flex:1;min-width:220px;font:inherit;padding:5px 10px;border:1px solid var(--rule);border-radius:8px" aria-label="기사 제목 입력 상자"></div>' + btn('▶ 읽기', 'primary', 'id="p1_go"') + btn('예시 바꾸기', '', 'id="p1_ex"'), 240, aria='입력한 제목의 단어가 하나씩 나타나며 키워드는 네모, 방향성 단어는 동그라미로 표시된다',
          kpis=[('p1_k1', '키워드', 'a'), ('p1_k2', '긍정 단어', 'g'), ('p1_k3', '부정 단어', 'r'), ('p1_k4', '방향 점수', 'm')]) +
    explain('풀이', '<p>단어가 하나씩 읽히면서 사전에 있는 말에 표시가 붙습니다. 노란 네모는 키워드, 초록 동그라미는 긍정, 빨간 동그라미는 부정입니다.</p><p>방향 점수가 음수면 부정 쪽, 양수면 긍정 쪽 글로 봅니다. 0이면 중립이라 분위기 없는 그림이 어울려요.</p><p>업무에서는: 사전에 없는 말(신조어, 분야 용어)은 놓치므로, 사전을 주기적으로 늘리는 사람이 필요합니다.</p>') +
    lim('"감소세가 멈췄다"처럼 부정 단어가 긍정 뜻으로 쓰이는 문장은 단순 사전으로는 틀립니다. 원문은 자연어 처리 방식을 특정하지 않았고, 실제로는 문맥을 보는 모델이 필요합니다.') +
    code([("[w for w in tokens if w in KEYWORDS]", '키워드 뽑기'), ('sum(+1 if w in POS else -1 if w in NEG else 0 for w in tokens)', '방향 점수')]) + quiz('q1'))

lv2 = step('lv2', '2', '정보 행렬로 후보 고르기', '방법: 키워드·방향성과 이미지 매칭 · 청구항 1 · [0037]~[0038]',
    talk([
        ('doc', 'think', '이제 미리 저장해 둔 이미지들과 맞춰 봅니다. 원문은 키워드·방향성 단어·크기 정보·이미지를 담은 <b>정보 행렬</b>을 만들어 매칭한다고 했어요.'),
        ('robo', 'wow', '행렬! 어려운 말 나왔다! 나 주판으로 할 수 있어!'),
        ('fly', 'arms', '어렵지 않아. 엑셀 표야. 줄은 이미지, 열은 키워드와 방향. 표의 각 자리에 "맞으면 점수"를 적는 거지.'),
        ('asst', 'smile', '표에서 점수가 가장 높은 줄이 추천 후보군요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 이미지가 수천 장이면 사람이 하나씩 비교할 수 없습니다.</p><p><b>해법:</b> 이미지마다 붙여 둔 태그(키워드)와 분위기(긍정·부정)를 표로 만들어, 글에서 뽑은 키워드·방향과 얼마나 맞는지 점수를 매깁니다. 점수 높은 것이 후보입니다.</p><p class="easy">쉽게 말하면: 소개팅 앱처럼 "관심사가 몇 개 겹치나 + 성격 맞나"로 짝을 찾는 것.</p>',
             say('asst', 'shock', '점수는 어떻게 매겨요?') + '<p><b>학교 수학으로 보면:</b> 집합(교집합 원소의 개수)과 일차식.</p><div class="eq">점수 = ( <b>겹치는 키워드 수</b> + 2 × <em>방향 일치</em> − 2 × <i>방향 반대</i> ) × 가중치</div>'
             '<p><b>숫자로 한 번 해 보기:</b> 글 = {반도체, 수출} · 방향 −1. 「내려가는 그래프」 태그 {수출, 실적}·분위기 −1 → 겹침 1 + 방향 일치 2 = <b>3점</b>. 「오르는 그래프」 {수출, 실적}·+1 → 1 − 2 = <b>−1점</b>. 「반도체 칩」 {반도체}·0 → <b>1점</b>. 1등은 내려가는 그래프!</p><p class="note">2점·−2점은 이 페이지의 예시 규칙입니다.</p>' + say('asst', 'spark', '겹치는 개수가 같아도 분위기에서 승부가 갈리네요!')) +
    pair('도서관 사서가 "주제가 맞고, 분위기도 맞는" 책을 골라 주는 것.', '키워드·방향성 단어와 정보 행렬의 데이터가 매칭되는 이미지를 추천 후보로 결정한다(청구항 1, [0038]).', '이 특허에서는') +
    panel('p2', '실험 2 · 정보 행렬 점수판 (실험 1의 제목을 그대로 씁니다)', btn('▶ 점수 매기기', 'primary', 'id="p2_go"') + '<span class="note">실험 1에서 제목을 바꾸고 다시 눌러 보세요.</span>', 380, aria='이미지 12개가 줄, 키워드와 방향이 열인 표에 점수가 채워지고 상위 후보가 빛난다',
          kpis=[('p2_k1', '1등 후보', 'g'), ('p2_k2', '1등 점수', 'a'), ('p2_k3', '방향이 반대라 깎인 그림', 'r'), ('p2_k4', '후보로 뽑힌 수(점수 ≥ 2)', 'm')]) +
    explain('풀이', '<p>왼쪽은 그림 목록(모두 코드로 그린 가상 그림), 가운데는 겹친 키워드, 오른쪽은 방향 점수와 합계입니다. 초록 테두리가 추천 후보입니다.</p><p>"수출 급감"이면 내려가는 그래프가, "수출 급증"이면 오르는 그래프가 1등이 됩니다. 키워드는 같은데 방향 한 단어로 결과가 뒤집혀요.</p><p>업무에서는: 그림을 올릴 때 태그와 분위기를 함께 붙여 두는 습관이 추천 품질을 좌우합니다.</p>') +
    lim('후보 중에는 광고가 섞였거나 아무에게나 보여 주면 안 되는 그림도 있을 수 있습니다. 점수와 별개로 거르는 단계가 필요합니다.') +
    code([('len(set(kw) & set(img.tags))', '겹치는 키워드 수(교집합)'), ('score = (overlap + 2*agree - 2*oppose) * w', '예시 점수')]) + quiz('q2'))

lv3 = step('lv3', '3', '거르고, 크기 맞추기', '방법: 유해 이미지 분류 + 크기 조정 · 청구항 2·3 · 도면 3·4',
    talk([
        ('doc', 'think', '후보가 정해졌어도 바로 내보내지 않습니다. 청구항 2·3: 유해 이미지를 기계학습 모델로 걸러 내고, 정해 둔 크기로 맞춥니다.'),
        ('robo', 'happy', '점수 1등이면 무조건 통과 아니야?'),
        ('fly', 'point', '점수는 "어울림"이고 유해성은 다른 질문이야. 원문은 간접 광고(PPL), 성인 이미지, 연령 제한 이미지를 예로 들어([0041]).'),
        ('sia', 'think', '유해한지는 어떻게 알아요? 사람이 다 봐요?'),
        ('doc', 'judge', '유해 이미지를 입력으로, 유해 예측값을 정답으로 미리 학습시킨 모델이 0~1 사이 점수를 냅니다. 기준선을 넘으면 뺍니다.'),
    ]) +
    why_math('<p><b>문제 상황:</b> 잘 어울려도 광고가 숨어 있거나 연령 제한이 필요한 그림은 기사에 쓸 수 없습니다.</p><p><b>해법 ①:</b> 미리 학습한 분류 모델로 유해 여부를 판단해 거릅니다(청구항 3). <b>해법 ②:</b> 남은 후보를 기사 틀에 맞는 크기로 조정해 출력합니다(청구항 2, 도면 4).</p><p class="easy">쉽게 말하면: 맛있는 메뉴 1등이어도 알레르기 재료가 있으면 빼고, 남은 음식은 도시락 크기에 맞게 담기.</p>',
             say('asst', 'shock', '크기를 맞출 때 그림이 찌그러지지 않아요?') + '<p><b>학교 수학으로 보면:</b> 비와 비율(닮음).</p><div class="eq">세로를 맞춘 뒤 가로 = <b>원래 가로</b> × ( <em>목표 세로</em> ÷ <i>원래 세로</i> )</div>'
             '<p><b>숫자로 한 번 해 보기:</b> 원본 1200×1200 그림을 640×360(16:9) 틀에 넣으려면 세로 360에 맞춰 1200 × (360 ÷ 1200) = 360 → 360×360이 되어 가로가 모자랍니다. 그래서 가로 640에 맞추고(640×640) 위아래를 140씩 잘라 640×360을 만듭니다.</p>' + say('asst', 'spark', '비율을 지키고 넘치는 쪽을 자르면 찌그러지지 않는군요!')) +
    pair('학교 게시판에 붙일 사진은 선생님이 먼저 확인하고, 게시판 크기에 맞게 잘라 붙인다.', '기계학습 모델로 유해 여부를 판단해 거르고, 남은 후보를 기 설정된 크기로 조정해 추천 이미지로 출력한다(청구항 2·3).', '이 특허에서는') +
    panel('p3', '실험 3 · 유해 필터와 크기 맞춤', rng_in('p3_th', '유해 기준선', 0.1, 0.9, 0.5, 0.05) + '<div class="group"><span class="glabel">목표 틀</span>' + btn('16:9', 'tog', 'data-r="0" aria-pressed="true"') + btn('1:1', 'tog', 'data-r="1" aria-pressed="false"') + btn('4:5', 'tog', 'data-r="2" aria-pressed="false"') + '</div>' + btn('▶ 후보 통과시키기', 'primary', 'id="p3_go"'), 300, aria='후보 그림들이 유해 점수 막대를 지나고, 통과한 그림은 목표 틀 크기로 잘린다',
          kpis=[('p3_k1', '들어온 후보', 'a'), ('p3_k2', '걸러진 그림', 'r'), ('p3_k3', '추천으로 나간 그림', 'g'), ('p3_k4', '목표 틀', 'm')]) +
    explain('풀이', '<p>후보마다 분류 모델이 낸 유해 점수(0~1)가 막대로 나옵니다. 기준선을 넘은 그림(가상의 광고판·연령 제한 표지)은 빠집니다.</p><p>통과한 그림은 점선 틀(목표 비율)에 맞춰 확대·축소된 뒤 넘치는 부분이 잘립니다.</p><p>업무에서는: 기준선을 너무 낮추면 멀쩡한 그림도 빠지고, 높이면 광고가 섞입니다. 매체의 성격에 맞게 정해요.</p>') +
    aicheck(say('robo', 'happy', '분류 모델이 유해 점수 0.49래! 기준선 0.5보다 낮으니 완전히 안전한 그림이야!') + '<p><b>확인 질문:</b> 0.49와 0.51은 거의 같은 점수입니다. 기준선 근처의 그림은 사람이 한 번 더 보는 "검토 구간"을 두는 것이 안전합니다. 또 모델이 학습한 적 없는 종류의 유해 그림은 낮은 점수가 나올 수 있어요.</p>') +
    lim('분류 모델도 틀립니다. 특히 새 유형의 광고나 문화마다 다른 기준은 학습 데이터에 없으면 놓칩니다.') +
    code([('p = clf.predict_proba(img)[1]', '유해 예측값 0~1'), ('ImageOps.fit(img, (640, 360))', '비율 지키며 잘라 맞추기')]) + quiz('q3'))

lv4 = step('lv4', '4', '선택을 배우기 — 고른 그림의 가중치 올리기', '방법: 사용자 피드백 · 청구항 4 · [0047]~[0051], [0063]',
    talk([
        ('doc', 'think', '추천 그림이 여러 장 나오면 사람이 하나를 고릅니다. 이 특허는 그 선택을 그냥 버리지 않아요.'),
        ('robo', 'wow', '사람이 고른 건 사람 마음이지, 기계가 알 바 아니지!'),
        ('fly', 'point', '청구항 4를 봐. 사용자가 고른 최종 이미지의 <b>가중치를 다른 이미지보다 높게</b> 설정해. 그러면 비슷한 기사가 다시 오면 그 그림이 앞에 나와([0063]).'),
        ('moa', 'cheer', '쓸수록 내 취향을 아는 추천이 되는 거네요!'),
    ]) +
    why_math('<p><b>문제 상황:</b> 처음 만든 태그와 점수 규칙은 편집자의 실제 취향과 다를 수 있습니다.</p><p><b>해법:</b> 사용자가 고른 최종 이미지를 확인하고, 정보 행렬에서 그 이미지의 가중치를 높여 행렬을 업데이트합니다(청구항 4, [0049]).</p><p class="easy">쉽게 말하면: 단골손님이 매번 고르는 메뉴를 메뉴판 맨 위로 올리는 식당.</p>',
             say('asst', 'shock', '가중치를 얼마나 올려요? 끝없이 오르면요?') + '<p><b>학교 수학으로 보면:</b> 비율과 곱셈(등비적 변화).</p><div class="eq">새 가중치 = <b>지금 가중치</b> × 1.2 &nbsp;(최대 3)</div>'
             '<p><b>숫자로 한 번 해 보기:</b> 「반도체 칩」 가중치 1, 점수 1점. 편집자가 두 번 고르면 1 × 1.2 × 1.2 = <b>1.44</b> → 점수 1 × 1.44 = 1.44. 다섯 번이면 1.2⁵ ≈ <b>2.49</b>. 최대 3으로 막아 두면 한 그림이 영원히 독점하지 않습니다.</p><p class="note">1.2배와 최대 3은 이 페이지의 예시입니다. 원문은 "다른 이미지보다 높게" 설정한다고까지 적었습니다.</p>' + say('asst', 'spark', '최댓값을 두는 게 독점을 막는 안전장치군요!')) +
    pair('친구가 매번 고르는 노래가 재생 목록 위로 올라오는 음악 앱.', '사용자가 고른 최종 이미지의 가중치를 높게 설정해, 다음에 비슷한 텍스트가 오면 그 이미지가 추천될 가능성을 높인다(청구항 4, [0063]).', '이 특허에서는') +
    talk([('robo', 'calc', '그럼 나는 내려가는 그래프 말고 반도체 칩만 계속 누를 거야!'), ('fly', 'magnify', '해 봐. 대신 "수출 급감" 기사에 반도체 칩이 1등으로 올라오는 순간을 잘 봐. 그게 좋은 일인지도 생각해 보고.')]) +
    panel('p4', '실험 4 · 편집자의 선택이 추천을 바꾼다', btn('▶ 새 기사 들어오기 (실험 1의 제목)', 'primary', 'id="p4_go"') + btn('가중치 처음으로', '', 'id="p4_reset"') + '<span class="note">아래 추천 그림을 눌러 "선택"하세요.</span>', 300, aria='추천 그림 세 장이 나오고, 하나를 누르면 그 그림의 가중치 막대가 자라며 순위가 바뀐다',
          kpis=[('p4_k1', '지금 1등', 'g'), ('p4_k2', '선택 횟수', 'a'), ('p4_k3', '가장 큰 가중치', 'm'), ('p4_k4', '방향이 반대인데 올라온 그림', 'r')]) +
    explain('풀이', '<p>위쪽 세 장이 지금의 추천(점수 × 가중치 상위 3)입니다. 하나를 누르면 그 그림의 가중치가 1.2배가 되고, 아래 가중치 막대가 자랍니다.</p><p>같은 그림을 여러 번 고르면 키워드 하나만 겹쳐도 1등이 됩니다. 편집자 취향을 배우는 것은 좋지만, 분위기가 반대인 그림이 올라오지 않게 방향 점수는 지켜야 해요.</p><p>업무에서는: 피드백 학습에는 "상한"과 "되돌리기"가 함께 있어야 합니다.</p>') +
    lim('한 사람의 선택만 반영하면 그 사람의 습관이 굳어집니다. 여러 편집자의 선택을 모으거나, 오래된 선택은 가중치를 서서히 낮추는 방법이 보완이 됩니다.') +
    code([('w[img] = min(3, w[img] * 1.2)', '선택한 그림의 가중치 올리기'), ('rank = sorted(imgs, key=lambda i: score(i) * w[i])', '가중치를 곱해 다시 줄 세우기')]) + quiz('q4'))

claims = sec('claims', '§', '청구항 지도 — 이 특허가 지키는 것', '등록 공보 기준: 청구항 1~4·6~8 유지, 5 삭제', talk([
    ('sia', 'think', '청구항 6·7·8은 내용이 같아 보여요.'),
    ('doc', 'board', '같은 생각을 장치(6), 기록매체(7), 컴퓨터 프로그램(8)이라는 서로 다른 모양으로 청구한 거예요. 그리고 심사 중 5번(자연어 처리)이 삭제되고, 그 내용이 청구항 1 안으로 들어갔습니다.'),
]) + claimmap([
    ('청구항 1', '제목·부제목·본문으로 된 기사 텍스트에 <b>자연어 처리</b>를 적용해 <b>키워드</b>와 <b>긍정 또는 부정 방향성 단어</b>를 추출', '#lv1', '단계 1'),
    ('청구항 1', '추출 결과로 <b>정보 행렬</b>을 만들어 저장된 이미지 중 <b>추천 후보</b>를 결정', '#lv2', '단계 2'),
    ('청구항 2', '후보를 <b>필터링</b>하고, <b>기 설정된 크기로 조정</b>해 추천 이미지로 출력', '#lv3', '단계 3'),
    ('청구항 3', '유해 이미지로 <b>미리 학습한 기계학습 모델</b>로 유해 여부 판단', '#lv3', '단계 3'),
    ('청구항 4', '사용자가 고른 <b>최종 이미지의 가중치</b>를 다른 이미지보다 높게 설정', '#lv4', '단계 4'),
    ('청구항 6·7·8', '같은 방법을 수행하는 <b>장치</b> · <b>기록매체</b> · <b>컴퓨터 프로그램</b>', '#big', '큰 그림'),
]) + talk([('robo', 'happy', '사진 추천은 다른 데도 많잖아!'), ('fly', 'point', '그래서 청구항 1에 "긍정 또는 부정과 관련된 방향성 단어"와 "정보 행렬"이 들어가 있는 게 중요해. 주제만 맞추는 방식과 갈라지는 지점이야.'), ('doc', 'think', '여기서는 단순하게 봤어요. 권리 범위 해석은 등록 공보와 전문가 의견을 따르세요.')]))

duel = sec('duel', 'VS', '대결 — 키워드만 vs 키워드 + 방향성', '질문: 시험 기사 제목 8개에 어울리는 그림 1등을 누가 더 많이 맞힐까?', duel_html(
    '"키워드만 많이 겹치면 1등! 분위기는 덤이야!"', '"방향성 단어까지 봐야 분위기가 맞아."',
    '▶ 제목 8개로 대결', '시험 제목과 "어울리는 정답 그림"은 사람이 미리 정해 둔 가상 예시입니다. 같은 점수면 목록 앞쪽 그림을 고릅니다.',
    '<div class="tw"><table class="tb" id="duel_tb"><tr><th>가상 기사 제목</th><th>정답 그림</th><th>주판봇 1등</th><th>초파리 1등</th></tr></table></div>'))

outro = sec('outro', '끝', '정리 — 오늘의 만담 한 줄', '읽기 → 맞추기 → 거르기 → 배우기', '''<table class="tb"><tr><th>단계</th><th>한 줄</th><th>업무에서는</th></tr>
<tr><td>1 읽기</td><td>키워드(무엇)와 방향성 단어(분위기)를 함께</td><td>태그 사전과 감정 사전 관리</td></tr>
<tr><td>2 맞추기</td><td>정보 행렬에서 겹침 + 분위기 일치로 점수</td><td>그림 올릴 때 태그·분위기 함께 붙이기</td></tr>
<tr><td>3 거르기</td><td>어울려도 해로우면 빼고, 크기는 비율 지켜 맞추기</td><td>검토 구간이 있는 자동 필터</td></tr>
<tr><td>4 배우기</td><td>고른 그림의 가중치를 올리되 상한을 둔다</td><td>피드백 학습의 상한·되돌리기</td></tr></table>''' + stage('st_out', 280))

body = hero + cast_section() + why + big + lv1 + lv2 + lv3 + lv4 + claims + duel + outro

js = r'''
Stage('st_hero',[
 {w:'doc',m:'front',t:'마지막 무대! 2021년 출원, 2024년 등록된 「이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램」입니다. 큰 박수!',c:'cheer'},
 {w:'robo',m:'wow',t:'사진 고르기? 쉽지! 반도체 기사엔 반도체 사진, 수출 기사엔 쭉쭉 오르는 그래프!',r:'cheer'},
 {w:'fly',m:'point',t:'잠깐! 제목이 "수출 급감"이면? 오르는 그래프를 붙이면 독자가 거꾸로 읽어.',r:'sad',f:'point_left'},
 {w:'robo',m:'sigh',t:'헉… 주제는 맞았는데 분위기가 정반대였구나.',r:'sad'},
 {w:'fly',m:'arms',t:'그래서 이 특허는 키워드와 함께 "긍정 또는 부정 방향성 단어"를 뽑아.'},
 {w:'asst',m:'shock',t:'증가, 감소 같은 말이요?'},
 {w:'doc',m:'think',t:'맞아요. 그다음 정보 행렬로 그림과 맞추고, 해로운 그림은 거르고, 크기를 맞춰 추천합니다.'},
 {w:'moa',m:'think',t:'제가 고른 그림은 기억해 줘요?'},
 {w:'robo',m:'happy',t:'기억하지! 고른 그림은 가중치가 올라가서 다음에 더 앞에 나와!',r:'cheer',c:'cheer'},
 {w:'sia',m:'think',t:'그럼 한 그림만 계속 나오면 어떡해요?',f:'point_right'},
 {w:'x1',m:'hint',t:'(방청석에서) 저도 그게 궁금했어요!'},
 {w:'doc',m:'judge',t:'단계 4에서 직접 눌러 보며 확인합시다. 출발!',c:'cheer'}
]);
Stage('st_out',[
 {w:'doc',m:'judge',t:'오늘의 판정: 주제가 맞아도 분위기가 틀리면 틀린 그림이다!',c:'cheer'},
 {w:'robo',m:'sigh',t:'다음부턴 "급감"을 보면 오르는 그래프를 내려놓을게…',r:'sad',f:'point_left'},
 {w:'fly',m:'arms',t:'그리고 고른 그림을 배우되, 상한을 두는 것도 잊지 말고.',r:'sad'},
 {w:'asst',m:'report',t:'오늘 배운 수학: 부호 있는 덧셈, 교집합, 비율 맞추기, 1.2의 거듭제곱!'},
 {w:'moa',m:'cheer',t:'특허 연구실 다섯 무대 끝! 목차에서 다른 무대도 다시 볼 수 있어요!',r:'cheer',c:'cheer'}
]);
Pipe('pipe_cv',{seed:6,rate:4,speed:.6,nodes:[
 {id:'s1',label:'기사 제목',x:.07,y:.2,src:1,col:'#1e55c8',w:.1},{id:'s2',label:'부제목',x:.07,y:.5,src:1,col:'#1e55c8',w:.1},{id:'s3',label:'본문',x:.07,y:.8,src:1,col:'#1e55c8',w:.1},
 {id:'a',label:'추출 S10',sub:'키워드·방향성',x:.24,y:.5,col:'#9b3fb5',go:'#lv1',w:.13},
 {id:'b',label:'후보 결정 S20',sub:'정보 행렬',x:.42,y:.5,col:'#a35c00',go:'#lv2',w:.14},
 {id:'c',label:'유해 필터',sub:'기계학습 모델',x:.59,y:.5,col:'#c9302c',filter:.8,go:'#lv3',w:.13},
 {id:'d',label:'크기 조정·출력',x:.76,y:.5,col:'#13733a',go:'#lv3',w:.14},
 {id:'e',label:'사용자 선택',sub:'가중치 ↑',x:.93,y:.5,col:'#13733a',go:'#lv4',w:.12}],
 edges:[['s1','a'],['s2','a'],['s3','a'],['a','b'],['b','c'],['c','d'],['d','e'],['e','b']],caption:'원문 도면 1·5 · RPA 기반 자동화'});
$$('.flow .s').forEach(function(s){s.onclick=function(){location.hash=s.dataset.go}});
/* 사전과 그림 목록 */
var KW=['반도체','수출','자동차','조선','주택','날씨','금리','실적','공장','배터리','수주'],POS=['증가','급증','호조','상승','회복','최대','흑자','개선'],NEG=['감소','급감','부진','하락','적자','위기','둔화','악화'];
var IMG=[{n:'오르는 그래프',t:['수출','실적','금리'],p:1,h:.05},{n:'내려가는 그래프',t:['수출','실적','금리'],p:-1,h:.04},{n:'컨테이너선',t:['수출','조선','수주'],p:0,h:.06},{n:'반도체 칩',t:['반도체'],p:0,h:.03},{n:'자동차',t:['자동차','수출'],p:0,h:.1},{n:'공장 굴뚝',t:['공장','실적'],p:0,h:.05},
 {n:'햇살',t:['날씨'],p:1,h:.02},{n:'먹구름',t:['날씨'],p:-1,h:.02},{n:'집',t:['주택','금리'],p:0,h:.04},{n:'배터리',t:['배터리'],p:0,h:.05},{n:'광고판(가상 PPL)',t:['자동차','배터리','반도체'],p:1,h:.86},{n:'연령 제한 표지',t:['날씨','주택'],p:0,h:.93}];
function parse(s){var tk=s.replace(/[…·,.!?"'“”]/g,' ').split(/\s+/).filter(Boolean),out=[];tk.forEach(function(w){var k=KW.filter(function(q){return w.indexOf(q)===0})[0],p=POS.filter(function(q){return w.indexOf(q)===0})[0],n=NEG.filter(function(q){return w.indexOf(q)===0})[0];out.push({w:w,k:k?1:0,d:p?1:n?-1:0,root:k||p||n||w})});return out}
function feat(s){var P=parse(s),kw=P.filter(function(o){return o.k}).map(function(o){return o.root}),pos=P.filter(function(o){return o.d>0}).length,neg=P.filter(function(o){return o.d<0}).length;return {P:P,kw:kw,pos:pos,neg:neg,dir:pos-neg}}
var WT=IMG.map(function(){return 1});
function score(i,F,useDir){var g=IMG[i],ov=g.t.filter(function(t){return F.kw.indexOf(t)>=0}).length,sd=F.dir>0?1:F.dir<0?-1:0,ag=useDir===false?0:(sd&&g.p===sd?1:0),op=useDir===false?0:(sd&&g.p===-sd?1:0);return {ov:ov,ag:ag,op:op,s:(ov+2*ag-2*op)}}
/* 코드로 그린 작은 그림 */
function icon(x,i,X,Y,s){var u=s/16;function b(cx,cy,w,h,c){x.fillStyle=c;x.fillRect(X+cx*u,Y+cy*u,w*u,h*u)}b(0,0,16,16,'#f6f8fa');
 if(i===0){b(2,13,12,1,'#5b6874');[[3,10],[5,9],[7,10],[9,7],[11,5],[13,3]].forEach(function(p){b(p[0],p[1],2,2,'#13733a')});b(12,2,3,1,'#13733a');b(14,2,1,3,'#13733a')}
 else if(i===1){b(2,13,12,1,'#5b6874');[[3,3],[5,5],[7,4],[9,7],[11,9],[13,11]].forEach(function(p){b(p[0],p[1],2,2,'#c9302c')});b(12,13,3,1,'#c9302c');b(14,11,1,3,'#c9302c')}
 else if(i===2){b(1,11,14,3,'#1e55c8');b(3,7,3,4,'#c9302c');b(6,7,3,4,'#e3c341');b(9,7,3,4,'#13733a');b(0,14,16,2,'#82b8ff')}
 else if(i===3){b(4,4,8,8,'#16212b');for(var k=0;k<4;k++){b(2,5+k*2,2,1,'#a35c00');b(12,5+k*2,2,1,'#a35c00');b(5+k*2,2,1,2,'#a35c00');b(5+k*2,12,1,2,'#a35c00')}b(6,6,4,4,'#5b6874')}
 else if(i===4){b(2,8,12,4,'#c9302c');b(4,5,7,3,'#c9302c');b(5,6,2,2,'#82b8ff');b(8,6,2,2,'#82b8ff');b(3,12,3,2,'#16212b');b(10,12,3,2,'#16212b')}
 else if(i===5){b(2,8,12,6,'#5b6874');b(3,4,2,4,'#5b6874');b(8,6,2,2,'#5b6874');b(3,1,3,2,'#b7c0ca');b(5,0,3,2,'#d5dbe2');b(4,10,2,2,'#e3c341');b(9,10,2,2,'#e3c341')}
 else if(i===6){b(5,5,6,6,'#f1c232');[[7,1],[7,13],[1,7],[13,7],[3,3],[11,3],[3,11],[11,11]].forEach(function(p){b(p[0],p[1],2,2,'#f1c232')})}
 else if(i===7){b(2,5,12,5,'#5b6874');b(4,3,6,3,'#5b6874');[[4,11],[7,12],[10,11]].forEach(function(p){b(p[0],p[1],1,3,'#1e55c8')})}
 else if(i===8){b(3,8,10,6,'#a35c00');b(2,7,12,1,'#c9302c');b(4,6,8,1,'#c9302c');b(6,5,4,1,'#c9302c');b(7,10,2,4,'#16212b')}
 else if(i===9){b(4,3,8,11,'#13733a');b(6,2,4,1,'#5b6874');b(5,9,6,4,'#5ee39c');b(7,5,2,3,'#fff')}
 else if(i===10){b(1,2,14,9,'#9b3fb5');b(3,4,10,5,'#f6ecfa');b(7,11,2,4,'#5b6874');b(5,5,6,1,'#9b3fb5');b(5,7,4,1,'#9b3fb5')}
 else {b(3,3,10,10,'#c9302c');b(4,4,8,8,'#fff');b(6,6,1,4,'#c9302c');b(8,6,2,1,'#c9302c');b(8,8,2,1,'#c9302c');b(9,7,1,1,'#c9302c');b(9,9,1,1,'#c9302c')}}
/* 실험 1 */
(function(){var cv=$('#p1_cv'),F=feat($('#p1_in').value),t=99,ex=['반도체 수출 급감… 하반기 회복 기대도 둔화','조선 수주 사상 최대… 실적 개선 기대','금리 상승에 주택 거래 감소','자동차 수출 증가 흑자 전환','날씨 호조에 배터리 공장 가동 회복'],ei=0;
function go(){F=feat($('#p1_in').value);t=0;$('#p1_k1').textContent=F.kw.length?F.kw.join('·'):'없음';$('#p1_k2').textContent=F.pos+'개';$('#p1_k3').textContent=F.neg+'개';$('#p1_k4').textContent=(F.dir>0?'+':'')+F.dir;
 $('#p1_say').innerHTML='방향 점수 = '+F.pos+' − '+F.neg+' = <b>'+F.dir+'</b> → '+(F.dir>0?'<b>긍정 쪽</b> 글':F.dir<0?'<b>부정 쪽</b> 글':'<b>중립</b>')+'. 키워드: '+(F.kw.join(', ')||'사전에 있는 키워드 없음')}
$('#p1_go').onclick=go;$('#p1_ex').onclick=function(){ei=(ei+1)%ex.length;$('#p1_in').value=ex[ei];go()};$('#p1_in').addEventListener('keydown',function(e){if(e.key==='Enter')go()});go();t=RM?99:0;
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 사전 · 예시');t+=dt*2.5;var X=24,Y=80;x.font='700 22px "IBM Plex Sans KR","Malgun Gothic",sans-serif';
 F.P.forEach(function(o,i){var w=x.measureText(o.w).width;if(X+w>W-20){X=24;Y+=64}var on=t>i*0.6;T(x,o.w,X,Y,{s:22,b:1,c:on?C.text:'#c4ccd6'});if(on&&o.k){x.strokeStyle=C.amber;x.lineWidth=3;x.strokeRect(X-5,Y-19,w+10,38)}if(on&&o.d){x.strokeStyle=o.d>0?C.gfp:C.eye;x.lineWidth=3;x.beginPath();x.ellipse(X+w/2,Y,w/2+12,24,0,0,7);x.stroke()}X+=w+28});
 x.strokeStyle=C.amber;x.lineWidth=2;x.strokeRect(24,H-34,22,16);T(x,'키워드(네모)',54,H-26,{s:12});x.strokeStyle=C.gfp;x.beginPath();x.ellipse(170,H-26,12,8,0,0,7);x.stroke();T(x,'긍정',188,H-26,{s:12});x.strokeStyle=C.eye;x.beginPath();x.ellipse(250,H-26,12,8,0,0,7);x.stroke();T(x,'부정',268,H-26,{s:12});
});})();
/* 실험 2 */
(function(){var cv=$('#p2_cv'),F,rows=[],t=99;
function go(){F=feat($('#p1_in').value);rows=IMG.map(function(g,i){var r=score(i,F);r.i=i;return r});var o=rows.slice().sort(function(a,b){return b.s-a.s});t=0;
 $('#p2_k1').textContent=IMG[o[0].i].n;$('#p2_k2').textContent=o[0].s+'점';$('#p2_k3').textContent=rows.filter(function(r){return r.op}).map(function(r){return IMG[r.i].n}).join(', ')||'없음';$('#p2_k4').textContent=rows.filter(function(r){return r.s>=2}).length+'장';
 $('#p2_say').innerHTML='제목 「'+$('#p1_in').value+'」 → 1등 <b>'+IMG[o[0].i].n+'</b>('+o[0].s+'점), 2등 '+IMG[o[1].i].n+'('+o[1].s+'점).'}
$('#p2_go').onclick=go;go();t=RM?99:0;
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 그림 12장 · 점수 규칙은 예시');t+=dt*4;var rh=(H-40)/12;
 T(x,'그림',20,16,{b:1,s:12,c:C.muted});T(x,'겹친 키워드',W*0.38,16,{b:1,s:12,c:C.muted});T(x,'방향',W*0.66,16,{b:1,s:12,c:C.muted});T(x,'점수',W*0.8,16,{b:1,s:12,c:C.muted});
 var mx=Math.max.apply(0,rows.map(function(r){return r.s}));
 rows.forEach(function(r,k){var Y=28+k*rh,g=IMG[r.i],on=t>k*0.35;icon(x,r.i,20,Y+2,rh-4);T(x,g.n,24+rh,Y+rh/2,{s:12,b:1,c:on?C.text:'#c4ccd6'});if(!on)return;
  var X=W*0.38;g.t.forEach(function(tg){var hit=F.kw.indexOf(tg)>=0;rr(x,X,Y+4,x.measureText(tg).width+16,rh-8,6,hit?'#fdf3e1':'#fff',hit?C.amber:C.rule);T(x,tg,X+8,Y+rh/2,{s:11,c:hit?C.amber:C.muted,b:hit});X+=x.measureText(tg).width+22});
  T(x,r.ag?'일치 +2':r.op?'반대 −2':'–',W*0.66,Y+rh/2,{s:12,b:1,c:r.ag?C.gfp:r.op?C.eye:C.muted});
  var bw=Math.max(0,r.s)*W*0.035;x.fillStyle=r.s===mx&&mx>0?C.gfp:r.s>=2?'#82c8a0':r.s<0?C.eye:'#c4ccd6';x.fillRect(W*0.8,Y+6,r.s<0?-r.s*W*0.035:bw,rh-12);T(x,r.s+'',W*0.8+Math.abs(r.s)*W*0.035+6,Y+rh/2,{s:12,b:1});
  if(r.s>=2){x.strokeStyle=C.gfp;x.lineWidth=2;x.strokeRect(18,Y+1,W*0.97-18,rh-2)}});
});})();
/* 실험 3 */
(function(){var cv=$('#p3_cv'),ratio=0,t=99,RT=[[16,9],[1,1],[4,5]],cand=[1,3,2,10,0,11];
$$('#p3 [data-r]').forEach(function(b){b.onclick=function(){ratio=+b.dataset.r;$$('#p3 [data-r]').forEach(function(q){q.setAttribute('aria-pressed',q===b)});upd()}});
function upd(){var th=+$('#p3_th').value;$('#p3_th_v').textContent=th.toFixed(2);var bad=cand.filter(function(i){return IMG[i].h>=th});$('#p3_k1').textContent=cand.length+'장';$('#p3_k2').textContent=bad.length+'장';$('#p3_k3').textContent=(cand.length-bad.length)+'장';$('#p3_k4').textContent=RT[ratio].join(':');
 $('#p3_say').innerHTML='기준선 '+th.toFixed(2)+': '+(bad.length?bad.map(function(i){return IMG[i].n+'('+IMG[i].h.toFixed(2)+')'}).join(', ')+' 걸러짐.':'아무것도 걸러지지 않았어요.')+(th<0.1+.01?' 기준선이 너무 낮아 멀쩡한 그림도 빠집니다.':'')}
$('#p3_th').oninput=upd;$('#p3_go').onclick=function(){t=0};upd();t=RM?99:0;
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H,th=+$('#p3_th').value;grid(x,W,H);stamp(x,W,'유해 점수는 가상 예시');t+=dt*1.2;var gx=W*0.42;
 x.strokeStyle=C.eye;x.lineWidth=3;x.beginPath();x.moveTo(gx,30);x.lineTo(gx,H-20);x.stroke();T(x,'유해 필터',gx,18,{a:'center',b:1,s:12,c:C.eye});
 cand.forEach(function(i,k){var p=clamp(t-k*0.5,0,2),bad=IMG[i].h>=th,s=46,Y=30+k*((H-60)/6);var X=p<1?lerp(20,gx-120,p):bad?gx-120:lerp(gx-120,gx+20,Math.min(1,p-1));
  if(p<=0||(!bad&&p>=1.95))return;if(bad&&p>=1){x.globalAlpha=.35}else if(p>1){x.globalAlpha=Math.max(0,1.9-p)}icon(x,i,X,Y,s*.8);x.globalAlpha=1;T(x,IMG[i].n,X+s*.8+6,Y+10,{s:11,b:1,c:bad&&p>=1?C.muted:C.text});
  var bw=60*IMG[i].h;x.fillStyle=bad?C.eye:C.gfp;x.fillRect(X+s*.8+6,Y+20,bw,7);x.strokeStyle=C.rule;x.strokeRect(X+s*.8+6,Y+20,60,7);x.fillStyle=C.text;x.fillRect(X+s*.8+6+60*th-1,Y+17,2,13);if(bad&&p>=1)T(x,'✗ 제외',X+s*.8+72,Y+24,{s:11,b:1,c:C.eye})});
 var ok=cand.filter(function(i){return IMG[i].h<th}),r=RT[ratio],fw=Math.min(150,W*0.14),fh=fw*r[1]/r[0];if(fh>110){fh=110;fw=fh*r[0]/r[1]}
 ok.forEach(function(i,k){var p=clamp(t-3.2-k*0.4,0,1);if(p<=0)return;var cx=gx+90+(k%2)*(fw+40),cy=50+Math.floor(k/2)*(fh+34),big=Math.max(fw,fh),s=lerp(big*1.3,big,p);x.save();x.beginPath();x.rect(cx,cy,fw,fh);x.clip();icon(x,i,cx+fw/2-s/2,cy+fh/2-s/2,s);x.restore();x.strokeStyle=C.gfp;x.setLineDash([4,3]);x.lineWidth=2;x.strokeRect(cx,cy,fw,fh);x.setLineDash([]);T(x,IMG[i].n+' '+r.join(':'),cx,cy+fh+12,{s:11,c:C.gfp,b:1})});
});})();
/* 실험 4 */
(function(){var cv=$('#p4_cv'),F=feat($('#p1_in').value),top=[],picks=0,hot=[];
function rank(){return IMG.map(function(g,i){return {i:i,s:score(i,F).s*WT[i],raw:score(i,F)}}).filter(function(o){return IMG[o.i].h<0.5}).sort(function(a,b){return b.s-a.s})}
function upd(){top=rank().slice(0,3);var mw=Math.max.apply(0,WT),wi=WT.indexOf(mw);$('#p4_k1').textContent=IMG[top[0].i].n;$('#p4_k2').textContent=picks+'번';$('#p4_k3').textContent=IMG[wi].n+' '+mw.toFixed(2);$('#p4_k4').textContent=top.filter(function(o){return o.raw.op}).length?'있음 ⚠':'없음'}
$('#p4_go').onclick=function(){F=feat($('#p1_in').value);upd();$('#p4_say').innerHTML='새 기사 「'+$('#p1_in').value+'」의 추천 1~3등입니다. 그림을 눌러 골라 보세요.'};
$('#p4_reset').onclick=function(){WT=IMG.map(function(){return 1});picks=0;upd();$('#p4_say').textContent='가중치를 모두 1로 되돌렸어요.'};
cv.addEventListener('click',function(e){var b=cv.getBoundingClientRect(),mx=e.clientX-b.left,my=e.clientY-b.top,cw=b.width/3;if(my>140)return;var k=Math.floor(mx/cw);if(!top[k])return;var i=top[k].i,old=WT[i];WT[i]=Math.min(3,WT[i]*1.2);picks++;hot.push({i:i,t:0});var before=top.map(function(o){return o.i});upd();
 $('#p4_say').innerHTML='「'+IMG[i].n+'」 선택! 가중치 '+old.toFixed(2)+' × 1.2 = <b>'+WT[i].toFixed(2)+'</b>'+(WT[i]>=3?' (상한 3 도달)':'')+'. '+(top[0].i!==before[0]?'<b>1등이 바뀌었어요.</b>':'')});
upd();$('#p4_say').textContent='위 추천 그림 중 하나를 눌러 고르세요. 같은 그림을 여러 번 고르면 어떻게 될까요?';
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;grid(x,W,H);stamp(x,W,'가상 그림 · 1.2배·상한 3은 예시');var cw=W/3;
 top.forEach(function(o,k){var X=k*cw+cw/2-50;rr(x,X-8,14,116,122,10,'#fff',k===0?C.gfp:C.rule,k===0?3:1);icon(x,o.i,X+6,20,88);T(x,(k+1)+'등 '+IMG[o.i].n,X+50,124,{a:'center',s:12,b:1});if(o.raw.op)T(x,'⚠ 분위기 반대',X+50,8,{a:'center',s:11,b:1,c:C.eye})});
 var bw=(W-40)/12;IMG.forEach(function(g,i){if(g.h>=.5)return;var X=20+i*bw,h=(H-190)*(WT[i]-1)/2+6;x.fillStyle=WT[i]>1?C.amber:'#d5dbe2';x.fillRect(X+bw*.2,H-26-h,bw*.6,h);T(x,WT[i].toFixed(2),X+bw/2,H-34-h,{a:'center',s:10});icon(x,i,X+bw/2-9,H-22,18)});
 T(x,'그림별 가중치 (1 → 최대 3)',20,152,{s:12,b:1,c:C.amber});
 hot.forEach(function(h){h.t+=dt;var X=20+h.i*bw+bw/2;x.globalAlpha=Math.max(0,1-h.t);T(x,'×1.2',X,H-60-h.t*40,{a:'center',b:1,s:14,c:C.amber});x.globalAlpha=1});hot=hot.filter(function(h){return h.t<1});
});})();
/* 대결 */
(function(){var TS=[['반도체 수출 급감',1],['수출 실적 급증',0],['금리 상승에 주택 거래 위기',1],['날씨 악화로 공장 가동 둔화',7],['날씨 호조 나들이 증가',6],['수출 부진 깊어져',1],['실적 개선 흑자 전환',0],['조선 수주 증가',2]];
$('#duel_go').onclick=function(){var tb=$('#duel_tb'),rc=0,fc=0;tb.innerHTML='<tr><th>가상 기사 제목</th><th>정답 그림</th><th>주판봇 1등</th><th>초파리 1등</th></tr>';
 TS.forEach(function(q){var F=feat(q[0]);function best(d){var b=-1,bs=-99;IMG.forEach(function(g,i){if(g.h>=.5)return;var s=score(i,F,d).s;if(s>bs){bs=s;b=i}});return b}var r=best(false),f=best(true);if(r===q[1])rc++;if(f===q[1])fc++;
  var tr=document.createElement('tr');tr.innerHTML='<td>'+q[0]+'</td><td>'+IMG[q[1]].n+'</td><td style="color:'+(r===q[1]?'var(--gfp)':'var(--eye)')+'">'+IMG[r].n+(r===q[1]?' ✓':' ✗')+'</td><td style="color:'+(f===q[1]?'var(--gfp)':'var(--eye)')+'">'+IMG[f].n+(f===q[1]?' ✓':' ✗')+'</td>';tb.appendChild(tr)});
 $('#duel_r').textContent=rc+' / 8';$('#duel_f').textContent=fc+' / 8';
 $('#duel_v').innerHTML='<b>하루:</b> 주판봇 '+rc+'개, 초파리 '+fc+'개 맞혔어요!<br><b>박사 판정:</b> '+(fc>rc?'초파리 연구원 승! 키워드만 보면 "급감"과 "급증"에 같은 그림을 고릅니다. 방향성 단어가 분위기를 가려 줍니다.':fc<rc?'주판봇 승!':'무승부!')+' 단, 사전에 없는 표현이 나오면 둘 다 틀릴 수 있어요.'}})();
'''

quizd = {
 'q2': {'q': '글 = {수출, 실적}·방향 +1. 그림 「오르는 그래프」 태그 {수출, 실적, 금리}·분위기 +1의 예시 점수는?', 'o': ['2점', '4점', '0점'], 'a': 1, 'why': '겹치는 키워드 2개 + 방향 일치 2 = 4점.'},
 'q3': {'q': '1000×1000 그림을 500×500 틀에 넣으려면?', 'o': ['가로만 절반으로 줄인다', '가로·세로를 모두 0.5배로 줄인다', '위아래를 500씩 자른다'], 'a': 1, 'why': '비율이 같으니(1:1) 둘 다 500 ÷ 1000 = 0.5배로 줄이면 찌그러지지 않습니다.'},
 'q4': {'q': '가중치 1인 그림을 세 번 골랐다(매번 1.2배, 상한 3). 가중치는?', 'o': ['1.6', '1.728', '3.6'], 'a': 1, 'why': '1 × 1.2 × 1.2 × 1.2 = 1.728. 상한 3보다 작으니 그대로입니다.'},
}
quizd['q1'] = {'q': '"매출 증가했지만 이익은 감소, 적자 전환"의 방향 점수는? (긍정 단어 +1, 부정 단어 −1, 사전에 없는 말은 0)', 'o': ['+1', '−1', '−3'], 'a': 1, 'why': '긍정 1(증가) − 부정 2(감소·적자) = −1. "전환"은 사전에 없어 세지 않습니다.'}

P = 'lab:'
kgn = [
 node(P+'method/keyword-extraction', 'Method', '키워드 추출', 'keyword extraction', PG, '#lv1', '텍스트에서 글의 주제를 나타내는 단어를 뽑는 자연어 처리.'),
 node(P+'concept/polarity-word', 'Concept', '긍정·부정 방향성 단어', 'polarity words', PG, '#lv1', '글이 좋은 소식인지 나쁜 소식인지 나타내는 단어(증가·감소 등).'),
 node(P+'method/nlp', 'Method', '자연어 처리', 'natural language processing', PG, '#lv1', '컴퓨터가 사람의 글을 분석하는 기술.'),
 node(P+'concept/information-matrix', 'Concept', '정보 행렬', 'information matrix', PG, '#lv2', '키워드·방향성 단어·크기 정보·이미지를 담아 매칭에 쓰는 표.'),
 node(P+'method/candidate-matching', 'Method', '추천 후보 결정', 'candidate matching', PG, '#lv2', '키워드 겹침과 분위기 일치로 이미지 점수를 매겨 후보를 고르는 방법.'),
 node(P+'concept/set-intersection', 'Concept', '교집합', 'set intersection', PG, '#lv2', '두 집합에 함께 들어 있는 원소.', domain=('math',)),
 node(P+'method/harmful-filter', 'Method', '유해 이미지 필터', 'harmful image filter', PG, '#lv3', '미리 학습한 기계학습 모델로 유해 예측값을 내 유해 이미지를 거르는 방법.', domain=('ml',)),
 node(P+'method/resize-crop', 'Method', '크기 조정(비율 유지)', 'aspect-preserving resize', PG, '#lv3', '비율을 지키며 확대·축소하고 넘치는 부분을 잘라 정해 둔 크기로 맞추는 방법.'),
 node(P+'method/feedback-weight', 'Method', '선택 가중치 업데이트', 'feedback weighting', PG, '#lv4', '사용자가 고른 최종 이미지의 가중치를 다른 이미지보다 높게 설정하는 방법.'),
 node(P+'limit/topic-only', 'Limitation', '주제만 맞추면 분위기가 틀린다', 'topic-only mismatch', PG, '#why', '키워드만 보면 좋은 소식과 나쁜 소식에 같은 그림을 고른다.'),
 node(P+'limit/score-not-safety', 'Limitation', '어울림 점수는 안전을 보장하지 않는다', 'score is not safety', PG, '#lv2', '점수가 높아도 광고·연령 제한 그림일 수 있다.'),
 node(P+'question/feedback-lockin', 'Question', '선택 학습이 한 그림의 독점을 부르지 않을까?', 'Does feedback cause lock-in?', PG, '#lv4', '상한·감쇠·여러 사용자 집계로 막을 수 있는지 확인이 필요하다.', conf='mid'),
 node(P+'claim/kr10-2022-0070170-claim1', 'Claim', '키워드와 긍정·부정 방향성 단어로 이미지 추천 후보를 결정하는 방법(청구항 1)', 'Claim 1 of KR 10-2666665', PG, '#claims', level=3, src=[{'ref': 'kr1020220070170', 'loc': '청구항 1'}]),
 node(P+'work/kr1020220070170', 'Work', '이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램', 'Image recommendation method and apparatus', PG, '#top'),
]
kge = [
 edge(P+'method/nlp', 'prerequisiteOf', P+'method/keyword-extraction', '#lv1'),
 edge(P+'method/keyword-extraction', 'hasLimitation', P+'limit/topic-only', '#why'),
 edge(P+'limit/topic-only', 'addressedBy', P+'concept/polarity-word', '#lv1'),
 edge(P+'concept/polarity-word', 'prerequisiteOf', P+'method/candidate-matching', '#lv2'),
 edge(P+'concept/set-intersection', 'prerequisiteOf', P+'method/candidate-matching', '#lv2'),
 edge(P+'concept/information-matrix', 'partOf', P+'method/candidate-matching', '#lv2'),
 edge(P+'method/candidate-matching', 'hasLimitation', P+'limit/score-not-safety', '#lv2'),
 edge(P+'limit/score-not-safety', 'addressedBy', P+'method/harmful-filter', '#lv3'),
 edge(P+'method/harmful-filter', 'prerequisiteOf', P+'method/resize-crop', '#lv3'),
 edge(P+'method/feedback-weight', 'partOf', P+'concept/information-matrix', '#lv4'),
 edge(P+'method/feedback-weight', 'raises', P+'question/feedback-lockin', '#lv4'),
 edge(P+'claim/kr10-2022-0070170-claim1', 'assertedIn', P+'work/kr1020220070170', '#claims'),
]
refs = [patent_ref('kr1020220070170', '이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램', '10-2666665', '등록특허 (등록 2024-05-13, 출원 10-2021-0060289, 2021-05-10, 공개 10-2022-0070170, 우선권 10-2020-0156438)', 2024, '특허권자 (주)엠로보', '발명자 6명(안상선 포함)')]
refs[0]['lab']['supports'] = [P+'claim/kr10-2022-0070170-claim1']

PAGE = {
 'num': NUM, 'title': TITLE,
 'desc': '등록특허 10-2666665 「이미지 추천 방법, 장치, 컴퓨터 판독 가능한 기록매체 및 컴퓨터 프로그램」을 만담과 움직이는 대시보드로 소개합니다. 키워드·방향성 단어 추출, 정보 행렬 매칭, 유해 이미지 필터, 크기 조정, 선택 가중치.',
 'nav': [('why', '왜'), ('big', '큰 그림'), ('lv1', '1 읽기'), ('lv2', '2 맞추기'), ('lv3', '3 거르기'), ('lv4', '4 배우기'), ('claims', '청구항'), ('duel', '대결'), ('outro', '정리'), ('kg', '색인')],
 'body': body, 'js': js, 'quiz': quizd,
 'footnote': '원자료: 대한민국 등록특허 10-2666665 (2024-05-13 등록, 2024-05-21 공고; 출원 10-2021-0060289, 공개 10-2022-0070170), 특허권자 (주)엠로보, 발명자 6명(안상선 포함). 본문 설명은 명세서를, 청구항 지도는 등록 청구항을 따랐습니다. 그림은 모두 코드로 그린 가상 그림이고, 기사 제목·점수는 예시입니다.',
 'kg': {'version': '1.0', 'page': PG, 'nodes': kgn, 'edges': kge}, 'refs': refs,
 'meta': meta_dict(TITLE, NUM, [P+'concept/polarity-word', P+'method/candidate-matching', P+'method/harmful-filter', P+'method/feedback-weight'], ['kr1020220070170']),
}
