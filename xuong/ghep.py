"""Ghép phim: hình 15 khung/giây, máy quay phẳng và chữ 30 khung/giây, tiếng.   python3 xuong/ghep.py <thư mục tạm> <ra.mp4>"""
import sys, json, pathlib, subprocess, math, cv2, numpy as np
d, ra = pathlib.Path(sys.argv[1]), sys.argv[2]; P = json.loads((d / 'phim.json').read_text('utf8')); W, H = 1080, 1920; cv2.setNumThreads(2)
nay = lambda t: 1 + 2.7 * (min(1, max(0, t)) - 1) ** 3 + 1.7 * (min(1, max(0, t)) - 1) ** 2; em = lambda t: min(1, max(0, t)) ** 2 * (3 - 2 * min(1, max(0, t)))
png = lambda f: cv2.imread(str(f), cv2.IMREAD_UNCHANGED); CH = [(q, png(d / f'chu/p{i}.png')) for i, q in enumerate(P['chu'])]; NH = [(q, png(d / f'chu/n{i}.png')) for i, q in enumerate(P['nhan'])]
def dan(nen, a, cy, k, dx=0):
    """dán ảnh chữ trong suốt, phóng k lần quanh tâm (W/2+dx, cy)"""
    if k <= .02: return
    h, w = a.shape[:2]
    if abs(k - 1) > .004: a = cv2.resize(a, (max(2, int(w * k)), max(2, int(h * k))), interpolation=cv2.INTER_LINEAR); h, w = a.shape[:2]
    x0, y0 = int(W / 2 + dx - w / 2), int(cy - h / 2); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h); a = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; co = np.flatnonzero(a[..., 3].any(1))
    if not len(co): return
    a = a[co[0]:co[-1] + 1]; Y0 += co[0]; v = nen[Y0:Y0 + len(a), X0:X1]; m = cv2.merge([a[..., 3]] * 3); v[:] = cv2.add(cv2.multiply(a[..., :3], m, scale=1 / 255), cv2.multiply(v, 255 - m, scale=1 / 255))
tam = ra[:-4] + '.tam.mp4'; f = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', str(d / 'phim.wav'), '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', sys.argv[3] if len(sys.argv) > 3 else '21', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-metadata', f"title={P['ten']}", '-metadata', 'comment=Giong doc AI (VieNeu-TTS); hinh, nhac, tieng dong tao bang ma', '-shortest', tam], stdin=subprocess.PIPE)
T = 0; ci = 0
for i, c in enumerate(P['canh']):
    mv, rung = c['di']; cu = None; n = c['khung']; can = c['may']['kieu'] == 'can'
    for k in range(n):
        j = k // 2
        if j != cu:
            a = cv2.imread(str(d / f'khung/{i:03d}/{j:03d}.jpg'))
            if a is None: raise SystemExit(f'thiếu khung {i}/{j}')
            anh = a; cu = j
        u = k / max(1, n - 1); s = min(1.35, .55 + n / 30 * .22); z, dx, dy = 1.012, 0., 0.
        if mv == 'vao': z += .075 * s * u
        elif mv == 'ra': z += .075 * s * (1 - u)
        else: z += .055; dx = (1 if mv == 'phai' else -1) * 26 * (1 - 2 * u)
        z += .045 * max(0, 1 - k / 5) ** 2
        if rung: q = k / 30 - .30 * n / 30; g = math.exp(-q * 6) if q > 0 else 0; dx += 20 * g * math.sin(q * 71); dy += 24 * g * math.cos(q * 83); z += .02 * g
        kx = W / anh.shape[1] * z; M = np.float32([[kx, 0, W / 2 - anh.shape[1] / 2 * kx + dx], [0, kx, H / 2 - anh.shape[0] / 2 * kx + dy]]); o = cv2.warpAffine(anh, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); t = T / 30
        for q, a in NH:
            v = (t - q['t']) / q['d']
            if 0 <= v < 1: dan(o, a, H * q['y'], (.4 + .6 * nay(v / .18) if v < .18 else 1 + .02 * math.sin(v * 60)) * ((1 - v) / .14 if v > .86 else 1))
        while ci < len(CH) and t >= CH[ci][0]['het']: ci += 1
        if ci < len(CH) and t >= CH[ci][0]['t']: dan(o, CH[ci][1], H * (.765 if can else .735), .74 + .26 * nay((t - CH[ci][0]['t']) / .13))
        f.stdin.write(o.data); T += 1
f.stdin.close()
if f.wait(): raise SystemExit('ffmpeg lỗi')
pathlib.Path(tam).rename(ra); print(ra, T, 'khung', round(T / 30, 2), 'giây')
