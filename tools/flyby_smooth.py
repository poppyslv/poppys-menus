"""Drafts D1-6: smoother fly-bys (sleigh, New Year plane, cupid, leprechaun) for the onn sticks.
 - each fly-by moves as one flat picture: the movement runs on the graphics chip (will-change) and the
   little animations inside it (propeller, wings, legs, sparkles) are switched off, so nothing is redrawn mid-flight
 - 25% slower: 600 px/s instead of 800 -> each TV starts 3.2 s after the one before (exact hand-over)"""
import re, glob
SPEED = 600; DIST = 2920; PCT = DIST / SPEED / 120 * 100; GAP = 1920 / SPEED
EXTRA = ('.xm-sleigh,.ny-plane,.vd-cupid,.sp-fly{will-change:transform;backface-visibility:hidden}\n'
         '.xm-sleigh *,.ny-plane *,.vd-cupid *,.sp-fly *{animation:none!important}')
for f in sorted(glob.glob('sweetshop/project/D[1-6]-*.dc.html')):
    n = int(f.split('/')[-1][1])
    s = open(f, encoding='utf-8').read()
    old = re.search(r'@keyframes wallfly\{[^@]*?\}\}', s).group(0)
    new = f'@keyframes wallfly{{0%{{transform:translate(-1000px,15px)}}{PCT:.3f}%{{transform:translate(1920px,15px)}}100%{{transform:translate(1920px,15px)}}}}'
    s = s.replace(old, new + '\n' + EXTRA)
    s, k = re.subn(r'(data-period="120" data-gap=")2\.4(")', r'\g<1>%.1f\2' % GAP, s)
    assert k == 3, k
    off = 60 + (n - 1) * GAP
    s, k = re.subn(r'class="ny-plane" data-sync="120,[\d.]+" style="animation-delay: -[\d.]+s"', f'class="ny-plane" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s"', s)
    assert k == 1
    open(f, 'w', encoding='utf-8').write(s)
    print(f.split('/')[-1], f'{PCT:.3f}% gap {GAP}')
