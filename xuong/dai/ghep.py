"""Ghép hình phim dài 1920×1080, 30 khung/giây.
    python3 xuong/dai/ghep.py <thư mục tạm> phan 3/10 ra.mp4     một phần, chỉ có hình
    python3 xuong/dai/ghep.py <thư mục tạm> noi ra.mp4 phan-*.mp4 nối các phần và đưa tiếng vào"""
import sys, json, pathlib, subprocess, math, numpy as np
d = pathlib.Path(sys.argv[1]); P = json.loads((d / 'phim.json').read_text('utf8')); W, H = 1920, 1080
if sys.argv[2] == 'noi':
    ra, L = sys.argv[3], sorted(sys.argv[4:]); ds = d / 'ds.txt'; ds.write_text(''.join(f"file '{pathlib.Path(f).resolve()}'\n" for f in L))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(ds), '-i', str(d / 'phim.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-metadata', f"title={P['ten']}", '-metadata', 'comment=Giong doc AI (VieNeu-TTS); hinh, nhac, tieng dong tao bang ma', ra], check=True)
    n = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', ra], capture_output=True, text=True).stdout.strip().strip(',')); m = sum(c['khung'] for c in P['canh']); print(ra, n, 'khung, cần', m); sys.exit(0 if n == m else 1)
import cv2; cv2.setNumThreads(2); i0, n0 = map(int, sys.argv[3].split('/')); ra = sys.argv[4]; TK = sum(c['khung'] for c in P['canh']); chon, s = [], 0
for i, c in enumerate(P['canh']):
    if min(n0, int((s + c['khung'] / 2) / TK * n0) + 1) == i0: chon.append((i, s))
    s += c['khung']
nay = lambda t: 1 + 2.7 * (min(1, max(0, t)) - 1) ** 3 + 1.7 * (min(1, max(0, t)) - 1) ** 2; _c = {}
def png(f):
    if f not in _c:
        if len(_c) > 40: _c.clear()
        a = cv2.imread(str(d / 'chu' / f), cv2.IMREAD_UNCHANGED); co = np.flatnonzero(a[..., 3].any(1)); y0, y1 = (co[0], co[-1] + 1) if len(co) else (0, 1); ct = np.flatnonzero(a[y0:y1, :, 3].any(0)); x0, x1 = (ct[0], ct[-1] + 1) if len(ct) else (0, 1); _c[f] = (a[y0:y1, x0:x1].copy(), x0 + (x1 - x0) / 2 - a.shape[1] / 2, y0 + (y1 - y0) / 2 - a.shape[0] / 2)
    return _c[f]
def dan(nen, q, cx, cy, k=1.):
    a, dx, dy = q
    if k <= .02: return
    h, w = a.shape[:2]
    if abs(k - 1) > .004: a = cv2.resize(a, (max(2, int(w * k)), max(2, int(h * k))), interpolation=cv2.INTER_LINEAR); h, w = a.shape[:2]
    x0, y0 = int(round(cx + dx * k - w / 2)), int(round(cy + dy * k - h / 2)); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    a = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; v = nen[Y0:Y1, X0:X1]; m = cv2.merge([a[..., 3]] * 3); v[:] = cv2.add(cv2.multiply(a[..., :3], m, scale=1 / 255), cv2.multiply(v, 255 - m, scale=1 / 255))
THE = [(q, json.loads((d / f'chu/t{i}.json').read_text())) for i, q in enumerate(P['the'])]; crf = sys.argv[5] if len(sys.argv) > 5 else '22'
f = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', crf, '-maxrate', '4300k', '-bufsize', '9000k', '-g', '60', '-video_track_timescale', '15360', ra], stdin=subprocess.PIPE); ci = 0; tong = 0
for i, T in chon:
    c = P['canh'][i]; mv, rung = c['di']; cu = None; n = c['khung']
    for k in range(n):
        j = k // 2
        if j != cu:
            a = cv2.imread(str(d / f'khung/{i:03d}/{j:03d}.jpg'))
            if a is None: raise SystemExit(f'thiếu khung {i}/{j}')
            anh = a; cu = j
        u = k / max(1, n - 1); s = min(1.25, .5 + n / 30 * .16); z, dx, dy = 1.006, 0., 0.
        if mv == 'vao': z += .06 * s * u
        elif mv == 'ra': z += .06 * s * (1 - u)
        elif mv in ('phai', 'trai'): z += .045; dx = (1 if mv == 'phai' else -1) * 38 * (1 - 2 * u)
        if rung: g = math.exp(-k / 30 * 5); dx += 22 * g * math.sin(k * 2.4); dy += 20 * g * math.cos(k * 2.8); z += .02 * g
        kx = W / anh.shape[1] * z; M = np.float32([[kx, 0, W / 2 - anh.shape[1] / 2 * kx + dx], [0, kx, H / 2 - anh.shape[0] / 2 * kx + dy]]); o = cv2.warpAffine(anh, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); t = (T + k) / 30; phu = True
        for q, D in THE:
            v = t - q['t']
            if 0 <= v < q['d'] and D: dan(o, png(D[min(len(D) - 1, int(v * 15))]), W / 2, H / 2); phu = phu and q['kieu'] not in ('ket', 'chuong', 'ten')
        for a, q in enumerate(P['nhan']):
            v = (t - q['t']) / q['d']
            if 0 <= v < 1: dan(o, png(f'n{a}.png'), W * .5, H * .17, (.4 + .6 * nay(v / .12) if v < .12 else 1 + .015 * math.sin(v * 50)) * ((1 - v) / .1 if v > .9 else 1))
        ci = 0 if ci < len(P['chu']) and t < P['chu'][ci]['t'] - 1 else ci
        while ci < len(P['chu']) and t >= P['chu'][ci]['het']: ci += 1
        if ci < len(P['chu']) and t >= P['chu'][ci]['t'] and phu: dan(o, png(f'p{ci}.png'), W / 2, H * .915, .85 + .15 * nay((t - P['chu'][ci]['t']) / .12))
        f.stdin.write(o.data); tong += 1
f.stdin.close()
if f.wait(): raise SystemExit('ffmpeg lỗi')
print(ra, tong, 'khung,', len(chon), 'cảnh')
