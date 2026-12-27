# Gắn nút ĐĂNG KÝ vào phim đã ghép, chỉ nén lại đoạn có nút: python3 xuong/gan-nut.py phim.json vao.mp4 <thư mục nút> ra.mp4 [giây]
import json, pathlib, subprocess, sys, tempfile
goc = pathlib.Path(__file__).parents[1]; P = json.load(open(sys.argv[1])); vao, nut, ra = sys.argv[2:5]; DAI = 3.4
chay = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout
D = float(chay('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vao))
C = P['canh']; cuoi = C[-1]['t']; diem = {'can': 1.0, 'trung': .25, 'rong': 0}
def phat(t):  # nút nằm ngang bụng nhân vật: cảnh cận sẽ che cằm nên tránh, và càng gần cuối càng tốt
    s = 0
    for c in C:
        g = min(t + DAI, c['t'] + c['giay']) - max(t, c['t'])
        if g > 0: s += g * diem.get(c['may'].get('kieu'), .3)
    return s + (cuoi - t) * .03
T = float(sys.argv[5]) if len(sys.argv) > 5 else min((c['t'] + .15 for c in C if cuoi - 32 < c['t'] and c['t'] + .15 + DAI < cuoi), key=phat)
T = round(T * 30) / 30
K = [float(l.split(',')[0]) for l in chay('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,flags', '-of', 'csv=p=0', vao).split() if 'K' in l.split(',')[1]]
a = max(k for k in K if k <= T + .001); b = min([k for k in K if k >= T + DAI - .001] + [D])
goi = lambda f: chay('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=extradata', '-show_data', '-of', 'default=nk=1', f)
with tempfile.TemporaryDirectory() as d:
    moc = [f'{x - .01:.4f}' for x in (a, b) if .1 < x < D - .1]
    chay('ffmpeg', '-v', 'error', '-y', '-i', vao, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_times', ','.join(moc), '-segment_format', 'mp4', '-reset_timestamps', '1', f'{d}/%d.mp4')
    n = round((b - a) * 30); v0 = round((T - a) * 30)
    for st in (1, 0):
        chay('ffmpeg', '-v', 'error', '-y', '-i', f'{d}/1.mp4', '-framerate', '30', '-start_number', '0', '-i', f'{nut}/%03d.png', '-filter_complex',
             f'[1]setpts=PTS+{v0}/30/TB[n];[0][n]overlay=0:1092:eof_action=pass:format=yuv420,format=yuv420p[v]', '-map', '[v]', '-frames:v', str(n), '-r', '30', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21' if st else '22', '-x264-params', f'stitchable={st}', '-video_track_timescale', '15360', f'{d}/moi.mp4')
        if goi(f'{d}/moi.mp4') == goi(vao): break
    else: sys.exit('LỖI: thông số nén không khớp, không nối được ' + vao)
    pathlib.Path(f'{d}/ds.txt').write_text('\n'.join(f"file '{d}/{x}.mp4'" for x in ['0', 'moi'] + (['2'] if pathlib.Path(f'{d}/2.mp4').exists() else [])))
    am = goc / 'tai-san/am/tep/AT165.ogg'
    chay('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-auto_convert', '0', '-i', f'{d}/ds.txt', '-i', vao, '-i', str(am), '-filter_complex', f'[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-7dB,adelay={int((T + 1.5) * 1000)}:all=1[t];[1:a][t]amix=inputs=2:duration=first:normalize=0,alimiter=limit=.86:level=0[a]',
         '-map', '0:v', '-map', '[a]', '-map_metadata', '1', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{D:.4f}', ra)
def md5(f):  # vân tay từng gói hình đã nén, xếp theo giờ chiếu
    return [m for _, m in sorted((float(l.split(',')[0]), l.split(',')[1]) for l in chay('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,data_hash', '-show_data_hash', 'md5', '-of', 'csv=p=0', f).split())]
A, B = md5(vao), md5(ra); lo, hi = round(a * 30), round(b * 30)
assert len(A) == len(B) and A[:lo] == B[:lo] and A[hi:] == B[hi:], 'LỖI: hình ngoài đoạn có nút bị đổi'
loi = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(max(0, a - 1)), '-i', ra, '-t', str(b - a + 2), '-f', 'null', '-'], capture_output=True, text=True).stderr
assert not loi, loi
print(f'nút {T:.1f}–{T + DAI:.1f}s / {D:.1f}s, nén lại {a:.1f}–{b:.1f}s, {len(B)} hình')
