"""Nut marks: Hazelnut Dream on Ice Cream Cakes (TV 4) and the Cake Slice description on Treats (TV 3),
each screen with a small 'contains nuts' key at top right. Run on D3/D4."""
import glob
def nut(w,h,ml='6px',mr='0'):
    return ('<svg viewBox="0 0 24 34" width="%d" height="%d" style="vertical-align: %dpx; margin-left: %s; margin-right: %s" aria-label="contains nuts">'
            '<path d="M12 2c6 0 9 4 8 9-1 3-3 4-3 6s2 3 3 6c1 5-3 9-8 9s-9-4-8-9c1-3 3-4 3-6s-2-3-3-6C3 6 6 2 12 2z" fill="#C98B4B" stroke="#8A5A2B" stroke-width="2"/>'
            '<path d="M8 9h3M13 12h3M8 23h3M13 26h3" stroke="#8A5A2B" stroke-width="1.6" stroke-linecap="round"/></svg>')%(w,h,-round(h*0.2),ml,mr)
KEY='<p style="margin: 0; font-size: 20px; font-weight: 700; color: #2E3192; white-space: nowrap">'+nut(18,26,'0','6px')+'contains nuts</p>'
d4=glob.glob('sweetshop/project/D4-*.dc.html')[0]; s=open(d4).read()
assert s.count('>Hazelnut Dream</h2>')==1
s=s.replace('>Hazelnut Dream</h2>','>Hazelnut Dream'+nut(26,38,'10px')+'</h2>')
assert s.count('</header>')==1
s=s.replace('</header>','</header>\n<div style="position: absolute; right: 60px; bottom: 44px; z-index: 6">'+KEY.replace('font-size: 20px','font-size: 24px').replace('width="18" height="26"','width="20" height="29"')+'</div>',1)
open(d4,'w').write(s)
d3=glob.glob('sweetshop/project/D3-*.dc.html')[0]; t=open(d3).read()
old='Strawberry Lover, Hazelnut Dream or Banana Cream Pie</p>'
assert t.count(old)==1; t=t.replace(old,'Strawberry Lover, <span style="white-space: nowrap">Hazelnut Dream'+nut(18,26)+'</span> or Banana Cream Pie</p>')
i=t.index('Hazelnut Dream'); old='<div style="margin-top: auto; display: flex; align-items: center; justify-content: flex-end">'
j=t.index(old,i); t=t[:j]+'<div style="margin-top: auto; display: flex; align-items: center; justify-content: space-between">'+KEY.replace('font-size: 20px','font-size: 22px')+t[j+len(old):]
open(d3,'w').write(t); print('ok')
