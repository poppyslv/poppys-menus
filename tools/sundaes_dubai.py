"""Sundaes (TV 2): Dubai Chocolate Strawberries as a tall 'Customer Favorite' card in the middle ($15.99), the 8 sundaes
2x2 each side, $13.49 corner badge kept.  Treats (TV 3): Dubai off, Ice Cream Cake Slice $7.99 (Cookies & Cream photo)
in the middle.  Run from the work folder on D2/D3."""
import glob
P='sweetshop/project/'
d2=glob.glob(P+'D2-*.dc.html')[0]; s=open(d2).read()
OLDG='display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-template-rows: repeat(2, minmax(0, 1fr)); gap: 24px">'
NEWG='display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.4fr) minmax(0, 1fr) minmax(0, 1fr); grid-template-rows: repeat(2, minmax(0, 1fr)); gap: 20px">'
assert s.count(OLDG)==1; s=s.replace(OLDG,NEWG)
# narrower sundae cards: slightly smaller name text and image inset
s=s.replace("<h2 style=\"margin: 12px 0 4px; font-family: 'Fredoka', sans-serif; font-size: 36px;","<h2 style=\"margin: 12px 0 4px; font-family: 'Fredoka', sans-serif; font-size: 32px;")
s=s.replace('padding: 18px 24px 22px; display: flex; flex-direction: column; align-items: center; text-align: center;','padding: 16px 16px 18px; display: flex; flex-direction: column; align-items: center; text-align: center;')
s=s.replace('<div style="position: absolute; left: 70px; right: 70px; top: 22px; bottom: 0px; background: #62CADB;','<div style="position: absolute; left: 30px; right: 30px; top: 22px; bottom: 0px; background: #62CADB;')
FAV='''<article class="fav-card" style="grid-column: 3; grid-row: 1 / span 2; position: relative; background: #FFFFFF; border: 6px solid #EB297C; border-radius: 36px; padding: 44px 30px 26px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 12px; box-shadow: 0 8px 26px rgba(235,41,124,0.28)">
<p style="position: absolute; top: -26px; left: 50%; transform: translateX(-50%) rotate(-2deg); margin: 0; white-space: nowrap; background: #EB297C; color: #FFFFFF; border-radius: 999px; padding: 10px 30px; font-family: 'Fredoka', sans-serif; font-size: 34px; font-weight: 600; line-height: 1; letter-spacing: 1px; box-shadow: 0 4px 10px rgba(46,49,146,0.18)">&#9733; Customer Favorite &#9733;</p>
<div style="position: relative; width: 100%; height: 390px; display: flex; align-items: center; justify-content: center">
<div style="position: absolute; left: 30px; right: 30px; top: 30px; bottom: 10px; background: #62CADB; opacity: 0.45; border-radius: 46% 54% 42% 58% / 55% 45% 55% 45%"></div>
<img src="/_blob/a1d7d7fd03507bac1c10f676ff43fede" alt="Dubai chocolate strawberries cup" style="position: relative; height: 380px; object-fit: contain">
</div>
<h2 style="margin: 4px 0 0; font-family: 'Fredoka', sans-serif; font-size: 46px; font-weight: 600; line-height: 1.05">Dubai Chocolate Strawberries</h2>
<p style="margin: 0; font-size: 23px; font-weight: 600; line-height: 30px; color: #4B4E9E">Chocolate &amp; Strawberry Ice Cream, Strawberries, Chocolate Sauce, Pistachio Cream, Chopped Pistachios &amp; Roasted Kataifi</p>
<div style="margin-top: auto; display: flex; justify-content: center">
<span style="display: inline-block; background: #EB297C; color: #FFFFFF; border-radius: 999px; padding: 8px 30px; font-family: 'Fredoka', sans-serif; font-size: 50px; font-weight: 600; line-height: 1.1">$15.99</span>
</div>
</article>
'''
i=s.index(NEWG)+len(NEWG); s=s[:i]+'\n'+FAV+s[i:]
assert s.count('<article')==9
open(d2,'w').write(s)
# Treats
d3=glob.glob(P+'D3-*.dc.html')[0]; t=open(d3).read()
i=t.index('Dubai Chocolate Strawberries'); a=t.rfind('<article',0,i); b=t.index('</article>',i)+10
art=t[a:b]
art=art.replace('/_blob/a1d7d7fd03507bac1c10f676ff43fede','/_blob/4bae83d7b71352e07bd6c6a72ce8a76b').replace('alt="Dubai chocolate strawberries cup"','alt="Ice cream cake slice"')
art=art.replace('height: 290px; object-fit: contain','height: 250px; object-fit: contain')
art=art.replace('>Dubai Chocolate Strawberries</h2>','>Ice Cream Cake Slice</h2>')
art=art.replace('Chocolate &amp; Strawberry Ice Cream, Strawberries, Chocolate Sauce, Pistachio Cream, Chopped Pistachios &amp; Roasted Kataifi','A slice of any of our ice cream cakes: Cookies n Cream, Death by Chocolate, Strawberry Lover, Hazelnut Dream or Banana Cream Pie')
art=art.replace('>$15.99</span>','>$7.99</span>')
assert 'Dubai' not in art and '$7.99' in art
t=t[:a]+art+t[b:]; open(d3,'w').write(t); print('ok')

# --- fit pass: narrower cards need a smaller picture and description so both rows fit on the screen
s=open(d2).read()
s=s.replace('display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.4fr)','min-height: 0; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1.4fr)',1)
s=s.replace('<div style="position: relative; width: 100%; height: 200px; display: flex; align-items: flex-end; justify-content: center">','<div style="position: relative; width: 100%; height: 170px; display: flex; align-items: flex-end; justify-content: center">')
s=s.replace('style="position: relative; height: 212px; object-fit: contain"','style="position: relative; height: 180px; max-width: 100%; object-fit: contain"')
s=s.replace('<p style="margin: 0; font-size: 20px; font-weight: 600; line-height: 26px; color: #4B4E9E">','<p style="margin: 0; font-size: 19px; font-weight: 600; line-height: 24px; color: #4B4E9E">')
s=s.replace('height: 390px; display: flex; align-items: center; justify-content: center">','height: 390px; display: flex; align-items: center; justify-content: center">',1)
s=s.replace('style="position: relative; height: 380px; object-fit: contain">','style="position: relative; height: 380px; object-fit: contain">',1)
open(d2,'w').write(s); print('fit ok')
