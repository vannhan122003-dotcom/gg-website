"""One contact sheet of the pictures (or of the video stills)."""
import glob, sys
from PIL import Image, ImageDraw

files = sorted(glob.glob(sys.argv[1]))
w, h = 640, 360
s = Image.new('RGB', (w * 3, h * ((len(files) + 2) // 3)), 'white')
d = ImageDraw.Draw(s)
for n, f in enumerate(files):
    im = Image.open(f).convert('RGB')
    im.thumbnail((w - 6, h - 6))
    x, y = (n % 3) * w, (n // 3) * h
    s.paste(im, (x, y))
    d.rectangle([x, y, x + 150, y + 18], fill='black')
    d.text((x + 4, y + 4), f.split('/')[-1], fill='white')
s.save(sys.argv[2])
