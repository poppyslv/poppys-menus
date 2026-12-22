"""New Year: remove the banner plane fly-by; move the '2027' sparkle from TV 6 to one big 2027 across TVs 3+4
('20' on TV 3, '27' on TV 4), shown during the whole rocket run (wall clock 0-~7 s of each 2-minute cycle).
Run from the scratchpad on the D (draft) files."""
import re, glob
P='sweetshop/project/'
def span(s,cls):
    i=s.index('<div class="%s"'%cls); d=0
    for m in re.finditer(r'<(/?)div\b[^>]*>',s[i:]):
        d+= -1 if m.group(1) else 1
        if d==0: return i,i+m.end()
d6=glob.glob(P+'D6-*.dc.html')[0]; s6=open(d6).read()
a,b=span(s6,'ny-fin'); fin=s6[a:b]; s6=s6[:a]+s6[b:]; open(d6,'w').write(s6)
inner=fin[fin.index('>')+1:]
W,H=1400,530
for f in sorted(glob.glob(P+'D[1-6]-*.dc.html')):
    s=open(f).read(); n=int(f.split('/')[-1][1])
    a,b=span(s,'ny-plane'); s=s[:a]+s[b:]
    if n in (3,4):
        left=1920-W//2 if n==3 else -W//2
        el='<div class="ny-fin ny-fin34" data-sync="120,0.00" style="animation-delay: -0.00s; left:%dpx; top:%dpx; width:%dpx; height:%dpx">'%(left,540-H//2-20,W,H)+inner
        a,b=span(s,'ny-rocket'); s=s[:b]+el+s[b:]
    css='.ny-fin34{animation-name:nyfin34!important}@keyframes nyfin34{0%{transform:scale(.6);opacity:0}0.35%{transform:scale(1);opacity:1}5.6%{transform:scale(1);opacity:1}6.4%{transform:scale(1.04);opacity:0}100%{transform:scale(1.04);opacity:0}}'
    if 'nyfin34' not in s: s=s.replace('@keyframes nyfin{','%s\n@keyframes nyfin{'%css,1)
    assert 'nyfin34' in s
    open(f,'w').write(s); print(f, 'plane' in s and s.count('class="ny-plane"'), s.count('ny-fin34'))
