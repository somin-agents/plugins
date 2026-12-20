#!/usr/bin/env python3
"""Draw a schematic (wireframe) creative for every concept in a concepts file.

A schematic is a layout idea, not a picture: it shows the format, where the headline, scene, logo,
offer badge and CTA sit, the exact copy, and a written description of the scene Claude proposes.
No photograph, illustration or brand logo is drawn. Use it as the creative brief for a designer or
production team, or next to a finished creative the user supplies.

Usage:
  python3 schematic.py --concepts concepts.json --out renders/ [--theme theme.json] [--scale 1]

concepts.json: {"brand": "...", "insights": [{"pillar_id": 1, "pillar": "...", "concepts": [
    {"key": "P1-T-01", "type": "TOFU", "subtype": "1.02 Problem / tension framing",
     "hook": "headline on the image", "body": "caption copy", "cta": "Book now" (BOFU only),
     "format": "4:5" | "1:1" | "9:16",
     "visual": {"layout": "photo" | "card" | "split" | "reel",
                "scene": "what the picture shows", "subject": "...", "setting": "...",
                "mood": "...", "text_zone": "top" | "bottom" | "left",
                "badge": "optional verified offer text", "shots": ["reel shot 1", "..."]}}]}]}
theme.json (optional): {"name": "...", "paper": "#FFFFFF", "ink": "#16201F", "accent": "#2DBF9C",
                        "soft": "#EAF7F3", "font": "/path/to/font.ttf"}
Writes <key>.png per concept and schematics.json (key -> file) into --out.
"""
import argparse, json, os, textwrap
from PIL import Image, ImageDraw, ImageFont

FORMATS = {'4:5': (1080, 1350), '1:1': (1080, 1080), '9:16': (1080, 1920), '16:9': (1920, 1080)}

def hexrgb(h, fb):
    try:
        h = (h or fb).lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except Exception:
        return hexrgb(fb, '#000000')

def font(path, size, bold=False):
    cands = [path] if path else []
    cands += ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
              '/System/Library/Fonts/Supplemental/Arial Bold.ttf' if bold else '/System/Library/Fonts/Supplemental/Arial.ttf']
    for c in cands:
        try:
            if c and os.path.exists(c): return ImageFont.truetype(c, size)
        except Exception:
            pass
    return ImageFont.load_default()

def wrap(d, text, f, width):
    words, lines, cur = (text or '').split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def dashed_rect(d, box, col, dash=18, w=3):
    x0, y0, x1, y1 = box
    for x in range(int(x0), int(x1), dash * 2):
        d.line([(x, y0), (min(x + dash, x1), y0)], fill=col, width=w); d.line([(x, y1), (min(x + dash, x1), y1)], fill=col, width=w)
    for y in range(int(y0), int(y1), dash * 2):
        d.line([(x0, y), (x0, min(y + dash, y1))], fill=col, width=w); d.line([(x1, y), (x1, min(y + dash, y1))], fill=col, width=w)

def draw(c, pillar, th, out):
    W, H = FORMATS.get(c.get('format') or '4:5', FORMATS['4:5'])
    paper, ink = hexrgb(th.get('paper'), '#FFFFFF'), hexrgb(th.get('ink'), '#16201F')
    acc, soft = hexrgb(th.get('accent'), '#2DBF9C'), hexrgb(th.get('soft'), '#EEF2F1')
    grey = tuple(int(0.55 * a + 0.45 * b) for a, b in zip(ink, paper))
    im = Image.new('RGB', (W, H), paper); d = ImageDraw.Draw(im)
    fp = th.get('font'); M = int(W * 0.06)
    fH, fB, fS, fT = font(fp, int(W * 0.062), True), font(fp, int(W * 0.03)), font(fp, int(W * 0.024)), font(fp, int(W * 0.022), True)
    v = c.get('visual') or {}
    zone = v.get('text_zone') or ('bottom' if (v.get('layout') or 'photo') == 'photo' else 'top')
    # tag strip
    tag = f"{c.get('key','')} · {c.get('type','')} · {c.get('subtype','')}"
    d.rectangle([0, 0, W, int(H * 0.045)], fill=ink); d.text((M, int(H * 0.011)), tag[:90], font=fT, fill=paper)
    top = int(H * 0.06)
    # logo zone (placeholder only: the real logo is placed, never drawn)
    lz = [M, top + 6, M + int(W * 0.22), top + 6 + int(H * 0.06)]
    dashed_rect(d, lz, grey, 10, 2); d.text((lz[0] + 12, lz[1] + 10), 'LOGO (real asset)', font=fS, fill=grey)
    # headline band
    hl = wrap(d, c.get('hook', ''), fH, W - 2 * M - 28)[:4]
    lh = int(fH.size * 1.18); band_h = len(hl) * lh + int(H * 0.04)
    band_y = top + int(H * 0.09) if zone == 'top' else H - band_h - int(H * 0.2)
    # scene area
    sc0 = top + int(H * 0.09) + (band_h if zone == 'top' else 0)
    sc1 = (H - int(H * 0.2)) if zone == 'top' else band_y - 10
    d.rectangle([M, sc0, W - M, sc1], fill=soft)
    for k in range(-H, W, 46): d.line([(M + k, sc1), (M + k + (sc1 - sc0), sc0)], fill=paper, width=2)
    d.rectangle([M, sc0, W - M, sc1], outline=grey, width=2)
    shots = v.get('shots') if v.get('layout') == 'reel' else None
    paras = (['REEL'] + list(shots)) if shots else [v.get('scene') or 'scene']
    extra = ' · '.join(x for x in [v.get('subject'), v.get('setting'), v.get('mood')] if x)
    tw_ = W - 2 * M - 40 - (int(W * 0.26) if v.get('badge') else 0)
    ty = sc0 + 20
    d.text((M + 20, ty), 'VISUAL IDEA', font=fT, fill=acc); ty += int(fT.size * 1.6)
    for para in paras:
        for ln in wrap(d, para, fB, tw_)[:6]: d.text((M + 20, ty), ln, font=fB, fill=ink); ty += int(fB.size * 1.3)
        ty += int(fB.size * 0.3)
    for ln in wrap(d, extra, fS, tw_)[:3]: d.text((M + 20, ty + 6), ln, font=fS, fill=grey); ty += int(fS.size * 1.3)
    # headline
    y = band_y + int(H * 0.02)
    for ln in hl: d.text((M + 28, y), ln, font=fH, fill=ink); y += lh
    d.rectangle([M, band_y, M + 10, band_y + band_h - 8], fill=acc)
    # badge
    if v.get('badge'):
        r = int(W * 0.11); cx, cy = W - M - r, sc0 + r + 20
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=acc)
        for i, ln in enumerate(wrap(d, v['badge'], fS, 2 * r - 20)[:3]):
            tw = d.textlength(ln, font=fS); d.text((cx - tw / 2, cy - fS.size * 1.2 + i * fS.size * 1.2), ln, font=fS, fill=paper)
    # body + CTA
    by = H - int(H * 0.18)
    for ln in wrap(d, c.get('body', ''), fS, W - 2 * M - (int(W * 0.3) if c.get('cta') else 0))[:4]:
        d.text((M, by), ln, font=fS, fill=grey); by += int(fS.size * 1.3)
    if c.get('cta'):
        cw = int(W * 0.26); x0, y0 = W - M - cw, H - int(H * 0.17)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + int(H * 0.06)], radius=int(H * 0.03), fill=acc)
        tw = d.textlength(c['cta'], font=fT); d.text((x0 + (cw - tw) / 2, y0 + int(H * 0.018)), c['cta'], font=fT, fill=paper)
    d.text((M, H - int(H * 0.04)), f"Schematic · {pillar} · {th.get('name','')} · format {c.get('format') or '4:5'}"[:110], font=fS, fill=grey)
    path = os.path.join(out, f"{c['key']}.png"); im.save(path); return path

def main():
    a = argparse.ArgumentParser(); a.add_argument('--concepts', required=True); a.add_argument('--out', required=True)
    a.add_argument('--theme'); a.add_argument('--scale', type=float, default=1.0)
    x = a.parse_args(); os.makedirs(x.out, exist_ok=True)
    C = json.load(open(x.concepts)); th = json.load(open(x.theme)) if x.theme else {}
    th.setdefault('name', C.get('brand', ''))
    done = {}
    for ins in C.get('insights', []):
        for c in ins.get('concepts', []):
            if not c.get('key'): continue
            done[c['key']] = draw(c, ins.get('pillar', ''), th, x.out)
    json.dump(done, open(os.path.join(x.out, 'schematics.json'), 'w'), indent=1)
    print('schematics', len(done), '->', x.out)

if __name__ == '__main__':
    main()
