"""Convert a Claude Design .dc.html artboard into a standalone full-screen TV page.

usage: dc2tv.py <in.dc.html> <out/index.html> <page title> [images_prefix]
The 1920x1080 design is scaled to fill the screen (letterboxed in its own
background colour), forced light so Android/WebView dark mode can't recolour it.
"""
import re, sys

BLOBS = {
    '294bd98f49ef0c59fe7239dc7a54f3e5': 'poppys-logo.png',
    '4be2457605d0f8ee439c0fea689a4341': 'banana-smile.webp',
    'a2daa7ab4556f541a7b00d5eb26515f8': 'banana-split.webp',
    'abc263dfc4f88849e05867e9ee5e557e': 'bananarama.webp',
    '470acf3f5263b6a0bada1ea37b4a2076': 'churro-delight.webp',
    '66745c0644b7f0be0417c90d222a9982': 'cookie-monster.webp',
    '3a0e37c815828af5aa2930e8e55087a9': 'cookie-sandwich.webp',
    'af220380da0f892970f0ec90b8d4d05a': 'dubai-strawberries.webp',
    '07bde5459553d143f3b00769bfd982bf': 'frozen-banana-treats.webp',
    '72e523beecee76167f4babd588d4d56c': 'mangonada.webp',
    'fae978c76144907d66975ef361a94192': 'mint-fudge-brownie.webp',
    '976a056764e68d38450dc2558e19908b': 'spicy-mexican.webp',
    '60a7d344e7d819c7e372e0d57aa805f0': 'strawberry-bliss.webp',
    'd5aa875dcf611520c8c0b64b351b219e': 'turtle.webp',
    '05c1a095dbc1de4dae521617911927ec': 'cake-cookies-n-cream.webp',
    '0186d5d5ce6316e0fcdc8d2095fedea0': 'cake-strawberry-lover.webp',
    '5dbfb4d19cdedd1ac201683af877ef4c': 'cake-banana-cream-pie.webp',
    'c650b4965136f30900911cab12615ecf': 'cake-death-by-chocolate.webp',
    'd84d4c961ce829c8a14aeda50bfb98a6': 'cake-hazelnut-dream.webp',
    'e831b6192efc763d8822efcdec5aa45a': 'mini-donuts.webp',
    '123554f08755d4ae68384a31984ffeff': 'churros.webp',
}
# Same photos copied into the Sweet Shop canvas (new ids)
for _o,_n in {"294bd98f49ef0c59fe7239dc7a54f3e5": "e3c8c58590e8f6a30103ec97423792c6", "3a0e37c815828af5aa2930e8e55087a9": "b48feee867bcdda1b76ddb12a604e5f0", "af220380da0f892970f0ec90b8d4d05a": "a1d7d7fd03507bac1c10f676ff43fede", "976a056764e68d38450dc2558e19908b": "11ea0ab96efaba57ae587ddb0265bc38", "a2daa7ab4556f541a7b00d5eb26515f8": "cb2f41b94917240a663ad3d6c3d65bee", "abc263dfc4f88849e05867e9ee5e557e": "193e7922200dc6cf12de569fa8ecc868", "66745c0644b7f0be0417c90d222a9982": "7e9a5b8b07e7e487ff94f56a2a750a44", "fae978c76144907d66975ef361a94192": "9eb620d311c6f9fda11548e97f64c477", "60a7d344e7d819c7e372e0d57aa805f0": "37f5173a156428c83bd7305274de711b", "470acf3f5263b6a0bada1ea37b4a2076": "222398cb241fc8063899283ffb3c565d", "d5aa875dcf611520c8c0b64b351b219e": "30c93165d0818879f3a258765a8610c7", "05c1a095dbc1de4dae521617911927ec": "b5e6a28a9d2403baa80eca611acacdea", "0186d5d5ce6316e0fcdc8d2095fedea0": "101292ecaaf8b76e5853a9804fba124d", "5dbfb4d19cdedd1ac201683af877ef4c": "d610fdbed95fd1811cbe5d7898f2be53", "c650b4965136f30900911cab12615ecf": "b2e185a3507936a5af39851e5d121a2a", "d84d4c961ce829c8a14aeda50bfb98a6": "391a8eb86f3376732bb61246fdd1b53c", "e831b6192efc763d8822efcdec5aa45a": "096f23c0d6a532fba3205719fc8d3099", "123554f08755d4ae68384a31984ffeff": "c4dc89bf5f6049878fe4a3f49a5541b4", "72e523beecee76167f4babd588d4d56c": "0afd47336730179da525ebc49588de3d", "4be2457605d0f8ee439c0fea689a4341": "9637561e62f0023334136c23ee685a09", "07bde5459553d143f3b00769bfd982bf": "6d7c3f5de02c2491fdb6e4aa8528ce14"}.items():
    BLOBS[_n]=BLOBS[_o]

BLOBS['a2f48808c45454c22beac51e61d04372']='churrito-bites.webp'

BLOBS['6b78744070a567a42506062879d9d1bf']='yopup.webp'

BLOBS['be4bb605f85ec7385ab50e393ab089c9']='affogato.webp'

BLOBS['4bae83d7b71352e07bd6c6a72ce8a76b']='cake-slice-cookies-n-cream.webp'
BLOBS['9d8c47615febe347deb62ba0cfe4f09e']='drink-dole-float.webp'
BLOBS['b6bce9b11487bfe736bb540c7992e7c9']='drink-tropical-sunshine.webp'
BLOBS['ecc6ffa1514c62cf1db4ea69367d8c3b']='drink-milkshake.webp'
BLOBS['155de89a180e9c95e13c1badb331891d']='drink-root-beer-float.webp'
BLOBS['ad116d318e3bf2de0403f0fcbfa003f9']='drink-tropical-sunshine-2.webp'

src, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
prefix = sys.argv[4] if len(sys.argv) > 4 else '../images/'
html = open(src, encoding='utf-8').read()
body = html[html.index('<x-dc>') + 6: html.rindex('</x-dc>')]
helmet = re.search(r'<helmet>(.*?)</helmet>', body, re.S).group(1)
body = re.sub(r'<helmet>.*?</helmet>', '', body, flags=re.S).strip()
body = body.replace('{{motionClass}}', 'motion-on')
body = body.replace('{{seasonClass}}', '')
assert '{{' not in body, 'unresolved template hole'
missing = set(re.findall(r'/_blob/([0-9a-f]{32})', body)) - set(BLOBS)
assert not missing, f'unknown images: {missing}'
body = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: prefix + BLOBS[m.group(1)], body)
bg = re.search(r'background:\s*(#[0-9A-Fa-f]{6})', body).group(1)
helmet = helmet.replace('body{margin:0}', '')

SOLD_OUT = "<style>\n/* Sold Out tags, switched on and off by the stock app (see the script below) */\n.so-on img{filter:grayscale(.85);opacity:.5;transition:opacity .6s,filter .6s}\n.so-on h2,.so-on h3,.so-on p{opacity:.55}\n.so-rib{position:absolute;inset:0;overflow:hidden;border-radius:inherit;pointer-events:none;z-index:7}\n.so-rib b{position:absolute;top:34px;right:-62px;width:260px;transform:rotate(35deg);background:#E6223F;color:#fff;text-align:center;font:700 30px 'Fredoka',sans-serif;letter-spacing:2px;padding:8px 0;box-shadow:0 4px 10px rgba(0,0,0,.25)}\n.so-box .so-rib b{top:22px;right:-70px;font-size:24px;padding:6px 0}\n.fav-card.so-on > p:first-of-type{opacity:1;z-index:8}\n.fav-card .so-rib b{top:46px;right:-58px}\n.so-pill{display:inline-block;margin-left:14px;vertical-align:6px;background:#E6223F;color:#fff;border-radius:999px;padding:2px 14px;font:700 22px 'Fredoka',sans-serif;letter-spacing:1px}\n.so-row-on{opacity:.5}\n.so-chip{position:relative;color:#9AA0B8!important;text-decoration:line-through;text-decoration-color:#E6223F;text-decoration-thickness:3px}\n.so-chip::after{content:'SOLD OUT';position:absolute;right:-8px;top:-14px;background:#E6223F;color:#fff;border-radius:999px;padding:1px 8px;font:700 13px 'Fredoka',sans-serif;letter-spacing:.5px;transform:rotate(6deg)}\n</style>\n<script>\n/* Sold Out tags. Every minute the page asks the stock app which sundaes, cold drinks and hot food are sold out (counted\n   once staff press Send) and tags the matching items here. The menu itself never changes. If the stock app can't be\n   reached for 30 minutes the tags are taken off, so a fault never leaves wrong tags up. ?soldout=off turns it off;\n   ?soldout=Name1,Name2 shows those as sold out (for testing, no stock app needed). */\n(function(){\n  var URL='https://script.google.com/macros/s/AKfycbz-NXNlXXIo0KllRM6W742BnBWjIZUQP-eVSArdCTTtj7r-sWo0y91gARXTTMNS8cF9Ag/exec?menu=soldout';\n  var ITEMS=[ // menu name, stock app name, how to show it\n    ['Spicy Mexican','Spicy Mexican','card'],['Traditional Banana Split','Banana Split','card'],['Bananarama','Bananarama','card'],\n    ['Cookie Monster','Cookie Monster','card'],['Mint Fudge Brownie','Mint Fudge Brownie','card'],['Strawberry Bliss','Strawberry Bliss','card'],\n    ['Churro Delight','Churro Delight','card'],['Turtle','Turtle Sundae','card'],['Dubai Chocolate Strawberries','Dubai Chocolate Strawberry','card'],\n    ['Mini Donuts','Mini Donuts','card'],['Churros','Churros','card'],['Churrito Bites','Churrito Bites','card'],\n    ['Dole Whip','Dole Pineapple Float','box'],['Root Beer','Root Beer Float','box'],['Mangonada','Mangonada','row'],\n    ['Pineapple','Pineapple Smoothie','chip'],['Strawberry','Strawberry Smoothie','chip'],['Peach & Pear','Peach & Pear','chip'],\n    ['Lemonade','Lemonade','chip'],['Acai Plus','Acai Plus Smoothie','chip'],['Tropical Sunshine','Tropical Sunshine','chip']];\n  var q=(location.search.match(/[?&]soldout=([^&]*)/)||[])[1];\n  if(q==='off') return;\n  var stage=document.getElementById('stage'), found=[];\n  function own(e){ var t=''; for(var i=0;i<e.childNodes.length;i++){ if(e.childNodes[i].nodeType===3) t+=e.childNodes[i].nodeValue; } return t.replace(/\\s+/g,' ').trim(); }\n  ITEMS.forEach(function(it){\n    var els=stage.querySelectorAll(it[2]==='chip'?'span':'h2,h3');\n    for(var i=0;i<els.length;i++){ if(own(els[i])!==it[0]) continue;\n      var e=els[i], k=it[2], box=k==='card'?e.closest('article'):k==='box'?e.parentElement:k==='row'?e.parentElement&&e.parentElement.parentElement&&e.parentElement.parentElement.parentElement:e;\n      if(box) found.push({stock:it[1].toLowerCase(),kind:k,el:box,name:e}); break; }\n  });\n  if(!found.length) return;\n  function show(list){\n    var out={}; (list||[]).forEach(function(n){ out[String(n).toLowerCase()]=1; });\n    found.forEach(function(f){\n      var on=!!out[f.stock], is=f.el.classList.contains('so-on')||f.el.classList.contains('so-chip')||f.el.classList.contains('so-row-on');\n      if(on===is) return;\n      if(f.kind==='chip'){ f.el.classList.toggle('so-chip',on); return; }\n      if(f.kind==='row'){ f.el.classList.toggle('so-row-on',on); if(on){ var p=document.createElement('span'); p.className='so-pill'; p.textContent='SOLD OUT'; f.name.appendChild(p); } else { var x=f.name.querySelector('.so-pill'); if(x) x.remove(); } return; }\n      f.el.classList.toggle('so-on',on); if(f.kind==='box') f.el.classList.toggle('so-box',on);\n      if(on){ if(getComputedStyle(f.el).position==='static') f.el.style.position='relative'; var r=document.createElement('div'); r.className='so-rib'; r.innerHTML='<b>SOLD OUT</b>'; f.el.appendChild(r); }\n      else { var y=f.el.querySelector(':scope > .so-rib'); if(y) y.remove(); }\n    });\n  }\n  if(q){ show(decodeURIComponent(q).split(',')); return; }\n  var lastOk=0;\n  function ask(){\n    fetch(URL+'&t='+Date.now(),{cache:'no-store'}).then(function(r){ return r.json(); }).then(function(d){\n      if(d && d.ok && d.soldOut){ lastOk=Date.now(); show(d.soldOut); }\n    }).catch(function(){}).then(function(){ if(lastOk && Date.now()-lastOk>30*60*1000){ show([]); lastOk=0; } });\n  }\n  ask(); setTimeout(function(){ ask(); setInterval(ask,60000); }, Math.random()*10000);\n})();\n</script>\n"
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="only light">
<title>{title}</title>
{helmet.strip()}
<style>
:root{{color-scheme:only light}}
html,body{{margin:0;height:100%;overflow:hidden;background:{bg}}}
.stage{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center center;transform:translate(-50%,-50%) scale(.5)}}
@media (prefers-reduced-motion: reduce){{.motion-on *{{animation:none!important}}}}
</style>
</head>
<body>
<div class="stage" id="stage">
{body}
</div>
<script>
(function(){{
  var st=document.getElementById('stage'), last='';
  function fit(){{
    var de=document.documentElement, vv=window.visualViewport;
    var w=Math.min(de.clientWidth||window.innerWidth, vv?vv.width:1e9, window.innerWidth||1e9);
    var h=Math.min(de.clientHeight||window.innerHeight, vv?vv.height:1e9, window.innerHeight||1e9);
    if(!w||!h) return;
    // ?fit=95 shrinks the menu to 95% to undo TV overscan (edges cut off); default 100.
    var f=parseFloat((location.search.match(/[?&]fit=([0-9.]+)/)||[])[1])||100;
    var s=Math.min(w/1920, h/1080)*Math.min(Math.max(f,50),100)/100, v=s.toFixed(4);
    if(v!==last){{ last=v; st.style.transform='translate(-50%,-50%) scale('+v+')'; }}
  }}
  window.addEventListener('resize', fit); window.addEventListener('load', fit);
  if(window.visualViewport) window.visualViewport.addEventListener('resize', fit);
  fit(); setInterval(fit, 1000);
  // Seasonal themes: Thanksgiving Nov 1 - Thanksgiving Day; Christmas from the day after Thanksgiving to Dec 19;
  // New Year Dec 20 - Jan 10; Winter Wonderland Jan 11 - Jan 31;
  // Valentine's Day Feb 1 - Feb 14; St Patrick's Day Mar 1 - Mar 17.
  // ?season=tg / xmas / ny / winter / valentine / stpatricks / off to force.
  (function(){{
    var d=new Date(), first=new Date(d.getFullYear(),10,1).getDay(), tday=1+((4-first+7)%7)+21;
    var q=(location.search.match(/season=([a-z]+)/)||[])[1];
    var cls = q ? (q==='tg' ? 'season-tg' : q==='xmas' ? 'season-xmas' : q==='ny' ? 'season-ny' : q==='winter' ? 'season-ww' : q==='valentine' ? 'season-vd' : q==='stpatricks' ? 'season-sp' : '')
                : (d.getMonth()===10 && d.getDate()<=tday) ? 'season-tg'
                : ((d.getMonth()===10 && d.getDate()>tday) || (d.getMonth()===11 && d.getDate()<=19)) ? 'season-xmas'
                : ((d.getMonth()===11 && d.getDate()>=20) || (d.getMonth()===0 && d.getDate()<=10)) ? 'season-ny'
                : (d.getMonth()===0) ? 'season-ww'
                : (d.getMonth()===1 && d.getDate()<=14) ? 'season-vd'
                : (d.getMonth()===2 && d.getDate()<=17) ? 'season-sp' : '';
    var root=st.firstElementChild; if(cls && root) root.classList.add(cls);
    // The margin around the menu (from ?fit) takes the theme's background colour, so no border shows.
    if(root){{ var rs=getComputedStyle(root), c=rs.backgroundColor, g=rs.backgroundImage, de=document.documentElement;
      if(c && c!=='transparent' && c!=='rgba(0, 0, 0, 0)'){{ de.style.background=c; document.body.style.background=c; }}
      if(g && g!=='none'){{ de.style.background=g; de.style.backgroundSize='100% 100%'; document.body.style.background='transparent'; }} }}
  }})();
  // Scheduled removals: anything with data-until="YYYY-MM-DD" disappears from that date (e.g. NEW badges).
  [].forEach.call(document.querySelectorAll('[data-until]'), function(e){{
    if(new Date() >= new Date(e.getAttribute('data-until')+'T00:00:00')) e.parentNode.removeChild(e);
  }});
  // ---- Wall clock. Every TV runs its timed effects (sleigh, light chase, ripples, gusts, fireworks, snowman)
  // from internet time - the web server's clock - not from its own clock, so the six TVs stay in step even
  // if an onn's clock is a few seconds out. Each TV re-lines itself up every minute so nothing drifts.
  //   data-sync="period,offset"  loop on the wall clock (only the element's last animation is synced)
  //   data-wave="N" (+data-period, +data-gap)  screen N runs (N-1)*gap seconds after screen 1
  //   ?clock=1  shows the synced clock in the corner, to check the TVs against each other
  var OFF=0, SRC='this TV’s own clock';           // OFF = internet time minus this TV's clock (ms)
  function now(){{ return Date.now()+OFF; }}
  var P=180, GAP=1.0, synced=[];
  [].forEach.call(document.querySelectorAll('[data-sync]'), function(e){{
    var v=e.getAttribute('data-sync').split(','); synced.push({{e:e, P:+v[0], o:+v[1], last:true}});
  }});
  [].forEach.call(document.querySelectorAll('[data-wave]'), function(e){{
    var n=+e.getAttribute('data-wave');
    synced.push({{e:e, P:+e.getAttribute('data-period')||P, o:(n-1)*(+e.getAttribute('data-gap')||GAP), last:false}});
  }});
  function setDelays(){{   // first pass with CSS delays (works on any browser)
    var s=now()/1000;
    synced.forEach(function(x){{
      var t=((s-x.o)%x.P+x.P)%x.P, val=(-t).toFixed(3)+'s', e=x.e, parts=(e.style.animationDelay||'').split(',');
      if(x.last && parts.length>1){{ parts[parts.length-1]=val; e.style.animationDelay=parts.join(','); }}
      else e.style.animationDelay=val;
    }});
  }}
  function align(force){{  // exact pass: put each running animation at the right moment of its loop
    // fly-bys (wallfly) are never nudged while one is on screen or about to fly, except on the first pass
    var s=now();
    synced.forEach(function(x){{
      if(!x.e.getAnimations) return;
      var an=x.e.getAnimations(); if(!an.length) return;      // hidden (other season) -> nothing running
      if(x.last) an=[an[an.length-1]];
      var Pm=x.P*1000, want=((s-x.o*1000)%Pm+Pm)%Pm;
      an.forEach(function(a){{
        try{{ var d=+(a.effect.getTiming().delay)||0;
          if(!force && a.animationName==='wallfly'){{ var cur=((a.currentTime-d)%Pm+Pm)%Pm; if(cur<7000 || want<7000 || cur>Pm-1000 || want>Pm-1000) return; }}
          var c=((want+d)%Pm+Pm)%Pm; while(c-d<0) c+=Pm; a.currentTime=c; }}catch(err){{}}
      }});
    }});
  }}
  function syncServer(done){{  // read the web server's clock from the Date header of a few quick requests
    if(!window.fetch || location.protocol.indexOf('http')!==0){{ done(); return; }}
    var lo=-Infinity, hi=Infinity, n=0;
    function probe(){{
      var t0=Date.now();
      fetch(location.pathname+'?z='+t0+'.'+Math.floor(Math.random()*1e6), {{method:'HEAD', cache:'no-store'}}).then(function(r){{
        var t1=Date.now(), S=Date.parse(r.headers.get('Date')||'');
        if(!isNaN(S) && t1-t0<1500){{ lo=Math.max(lo,S-t1); hi=Math.min(hi,S+1000-t0); }}
        next();
      }}, next);
    }}
    function next(){{
      n++;
      if(n<14 && !(hi-lo<150)) {{ setTimeout(probe, 170); return; }}
      if(lo<=hi && hi-lo<1200 && Math.abs(lo)<6*3600e3){{ OFF=(lo+hi)/2; SRC='internet time'; }}
      done();
    }}
    probe();
  }}
  setDelays();
  (window.requestAnimationFrame||setTimeout)(function(){{ align(true); }});
  syncServer(function(){{ setDelays(); align(true); }});
  setInterval(align, 60*1000);
  setInterval(function(){{ syncServer(align); }}, 5*60*1000);
  document.addEventListener('visibilitychange', function(){{ if(!document.hidden) align(true); }});
  if(/[?&]clock=1/.test(location.search)){{
    var ck=document.createElement('div');
    ck.style.cssText='position:fixed;left:12px;bottom:12px;z-index:9999;background:rgba(0,0,0,.82);color:#7CFFB0;font:700 44px/1.15 monospace;padding:10px 18px;border-radius:12px;white-space:pre';
    document.body.appendChild(ck);
    var p2=function(v){{ return (v<10?'0':'')+v; }};
    setInterval(function(){{
      var d=new Date(now()), dev=-OFF/1000;
      ck.textContent=p2(d.getHours())+':'+p2(d.getMinutes())+':'+p2(d.getSeconds())+'.'+Math.floor(d.getMilliseconds()/100)
        +'\\n'+(SRC==='internet time' ? 'TV clock '+(Math.abs(dev)<0.05 ? 'spot on' : Math.abs(dev).toFixed(1)+'s '+(dev>0?'fast':'slow')) : 'using '+SRC);
    }}, 50);
  }}
  // Pick up menu changes automatically: reload every 15 minutes.
  setTimeout(function(){{ location.reload(); }}, 15*60*1000);
}})();
</script>
'''+SOLD_OUT+'''</body>
</html>
'''
open(out, 'w', encoding='utf-8').write(page)
print('wrote', out, len(page), 'bytes; background', bg)
