"""Ráp nhạc nền cho một tập theo phan-am.csv, dài đúng số giây cần; có thể đặt hiệu ứng và trộn luôn với giọng Bi.
    python3 phoi-nhac.py <tập> <giây> <ra.wav> [--giong giong.wav] [--tieng "CH01@0.1 CH19@12.3:-4 AT031@20"]
Không có --giong: ra nhạc (và hiệu ứng) ở -18 LUFS. Có --giong: giọng -15, nhạc -27, hiệu ứng khoảng -20, cả bản -14 LUFS."""
import sys, csv, pathlib, subprocess, tempfile, importlib.util
import numpy as np, soundfile as sf
G = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(G), str(G.parent / 'am/cong-cu')]
_s = importlib.util.spec_from_file_location('lam_am', G.parent / 'am/cong-cu/lam-am.py'); LA = importlib.util.module_from_spec(_s); _s.loader.exec_module(LA)
SR = 48000; O = 60 / 88 * 4; kw = LA.kweight
# đoạn: số ô nhịp gốc, ô bắt đầu trong bản nhạc (0 là nửa thưa, 8 là nửa đầy), tăng giảm dB
DOAN = {'mo': (6, 8, 0), 'vd': (6, 8, 0), 'bi': (8, 0, -1.5), 'rac': (8, 4, 0), 'khung': (6, 8, 1), 'lang': (4, 0, -2), 'nghi': (6, 4, -.5), 'giai': (8, 8, 1), 'ket': (8, 8, 0)}
def doc(ma): return sf.read((G if ma[0] in 'NC' else G.parent / 'am') / 'tep' / f'{ma}.ogg')[0].T
def tap(n): return next(r for r in csv.DictReader(open(G / 'phan-am.csv', encoding='utf8')) if int(r['tap']) == n)
def chia(giay):
    """chia số ô nhịp cho từng đoạn theo tỉ lệ gốc, giữ tổng vừa đúng độ dài phim"""
    n = int(giay / O + .3); g = {k: v[0] for k, v in DOAN.items()}; T = sum(g.values()); x = {k: max(1, round(v * n / T)) for k, v in g.items()}
    while sum(x.values()) != n: d = 1 if sum(x.values()) < n else -1; k = max(g, key=lambda k: d * (g[k] * n / T - x[k]) if x[k] + d > 0 else -9); x[k] += d
    return x
def nhac(n, giay):
    r = tap(n); x = np.zeros((2, int((giay + 4) * SR))); t = 0; moc = []; F = int(.06 * SR); ch = chia(giay)
    def lap(ma, o0, so, db, t):
        y = doc(ma); L = y.shape[1]; a = int(round(o0 * O * SR)) - F; N = int(round(so * O * SR)) + 2 * F; z = y[:, (a + np.arange(N)) % L] * 10 ** (db / 20); w = np.sin(np.linspace(0, np.pi / 2, 2 * F)); z[:, :2 * F] *= w; z[:, -2 * F:] *= w[::-1]; cong(z, int(round(t * O * SR)) - F)
    def cong(z, i): j = max(0, -i); z = z[:, j:]; i = max(i, 0); m = min(z.shape[1], x.shape[1] - i); x[:, i:i + m] += z[:, :m]
    for k, (_, o0, db) in DOAN.items():
        so = ch[k]; ma = r[k]; moc.append((k, ma, round(t * O, 2)))
        if '+' in ma:
            a, b = ma.split('+'); d = max(0, so - 4)
            if d: lap(a, o0, d, db, t)
            cong(doc(b), int(round((t + d) * O * SR)))
        elif ma == 'NC16': cong(doc(ma)[:, int(round(max(0, 8 - so) * O * SR)):], int(round(t * O * SR)))
        else: lap(ma, o0, so, db, t)
        t += so
    x = x[:, :int(giay * SR)]; f = int(1.2 * SR); x[:, -f:] *= np.cos(np.linspace(0, np.pi / 2, f)); st = int(r['tong'])
    if st:
        with tempfile.TemporaryDirectory() as d: sf.write(f'{d}/a.wav', x.T, SR, 'FLOAT'); subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{d}/a.wav', '-af', f'rubberband=pitch={2 ** (st / 12)}:pitchq=quality', '-c:a', 'pcm_f32le', f'{d}/b.wav'], check=True); y = sf.read(f'{d}/b.wav')[0].T; x = np.pad(y, ((0, 0), (0, max(0, x.shape[1] - y.shape[1]))))[:, :x.shape[1]]
    return x * 10 ** ((-18 - kw(x)) / 20), moc
def tieng(s, N, goc=-18.):
    x = np.zeros((2, N))
    for c in s.split():
        ma, t = c.split('@'); t, *g = t.split(':'); y = doc(ma) * 10 ** ((float(g[0]) if g else 0) / 20); i = int(float(t) * SR); m = min(y.shape[1], N - i)
        if m > 0: x[:, i:i + m] += y[:, :m]
    return x
if __name__ == '__main__':
    A = sys.argv[1:]; op = {A[i]: A[i + 1] for i in range(3, len(A) - 1) if A[i].startswith('--')}; x, moc = nhac(int(A[0]), float(A[1])); s = tieng(op.get('--tieng', ''), x.shape[1])
    if '--giong' in op:
        v, sr = sf.read(op['--giong'], always_2d=True); assert sr == SR; v = v.T if v.shape[1] == 2 else np.repeat(v.T, 2, 0); v = np.pad(v, ((0, 0), (0, max(0, x.shape[1] - v.shape[1]))))[:, :x.shape[1]]; v *= 10 ** ((-15 - kw(v)) / 20)
        e = np.sqrt(np.convolve((v ** 2).mean(0)[::48], np.ones(200) / 200, 'same')); e = np.repeat(np.clip(e / .05, 0, 1), 48)[:x.shape[1]]; e = np.pad(e, (0, x.shape[1] - len(e)))  # nhạc lùi 4 dB khi có lời
        x = LA.master(v + x * 10 ** ((-6 - 4 * e) / 20) + s * 10 ** (-4 / 20), -14., -1.2)
    else: x = LA.master(x + s, -18., -2.)
    sf.write(A[2], x.T, SR, 'PCM_24'); print(' | '.join(f'{k} {m} {t}s' for k, m, t in moc)); print('dài', round(x.shape[1] / SR, 2), 'giây,', round(kw(x), 1), 'LUFS')
