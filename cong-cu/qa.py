"""Chấm toàn bộ tài sản (đạt từ 7/10), ghi tai-san/qa.csv + qa.json và dựng bảng ảnh tai-san/bang/*.jpg.
    python3 cong-cu/qa.py
Hình: máy đo (dựng không lỗi, không số hỏng, ảnh không trống) + điểm chấm bằng mắt trong cham-mat.py.
Tiếng: 5 điểm kỹ thuật (độ lớn, đỉnh, khoảng lặng đầu, cân hai bên, mối nối vòng) + 5 điểm hai mô hình nhận dạng tiếng có nghe ra đúng loại không."""
import csv, json, pathlib, importlib.util, sys
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont, ImageStat
G = pathlib.Path(__file__).resolve().parent.parent; TS = G / 'tai-san'
def nap(t, f): s = importlib.util.spec_from_file_location(t, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
mat = nap('mat', G / 'cong-cu/cham-mat.py'); nhan = nap('nhan', TS / 'am/cong-cu/dich-nghe.py')
DM = json.loads((TS / 'danh-muc.json').read_text('utf8')); DO = json.loads((TS / 'anh-mau/do.json').read_text('utf8')); AM = {m['ma']: m for m in json.loads((TS / 'am/do-am.json').read_text('utf8'))}; NG = json.loads((TS / 'am/nghe-am.json').read_text('utf8'))
MUC = {'Tiếng nền': -27, 'Tiếng hiệu ứng': -16, 'Tiếng con vật': -16, 'Nhạc nền': -18}
def hinh(d):
    f = TS / 'anh-mau' / f"{d['ma']}.webp"; o = DO.get(d['ma'])
    if not f.exists() or not o: return 0, 'thiếu ảnh mẫu'
    if o.get('nan') or o.get('loi'): return 0, 'lỗi dựng'
    if max(ImageStat.Stat(Image.open(f).convert('RGB')).stddev) < 4: return 0, 'ảnh trống'
    return mat.diem(d['ma']), 'mắt + máy đo'
def tieng(d):
    m = AM.get(d['ma'])
    if not m or not (TS / 'am/tep' / f"{d['ma']}.ogg").exists(): return 0, 'thiếu tệp'
    t = MUC.get(m['con'], -15); k = 2 if m['dinh'] <= -1 and (abs(m['lufs'] - t) <= 1.5 or m['dinh'] >= -3) else 0; k += (m['vong'] or m['lang_dau_ms'] <= 150) + (abs(m['can_doi']) <= 3 and m['lech_1_chieu'] < .01) + (not m['vong'] or m['vap'] <= 2)
    dung = set(('Music' if m['con'] == 'Nhạc nền' else nhan.D[nhan_ten(m)]).split('|')); h = nhan.hang(d['ma'], m['ten'], m['con'], NG); b = min(h.values()); n = (4 if b == 1 else 3 if b <= 3 else 2 if b <= 5 else 0) + (max(h.values()) <= 5); s = k + n
    chac = [a for t_ in NG[d['ma']].values() for a, _ in t_[:5] if a in dung and a not in ('Music', 'Sound effect')]
    if m['con'] == 'Nhạc nền': return min(s, 8), 'máy đo; giai điệu chưa có người nghe'  # máy chỉ biết đó là nhạc, không biết hay dở
    return (min(s, 7.5), 'máy đo; tiếng cách điệu, máy chỉ nghe ra tiếng hiệu ứng') if not chac else (float(s), 'máy đo + 2 tai máy')
def nhan_ten(m): return m['ten'].split(': ', 1)[1]
R = []
for d in DM:
    s, c = tieng(d) if d['nhom'] == 'Âm thanh' else hinh(d); R.append({**{k: d[k] for k in ('ma', 'nhom', 'con', 'ten', 'loai')}, 'diem': float(s), 'cach_cham': c, 'ket_qua': 'ĐẠT' if s >= 7 else 'LÀM LẠI', 'tep': f"tai-san/am/tep/{d['ma']}.ogg" if d['nhom'] == 'Âm thanh' else f"tai-san/anh-mau/{d['ma']}.webp"})
(TS / 'qa.json').write_text(json.dumps(R, ensure_ascii=False, indent=0), 'utf8')
with open(TS / 'qa.csv', 'w', newline='', encoding='utf-8-sig') as f: w = csv.DictWriter(f, R[0].keys()); w.writeheader(); w.writerows(R)
N = defaultdict(list)
for r in R: N[r['nhom']].append(r)
for n, L in N.items(): D = [r['diem'] for r in L]; print(f"{n:22} {len(L):4}  TB {sum(D) / len(D):.2f}  thấp nhất {min(D)}  đạt {sum(x >= 7 for x in D)}")
print('TỔNG', len(R), 'đạt', sum(r['diem'] >= 7 for r in R)); [print('LÀM LẠI', r['ma'], r['ten'], r['diem'], r['cach_cham']) for r in R if r['diem'] < 7]
if '--bang' in sys.argv:
    (TS / 'bang').mkdir(exist_ok=True); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 11); C, S = 10, 168
    for n, L in N.items():
        if n == 'Âm thanh': continue
        p = L[0]['ma'][:2]
        for k in range(0, len(L), 120):
            M = L[k:k + 120]; im = Image.new('RGB', (C * S, -(-len(M) // C) * (S + 30)), '#fbf6ea'); g = ImageDraw.Draw(im)
            for i, r in enumerate(M):
                x, y = i % C * S, i // C * (S + 30); im.paste(Image.open(G / r['tep']).convert('RGB').resize((S - 6, S - 6), 3), (x + 3, y + 3)); g.text((x + 4, y + S - 1), f"{r['ma']}  {r['diem']:g}/10", fill='#c0392b', font=F); t = r['ten']; g.text((x + 4, y + S + 12), t if len(t) < 25 else t[:23] + '…', fill='#333', font=F)
            im.save(TS / 'bang' / f"{p}-{k // 120 + 1}.jpg", quality=84)
