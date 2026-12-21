"""New Year fireworks upgrade, on the base drafts D1-6 (reads bak-nyfx/, writes sweetshop/project/):
 1 rocket run: one rocket with a glittering tail crosses all six TVs every 2 min (1 s per screen),
   each screen's bursts go off just behind it
 2 bigger, richer bursts in front of the cards (slightly see-through), golden trails drifting down,
   soft glow on the wall behind the cards; the old small bursts behind the cards are removed
 3 "2027" gold sparkle finale on TV 6 as the rocket leaves the wall
 4 confetti cannons from both bottom corners as the rocket passes each screen
 5 banner plane "Happy New Year 2027!" across all six TVs every 2 min, a minute after the fireworks
Run from the scratchpad folder: python3 -I tools/ny_fireworks.py"""
import re, random, math
SRC = 'bak-nyfx/'; OUT = 'sweetshop/project/'
NAMES = ['1-IceCream', '2-Sundaes', '3-Treats', '4-Cakes', '5-HotFresh', '6-Drinks']
STAR = 'M0-10Q1-1 10 0Q1 1 0 10Q-1 1-10 0Q-1-1 0-10Z'
SPEED = 1920.0   # rocket speed in px/s -> one screen per second
GAP = 1920 / SPEED
PLANE_GAP = 2.43  # same speed as the sleigh

CSS = r'''
@keyframes nyrocket{0%{transform:translateX(-780px)}1.172%{transform:translateX(1920px)}100%{transform:translateX(1920px)}}
.ny-rocket{position:absolute;left:0px;top:130px;width:840px;height:80px;transform:translateX(1920px);animation:nyrocket 120s linear infinite}
@keyframes nyb{0%{transform:scale(.1);opacity:0}0.1%{opacity:.88}1.3%{transform:scale(1);opacity:.88}2.6%{transform:scale(1.06) translateY(40px);opacity:0}100%{transform:scale(1.06) translateY(40px);opacity:0}}
.ny-b{position:absolute;opacity:0;animation:nyb 120s ease-out infinite}
@keyframes nyglow{0%{opacity:0}0.3%{opacity:.75}2.5%{opacity:0}100%{opacity:0}}
.ny-glow{position:absolute;border-radius:50%;opacity:0;animation:nyglow 120s ease-out infinite}
@keyframes nycanT{0%{transform:translateY(170px)}0.25%{transform:translateY(0px)}2.6%{transform:translateY(0px)}3.2%{transform:translateY(170px)}100%{transform:translateY(170px)}}
@keyframes nycanS{0%,0.25%{transform:scaleY(0);opacity:1}0.7%{transform:scaleY(1);opacity:1}2.2%{transform:scaleY(1);opacity:1}2.8%{transform:scaleY(1);opacity:0}100%{transform:scaleY(1);opacity:0}}
.ny-can{position:absolute;top:520px;width:400px;height:560px;transform:translateY(170px);animation:nycanT 120s ease-out infinite}
.ny-can-s{transform-box:fill-box;transform-origin:50% 100%;opacity:0;animation:nycanS 120s ease-out infinite}
@keyframes nyfin{0%{transform:scale(.6);opacity:0}0.35%{transform:scale(1);opacity:1}3%{transform:scale(1);opacity:1}3.8%{transform:scale(1.04);opacity:0}100%{transform:scale(1.04);opacity:0}}
.ny-fin{position:absolute;left:510px;top:390px;width:900px;height:340px;opacity:0;animation:nyfin 120s ease-out infinite}
.ny-tw{transform-box:fill-box;transform-origin:50% 50%;animation:nytw .5s ease-in-out infinite alternate}
@keyframes nytw{0%{transform:scale(.5);opacity:.5}100%{transform:scale(1.15);opacity:1}}
.ny-plane{position:absolute;left:0px;top:110px;width:900px;height:160px;transform:translate(-900px,40px);animation:xmsleigh 120s linear infinite}
.ny-prop{transform-box:fill-box;transform-origin:50% 50%;animation:nyprop .12s linear infinite alternate}
@keyframes nyprop{0%{transform:scaleY(1)}100%{transform:scaleY(.15)}}
'''

def burst(r, cols, seed):
    rnd = random.Random(seed); n = 26
    o = [f'<svg viewBox="{-r*1.6:.0f} {-r*1.6:.0f} {r*3.2:.0f} {r*3.6:.0f}" style="width: 100%; height: 100%; overflow: visible">'
         f'<defs><radialGradient id="nyg{seed}"><stop offset="0" stop-color="{cols[0]}" stop-opacity=".35"></stop><stop offset="1" stop-color="{cols[0]}" stop-opacity="0"></stop></radialGradient></defs>'
         f'<circle r="{r*1.3:.0f}" fill="url(#nyg{seed})"></circle>']
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-.05, .05); c = cols[i % len(cols)]; L = r * rnd.uniform(.8, 1)
        x, y = L * math.cos(a), L * math.sin(a)
        o.append(f'<line x1="{x*.35:.1f}" y1="{y*.35:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="5" stroke-linecap="round"></line>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{c}"></circle>')
        if i % 2 == 0:
            o.append(f'<path d="M{x:.1f} {y:.1f} Q{x*1.15:.1f} {y+r*.35:.1f} {x*1.1:.1f} {y+r*.75:.1f}" stroke="#F2B33D" stroke-width="3" fill="none" stroke-dasharray="2 9" stroke-linecap="round" opacity=".85"></path>')
    o.append(f'<circle r="{r*.18:.0f}" fill="#FFFFFF" opacity=".9"></circle></svg>')
    return ''.join(o)

COLS = [['#EB297C', '#FFFFFF', '#F2B33D'], ['#62CADB', '#FFFFFF', '#EB297C'], ['#F2B33D', '#FFFFFF', '#62CADB']]

def t_at(n, x):  # when the rocket head passes x on screen n (seconds into the 2-minute cycle)
    return (n - 1) * GAP + x / SPEED

def bursts(n):
    rnd = random.Random(1000 + n); front = []; back = []
    spots = [(rnd.randint(260, 700), rnd.randint(380, 720), rnd.randint(165, 200)),
             (rnd.randint(1150, 1650), rnd.randint(380, 720), rnd.randint(195, 235)),
             (rnd.randint(470, 620), 105, 110)]
    for k, (x, y, r) in enumerate(spots):
        off = t_at(n, x) + 0.12
        w, h = r * 3.2, r * 3.6
        front.append(f'<div class="ny-b" data-sync="120,{off:.2f}" style="left: {x - r*1.6:.0f}px; top: {y - r*1.6:.0f}px; width: {w:.0f}px; height: {h:.0f}px; transform-origin: {r*1.6:.0f}px {r*1.6:.0f}px; animation-delay: -{off:.2f}s">'
                     + burst(r, COLS[(n + k) % 3], n * 10 + k) + '</div>')
        g = r * 2.6
        back.append(f'<div class="ny-glow" data-sync="120,{off:.2f}" style="left: {x - g/2:.0f}px; top: {y - g/2:.0f}px; width: {g:.0f}px; height: {g:.0f}px; '
                    f'background: radial-gradient(circle, {COLS[(n + k) % 3][0]}66 0%, rgba(255,255,255,0) 70%); animation-delay: -{off:.2f}s"></div>')
    return ''.join(front), ''.join(back)

def rocket(n):
    off = (n - 1) * GAP
    sp = ''.join(f'<path class="ny-tw" style="animation-delay: -{i*.08:.2f}s" transform="translate({-60 - i*70} {(i % 2)*14 - 7}) scale({1 - i*.12:.2f})" d="{STAR}" fill="#FFE08A"></path>' for i in range(7))
    return (f'<div class="ny-rocket" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s"><svg viewBox="-780 -40 840 80" style="width: 100%; height: 100%; overflow: visible">'
            f'<defs><linearGradient id="nytail{n}" x1="0" x2="1"><stop offset="0" stop-color="#F2B33D" stop-opacity="0"></stop><stop offset=".7" stop-color="#F2B33D" stop-opacity=".8"></stop><stop offset="1" stop-color="#FFFFFF"></stop></linearGradient></defs>'
            f'<path d="M-760 0 L0 -11 L0 11Z" fill="url(#nytail{n})"></path>{sp}'
            '<circle r="16" fill="#FFFFFF" style="filter: drop-shadow(0 0 14px #FFE08A) drop-shadow(0 0 28px #F2B33D)"></circle></svg></div>')

def cannon(n, right):
    rnd = random.Random(2000 + n * 2 + right); s = -1 if right else 1; cols = ['#EB297C', '#62CADB', '#F2B33D', '#2E3192']
    off = t_at(n, 1700 if right else 220)
    st = []
    for i in range(7):
        dx = s * rnd.randint(40, 170); h = rnd.randint(260, 480)
        st.append(f'<path d="M{s*10} 0 C{s*10 + dx*.3:.0f} {-h*.3:.0f} {dx*.7:.0f} {-h*.6:.0f} {dx} {-h}" stroke="{cols[i % 4]}" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="30 10"></path>')
    for i in range(16):
        st.append(f'<rect x="{s*rnd.randint(0, 190)}" y="{-rnd.randint(150, 500)}" width="10" height="16" rx="2" fill="{cols[i % 4]}" transform="rotate({rnd.randint(0, 180)})"></rect>')
    x = 1720 if right else 200
    return (f'<div class="ny-can" data-sync="120,{off:.2f}" style="left: {x - 200}px; animation-delay: -{off:.2f}s"><svg viewBox="-200 -520 400 560" style="width: 100%; height: 100%; overflow: visible">'
            f'<g class="ny-can-s" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s">{"".join(st)}</g>'
            f'<g transform="rotate({s*-25})"><path d="M-20 0 L-34 -110 L34 -110 L20 0Z" fill="#2E3192"></path><rect x="-36" y="-122" width="72" height="16" rx="6" fill="#F2B33D"></rect>'
            '<path d="M-30 -60 L30 -80 M-28 -30 L28 -50" stroke="#EB297C" stroke-width="8"></path></g></svg></div>')

def finale():
    off = 6 * GAP
    rnd = random.Random(7)
    stars = ''.join(f'<path class="ny-tw" style="animation-delay: -{rnd.uniform(0, .5):.2f}s" transform="translate({rnd.randint(-430, 430)} {rnd.randint(-160, 160)}) scale({rnd.uniform(.6, 1.3):.2f})" d="{STAR}" fill="#FFFFFF" opacity=".9"></path>' for _ in range(14))
    return (f'<div class="ny-fin" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s"><svg viewBox="-450 -170 900 340" style="width: 100%; height: 100%; overflow: visible">'
            '<text x="0" y="95" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="300" fill="none" stroke="#F2B33D" stroke-width="14" stroke-linecap="round" stroke-dasharray="0.1 22" style="filter: drop-shadow(0 0 8px #FFE08A) drop-shadow(0 0 18px #F2B33D)">2027</text>'
            '<text x="0" y="95" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="300" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-dasharray="0.1 22">2027</text>'
            + stars + '</svg></div>')

def plane(n):
    off = 60 + (n - 1) * PLANE_GAP
    return (f'<div class="ny-plane" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s"><svg viewBox="0 0 900 160" style="width: 100%; height: 100%; overflow: visible">'
            '<path d="M560 60 L620 40 M560 100 L620 52" stroke="#2E3192" stroke-width="3"></path>'
            '<path d="M0 30 Q140 10 280 30 T560 30 L560 130 Q420 150 280 130 T0 130Z" fill="#FFFFFF" stroke="#EB297C" stroke-width="5"></path>'
            '<text x="280" y="96" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="48" fill="#2E3192">Happy New Year 2027!</text>'
            '<g transform="translate(620 10)"><path d="M0 44 Q20 20 120 28 Q180 34 210 46 Q180 60 120 64 Q20 70 0 44Z" fill="#EB297C"></path>'
            '<path d="M70 40 L110 -10 L135 -10 L120 40Z M80 58 L115 100 L138 100 L125 58Z" fill="#62CADB"></path>'
            '<path d="M0 44 L-14 14 L14 30Z" fill="#62CADB"></path><circle cx="160" cy="40" r="9" fill="#D3F0F5" stroke="#2E3192" stroke-width="2"></circle>'
            '<ellipse class="ny-prop" cx="214" cy="46" rx="4" ry="26" fill="#2E3192" opacity=".6"></ellipse></g></svg></div>')

for i, nm in enumerate(NAMES, 1):
    s = open(f'{SRC}D{nm}.dc.html', encoding='utf-8').read()
    s = s.replace('</style>\n</helmet>', CSS.strip() + '\n</style>\n</helmet>', 1)
    # take out the old small bursts behind the cards
    a = s.index('<div class="ny-back">'); b = s.index('\n', a); back = s[a:b]
    back2, k = re.subn(r'<div class="ny-fw".*?</svg></div>', '', back)
    assert k == 3, k
    front, glows = bursts(i)
    back2 = back2.replace('<div class="ny-back">', '<div class="ny-back">' + glows, 1)
    s = s[:a] + back2 + s[b:]
    # front layer: bursts and cannons behind the rocket, plane on top
    k2 = s.index('<div class="ny">') + len('<div class="ny">')
    s = s[:k2] + front + cannon(i, False) + cannon(i, True) + rocket(i) + (finale() if i == 6 else '') + plane(i) + s[k2:]
    open(f'{OUT}D{nm}.dc.html', 'w', encoding='utf-8').write(s)
    print('D' + nm, len(s))
