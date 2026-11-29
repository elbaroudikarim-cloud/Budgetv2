#!/usr/bin/env python3
"""Couverture de Reel Instagram Immobilier International (1080x1920).
Usage: python3 make_cover.py photo.jpg "CATÉGORIE" "Nom du bien" "ligne de faits (ou vide)" sortie.jpg
Chrome headless requis (google-chrome ou chromium). Contenu au centre (la grille recadre en 3:4)."""
import sys, os, shutil, subprocess, html, tempfile
from PIL import Image
photo, cat, title, sub, out = sys.argv[1:6]
here = os.path.dirname(os.path.abspath(__file__))
d = tempfile.mkdtemp()
for f in ('Cardo-Regular.ttf', 'Montserrat.ttf'): shutil.copy(os.path.join(here, f), d)
shutil.copy(photo, os.path.join(d, 'bg.jpg'))
e = html.escape
s = f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:C;src:url(Cardo-Regular.ttf)}}@font-face{{font-family:M;src:url(Montserrat.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.18),rgba(0,0,0,.18)),url(bg.jpg) center/cover;display:flex;align-items:center;justify-content:center;color:#F6F1E6;text-align:center}}
.p{{width:900px;padding:22px;background:rgba(14,12,10,.74)}}
.f{{border:2px solid rgba(246,241,230,.85);padding:62px 30px 58px;display:flex;flex-direction:column;align-items:center}}
.a{{font-family:M;font-weight:500;font-size:24px;letter-spacing:.42em;margin-right:-.42em;border-bottom:2px solid #C9A96E;padding-bottom:13px;margin-bottom:16px}}
.b{{font-family:C;font-size:92px;letter-spacing:.15em;margin-right:-.15em;line-height:1}}
.d{{font-family:M;font-weight:500;font-size:26px;letter-spacing:.6em;margin-right:-.6em;margin-top:16px}}
.l{{width:80px;height:3px;background:#C9A96E;margin:50px 0 38px}}
.k{{font-family:M;font-weight:600;font-size:26px;letter-spacing:.3em;margin-right:-.3em;color:#C9A96E}}
.t{{font-family:C;font-size:84px;line-height:1.08;margin-top:22px}}
.s{{font-family:M;font-weight:500;font-size:24px;letter-spacing:.22em;margin-right:-.22em;color:#E8E1D3;margin-top:26px}}
</style></head><body><div class=p><div class=f><span class=a>IMMO-MAROC.COM</span><span class=b>IMMOBILIER</span><span class=d>INTERNATIONAL</span>
<div class=l></div><div class=k>{e(cat)}</div><div class=t>{e(title)}</div>{('<div class=s>'+e(sub)+'</div>') if sub else ''}</div></div></body></html>'''
open(os.path.join(d, 'c.html'), 'w').write(s)
chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
png = os.path.join(d, 'c.png')
subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1920', f'--screenshot={png}', 'file://' + os.path.join(d, 'c.html')], check=True, stderr=subprocess.DEVNULL)
Image.open(png).convert('RGB').save(out, quality=92)
