# Tải phim dài lên kênh Bi Đến Rồi qua Chrome

Dùng khi chủ kênh bảo đăng. Phim đã đăng và lịch: `phim-dai/lich-dang.csv`.

1. `nen.sh "075 <id lượt GitHub>"`: lấy 8 phần đã quay, nối, nén AV1 (`-preset 9 -crf 48`, 45–60 MB một phim), cắt gói 3.780.000 byte kèm mã kiểm. Nén trên máy dựng, không nén trên máy ARM của GitHub: hơn 2 giờ một phim vẫn chưa xong.
2. `python3 xuong/dai/seo-dang.py <ngày đầu> <giờ> <phim 1> <phim 2> …`: thêm từ khóa vào tiêu đề, link danh sách phát, thẻ, lịch đăng vào `seo.json`. Đẩy lên main rồi mới tải, vì trang lấy SRT, JPG, JSON thẳng từ GitHub.
3. Mở YouTube Studio đúng kênh, trang Nội dung. Sửa trong `trang-phim.js`: `w.G` (mã bản commit), `w.THU` (thứ tự phim), `w.GIO`, `w.NGAY1`, rồi dán cả tệp vào công cụ chạy lệnh của Chrome (Studio chặn `eval`).
4. Gửi từng gói rồi tệp `.man` vào ô "O nhan khuc phim". Trang tự ghép, kiểm mã, tải lên, điền tiêu đề, mô tả, thẻ, ảnh bìa, nhãn AI, "không dành cho trẻ em", danh sách phát, phụ đề, hẹn giờ. Rảnh thì tự gắn màn hình kết thúc cho phim vừa lên. Xem tiến độ bằng `gon2()`.

**Màn hình kết thúc** nhập từ phim mẫu "Nếu Bi Đến Năm 3026": video phù hợp nhất với người xem, danh sách phát "Nếu Bi… Thì…", nút đăng ký; bắt đầu 11,4 giây trước khi hết phim.

Kịch bản sửa sau khi đã quay thì ghi vào `xuong/dai/nen-doi.txt` rồi đẩy lên nhánh `phim-dai`: máy GitHub chỉ quay lại phần đổi (`xuong/dai/va.sh`).
