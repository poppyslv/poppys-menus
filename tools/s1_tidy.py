"""Screen 1 (all themes): remove Cake Slice, remove 'Scoops' and 'Cones & Toppings' titles, rename Waffle -> Waffle Cone,
and pin the 4 rows of the left and middle boxes to the same grid so they line up exactly. Run on D1."""
import glob
f=glob.glob('sweetshop/project/D1-*.dc.html')[0]; s=open(f).read()
import re
for t in ('Scoops','Cones &amp; Toppings'):
    s,k=re.subn(r'<h2 style="margin: 0 0 8px;[^"]*">%s</h2>\s*'%re.escape(t),'',s); assert k==1,t
s,k=re.subn(r'\s*<div style="display: flex; justify-content: space-between; align-items: baseline"><span>Cake Slice</span><span[^>]*>\$7\.99</span></div>','',s); assert k==1

B='<div style="display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #E1F1F5; padding-bottom: 12px">'
pints=B+'<span>Pints</span>'
assert s.count(pints)==1; s=s.replace(pints,'<div style="display: flex; justify-content: space-between; align-items: baseline"><span>Pints</span>')
assert s.count('<span>Waffle</span>')==1; s=s.replace('<span>Waffle</span>','<span>Waffle Cone</span>')
G='display: grid; grid-template-rows: repeat(4, minmax(0, 1fr)); align-items: center; font-size: 46px; font-weight: 700'
for old in ('display: flex; flex-direction: column; justify-content: space-evenly; font-size: 46px; font-weight: 700',
            'display: flex; flex-direction: column; justify-content: space-evenly; font-size: 42px; font-weight: 700'):
    assert s.count(old)==1, old; s=s.replace(old,G)
# middle box prices to the same size as the left box so the rows sit on the same baseline
i=s.index('<span>Waffle Cone</span>'); j=s.index('</article>',i)
s=s[:i]+s[i:j].replace('font-size: 52px; font-weight: 600; color: #EB297C','font-size: 54px; font-weight: 600; color: #EB297C')+s[j:]
open(f,'w').write(s); print('ok')
