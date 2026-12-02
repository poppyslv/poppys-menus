"""Build preview pages (not used by the shop TVs): preview/screenN/ from a canvas design.
usage: preview.py <design.dc.html> <N> "<title>"   -> /home/claude/poppys-menus/preview/screenN/index.html"""
import sys, subprocess, os
src, n, title = sys.argv[1], sys.argv[2], sys.argv[3]
out=f'/home/claude/poppys-menus/preview/screen{n}/index.html'
os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(['python3','-I',os.path.join(os.path.dirname(__file__),'dc2tv.py'),src,out,'PREVIEW – '+title,'../../images/'],check=True,stdout=subprocess.DEVNULL)
s=open(out).read()
tag=('<div style="position:fixed;right:12px;bottom:12px;z-index:9999;background:#2E3192;color:#fff;'
     'font:700 14px/1 sans-serif;letter-spacing:2px;padding:6px 12px;border-radius:999px;opacity:.85">PREVIEW – NOT LIVE</div>\n</body>')
s=s.replace('</body>',tag,1); open(out,'w').write(s); print('preview', n, out)
