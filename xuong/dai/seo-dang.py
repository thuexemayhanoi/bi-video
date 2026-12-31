"""Hoàn thiện seo.json trước khi đăng: đuôi tiêu đề có từ khóa, link danh sách phát, thẻ thêm, lịch đăng.
    python3 xuong/dai/seo-dang.py 2026-12-31 20:00 012 051 061 …     mỗi ngày một phim theo thứ tự đưa vào
Chạy lại nhiều lần vẫn ra một kết quả."""
import sys, json, pathlib, datetime
G = pathlib.Path(__file__).resolve().parents[2] / 'phim-dai'; ngay = datetime.date.fromisoformat(sys.argv[1]); gio = sys.argv[2]
DS = {'ten': 'Nếu Bi… Thì… | Phim hoạt hình 3D hài hước dài 10 phút Bi Đến Rồi', 'link': 'https://www.youtube.com/playlist?list=PLKXcura9-ebU'}
THEM = ['phim hoạt hình hài hước', 'hoạt hình 3d hài', 'phim hoạt hình dài', 'phim hoạt hình việt nam', 'phim hoạt hình hay', 'nếu thì']
dai = lambda s: len(s.encode('utf-16-le')) // 2
for i, n in enumerate(sys.argv[3:]):
    f = G / f'phim-{n}/seo.json'
    if not f.exists(): print(n, 'chưa dựng'); continue
    d = json.loads(f.read_text('utf8')); t = d['tieu_de'].split(' Phim Hài 3D')[0].split(' | ')[0].strip()
    for duoi in (' | Phim Hoạt Hình 3D Hài Hước', ' | Hoạt Hình 3D Hài Hước', ' | Hoạt Hình 3D Hài'):
        if dai(t + duoi) <= 98: d['tieu_de'] = t + duoi; break
    else: raise SystemExit(f'{n}: tiêu đề dài quá')
    P = [p for p in d['mo_ta'].split('\n\n') if 'playlist?list=' not in p]; d['mo_ta'] = '\n\n'.join([P[0], f"Xem trọn loạt phim Nếu Bi… Thì…: {DS['link']}"] + P[1:])
    T = list(dict.fromkeys(d['the_youtube'] + THEM))
    while dai(','.join(T)) + 2 * len(T) > 470: T.pop()
    d['the_youtube'] = d['tu_khoa'] = T; d['danh_sach_phat'] = DS; d['lich_dang'] = f'{ngay + datetime.timedelta(i)}T{gio}:00+07:00'
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', 'utf8'); print(n, d['lich_dang'][:16], dai(d['tieu_de']), d['tieu_de'], '| thẻ', len(T), dai(','.join(T)), '| mô tả', dai(d['mo_ta']))
