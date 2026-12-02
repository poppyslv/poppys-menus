"""Build the base drafts D1-6 from the New Year drafts (bak-wwny-project/DN*), adding:
 New Year: bunting sway + ripple, gold shimmer on card outlines, sticker wobble, champagne pop.
 Winter Wonderland (season-ww, Jan 11-31): snowflake garland sway + ripple, falling snow, frosted card
 edges + frost shimmer, snowflake swirl every 2 min, Winter Warmers glow (TV5), snow + sparkle on the
 screen title, sticker wobble (TVs 1/3/6), snowman peek.
Run from the scratchpad folder: python3 -I tools/winter_ny.py"""
import re, random, os
SRC = 'bak-wwny-project/'; OUT = 'sweetshop/project/'
NAMES = ['1-IceCream', '2-Sundaes', '3-Treats', '4-Cakes', '5-HotFresh', '6-Drinks']
STICKER_SCREENS = (1, 3, 6)

CSS = r'''
.stk-wob{animation:stkwob 7s ease-in-out infinite}
@keyframes stkwob{0%,84%,100%{transform:rotate(-3deg) scale(1)}87%{transform:rotate(4deg) scale(1.06)}90%{transform:rotate(-7deg) scale(1.06)}93%{transform:rotate(1deg) scale(1.02)}96%{transform:rotate(-3deg) scale(1)}}
@keyframes nysway{0%{rotate:-8deg}100%{rotate:8deg}}
@keyframes nyripple{0%,100%{translate:0px 0px;scale:1}1.2%{translate:0px 7px;scale:1.2}2.8%{translate:0px -2px;scale:1}4%{translate:0px 0px}}
.ny-flag{transform-box:fill-box;transform-origin:50% 0%;animation:nysway var(--sd) ease-in-out infinite alternate,nyripple 20s linear infinite}
.season-ny article{position:relative}
.season-ny article::after,.season-ww article::after{content:"";position:absolute;pointer-events:none;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;background-repeat:no-repeat;background-size:300% 100%;background-position:100% 0;animation:shim 9s linear infinite}
.season-ny article::after{left:0px;top:0px;right:0px;bottom:0px;padding:4px;border-radius:inherit;background-image:linear-gradient(110deg,rgba(255,255,255,0) 42%,#FFF4C4 48%,#FFFFFF 50%,#FFF4C4 52%,rgba(255,255,255,0) 58%)}
article:nth-of-type(2)::after{animation-delay:.7s}article:nth-of-type(3)::after{animation-delay:1.4s}article:nth-of-type(4)::after{animation-delay:2.1s}
@keyframes shim{0%{background-position:100% 0}22%{background-position:0% 0}100%{background-position:0% 0}}
@keyframes popb{0%{transform:translateY(470px) rotate(var(--tilt))}0.4%{transform:translateY(0px) rotate(var(--tilt))}0.5%{transform:translateY(0px) rotate(calc(var(--tilt) + 5deg))}0.6%{transform:translateY(0px) rotate(calc(var(--tilt) - 5deg))}0.7%{transform:translateY(0px) rotate(calc(var(--tilt) + 4deg))}0.8%{transform:translateY(0px) rotate(var(--tilt))}1.7%{transform:translateY(0px) rotate(var(--tilt))}2.1%{transform:translateY(470px) rotate(var(--tilt))}100%{transform:translateY(470px) rotate(var(--tilt))}}
@keyframes popc{0%,0.8%{transform:translate(0px,0px) rotate(0deg);opacity:1}1.3%{transform:translate(30px,-980px) rotate(900deg);opacity:1}1.31%,99.9%{transform:translate(30px,-980px);opacity:0}100%{transform:translate(0px,0px);opacity:1}}
@keyframes pops{0%,0.79%{transform:scale(.1);opacity:0}0.82%{opacity:1}1.35%{transform:scale(1);opacity:1}1.8%{transform:scale(1.15) translateY(-30px);opacity:0}100%{transform:scale(1.15);opacity:0}}
.ny-pop{position:absolute;top:620px;width:140px;height:460px;transform-origin:50% 100%;transform:translateY(470px);animation:popb 360s linear infinite}
.ny-pop .pop-c{position:absolute;left:56px;top:28px;width:28px;height:34px;animation:popc 360s ease-out infinite}
.ny-pop .pop-s{position:absolute;left:-60px;top:-170px;width:260px;height:260px;transform-origin:50% 92%;opacity:0;animation:pops 360s ease-out infinite}
.ww{display:none;position:absolute;left:0px;top:0px;width:1920px;height:1080px;pointer-events:none;overflow:hidden;z-index:40}
.season-ww .ww{display:block}
.season-ww .wall-shine{display:none}
.season-ww{background:linear-gradient(180deg,#EAF8FA 0%,#D6EFF6 100%)!important}
.season-ww article{position:relative}
.season-ww article:not(.ww-warm){box-shadow:0 0 0 5px #D6F1F7,0 0 22px 6px rgba(98,202,219,.45)!important}
.season-ww article::after{left:-5px;top:-5px;right:-5px;bottom:-5px;padding:5px;border-radius:37px;background-image:linear-gradient(110deg,rgba(255,255,255,0) 40%,#E8FBFF 47%,#FFFFFF 50%,#E8FBFF 53%,rgba(255,255,255,0) 60%)}
.season-ww .ww-warm{animation:wwglow 3.2s ease-in-out infinite}
@keyframes wwglow{0%,100%{box-shadow:0 0 0 5px #FFD2B8,0 0 16px 4px rgba(255,138,91,.4)}50%{box-shadow:0 0 0 6px #FFC29E,0 0 36px 13px rgba(255,138,91,.72)}}
.season-ww h1{position:relative}
.season-ww h1::before{content:"";position:absolute;left:-16px;right:-16px;top:-14px;height:30px;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 30' preserveAspectRatio='none'><path d='M0 28 Q6 10 34 12 Q60 2 96 11 Q130 0 170 10 Q206 1 244 11 Q282 2 318 10 Q352 3 380 12 Q396 14 400 28 Z' fill='%23FFFFFF' stroke='%239FD8E4' stroke-width='2'/></svg>") center/100% 100% no-repeat;filter:drop-shadow(0 2px 3px rgba(98,202,219,.55))}
.season-ww h1::after{content:"";position:absolute;top:-30px;left:12%;width:34px;height:34px;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='-10 -10 20 20'><path d='M0-10Q1-1 10 0Q1 1 0 10Q-1 1-10 0Q-1-1 0-10Z' fill='%23FFFFFF'/><circle r='2' fill='%23BFF3FF'/></svg>") center/contain no-repeat;filter:drop-shadow(0 0 5px rgba(98,202,219,.9));transform:scale(0);animation:wwglint 6s ease-in-out infinite}
@keyframes wwglint{0%{left:12%;transform:scale(0) rotate(0deg)}6%{left:12%;transform:scale(1.1) rotate(45deg)}12%,33%{left:12%;transform:scale(0) rotate(90deg)}33.01%{left:72%;transform:scale(0)}39%{left:72%;transform:scale(1) rotate(45deg)}45%,66%{left:72%;transform:scale(0) rotate(90deg)}66.01%{left:44%;transform:scale(0)}72%{left:44%;transform:scale(1.15) rotate(45deg)}78%,100%{left:44%;transform:scale(0) rotate(90deg)}}
@keyframes wwsway{0%{rotate:-9deg}100%{rotate:9deg}}
.ww-gl{transform-origin:50% 0%;animation:wwsway var(--sd) ease-in-out infinite alternate,glripple 20s linear infinite}
@keyframes wwsnow{0%{transform:translate(0px,-40px)}100%{transform:translate(var(--dx),1140px)}}
.ww-flake{position:absolute;top:0px;border-radius:50%;background:#FFFFFF;box-shadow:0 0 0 2px rgba(98,202,219,.6);animation:wwsnow linear infinite,xmsway 3.4s ease-in-out infinite alternate}
@keyframes wwgust{0%{transform:translateX(-900px)}2.85%{transform:translateX(2900px)}100%{transform:translateX(2900px)}}
@keyframes wwbob{0%{translate:0px -50px}100%{translate:0px 50px}}
.ww-gust{position:absolute;left:0px;top:0px;width:1920px;height:1080px;transform:translateX(-900px);animation:wwgust 120s linear infinite}
.ww-gust > div{position:absolute;animation:wwbob var(--bd) ease-in-out infinite alternate}
.ww-gust svg{display:block;width:100%;height:100%;animation:tgspin var(--sp) linear infinite;filter:drop-shadow(0 0 6px rgba(98,202,219,.8))}
@keyframes smpeek{0%{transform:translateY(330px)}0.5%{transform:translateY(0px)}2%{transform:translateY(0px)}2.5%{transform:translateY(330px)}100%{transform:translateY(330px)}}
@keyframes smwave{0%{transform:rotate(-30deg)}100%{transform:rotate(20deg)}}
.ww-sm{position:absolute;top:770px;width:210px;height:310px;transform:translateY(330px);animation:smpeek 360s ease-in-out infinite}
.ww-arm{transform-box:fill-box;transform-origin:0% 100%;animation:smwave .45s ease-in-out infinite alternate}
'''

FLAKE = ('<svg viewBox="-10 -10 20 20"{extra}><g stroke="{c}" stroke-width="1.6" stroke-linecap="round" fill="none">'
         '<path d="M0-9V9M-7.8-4.5L7.8 4.5M-7.8 4.5L7.8-4.5"></path>'
         '<path d="M-2-7L0-5L2-7M-2 7L0 5L2 7M-7.8-1.2L-5.6-2.4L-6-4.8M7.8 1.2L5.6 2.4L6 4.8M-7.8 1.2L-5.6 2.4L-6 4.8M7.8-1.2L5.6-2.4L6-4.8"></path></g></svg>')

def ripple_off(n, x):  # ripple travels along the whole wall (same speed as the Thanksgiving garland)
    return ((n - 1) * 1920 + x) / 2880

def bunting(s, n):
    """Give each bunting flag a sway + clock-synced ripple."""
    rnd = random.Random(100 + n)
    def rep(m):
        x = float(re.match(r'M([\d.]+)', m.group(1)).group(1)) + 13
        off = ripple_off(n, x)
        return (f'<path class="ny-flag" data-sync="20,{off:.3f}" d="{m.group(1)}" fill="{m.group(2)}" '
                f'style="--sd: {rnd.uniform(1.8, 3.2):.1f}s; animation-delay: -{rnd.uniform(0, 3):.1f}s, -{off % 20:.2f}s"></path>')
    s2, k = re.subn(r'<path d="(M\d+ \d+ L\d+ \d+ L\d+ \d+ Z)" fill="(#[0-9A-F]{6})"></path>', rep, s)
    assert k == 32, k
    return s2

BOTTLE = ('<svg viewBox="0 0 140 460" style="position: absolute; left: 0px; top: 0px; width: 140px; height: 460px">'
          '<path d="M56 60 L84 60 L84 150 Q84 175 104 200 Q122 222 122 260 L122 440 Q122 458 104 458 L36 458 Q18 458 18 440 L18 260 Q18 222 36 200 Q56 175 56 150 Z" fill="#1F6B4A" stroke="#174F37" stroke-width="3"></path>'
          '<path d="M54 52 L86 52 L88 150 L52 150 Z" fill="#F2B33D"></path><path d="M52 132 L88 132 L88 150 L52 150 Z" fill="#E09A1F"></path>'
          '<rect x="28" y="270" width="84" height="96" rx="14" fill="#2E3192" stroke="#F2B33D" stroke-width="4"></rect>'
          '<text x="70" y="314" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="30" fill="#F2B33D">2027</text>'
          '<text x="70" y="344" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="600" font-size="15" fill="#FFFFFF">CHEERS!</text>'
          '<path d="M32 230 Q30 330 34 430" stroke="#FFFFFF" stroke-opacity=".28" stroke-width="8" stroke-linecap="round" fill="none"></path></svg>')
CORK = ('<svg viewBox="0 0 28 34" class="pop-c" style="overflow: visible"><path d="M4 12 Q4 0 14 0 Q24 0 24 12 L22 34 L6 34 Z" fill="#D9B27A" stroke="#A9814B" stroke-width="2"></path>'
        '<path d="M2 14 L26 14" stroke="#F2B33D" stroke-width="3"></path></svg>')

def spray(seed):
    rnd = random.Random(seed); cols = ['#EB297C', '#F2B33D', '#62CADB', '#2E3192', '#FFFFFF']
    out = ['<svg viewBox="-130 -130 260 260" class="pop-s">']
    for i in range(6):  # foam
        a = rnd.uniform(-2.4, -0.7); r = rnd.uniform(14, 40)
        out.append(f'<circle cx="{r*__import__("math").cos(a):.1f}" cy="{110 + r*__import__("math").sin(a):.1f}" r="{rnd.uniform(9, 16):.0f}" fill="#FFFDF2"></circle>')
    import math
    for i in range(30):
        a = rnd.uniform(-2.9, -0.25); r = rnd.uniform(40, 125)
        x, y = r * math.cos(a), 110 + r * math.sin(a); c = rnd.choice(cols)
        if i % 3 == 0:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(4, 7):.1f}" fill="{c}"></circle>')
        else:
            out.append(f'<rect x="{x-4:.1f}" y="{y-7:.1f}" width="8" height="14" rx="2" fill="{c}" transform="rotate({rnd.randint(0, 180)} {x:.1f} {y:.1f})"></rect>')
    out.append('</svg>')
    return ''.join(out)

def champagne(n):
    left = n % 2 == 1
    off = 20 + (n - 1) * 60
    pos = 'left: 60px' if left else 'left: 1720px'
    tilt = '18deg' if left else '-18deg'
    return (f'<div class="ny-pop" data-sync="360,{off}" style="{pos}; --tilt: {tilt}; animation-delay: -{off}s">{BOTTLE}'
            f'<div class="pop-c" data-sync="360,{off}" style="animation-delay: -{off}s; left: 56px; top: 28px">{CORK}</div>'
            f'<div class="pop-s" data-sync="360,{off}" style="animation-delay: -{off}s">{spray(n)}</div></div>')

def ww_garland(n):
    out = ['<svg viewBox="0 0 1920 40" aria-hidden="true" style="position: absolute; left: 0px; top: 0px; width: 1920px; height: 40px"><path d="M0 6 Q60 30 120 6 T240 6 T360 6 T480 6 T600 6 T720 6 T840 6 T960 6 T1080 6 T1200 6 T1320 6 T1440 6 T1560 6 T1680 6 T1800 6 T1920 6" fill="none" stroke="#9FD8E4" stroke-width="3"></path></svg>']
    rnd = random.Random(200 + n)
    for i in range(16):
        x = i * 120 + 60 - 22; y = 8 + (8 if i % 2 else 0); off = ripple_off(n, x + 22)
        c = '#62CADB' if i % 2 else '#9FD8E4'
        out.append(FLAKE.format(c=c, extra=(f' class="ww-gl" data-sync="20,{off:.3f}" style="position: absolute; left: {x}px; top: {y}px; width: 44px; height: 44px; '
                                            f'--sd: {rnd.uniform(2.2, 3.6):.1f}s; animation-delay: -{rnd.uniform(0, 3):.1f}s, -{off % 20:.2f}s"')))
    return ''.join(out)

def ww_snow(n):
    rnd = random.Random(300 + n); out = []
    for _ in range(24):
        w = rnd.randint(7, 15)
        out.append(f'<div class="ww-flake" style="left: {rnd.randint(10, 1900)}px; width: {w}px; height: {w}px; --dx: {rnd.randint(-120, 120)}px; '
                   f'animation-duration: {rnd.uniform(18, 30):.1f}s, {rnd.uniform(2.8, 4.2):.1f}s; animation-delay: -{rnd.uniform(0, 30):.1f}s, -{rnd.uniform(0, 4):.1f}s"></div>')
    return ''.join(out)

def ww_gust(n):
    rnd = random.Random(400 + n); out = [f'<div class="ww-gust" data-wave="{n}" data-period="120">']
    for _ in range(16):
        s = rnd.randint(34, 78); c = rnd.choice(['#FFFFFF', '#FFFFFF', '#62CADB', '#9FD8E4'])
        out.append(f'<div style="left: {rnd.randint(0, 700)}px; top: {rnd.randint(120, 940)}px; width: {s}px; height: {s}px; --bd: {rnd.uniform(.5, .9):.2f}s; animation-delay: -{rnd.uniform(0, .9):.2f}s">'
                   + FLAKE.format(c=c, extra=f' style="--sp: {rnd.uniform(.8, 1.6):.1f}s"').replace('stroke-width="1.6"', 'stroke-width="2.2"') + '</div>')
    out.append('</div>')
    return ''.join(out)

SNOWMAN = ('<svg viewBox="0 0 210 310" style="width: 100%; height: 100%; overflow: visible">'
           '<path class="ww-arm" d="M150 150 L196 104 M186 114 L200 118 M182 112 L184 96" stroke="#7A5230" stroke-width="6" stroke-linecap="round" fill="none"></path>'
           '<path d="M60 150 L16 176 M26 170 L12 160" stroke="#7A5230" stroke-width="6" stroke-linecap="round" fill="none"></path>'
           '<circle cx="105" cy="250" r="72" fill="#FFFFFF" stroke="#9FD8E4" stroke-width="4"></circle>'
           '<circle cx="105" cy="150" r="52" fill="#FFFFFF" stroke="#9FD8E4" stroke-width="4"></circle>'
           '<circle cx="105" cy="70" r="40" fill="#FFFFFF" stroke="#9FD8E4" stroke-width="4"></circle>'
           '<circle cx="105" cy="140" r="6" fill="#2E3192"></circle><circle cx="105" cy="165" r="6" fill="#2E3192"></circle><circle cx="105" cy="230" r="7" fill="#2E3192"></circle>'
           '<circle cx="91" cy="62" r="6" fill="#2E3192"></circle><circle cx="119" cy="62" r="6" fill="#2E3192"></circle>'
           '<path d="M105 72 L140 80 L105 82 Z" fill="#FF8A3D"></path>'
           '<path d="M88 88 Q105 98 122 88" stroke="#2E3192" stroke-width="4" stroke-linecap="round" fill="none"></path>'
           '<path d="M64 100 Q105 116 146 100 L146 114 Q105 130 64 114 Z" fill="#EB297C"></path><path d="M124 112 L136 156 L120 158 L112 116 Z" fill="#EB297C"></path>'
           '<rect x="62" y="34" width="86" height="10" rx="5" fill="#2E3192"></rect><rect x="78" y="-4" width="54" height="42" rx="6" fill="#2E3192"></rect><rect x="78" y="24" width="54" height="9" fill="#62CADB"></rect>'
           '</svg>')

def snowman(n):
    off = 50 + (n - 1) * 60
    x = 1560 if n % 2 == 1 else 150
    return f'<div class="ww-sm" data-sync="360,{off}" style="left: {x}px; animation-delay: -{off}s">{SNOWMAN}</div>'

WW_STICKER = ('<div class="stk-wob" style="position: absolute; right: 70px; top: 66px; background: #FFFFFF; color: #2E3192; border: 4px solid #9FD8E4; border-radius: 999px; '
              'padding: 10px 30px; font-family: \'Fredoka\', sans-serif; font-weight: 600; font-size: 38px; line-height: 1.1; transform: rotate(-3deg); '
              'box-shadow: 0 4px 12px rgba(98,202,219,.45); white-space: nowrap">Winter Wonderland</div>')
WARMERS = ('<div style="position: absolute; left: 48px; top: 172px; transform: rotate(-4deg); background: linear-gradient(90deg,#FF8A5B,#EB297C); color: #FFFFFF; '
           'border-radius: 999px; padding: 8px 26px; font-family: \'Fredoka\', sans-serif; font-weight: 700; font-size: 34px; box-shadow: 0 4px 14px rgba(235,41,124,.35); '
           'border: 4px solid #FFFFFF; white-space: nowrap">Winter Warmers</div>')

for i, nm in enumerate(NAMES, 1):
    s = open(f'{SRC}DN{nm}.dc.html', encoding='utf-8').read()
    # base draft: no season preview on, plain draft title
    s = s.replace('"newYearPreview":{"editor":"boolean","default":true', '"newYearPreview":{"editor":"boolean","default":false', 1)
    s = s.replace('<title>Draft – New Year – ', '<title>Draft – ', 1)
    assert '<title>Draft – Menu' in s
    # winter preview prop + canvas preview line
    s = s.replace('"newYearPreview":{"editor":"boolean","default":false,"section":"Season"},',
                  '"newYearPreview":{"editor":"boolean","default":false,"section":"Season"},"winterPreview":{"editor":"boolean","default":false,"section":"Season"},', 1)
    s = s.replace("New Year Jan 1 - Jan 10).\n", "New Year Jan 1 - Jan 10, Winter Wonderland Jan 11 - Jan 31).\nif (this.props.winterPreview ?? false) return { seasonClass: 'season-ww' };\n", 1)
    assert 'winterPreview ?? false' in s and '"winterPreview":{' in s
    s = s.replace('</style>\n</helmet>', CSS.strip() + '\n</style>\n</helmet>', 1)
    assert '.ww-sm{' in s
    # New Year additions
    s = bunting(s, i)
    if i in STICKER_SCREENS:
        s = s.replace('<div style="position: absolute; right: 70px; top: 66px; background: #2E3192; color: #F2B33D;',
                      '<div class="stk-wob" style="position: absolute; right: 70px; top: 66px; background: #2E3192; color: #F2B33D;', 1)
        assert 'stk-wob' in s
    k = s.index('<div class="ny">') + len('<div class="ny">')
    s = s[:k] + champagne(i) + s[k:]
    # Winter Wonderland layer (after the New Year layer)
    end = s.index('\n', s.index('<div class="ny">'))
    layer = ('\n<div class="ww">' + ww_snow(i) + ww_garland(i) + ww_gust(i) + snowman(i)
             + (WW_STICKER if i in STICKER_SCREENS else '') + (WARMERS if i == 5 else '') + '</div>')
    s = s[:end] + layer + s[end:]
    if i == 5:  # warm glow on the three hot cards
        for alt in ('Mini donuts', 'Churros', 'Churrito Bites'):
            a = s.rindex('<article style=', 0, s.index(f'alt="{alt}"'))
            s = s[:a] + '<article class="ww-warm" style=' + s[a + len('<article style='):]
        assert s.count('class="ww-warm"') == 3
    # travelling effects: one TV hands over to the next exactly as it leaves the screen
    for cls, gap in (('xm-sleigh', '2.43'), ('tg-gust', '1.73'), ('ww-gust', '1.73')):
        s, k = re.subn(r'class="%s" data-wave="(\d)" data-period="120">' % cls, r'class="%s" data-wave="\1" data-period="120" data-gap="%s">' % (cls, gap), s)
        assert k == 1, (cls, k)
    open(f'{OUT}D{nm}.dc.html', 'w', encoding='utf-8').write(s)
    print('D' + nm, len(s))
