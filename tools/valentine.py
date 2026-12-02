"""Build the base drafts D1-6 from the live designs (M1-6), adding the Valentine's Day look (season-vd, Feb 1-14):
 heart garland (sway + 20s ripple), pink card outlines + rose shimmer, "Happy Valentine's Day!" sticker with wobble
 (TVs 1/3/6), blush background, falling hearts, heart swirl every 2 min, cupid fly-by every 2 min (one cupid across
 the wall), teddy bear peek, sparkle on the screen titles, crown of hearts on the banana + heart paws (TV 3).
Run from the scratchpad folder: python3 -I tools/valentine.py"""
import re, random, math
SRC = OUT = 'sweetshop/project/'
NAMES = ['1-IceCream', '2-Sundaes', '3-Treats', '4-Cakes', '5-HotFresh', '6-Drinks']
STICKER_SCREENS = (1, 3, 6)
H = 'M0 8 C-12 -1 -7 -10 0 -4 C7 -10 12 -1 0 8Z'

CSS = r'''
.vd{display:none;position:absolute;left:0px;top:0px;width:1920px;height:1080px;pointer-events:none;overflow:hidden;z-index:40}
.season-vd .vd{display:block}
.season-vd .wall-shine{display:none}
.season-vd{background:linear-gradient(180deg,#FFF3F7 0%,#FFE3EE 100%)!important}
.season-vd article{position:relative;outline:4px solid #F7A8C4;outline-offset:-4px}
.season-vd article::after{content:"";position:absolute;pointer-events:none;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;background-repeat:no-repeat;background-size:300% 100%;background-position:100% 0;animation:shim 9s linear infinite;left:0px;top:0px;right:0px;bottom:0px;padding:4px;border-radius:inherit;background-image:linear-gradient(110deg,rgba(255,255,255,0) 42%,#FFD6E5 48%,#FFFFFF 50%,#FFD6E5 52%,rgba(255,255,255,0) 58%)}
.season-vd h1{position:relative}
.season-vd h1::after{content:"";position:absolute;top:-30px;left:12%;width:34px;height:34px;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='-10 -10 20 20'><path d='M0-10Q1-1 10 0Q1 1 0 10Q-1 1-10 0Q-1-1 0-10Z' fill='%23FFFFFF'/><circle r='2' fill='%23FFD6E5'/></svg>") center/contain no-repeat;filter:drop-shadow(0 0 6px rgba(235,41,124,.9));transform:scale(0);animation:wwglint 6s ease-in-out infinite}
.vd-gl{transform-origin:50% 0%;animation:wwsway var(--sd) ease-in-out infinite alternate,glripple 20s linear infinite}
@keyframes vdfall{0%{transform:translate(0px,-40px) rotate(var(--r0))}100%{transform:translate(var(--dx),1140px) rotate(var(--r1))}}
.vd-fall{position:absolute;top:0px;animation:vdfall linear infinite,xmsway 3.4s ease-in-out infinite alternate}
.vd-gust{position:absolute;left:0px;top:0px;width:1920px;height:1080px;transform:translateX(-900px);animation:wwgust 120s linear infinite}
.vd-gust > div{position:absolute;animation:wwbob var(--bd) ease-in-out infinite alternate}
.vd-gust svg{display:block;width:100%;height:100%;animation:vdspin var(--sp) ease-in-out infinite alternate;filter:drop-shadow(0 0 6px rgba(235,41,124,.6))}
@keyframes vdspin{0%{transform:rotate(-35deg) scale(.9)}100%{transform:rotate(35deg) scale(1.1)}}
.vd-cupid{position:absolute;left:0px;top:120px;width:520px;height:180px;transform:translate(-900px,40px);animation:xmsleigh 120s linear infinite}
.vd-wing{transform-box:fill-box;transform-origin:90% 90%;animation:vdflap .28s ease-in-out infinite alternate}
@keyframes vdflap{0%{transform:rotate(-14deg)}100%{transform:rotate(12deg)}}
.vd-bear{position:absolute;top:800px;width:220px;height:280px;transform:translateY(330px);animation:smpeek 360s ease-in-out infinite}
.vd-beat{transform-box:fill-box;transform-origin:50% 50%;animation:vdbeat 1s ease-in-out infinite}
@keyframes vdbeat{0%,100%{transform:scale(1)}15%{transform:scale(1.12)}30%{transform:scale(1)}45%{transform:scale(1.08)}}
.paw .vd-h{display:none}
.season-vd .paw g{fill:#EB297C}
.season-vd .paw ellipse:first-child{display:none}
.season-vd .paw .vd-h{display:inline}
'''

def heart_svg(c, extra=''):
    return f'<svg viewBox="-10 -10 20 20"{extra}><path d="{H}" fill="{c}"></path></svg>'

def ripple_off(n, x):  # same speed along the wall as the other garlands
    return ((n - 1) * 1920 + x) / 2880

def garland(n):
    out = ['<svg viewBox="0 0 1920 40" aria-hidden="true" style="position: absolute; left: 0px; top: 0px; width: 1920px; height: 40px"><path d="M0 6 Q60 30 120 6 T240 6 T360 6 T480 6 T600 6 T720 6 T840 6 T960 6 T1080 6 T1200 6 T1320 6 T1440 6 T1560 6 T1680 6 T1800 6 T1920 6" fill="none" stroke="#F7A8C4" stroke-width="3"></path></svg>']
    rnd = random.Random(500 + n); cols = ['#EB297C', '#FF8FB8', '#D6336C']
    for i in range(16):
        x = i * 120 + 60 - 20; off = ripple_off(n, x + 20); drop = 22 + (8 if i % 2 else 0)
        out.append(f'<svg class="vd-gl" data-sync="20,{off:.3f}" viewBox="-10 -{drop/2:.0f} 20 {20 + drop/2:.0f}" style="position: absolute; left: {x}px; top: 6px; '
                   f'width: 40px; height: {40 + drop}px; overflow: visible; --sd: {rnd.uniform(2.2, 3.6):.1f}s; animation-delay: -{rnd.uniform(0, 3):.1f}s, -{off % 20:.2f}s">'
                   f'<path d="M0 -{drop/2:.0f} L0 -5" stroke="#F7A8C4" stroke-width="1.2"></path><path d="{H}" fill="{cols[i % 3]}"></path></svg>')
    return ''.join(out)

def falling(n):
    rnd = random.Random(600 + n); out = []
    for _ in range(22):
        s = rnd.randint(14, 26)
        out.append(f'<div class="vd-fall" style="left: {rnd.randint(10, 1880)}px; width: {s}px; height: {s}px; opacity: .8; --dx: {rnd.randint(-120, 120)}px; '
                   f'--r0: {rnd.randint(-30, 30)}deg; --r1: {rnd.randint(-30, 30)}deg; '
                   f'animation-duration: {rnd.uniform(18, 30):.1f}s, {rnd.uniform(2.8, 4.2):.1f}s; animation-delay: -{rnd.uniform(0, 30):.1f}s, -{rnd.uniform(0, 4):.1f}s">'
                   + heart_svg(rnd.choice(['#EB297C', '#FF8FB8', '#F7A8C4']), ' style="display: block; width: 100%; height: 100%"') + '</div>')
    return ''.join(out)

def gust(n):  # heart swirl: one minute after the cupid, same hand-over between TVs as the other gusts
    rnd = random.Random(700 + n); off = 60 + (n - 1) * 1.73
    out = [f'<div class="vd-gust" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s">']
    for _ in range(16):
        s = rnd.randint(34, 76)
        out.append(f'<div style="left: {rnd.randint(0, 700)}px; top: {rnd.randint(140, 940)}px; width: {s}px; height: {s}px; --bd: {rnd.uniform(.5, .9):.2f}s; animation-delay: -{rnd.uniform(0, .9):.2f}s">'
                   + heart_svg(rnd.choice(['#EB297C', '#FF8FB8', '#D6336C', '#FFFFFF']), f' style="--sp: {rnd.uniform(.6, 1.2):.1f}s"') + '</div>')
    out.append('</div>')
    return ''.join(out)

CUPID = ('<svg viewBox="0 0 520 180" style="width: 100%; height: 100%; overflow: visible">'
         '<g transform="translate(330 0)"><path d="M0 97 L150 97" stroke="#B5651D" stroke-width="5"></path>'
         '<path d="M0 97 L-16 86 M0 97 L-16 108 M10 97 L-6 86 M10 97 L-6 108" stroke="#EB297C" stroke-width="4"></path>'
         f'<g transform="translate(164 97) rotate(90) scale(1.3)"><path d="{H}" fill="#EB297C"></path></g></g>'
         '<path class="vd-wing" d="M70 70 Q20 20 40 90 Q55 100 80 92Z" fill="#FFFFFF" stroke="#F7A8C4" stroke-width="3"></path>'
         '<path class="vd-wing" d="M78 60 Q40 0 30 55 Q45 70 82 78Z" fill="#FFFFFF" stroke="#F7A8C4" stroke-width="3"></path>'
         '<ellipse cx="110" cy="112" rx="34" ry="30" fill="#FFD9C4"></ellipse>'
         '<path d="M80 112 Q110 150 142 112 L142 124 Q110 156 80 124Z" fill="#EB297C"></path>'
         '<path d="M92 138 L84 166 M128 138 L136 166" stroke="#FFD9C4" stroke-width="12" stroke-linecap="round"></path>'
         '<circle cx="112" cy="62" r="30" fill="#FFD9C4"></circle>'
         '<path d="M84 52 Q90 26 116 30 Q140 30 142 54 Q132 40 122 46 Q112 36 100 46 Q92 40 84 52Z" fill="#F2C14E"></path>'
         '<circle cx="102" cy="64" r="4" fill="#2E3192"></circle><circle cx="124" cy="64" r="4" fill="#2E3192"></circle>'
         '<circle cx="96" cy="74" r="5" fill="#FF8FB8" opacity=".7"></circle><circle cx="131" cy="74" r="5" fill="#FF8FB8" opacity=".7"></circle>'
         '<path d="M104 78 Q113 85 122 78" stroke="#2E3192" stroke-width="3" fill="none" stroke-linecap="round"></path>'
         '<path d="M160 50 Q200 100 160 150" stroke="#B5651D" stroke-width="6" fill="none"></path><path d="M160 50 L160 150" stroke="#FFFFFF" stroke-width="2"></path>'
         '<path d="M140 104 L172 104" stroke="#FFD9C4" stroke-width="12" stroke-linecap="round"></path></svg>')

def cupid(n):
    return f'<div class="vd-cupid" data-wave="{n}" data-period="120" data-gap="2.43">{CUPID}</div>'

BEAR = ('<svg viewBox="0 0 220 280" style="width: 100%; height: 100%; overflow: visible">'
        '<circle cx="52" cy="60" r="28" fill="#B07A4F"></circle><circle cx="168" cy="60" r="28" fill="#B07A4F"></circle>'
        '<circle cx="52" cy="60" r="14" fill="#E8C1A0"></circle><circle cx="168" cy="60" r="14" fill="#E8C1A0"></circle>'
        '<ellipse cx="110" cy="215" rx="86" ry="80" fill="#B07A4F"></ellipse><circle cx="110" cy="100" r="66" fill="#B07A4F"></circle>'
        '<ellipse cx="110" cy="124" rx="30" ry="22" fill="#E8C1A0"></ellipse><ellipse cx="110" cy="114" rx="10" ry="7" fill="#2E3192"></ellipse>'
        '<circle cx="86" cy="88" r="7" fill="#2E3192"></circle><circle cx="134" cy="88" r="7" fill="#2E3192"></circle>'
        '<path d="M98 132 Q110 142 122 132" stroke="#2E3192" stroke-width="4" fill="none" stroke-linecap="round"></path>'
        '<ellipse cx="44" cy="200" rx="20" ry="30" fill="#B07A4F" transform="rotate(30 44 200)"></ellipse>'
        '<ellipse cx="176" cy="200" rx="20" ry="30" fill="#B07A4F" transform="rotate(-30 176 200)"></ellipse>'
        f'<g class="vd-beat"><g transform="translate(110 212) scale(5.2)"><path d="{H}" fill="#EB297C" stroke="#FFFFFF" stroke-width=".6"></path></g>'
        '<text x="110" y="220" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="20" fill="#FFFFFF">Be Mine</text></g></svg>')

def bear(n):
    off = 50 + (n - 1) * 60
    return f'<div class="vd-bear" data-sync="360,{off}" style="left: 130px; animation-delay: -{off}s">{BEAR}</div>'

STICKER = ('<div class="stk-wob" style="position: absolute; right: 70px; top: 66px; background: #EB297C; color: #FFFFFF; border: 4px solid #FFFFFF; border-radius: 999px; '
           'padding: 10px 30px; font-family: \'Fredoka\', sans-serif; font-weight: 600; font-size: 38px; line-height: 1.1; transform: rotate(-3deg); '
           'box-shadow: 0 4px 14px rgba(235,41,124,.4); white-space: nowrap">Happy Valentine’s Day!</div>')
CROWN = ('<svg class="vd" viewBox="0 0 120 70" aria-hidden="true" style="left: 46px; top: -40px; width: 110px; height: 64px; transform: rotate(-14deg); overflow: visible">'
         '<path d="M8 60 L14 18 L38 40 L60 6 L82 40 L106 18 L112 60Z" fill="#F2B33D" stroke="#E09A1F" stroke-width="3"></path>'
         + ''.join(f'<g transform="translate({x} {y}) scale(1.1)"><path d="{H}" fill="#EB297C"></path></g>' for x, y in [(14, 16), (60, 4), (106, 16), (36, 50), (84, 50)])
         + '</svg>')

for i, nm in enumerate(NAMES, 1):
    s = open(f'{SRC}M{nm}.dc.html', encoding='utf-8').read()
    s = s.replace('<title>', '<title>Draft – ', 1)
    # Valentine's preview switch + canvas preview line
    a = '"winterPreview":{"editor":"boolean","default":false,"section":"Season"}'
    assert s.count(a) == 1
    s = s.replace(a, a + ',"valentinePreview":{"editor":"boolean","default":false,"section":"Season"}')
    s = s.replace("Winter Wonderland Jan 11 - Jan 31).\n", "Winter Wonderland Jan 11 - Jan 31, Valentine's Day Feb 1 - Feb 14).\nif (this.props.valentinePreview ?? false) return { seasonClass: 'season-vd' };\n", 1)
    assert "valentinePreview ?? false" in s
    s = s.replace('</style>\n</helmet>', CSS.strip() + '\n</style>\n</helmet>', 1)
    assert '.vd-bear{' in s
    layer = ('<div class="vd">' + falling(i) + garland(i) + gust(i) + cupid(i) + bear(i)
             + (STICKER if i in STICKER_SCREENS else '') + '</div>')
    k = s.index('\n<div class="ww">')
    s = s[:k] + '\n' + layer + s[k:]
    if i == 3:
        hat = '<svg class="xm" viewBox="0 0 120 100" aria-hidden="true" style="left: 50px; top: -52px;'
        assert s.count(hat) == 1
        s = s.replace(hat, CROWN + hat, 1)
        s, k2 = re.subn(r'(<svg class="paw"[^>]*><g fill="#2E3192">)', r'\1<path class="vd-h" transform="translate(50 64) scale(2.3)" d="' + H + '"></path>', s)
        assert k2 == 18, k2
        # the heart must come after the main pad so ellipse:first-child still targets the pad -> move the heart to the end of the group
        s = re.sub(r'(<path class="vd-h"[^>]*></path>)(<ellipse[^/]*?</ellipse>(?:<ellipse[^/]*?</ellipse>)*)', r'\2\1', s)
    open(f'{OUT}D{nm}.dc.html', 'w', encoding='utf-8').write(s)
    print('D' + nm, len(s))
