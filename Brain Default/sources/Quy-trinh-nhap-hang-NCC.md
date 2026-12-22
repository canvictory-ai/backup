---
type: source
source_kind: chat
status: unprocessed
created: 2026-12-22
processed_at:
wiki_links: []
url:
---

# Quy trình nhập hàng NCC

Nguồn: quy trình do chủ gửi trong chat ngày 22/12/2026. Đây là quy trình vận hành chuẩn cho việc tổng hợp chứng từ nhập hàng, tạo workbook theo NCC, gửi ZIP vào nhóm Zalo và cập nhật sổ sau khi gửi có bằng chứng.

## Các bước

1. Thu thập tin và tệp trong nhóm theo ngày giờ Việt Nam, so với checkpoint. Lập danh sách nguồn trước khi nhập Excel, đếm riêng tệp và phiếu. Lưu ảnh gốc theo ID vào thư mục ngày. Lỗi nguồn thì ghi nhận để lấy lại, không đoán; trường phụ thiếu thì để trống.
2. Đọc phiếu, tách NCC theo tên trên phiếu, ghi chú kèm ảnh, rồi tên tệp. Chỉ dùng NCC1/NCC2 nếu không xác định được từ cả ba. Rà trùng trong ngày và liên ngày theo NCC, số phiếu, mặt hàng, giá trị. Ngày gửi ảnh quyết định ngày nhập; ngày in khác thì ghi chú.
3. Đối chiếu mã hàng qua KiotViet chỉ đọc. Ưu tiên mã KiotViet cho hàng cùng loại hoặc biến thể tương đương, sau đó mã NCC, cuối cùng mới cấp HH.AI tuần tự. Không đoán mã/tên chưa xác minh. Chỉ cập nhật alias/mã chuẩn sau khi chủ xác nhận và đồng bộ JSON cùng checkpoint.
4. Ghi ChungTu.json độc lập từ nguồn gốc: nguồn, NCC, số phiếu, loại phiếu, dòng hàng, số lượng, giá, VAT, thành tiền, tổng. Giá nhập gồm VAT theo chứng từ; không cộng công nợ cũ; không ghi giá thì ghi 0. Chênh lệch tổng hoặc khoản chưa rõ phải ghi rõ, không tự phân bổ. Phiếu trùng chỉ tham chiếu lần đầu.
5. Tạo workbook nhập/trả từng NCC trong thư mục ngày. Mỗi chứng từ không trùng có dòng theo dữ liệu đọc được, trường thiếu để trống. Chỉ tạo DanhSachSanPham khi có mã mới; xóa dữ liệu hàng mẫu, giữ tiêu đề, ghi hàng mới rồi đọc lại xác nhận. Không tạo DoiChieu.xlsx. Chạy validator `python Javis/scripts/validate_import_workbooks.py attachments/nhap-hang-victory/NhapHang_Victory_YYYY-MM-DD`.
6. Rà từng dòng và giá với ảnh gốc; kiểm mã, đơn vị, số lượng, VAT, tổng, hàng trả, trùng và tương đương. So giá lịch sử 30/90 ngày khi đủ dữ liệu và chỉ nêu biến động/tiết kiệm khi quy cách, điều kiện đã xác minh. Kiểm các lượt trước trong ngày.
7. Gói Excel nhập/trả toàn bộ NCC trong ngày, kèm DanhSachSanPham nếu có mã mới; ảnh gốc ở ngoài ZIP. Gửi ZIP vào nhóm Zalo Nhập hàng VICTORY, lưu bằng chứng thành công và mã kết quả. Chỉ sau bằng chứng thành công mới chạy validator với `--record`, cập nhật kiem-soat/YYYY-MM-DD.json, checkpoint và SoLichSuGiaNhap.xlsx đúng một lần. Nếu ghi sổ lỗi, khôi phục từ xác nhận gửi, không gửi lại ZIP.
8. Chốt checkpoint gồm thời điểm quét, số nguồn/phiếu, phiếu trùng/chờ, trạng thái mã/giá/tổng, file đã gửi, lỗi. Báo đường dẫn ZIP/Excel, số phiếu, tổng theo NCC/toàn ngày và phiếu cần kiểm tra.

Lịch rà được nêu trong nguồn: lượt chính 18:30, bổ sung 22:00, rà sót 07:30 hôm sau theo giờ Việt Nam.
