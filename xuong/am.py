"""Trộn tiếng cho phim: giọng + nhạc ráp theo đoạn truyện + tiếng nhỏ.   python3 xuong/am.py <thư mục tạm có phim.json, giong.flac>  -> phim.wav"""
import sys, json, pathlib, importlib.util, numpy as np, soundfile as sf
G = pathlib.Path(__file__).resolve().parent.parent; _s = importlib.util.spec_from_file_location('pn', G / 'tai-san/am-chung/phoi-nhac.py'); pn = importlib.util.module_from_spec(_s); _s.loader.exec_module(pn); SR, O, kw = pn.SR, pn.O, pn.kw
NUA = {'mo': (8, 0), 'vd': (8, 0), 'bi': (0, -1.5), 'rac': (4, 0), 'khung': (8, 1), 'lang': (0, -2), 'nghi': (4, -.5), 'giai': (8, 1), 'ket': (0, -.5)}
def nhac(P):
    import subprocess, tempfile
    dai = P['dai']; r = pn.tap(P['tap']); N = int(dai * SR); x = np.zeros((2, N + SR)); F = int(.06 * SR); D = [[a, t] for a, t in P['doan']]; cuoi = 'NC16' if r['ket'] == 'NC16' else 'NC17'; y = pn.doc(cuoi); o = y.shape[1] / SR
    ne = max(D[-1][1], dai - o + .15); ne = round(ne / O) * O if abs(round(ne / O) * O - ne) < .6 else ne   # bản kết đặt sao cho hết đúng lúc hết phim
    b = [round(t / O) * O for _, t in D]; b[0] = 0.; b.append(ne)
    for (k, _), a, e in zip(D, b, b[1:]):
        if e - a < .5: continue
        ma = r[k] if k != 'ket' else r['mo']; o0, db = NUA[k]; z = pn.doc(ma); L = z.shape[1]; i = int(o0 * O * SR) - F; n = int((e - a) * SR) + 2 * F; q = z[:, (i + np.arange(n)) % L] * 10 ** (db / 20); w = np.sin(np.linspace(0, np.pi / 2, 2 * F)); q[:, :2 * F] *= w; q[:, -2 * F:] *= w[::-1]; j = int(a * SR) - F; s = max(0, -j); q = q[:, s:]; j = max(j, 0); m = min(q.shape[1], x.shape[1] - j); x[:, j:j + m] += q[:, :m]
    j = int(ne * SR); m = min(y.shape[1], x.shape[1] - j); x[:, j:j + m] += y[:, :m]; x = x[:, :N]; f = int(.5 * SR); x[:, -f:] *= np.cos(np.linspace(0, np.pi / 2, f)); st = int(r['tong'])
    if st:
        with tempfile.TemporaryDirectory() as d: sf.write(f'{d}/a.wav', x.T, SR, 'FLOAT'); subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f'{d}/a.wav', '-af', f'rubberband=pitch={2 ** (st / 12)}:pitchq=quality', '-c:a', 'pcm_f32le', f'{d}/b.wav'], check=True); y = sf.read(f'{d}/b.wav')[0].T; x = np.pad(y, ((0, 0), (0, max(0, N - y.shape[1]))))[:, :N]
    return x * 10 ** ((-18 - kw(x)) / 20)
def main(d):
    d = pathlib.Path(d); P = json.loads((d / 'phim.json').read_text('utf8')); N = int(P['dai'] * SR); g = sf.read(d / 'giong.flac')[0].T; g = np.vstack([g, g]) if g.ndim == 1 else g; v = np.zeros((2, N))
    for t, a, b in P['giong']:
        i0 = max(0, int((a - .02) * SR)); q = g[:, i0:int((b + .16) * SR)].copy(); k = int(.10 * SR); q[:, -k:] *= np.linspace(1, 0, k); q[:, :480] *= np.linspace(0, 1, 480); i = int(max(0, t - (a - i0 / SR)) * SR); m = min(q.shape[1], N - i); v[:, i:i + m] += q[:, :m]
    v *= 10 ** ((-15 - kw(v)) / 20); s = pn.tieng(' '.join(f'{m}@{t}:{c}' for t, m, c in P['tieng']), N); x = nhac(P)
    e = np.sqrt(np.convolve((v ** 2).mean(0)[::48], np.ones(220) / 220, 'same')); e = np.repeat(np.clip(e / .05, 0, 1), 48); e = np.pad(e, (0, max(0, N - len(e))))[:N]
    y = pn.LA.master(v + x * 10 ** ((-6.5 - 3.5 * e) / 20) + s * 10 ** ((-1.5 - 2 * e) / 20), -14., -1.2); sf.write(d / 'phim.wav', y.T, SR, 'PCM_16'); print('âm thanh', round(P['dai'], 1), 'giây', round(kw(y), 1), 'LUFS')
if __name__ == '__main__': main(sys.argv[1])
