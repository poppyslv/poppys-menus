"""New Year 2027 across TVs 3+4: ~40% bigger; sparkles in as the rocket crosses from TV 3 to TV 4 (3.2 s),
holds until ~1 s after the last rocket leaves TV 6, fades by ~8 s. Run on D3/D4."""
import re, glob
P='sweetshop/project/'
OLD_K='@keyframes nyfin34{0%{transform:scale(.6);opacity:0}0.35%{transform:scale(1);opacity:1}5.6%{transform:scale(1);opacity:1}6.4%{transform:scale(1.04);opacity:0}100%{transform:scale(1.04);opacity:0}}'
NEW_K='@keyframes nyfin34{0%{transform:scale(.6);opacity:0}0.35%{transform:scale(1);opacity:1}3.17%{transform:scale(1);opacity:1}3.83%{transform:scale(1.04);opacity:0}100%{transform:scale(1.04);opacity:0}}'
W,H=1960,742
for f in sorted(glob.glob(P+'D[34]-*.dc.html')):
    s=open(f).read(); n=int(f.split('/')[-1][1])
    assert s.count(OLD_K)==1; s=s.replace(OLD_K,NEW_K)
    old=re.search(r'<div class="ny-fin ny-fin34" data-sync="120,0.00" style="animation-delay: -0.00s; left:-?\d+px; top:\d+px; width:\d+px; height:\d+px">',s).group(0)
    left=1920-W//2 if n==3 else -W//2
    new='<div class="ny-fin ny-fin34" data-sync="120,3.20" style="animation-delay: -3.20s; left:%dpx; top:%dpx; width:%dpx; height:%dpx">'%(left,540-H//2-20,W,H)
    s=s.replace(old,new); open(f,'w').write(s); print(f,'ok')
