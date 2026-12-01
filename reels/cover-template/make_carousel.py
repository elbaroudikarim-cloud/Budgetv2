#!/usr/bin/env python3
"""Carrousel Instagram/Facebook Immobilier International (1080x1350), photos du bien.
Usage: python3 make_carousel.py "86816836" dossier_sortie photo1.jpg photo2.jpg ...
Chaque diapo : photo plein cadre, petit logo (carte 2001) en haut, bandeau bas avec réf. + WhatsApp + e-mail, numéro n/N.
Dernière diapo : même photo + appel « Écrivez-nous » (WhatsApp, e-mail). Chrome headless requis."""
import sys, os, shutil, subprocess, tempfile
from PIL import Image
ref, outdir = sys.argv[1], sys.argv[2]; photos = sys.argv[3:]
os.makedirs(outdir, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
L1 = ''.join(f'<i>{c}</i>' for c in 'IMMOBILIER'); L2 = ''.join(f'<i>{c}</i>' for c in 'INTERNATIONAL')
n = len(photos)
for k, p in enumerate(photos, 1):
    d = tempfile.mkdtemp()
    for f in ('Cardo-Regular.ttf', 'Montserrat.ttf'): shutil.copy(os.path.join(here, f), d)
    im = Image.open(p).convert('RGB'); im.thumbnail((2200, 2200)); im.save(os.path.join(d, 'bg.jpg'), quality=90)
    s = f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:C;src:url(Cardo-Regular.ttf)}}@font-face{{font-family:M;src:url(Montserrat.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}i{{font-style:normal}}
body{{width:1080px;height:1350px;position:relative;color:#F6F1E6;overflow:hidden;background:linear-gradient(180deg,rgba(10,9,8,.55) 0%,rgba(10,9,8,0) 22%,rgba(10,9,8,0) 72%,rgba(10,9,8,.8) 100%),url(bg.jpg) center/cover}}
.logo{{position:absolute;top:44px;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-shadow:0 2px 12px rgba(0,0,0,.6)}}
.b{{font-family:C;font-size:50px;width:410px;display:flex;justify-content:space-between;line-height:1}}
.d{{font-family:M;font-size:30px;font-weight:400;width:410px;display:flex;justify-content:space-between;margin-top:10px;line-height:1}}
.rl{{width:70px;height:2px;background:#C8453B;margin:16px 0 12px}}
.f{{font-family:M;font-weight:500;font-size:13px;letter-spacing:.2em;margin-right:-.2em}}
.ft{{position:absolute;bottom:40px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:flex-end;font-family:M;font-weight:500;font-size:22px;letter-spacing:.1em;line-height:1.6;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
.ft b{{color:#E4CC9A;font-weight:700}}
.nb{{font-family:C;font-size:30px;letter-spacing:.1em}}
</style></head><body>
<div class=logo><span class=b>{L1}</span><span class=d>{L2}</span><span class=rl></span><span class=f>MAISON FONDÉE EN 2001 · MARRAKECH</span></div>
<div class=ft><div><b>RÉF. {ref}</b><br>WhatsApp +212 6 69 29 02 90 · contact@immo-maroc.com</div><div class=nb>{k} / {n}</div></div>
</body></html>'''
    open(os.path.join(d, 's.html'), 'w').write(s)
    png = os.path.join(d, 's.png')
    subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', f'--screenshot={png}', 'file://' + os.path.join(d, 's.html')], check=True, stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(os.path.join(outdir, f'carrousel-{ref}-{k:02d}.jpg'), quality=90)
print('ok', n)
