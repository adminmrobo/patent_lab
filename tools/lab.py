# -*- coding: utf-8 -*-
"""특허 연구실 해설 페이지 공용 틀 (ai-lab-explainer-plain 1.6 규칙)
각 페이지 내용은 tools/pages/pNN.py 의 PAGE 사전에 담고, build.py 가 이 틀로 index.html 을 만든다."""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
def vendor(n):
    return open(os.path.join(HERE, 'vendor', n), encoding='utf-8').read()

AUTHOR = '안상선'
AUTHOR_SITE = 'https://adminmrobo.github.io/who_am_i/who_am_i.html'
AFFIL = '(주)M-Robo 대표'
SERIES = '특허 연구실 — 주판봇과 초파리의 특허 만담'

NAMES = {
    'doc': '박사 (진행)', 'asst': '하루', 'fly': '초파리 연구원', 'robo': '주판봇',
    'sia': '시아', 'moa': '모아', 'x1': '방청객 X1', 'x2': '방청객 X2', 'x3': '방청객 X3',
}

def esc(s):
    return html.escape(s, quote=True)

# ── 작은 부품 ──────────────────────────────────────────
def say(who, mood, text, name=None):
    return ('<div class="say" data-who="%s"><img class="who" data-who="%s" data-mood="%s" alt="" aria-hidden="true">'
            '<div><b class="name">%s</b><p>%s</p></div></div>') % (who, who, mood, name or NAMES[who], text)

def talk(lines, cls='talk'):
    return '<div class="%s">%s</div>' % (cls, ''.join(say(*l) for l in lines))

def box(cls, title, body):
    return '<div class="%s"><h4>%s</h4>%s</div>' % (cls, title, body)

def why_math(why, math):
    """왼쪽: 왜 이 방법을 쓰나 / 오른쪽: 수학 수식을 어려워하는 조수가 대신 물어봅니다"""
    return ('<div class="wm"><div class="why"><h4>왜 이 방법을 쓰나</h4>%s</div>'
            '<div class="mbox"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4>%s</div></div>') % (why, math)

def pair(daily, field, field_title):
    return ('<div class="pair"><div class="pc"><span class="tag fly">일상으로 치면</span><p>%s</p></div>'
            '<div class="pc"><span class="tag nn">%s</span><p>%s</p></div></div>') % (daily, field_title, field)

def explain(title, body):
    return '<div class="explain"><h4>%s</h4>%s</div>' % (title, body)

def lim(body):
    return '<div class="lim"><h4>이 단계의 한계</h4><p>%s</p></div>' % body

def aicheck(body):
    return '<div class="aicheck"><h4>AI 판단 코너 — 결과를 그대로 믿어도 될까?</h4>%s</div>' % body

def quiz(qid):
    return '<div class="quiz" data-quiz="%s"></div>' % qid

def code(lines):
    """교안의 코드로 보면 (몰라도 됩니다)"""
    rows = ''.join('<li><code>%s</code><span>%s</span></li>' % (esc(c), t) for c, t in lines)
    return '<details class="codefold"><summary>파이썬 코드로 보면 (몰라도 됩니다)</summary><ul>%s</ul></details>' % rows

def jt(word, tip):
    return '<span class="jt" tabindex="0" data-tip="%s">%s</span>' % (esc(tip), word)

def step(sid, n, title, tag, body):
    return ('<section class="level" id="%s"><div class="lvhead"><span class="hex">%s</span><div><h2>%s</h2>'
            '<span class="ltag">%s</span></div></div>%s</section>') % (sid, n, title, tag, body)

def panel(pid, title, ctrl, canvas_h=320, extra='', aria='', kpis=None):
    k = ''
    if kpis:
        k = '<div class="kpis">' + ''.join('<div class="kpi %s"><b id="%s">–</b><span>%s</span></div>' % (c, i, l) for i, l, c in kpis) + '</div>'
    return ('<div class="panel" id="%s"><div class="ptitle">%s</div><div class="ctrl">%s</div>%s'
            '<div class="cwrap"><canvas class="wide" id="%s_cv" data-h="%d" role="img" aria-label="%s"></canvas></div>%s'
            '<div class="insight" id="%s_say" aria-live="polite"></div></div>') % (pid, title, ctrl, k, pid, canvas_h, esc(aria or title), extra, pid)

def btn(label, cls='', attrs=''):
    return '<button type="button" class="bt %s" %s>%s</button>' % (cls, attrs, label)

def rng_in(iid, label, mn, mx, val, stp=1, unit=''):
    return ('<div class="group"><span class="glabel">%s</span><input type="range" id="%s" min="%s" max="%s" value="%s" step="%s">'
            '<span class="val" id="%s_v">%s%s</span></div>') % (label, iid, mn, mx, val, stp, iid, val, unit)

def stage(sid, h=300):
    return ('<div class="stage" id="%s"><div class="cwrap"><canvas class="wide stagecv" data-h="%d" role="img" aria-label="만담 무대: 주판봇과 초파리 연구원, 아래에 방청객 X1~X3"></canvas></div>'
            '<div class="stline" aria-live="polite"></div><div class="ctrl"><button type="button" class="bt st-prev">◀ 앞 대사</button>'
            '<button type="button" class="bt primary st-play" aria-pressed="true">⏸ 멈춤</button><button type="button" class="bt st-next">다음 대사 ▶</button>'
            '<span class="val st-count"></span></div></div>') % (sid, h)

# ── 페이지 조립 ────────────────────────────────────────
CSS = r"""
:root{--bg:#ffffff;--panel:#f6f8fa;--panel2:#eef2f6;--rule:#d5dbe2;--text:#16212b;--muted:#5b6874;
--stain:#9b3fb5;--gfp:#13733a;--eye:#c9302c;--amber:#a35c00;--info:#1e55c8;
--stain-soft:#f6ecfa;--gfp-soft:#e7f5ec;--eye-soft:#fcebea;--amber-soft:#fdf3e1;--info-soft:#e6eefb;
--c-doc:#7a3fd6;--c-asst:#c42a6e;--c-fly:#c93030;--c-robo:#0b7a86;--c-sia:#5a5a6e;--c-moa:#93651a;--c-x:#3d3550;
--accent:#13733a;color-scheme:light}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.8 "IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;word-break:keep-all;overflow-x:hidden}
h1,h2,h3,h4,p,li,td,th{word-break:keep-all}
a{color:var(--info)}
nav.top{position:fixed;top:0;left:0;right:0;height:54px;z-index:50;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--rule);display:flex;align-items:center;gap:6px;padding:0 14px;overflow-x:auto;white-space:nowrap}
nav.top b{margin-right:8px;font-size:15px}nav.top a{color:var(--muted);text-decoration:none;font-size:14px;padding:4px 8px;border-radius:6px}nav.top a:hover{background:var(--panel2);color:var(--text)}
#prog{position:fixed;top:54px;left:0;height:3px;background:var(--accent);width:0;z-index:51}
main{max-width:1080px;margin:0 auto;padding:0 20px}
header.hero{padding:86px 0 24px;position:relative}
header.hero::before{content:"";position:absolute;right:0;top:40px;width:min(420px,70%);height:320px;background:radial-gradient(circle at 70% 30%,rgba(19,115,58,.10),transparent 65%);pointer-events:none}
.kicker{font-size:14px;color:var(--muted);font-weight:500}
h1{font-size:clamp(30px,5vw,52px);line-height:1.25;margin:6px 0 10px}
h2{font-size:clamp(23px,3vw,32px);line-height:1.35;margin:0}
h3{font-size:19px;margin:28px 0 8px}h4{margin:0 0 8px;font-size:16px}
.sub{font-size:18px;color:var(--muted);margin:0 0 14px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.chip{font-size:13px;border:1px solid var(--rule);background:var(--panel);border-radius:999px;padding:3px 10px}
.chip.g{background:var(--gfp-soft);border-color:#b8dcc4;color:var(--gfp)}.chip.a{background:var(--amber-soft);border-color:#ecd3a5;color:var(--amber)}
.chip.i{background:var(--info-soft);border-color:#bccdf0;color:var(--info)}
section.level{padding:44px 0 44px;border-top:1px solid var(--rule);margin-top:44px}
.lvhead{display:flex;gap:14px;align-items:center;margin-bottom:16px}
.hex{flex:0 0 auto;width:46px;height:52px;display:grid;place-items:center;background:var(--accent);color:#fff;font-weight:700;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)}
.ltag{display:inline-block;margin-top:4px;font-size:13px;color:var(--muted);background:var(--panel2);border-radius:6px;padding:1px 8px}
.panel{background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:16px 18px;margin:18px 0;box-shadow:0 1px 2px rgba(22,33,43,.06)}
.ptitle{color:var(--info);font-weight:700;margin-bottom:8px}
.ctrl{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:8px 0}
.group{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.glabel{font-size:14px;color:var(--muted)}
.val{font-variant-numeric:tabular-nums;font-size:14px;min-width:42px;font-weight:600}
.bt{font:inherit;font-size:14px;border:1px solid var(--rule);background:#fff;color:var(--text);border-radius:8px;padding:5px 12px;cursor:pointer}
.bt:hover{background:var(--panel2)}.bt.primary,.bt[aria-pressed="true"].tog{background:var(--gfp);border-color:var(--gfp);color:#fff}
input[type=range]{accent-color:var(--gfp);width:150px}
:focus-visible{outline:3px solid #e8b100;outline-offset:2px}
.cwrap{overflow-x:auto;margin:8px 0}canvas.wide{display:block;width:100%;min-width:680px;background:#fff;border:1px solid var(--rule);border-radius:10px;touch-action:pan-y}
.stage canvas.wide{min-width:0}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:10px 0}
.kpi{background:#fff;border:1px solid var(--rule);border-radius:10px;padding:8px 12px}.kpi b{display:block;font-size:22px;font-variant-numeric:tabular-nums}.kpi span{font-size:13px;color:var(--muted);overflow-wrap:anywhere}
.kpi.g b{color:var(--gfp)}.kpi.m b{color:var(--stain)}.kpi.r b{color:var(--eye)}.kpi.a b{color:var(--amber)}
.insight{background:#fff;border-left:4px solid var(--info);border-radius:6px;padding:8px 12px;margin-top:8px;font-size:15px;min-height:1.8em}
.say{display:flex;gap:12px;align-items:flex-start;margin:10px 0}
.say img.who{width:64px;height:64px;flex:0 0 64px;border-radius:12px;border:2px solid var(--rule);background:#fff;object-fit:contain}
.say .name{font-size:14px}.say p{margin:2px 0 0;background:#fff;border:1px solid var(--rule);border-radius:4px 14px 14px 14px;padding:8px 12px}
.say[data-who=doc] img{border-color:var(--c-doc)}.say[data-who=doc] .name{color:var(--c-doc)}
.say[data-who=asst] img{border-color:var(--c-asst)}.say[data-who=asst] .name{color:var(--c-asst)}
.say[data-who=fly] img{border-color:var(--c-fly)}.say[data-who=fly] .name{color:var(--c-fly)}
.say[data-who=robo] img{border-color:var(--c-robo)}.say[data-who=robo] .name{color:var(--c-robo)}
.say[data-who=sia] img{border-color:var(--c-sia)}.say[data-who=sia] .name{color:var(--c-sia)}
.say[data-who=moa] img{border-color:var(--c-moa)}.say[data-who=moa] .name{color:var(--c-moa)}
.say[data-who^=x] img{border-color:var(--c-x)}.say[data-who^=x] .name{color:var(--c-x)}
.talk{background:var(--panel);border:1px dashed var(--rule);border-radius:12px;padding:8px 14px;margin:16px 0}
.talk::before{content:"무대 위 만담";display:block;font-size:12px;color:var(--muted);font-weight:700;letter-spacing:.05em}
.wm{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:16px 0}
.why,.mbox{border:1px solid var(--rule);border-radius:12px;padding:18px 20px;background:#fff}
.why{border-top:4px solid var(--gfp)}.why h4{color:var(--gfp)}.mbox{border-top:4px solid var(--c-asst)}.mbox h4{color:var(--c-asst)}
.why p,.mbox p{margin:6px 0}
.easy{background:var(--gfp-soft);border-radius:8px;padding:6px 10px;font-size:15px}
.eq{font-variant-numeric:tabular-nums;background:var(--panel);border:1px solid var(--rule);border-radius:8px;padding:8px 12px;margin:8px 0;font-weight:600;overflow-x:auto}
.eq b{color:var(--gfp)}.eq em{color:var(--stain);font-style:normal}.eq i{color:var(--amber);font-style:normal}
table.tb{border-collapse:collapse;width:100%;font-size:14px;margin:8px 0}table.tb th,table.tb td{border:1px solid var(--rule);padding:5px 8px;text-align:left;vertical-align:top}table.tb th{background:var(--panel2)}
.tw{overflow-x:auto}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0}
.pc{border:1px solid var(--rule);border-radius:12px;padding:12px 16px;background:#fff}.pc p{margin:6px 0 0}
.tag{font-size:13px;font-weight:700;border-radius:6px;padding:2px 8px}.tag.fly{background:var(--eye-soft);color:var(--eye)}.tag.nn{background:var(--stain-soft);color:var(--stain)}
.explain{background:var(--amber-soft);border-left:4px solid var(--amber);border-radius:8px;padding:12px 16px;margin:14px 0}.explain h4{color:var(--amber)}
.explain p{margin:10px 0}
.lim{background:var(--eye-soft);border-left:4px solid var(--eye);border-radius:8px;padding:10px 16px;margin:14px 0}.lim h4{color:var(--eye)}.lim p{margin:4px 0}
.aicheck{background:var(--info-soft);border:1px solid #bccdf0;border-radius:10px;padding:12px 16px;margin:14px 0}.aicheck h4{color:var(--info)}
.three{background:var(--gfp-soft);border:1px solid #b8dcc4;border-radius:14px;padding:16px 20px;margin:20px 0}
.three h3{margin:0 0 6px;color:var(--gfp)}.three ol{margin:6px 0 6px 0;padding-left:22px}
.cast{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:14px 0}
.ccard{display:flex;gap:10px;align-items:center;border:1px solid var(--rule);border-radius:12px;padding:10px;background:#fff}
.ccard img{width:56px;height:56px;object-fit:contain}.ccard b{display:block}.ccard span{font-size:13px;color:var(--muted);line-height:1.5}
.flow{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:10px 0}.flow span.s{border:1px solid var(--rule);border-radius:999px;padding:3px 12px;font-size:14px;background:#fff;cursor:pointer}
.flow span.s.on{background:var(--gfp);color:#fff;border-color:var(--gfp)}.flow span.s.done{background:var(--gfp-soft);border-color:#b8dcc4}
.flow i{color:var(--muted);font-style:normal}
.claimmap{display:grid;grid-template-columns:1fr;gap:8px}
.cl{border:1px solid var(--rule);border-radius:10px;padding:8px 12px;background:#fff;display:flex;gap:10px;align-items:flex-start}
.cl b{flex:0 0 auto;color:var(--info)}.cl a{font-size:13px;margin-left:auto;flex:0 0 auto}
.duel{border:2px solid var(--rule);border-radius:14px;padding:16px;background:#fff}
.duelhead{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;align-items:center;text-align:center}
.duelhead img{width:96px;height:96px;object-fit:contain}.duelhead .vs{font-weight:700;font-size:28px;color:var(--eye)}

.verdict{margin-top:12px;border-radius:10px;padding:10px 14px;background:var(--panel2);font-weight:600;min-height:2em}
.score{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}.score div{border:1px solid var(--rule);border-radius:10px;padding:8px;text-align:center}.score b{font-size:26px;display:block;font-variant-numeric:tabular-nums}
.quiz{background:var(--info-soft);border:1px solid #bccdf0;border-radius:12px;padding:12px 16px;margin:16px 0}
.quiz .q{font-weight:600;color:var(--info)}.quiz .opts{display:flex;flex-direction:column;gap:6px;margin:8px 0}
.quiz .opts button{text-align:left}.quiz .opts button.ok{background:var(--gfp-soft);border-color:var(--gfp)}.quiz .opts button.no{background:var(--eye-soft);border-color:var(--eye)}
.quiz .why{display:none;border:0;padding:4px 0;background:none}.quiz.done .why{display:block}
.codefold{border:1px solid var(--rule);border-radius:10px;padding:8px 14px;margin:12px 0;background:#fff}.codefold summary{cursor:pointer;color:var(--muted);font-size:14px}
.codefold ul{list-style:none;padding:0;margin:8px 0}.codefold li{display:flex;flex-wrap:wrap;gap:4px 12px;padding:4px 0;border-bottom:1px dashed var(--rule)}.codefold code{font-size:13px;background:var(--panel2);padding:1px 6px;border-radius:4px}.codefold li span{font-size:14px;color:var(--muted)}
.jt{border-bottom:2px dotted var(--amber);cursor:help}
#tip{position:absolute;z-index:60;max-width:300px;background:#fff;border:1px solid var(--amber);border-radius:10px;padding:8px 12px;font-size:14px;box-shadow:0 2px 8px rgba(22,33,43,.12);display:none;line-height:1.6}
.stage{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:10px 12px;margin:16px 0}
.stline{min-height:76px;margin:6px 0}
.stline .say{margin:4px 0}
.note{font-size:13px;color:var(--muted)}
figure.cover,figure.scene{margin:0 0 16px}figure.cover img,figure.scene img{width:100%;height:auto;display:block;border-radius:14px;border:1px solid var(--rule)}figure.scene{max-width:720px;margin:0 auto 16px}
.stamp{display:inline-block;font-size:12px;color:var(--amber);border:1px solid var(--amber);border-radius:4px;padding:0 6px;margin-left:6px}
.twocol{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.art{background:#fff;border:1px solid var(--rule);border-radius:10px;padding:12px 16px;min-height:120px;font-size:15px}
.art h5{margin:0 0 6px;font-size:17px}
.mono{font-variant-numeric:tabular-nums}
footer{border-top:1px solid var(--rule);margin-top:60px;padding:24px 0 60px;color:var(--muted);font-size:14px}
.spacer{height:10px}
@media(max-width:860px){.wm,.pair,.twocol{grid-template-columns:1fr}.cast{grid-template-columns:1fr 1fr}.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.cast{grid-template-columns:1fr}main{padding:0 14px}section.level{padding:32px 0;margin-top:32px}.say img.who{width:52px;height:52px;flex-basis:52px}.duelhead img{width:64px;height:64px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

ENGINE = r"""
/* ── 공용 도우미 ── */
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function rng(seed){var a=seed>>>0;return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296}}
function gauss(r){var u=Math.max(1e-9,r()),v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}function lerp(a,b,t){return a+(b-a)*t}
function fmt(x,d){return (d==null?x:Number(x).toFixed(d)).toString().replace(/\B(?=(\d{3})+(?!\d))/g,',')}
function fit(cv){var d=window.devicePixelRatio||1,w=cv.clientWidth||680,h=+cv.dataset.h||300;if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d);cv.style.height=h+'px'}var x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);return {x:x,W:w,H:h}}
var C={bg:'#ffffff',panel:'#f6f8fa',rule:'#d5dbe2',text:'#16212b',muted:'#5b6874',stain:'#9b3fb5',gfp:'#13733a',eye:'#c9302c',amber:'#a35c00',info:'#1e55c8',grid:'rgba(22,33,43,.05)',robo:'#0b7a86',fly:'#c93030',doc:'#7a3fd6',asst:'#c42a6e'};
function grid(x,W,H){x.fillStyle='#fff';x.fillRect(0,0,W,H);x.strokeStyle=C.grid;x.lineWidth=1;x.beginPath();for(var i=0;i<W;i+=24){x.moveTo(i+.5,0);x.lineTo(i+.5,H)}for(var j=0;j<H;j+=24){x.moveTo(0,j+.5);x.lineTo(W,j+.5)}x.stroke()}
function T(x,s,X,Y,o){o=o||{};x.font=(o.b?'700 ':'500 ')+(o.s||13)+'px "IBM Plex Sans KR","Malgun Gothic",sans-serif';x.fillStyle=o.c||C.text;x.textAlign=o.a||'left';x.textBaseline=o.bl||'middle';x.fillText(s,X,Y)}
function rr(x,X,Y,w,h,r,fill,stroke,lw){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath();if(fill){x.fillStyle=fill;x.fill()}if(stroke){x.strokeStyle=stroke;x.lineWidth=lw||1;x.stroke()}}
function stamp(x,W,s){T(x,s||'설명용 모형 · 실제 데이터 아님',W-8,12,{a:'right',s:11,c:C.amber})}
function arrow(x,x1,y1,x2,y2,col,lw){x.strokeStyle=col;x.fillStyle=col;x.lineWidth=lw||1.5;x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);x.stroke();var a=Math.atan2(y2-y1,x2-x1);x.beginPath();x.moveTo(x2,y2);x.lineTo(x2-8*Math.cos(a-.4),y2-8*Math.sin(a-.4));x.lineTo(x2-8*Math.cos(a+.4),y2-8*Math.sin(a+.4));x.closePath();x.fill()}
/* ── 그리기 박자: 루프 하나, 보이는 캔버스만 ── */
var Loop=(function(){var L=[],vis=new Map(),last=0,io=window.IntersectionObserver?new IntersectionObserver(function(es){es.forEach(function(e){vis.set(e.target,e.isIntersecting)})}):null;
function add(cv,fn){L.push({cv:cv,fn:fn});if(io)io.observe(cv);else vis.set(cv,true);try{fn(0)}catch(e){console.error(e)}}
function tick(t){var dt=last?Math.min(.05,(t-last)/1000):0;last=t;L.forEach(function(o){if(vis.get(o.cv)!==false)o.fn(RM?0:dt)});requestAnimationFrame(tick)}
function all0(){L.forEach(function(o){o.fn(0)})}
window.addEventListener('resize',all0);window.addEventListener('load',function(){setTimeout(all0,60)});requestAnimationFrame(tick);return {add:add,all0:all0}})();
/* ── 캐릭터 그림 ── */
var Cast=(function(){var D={doc:'front',asst:'smile',fly:'point',robo:'smile',sia:'smile',moa:'smile',x1:'hint',x2:'hint',x3:'hint'};
function src(who,mood){var A=window.SPRITE_ALIAS||{},S=window.SPRITE||{};var k=who+'_'+mood;return S[A[k]||k]||S[A[who+'_'+D[who]]]||''}
function fill(r){$$('img[data-who][data-mood]',r).forEach(function(i){if(!i.getAttribute('src')){var s=src(i.dataset.who,i.dataset.mood);if(s)i.src=s}})}
function set(i,who,mood){i.style.opacity=.2;setTimeout(function(){i.src=src(who,mood);i.style.opacity=1},120)}
var IMG={};function img(who,mood){var k=who+'_'+mood;if(!IMG[k]){var im=new Image();im.src=src(who,mood);IMG[k]=im}return IMG[k]}
return {fill:fill,set:set,src:src,img:img}})();
/* ── 용어 말풍선 ── */
(function(){var tip=document.createElement('div');tip.id='tip';tip.setAttribute('role','tooltip');document.body.appendChild(tip);
function show(e){var t=e.target.closest('.jt');if(!t)return;tip.textContent=t.dataset.tip;tip.style.display='block';var b=t.getBoundingClientRect();tip.style.left=Math.max(8,Math.min(window.scrollX+b.left,window.scrollX+document.documentElement.clientWidth-316))+'px';tip.style.top=(window.scrollY+b.bottom+6)+'px'}
function hide(){tip.style.display='none'}
document.addEventListener('mouseover',show);document.addEventListener('focusin',show);document.addEventListener('mouseout',function(e){if(e.target.closest('.jt'))hide()});document.addEventListener('focusout',hide);document.addEventListener('keydown',function(e){if(e.key==='Escape')hide()});document.addEventListener('click',function(e){if(e.target.closest('.jt'))show(e);else hide()})})();
/* ── 진행 막대 ── */
(function(){var p=document.getElementById('prog');function u(){var h=document.documentElement;p.style.width=(100*h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight))+'%'}window.addEventListener('scroll',u,{passive:true});u()})();
/* ── 확인 퀴즈 ── */
function Quiz(Q){$$('.quiz[data-quiz]').forEach(function(el){var q=Q[el.dataset.quiz];if(!q)return;
el.innerHTML='<div class="q">확인 퀴즈 · '+q.q+'</div><div class="opts"></div><p class="why"></p>';var o=$('.opts',el),w=$('.why',el);
q.o.forEach(function(t,i){var b=document.createElement('button');b.type='button';b.className='bt';b.textContent=t;b.onclick=function(){$$('button',o).forEach(function(x){x.classList.remove('ok','no')});b.classList.add(i===q.a?'ok':'no');if(i!==q.a)$$('button',o)[q.a].classList.add('ok');el.classList.add('done');w.textContent=(i===q.a?'맞아요! ':'정답은 '+(q.a+1)+'번이에요. ')+q.why};o.appendChild(b)})})}
/* ── 만담 무대 ── */
function Stage(id,script,opt){opt=opt||{};var root=document.getElementById(id);if(!root)return;var cv=$('canvas',root),line=$('.stline',root),cnt=$('.st-count',root),pb=$('.st-play',root);
var i=0,t=0,hold=0,play=!RM,mt=0,jump=0,props=opt.props||null;
function show(){var s=script[i];line.innerHTML='';var d=document.createElement('div');d.className='say';d.dataset.who=s.w;d.innerHTML='<img class="who" data-who="'+s.w+'" data-mood="'+s.m+'" alt="" aria-hidden="true"><div><b class="name">'+(NAMES[s.w]||s.w)+'</b><p>'+s.t+'</p></div>';line.appendChild(d);Cast.fill(line);cnt.textContent=(i+1)+' / '+script.length;hold=0;mt=0;if(s.c==='cheer')jump=1}
function go(k){i=(i+k+script.length)%script.length;show()}
$('.st-prev',root).onclick=function(){go(-1)};$('.st-next',root).onclick=function(){go(1)};
pb.onclick=function(){play=!play;pb.setAttribute('aria-pressed',play);pb.textContent=play?'⏸ 멈춤':'▶ 재생'};if(!play){pb.setAttribute('aria-pressed','false');pb.textContent='▶ 재생'}
show();
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;t+=dt;mt+=dt;if(play){hold+=dt;if(hold>(script[i].d||4.2))go(1)}
var s=script[i];x.fillStyle='#fff';x.fillRect(0,0,W,H);
/* 무대 바닥과 막 */
var floor=H*0.70;x.fillStyle='#f3ece0';x.fillRect(0,floor,W,H-floor);x.fillStyle='#e6dccb';x.fillRect(0,floor,W,4);
x.fillStyle='#b23a3a';x.fillRect(0,0,W,10);for(var k=0;k<W;k+=36){x.beginPath();x.arc(k+18,10,18,0,Math.PI);x.fill()}
x.fillStyle='rgba(178,58,58,.9)';x.fillRect(0,0,22,floor);x.fillRect(W-22,0,22,floor);
/* 조명 */
var sp=s.w==='robo'?W*0.38:s.w==='fly'?W*0.64:W*0.5;var g=x.createRadialGradient(sp,floor-40,10,sp,floor-40,160);g.addColorStop(0,'rgba(255,236,170,.55)');g.addColorStop(1,'rgba(255,236,170,0)');x.fillStyle=g;x.fillRect(0,0,W,floor+10);
/* 진행자 박사(왼쪽 끝 표정 그림) */
var nar=W<560,ds=nar?58:86,dx=nar?24:30;var di=Cast.img('doc',s.w==='doc'?(s.m||'front'):'front');if(di.complete&&di.naturalWidth){x.drawImage(di,dx,floor-ds-6,ds,ds)}T(x,nar?'박사':'진행 · 박사',dx+ds/2,floor+14,{a:'center',s:12,c:C.doc,b:1});var RX=nar?0.42:0.36,FX=nar?0.68:0.62;
/* 무대 소품(페이지별) */
if(props)props(x,W,H,floor,t,s);
/* 주판봇 */
var rk=s.r||'idle',rs=rk==='cheer'||rk==='sad'?'R2':'R1';var rh=Math.min(H*0.52,170);
if(!drawMotion(x,rs,rk,mt,W*RX,floor+2,rh,{fps:8})){var ri=Cast.img('robo','smile');if(ri.complete)x.drawImage(ri,W*RX-48,floor-96,96,96)}
T(x,'주판봇',W*RX,floor+14,{a:'center',s:12,c:C.robo,b:1});
/* 초파리 받침대 + 초파리 */
var bx=W*FX;rr(x,bx-34,floor-46,68,46,4,'#c9a46a','#8a6a3a',1.5);
var fk=s.f||'idle',fs=fk==='point_left'||fk==='point_right'?'F2':'F1';
if(!drawMotion(x,fs,fk,mt,bx,floor-44,Math.min(H*0.40,128),{fps:8})){var fi=Cast.img('fly','point');if(fi.complete)x.drawImage(fi,bx-40,floor-130,80,80)}
T(x,nar?'초파리':'초파리 연구원',bx,floor+14,{a:'center',s:12,c:C.fly,b:1});
/* 질문석(하루·시아·모아) */
var qs=['asst','sia','moa'],qz=nar?40:54,qg=nar?44:58;qs.forEach(function(w,j){var on=s.w===w;var im=Cast.img(w,on?(s.m||'smile'):'smile');var X=W-70-j*0,Y=24+j*56;x.globalAlpha=on?1:.55;if(im.complete&&im.naturalWidth)x.drawImage(im,W-qz-28,18+j*qg,qz,qz);x.globalAlpha=1;if(on){x.strokeStyle=C.asst;x.lineWidth=2;x.strokeRect(W-qz-29,17+j*qg,qz+2,qz+2)}});
T(x,'질문석',W-28-qz/2,12+3*qg+8,{a:'center',s:11,c:C.muted});
/* 방청객 X1~X3 */
if(jump>0)jump=Math.max(0,jump-dt*0.25);var cheer=s.c==='cheer'||jump>0.2;
['X1A','X2A','X3A'].forEach(function(k,j){var cx=W*(0.30+j*0.18),cy=H-2;if(!drawMotion(x,k,cheer?'cheer':'idle',mt+j*.13,cx,cy,Math.min(H*0.30,92),{fps:cheer?10:5})){x.fillStyle='#3d3550';x.beginPath();x.arc(cx,cy-40,18,0,7);x.fill()}});
T(x,'방청객 X1 · X2 · X3',W*0.48,H-8,{a:'center',s:11,c:'#fff'});
})}
var NAMES={doc:'박사 (진행)',asst:'하루',fly:'초파리 연구원',robo:'주판봇',sia:'시아',moa:'모아',x1:'방청객 X1',x2:'방청객 X2',x3:'방청객 X3'};

/* ── 특허 기계 흐름도(도면 블록도를 움직이는 그림으로) ── */
function Pipe(cvId,cfg){var cv=document.getElementById(cvId);if(!cv)return;var P=[],t=0,R=rng(cfg.seed||7),spawn=0,hi=null,kept=0,drop=0;
var N={};cfg.nodes.forEach(function(n){N[n.id]=n});
function out(id){return cfg.edges.filter(function(e){return e[0]===id})}
cv.addEventListener('pointermove',function(e){var b=cv.getBoundingClientRect(),mx=(e.clientX-b.left)/b.width,my=(e.clientY-b.top)/b.height;hi=null;cfg.nodes.forEach(function(n){if(Math.abs(mx-n.x)<(n.w||.12)/2&&Math.abs(my-n.y)<.09)hi=n.id})});
cv.addEventListener('pointerleave',function(){hi=null});
cv.addEventListener('click',function(){if(hi&&N[hi].go)location.hash=N[hi].go});
Loop.add(cv,function(dt){var f=fit(cv),x=f.x,W=f.W,H=f.H;t+=dt;grid(x,W,H);spawn+=dt*(cfg.rate||3);
while(spawn>1){spawn--;var src=cfg.nodes.filter(function(n){return n.src});var s=src[Math.floor(R()*src.length)];var e=out(s.id);if(e.length)P.push({a:s.id,b:e[Math.floor(R()*e.length)][1],k:0,c:s.col||C.info})}
cfg.edges.forEach(function(e){var a=N[e[0]],b=N[e[1]];x.strokeStyle='#c4ccd6';x.lineWidth=2;x.setLineDash([5,5]);x.beginPath();x.moveTo(a.x*W,a.y*H);x.lineTo(b.x*W,b.y*H);x.stroke();x.setLineDash([])});
P.forEach(function(p){p.k+=dt*(cfg.speed||0.7);var a=N[p.a],b=N[p.b];if(p.k>=1){p.k=0;if(b.filter){if(R()<b.filter){kept++}else{drop++;p.dead=1;p.fall=1;p.fx=b.x*W;p.fy=b.y*H;return}}var e=out(b.id);if(!e.length){p.dead=1;return}p.a=b.id;p.b=e[Math.floor(R()*e.length)][1];if(b.col)p.c=b.col}
var X=lerp(a.x,b.x,p.k)*W,Y=lerp(a.y,b.y,p.k)*H;x.fillStyle=p.c;x.fillRect(X-4,Y-4,8,8)});
P.forEach(function(p){if(p.fall){p.fy+=dt*120;p.fall-=dt;x.globalAlpha=Math.max(0,p.fall);x.fillStyle='#9aa4af';x.fillRect(p.fx-4,p.fy-4,8,8);x.globalAlpha=1}});
P=P.filter(function(p){return !p.dead||p.fall>0});
cfg.nodes.forEach(function(n){var w=(n.w||.15)*W,h=n.h||46,X=n.x*W-w/2,Y=n.y*H-h/2,on=hi===n.id;rr(x,X,Y,w,h,8,on?'#fff8e6':'#fff',n.col||C.text,on?2.5:1.5);
T(x,n.label,n.x*W,n.y*H-(n.sub?8:0),{a:'center',b:1,s:13,c:n.col||C.text});if(n.sub)T(x,n.sub,n.x*W,n.y*H+11,{a:'center',s:11,c:C.muted});
if(n.filter){T(x,'통과 '+kept+' · 탈락 '+drop,n.x*W,Y+h+12,{a:'center',s:11,c:C.amber,b:1})}});
if(cfg.caption)T(x,cfg.caption,W-10,12,{a:'right',s:11,c:C.muted});
})}
/* 글자 한 자씩 */
function typer(el,text,speed){var i=0;clearInterval(el._ty);if(RM){el.textContent=text;return}el.textContent='';el._ty=setInterval(function(){i+=2;el.textContent=text.slice(0,i);if(i>=text.length)clearInterval(el._ty)},speed||22)}
"""

PXFIX = r'''<!-- px-fix v1 --><style id="px-fix">img{image-rendering:auto!important}</style><script id="px-fix-js">(function(){var R=window.ResizeObserver;function f(i){var n=i.naturalWidth,w=i.getBoundingClientRect().width;if(!n||!w)return;var s=w*(window.devicePixelRatio||1)/n;i.style.setProperty("image-rendering",s>=1.95?"pixelated":"auto","important")}var ro=R?new R(function(es){es.forEach(function(e){f(e.target)})}):null;function a(i){if(i.__px)return;i.__px=1;i.addEventListener("load",function(){f(i)});if(ro)ro.observe(i);f(i)}function all(r){(r||document).querySelectorAll&&(r||document).querySelectorAll("img").forEach(a)}function go(){all();if(window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType!==1)return;if(n.tagName==="IMG")a(n);else all(n)})})}).observe(document.documentElement,{childList:true,subtree:true});window.addEventListener("resize",function(){document.querySelectorAll("img").forEach(f)})}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script><!-- /px-fix -->'''

def cast_cards(roles):
    out = []
    for who, mood, role in roles:
        out.append('<div class="ccard"><img data-who="%s" data-mood="%s" alt="" aria-hidden="true"><div><b>%s</b><span>%s</span></div></div>' % (who, mood, NAMES[who], role))
    return '<div class="cast">' + ''.join(out) + '</div>'

DEFAULT_CAST = [
    ('doc', 'front', '진행. 질문을 받아 정리하고, 마지막 판정도 박사가 합니다.'),
    ('robo', 'wow', '만담 담당 ①. 크고 많은 숫자를 좋아하고 늘 확신에 차 있어요.'),
    ('fly', 'point', '만담 담당 ②. 작지만 날카롭게 "잠깐!" 하고 짚어 줍니다.'),
    ('asst', 'smile', '질문석 ①. 처음 오신 분 눈높이로 묻고, 숫자를 발표합니다.'),
    ('sia', 'think', '질문석 ②. 차분하게 순서와 조건을 물어봅니다.'),
    ('moa', 'cheer', '질문석 ③. "그래서 어디에 쓰여요?"를 꼭 묻습니다.'),
    ('x1', 'hint', '방청객. 정체는 아직 미공개. 박수와 환호 담당.'),
    ('x2', 'hint', '방청객. 정체는 아직 미공개. "오~" 담당.'),
    ('x3', 'hint', '방청객. 정체는 아직 미공개. 가끔 날카로운 질문도.'),
]

def build(P, out_path):
    sprites = vendor('sprites.js'); motion = vendor('motion.js'); kgx = vendor('kgx.js')
    meta = P['meta']
    folder = os.path.dirname(out_path)
    body = P['body']
    if P['num'] in ('01','02','03','04','05'):
        body = body + ('<section class="level" id="product"><div class="lvhead"><span class="hex">P</span><div><h2>이 특허가 제품이 되면</h2><span class="ltag">가상 서비스 「로보 뉴스룸」</span></div></div>'
            '<div class="explain"><h4>다음 무대로</h4><p>이 특허는 다섯 특허를 묶은 가상 서비스 「로보 뉴스룸」의 한 모듈이 됩니다. 운영 화면에서 움직이는 모습과, 어느 청구항이 어느 부품이 되었는지 설계도로 확인해 보세요.</p>'
            '<p><a href="../06_virtual_product_robonewsroom/index.html#bp1">시스템 구성도 보기 →</a> · <a href="../06_virtual_product_robonewsroom/index.html#bp2">특허 대응표 보기 →</a> · <a href="../06_virtual_product_robonewsroom/index.html#bp3">머신러닝·딥러닝 설계도 보기 →</a></p></div></section>')
    has_cover = os.path.exists(os.path.join(folder, 'cover', 'cover_1600.webp'))
    altf = os.path.join(folder, 'cover', 'alt.json')
    ALT = json.load(open(altf, encoding='utf-8')) if os.path.exists(altf) else {}
    if has_cover:
        body = body.replace('<header class="hero" id="top">', '<header class="hero" id="top"><figure class="cover"><img src="cover/cover_1600.webp" width="1600" height="900" alt="%s" fetchpriority="high"></figure>' % esc(ALT.get('cover', P['title'].split(' — ')[0] + ' 표지: 연구실 무대 위 주판봇과 초파리 연구원의 만담')), 1)
    if os.path.exists(os.path.join(folder, 'cover', 'scene_blueprint_1200.webp')):
        body = body.replace('<div class="panel" id="pb">', '<figure class="scene"><img src="cover/scene_blueprint_1200.webp" width="1200" height="800" loading="lazy" alt="%s"></figure><div class="panel" id="pb">' % esc(ALT.get('blueprint', '설계도 검토 장면')), 1)
    if os.path.exists(os.path.join(folder, 'cover', 'scene_duel_1200.webp')):
        body = body.replace('<div class="duel" id="duelbox">', '<figure class="scene"><img src="cover/scene_duel_1200.webp" width="1200" height="800" loading="lazy" alt="%s"></figure><div class="duel" id="duelbox">' % esc(ALT.get('duel', '대결 장면: 주판봇과 초파리 연구원이 퀴즈 무대에서 맞서고 박사가 심판을 본다')), 1)
    head_meta = [
        '<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">',
        '<meta name="description" content="%s">' % esc(P['desc']),
        '<meta property="og:title" content="%s">' % esc(P['title']),
        '<meta property="og:description" content="%s">' % esc(P['desc']),
        '<meta property="og:type" content="article">',
        '<meta name="citation_title" content="%s">' % esc(P['title']),
        '<meta name="citation_author" content="%s">' % AUTHOR,
        '<meta name="citation_publication_date" content="%s">' % meta['date'].replace('-', '/'),
        '<meta name="dc.title" content="%s">' % esc(P['title']),
        '<meta name="dc.creator" content="%s">' % AUTHOR,
        '<meta name="dc.date" content="%s">' % meta['date'],
        '<meta name="dc.language" content="ko">',
    ] + (['<meta property="og:image" content="https://adminmrobo.github.io/patent_lab/%s/cover/cover_1600.webp">' % os.path.basename(os.path.normpath(folder)), '<meta name="twitter:card" content="summary_large_image">'] if has_cover else [])
    nav = ''.join('<a href="#%s">%s</a>' % (a, b) for a, b in P['nav'])
    foot = ('<footer><p>글 · %s (<a href="%s">%s</a>) · %s</p>'
            '<p>%s</p><p class="note">캐릭터 그림: 연구실 캐릭터 팩 lab4 1.4 · 동작 팩 fight 1.2 (adminmrobo/fruitfly-lab-expressions). '
            '이 페이지의 숫자 예시는 설명용 모형이며 실제 데이터·투자 권유·법률 의견이 아닙니다. 특허의 권리 범위는 등록 공보와 전문가 의견을 따르세요.</p>'
            '<p><a href="../index.html">← 특허 연구실 목차</a></p></footer>') % (AUTHOR, AUTHOR_SITE, AUTHOR_SITE, AFFIL, esc(P['footnote']))
    doc = '''<!DOCTYPE html><html lang="ko"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
%(meta)s
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>%(css)s</style>
%(pxfix)s
</head><body>
<nav class="top" aria-label="이 페이지 목차"><b>특허 연구실 %(num)s</b>%(nav)s</nav><div id="prog"></div>
<main>
%(body)s
<section class="level" id="kg"><div class="lvhead"><span class="hex">K</span><div><h2>지식 색인 — 이 페이지에서 찾아보기</h2><span class="ltag">개념 · 방법 · 지표 · 주장</span></div></div><div id="kg-mount"></div></section>
<section class="level" id="export"><div class="lvhead"><span class="hex">E</span><div><h2>온톨로지·서지 꾸러미 — 이 페이지의 지식을 가져가기</h2><span class="ltag">JSON · JSON-LD · BibTeX · RIS · CSV</span></div></div><div id="export-mount"></div></section>
%(foot)s
</main>
<script type="application/json" id="kg-raw">%(kg)s</script>
<script type="application/json" id="refs-csl">%(refs)s</script>
<script type="application/json" id="page-meta">%(pmeta)s</script>
<script>
%(sprites)s
%(motion)s
%(engine)s
</script>
<script>
(function(){'use strict';
%(js)s
Quiz(%(quiz)s);
Cast.fill();
})();
</script>
<script>%(kgx)s</script>
</body></html>''' % {
        'title': esc(P['title']), 'meta': '\n'.join(head_meta), 'css': CSS, 'pxfix': PXFIX, 'num': P['num'], 'nav': nav,
        'body': body, 'foot': foot,
        'kg': json.dumps(P['kg'], ensure_ascii=False), 'refs': json.dumps(P['refs'], ensure_ascii=False),
        'pmeta': json.dumps(meta, ensure_ascii=False),
        'sprites': sprites, 'motion': motion, 'engine': ENGINE, 'js': P['js'],
        'quiz': json.dumps(P['quiz'], ensure_ascii=False), 'kgx': kgx,
    }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(doc)
    return len(doc)

# ── 지식 색인 데이터 도우미 ────────────────────────────
def node(nid, typ, ko, en, page, anchor, definition=None, level=2, conf='high', src=None, domain=('ai',)):
    n = {'id': nid, 'type': typ, 'label': {'ko': ko, 'en': en}, 'page': page, 'anchor': anchor, 'level': level,
         'status': 'known', 'confidence': conf, 'coverage': 'explained', 'match': [], 'domain': list(domain)}
    if definition: n['definition'] = {'ko': definition}
    if src: n['source'] = src
    return n

def edge(s, p, o, anchor=''):
    return {'s': s, 'p': 'lab:' + p, 'o': o, 'anchor': anchor, 'confidence': 'high'}

def patent_ref(rid, title, number, kind, year, holder, inventors_note, url_note=''):
    return {'id': rid, 'type': 'patent', 'title': title, 'number': number,
            'author': [{'family': '안상선', 'given': ''}], 'issued': {'date-parts': [[year]]},
            'publisher': '대한민국 특허청', 'note': kind + ' · ' + holder + ' · ' + inventors_note,
            'lab': {'work': 'lab:work/' + rid, 'role': 'primary', 'supports': [], 'locs': [],
                    'verified': {'title': True, 'author': True, 'year': True, 'number': True}}}

def hero_html(num, h1, sub, chips, three, abbr):
    ch = ''.join('<span class="chip %s">%s</span>' % (c, t) for c, t in chips)
    ab = ''.join('<li><code>%s</code><span>%s</span></li>' % (a, b) for a, b in abbr)
    return ('<header class="hero" id="top"><div class="kicker">특허 연구실 %s · 주판봇과 초파리의 특허 만담</div><h1>%s</h1><p class="sub">%s</p><div class="chips">%s</div>%s</header>'
            '<div class="three"><h3>처음 오신 분께 — 이 페이지를 3줄로</h3><ol><li><b>무엇을:</b> %s</li><li><b>왜 중요한가:</b> %s</li><li><b>업무에서는:</b> %s</li></ol>'
            '<p class="note">코드·수식을 몰라도 됩니다. 수식은 하루가 대신 물어보고, 박사가 숫자로 한 번 같이 풀어 봅니다.</p>'
            '<details class="codefold"><summary>영어 약어 풀이 (펼치기)</summary><ul>%s</ul></details></div>') % (num, h1, sub, ch, stage('st_hero', 300), three[0], three[1], three[2], ab)

def cast_section():
    return ('<section class="level" id="cast"><div class="lvhead"><span class="hex">人</span><div><h2>오늘의 무대에 서는 사람들</h2><span class="ltag">만담 · 질문석 · 방청석</span></div></div>'
            '<p>이 연구실 특허 시리즈는 <b>만담</b> 형식입니다. 주판봇이 큰소리를 치면 초파리 연구원이 짚고, 질문석의 하루·시아·모아가 묻고, 박사가 진행하며 정리합니다. 방청석의 X1~X3는 아직 정체를 밝히지 않은 손님입니다.</p>'
            + cast_cards(DEFAULT_CAST) + '</section>')

def sec(sid, hexs, title, tag, body):
    return ('<section class="level" id="%s"><div class="lvhead"><span class="hex">%s</span><div><h2>%s</h2><span class="ltag">%s</span></div></div>%s</section>') % (sid, hexs, title, tag, body)

def claimmap(rows):
    return '<div class="claimmap">' + ''.join('<div class="cl"><b>%s</b><span>%s</span><a href="%s">%s →</a></div>' % r for r in rows) + '</div>'

def duel_html(robo_line, fly_line, btn_label, note, extra=''):
    return ('<div class="duel" id="duelbox"><div class="duelhead"><div><img data-who="robo" data-mood="wow" alt="" aria-hidden="true"><b style="color:var(--c-robo)">주판봇</b><br><span class="note">%s</span></div>'
            '<div class="vs">VS</div><div><img data-who="fly" data-mood="point" alt="" aria-hidden="true"><b style="color:var(--c-fly)">초파리 연구원</b><br><span class="note">%s</span></div></div>'
            '<div class="ctrl">%s</div>%s<div class="score"><div><span class="note">주판봇</span><b id="duel_r">–</b></div><div><span class="note">초파리 연구원</span><b id="duel_f">–</b></div></div>'
            '<div class="verdict" id="duel_v" aria-live="polite">버튼을 누르면 하루가 숫자를 발표하고 박사가 판정합니다.</div></div><p class="note">%s</p>') % (robo_line, fly_line, btn(btn_label, 'primary', 'id="duel_go"'), extra, note)

def meta_dict(title, num, about, basedOn):
    return {'title': title, 'number': num, 'series': SERIES, 'about': about, 'basedOn': basedOn, 'educationalLevel': '입문',
            'creator': [{'name': AUTHOR, 'role': 'author'}], 'contributor': [{'name': 'AI 보조 제작', 'role': 'assistant'}],
            'date': '2026-12-04', 'version': '1.0', 'language': ['ko'], 'license': '', 'url': '', 'registry': 'KG_00_registry 0.2',
            'learningResourceType': 'interactive explainer', 'seeAlso': '',
            'suggestedCitation': '안상선 (2026). ' + title + '. ' + SERIES + ' ' + num + ', v1.0.'}
