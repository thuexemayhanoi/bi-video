# 100 phim dài "Nếu Bi… Thì…" (16:9, 12–18 phút)

- `BI_DEN_ROI_100_PHIM_DAI.xlsx`: 100 chủ đề, thống kê tài sản, thứ tự làm theo 10 lô, nguồn số liệu và lưu ý bản quyền.
- Cả 1.856 món mới (gồm 88 tiếng và nhạc bổ sung ở lô 2) đã dựng xong và chấm QA, thấp nhất 7/10. Ảnh mẫu và tệp tiếng nằm ở `../tai-san` (xem [README](../tai-san/README.md)).
- `phim-XXX/`: mỗi phim một thư mục, gồm `kich-ban.txt`, và khi dựng xong thì có `phu-de.srt`, `thumbnail.jpg`, `seo.json`.
- [TIEN-DO.md](TIEN-DO.md): phim nào đã xong.
- Cách viết kịch bản và dựng phim: [xuong/dai](../xuong/dai/README.md).
- `nguon/`: dữ liệu gốc để dựng lại file Excel. `m1.txt`, `m2.txt` là 100 cốt truyện; `t1`–`t4.txt` là tài sản riêng từng phim; `chung.txt` là đồ dùng chung.

Không dùng tên, hình hay giọng của nhân vật có bản quyền và người thật. Cách đổi từng ý nằm ở trang "Nguồn và bản quyền" trong file Excel.

Dựng lại file Excel: `cd nguon && python3 lam-excel.py`, rồi mở bằng Excel hoặc LibreOffice để tính công thức.
