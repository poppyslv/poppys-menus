"""Add the St Patrick's Day look (season-sp, Mar 1-17) to the base drafts D1-6 (on top of Valentine's).
Reads bak-stp/D*.dc.html (drafts before St Patrick's), writes sweetshop/project/D*.dc.html.
 shamrock garland (sway + 20s ripple), green card outlines + gold shimmer, sticker with wobble (TVs 1/3/6),
 mint background, falling shamrocks + gold coins, rainbow sweep every 2 min, leprechaun-on-a-pot fly-by every
 2 min (one at a time across the wall), peek-a-boo leprechaun with pot of gold, coins and a rainbow arching
 out of the pot, gold sparkle on the titles, leprechaun hat on the banana + shamrock paws (TV 3).
Run from the scratchpad folder: python3 -I tools/stpatricks.py"""
import re, random
SRC = 'bak-stp/'; OUT = 'sweetshop/project/'
NAMES = ['1-IceCream', '2-Sundaes', '3-Treats', '4-Cakes', '5-HotFresh', '6-Drinks']
STICKER_SCREENS = (1, 3, 6)
H = 'M0 8 C-12 -1 -7 -10 0 -4 C7 -10 12 -1 0 8Z'
STAR = 'M0-10Q1-1 10 0Q1 1 0 10Q-1 1-10 0Q-1-1 0-10Z'

def leaves(c):
    return ''.join(f'<path transform="rotate({a}) translate(0 -7.2) scale(.62)" d="{H}" fill="{c}"></path>' for a in (0, 120, 240))

def shamrock(c, extra=''):
    return (f'<svg viewBox="-12 -12 24 24"{extra}><path d="M0 1 Q2 8 6 12" stroke="#2E8B57" stroke-width="1.6" fill="none" stroke-linecap="round"></path>'
            + leaves(c) + '</svg>')

def coin(extra=''):
    return (f'<svg viewBox="-10 -10 20 20"{extra}><circle r="9" fill="#F2B33D" stroke="#C98A12" stroke-width="1.5"></circle>'
            '<circle r="5.5" fill="none" stroke="#FFE08A" stroke-width="1.2"></circle></svg>')

def rainbow(r0, w):
    cols = ['#E8453C', '#F28C28', '#F7CF2E', '#3DBE5C', '#3A8FE0', '#8A5CD6']
    return ''.join(f'<path pathLength="100" d="M{-(r0 - i * w)} 0 A{r0 - i * w} {r0 - i * w} 0 0 1 {r0 - i * w} 0" stroke="{c}" stroke-width="{w}" fill="none"></path>'
                   for i, c in enumerate(cols))

CSS = r'''
.sp{display:none;position:absolute;left:0px;top:0px;width:1920px;height:1080px;pointer-events:none;overflow:hidden;z-index:40}
.season-sp .sp{display:block}
.season-sp .wall-shine{display:none}
.season-sp{background:linear-gradient(180deg,#F1FBF4 0%,#DCF2E3 100%)!important}
.season-sp article{position:relative;outline:4px solid #8ED4A6;outline-offset:-4px}
.season-sp article::after{content:"";position:absolute;pointer-events:none;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;background-repeat:no-repeat;background-size:300% 100%;background-position:100% 0;animation:shim 9s linear infinite;left:0px;top:0px;right:0px;bottom:0px;padding:4px;border-radius:inherit;background-image:linear-gradient(110deg,rgba(255,255,255,0) 42%,#FFE9A8 48%,#FFF6D6 50%,#FFE9A8 52%,rgba(255,255,255,0) 58%)}
.season-sp h1{position:relative}
.season-sp h1::after{content:"";position:absolute;top:-30px;left:12%;width:36px;height:36px;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='-10 -10 20 20'><path d='M0-10Q1-1 10 0Q1 1 0 10Q-1 1-10 0Q-1-1 0-10Z' fill='%23FFE08A'/><circle r='2' fill='%23FFFFFF'/></svg>") center/contain no-repeat;filter:drop-shadow(0 0 6px rgba(242,179,61,.95));transform:scale(0);animation:wwglint 6s ease-in-out infinite}
.sp-gl{transform-origin:50% 0%;animation:wwsway var(--sd) ease-in-out infinite alternate,glripple 20s linear infinite}
.sp-fall{position:absolute;top:0px;animation:vdfall linear infinite,xmsway 3.4s ease-in-out infinite alternate}
.sp-sweep{position:absolute;left:0px;top:420px;width:840px;height:440px;opacity:.75;transform:translateX(-900px);animation:wwgust 120s linear infinite}
.sp-fly{position:absolute;left:0px;top:110px;width:460px;height:220px;transform:translate(-900px,40px);animation:xmsleigh 120s linear infinite}
.sp-tw{transform-box:fill-box;transform-origin:50% 50%;animation:sptw .6s ease-in-out infinite alternate}
@keyframes sptw{0%{transform:scale(.5);opacity:.5}100%{transform:scale(1.1);opacity:1}}
@keyframes sppeek{0%{transform:translateY(440px)}0.5%{transform:translateY(0px)}2%{transform:translateY(0px)}2.5%{transform:translateY(440px)}100%{transform:translateY(440px)}}
.sp-peek{position:absolute;left:90px;top:664px;width:560px;height:420px;transform:translateY(440px);animation:sppeek 360s ease-in-out infinite}
@keyframes sprain{0%,0.55%{stroke-dashoffset:100}1.1%,2%{stroke-dashoffset:0}2.4%,100%{stroke-dashoffset:100}}
.sp-rain{stroke-dasharray:100;stroke-dashoffset:100;animation:sprain 360s linear infinite}
@keyframes spcoins{0%,0.5%{transform:translateY(60px);opacity:0}0.75%{transform:translateY(-20px);opacity:1}1%,2%{transform:translateY(0px);opacity:1}2.4%,100%{transform:translateY(60px);opacity:0}}
.sp-coins{animation:spcoins 360s ease-out infinite}
.paw .sp-h{display:none}
.season-sp .paw g{fill:#1E9E5A}
.season-sp .paw ellipse:first-child{display:none}
.season-sp .paw .sp-h{display:inline}
'''

def ripple_off(n, x):
    return ((n - 1) * 1920 + x) / 2880

def garland(n):
    out = ['<svg viewBox="0 0 1920 40" aria-hidden="true" style="position: absolute; left: 0px; top: 0px; width: 1920px; height: 40px"><path d="M0 6 Q60 30 120 6 T240 6 T360 6 T480 6 T600 6 T720 6 T840 6 T960 6 T1080 6 T1200 6 T1320 6 T1440 6 T1560 6 T1680 6 T1800 6 T1920 6" fill="none" stroke="#8ED4A6" stroke-width="3"></path></svg>']
    rnd = random.Random(800 + n); cols = ['#1E9E5A', '#3DBE5C', '#178048']
    for i in range(16):
        x = i * 120 + 60 - 22; off = ripple_off(n, x + 22); drop = 22 + (8 if i % 2 else 0)
        out.append(f'<svg class="sp-gl" data-sync="20,{off:.3f}" viewBox="-12 -{12 + drop/2:.0f} 24 {24 + drop/2:.0f}" style="position: absolute; left: {x}px; top: 6px; '
                   f'width: 44px; height: {44 + drop}px; overflow: visible; --sd: {rnd.uniform(2.2, 3.6):.1f}s; animation-delay: -{rnd.uniform(0, 3):.1f}s, -{off % 20:.2f}s">'
                   f'<path d="M0 -{12 + drop/2:.0f} L0 -7" stroke="#8ED4A6" stroke-width="1.2"></path>{leaves(cols[i % 3])}</svg>')
    return ''.join(out)

def falling(n):
    rnd = random.Random(900 + n); out = []
    for _ in range(22):
        s = rnd.randint(16, 26); is_coin = rnd.random() < .35
        out.append(f'<div class="sp-fall" style="left: {rnd.randint(10, 1880)}px; width: {s}px; height: {s}px; opacity: .85; --dx: {rnd.randint(-120, 120)}px; '
                   f'--r0: {rnd.randint(-40, 40)}deg; --r1: {rnd.randint(-200, 200)}deg; '
                   f'animation-duration: {rnd.uniform(18, 30):.1f}s, {rnd.uniform(2.8, 4.2):.1f}s; animation-delay: -{rnd.uniform(0, 30):.1f}s, -{rnd.uniform(0, 4):.1f}s">'
                   + (coin(' style="display: block; width: 100%; height: 100%"') if is_coin else
                      shamrock(rnd.choice(['#1E9E5A', '#3DBE5C', '#7FCF9A']), ' style="display: block; width: 100%; height: 100%; overflow: visible"')) + '</div>')
    return ''.join(out)

def sweep(n):  # rainbow across the wall, one minute after the fly-by
    off = 60 + (n - 1) * 1.73
    return (f'<div class="sp-sweep" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s">'
            f'<svg viewBox="-420 -420 840 440" style="width: 100%; height: 100%; overflow: visible">{rainbow(400, 26)}'
            + ''.join(f'<path class="sp-tw" transform="translate({a} {b}) scale(1.4)" d="{STAR}" fill="#FFFFFF"></path>' for a, b in [(-380, -60), (-200, -330), (120, -370), (330, -160)])
            + '</svg></div>')

LEP = ('<g><ellipse cx="0" cy="40" rx="30" ry="34" fill="#1E9E5A"></ellipse>'
       '<circle cx="0" cy="-8" r="26" fill="#FFD9C4"></circle>'
       '<path d="M-26 -2 Q-30 30 0 36 Q30 30 26 -2 Q14 12 0 8 Q-14 12 -26 -2Z" fill="#E8762C"></path>'
       '<circle cx="-9" cy="-12" r="3.5" fill="#2E3192"></circle><circle cx="9" cy="-12" r="3.5" fill="#2E3192"></circle>'
       '<path d="M-7 -1 Q0 5 7 -1" stroke="#2E3192" stroke-width="2.5" fill="none" stroke-linecap="round"></path>'
       '<circle cx="-15" cy="-4" r="4" fill="#FF8FB8" opacity=".6"></circle><circle cx="15" cy="-4" r="4" fill="#FF8FB8" opacity=".6"></circle>'
       '<rect x="-34" y="-34" width="68" height="8" rx="4" fill="#178048"></rect><path d="M-20 -34 L-16 -72 L16 -72 L20 -34Z" fill="#1E9E5A"></path>'
       '<rect x="-18" y="-46" width="36" height="9" fill="#2B2B2B"></rect><rect x="-7" y="-48" width="14" height="13" rx="2" fill="none" stroke="#F2B33D" stroke-width="3"></rect>'
       f'<g transform="translate(20 -62) scale(.7)">{leaves("#3DBE5C")}</g></g>')
COINS = ''.join(f'<g transform="translate({x} {y})"><circle r="11" fill="#F2B33D" stroke="#C98A12" stroke-width="2"></circle><circle r="6" fill="none" stroke="#FFE08A" stroke-width="1.5"></circle></g>'
                for x, y in [(-44, -22), (-22, -30), (0, -34), (22, -29), (44, -22), (-33, -40), (-10, -46), (12, -45), (34, -38), (0, -56)])
POT_BODY = ('<path d="M-62 -10 Q-70 60 -30 74 L30 74 Q70 60 62 -10Z" fill="#2B2B2B"></path><rect x="-70" y="-18" width="140" height="16" rx="8" fill="#3A3A3A"></rect>'
            '<path d="M-50 10 Q-52 40 -30 56" stroke="#5A5A5A" stroke-width="5" fill="none" stroke-linecap="round"></path>')

def flyby(n):
    sparkles = ''.join(f'<path class="sp-tw" style="animation-delay: -{i * .1:.1f}s" transform="translate({-90 - i * 38} {20 + (i % 2) * 16}) scale({.9 - i * .12:.2f})" d="{STAR}" fill="#F2B33D"></path>' for i in range(6))
    return (f'<div class="sp-fly" data-wave="{n}" data-period="120" data-gap="2.43"><svg viewBox="-330 -120 460 220" style="width: 100%; height: 100%; overflow: visible">{sparkles}'
            f'<g transform="translate(0 -40) scale(.9)">{LEP}</g><g transform="translate(0 20) scale(.75)">{COINS}{POT_BODY}</g></svg></div>')

def peek(n):
    off = 50 + (n - 1) * 60
    flying = ''.join(f'<g transform="translate({cx} {cy}) rotate({r}) scale(1,.85)"><circle r="12" fill="#F2B33D" stroke="#C98A12" stroke-width="2"></circle><circle r="7" fill="none" stroke="#FFE08A" stroke-width="1.5"></circle></g>'
                     for cx, cy, r in [(-40, -140, 10), (10, -170, -20), (60, -130, 30), (-80, -110, -10), (110, -160, 15)])
    return (f'<div class="sp-peek" data-sync="360,{off}" style="animation-delay: -{off}s"><svg viewBox="-110 -330 560 420" style="width: 100%; height: 100%; overflow: visible">'
            f'<g transform="translate(210 -10)"><g class="sp-rain" data-sync="360,{off}" style="animation-delay: -{off}s">{rainbow(200, 14)}</g></g>'
            f'<g transform="translate(-20 -112) scale(1.15)">{LEP}</g>'
            f'<g class="sp-coins" data-sync="360,{off}" style="animation-delay: -{off}s">{flying}</g>'
            f'<g transform="translate(10 0) scale(1.1)">{COINS}{POT_BODY}</g></svg></div>')

STICKER = ('<div class="stk-wob" style="position: absolute; right: 70px; top: 66px; background: #1E9E5A; color: #FFFFFF; border: 4px solid #F2B33D; border-radius: 999px; '
           'padding: 10px 30px; font-family: \'Fredoka\', sans-serif; font-weight: 600; font-size: 38px; line-height: 1.1; transform: rotate(-3deg); '
           'box-shadow: 0 4px 14px rgba(30,158,90,.4); white-space: nowrap">Happy St. Patrick’s Day!</div>')
HAT = ('<svg class="sp" viewBox="0 0 120 100" aria-hidden="true" style="left: 50px; top: -62px; width: 110px; height: 92px; transform: rotate(-14deg); overflow: visible">'
       '<rect x="6" y="78" width="108" height="14" rx="7" fill="#178048"></rect><path d="M28 80 L34 14 L86 14 L92 80Z" fill="#1E9E5A"></path>'
       '<rect x="31" y="58" width="58" height="14" fill="#2B2B2B"></rect><rect x="50" y="55" width="20" height="20" rx="3" fill="none" stroke="#F2B33D" stroke-width="4"></rect>'
       f'<g transform="translate(80 26) scale(.9)">{leaves("#3DBE5C")}</g></svg>')

for i, nm in enumerate(NAMES, 1):
    s = open(f'{SRC}D{nm}.dc.html', encoding='utf-8').read()
    a = '"valentinePreview":{"editor":"boolean","default":false,"section":"Season"}'
    assert s.count(a) == 1
    s = s.replace(a, a + ',"stPatricksPreview":{"editor":"boolean","default":false,"section":"Season"}')
    s = s.replace("Valentine's Day Feb 1 - Feb 14).\n", "Valentine's Day Feb 1 - Feb 14, St Patrick's Day Mar 1 - Mar 17).\nif (this.props.stPatricksPreview ?? false) return { seasonClass: 'season-sp' };\n", 1)
    assert "stPatricksPreview ?? false" in s
    s = s.replace('</style>\n</helmet>', CSS.strip() + '\n</style>\n</helmet>', 1)
    assert '.sp-peek{' in s
    layer = ('<div class="sp">' + falling(i) + garland(i) + sweep(i) + flyby(i) + peek(i)
             + (STICKER if i in STICKER_SCREENS else '') + '</div>')
    k = s.index('\n<div class="vd">')
    s = s[:k] + '\n' + layer + s[k:]
    if i == 3:
        crown = '<svg class="vd" viewBox="0 0 120 70"'
        assert s.count(crown) == 1
        s = s.replace(crown, HAT + crown, 1)
        sh = f'<g class="sp-h" transform="translate(50 60) scale(2.2)">{leaves("#1E9E5A")}</g>'
        s, k2 = re.subn(r'(<path class="vd-h"[^>]*></path>)(</g></svg>)', r'\1' + sh.replace('\\', '\\\\') + r'\2', s)
        assert k2 == 18, k2
    open(f'{OUT}D{nm}.dc.html', 'w', encoding='utf-8').write(s)
    print('D' + nm, len(s))
