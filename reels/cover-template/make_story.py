#!/usr/bin/env python3
"""Story Instagram/Facebook Immobilier International (1080x1920), avec toutes les infos du bien.
Usage: python3 make_story.py photo.jpg "Titre" "Lieu" "À VENDRE" "500 m²|HABITABLES;4|SUITES" "Prix : 1 350 000 €" "86924136" sortie.jpg
Logo en haut (zone sûre 250 px), titre, faits, prix, bloc contact (réf., WhatsApp, e-mail) au-dessus de la zone du bas (340 px)."""
import sys, os, shutil, subprocess, html, tempfile
from PIL import Image
photo, t1, t2, t3, bar, prix, ref, out = sys.argv[1:9]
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
body{{width:1080px;height:1920px;position:relative;color:#F6F1E6;text-align:center;overflow:hidden;background:linear-gradient(180deg,rgba(10,9,8,.62) 0%,rgba(10,9,8,.42) 30%,rgba(10,9,8,.5) 60%,rgba(10,9,8,.85) 100%),url(bg.jpg) center/cover}}
.logo{{position:absolute;top:230px;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-shadow:0 2px 14px rgba(0,0,0,.6)}}
.b{{font-family:C;font-size:104px;width:780px;display:flex;justify-content:space-between;line-height:1}}
.d{{font-family:M;font-weight:400;font-size:58px;width:780px;display:flex;justify-content:space-between;margin-top:18px;line-height:1}}
.rl{{width:110px;height:3px;background:#C8453B;margin:30px 0 24px}}
.f{{font-family:M;font-weight:500;font-size:20px;letter-spacing:.2em;margin-right:-.2em}}
.s{{font-family:M;font-weight:400;font-size:19px;letter-spacing:.5em;margin-right:-.5em;margin-top:22px;opacity:.9}}
.title{{position:absolute;top:620px;left:60px;right:60px;text-shadow:0 2px 6px rgba(0,0,0,.55),0 4px 30px rgba(0,0,0,.7)}}
.t1{{font-family:C;font-size:112px;line-height:1.05}}
.t2{{font-family:CI;font-size:56px;margin-top:14px}}
.t3{{font-family:M;font-weight:600;font-size:28px;letter-spacing:.42em;margin-right:-.42em;margin-top:40px}}
.bar{{position:absolute;top:1120px;left:90px;right:90px;background:rgba(24,21,18,.8);display:flex;justify-content:space-around;padding:28px 20px 24px}}
.c{{display:flex;flex-direction:column;align-items:center}}
.n{{font-family:C;font-size:60px;line-height:1}}
.u{{font-family:M;font-weight:500;font-size:19px;letter-spacing:.3em;margin-right:-.3em;margin-top:10px}}
.prix{{position:absolute;top:1370px;left:0;right:0;font-family:C;font-size:58px;color:#E4CC9A;text-shadow:0 2px 12px rgba(0,0,0,.6)}}
.ct{{position:absolute;top:1480px;left:90px;right:90px;border-top:1.5px solid #C9A96E;padding-top:26px;font-family:M;font-weight:500;font-size:27px;letter-spacing:.12em;line-height:1.7;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.ct b{{font-weight:700;color:#E4CC9A}}
</style></head><body>
<div class=logo><span class=b>{L1}</span><span class=d>{L2}</span><span class=rl></span><span class=f>MAISON FONDÉE EN 2001 · MARRAKECH</span><span class=s>IMMO-MAROC.COM</span></div>
<div class=title><div class=t1>{e(t1)}</div><div class=t2>{e(t2)}</div><div class=t3>{e(t3)}</div></div>
<div class=bar>{cells}</div>
<div class=prix>{e(prix)}</div>
<div class=ct><b>RÉF. {e(ref)}</b><br>WhatsApp +212 6 69 29 02 90<br>contact@immo-maroc.com</div>
</body></html>'''
open(os.path.join(d, 's.html'), 'w').write(s)
chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
png = os.path.join(d, 's.png')
subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1920', f'--screenshot={png}', 'file://' + os.path.join(d, 's.html')], check=True, stderr=subprocess.DEVNULL)
Image.open(png).convert('RGB').save(out, quality=92)
