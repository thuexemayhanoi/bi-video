"""Trộn tiếng phim dài: giọng + nhạc theo đoạn + tiếng nền + tiếng động, ra −14 LUFS.   python3 xuong/dai/am.py <thư mục tạm> -> phim.wav"""
import sys, json, pathlib, subprocess, re, numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
G = pathlib.Path(__file__).resolve().parents[2] / 'tai-san'; SR = 48000; d = pathlib.Path(sys.argv[1]); P = json.loads((d / 'phim.json').read_text('utf8')); N = int(P['dai'] * SR); db = lambda v: 10 ** (v / 20); _k = {}
def tep(m):
    for q in ('am/dai', 'am/tep', 'am-chung/tep'):
        f = G / q / f'{m}.ogg'
        if f.exists(): return f
        f = list((G / q).glob(m + '[-_ .]*'))
        if f: return f[0]
    raise SystemExit('không có tệp tiếng ' + m)
def nap(f):
    f = str(f)
    if f not in _k: _k[f] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    return _k[f]
def dat(b, x, t, g=1.): i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
def lap(x, n, m=int(.6 * SR)):   # nối vòng có chồng mép
    m = min(m, len(x) // 4); y = np.zeros((n, 2), np.float32); i = 0; w = np.sin(np.linspace(0, np.pi / 2, m))[:, None]
    while i < n: z = x.copy(); z[:m] *= w if i else 1; z[-m:] *= w[::-1]; k = min(len(z), n - i); y[i:i + k] += z[:k]; i += len(x) - m
    return y
def luf(y):
    s = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', s)[-1])
loi, nh, fx = (np.zeros((N, 2), np.float32) for _ in range(3)); v = nap(d / 'giong.flac')
for t, a, b in P['giong']: i0 = max(0, int((a - .02) * SR)); x = v[i0:int((b + .2) * SR)].copy(); k = int(.12 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]; x[:480] *= np.linspace(0, 1, 480)[:, None]; dat(loi, x, max(0, t - .02))
D = P['doan'] + [['', P['dai']]]
for (k, a), (_, b) in zip(D, D[1:]):
    x = nap(tep(k)); n = int((b - a + .9) * SR); y = lap(x, n) if n > len(x) - SR // 2 else x[:n].copy(); m = min(int(.8 * SR), n // 3)
    if a: y[:m] *= np.linspace(0, 1, m)[:, None]
    y[-m:] *= np.linspace(1, 0, m)[:, None]; dat(nh, y, max(0, a - .1), db(-18 - max(-40, luf(x))))
for k, a, b, *_ in P['nen']: n = int((b - a + .6) * SR); y = lap(nap(tep(k)), n); m = int(.4 * SR); y[:m] *= np.linspace(0, 1, m)[:, None]; y[-m:] *= np.linspace(1, 0, m)[:, None]; dat(fx, y, max(0, a - .2), db(-3))
for t, m, g in P['tieng']: dat(fx, nap(tep(m)), t, db(g - 1.5))
loi *= db(-15 - luf(loi)); e = (maximum_filter1d(np.abs(loi).max(1), int(.45 * SR)) > .02).astype(np.float32); e = uniform_filter1d(e, int(.35 * SR))[:, None]
y = loi + nh * db(-4.5) * (1 - e * (1 - db(-6.0))) + fx * (1 - e * (1 - db(-2.5))); m = int(.6 * SR); y[-m:] *= np.linspace(1, 0, m)[:, None]
r = lambda af, *o: subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); g = -14 - luf(y)
for _ in range(2):
    r(f'volume={g:.2f}dB,alimiter=limit=0.80:attack=3:release=70:level=0,aresample={SR}', '-c:a', 'pcm_s16le', str(d / 'phim.wav')); s = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(d / 'phim.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; s = s[s.rindex('Summary'):]; I = float(re.findall(r'I:\s+(-?[\d.]+)', s)[0])
    if abs(I + 14) < .4: break
    g += -14 - I
print('âm thanh', round(P['dai'], 1), 'giây,', I, 'LUFS, đỉnh', re.findall(r'Peak:\s+(-?[\d.]+)', s)[0], 'dB')
