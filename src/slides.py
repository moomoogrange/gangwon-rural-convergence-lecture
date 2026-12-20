"""화면과 말할 원고. 한 장 = dict(toc=목차 이름, html=화면, note=원고).
2026-12-21(월) 10:30~11:30 강원청년융복합협의체 연말총회 둘째 날, 무무목장 사례 견학 특강. 현장 견학 10분 + 강의 30분 + 묻고 답하기 20분, 12:00 식사.
틀은 우송대 강의(woosong-harness-lecture, 『수고인류』 한국어 원본)를 고쳐 썼다.
숫자 기준: 소 17마리(JP 12-08)·하루 70~80L는 2026-12-24 친환경축산협회 사례발표 원고(2026-09·11 값), 협회 회원은 2026-12-04 임시총회 기준."""

TITLE = "사장님 땅은 농지입니까, 산지입니까?"
SPEAKER = "박요셉 · 무무목장 대표 · 한국초지협회 사무총장"
EVENT = "강원청년융복합협의체 연말총회 · 무무목장 사례 견학 특강 · 2026. 12. 21.(월) 10:30"

SKY_RUN = [36, 35, 11, 31, 36, 7, 35, 11]
LAND_RUN = [12, 69, 2, 68, 41, 12, 19, 2, 70]
FARM_RUN = [1, 2, 16, 65, 66, 67, 2, 101, 102]
MAKE_GRID = [22, 81, 79, 23, 80, 18, 17, 73, 83, 27, 24, 72, 71, 91, 76, 82]
SKY_GRID = [3, 6, 4, 25, 21, 8, 40, 6, 3, 21, 25, 4]
LAND_GRID = [20, 64, 63, 110, 109, 57, 20, 63, 64, 57, 110, 109]

PH = "assets/photo/"
V = "assets/video/"
FC = "assets/faces/"


def t(n):
    return f'<svg><use href="#f-{n:02d}"/></svg>'


def frieze(run, cls="land bottom"):
    cells = "".join(t(n) for n in run) * 4
    return f'<div class="frieze {cls}"><div class="frieze-run">{cells}{cells}</div></div>'


def grid(tiles, cols, rows):
    seq = [tiles[i % len(tiles)] for i in range(cols * rows)]
    return f'<div class="tgrid" style="grid-template-columns:repeat({cols},1fr)">{"".join(t(n) for n in seq)}</div>'


def icon(n):
    return f'<span class="ticon">{t(n)}</span>'


def head(kicker, title):
    return f'<div class="kicker">{kicker}</div><h2>{title}</h2>'


def face(name, cls="face"):
    return f'<img class="{cls}" src="{FC}{name}.jpg" alt="">'


def divider(n, title, sub, tiles, fam):
    return f'''<section class="divider"><div class="dv-grid {fam}">{grid(tiles, 4, 5)}</div>
 <div class="dv-text"><div class="big-num">{n}</div><h2>{title}</h2><p>{sub}</p></div></section>'''


def bgv(vid, img):
    return f'<video class="bgv" src="{V}{vid}.mp4" poster="{PH}{img}.jpg" muted playsinline loop preload="auto"></video>'


def shot(img, title, sub, right=False, vid=None):
    media = bgv(vid, img) if vid else f'<img src="{PH}{img}.jpg" alt="">'
    return f'''<section class="shot">{media}
 <div class="cap{' right' if right else ''}"><b>{title}</b><span>{sub}</span></div></section>'''


def split(img, kicker, title, body, rev=False, vid=None):
    if "@" in img:
        img, vid = img.split("@")
    return f'''<section class="split{' rev' if rev else ''}"><div class="sp-photo" style="background-image:url({PH}{img}.jpg)">{bgv(vid, img) if vid else ''}</div>
 <div class="sp-text">{head(kicker, title)}{body}{frieze(LAND_RUN)}</div></section>'''


SLIDES = []


def add(toc, html, note):
    SLIDES.append(dict(toc=toc, html=html, note=note))


# ═════════════ 여는 부분 ═════════════

add("표지", f'''<section class="cover" style="background-image:linear-gradient(180deg,rgba(20,44,32,0) 25%,rgba(20,44,32,.92) 80%),url({PH}summer.jpg)">{bgv("maebong-pasture-drone", "summer")}<div class="bgshade" style="background:linear-gradient(180deg,rgba(20,44,32,0) 25%,rgba(20,44,32,.92) 80%)"></div>
 <img class="cv-logo round" src="{PH}moomoo-logo-cream.png" alt="무무목장">
 <div class="cover-text"><div class="kicker light">강원청년융복합협의체 연말총회 · 무무목장 사례 견학 특강</div>
 <h1><small>사장님 땅은</small><br><b class="hl" style="color:var(--b3)">농지입니까, 산지입니까?</b></h1>
 <p class="sub">가공장·체험장 허가는 여기서 갈립니다 · 60년 된 목장을 이어받은 무무목장 이야기</p>
 <p class="by"><b>{SPEAKER}</b><span>2026. 12. 21.(월)</span></p></div></section>
 <div class="cover-band">{frieze(SKY_RUN, "sky")}</div>''',
    "안녕하십니까. 강원도 태백 매봉산, 해발 1,000미터에서 저지 젖소를 키우는 무무목장의 박요셉입니다. 한국초지협회 사무총장 일도 맡고 있습니다. 강원청년융복합협의체 연말총회에 저희 목장을 견학 장소로 골라 주셔서 고맙습니다. 어제 영월에서 늦게까지 함께하시고 이 높은 곳까지 올라오시느라 고생하셨습니다. 방금 목장을 잠깐 둘러보셨는데, 이제 그 땅에 여러 이야기를 나누려고 합니다. 오늘 강의는 질문으로 시작합니다. 사장님 땅은 농지입니까, 산지입니까? 6차산업을 하면서 가공장이나 체험장을 지을 수 있느냐는, 인증서보다 이 질문에서 먼저 갈렸습니다. 저도 6차산업 인증을 받았습니다. 인증이 쓸모없다는 이야기가 아닙니다. 인증을 받고 실제로 일을 하려고 하니, 그다음에 따져야 할 것이 땅에 적용되는 법이었다는 이야기입니다. 저희 땅은 농지도 산지도 아닌 초지였습니다. 30분 동안 제가 겪은 그대로 말씀드리고, 이어서 20분 동안 사장님들 사업 이야기로 묻고 답하겠습니다.")

add("환영합니다", f'''<section class="paper welcome"><div class="kicker">강원청년융복합협의체 연말총회 · 2026. 12. 21.</div><h2>무무목장에 오신 것을 환영합니다</h2>
 <div class="gwgrid"><div class="gwc"><b>춘천</b><span>5곳</span></div><div class="gw"><b>여로</b><span>한진욱 · 신동면</span><i>전통주</i></div><div class="gw"><b>밭</b><span>이미소 · 신북읍</span><i>감자빵</i></div><div class="gw"><b>그린스프레드</b><span>이규호</span><i>스테비아토마토</i></div><div class="gw"><b>녹색시간 · 숲으로간개구리</b><span>장원기</span><i>정원 · 체험</i></div><div class="gw"><b>우노팜</b><span>남궁은옥</span><i>콩 선식</i></div><div class="gwc"><b>화천</b><span>3곳</span></div><div class="gw"><b>너래안</b><span>송주희 · 간동면</span><i>참기름 · 들기름</i></div><div class="gw"><b>오월에프엔비</b><span>정예진 · 간동면</span><i>방울토마토잼</i></div><div class="gw"><b>바트로</b><span>조혜원</span><i>사과 · 사과즙 · 체험</i></div><div class="gwc"><b>횡성</b><span>1곳</span></div><div class="gw"><b>프레올</b><span>정희정 · 둔내면</span><i>김치 · 절임배추 · 양상추</i></div><div class="gwc"><b>영월</b><span>3곳</span></div><div class="gw"><b>밭멍</b><span>김지현 · 상동읍</span><i>퍼머컬처 체험</i></div><div class="gw"><b>브레드메밀</b><span>최효주</span><i>메밀 빵</i></div><div class="gw"><b>일리아팜</b><span>김준희 · 영월읍</span><i>포도</i></div><div class="gwc"><b>정선</b><span>1곳</span></div><div class="gw"><b>정선어린농장</b><span>여정구 · 임계면</span><i>찐옥수수</i></div><div class="gwc"><b>양구</b><span>1곳</span></div><div class="gw"><b>펀치스</b><span>신대근 · 해안면</span><i>시래기</i></div><div class="gwc"><b>양양</b><span>1곳</span></div><div class="gw"><b>양양킹버섯</b><span>이창근 · 손양면</span><i>버섯 밀키트</i></div><div class="gwx"></div><div class="gwx"></div><div class="gwc"><b>함께</b><span>5곳</span></div><div class="gw"><b>코스모블루베리</b><span>김원경</span><i>블루베리 · 잼 · 체험</i></div><div class="gw"><b>코스모블루베리</b><span>김원희</span><i>블루베리 · 잼 · 체험</i></div><div class="gw"><b>옥빵맨</b><span>장하다</span><i>옥수수빵</i></div><div class="gw"><b>홍미영</b><span>이금호</span><i>체험</i></div><div class="gw"><b>소이온정</b><span>김도희</span><i>약과</i></div></div></section>''',
    "오늘 오신 스무 분, 스무 곳의 이름을 화면에 모셨습니다. 기름, 김치, 잼, 빵, 전통주를 만드시는 분, 체험 농장을 하시는 분이 함께 계십니다. 오늘 이야기는 이분들 사업에서 실제로 부딪히는 땅과 건물, 영업 허가 문제에 맞춰 드리겠습니다.")

add("여는 질문", f'''<section class="ink center"><div class="ask-hand">✋</div>
 <h2 class="light">6차산업 인증서를 받고 나서<br>사업에 어떤 변화가 있으셨나요?</h2>
 <p class="lead light">그리고 지금 가장 막혀 있는 일은 무엇인가요?</p>{frieze(LAND_RUN)}</section>''',
    "먼저 하나 여쭤 보겠습니다. 6차산업 인증서를 받고 나서 사업에 확실한 변화가 있었다 하시는 분, 손 한번 들어 주시겠습니까. … 고맙습니다. 그럼 지금 사업에서 가장 막혀 있는 일이 무엇인지 하나만 떠올려 주십시오. 건물을 못 짓는 일일 수도 있고, 영업 신고가 안 되는 일일 수도 있고, 땅 문제일 수도 있습니다. 그 일을 마음에 두고 들어 주시면, 마지막에 그 일을 어디서부터 풀지 같이 생각해 볼 수 있을 것 같습니다.")

add("오늘 순서", f'''<section class="paper">{head("오늘 이야기", "네 가지를 말씀드리겠습니다")}
 <div class="cols3 stepped" style="gap:26px">
  <div class="card">{icon(22)}<div class="num">01</div><h3>이것저것<br>해 봤습니다</h3><p>한우에서 저지 젖소로, 말·양·토끼까지</p></div>
  <div class="card">{icon(6)}<div class="num">02</div><h3>인증서를<br>받았습니다</h3><p>그런데 가공장 신고나 인허가는 다른 법이 정하고 있었습니다</p></div>
  <div class="card">{icon(73)}<div class="num">03</div><h3>내 땅의 법을<br>찾았습니다</h3><p>우리 목장에게는 초지법, 그리고 초지협회</p></div>
  <div class="card">{icon(99)}<div class="num">04</div><h3>사장님들께<br>드리는 말씀</h3><p>내일부터 해 볼 수 있는 다섯 가지</p></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "순서는 이렇습니다. 첫째, 우리 목장이 2023년부터 이것저것 해 본 이야기. 둘째, 6차산업 인증을 받고 나서 부딪힌 일. 셋째, 인증 다음에 찾은 내 땅의 법, 저희에게는 초지법과, 그 법을 현실에서 작동하게 하려고 만든 초지협회. 넷째, 사장님들께서 내일부터 해 보실 수 있는 일입니다.")

add("발표자와 목장", split("jersey@milking", "발표자", "저지 젖소를 키우고<br>우유와 치즈를 만듭니다",
    '''<div class="facts">
  <div><b>1,000<small>m</small></b><span>태백 매봉산 초지, 해발 약 1,000m</span></div>
  <div><b>1964</b><span>예수원 목장이 젖소 두 마리로 시작한 해</span></div>
  <div><b>2023</b><span>농업회사법인을 세워 목장을 이어받았습니다</span></div>
 </div>'''),
    "저희 목장은 태백 매봉산 꼭대기에 있습니다. 이 목장은 1964년에 시작했습니다. 저는 2023년에 농업회사법인을 세워 60년 된 이 목장을 이어받았습니다. 목동, 호텔 매니저, 수의학 공부, 미디어 교육, 사회적 기업, 인테리어 등 수많은 일들을 경험했습니다. 그래서 목장 일도 처음에는 이것저것 해 보는 것부터 시작했습니다.")

add("60년 된 목장", shot("r1975", "1964년, 젖소 두 마리에서 시작한 목장", "1975년 삼수령으로 옮긴 무렵의 목장 · 50년 이상 이 땅은 초지로 남았습니다."),
    "이 목장은 1964년 예수원 목장으로 시작했습니다. 미국 시애틀의 성누가교회가 헤퍼 인터내셔널을 통해 보낸 젖소 두 마리가 처음이었습니다. 1975년에 지금 자리인 삼수령으로 옮겼고, 이 사진이 그 무렵 모습입니다. 그 뒤로 50년 동안 이 땅은 초지로 사용돼 왔습니다. 초지는 사람이 손을 놓으면 몇 해 안에 잡목이 올라오고 숲으로 돌아갑니다. 해마다 쉬지 않고 이 땅에서 가축을 이동시키며 방목했기 때문에 지금도 초지로 남아 있습니다. 저는 그 유산을 이어받았습니다. 그리고 나중에 보시겠지만, 이 땅이 초지로 남아 있었다는 사실이 저희 사업의 모든 것을 갈랐습니다.")

add("1장 · 이것저것 해 봤습니다", divider("01", "이것저것<br>해 봤습니다", "2023년부터", LAND_GRID, "land"),
    "첫 번째 이야기입니다.")

add("말도, 양도, 토끼도", f'''<section class="paper">{head("2023 ~ 2025 · 키워 본 가축", "말도, 양도, 토끼도 키워 봤습니다")}
 <div class="ani6 stepped"><figure><div class="pic" style="background-image:url(assets/animals/horse_barn.jpg);background-position:center"></div><figcaption>말</figcaption></figure><figure><div class="pic" style="background-image:url(assets/animals/sheep.jpg);background-position:40% center"></div><figcaption>면양</figcaption></figure><figure><div class="pic" style="background-image:url(assets/animals/turkey.jpg);background-position:center 58%"></div><figcaption>칠면조</figcaption></figure><figure><div class="pic" style="background-image:url(assets/animals/chicken.jpg);background-position:center 40%"></div><figcaption>닭</figcaption></figure><figure><div class="pic" style="background-image:url(assets/animals/rabbit.jpg);background-position:center"></div><figcaption>토끼</figcaption></figure><figure><div class="pic" style="background-image:url(assets/animals/horse_field.jpg);background-position:center 52%"></div><figcaption>초지 위의 말</figcaption></figure></div></section>''',
    "2023년부터 2025년까지 한우와 함께 말, 면양, 칠면조, 닭, 토끼를 키워 보며 융복합산업에 맞는 가축을 찾으려고 다양한 시도를 해 보았습니다. 체험 손님이 좋아할 것 같았고, 초지를 다르게 써 볼 수 있을 것 같았습니다. 해 보니 가축마다 필요한 울타리, 먹이, 손길, 그리고 따라오는 허가와 신고가 다 달랐습니다. 무엇이 이 땅과 지금의 우리에게 맞는지는 해 보고 나서야 알았습니다. 그 시도들이 헛것은 아니었습니다. 다 해 보고 나서 2025년에 저지 젖소와 유가공에 힘을 모으기로 정할 수 있었습니다.")

add("한우에서 저지 젖소로", split("grazing@jersey-grazing", "2025 · 축종 변경", "한우에서<br>저지 젖소로 바꿨습니다",
    '''<ul style="margin-top:30px">
  <li>키워서 팔 때까지 기다리는 소가 아니라, 매일 젖을 짜는 소</li>
  <li>풀을 잘 먹는 작은 젖소, 저지</li>
  <li>짠 우유를 목장에서 바로 가공해 직접 팝니다</li>
 </ul>
 <div class="aha"><b>아하 모멘트 · 토스 이승건 대표, PO SESSION (2022)</b>왜 어떤 손님은 남고, 어떤 손님은 떠날까? 남는 손님에게는 제품의 핵심 가치를 경험한 순간이 있습니다. 토스 초기에는 "4일 안에 두 번 송금한 사람"은 거의 다 남았고, 회사 모두가 그 한 가지만 보고 일했습니다.<i>무무목장의 아하 모멘트는 저지 우유를 처음 마신 순간이었습니다. 3년을 기다려야 매출이 나는 한우가 아니라, 매일 돈을 벌어 주는 캐시카우. A2 저지 목초우유.</i></div>''', rev=True),
    "처음 이어받았을 때 목장에는 한우 90마리가 있었습니다. 한우는 송아지를 키워 내다 팔 때까지 오래 기다려야 하고, 값은 시장이 정합니다. 2023년 8월부터 해발 1,000미터에서 풀만 먹여 키운 한우를 정말 열심히 팔아 봤습니다. 기존 고객께 문자도 보내고, 백화점 바이어들도 찾아갔습니다. 갤러리아백화점, 신세계백화점, 한화솔루션 프리미엄라이프스타일팀에서 한 번씩은 사 가셨는데 다시 사는 분이 없었습니다. 바이어들 말은 한결같았습니다. '고기가 너무 질겨서 팔 수가 없습니다.' 구이로 먹는 우리 시장에서 풀만 먹은 소의 단단한 고기는 자리를 찾지 못했습니다. 그동안에도 90마리는 하루도 빠짐없이 먹어야 했습니다. 사료비가 한 해 1억 5천만 원인데, 매출은 한 달에 1,000만 원을 겨우 넘었습니다. 매일 새벽 축사 문을 열며 이 길이 맞는지 물었습니다. 그러던 2024년 10월, 수의대 선배 한 분이 새끼를 밴 A2 저지 젖소 두 마리를 선물로 보내 주셨습니다. 2025년 3월에 송아지가 태어났고, 송아지가 먹고 남은 우유를 조금씩 짜서 이웃과 나누다가, 그 우유를 사고 싶다는 분이 처음 생겼습니다. 토스 이승건 대표가 PO 강의에서 이렇게 묻습니다. 왜 어떤 손님은 남고, 어떤 손님은 떠날까. 남는 손님에게는 공통된 순간이 있는데, 그걸 아하 모멘트라고 합니다. 제품의 핵심 가치를 경험하는 순간입니다. 토스 초기에는 처음 쓰고 4일 안에 두 번 송금한 사람은 거의 다 남았다고 합니다. 그래서 회사 모두가 그 한 가지만 보고 일했다고 합니다. 13살 중학생도 알아들을 만큼 단순한 한 문장이어야 한다고 했습니다. 제게 아하 모멘트는 그때 왔습니다. 풀 먹인 한우는 1킬로그램에 30만 원이라 엄두를 못 내시던 이웃 교회 목사님이 우유를 처음 마셔 보시고, 이걸 팔아 보면 어떻겠냐고 하셨습니다. 목사님 지인들과 한우를 사 주시던 고객들께 시험 삼아 판매해 봤습니다. 똑같은 초지에서 똑같은 풀을 먹였는데, 한우는 질기다며 다시 사는 분이 없었고, 저지 우유는 마신 분들이 다시 사고, 지인에게 선물하기 시작했습니다. 손님이 먼저 홍보해 주셨습니다. 3년을 기다려야 매출이 나는 한우가 아니라, 매일 돈을 벌어 주는 캐시카우가 바로 A2 저지 목초우유였습니다. 그래서 한우 90마리를 모두 팔았습니다. 그래서 2025년에 젖소로, 그중에서도 풀을 잘 먹고 몸집이 작은 저지 젖소로 바꿨습니다. 1964년에 젖소 두 마리로 시작한 목장이, 2025년에 다시 젖소 두 마리로 시작했습니다. 지금은 젖 짜는 소와 송아지까지 17마리가 저희 목장에 함께 살고 있습니다. 축종을 바꾸는 일도 결국 서류였습니다. 가축사육업 허가를 바꾸고, 분뇨 배출시설 신고를 바꾸고, 이력제 신고까지 순서대로 해야 했습니다.")

add("지금 하는 일", split("products@milk-jar", "지금", "짜고, 가공하고,<br>직접 팝니다",
    '''<div class="facts">
  <div><b>17<small>마리</small></b><span>저지 젖소 (2026년 12월, 송아지 포함)</span></div>
  <div><b>70~80<small>L</small></b><span>하루 우유. 납유만으로는 목장을 꾸릴 수 없는 양</span></div>
  <div><b>5<small>가지</small></b><span>병우유 · 그릭요거트 · 할루미 치즈 · 발효버터 · 기버터</span></div>
 </div>'''),
    "2025년부터 우유와 요거트를 판매하기 시작했고, 지금은 우유, 요거트, 치즈, 버터, 기버터를 목장에서 직접 만들어 판매하고 있습니다. 하루 우유를 70에서 80리터쯤 착유하고 있습니다. 이 양으로는 유업체에 납유만 해서는 생계를 이어갈 수가 없습니다. 같은 우유를 요거트, 치즈, 버터로 만들어 온라인으로 직접 팔아야 소 몇 마리로도 목장이 버팁니다. 1차 생산, 2차 가공, 3차 판매와 체험. 바로 여러분이 하시는 6차산업입니다. 6차산업 인증은 젖소로 바꾸기 전인 2024년 5월에 먼저 받았습니다. 그 이야기를 드리겠습니다.")

# ── 2. 인증서 ──
add("2장 · 인증서를 받았습니다", divider("02", "인증서를<br>받았습니다", "그런데", SKY_GRID, "sky"),
    "두 번째 이야기입니다.")

add("2024년 인증", f'''<section class="paper">{head("2024년 5월 · 6차산업(농촌융복합산업) 사업자 인증", "기대했던 것과<br>실제로 부딪힌 것")}
 <div class="vs">
  <div class="good"><div class="lab">기대했던 것</div><h3>"이제 6차산업을 해도 된다"</h3><p>나라가 인정한 6차산업 사업자이니, 가공실도 짓고 체험도 하고 판매장도 열 수 있을 것이라 생각했습니다.</p></div>
  <div class="bad"><div class="lab">실제로 부딪힌 것</div><h3>"그건 그 법을 보셔야 합니다"</h3><p>무엇을 어디에 지을 수 있는지, 어떤 영업을 할 수 있는지 물을 때마다 인증서가 아니라 다른 법을 보라는 답이 돌아왔습니다.</p></div>
 </div>
 <div class="result warn">무엇을 지을 수 있는지는 인증서가 아니라 땅에 걸린 법이 정했습니다</div>{frieze(FARM_RUN)}</section>''',
    "2024년 5월에 농촌융복합산업 사업자 인증을 받았습니다. 솔직히 기대가 컸습니다. 나라가 인정한 6차산업 사업자이니 가공실도 짓고, 체험도 하고, 판매장도 열 수 있겠다고 생각했습니다. 그런데 막상 일을 하려고 하니, 가는 곳마다 같은 답이 돌아왔습니다. '그건 그 관련 법을 보셔야 합니다.' 제 경우에 무엇을 지을 수 있는지는 인증서가 아니라 이 땅에 적용되는 법이었습니다.")

add("답은 각각의 법에", f'''<section class="paper">{head("영업에 필요한 답", "답은 인증서가 아니라<br>각각의 법에 있었습니다")}
 <div class="five stepped">
  <div><div class="n">땅</div><h3>무엇을 지을 수 있나</h3><p>그 땅이 어떤 법 아래 있는지</p><div class="ex">초지법 · 농지법 · 산지관리법</div></div>
  <div><div class="n">건물</div><h3>어떻게 지어야 하나</h3><p>용도, 면적, 허가와 신고</p><div class="ex">건축법</div></div>
  <div><div class="n">영업</div><h3>무엇을 팔 수 있나</h3><p>영업의 종류와 신고</p><div class="ex">식품위생법 등</div></div>
  <div><div class="n">가축</div><h3>무엇을 키울 수 있나</h3><p>사육업 허가, 분뇨 처리</p><div class="ex">축산법 · 가축분뇨법</div></div>
  <div class="gate"><div class="n">인증</div><h3>6차산업 인증</h3><p>위 네 가지를 대신해 주지 않습니다</p><div class="ex">지원사업의 문은 열어 줌</div></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "정리해 보면 이렇습니다. 무엇을 지을 수 있는지는 땅이 어떤 법 아래 있는지가 정합니다. 농지인지, 산지인지, 초지인지. 어떻게 지을지는 건축법이 정하고, 무엇을 팔 수 있는지는 식품위생법 같은 영업 법이 정하고, 어떤 가축을 키울 수 있는지는 축산법과 가축분뇨법이 정합니다. 6차산업 인증은 지원사업에 신청할 문은 열어 주지만, 사실 지원사업은 인증을 받은 기업도, 받지 않은 기업도 모두 받을 수 있습니다. 그리고 인증이 이 네 가지를 대신해 주지는 않았습니다. 그래서 저는 우리 땅이 어떤 법 아래 있는지부터 다시 찾기 시작했습니다.")

# ── 3. 초지법 ──
add("내 땅은 무엇인가", f'''<section class="paper">{head("인증 다음에 먼저 볼 것", "내 땅은 농지인가, 산지인가,<br>초지인가")}
 <div class="cols3 stepped">
  <div class="card grn">{icon(64)}<h3 style="margin-top:20px">농지 → 「농지법」</h3><p>가공장은 <b>농지전용</b>이 필요합니다. 농수산물 유통·가공 시설은 허가 대신 <b>신고</b>로 (제35조①1)</p></div>
  <div class="card blu">{icon(20)}<h3 style="margin-top:20px">산지 → 「산지관리법」</h3><p>가공장은 <b>산지전용</b>이 필요합니다. 농림수산물 창고·집하장·가공시설은 <b>신고</b>로 (제15조①3)</p></div>
  <div class="card">{icon(22)}<h3 style="margin-top:20px">초지 → 「초지법」</h3><p>시행규칙 제2조 부대시설이면 <b>전용 없이</b>. 그 밖의 가공·보관 시설은 초지전용 (제23조)</p></div>
 </div>
 <div class="result">농지는 농지법, 산지는 산지관리법, 초지는 초지법 안에서 풉니다</div>
 <p class="fine">신고 대상 시설의 범위·규모, 농업진흥지역 제한 같은 세부는 각 법의 시행령으로 확인하십시오.</p>{frieze(FARM_RUN)}</section>''',
    "그래서 인증 다음에 가장 먼저 보셔야 할 것은 내 땅이 농지인지, 산지인지, 초지인지입니다. 여기 계신 사장님들은 대부분 농지나 산지 위에 계실 겁니다. 농지나 산지에 가공장을 지으려면 전용을 받아야 합니다. 그런데 전용이 다 어려운 허가만 있는 것은 아닙니다. 농지법 제35조를 보면 농수산물 유통·가공 시설은 농지전용을 허가가 아니라 신고로 할 수 있습니다. 산지관리법 제15조도 농림수산물 창고, 집하장, 가공시설을 산지전용 신고 대상으로 적어 두었습니다. 시설 범위와 규모, 농업진흥지역 제한 같은 세부는 시행령에 있습니다. 올해 7월 시행령이 고쳐져서 농업진흥구역과 농업보호구역에서도 농업인이 직접 기른 농산물로 만드는 농촌 카페를 할 수 있게 됐는데, 이건 뒤에서 표 한 장으로 보여 드리겠습니다. 저희 땅은 초지입니다. 초지법은 조금 다릅니다. 시행규칙 제2조에 적힌 부대시설이면 전용 없이 초지 위에 둘 수 있습니다. 그 이야기를 이어서 드리겠습니다. 땅의 종류를 바꾸려고 애쓰기보다, 그 땅의 법 안에서 푸는 것이 빠릅니다.")

add("3장 · 내 땅의 법을 찾았습니다", divider("03", "내 땅의 법을<br>찾았습니다", "우리 땅은 초지였습니다", MAKE_GRID, "make"),
    "세 번째 이야기입니다.")

add("우리 땅은 초지", shot("summer", "우리 땅은 산이 아니라 초지입니다", "초지조성허가를 받아 50년 넘게 초지로 쓰인 땅 · 초지 위의 일은 초지법이 기준입니다", vid="forest-pasture-drone"),
    "지적도에 저희 땅의 지목은 임야로 되어 있습니다. 그래서 처음에는 다들 산으로 봤습니다. 산이면 산지관리법이고, 산에 목장 시설을 짓기는 아주 어렵습니다. 그런데 이 땅은 1970년 무렵 초지조성허가를 받아 조성된 초지이고, 지금도 법인 이름으로 초지조성허가증이 있습니다. 초지는 초지법으로 다루는 땅입니다. 이걸 붙잡고 나서 이야기가 달라졌습니다.")

add("초지법이 정한 시설", f'''<section class="paper">{head("「초지법 시행규칙」 제2조 · 부대시설", "초지 위에 둘 수 있는 시설이<br>법에 적혀 있습니다")}
 <div class="cols3 stepped">
  <div class="card grn">{icon(22)}<h3 style="margin-top:20px">가축 사육 (1호)</h3><p>사무실, 관리인의 집, 착유실, 창고, 건초사, 급수시설, 가축분뇨 처리시설 등</p></div>
  <div class="card blu">{icon(73)}<h3 style="margin-top:20px">축산체험 (2호 가목)</h3><p>가축 먹이주기, 젖 짜기, <b>유제품·육류·알류 가공을 체험할 수 있는 시설</b></p></div>
  <div class="card">{icon(91)}<h3 style="margin-top:20px">경관·휴게 (2호 나·다목)</h3><p>조망 시설, 산책로, 화장실, <b>축산물 판매시설</b>, 간이매점</p></div>
 </div>
 <p class="fine">2호 시설은 축산업 허가·등록을 한 농장에 딸린 것으로, 농림축산식품부장관이 고시한 규모 이하만 됩니다. 생산·가공 체험·판매가 한 조문 안에 있었습니다.</p>{frieze(FARM_RUN)}</section>''',
    "초지법 시행규칙 제2조는 전용을 받지 않고도 초지 위에 둘 수 있는 부대시설을 적어 두었습니다. 저희는 이 조문을 씁니다. 1호는 사무실, 관리인의 집, 착유실, 창고, 건초사 같은 가축 사육 시설입니다. 2호에는 축산체험시설이 있는데, 그 안에 '유제품·육류·알류 가공을 체험할 수 있는 시설'이 들어 있습니다. 경관시설과 간이휴게시설도 있고, 간이휴게시설에는 축산물 판매시설과 간이매점까지 들어 있습니다. 생산, 가공 체험, 판매가 한 조문 안에 있었던 겁니다. 다만 조건이 있습니다. 2호 시설은 축산업 허가나 등록을 한 농장에 딸린 것이어야 하고, 장관이 고시한 규모 이하여야 합니다. 인증서가 답하지 못한 물음에 이 조문이 답을 갖고 있었습니다.")

add("유가공 체험시설", f'''<section class="paper"><div class="twocol"><div>{head("초지법 시행규칙 제2조를 따라", "유가공실을<br>체험시설로 설계합니다")}
 <p class="lead">방문하신 분이 착유실 옆에서 우유가 요거트, 치즈, 버터가 되는 과정을 보고 직접 해 볼 수 있는 곳.</p>
 <p class="lead">견학 복도, 견학 창, 체험실을 갖춰 <b>법이 말하는 체험시설의 모습</b>대로 짓습니다.</p></div>
 <div><img src="{PH}plan.jpg" alt="" style="width:100%;border-radius:12px;border:2px solid var(--rule);background:#fff"><p class="fine" style="margin-top:12px">유가공 체험시설 평면도 (설계 진행 중)</p></div></div>{frieze(FARM_RUN)}</section>''',
    "그래서 저희 유가공실은 체험시설로 설계하고 있습니다. 솔직히 말씀드리면 허가는 아직 진행 중입니다. 근거 조문을 찾았다는 것이지, 다 끝났다는 이야기는 아닙니다. 방문하신 분들이 착유실 옆에서 우유가 요거트와 치즈와 버터가 되는 과정을 보고, 직접 해 볼 수 있게 합니다. 견학 복도와 견학 창, 체험실을 갖춥니다. 이름만 체험시설이 아니라, 법이 말하는 체험시설의 모습대로 짓는 것이 중요합니다. 담당 공무원이 보고 '이건 체험시설이 맞다'고 할 수 있어야 합니다.")

add("퍼머컬처 설계", f'''<section class="paper still"><div class="twocol perma"><div>{head("퍼머컬처 설계 · 무무목장이 하는 방법", "땅은 좌표 하나에서<br>읽기 시작합니다")}
 <ol class="psteps">
 <li><b>좌표</b>목장 한가운데 좌표 하나로 국토지리정보원 오픈API의 지도·항공사진을 불러옵니다</li>
 <li><b>지형</b>측량 등고선으로 5 m 간격 높이 격자를 만들어 경사와 물이 모이는 곳을 셉니다</li>
 <li><b>설계</b>그 위에 구역 0~5, 물길, 연못·습지, 등고선 나무줄을 그립니다</li>
 <li><b>현장</b>휴대폰 GPS로 후보지를 찾아가 걸어 보고, 본 대로 고칩니다</li></ol></div>
 <div><img src="{PH}perma_aerial.jpg" alt="" style="width:100%;border-radius:12px;border:2px solid var(--rule)"><p class="fine" style="margin-top:12px">무무목장 퍼머컬처 마스터플랜 (2026년 10월 계획안 · 등고선 보간 추정, 오차 5~10 m)</p></div></div>{frieze(LAND_RUN)}</section>''',
    "건물 이야기를 드리기 전에 땅을 어떻게 읽는지 한 장만 보여 드리겠습니다. 오늘 퍼머컬처를 가르치시는 분도 와 계셔서 조심스럽습니다만, 저희가 하는 방법을 그대로 말씀드리겠습니다. 시작은 좌표 하나입니다. 목장 한가운데 좌표를 넣으면 국토지리정보원 오픈API로 그 자리의 지도와 항공사진을 불러옵니다. 그 위에 예전 측량 도면의 등고선을 얹어 5미터 간격으로 땅의 높이를 만들고, 경사가 얼마나 되는지, 비가 오면 물이 어디로 모이는지를 셉니다. 그걸 보고 구역을 나눕니다. 매일 가는 곳, 자주 가는 곳, 소가 돌아가며 풀을 뜯는 곳, 숲으로 남길 곳입니다. 물길을 따라 연못과 습지 자리를 잡고, 경사진 초지에는 등고선을 따라 나무줄을 넣습니다. 계산과 그리기는 AI와 함께 하지만, 마지막은 늘 현장입니다. 휴대폰 GPS로 후보지를 찾아가 직접 걸어 보고, 본 대로 고칩니다. 이 지도는 아직 계획안이고 오차가 5에서 10미터쯤 있습니다. 퍼머컬처를 하시는 분들께 저희가 배워야 할 것이 많습니다. 끝나고 꼭 이야기 나누고 싶습니다.")

add("퍼머컬처 마스터플랜 지도", f'''<section class="shot full"><img src="{PH}perma_aerial_full.jpg" alt="" style="object-fit:contain;background:#10241b"></section>''',
    "크게 보시겠습니다. 빨간 테가 집과 착유장, 유가공실이 모인 0구역입니다. 노란색이 매일 가는 1구역, 주황색이 퇴비장과 창고가 있는 2구역입니다. 연두색은 소가 돌아가며 풀을 뜯는 3구역이고, 경사가 20에서 33퍼센트인 곳에는 등고선을 따라 나무줄을 넣었습니다. 진한 초록은 숲 가장자리 방목과 채집을 하는 4구역, 가장 진한 곳은 숲으로 남기는 5구역입니다. 파란 선이 비가 오면 물이 모이는 길이고, 파란 점이 연못과 습지 후보지입니다. 오른쪽 위 확대 그림은 지붕 빗물이 연못과 습지를 거쳐 골짜기 보로 내려가는 길입니다. 모두 계획안이고, 현장을 걸으며 고쳐 가고 있습니다.")

add("마스터플랜 시설", f'''<section class="paper">{head("무무목장 마스터플랜", "초지법 시행규칙 제2조로<br>짓는 시설 여덟 동")}
 <table class="ftbl"><tr><th>시설</th><th>제2조</th><th>구분</th><th>필지</th><th>규모</th></tr><tr><td>착유동</td><td class="fg">1호</td><td>착유실</td><td>황지동 287-71</td><td>9 × 16 m · 144㎡</td></tr><tr><td>유가공체험시설 + 치즈숙성고</td><td class="fc">2호 가목</td><td>유제품 가공 체험</td><td>황지동 287-71</td><td>11 × 36 m · 396㎡</td></tr><tr><td>창고동</td><td class="fg">1호</td><td>창고 · 차고</td><td>황지동 287-71</td><td>10 × 30 m · 300㎡</td></tr><tr><td>건초창고</td><td class="fg">1호</td><td>건초사</td><td>황지동 287-71</td><td>약 600㎡</td></tr><tr><td>직원동</td><td class="fg">1호</td><td>관리사</td><td>황지동 287-71</td><td>2층</td></tr><tr><td>퇴비 부숙동</td><td class="fg">1호</td><td>가축분뇨 처리시설</td><td>황지동 287-71</td><td>23 × 13 m · 299㎡</td></tr><tr><td>카페 겸 치즈 · 버터 판매장</td><td class="fc">2호 다목</td><td>축산물 판매시설 · 간이매점</td><td>적각동 137-63</td><td>2층 + 다락</td></tr><tr><td>킹스베리 전망대</td><td class="fc">2호 나목</td><td>축산경관시설 (조망)</td><td>황지동 287-68</td><td>9 × 15.5 m · 2층</td></tr></table>
 <p class="fine" style="margin-top:20px">1호 시설은 고시 면적 밖이고, 2호 시설은 합쳐서 1,000㎡ 이하(농식품부 고시)에 맞추는 중입니다. 모두 실측과 인허가 전의 계획안입니다.</p></section>''',
    "지금부터 저희 마스터플랜에서 초지법 시행규칙 제2조로 지으려는 시설을 하나씩 보여 드리겠습니다. 모두 여덟 동입니다. 착유동, 창고동, 건초창고, 직원동, 퇴비 부숙동은 1호, 가축 사육에 필요한 기본 부대시설입니다. 유가공체험시설, 카페 겸 판매장, 전망대는 2호, 체험과 경관과 간이휴게 시설입니다. 차이가 있습니다. 2호 시설은 장관 고시로 합쳐서 1,000제곱미터 이하여야 하고, 1호 시설은 그 면적에 들어가지 않습니다. 그래서 같은 유가공이라도 만드는 공간과 체험하는 공간을 어떻게 나누느냐가 설계에서 중요합니다. 지금 저희 계획은 2호 면적이 1,000제곱미터를 조금 넘어서, 면적을 세는 방법과 숙성고 크기를 다시 맞춰 보고 있습니다. 모두 실측과 인허가 전의 계획안이라는 점을 먼저 말씀드립니다.")

add("착유동", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "착유동")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/b-milking.mp4" poster="assets/video/b-milking.jpg" muted playsinline loop preload="auto"></video></div><figcaption>생산공간 3D 모형. 착유동은 유가공체험시설과 연결 통로로 이어집니다</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/M-A01.jpg" alt=""></div><figcaption>평면도 A안 (착유실 · 원유실 · 기계실)</figcaption></figure></div>
 <div class="fac-facts"><span class="law">시행규칙 제2조 1호 · 착유실</span><span>황지동 287-71</span><span>9 × 16 m · 144㎡</span><span>공사 2단계</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "먼저 젖을 짜는 착유동입니다. 9미터에 16미터, 144제곱미터입니다. 착유실, 원유실, 기계실로 나뉩니다. 시행규칙 제2조 1호의 착유실이라 전용이 필요 없고, 고시 면적 1,000제곱미터에도 들어가지 않습니다. 짠 우유는 연결 통로로 바로 옆 유가공체험시설로 갑니다.")

add("유가공체험시설", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "유가공체험시설 + 치즈숙성고")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/b-dairy.mp4" poster="assets/video/b-dairy.jpg" muted playsinline loop preload="auto"></video></div><figcaption>3D 모형. 북쪽 끝이 치즈숙성고, 옆으로 출하 도크</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/P-A01.jpg" alt=""></div><figcaption>평면도 (원유 검수 → 살균 · 충진 → 치즈 · 버터 → 숙성)</figcaption></figure></div>
 <div class="fac-facts"><span class="law2">시행규칙 제2조 2호 가목 · 유제품 가공 체험</span><span>황지동 287-71</span><span>11 × 36 m · 396㎡</span><span>공사 2단계</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "그 옆이 유가공체험시설과 치즈숙성고입니다. 11미터에 36미터, 396제곱미터입니다. 원유 검수에서 살균, 충진, 치즈와 버터, 숙성까지 한 방향으로 흐르게 했습니다. 2층에는 견학 통로를 두어 방문하신 분이 위에서 과정을 내려다보게 합니다. 이 건물은 2호 가목, 유제품 가공을 체험할 수 있는 시설로 계획하고 있고, 그래서 고시 면적 1,000제곱미터 안에 들어갑니다.")

add("유가공 설비 배치", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 유가공체험시설", "안에 들어갈 설비와 방 나눔")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/d-pl_whole_orbit.mp4" poster="assets/video/d-pl_whole_orbit.jpg" muted playsinline loop preload="auto"></video></div><figcaption>설비 3D 모형. 오른쪽 위가 2층 견학 통로, 아래가 출하 도크</figcaption></figure>
 <figure><div class="pic p"><img src="assets/dairy/PL-09.jpg" alt=""></div><figcaption>장비 배치 평면도 PL-09 (원유 검수 → 살균 · 유가공 → 포장 · 출하 / 치즈 · 버터 → 숙성실)</figcaption></figure></div>
 <div class="fac-facts"><span class="law2">2호 가목 · 유제품 가공 체험</span><span>우유 · 할루미 · 크림과 버터 세 라인</span><span>500 L 배치 살균 63~65 ℃ 30분</span><span>설계 진행 중</span></div></section>''',
    "건물 안을 보시겠습니다. 왼쪽이 설비를 넣은 3D 모형이고 오른쪽이 장비 배치 평면도입니다. 원유가 들어와서 검수하고, 살균하고, 병에 담고, 포장해서 나가는 길이 한 방향으로만 흐릅니다. 사람과 우유가 거꾸로 다니지 않게 하는 것이 위생 설계의 기본입니다. 라인은 세 개입니다. 우유, 할루미 치즈, 크림과 버터입니다. 살균은 500리터 통에서 63도에서 65도로 30분 동안 천천히 합니다. 아직 설계를 다듬고 있는 단계입니다.")

add("견학 통로", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 유가공체험시설", "손님은 2층에서 유리창으로 봅니다")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/d-pl_gallery.mp4" poster="assets/video/d-pl_gallery.jpg" muted playsinline loop preload="auto"></video></div><figcaption>2층 견학 통로 3D. 고정 유리창 너머로 아래 작업장을 내려다봅니다</figcaption></figure>
 <figure><div class="pic p"><img src="assets/dairy/PL-25.jpg" alt=""></div><figcaption>견학 통로 단면도 PL-25 (어른 · 아이 눈높이에서 작업대까지 보이게)</figcaption></figure></div>
 <div class="fac-facts"><span class="law2">체험시설의 모습</span><span>위생 구역에 들어가지 않음</span><span>견학창 여섯 칸 · 통로 1.5 × 23 m</span><span>설계 진행 중</span></div></section>''',
    "체험시설이라고 해서 손님이 위생 구역 안으로 들어오면 위생 관리가 안 됩니다. 그래서 손님은 2층 견학 통로로 다니고, 고정된 유리창 여섯 칸으로 아래 작업을 내려다봅니다. 원유 검수부터 살균, 병에 담기, 치즈와 버터 만들기까지 차례로 보입니다. 단면도에는 어른 눈높이와 아이 눈높이를 그려 넣고, 작업대까지 보이는지 확인했습니다. 법이 말하는 체험시설의 모습과 위생 기준을 같이 맞추는 자리입니다.")

add("우유 라인과 치즈실", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 유가공체험시설", "우유 라인과 치즈 · 버터실")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/d-pl_milk_line.mp4" poster="assets/video/d-pl_milk_line.jpg" muted playsinline loop preload="auto"></video></div><figcaption>우유 라인 3D. 살균 탱크 → 충진 → 캡 → 라벨 → 냉장</figcaption></figure>
 <figure><div class="pic r"><video src="assets/video/d-pl_cheese_butter.mp4" poster="assets/video/d-pl_cheese_butter.jpg" muted playsinline loop preload="auto"></video></div><figcaption>치즈 · 버터 제조실 3D. 치즈 통, 압착기, 버터 교반기</figcaption></figure></div>
 <div class="fac-facts"><span>우유 · 그릭요거트</span><span>할루미 치즈</span><span>발효버터 · 기버터</span><span>설계 진행 중</span></div></section>''',
    "왼쪽은 우유 라인입니다. 살균한 우유를 병에 담고, 뚜껑을 닫고, 라벨을 붙여 냉장실로 보냅니다. 오른쪽은 치즈와 버터를 만드는 방입니다. 치즈 통에서 커드를 만들고 눌러서 할루미를 만들고, 크림은 교반기에 넣어 버터를 만듭니다.")

add("직접 만드는 기계", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 유가공체험시설", "기계도 목장에서 설계합니다")}
 <div class="mach stepped">
  <figure><div class="pic"><video src="assets/video/d-sep_section.mp4" poster="assets/video/d-sep_section.jpg" muted playsinline loop preload="auto"></video></div><figcaption>크림 분리기 단면 3D</figcaption></figure>
  <figure><div class="pic"><video src="assets/video/d-sep_assembly.mp4" poster="assets/video/d-sep_assembly.jpg" muted playsinline loop preload="auto"></video></div><figcaption>크림 분리기 분해 · 조립</figcaption></figure>
  <figure><div class="pic"><video src="assets/video/d-churn.mp4" poster="assets/video/d-churn.jpg" muted playsinline loop preload="auto"></video></div><figcaption>버터 교반기 단면 3D</figcaption></figure>
  <figure><div class="pic"><video src="assets/video/d-vat.mp4" poster="assets/video/d-vat.jpg" muted playsinline loop preload="auto"></video></div><figcaption>요거트 · 치즈 자켓 통 3D</figcaption></figure></div>
 <div class="fac-facts"><span>부품 제작 도면 · 3D 파일까지</span><span>가공 공장에 맡겨 제작 예정</span><span>설계 · 검토 중</span></div></section>''',
    "작은 목장에 맞는 크기의 유가공 기계는 사기 어렵거나 너무 비쌉니다. 그래서 크림 분리기, 버터 교반기, 요거트와 치즈를 만드는 자켓 통은 목장에서 직접 설계하고 있습니다. 부품 하나하나의 제작 도면과 3D 파일까지 만들어서 가공 공장에 맡길 계획입니다. 아직 설계와 검토 중입니다.")

add("지금 모습", f'''<section class="paper fac">{head("지금 목장 · 2026년 10월 사진", "지금은 이 설비로 짜고 만듭니다")}
 <div class="now3 stepped">
  <figure><div class="pic"><img src="assets/dairy/now_IMG_7312.jpg" alt=""></div><figcaption>착유 파이프라인의 우유 항아리와 밀크펌프</figcaption></figure>
  <figure><div class="pic"><img src="assets/dairy/now_IMG_7308.jpg" alt=""></div><figcaption>펌프에서 냉각탱크로 가는 배관 (바꿀 자리)</figcaption></figure>
  <figure><div class="pic"><img src="assets/dairy/now_IMG_7311.jpg" alt=""></div><figcaption>지금 쓰는 스테인리스 탱크</figcaption></figure></div>
 <p class="fine" style="margin-top:18px">유가공체험시설은 아직 짓기 전입니다. 지금은 기존 착유장과 가공실에서 우유, 요거트, 치즈, 버터를 만듭니다.</p></section>''',
    "앞에서 보신 것은 계획이고, 이것이 지금 모습입니다. 지난 10월에 찍은 사진입니다. 착유 파이프라인은 중고 설비를 옮겨 와서 설치했고, 펌프에서 냉각탱크로 가는 구간은 아직 임시로 이어 두었습니다. 유가공체험시설은 아직 짓기 전이고, 지금은 기존 착유장과 가공실에서 만들고 있습니다. 있는 것부터 쓰면서 조금씩 바꿔 가고 있습니다.")

add("창고동", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "창고동")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/b-workshop.mp4" poster="assets/video/b-workshop.jpg" muted playsinline loop preload="auto"></video></div><figcaption>3D 모형. 돌 외벽에 차량문 세 칸</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/W-A01.jpg" alt=""></div><figcaption>평면도 (차고 3칸 · 관제센터실 · 공구 창고 · 목공실)</figcaption></figure></div>
 <div class="fac-facts"><span class="law">시행규칙 제2조 1호 · 창고 · 차고</span><span>황지동 287-71</span><span>10 × 30 m · 300㎡</span><span>공사 1단계</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "창고동은 가장 먼저 짓습니다. 10미터에 30미터, 300제곱미터입니다. 차고 세 칸, 공구 창고, 목공실, 목장을 지켜보는 관제센터실이 들어갑니다. 1호의 창고라 전용 없이 짓습니다.")

add("건초창고", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "건초창고")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/b-barn.mp4" poster="assets/video/b-barn.jpg" muted playsinline loop preload="auto"></video></div><figcaption>3D 모형. 큰 문으로 트랙터가 드나듭니다</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/B-A01.jpg" alt=""></div><figcaption>평면도 (건초 자리 두 칸 · 가운데 차량 통로)</figcaption></figure></div>
 <div class="fac-facts"><span class="law">시행규칙 제2조 1호 · 건초사</span><span>황지동 287-71</span><span>약 600㎡</span><span>공사 3단계</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "태백은 겨울이 여섯 달입니다. 그동안 먹일 건초를 쌓아 두는 건초창고입니다. 약 600제곱미터, 건초 자리 두 칸 사이로 트랙터가 지나갑니다. 1호의 건초사입니다.")

add("직원동", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "직원동")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/b-staff.mp4" poster="assets/video/b-staff.jpg" muted playsinline loop preload="auto"></video></div><figcaption>3D 모형. 2층 돌집</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/S-A02.jpg" alt=""></div><figcaption>1층 평면도 (다목적실 · 주방 · 숙소 · 탈의실)</figcaption></figure></div>
 <div class="fac-facts"><span class="law">시행규칙 제2조 1호 · 관리사</span><span>황지동 287-71</span><span>2층</span><span>공사 4단계</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "일하는 사람이 머물고 밥을 먹는 직원동입니다. 2층 돌집으로 1층에 식당을 겸한 다목적실과 주방, 2층에 숙소를 둡니다. 1호의 관리사로 계획했습니다.")

add("퇴비 부숙동", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "퇴비 부숙동")}
 <div class="fac-row"><figure><div class="pic r"><video src="assets/video/b-compost.mp4" poster="assets/video/b-compost.jpg" muted playsinline loop preload="auto"></video></div><figcaption>3D 모형. 지붕을 걷고 위에서 본 모습</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/T-A02.jpg" alt=""></div><figcaption>평면도 (갑산우사에서 밀어 넣고 서쪽으로 꺼냄)</figcaption></figure></div>
 <div class="fac-facts"><span class="law">시행규칙 제2조 1호 · 가축분뇨 처리시설</span><span>황지동 287-71</span><span>23 × 13 m · 299㎡</span><span>우사 남쪽 벽에 붙임</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "퇴비 부숙동입니다. 우사 남쪽 벽에 붙여 23미터에 13미터로 짓습니다. 우사에서 분뇨를 밀어 넣으면 기계가 뒤집으며 서쪽 끝으로 보내고, 거기서 트랙터로 꺼냅니다. 다 익은 퇴비는 다시 초지로 돌아갑니다. 1호의 가축분뇨 처리시설입니다.")

add("카페 겸 판매장", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "카페 겸 치즈 · 버터 판매장")}
 <div class="fac-row"><figure><div class="pic r"><img src="assets/plan/cafe_r2_1.jpg" alt=""></div><figcaption>3D 모형. 예수원 돌집 양식, 2층에서 순례길로</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/K-A02.jpg" alt=""></div><figcaption>1층 평면도 (유제품 판매장 · 주문 대기 홀 · 음료 제조)</figcaption></figure></div>
 <div class="fac-facts"><span class="law2">시행규칙 제2조 2호 다목 · 축산물 판매시설 · 간이매점</span><span>적각동 137-63</span><span>2층 + 다락</span><span>방문객 공간</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "방문하신 분을 맞는 곳은 생산공간과 떨어진 적각동 필지에 둡니다. 소가 있는 곳과 손님이 다니는 곳을 필지로 나눈 것은 방역 때문입니다. 1층에 우리 목장 유제품 판매장을 두고, 2층에서 전망대로 가는 순례길이 시작됩니다. 2호 다목의 축산물 판매시설과 간이매점으로 계획하고 있습니다. 여기서 조심할 점이 있습니다. 같은 카페라도 휴게음식점 영업을 하면 이야기가 달라질 수 있습니다. 그래서 무엇을 팔고 어떻게 영업할지를 인허가 협의 때 먼저 확인합니다.")

add("전망대", f'''<section class="paper fac">{head("무무목장 마스터플랜 · 초지법 시행규칙 제2조", "킹스베리 전망대")}
 <div class="fac-row"><figure><div class="pic r"><img src="assets/plan/lk_r3c_11.jpg" alt=""></div><figcaption>3D 모형. 1층은 소 대피사, 2층은 전망 공간</figcaption></figure>
 <figure><div class="pic p"><img src="assets/plan/L-A16.jpg" alt=""></div><figcaption>1층 · 2층 평면도</figcaption></figure></div>
 <div class="fac-facts"><span class="law2">시행규칙 제2조 2호 나목 · 축산경관시설 (조망)</span><span>황지동 287-68</span><span>9 × 15.5 m · 2층</span><span>해발 1,015 m</span><span>계획안 · 실측과 인허가 전</span></div></section>''',
    "순례길 끝, 해발 1,015미터에 킹스베리 전망대를 둡니다. 1층은 눈비가 올 때 소가 피하는 대피사이고, 2층은 사람이 앉아 산을 바라보는 공간입니다. 아래는 소, 위는 사람입니다. 2호 나목의 축산경관시설, 조망 시설로 계획합니다.")

add("초지 위의 일은 초지법", f'''<section class="ink center">
 <div class="kicker light">제가 배운 것</div>
 <div class="quote">초지 위의 일은<br><b class="hl" style="color:var(--b3)">초지법</b>이 기준입니다<small>내 땅이 어떤 법 아래 있는지 아는 것이 첫걸음</small></div>
 {frieze(SKY_RUN, "sky bottom")}</section>''',
    "제가 배운 것은 이것입니다. 초지 위의 일은 초지법이 기준입니다. 농지법이나 산지관리법에는 전용 없이 가공 체험과 판매 시설을 둘 수 있게 한 조항은 없는 것으로 압니다. 그 대신 앞서 말씀드린 전용 신고라는 길이 있습니다. 사장님들의 땅은 대부분 농지나 산지일 겁니다. 저처럼 초지인 경우는 드뭅니다. 어떤 땅이든, 내 땅이 어떤 법 아래 있는지 아는 것이 6차산업의 첫걸음이라고 생각합니다.")

add("세 법 한눈에 비교", f'''<section class="paper cmp-wrap">{head("농지 · 산지 · 초지", "내 땅에서 카페·판매장·가공장, 어디까지 되나")}
 <table class="cmp">
  <thead><tr><th>땅</th><th>전용</th><th>농촌 카페<small>(휴게음식점·제과점)</small></th><th>판매장</th><th>가공·체험 시설</th></tr></thead>
  <tbody>
   <tr class="cg"><th>초지<small>초지조성허가 받은 땅</small></th><td><b>불요</b> · 부대시설이면<small>그 밖은 초지전용 (법 §23)</small></td><td><b>○</b> 체험·간이휴게시설 안에서<small>건물 용도·영업 시설은 건축법이 정함</small></td><td><b>○</b> 축산물 판매시설</td><td><b>○</b> 유제품·육류·알류 가공 체험</td></tr>
   <tr class="cg sub"><td colspan="5">축산업 허가·등록 농장에 딸린 것, 체험·경관·휴게 시설 합계 1,000㎡ 이하 (시행규칙 §2 2호, 장관 고시) · 구조물 설치는 시장·군수 허가 (법 §21①)</td></tr>
   <tr><th>농지 · 농업진흥구역</th><td>허가 (§34)<small>가공시설·농업인 주택은 신고 (§35)</small></td><td><b>○</b> 농업인·농업법인<small>자기 농산물 원료 · 체험객 대상 · 부지 1천㎡ 미만</small></td><td><b>○</b> 자기 농산물·가공품<small>체험 연계 1천㎡ 미만</small></td><td><b>○</b> 국내산 가공시설<small>부지 3만㎡ 미만 (영 §29②)</small></td></tr>
   <tr><th>농지 · 농업보호구역</th><td>허가 (§34) · 신고 (§35)</td><td><b>○</b> 진흥구역과 같은 조건<small>법 §32②1 · 일반음식점은 ✕</small></td><td><b>○</b> 소매점 1천㎡ 미만<small>영 §30②</small></td><td><b>○</b> 진흥구역 기준 + 관광농원<small>3만㎡ 미만 (영 §30①)</small></td></tr>
   <tr><th>농지 · 진흥지역 밖</th><td>허가 (§34) · 신고 (§35)</td><td colspan="3">용도지역이 정합니다 · 계획관리 <b>○</b> · 생산관리 <b>조례</b> · 보전관리·농림 <b>✕</b> (국토계획법 시행령 별표 18~21)</td></tr>
   <tr class="cb"><th>산지 · 임업용산지</th><td>허가 (§14)<small>창고·가공시설은 신고 (§15)</small></td><td><b>✕</b><small>관광농원 3만㎡ 미만으로만</small></td><td><b>✕</b><small>관광농원 안에서</small></td><td><b>○</b> 농림어업인 가공·창고<small>3천㎡ 미만 (영 §12⑤)</small></td></tr>
   <tr class="cb"><th>산지 · 공익용산지</th><td>허가 (§14)</td><td><b>✕</b></td><td><b>✕</b></td><td><b>✕</b><small>주택 등만 (§12②)</small></td></tr>
   <tr class="cb"><th>산지 · 준보전산지</th><td>허가 (§14) · 신고 (§15)</td><td colspan="3">산지관리법 제한 없음, 용도지역이 정합니다 (위 진흥지역 밖 농지와 같음)</td></tr>
  </tbody>
 </table>
 <p class="fine">농촌 카페: 농지법 시행령 제29조제7항제8호나목2) (2026. 7. 28. 개정). 참고용입니다. 내기 전에 현행 조문을 다시 확인하십시오.</p></section>''',
    "이 표 한 장으로 정리해 보겠습니다. 위에서부터 초지, 농지, 산지입니다. 초지는 시행규칙 제2조의 부대시설이면 전용 없이 둡니다. 축산물 판매장, 간이매점, 유제품 가공 체험시설까지 들어 있습니다. 다만 축산업 허가나 등록을 한 농장에 딸린 것이어야 하고, 체험·경관·휴게 시설을 합쳐 1,000제곱미터 이하입니다. 초지법은 이런 체험·판매 시설을 둘 수 있다는 범위를 정하고, 구체적인 건물 용도와 영업에 필요한 시설은 건축법에서 따집니다. 농지는 올해 바뀐 것이 있습니다. 7월 28일 농지법 시행령이 고쳐져서, 농업진흥구역에서도 농업인이나 농업법인이 자기가 기른 농산물로 음료나 빵을 만들어 체험하러 온 손님께 파는 농촌 카페를 부지 1천 제곱미터 미만으로 할 수 있게 됐습니다. 농업보호구역은 진흥구역에서 되는 것이 그대로 되니 같은 조건으로 됩니다. 다만 농지 위에 짓는 것이라 농지전용은 받아야 합니다. 진흥지역 밖 농지와 준보전산지는 용도지역이 정합니다. 계획관리지역이면 카페가 원칙적으로 되고, 생산관리지역은 시군 조례에 따르고, 보전관리지역과 농림지역은 휴게음식점이 빠져 있습니다. 보전산지는 엄격합니다. 임업용산지는 농림어업인의 가공시설과 창고는 되지만, 카페와 판매장은 관광농원으로 가야 하고, 공익용산지는 거의 안 됩니다. 내 땅이 이 표의 어느 줄인지부터 찾아보십시오.")

# ── 4. 초지협회 ──
add("4장 · 혼자서는 안 되는 일", divider("04", "혼자서는<br>안 되는 일", "법을 현실로 만드는 한국초지협회", LAND_GRID, "land"),
    "네 번째 이야기입니다. 법을 찾았다고 끝이 아니었습니다.")

add("법이 있어도 현장은", f'''<section class="paper">{head("법이 있어도", "현장에서는 그 법이<br>잘 쓰이지 않습니다")}
 <div class="vs">
  <div class="bad"><div class="lab">담당자도 잘 모릅니다</div><h3>초지법을 다루는 일이 드뭅니다</h3><p>초지는 많지 않고 담당자는 자주 바뀝니다. 조문을 들고 가도 처음 보는 경우가 많습니다.</p></div>
  <div class="bad"><div class="lab">근거가 비어 있기도 합니다</div><h3>예: 경관보전직불금</h3><p>초지가 '조건불리지역'인지 따지는데, 그 지역 목록의 근거를 공개 자료에서 찾기 어렵습니다.</p></div>
 </div>
 <div class="result warn">목장 하나가 법령을 찾아 읽고 정리해서 건의하기는 너무 어렵습니다. 소는 하루도 쉬지 않습니다</div>{frieze(FARM_RUN)}</section>''',
    "법을 찾았다고 끝이 아니었습니다. 초지는 많지 않고, 담당 공무원은 자주 바뀝니다. 조문을 들고 가도 처음 본다는 분이 많습니다. 근거가 비어 있는 곳도 있습니다. 예를 들어 경관보전직불금은 그 초지가 조건불리지역인지를 따지는데, 그 지역 목록이 어디에 근거하는지 공개 자료로는 찾기가 어렵습니다. 목장 하나가 이런 걸 다 찾아 읽고 정리해서 건의하기는 정말 어렵습니다. 소는 하루도 쉬지 않으니까요.")

add("한국초지협회", f'''<section class="paper"><div class="twocol"><div>{head("2026년 5월 창립", "그래서 목장들이<br>모였습니다")}
 <p class="lead">키우는 가축도 규모도 다르지만, <b>산지 초지라는 같은 땅</b> 위에 있다는 점으로 한 곳씩 찾아가 뵙고 뜻을 모았습니다.</p>
 <p class="lead" style="margin-top:26px">소, 양, 산양을 키우는 대관령·태백·칠곡의 산지 초지 목장들이 함께합니다.</p>
 <p class="fine">2026년 5월 창립 · 사단법인 설립허가 준비 중</p></div>
 <div style="display:flex;align-items:center;justify-content:center"><img src="{PH}kga_color.png" alt="" style="width:90%"></div></div>{frieze(FARM_RUN)}</section>''',
    "그래서 2025년부터 목장들을 설득해 함께 협회를 만들었습니다. 올해 5월 한국초지협회를 개최하고 현재는 강원도를 중심으로 평창 대관령, 태백, 칠곡의 산지 초지 목장들이 함께하고 있습니다. 소, 양, 산양으로 키우는 가축도 다르고 규모도 크게 다릅니다. 그래도 초지라는 땅 위에서 목장을 운영하고 있다는 공통점 하나로 한 곳씩 찾아가 뵙고 뜻을 모았습니다. 지금은 사단법인 설립허가를 준비하고 있습니다.")

add("협회로 하는 일", f'''<section class="paper">{head("협회라는 틀 위에서", "혼자서는 못 하던 일을 합니다")}
 <div class="gates">
  <div><div><b>주무관청·관련 기관과 인허가 협의</b><span>초지 위 시설과 쓰임에 필요한 인허가를 목장 하나가 아니라 협회 이름으로 협의합니다</span></div></div>
  <div><div><b>회원 목장 안내서</b><span>경관보전직불금처럼 복잡한 신청을 회원이 따라 할 수 있게 정리합니다</span></div></div>
  <div><div><b>제도 건의</b><span>현장에서 막히는 곳을 근거와 함께 모아 정부에 건의합니다</span></div></div>
  <div><div><b>2027년 연구</b><span>초지 위 시설과 건축법을 잇는 연구를 계획했습니다</span></div></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "협회라는 틀이 생기니 혼자서는 못 하던 일을 할 수 있게 됐습니다. 첫째, 주무관청과 관련 기관과의 인허가 협의입니다. 초지 위 시설과 쓰임에 필요한 인허가를, 목장 하나가 아니라 협회 이름으로 이야기합니다. 둘째, 경관보전직불금 같은 복잡한 신청을 회원 목장이 따라 할 수 있게 안내서로 정리했습니다. 셋째, 현장에서 막히는 곳을 근거와 함께 모아 건의합니다. 그리고 내년에는 초지 위 시설과 건축법을 잇는 연구를 하기로 계획했습니다. 법이 종이에만 있지 않고 현장에서 쓰이게 만드는 일입니다.")

# ── 5. 사장님들께 ──
add("5장 · 사장님들께", divider("05", "사장님들께<br>드리는 말씀", "내일부터 해 볼 수 있는 일", SKY_GRID, "sky"),
    "마지막으로 사장님들께 드리고 싶은 말씀입니다.")

add("다섯 가지", f'''<section class="paper">{head("내일부터", "다섯 가지를 해 보십시오")}
 <div class="tt stepped">
  <div><span class="t">01</span><b>내 땅이 농지·산지·초지 중 무엇인지</b><span class="o">토지이용계획확인서, 지목과 실제 쓰임, 예전에 받은 허가</span></div>
  <div><span class="t">02</span><b>법령 원문을 직접 읽기</b><span class="o">법·시행령·시행규칙·별표까지 국가법령정보센터에서</span></div>
  <div><span class="t">03</span><b>그 법 안에서 전용으로 풀어내기</b><span class="o">농지전용·산지전용·초지전용, 인증은 지원사업에 쓰기</span></div>
  <div><span class="t">04</span><b>연대의 힘</b><span class="o">혼자 건의하지 말고 근거를 모아 함께</span></div>
  <div><span class="t">05</span><b>기록 남기기</b><span class="o">공문, 회신, 민원 번호, 통화한 날과 담당자</span></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "다섯 가지를 말씀드리겠습니다. 첫째, 내 땅이 농지인지 산지인지 초지인지부터 보십시오. 토지이용계획확인서를 떼어 보고, 지목과 실제 쓰임이 같은지, 예전에 받은 허가가 있는지 보십시오. 둘째, 법령 원문을 직접 읽으십시오. 법만이 아니라 시행령, 시행규칙, 별표까지 보셔야 합니다. 정말 중요한 내용이 시행규칙 별표에 있는 경우가 많습니다. 셋째, 그 법 안에서 전용으로 푸십시오. 농지면 농지전용, 산지면 산지전용입니다. 인증은 지원사업을 신청할 때 쓰시면 됩니다. 넷째, 같은 이해관계가 있는 주체들을 모아 연대하십시오. 다섯째, 기록을 남기십시오. 공문, 회신, 민원 번호, 통화한 날과 담당자 이름까지 적어 두시면 나중에 그게 힘이 됩니다.")

add("덧붙여 · AI와 법 읽기", f'''<section class="paper">{head("덧붙여 · 법령 원문 읽기가 어려우시면", "저는 AI 에이전트 팀과<br>함께 읽습니다")}
 <div class="chain stepped">
  <div class="who">{face("baruch")}<b>바룩</b><em>작성</em><span>관청에 낼 신청서·신고서 초안을 씁니다</span></div><i>→</i>
  <div class="who">{face("shaphan")}<b>사반</b><em>대조</em><span>법령 원문, 받은 서류와 한 글자씩 맞춰 봅니다</span></div><i>→</i>
  <div class="who">{face("nathan")}<b>나단</b><em>반대편</em><span>접수 공무원 자리에서 읽고 반려될 곳을 찾습니다</span></div><i>→</i>
  <div class="who person"><div class="ppl">🧑‍🌾</div><b>사람</b><em>제출</em><span>법 해석의 결론과 제출은 사람이 합니다</span></div>
 </div>
 <p class="fine">2026년 11월 23일, 이 검사 단계가 이미 5일 전에 수리된 신고를 다시 내려던 서류를 막았습니다.</p>{frieze(FARM_RUN)}</section>''',
    "덧붙여 하나만 말씀드리겠습니다. 법령 원문 읽기가 어렵다는 말씀을 많이 듣습니다. 저는 AI 에이전트 팀과 함께 읽습니다. 한 에이전트가 서류 초안을 쓰면, 다른 에이전트가 법령 원문과 대조하고, 또 다른 에이전트가 접수하는 공무원 자리에서 반려될 곳을 찾습니다. 11월 23일에는 이 검사가, 이미 수리된 신고를 다시 내려던 서류를 막았습니다. 송길영 작가가 『수고인류』에서 말하듯, 찾고 대조하는 일은 AI에게 맡기고, 사람을 만나고 설득하는 수고는 제가 합니다. 법 해석의 결론과 제출도 사람이 합니다. 오늘 말씀드린 초지협회는 그 수고로 만들었습니다.")

add("맺음말", f'''<section class="ink center">
 <div class="quote">인증을 받았다면,<br>다음은 내 땅이 어떤 법 아래 있는지 보십시오.<br>혼자 어려우면 같은 땅끼리 모이십시오.</div>
 {frieze(LAND_RUN)}</section>''',
    "정리하겠습니다. 6차산업 인증은 지원사업을 신청할 때 쓰시면 됩니다. 그런데 무엇을 지을 수 있고 무엇을 팔 수 있는지는 내 땅에 걸린 법이 정합니다. 처음에 떠올리신 가장 막힌 일이 어떤 땅, 어떤 법 아래 있는지부터 찾아보십시오. 혼자 어려우시면 같은 처지의 사장님들과 함께 하십시오. 저희도 그렇게 초지협회를 만들었습니다.")

add("묻고 답하기", f'''<section class="cover" style="background-image:linear-gradient(180deg,rgba(20,44,32,.15) 20%,rgba(20,44,32,.92) 75%),url({PH}autumn.jpg)">{bgv("maebong-pasture-drone", "autumn")}<div class="bgshade" style="background:linear-gradient(180deg,rgba(20,44,32,.15) 20%,rgba(20,44,32,.92) 75%)"></div>
 <div class="cover-text"><h1>고맙습니다</h1><p class="sub">묻고 답하기 20분 · 12:00 식사</p>
 <p class="by"><b>{SPEAKER}</b><span>moomooranch.net · choji.org</span></p></div>
 <div class="qrpanel">
  <div class="qr-head"><img src="assets/qr_baruch.svg" alt=""><div><em>QR을 찍어 두셨다가 컴퓨터에서</em><h3>바룩</h3><p>서류를 직접 내도록 돕는 AI 에이전트 · 무료</p></div></div>
  <ol class="qsteps">
   <li><b>컴퓨터로 Claude 열기</b>claude.ai 또는 Claude 데스크톱 앱 (무료 요금제도 됩니다)</li>
   <li><b>커넥터 추가</b>설정 → 커넥터 → 추가 → 커스텀에 주소 붙여 넣기<br><code>baruch-ebon.vercel.app/mcp</code></li>
   <li><b>말로 묻기</b>"바룩으로 도와줘. 우리 땅에 가공장을 지을 수 있나요?"<br>한 번 연결하면 휴대폰 Claude 앱에서도 씁니다</li>
  </ol>
  <p class="qfine">ChatGPT는 유료 요금제의 웹에서만 연결됩니다. 법률 자문이 아닙니다. 내기 전에 현행 조문과 관청 안내를 확인하십시오.</p>
  <div class="qr-deck"><img src="assets/qr_deck.svg" alt=""><span>오늘 발표 화면 다시 보기</span></div>
 </div></section>
 <div class="cover-band">{frieze(LAND_RUN, "land")}</div>''',
    "들어 주셔서 고맙습니다. 이제 20분 동안 묻고 답하겠습니다. 처음에 떠올리신 가장 막힌 일을 말씀해 주시면, 그 일이 어떤 법 아래 있는지 같이 찾아보겠습니다. 사업마다 사정이 다른 이야기는 점심 자리에서 더 나눠도 좋습니다. 오늘 화면은 이 주소에서 다시 보실 수 있습니다. 오른쪽 QR은 제가 만든 바룩이라는 에이전트입니다. 법무사나 행정사 없이 서류를 직접 내실 수 있게 절차와 서식을 찾고, 내기 전에 두 번 더 봐 줍니다. 연결은 컴퓨터에서 한 번만 하시면 됩니다. Claude 설정의 커넥터에 주소 하나를 넣으면 되고, 무료 요금제로도 됩니다. 한 번 연결해 두시면 휴대폰 Claude 앱에서도 쓰실 수 있습니다. 지금 QR을 찍어 두시고 집에 가셔서 연결해 보십시오. 오늘은 제 컴퓨터로 한 분의 막힌 일을 직접 물어보면서 보여 드리겠습니다. 다만 법률 자문은 아니니, 내기 전에는 꼭 현행 조문과 관청에 확인하십시오.")
