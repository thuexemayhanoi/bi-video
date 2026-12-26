# Phim

Mỗi phim một thư mục. Phim đầu tiên: `ngu-gat-la-bay` (phim thử 30 giây, dọc 1080×1920).

| Tệp trong thư mục phim | Việc |
|---|---|
| `loi.txt`, `loi2.txt`, `giong/` | Lời Bi đọc (loi2 là mấy câu đọc lại) và giọng đã thu |
| `dung.json` | Danh sách cảnh, độ dài, vị trí phụ đề, giờ đặt từng câu |
| `canh.js` | Diễn xuất và máy quay của từng cảnh |
| `am.py` | Nhạc sáng tác riêng và tiếng nhỏ khớp từng cảnh |
| `chu.py` → `chu.json`, `nhan.json` | Phụ đề khớp giọng, chữ tiếng động to |

`may-phim.js` là phần dùng chung: diễn viên biết ngủ bay, dây, chữ Z, bụi, máy quay.

```sh
P=ngu-gat-la-bay; R=/tmp/phim                                             # thư mục kết quả
~/.vieneu-tts/venv/bin/python cong-cu/doc-giong-mc.py phim/$P/loi.txt $R/loi.wav   # 1. giọng Bi (cần VieNeu-TTS), rồi lưu FLAC vào giong/
python3 phim/$P/am.py $R/am && python3 phim/$P/chu.py                     # 2. âm thanh, phụ đề
node cong-cu/quay-phim.mjs $P $R/xem --mau 3 --N 2 --w 432 --h 768        # 3. xem nhanh 3 khung mỗi cảnh
node cong-cu/quay-phim.mjs $P $R/khung                                    # 4. quay thật (--canh a,b để quay lại vài cảnh)
node cong-cu/ghep-phim.mjs $P $R/khung $R/am/phim.wav $R/phim.mp4         # 5. ghép chữ, tiếng, xuất MP4
```

Trên máy 2 nhân không có card đồ họa, quay thật mất khoảng 3 giây mỗi khung khi chạy hai luồng: phim 30 giây gần 50 phút. Sửa chữ hoặc âm thanh thì chỉ chạy lại bước 2 và 5.
Phim dùng giọng đọc AI: khi đăng cần ghi nhãn.
