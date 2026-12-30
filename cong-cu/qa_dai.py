"""Chấm kho phim dài (tai-san/danh-muc-dai.json), ghi tai-san/qa-dai.csv + qa-dai.json, dựng bảng ảnh tai-san/bang/dai-*.jpg.
    python3 cong-cu/qa_dai.py [--bang]
Hình: máy đo (dựng không lỗi, không số hỏng, ảnh không trống) + điểm chấm bằng mắt trong cham-mat-dai.py.
Tiếng và nhạc: điểm máy (độ lớn, đỉnh, khoảng lặng, cân hai bên, mối nối vòng, khác nhau giữa các bài); chưa có người nghe nên tối đa 8."""
import csv, json, pathlib, importlib.util, sys
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont, ImageStat
G = pathlib.Path(__file__).resolve().parent.parent; TS = G / 'tai-san'
def nap(t, f): s = importlib.util.spec_from_file_location(t, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def doc(f): return json.loads(f.read_text('utf8')) if f.exists() else {}
mat = nap('mat', G / 'cong-cu/cham-mat-dai.py'); DM = doc(TS / 'danh-muc-dai.json'); DO = doc(TS / 'anh-mau/do.json'); AM = doc(TS / 'am/dai/do-am.json')
TIENG = ('Âm thanh', 'Bài nhạc')
def hinh(d):
    f = TS / 'anh-mau' / f"{d['ma']}.webp"; o = DO.get(d['ma'])
    if not f.exists() or not o: return None, 'chưa làm'
    if o.get('nan') or o.get('loi'): return 0, 'lỗi dựng'
    if max(ImageStat.Stat(Image.open(f).convert('RGB')).stddev) < 4: return 0, 'ảnh trống'
    if d['ma'][:2] not in mat.MAT: return None, 'chưa chấm'
    return mat.diem(d['ma']), 'mắt + máy đo'
def tieng(d):
    m = AM.get(d['ma'])
    if not m or not (TS / 'am/dai' / f"{d['ma']}.ogg").exists(): return None, 'chưa làm'
    return m['diem'], 'máy đo; chưa có người nghe'
R = []
for d in DM:
    t = d['nhom'] in TIENG; s, c = tieng(d) if t else hinh(d)
    if s is None: continue
    R.append({**{k: d.get(k) or '' for k in ('ma', 'nhom', 'ten', 'phim', 'muc')}, 'diem': float(s), 'cach_cham': c, 'ket_qua': 'ĐẠT' if s >= 7 else 'LÀM LẠI', 'tep': f"tai-san/am/dai/{d['ma']}.ogg" if t else f"tai-san/anh-mau/{d['ma']}.webp"})
(TS / 'qa-dai.json').write_text(json.dumps(R, ensure_ascii=False, indent=0), 'utf8')
with open(TS / 'qa-dai.csv', 'w', newline='', encoding='utf-8-sig') as f: w = csv.DictWriter(f, R[0].keys()); w.writeheader(); w.writerows(R)
N = defaultdict(list)
for r in R: N[r['nhom']].append(r)
for n, L in N.items(): D = [r['diem'] for r in L]; print(f"{n:22} {len(L):4}  TB {sum(D) / len(D):.2f}  thấp nhất {min(D)}  đạt {sum(x >= 7 for x in D)}")
print('TỔNG', len(R), '/', len(DM), 'đạt', sum(r['diem'] >= 7 for r in R)); [print('LÀM LẠI', r['ma'], r['ten'], r['diem'], r['cach_cham']) for r in R if r['diem'] < 7]
if '--bang' in sys.argv:
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 11); C, S = 10, 168
    P = defaultdict(list)
    for r in R:
        if r['nhom'] not in TIENG: P[r['ma'][:2]].append(r)
    for p, L in P.items():
        for k in range(0, len(L), 120):
            M = L[k:k + 120]; im = Image.new('RGB', (C * S, -(-len(M) // C) * (S + 30)), '#fbf6ea'); g = ImageDraw.Draw(im)
            for i, r in enumerate(M):
                x, y = i % C * S, i // C * (S + 30); im.paste(Image.open(G / r['tep']).convert('RGB').resize((S - 6, S - 6), 3), (x + 3, y + 3)); g.text((x + 4, y + S - 1), f"{r['ma']}  {r['diem']:g}/10", fill='#c0392b', font=F); t = r['ten']; g.text((x + 4, y + S + 12), t if len(t) < 25 else t[:23] + '…', fill='#333', font=F)
            im.save(TS / 'bang' / f"dai-{p}-{k // 120 + 1}.jpg", quality=84)
