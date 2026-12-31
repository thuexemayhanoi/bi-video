#!/usr/bin/env python3
"""da-dang.py 013=fSCRUiMmH5c … : ghi mã video vào seo.json rồi dựng lại phim-dai/lich-dang.csv từ các phim đã có lịch"""
import csv, json, sys
from pathlib import Path
G = Path(__file__).resolve().parents[2] / 'phim-dai'
for x in sys.argv[1:]:
    n, v = x.split('='); f = G / f'phim-{n}/seo.json'; d = json.loads(f.read_text())
    d['youtube'] = {'video_id': v, 'link': f'https://youtu.be/{v}'}; f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
R = []
for f in G.glob('phim-*/seo.json'):
    d = json.loads(f.read_text()); y = d.get('youtube', {}).get('link')
    if y and d.get('lich_dang'): R.append((d['lich_dang'], f.parent.name[5:], d['tieu_de'], d['dai_giay'], y))
R.sort(key=lambda r: (r[0][11:16] != '20:00', r[0]))
with open(G / 'lich-dang.csv', 'w', newline='', encoding='utf-8-sig') as o:
    w = csv.writer(o); w.writerow('STT,Phim,Ngày đăng,Giờ (VN),Tiêu đề,Dài (giây),Link,Trạng thái'.split(','))
    for i, (l, n, t, g, y) in enumerate(R, 1): w.writerow([i, n, f'{l[8:10]}/{l[5:7]}/{l[:4]}', l[11:16], t, g, y, 'Đã lên lịch'])
print(len(R), 'phim đã lên lịch')
