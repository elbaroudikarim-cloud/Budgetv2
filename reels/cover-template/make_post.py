#!/usr/bin/env python3
"""Photo de publication Immobilier International (1080x1350, 4:5), même style que make_cover.py (VALIDÉ 02/12/2026 par Karim) :
photo du bien assombrie, grand logo en haut, titre, barre de faits, prix, réf., WhatsApp, e-mail.
Usage: python3 make_post.py photo.jpg "Titre" "Sous-titre (lieu)" "À VENDRE" "10 000 m²|DE TERRAIN;9|SUITES;Piscine|CHAUFFÉE" "Prix sur demande" "86816836" sortie.jpg"""
import sys, os, shutil, subprocess, html, tempfile
from PIL import Image
photo, t1, t2, t3, bar, price, ref, out = sys.argv[1:9]
here = os.path.dirname(os.path.abspath(__file__))
d = tempfile.mkdtemp()
for f in ('Cardo-Regular.ttf', 'Cardo-Italic.ttf', 'Montserrat.ttf'): shutil.copy(os.path.join(here, f), d)
shutil.copy(photo, os.path.join(d, 'bg.jpg'))
e = html.escape
L1 = ''.join(f'<i>{c}</i>' for c in 'IMMOBILIER')
L2 = ''.join(f'<i>{c}</i>' for c in 'INTERNATIONAL')
cells = ''.join(f'<div class=c><span class=n>{e(a)}</span><span class=u>{e(b)}</span></div>' for a, b in (x.split('|') for x in bar.split(';') if x))
s = f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:C;src:url(Cardo-Regular.ttf)}}@font-face{{font-family:CI;src:url(Cardo-Italic.ttf)}}@font-face{{font-family:M;src:url(Montserrat.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}i{{font-style:normal}}
body{{width:1080px;height:1350px;position:relative;color:#F6F1E6;text-align:center;overflow:hidden;background:linear-gradient(180deg,rgba(10,9,8,.62) 0%,rgba(10,9,8,.46) 30%,rgba(10,9,8,.46) 58%,rgba(10,9,8,.8) 100%),url(bg.jpg) center/cover}}
.logo{{position:absolute;top:70px;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-shadow:0 2px 14px rgba(0,0,0,.6)}}
.b{{font-family:C;font-size:86px;width:700px;display:flex;justify-content:space-between;line-height:1}}
.d{{font-family:M;font-weight:400;font-size:52px;width:700px;display:flex;justify-content:space-between;margin-top:18px;line-height:1}}
.rl{{width:110px;height:3px;background:#C8453B;margin:28px 0 22px}}
.f{{font-family:M;font-weight:500;font-size:20px;letter-spacing:.2em;margin-right:-.2em}}
.s{{font-family:M;font-weight:400;font-size:19px;letter-spacing:.5em;margin-right:-.5em;margin-top:18px;opacity:.9}}
.title{{position:absolute;top:470px;left:60px;right:60px;text-shadow:0 2px 6px rgba(0,0,0,.55),0 4px 30px rgba(0,0,0,.7)}}
.t1{{font-family:C;font-size:104px;line-height:1.05}}
.t2{{font-family:CI;font-size:52px;margin-top:10px}}
.t3{{font-family:M;font-weight:600;font-size:26px;letter-spacing:.42em;margin-right:-.42em;margin-top:30px}}
.bar{{position:absolute;top:905px;left:90px;right:90px;background:rgba(24,21,18,.8);display:flex;justify-content:space-around;padding:24px 20px 22px}}
.c{{display:flex;flex-direction:column;align-items:center}}
.n{{font-family:C;font-size:56px;line-height:1}}
.u{{font-family:M;font-weight:500;font-size:18px;letter-spacing:.3em;margin-right:-.3em;margin-top:10px}}
.price{{position:absolute;top:1068px;left:0;right:0;font-family:C;font-size:50px;color:#D9C08C;text-shadow:0 2px 12px rgba(0,0,0,.6)}}
.ln{{position:absolute;top:1148px;left:90px;right:90px;height:1px;background:rgba(201,169,110,.7)}}
.ct{{position:absolute;top:1172px;left:0;right:0;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.r{{font-family:M;font-weight:700;font-size:26px;letter-spacing:.14em;color:#D9C08C}}
.w{{font-family:M;font-weight:500;font-size:28px;letter-spacing:.06em;margin-top:16px}}
.m{{font-family:M;font-weight:500;font-size:26px;letter-spacing:.06em;margin-top:10px}}
</style></head><body>
<div class=logo><span class=b>{L1}</span><span class=d>{L2}</span><span class=rl></span><span class=f>MAISON FONDÉE EN 2001 · MARRAKECH</span><span class=s>IMMO-MAROC.COM</span></div>
<div class=title><div class=t1>{e(t1)}</div><div class=t2>{e(t2)}</div><div class=t3>{e(t3)}</div></div><div class=bar>{cells}</div>
<div class=price>{e(price)}</div><div class=ln></div>
<div class=ct><div class=r>RÉF. {e(ref)}</div><div class=w>WhatsApp +212 6 69 29 02 90</div><div class=m>contact@immo-maroc.com</div></div>
</body></html>'''
open(os.path.join(d, 'c.html'), 'w').write(s)
chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
png = os.path.join(d, 'c.png')
subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', f'--screenshot={png}', 'file://' + os.path.join(d, 'c.html')], check=True, stderr=subprocess.DEVNULL)
Image.open(png).convert('RGB').save(out, quality=92)
