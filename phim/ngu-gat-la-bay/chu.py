"""Phụ đề từng cụm khớp giọng: python3 chu.py  -> chu.json. '|' tách cụm, '*' từ khóa đỏ, ',' chỗ ngắt hơi."""
import sys, json, pathlib, numpy as np, soundfile as sf
G = pathlib.Path(__file__).resolve().parent; D = json.loads((G / 'dung.json').read_text('utf8')); T = G / 'giong'
CAU = ['Ở thị trấn|của Bi,|hễ ai|NGỦ* GẬT*|là BAY* lên trời', 'Thầy Nghiêm|đang giảng bài,|gật một cái,|DÍNH* luôn|lên TRẦN* NHÀ*', 'Bác bảo vệ|trực đêm,|sáng ra|phải lấy SÀO*|khều xuống', 'Mà Bi lại là|CHÚA* NGỦ* GẬT*',
       'Thế nên mẹ|BUỘC* DÂY*|vào chân Bi,|dắt đi học|như THẢ* DIỀU*', 'Một hôm,|con diều của Mít|mắc tít|trên NGỌN* CÂY*,|cả làng|BÓ* TAY*', 'Bi nhìn lên,|ngáp một cái,|rồi KHÒ*!', 'Thế là Bi|BAY* VÈO* lên,|gỡ được|con diều', 'Cả làng|VỖ* TAY*|ầm ầm!', 'Nhưng mà|vỗ TO* QUÁ*', 'Bi TỈNH* NGỦ*|mất rồi!']
W = {k: sf.read(T / f'{k}.flac')[0].mean(1) for k in {c['tep'] for c in D['loi']}}; M = {k: json.loads((T / f'{k}.json').read_text('utf8')) for k in W}; R = []; V = D.get('tocdo', 1.)
for c, s in zip(D['loi'], CAU):
    a, b = c.get('cat') or (M[c['tep']][c['i']]['bat_dau'], M[c['tep']][c['i']]['ket_thuc']); x = W[c['tep']][int(a * 48000):int(b * 48000)]; n = len(x) // 480; e = 20 * np.log10(np.sqrt((x[:n * 480].reshape(n, 480) ** 2).mean(1)) + 1e-6); lang = e < e.max() - 25; P, i = [], 0
    while i < n:
        j = i
        while j < n and lang[j] == lang[i]: j += 1
        if lang[i] and j - i >= 5 and i > 8 and j < n - 5: P.append((i / 100, j / 100))
        i = j
    cum = [q.split() for q in s.split('|')]; am = [len(q) for q in cum]; tong = sum(am); ngat = [k for k, q in enumerate(s.split('|')[:-1]) if q.endswith(',')]; dai = b - a; moc, dung = [(0., 0)], []
    for k in ngat:  # chỗ ngắt gần vị trí dự đoán nhất
        du = sum(am[:k + 1]) / tong * dai; u = [p for p in P if p not in dung and abs((p[0] + p[1]) / 2 - du) < .55 and p[0] > moc[-1][0]]
        if u: p = max(u, key=lambda p: (p[1] - p[0]) - .25 * abs((p[0] + p[1]) / 2 - du)); dung.append(p); moc.append((p[1], k + 1))
    moc.append((dai, len(cum)))
    for (t0, k0), (t1, k1) in zip(moc, moc[1:]):
        N = sum(am[k0:k1]); t = t0; t1_ = t1 if t1 == dai else next(p[0] for p in dung if p[1] == t1)
        for k in range(k0, k1): d = (t1_ - t0) * am[k] / N; R.append({'t': round(c['t'] + t / V - .03, 3), 'd': round(d / V, 3), 'chu': [[w.replace('*', '').strip(','), int('*' in w)] for w in cum[k]]}); t += d
for q, r in zip(R, R[1:]): q['het'] = round(min(r['t'], q['t'] + q['d'] + .30), 3)
R[-1]['het'] = round(R[-1]['t'] + R[-1]['d'] + .25, 3)
(G / 'chu.json').write_text(json.dumps(R, ensure_ascii=False, indent=0), 'utf8'); [print(r['t'], r['het'], ' '.join(w for w, _ in r['chu'])) for r in R]
