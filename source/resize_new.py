"""Resize any card photo that is not yet in app/img to a 480 px JPEG, update credits.json, and write a contact sheet."""
import json, os, sys
from PIL import Image, ImageDraw
c = json.load(open('credits.json')); d = json.load(open('decks.json')); new = []
for k, v in d.items():
    for x in v['cards']:
        cr = c.get(x[0])
        if not cr: print('NO PHOTO', k, x[0]); continue
        src = cr['img']
        if os.path.exists('app/' + src) and src.endswith('.jpg'): continue
        im = Image.open(src)
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
        im = im.convert('RGB'); im.thumbnail((480, 480), Image.LANCZOS)
        dst = os.path.splitext(src)[0] + '.jpg'; im.save(dst, quality=80, optimize=True); im.save('app/' + dst, quality=80, optimize=True)
        cr['img'] = dst; new.append((k, x[0], dst, cr['license']))
json.dump(c, open('credits.json', 'w'), indent=1)
print(len(new), 'resized')
if len(sys.argv) > 1 and new:
    W, H, cols = 160, 120, 10; rows = (len(new) + cols - 1) // cols
    sh = Image.new('RGB', (W * cols, (H + 14) * rows), 'white'); dr = ImageDraw.Draw(sh)
    for i, (k, n, p, l) in enumerate(new):
        im = Image.open(p); im.thumbnail((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 14); sh.paste(im, (x, y)); dr.text((x + 2, y + H + 1), n[:24], fill='black')
    sh.save(sys.argv[1])
