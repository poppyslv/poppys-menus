"""Regular + New Year background (and margin) 20% darker: #79D2E0 -> #41BFD3. Run on D1-6."""
import glob
for f in sorted(glob.glob('sweetshop/project/D[1-6]-*.dc.html')):
    s=open(f).read()
    a='position: relative; background: #79D2E0; padding: 28px 48px'; b='.season-ny{background:#79D2E0!important}'
    assert s.count(a)==1 and s.count(b)==1, f
    s=s.replace(a,a.replace('#79D2E0','#41BFD3')).replace(b,b.replace('#79D2E0','#41BFD3'))
    open(f,'w').write(s); print(f,'ok')
