"""Xếp khung xem thử thành bảng: python3 xuong/bang.py <thư mục khung> <ra.jpg> [cột] [từ] [đến]"""
import sys, glob, os, json
from PIL import Image, ImageDraw, ImageFont
d, ra, cot, a, b = (sys.argv[1:] + ['10', '0', '999'][len(sys.argv) - 3:])[:5]; cot, a, b = int(cot), int(a), int(b)
F = [f for f in sorted(glob.glob(d + '/*/*.jpg')) if a <= int(f.split('/')[-2]) <= b]; W, H = 200, 356; S = Image.new('RGB', (W * cot, H * -(-len(F) // cot)), '#222'); fo = ImageFont.load_default(26)
for i, f in enumerate(F): im = Image.open(f).resize((W, H)); ImageDraw.Draw(im).text((5, 2), f.split('/')[-2].lstrip('0') or '0', fill='#ff0', font=fo, stroke_width=3, stroke_fill='#000'); S.paste(im, (i % cot * W, i // cot * H))
S.save(ra, quality=85); print(len(F), S.size)
