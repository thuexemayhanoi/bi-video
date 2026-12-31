# Xưởng phim dài của Bi (16:9, 1920x1080, 30 hình/giây)

Mỗi phim là một tệp chữ `phim-dai/phim-XXX/kich-ban.txt`. Máy đọc tệp ấy rồi tự làm giọng, tiếng động, nhạc, hình, phụ đề, ảnh bìa và tệp SEO.

## Các bước máy chạy

1. `dich.py` đọc kịch bản, chia cảnh, tính giờ, viết `phu-de.srt` và `seo.json`.
2. `doc.py` đọc lời bằng giọng MC Bi (người kể) và giọng riêng từng vai trong `giong-vai.json`, tự nghe lại và đọc lại câu sai.
3. `am.py` trộn giọng, tiếng động và nhạc.
4. `chu.mjs` vẽ phụ đề, thẻ chữ và ảnh bìa `thumbnail.jpg`.
5. `quay.mjs` quay từng khung bằng three.js (dùng chung nhân vật, bối cảnh với `xuong/`).
6. `ghep.py` ghép hình với tiếng, cân độ to -14 LUFS.
7. `kiem.sh` đo thời lượng, số khung, độ to, tìm khung đen và đoạn đứng hình, xuất `bang.jpg` để xem nhanh.
8. `python3 xuong/dai/soat.py` soát SRT, JPG, JSON của mọi phim trong `phim-dai/`: độ dài tiêu đề, thẻ, phụ đề chồng nhau, cỡ ảnh bìa, cờ nội dung AI, giờ màn kết.

## Dựng bằng máy GitHub

Ghi số phim vào `hang-doi.txt` (ví dụ `012 061`) rồi đẩy lên nhánh `phim-dai`. Máy `.github/workflows/phim-dai.yml` dựng xong để kết quả ở mục Artifacts tên `phim-XXX`, giữ 5 ngày. Video không đưa vào repo.

## Cách viết kịch bản

Đầu tệp: `phim, ten, tieude, mota, tukhoa, hashtag, ghim, bia, bia_khung, bia_lech, bia_gan`.

```
# mo NH005                                     đoạn mới + bài nhạc
==! NẾU …/THÌ …                                thẻ tên phim
== TÊN CHƯƠNG                                  thẻ chương (thành mốc giờ trong mô tả)
SN~sang trung | BI.dung.vui@-.5 =Bàn_trà@.6 *gio | Lời kể có *chữ nhấn*. ~AT048@2:-6 +.5s
can | ME.noi.gi | {ME} Câu nói của mẹ.
```

- Bối cảnh: mã hai ba chữ (SN, QB, LH, DL, PC…) hoặc `BCxxx`; sau dấu `~` là trời: sang trua chieu toi dem bao.
- Góc máy: rong trung can gan thap cao xa nghieng; thêm `!` để máy động mạnh hơn. `gan` là cận nửa trên của con vật hay món đồ, dùng khi cảnh không có người (`can` chỉ cận mặt người).
- Món trong khung: `VAI.động_tác.nét_mặt@x,z/y*cỡ`, đạo cụ `DCxxx` hoặc `=Tên_đồ`, con vật `%Tên`, hiệu ứng `HUxxx`, `NLxxx`, `SVxxx`, `BKxxx`.
- `{VAI}` ở đầu lời là câu do vai đó nói. `~ATxxx@giây:dB` là tiếng động. `!!CHỮ TO` là chữ bật giữa khung.
- Thẻ: `[[so:tên/số/nghĩa/Nguồn: …]]` cho số liệu có nguồn, `[[nhac:…]]` cho lời nhắc an toàn, `[[nhan:…]]` cho nhãn AI, `[[ket:…]]` cho màn kết 7 giây chừa chỗ gắn màn hình kết thúc.

Độ dài: khoảng 125–145 dòng lời là 11–12 phút.

## Kinh nghiệm khi đặt cảnh

- Bay cao trong nhà làm máy quay lọt ra ngoài trần: để cảnh bay cao ở ngoài trời.
- BC136 (mái nhà mưa): cho người đứng cao thêm `/.7` để khỏi lún xuống mái.
- BC147 (khoang tàu): đặt người ở `,2.2` để tránh lớp sương trong ống.
- Khóc có nước mắt: `dung.khoc`, `noi.khoc`, `om.khoc`. Buồn lặng: `khoc.buon`. Rưng rưng mà cười: `khoc.cm`.
- Ôm nhau là `om` (hai người đứng cách nhau khoảng .5); `omb` là cười ôm bụng.
- Trời tối ngoài sân phải dùng `~dem`.
- Số trong thẻ `[[so:…]]` chạy đếm từ 0 lên trong khoảng 1 giây đầu; viết kiểu Việt `1.000`, `13.500`. Khi xem lại phim, dừng ở giây thứ ba của thẻ để đọc số cuối cùng.
