#!/usr/bin/env python3
"""Reel ligne éditoriale « Craftsmanship » (Immobilier International), 1080x1920, 30 i/s.
Plans : map (carte dorée sur fond encre), title, edito (lignes qui apparaissent une à une), chapter (I, II… en bas à gauche),
photo/vidéo sans texte (text vide), endcard (fond encre : titre, sous-titre, logo carte 2001, contacts).
Usage: python3 reel_craft.py config.json sortie.mp4"""
import sys, json, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, XF = 1080, 1920, 30, 0.5
NX = int(XF * FPS)
FD = '/home/claude/budgetv2/reels/cover-template/'
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
XF = cfg.get('xf', XF); NX = int(XF * FPS); K = cfg.get('scale', 1.0)
INK = (15, 13, 11)
GOLD = (201, 169, 110, 255); WHITE = (246, 241, 230, 255); RED = (200, 69, 59, 255)
def F(n, s, wt=None):
    f = ImageFont.truetype(FD + n, int(s * K))
    if n == 'Montserrat.ttf': f.set_variation_by_axes([wt or 500])
    return f
CR, CI, MO = 'Cardo-Regular.ttf', 'Cardo-Italic.ttf', 'Montserrat.ttf'

def L(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def spaced(d, y, txt, font, sp, fill, x=None, align='c'):
    ws = [d.textlength(c, font=font) for c in txt]; tot = sum(ws) + sp * (len(txt) - 1)
    xx = (W - tot) / 2 if align == 'c' else x
    for c, w in zip(txt, ws): d.text((xx, y), c, font=font, fill=fill); xx += w + sp
def centered(d, y, txt, font, fill): d.text((W / 2 - d.textlength(txt, font=font) / 2, y), txt, font=font, fill=fill)
def shadow(im, k=1.0):
    a = np.array(im); al = a[:, :, 3].astype(np.float32)
    sh = np.maximum(cv2.GaussianBlur(al, (0, 0), 14) * 0.8 * k, cv2.GaussianBlur(al, (0, 0), 3) * 0.55 * k)
    b = np.zeros_like(a); b[:, :, 3] = np.clip(sh, 0, 255).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(b), im)
def arr(im):
    a = np.array(im).astype(np.float32); return a[:, :, 2::-1], a[:, :, 3:4] / 255
def comp(f, layer, t):
    if t <= 0: return f
    rgb, a = layer; a = a * t; return f * (1 - a) + rgb * a
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def header():
    im = L(); d = ImageDraw.Draw(im)
    spaced(d, 150, cfg.get('header', cfg['series']).upper(), F(MO, 22, 600), 7, WHITE)
    spaced(d, 150 + int(38 * K), cfg.get('header_sub', 'MARRAKECH · LA MÉDINA'), F(MO, 16, 600), 5, GOLD)
    return arr(shadow(im))
HEAD = header()

def title_layers(p):
    im = L(); d = ImageDraw.Draw(im)
    spaced(d, 790, 'IMMOBILIER INTERNATIONAL', F(MO, 22, 600), 7, WHITE)
    bs = 92
    while ImageDraw.Draw(L()).textlength(p.get('big', cfg['series']), font=F(CR, bs)) > 960: bs -= 2
    centered(d, 840, p.get('big', cfg['series']), F(CR, bs), WHITE)
    centered(d, 840 + int(118 * K), p['text'], F(CI, 54), WHITE)
    d.rectangle([W / 2 - 30, 840 + int(205 * K), W / 2 + 30, 840 + int(205 * K) + 1], fill=GOLD)
    return [arr(shadow(im))]
def edito_layers(p):
    lines = p['text'].split('|'); out = []
    f = F(CI, 62); lh = int(76 * K); y0 = 1250 - len(lines) * lh // 2
    im = L(); d = ImageDraw.Draw(im); d.rectangle([W / 2 - 30, y0 - 40, W / 2 + 30, y0 - 39], fill=GOLD); out.append(arr(shadow(im)))
    for i, l in enumerate(lines):
        im = L(); d = ImageDraw.Draw(im); centered(d, y0 + i * lh, l, f, WHITE); out.append(arr(shadow(im)))
    return out
def label_layers(p):
    lab, ph = p['text'].split('|', 1); lines = ph.split('|'); f = F(CI, 60); lh = int(74 * K); y0 = 1250 - len(lines) * lh // 2
    im = L(); d = ImageDraw.Draw(im)
    spaced(d, y0 - int(80 * K), lab.upper(), F(MO, 23, 700), 7, (228, 204, 154, 255)); d.rectangle([W / 2 - 34, y0 - int(30 * K), W / 2 + 34, y0 - int(30 * K) + 1], fill=GOLD)
    for i, l in enumerate(lines): centered(d, y0 + i * lh, l, f, WHITE)
    return [arr(shadow(im))]
def chapter_layers(p):
    num, name = p['text'].split('|')[0], p['text'].split('|')[1]; sub = p['text'].split('|')[2] if p['text'].count('|') > 1 else ''
    im = L(); d = ImageDraw.Draw(im); x = 96; y = 1290
    d.rectangle([x, y - 26, x + 40, y - 25], fill=GOLD)
    d.text((x, y), num, font=F(CI, 52), fill=GOLD); nx = x + d.textlength(num, font=F(CI, 52)) + 18
    d.text((nx, y - 4), name, font=F(CR, 66), fill=WHITE)
    for i, s in enumerate(sub.split('/')):
        if s: spaced(d, y + 92 + i * 30, s.strip(), F(MO, 19, 600), 3, WHITE, x=x, align='l')
    return [arr(shadow(im))]

def map_frames(p, n):
    rng = np.random.default_rng(7); cx, cy = 540, 640
    segs = [((cx - 300, cy - 380), (cx, cy - 40), (cx + 60, cy + 300)), ((cx + 180, cy - 460), (cx + 120, cy - 120), (cx + 40, cy - 10)),
            ((cx - 440, cy - 140), (cx - 120, cy - 80), (cx, cy + 20), (cx + 460, cy + 120)), ((cx - 420, cy + 240), (cx - 60, cy + 30), (cx + 420, cy - 140)),
            ((cx - 200, cy + 600), (cx - 40, cy + 380), (cx + 260, cy + 460)), ((cx - 40, cy + 380), (cx - 80, cy + 760)), ((cx + 180, cy + 220), (cx + 340, cy + 640))]
    txt = L(); d = ImageDraw.Draw(txt)
    spaced(d, cy - 330, p.get('top', 'MARRAKECH'), F(MO, 26, 500), 10, WHITE)
    t2 = L(); d2 = ImageDraw.Draw(t2); centered(d2, cy - 290, p['text'], F(CI, 52), GOLD)
    t3 = L(); d3 = ImageDraw.Draw(t3)
    for i, l in enumerate(p.get('list', '').split('|')):
        if l: spaced(d3, cy + 90 + i * 40, l, F(MO, 22, 600), 3, WHITE)
    txt, t2, t3 = arr(txt), arr(t2), arr(t3)
    for i in range(n):
        t = i / FPS; im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im)
        for k, s in enumerate(segs):
            pr = ease((t - 0.2 - k * 0.12) / 1.4)
            if pr <= 0: continue
            pts = [np.array(q, float) for q in s]; lens = [np.linalg.norm(pts[j + 1] - pts[j]) for j in range(len(pts) - 1)]
            tot = sum(lens) * pr; acc = [tuple(pts[0])]
            for j, l in enumerate(lens):
                if tot <= 0: break
                u = min(1, tot / l); acc.append(tuple(pts[j] + (pts[j + 1] - pts[j]) * u)); tot -= l
            d.line(acc, fill=(150, 125, 80), width=2)
        if t > 1.6:
            a = ease((t - 1.6) / 0.4); r = 9
            d.ellipse([cx + 40 - r, cy - 10 - r, cx + 40 + r, cy - 10 + r], outline=(201, 169, 110), width=2)
            d.ellipse([cx + 40 - 4, cy - 14, cx + 44, cy - 6], fill=(201, 169, 110))
        f = np.array(im)[:, :, ::-1].astype(np.float32)
        f = comp(f, txt, ease(t / 0.6)); f = comp(f, t2, ease((t - 0.5) / 0.6)); f = comp(f, t3, ease((t - 1.6) / 0.6))
        yield f

def F0(n, s, wt=None):
    f = ImageFont.truetype(FD + n, int(s * 1.1))
    if n == 'Montserrat.ttf': f.set_variation_by_axes([wt or 500])
    return f
def end_frames(p, n):
    im = L(); d = ImageDraw.Draw(im)
    centered(d, 560, cfg.get('end_title', cfg['series']), F0(CI, 76), WHITE)
    centered(d, 668, p.get('text', ''), F0(CI, 40), (246, 241, 230, 220))
    d.rectangle([W / 2 - 30, 750, W / 2 + 30, 751], fill=GOLD)
    b, s = F0(CR, 86), F0(MO, 52, 500)
    def just(y, txt, font, width):
        ws = [d.textlength(c, font=font) for c in txt]; sp = (width - sum(ws)) / (len(txt) - 1); x = W / 2 - width / 2
        for c, w in zip(txt, ws): d.text((x, y), c, font=font, fill=WHITE); x += w + sp
    just(820, 'IMMOBILIER', b, 700); just(930, 'INTERNATIONAL', s, 700)
    d.rectangle([W / 2 - 50, 1028, W / 2 + 50, 1030], fill=RED)
    spaced(d, 1058, cfg.get('sign', 'MAISON FONDÉE EN 2001 · MARRAKECH'), F0(MO, 20, 500), 5, WHITE)
    centered(d, 1160, 'WhatsApp +212 6 69 29 02 90', F0(CR, 44), WHITE)
    centered(d, 1230, 'contact@immo-maroc.com', F0(CI, 34), (246, 241, 230, 220))
    spaced(d, 1300, 'IMMO-MAROC.COM', F0(MO, 22, 600), 9, GOLD)
    if cfg.get('end_note'): centered(d, 1380, cfg['end_note'], F0(CI, 34), (246, 241, 230, 220))
    if cfg.get('credit'): spaced(d, 1560, cfg['credit'], F0(MO, 18, 500), 3, (246, 241, 230, 190))
    lay = arr(im)
    for i in range(n):
        f = np.full((H, W, 3), INK[::-1], np.float32); yield comp(f, lay, ease((i - NX) / 18))

def source(p):
    if p['src'].lower().endswith(('.mp4', '.mov')):
        cap = cv2.VideoCapture(p['src']); cap.set(cv2.CAP_PROP_POS_MSEC, p.get('ss', 0) * 1000); fr = []
        for _ in range(int(min(p['dur'], p.get('len', 99)) * FPS) + 2):
            ok, f = cap.read()
            if not ok: break
            if p.get('rot') == 90: f = cv2.rotate(f, cv2.ROTATE_90_CLOCKWISE)
            fr.append(f)
        return fr
    return [cv2.imread(p['src'])]

def media_frames(p, n):
    srcs = source(p); cx = p.get('cx', 0.5); z0, z1 = p.get('z', (1.0, 1.06)); kind = p.get('kind', 'plain')
    layers = {'title': title_layers, 'edito': edito_layers, 'chapter': chapter_layers, 'label': label_layers}.get(kind, lambda p: [])(p)
    dim = p.get('dim', 0.12)
    for i in range(n):
        im = srcs[min(i, len(srcs) - 1)]; h, w = im.shape[:2]; t = ease(i / max(n - 1, 1)); z = z0 + (z1 - z0) * t
        ch = min(h, w * H / W) / z; cw = ch * W / H; x0 = (w - cw) * cx; y0 = (h - ch) / 2
        M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
        f = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA if W / cw < 1 else cv2.INTER_CUBIC).astype(np.float32) * (1 - dim)
        out_t = ease((n - 1 - NX - i) / 14)
        if kind in ('edito', 'chapter', 'plain', 'label'): f = comp(f, HEAD, min(ease((i - NX) / 10), out_t))
        if kind == 'edito':
            for j, lay in enumerate(layers):
                f = comp(f, lay, min(ease((i - NX - j * 14) / 18), out_t))
        else:
            for lay in layers: f = comp(f, lay, min(ease((i - NX) / 18), out_t))
        yield f

plans = cfg['plans']
total = sum(p['dur'] for p in plans) - XF * (len(plans) - 1)
starts = []; t0 = 0
for p in plans: starts.append(t0); t0 += p['dur'] - XF
ins = ['-i', cfg['music']]; fc = [f"[1:a]volume={cfg.get('music_vol', 1.0)},atrim=0:{total + 0.4},afade=t=in:d=0.8,afade=t=out:st={total - 3.5}:d=3.8[m]"]; mix = ['[m]']; k = 2
for p, st in zip(plans, starts):
    if p.get('sound'):
        ins += ['-ss', str(p.get('ss', 0)), '-t', str(p['dur']), '-i', p['src']]
        ms = int(st * 1000); fc.append(f"[{k}:a]volume={p['sound']},afade=t=in:d=0.6,afade=t=out:st={p['dur'] - 1.0}:d=1.0,adelay={ms}|{ms}[s{k}]"); mix.append(f'[s{k}]'); k += 1
fc.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first[a]')
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + ins +
    ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-maxrate', '12M', '-bufsize', '24M',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
def put(f): ff.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
tail = []; lastf = None
for k, p in enumerate(plans):
    last = k == len(plans) - 1; n = int(round(p['dur'] * FPS)); newtail = []
    gen = {'map': map_frames, 'endcard': end_frames}.get(p.get('kind'), media_frames)(p, n)
    for i, f in enumerate(gen):
        if i < len(tail): w = (i + 1) / (len(tail) + 1); f = tail[i].astype(np.float32) * (1 - w) + f * w
        if not last and i >= n - NX: newtail.append(np.clip(f, 0, 255).astype(np.uint8))
        else: put(f)
        lastf = f
    tail = newtail
for i in range(10): put(lastf * (1 - (i + 1) / 10) + np.array(INK[::-1], np.float32) * ((i + 1) / 10))
ff.stdin.close(); ff.wait(); print('ok', round(total, 1), 's')
