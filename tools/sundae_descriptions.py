"""Sundaes (TV 2): replace ingredient lists with short descriptions, bigger text; peanut mark on sundaes with nuts
+ a small 'contains nuts' key under the $13.49 badge. Run on D2 after sundaes_dubai.py."""
import glob, re
f=glob.glob('sweetshop/project/D2-*.dc.html')[0]; s=open(f).read()
NUT='<svg viewBox="0 0 24 34" width="18" height="26" style="vertical-align: -5px; margin-left: 6px" aria-label="contains nuts"><path d="M12 2c6 0 9 4 8 9-1 3-3 4-3 6s2 3 3 6c1 5-3 9-8 9s-9-4-8-9c1-3 3-4 3-6s-2-3-3-6C3 6 6 2 12 2z" fill="#C98B4B" stroke="#8A5A2B" stroke-width="2"/><path d="M8 9h3M13 12h3M8 23h3M13 26h3" stroke="#8A5A2B" stroke-width="1.6" stroke-linecap="round"/></svg>'
D={'Spicy Mexican':('Sweet, tangy &amp; a little spicy. A fiesta in a cup!',0),
'Traditional Banana Split':('The classic! Three ice creams on a banana with all the toppings.',1),
'Bananarama':("A banana lover&#8217;s dream with crunchy toffee &amp; gooey caramel.",1),
'Cookie Monster':('Oreo overload! Cookies n cream piled high with cookies.',0),
'Mint Fudge Brownie':('Cool mint meets rich, fudgy brownie.',0),
'Strawberry Bliss':('Light, fruity &amp; bursting with strawberry, boba included!',0),
'Churro Delight':('Cinnamon churros, creamy vanilla &amp; sweet strawberries.',0),
'Turtle':('Salty-sweet caramel, hot fudge &amp; crunchy pecans.',1),
'Dubai Chocolate Strawberries':('The viral sensation! Chocolate, strawberries &amp; pistachio cream with a crispy kataifi crunch.',1)}
for name,(text,nut) in D.items():
    m=re.search(r'(>%s</h2>\s*<p style=")([^"]*)(">)(.*?)(</p>)'%re.escape(name),s,re.S); assert m,name
    st=m.group(2)
    if name.startswith('Dubai'): st='margin: 0; font-size: 28px; font-weight: 700; line-height: 36px; color: #4B4E9E'
    else: st='margin: 0; font-size: 24px; font-weight: 700; line-height: 30px; color: #4B4E9E'
    body=text
    if nut:
        head,last=text.rsplit(' ',1); body=head+' <span style="white-space: nowrap">'+last+NUT+'</span>'
    s=s[:m.start()]+m.group(1)+st+m.group(3)+body+m.group(5)+s[m.end():]
OLD='<div style="width: 355px; display: flex; justify-content: flex-end">\n<p style="margin: 0; background: #EB297C; color: #FFFFFF; border-radius: 999px; padding: 14px 34px; font-family: \'Fredoka\', sans-serif; font-size: 58px; font-weight: 600; line-height: 1; transform: rotate(-2deg)">$13.49</p>\n</div>'
assert s.count(OLD)==1
NEW='<div style="width: 355px; display: flex; flex-direction: column; align-items: flex-end; gap: 10px">\n<p style="margin: 0; background: #EB297C; color: #FFFFFF; border-radius: 999px; padding: 14px 34px; font-family: \'Fredoka\', sans-serif; font-size: 58px; font-weight: 600; line-height: 1; transform: rotate(-2deg)">$13.49</p>\n<p style="margin: 0; font-size: 20px; font-weight: 700; color: #2E3192">'+NUT.replace('margin-left: 6px','margin-right: 6px')+'contains nuts</p>\n</div>'
s=s.replace(OLD,NEW); open(f,'w').write(s); print('ok')
