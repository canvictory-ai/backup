---
type: workflow
status: active
created: 2026-12-23
updated: 2026-12-25
---

# Quy trình nhập hàng NCC

## Quy trình áp dụng

1. Rà tin và ảnh trong nhóm **Nhập hàng VICTORY** theo ngày giờ Việt Nam. Bỏ qua ảnh đã thu hồi; đếm riêng ảnh và phiếu. Ngày gửi ảnh quyết định ngày nhập; ngày in khác thì ghi chú.
2. Đọc từng ảnh, lấy nhà cung cấp, tên hàng, mã, đơn vị, số lượng, giá, VAT và tổng. Thiếu số phiếu hoặc đơn vị không làm dừng lượt; thông tin không có thì để trống, không đoán. Giá không ghi trên phiếu = 0; không cộng công nợ cũ.
3. Đối chiếu từng tên/mã hàng với master KiotViet. Nếu hàng đã có hoặc biến thể tương đương đã xác minh, dùng tên và mã KiotViet. Nếu hàng mới, dùng tên và mã NCC khi có; nếu NCC không ghi mã thì cấp HH.AI.<số tuần tự>, sau khi kiểm tra dãy mã đã dùng. Thêm mọi hàng mới vào DanhSachSanPham.xlsx. Thiếu đơn vị thì để trống.
4. Tạo workbook nhập/trả theo từng nhà cung cấp từ mẫu. **Mỗi dòng Excel phải được đối chiếu đồng thời với đúng ảnh nguồn, đúng nhà cung cấp và đúng mã/tên in trên dòng hàng.** Chỉ ghi dòng sau khi cả ba thông tin khớp; gắn ID ảnh nguồn để truy lại. Không cần số phiếu trong file. Tạo DanhSachSanPham chỉ khi có hàng mới.
5. Tính tổng theo phiếu, nhà cung cấp và ngày từ tiền hàng trên chứng từ; ghi rõ chênh lệch hoặc thông tin chưa rõ trong báo cáo. Báo cáo gồm ngày, số ảnh, số phiếu, số nhà cung cấp, tổng từng NCC và tổng ngày.
6. Chạy validator, sửa lỗi có thể tự xử lý. Cảnh báo hoặc trường phụ thiếu được ghi chú nhưng không chặn bản nháp. Đóng ZIP gồm workbook, DanhSachSanPham nếu có và báo cáo; ảnh gốc ở ngoài ZIP.
7. Vào 18:30 hằng ngày, gửi tin báo cáo theo đúng mẫu báo cáo đã chốt tại khung chat, kèm file ZIP vào nhóm **Nhập hàng VICTORY**. Xác nhận kết quả gửi; sau khi gửi thành công mới cập nhật checkpoint và sổ theo công cụ. Không gửi lặp ZIP nếu bước ghi sổ lỗi.
8. Báo chủ số ảnh/phiếu/NCC, tổng theo NCC và ngày, link ZIP, tình trạng gửi và các điểm cần kiểm tra.

## Lịch

- Lượt nhập hàng duy nhất: 18:30 hằng ngày theo giờ Việt Nam; gửi báo cáo theo mẫu đã chốt kèm file ZIP vào nhóm **Nhập hàng VICTORY**. Không dùng lịch 22:00 hoặc 07:30.

## Quy tắc mã, tên và báo cáo

- Mã hàng có trong KiotViet: dùng mã và tên KiotViet.
- Hàng mới: dùng mã/tên NCC nếu có; nếu thiếu mã NCC thì dùng HH.AI.<số tuần tự>, rà trùng trước khi ghi.
- Tên không đọc được thì để trống, không tự đặt. Đơn vị không ghi thì để trống.
- Giá thành sản phẩm lấy theo phiếu: nếu phiếu tách riêng dòng thuế GTGT thì giá thành = giá gốc + thuế GTGT tương ứng; nếu không tách thuế thì dùng nguyên giá ghi trên phiếu. Nếu giá đã được sửa và viết tay trên phiếu thì ưu tiên giá viết tay.
- Trình bày mỗi nhà cung cấp trên một dòng, làm nổi bật số tiền; chỉ ghi lỗi/chênh lệch cụ thể.
