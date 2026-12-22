# Quy trình nhập hàng NCC

Theo nguồn [[Quy trình nhập hàng NCC]].

## Quy tắc
- Giá không ghi trên phiếu = 0.
- Mỗi gói ZIP kèm báo cáo gọn: ngày, số phiếu, số NCC, tổng toàn ngày và tổng từng NCC, mỗi NCC một dòng. Chỉ ghi lỗi/chênh lệch cụ thể đã xác định.
- Báo cáo gửi trong chat. Chỉ gửi Zalo khi chủ yêu cầu.

## Quy trình và chốt kiểm tra
1. Quét tin/tệp theo ngày giờ Việt Nam, so checkpoint và lượt trước trong ngày. Lập danh sách nguồn trước Excel: ID, file, giờ, người gửi, NCC dự kiến, số phiếu, số ảnh, số dòng hàng. Đếm riêng tệp/ảnh và phiếu; nhiều ảnh một phiếu chỉ tính một phiếu. Gắn trạng thái từng nguồn. Ảnh lỗi/chưa đọc được phải lấy lại; trạng thái chờ chặn ZIP hoàn tất, trừ khi chủ chấp nhận rõ phần thiếu. Nếu đồng bộ Zalo có khoảng trống thì nêu giới hạn, không kết luận đã quét đủ. Lưu ảnh gốc theo ID.
2. NCC lấy theo tên trên phiếu, ghi chú ảnh, rồi tên tệp; dùng NCC1/NCC2 chỉ khi không nhận ra từ cả ba. Ngày gửi ảnh quyết định ngày nhập; ngày in khác thì ghi chú. Chống trùng theo NCC, số phiếu, mặt hàng, SL, giá trị trong ngày/liên ngày; ghi tham chiếu phiếu đầu, không nhập/cộng lần hai.
3. Tra mã/tên mỗi hàng trong KiotViet chỉ đọc. Hàng hiện có/biến thể tương đương đã xác minh dùng mã và tên KiotViet; lưu căn cứ model, quy cách, thông số, đơn vị. Tên gần giống không đủ căn cứ. Hàng mới dùng mã và tên NCC; nếu chỉ có tên thì giữ tên NCC và tạo mã HH.AI.<số tuần tự>, không ghép ký hiệu khác.
4. Trước khi ghi mã mới, tra chính xác mã trong master và danh sách sản phẩm hiện có. Mã NCC trùng mã khác thì không dùng. Với HH.AI rà toàn dãy, chọn số chưa dùng và kiểm tra lại. Chỉ cập nhật alias/mã chuẩn sau khi chủ xác nhận, đồng bộ TenHangDaXacNhan.json và checkpoint.
5. Tạo ChungTu.json độc lập theo ảnh: ID nguồn, NCC, số phiếu, loại phiếu, ngày in/gửi, từng dòng, mã/tên gốc và chuẩn đã xác minh, ĐVT, SL, giá, giảm giá, VAT, thành tiền, tổng in/tính. Tính dòng theo SL×giá, áp dụng giảm giá/VAT; giá nhập gồm VAT theo chứng từ. Không cộng công nợ cũ; dòng không ghi giá ghi 0. Chênh tổng phải nêu số và nguyên nhân quan sát được, không tự phân bổ.
6. Tạo workbook nhập/trả theo NCC. Mỗi dòng phải truy ngược đúng NCC, số phiếu, ID ảnh. Nếu mẫu thiếu trường nguồn, thêm sheet Nguồn đối chiếu. Tạo DanhSachSanPham chỉ khi có hàng mới; xóa hàng mẫu, giữ tiêu đề, mỗi mã mới một dòng, truy được về phiếu. Không tạo DoiChieu.xlsx.
7. Đối chiếu hai chiều: (a) mỗi dòng trên ảnh có đúng một dòng trong workbook đúng NCC/phiếu; (b) mỗi dòng workbook có căn cứ trên ảnh; (c) mỗi hàng mới có đúng một dòng DanhSachSanPham và mọi dòng trong danh sách truy được về nguồn. Kiểm mã, tên, đơn vị, SL, giá, VAT. Tính lại tổng mỗi phiếu/NCC/ngày từ dòng hàng, loại công nợ cũ, đối chiếu tổng in. So giá lịch sử 30/90 ngày khi đủ dữ liệu và chỉ nêu so sánh khi quy cách/điều kiện đã xác minh.
8. Chặn ZIP hoàn tất nếu còn nguồn chờ/lỗi chưa được chủ chấp nhận, phiếu trùng chưa xử lý, dòng thiếu nguồn/sai NCC hoặc số phiếu, mã trùng/chưa kiểm, hàng mới thiếu/sai danh sách, sai đơn vị/SL/giá, hoặc chênh tổng chưa ghi rõ. Sau mọi chỉnh sửa phải đọc lại và chạy lại toàn bộ hai chiều, tổng và báo cáo. Chỉ khi đạt mới chạy: python Javis/scripts/validate_import_workbooks.py attachments/nhap-hang-victory/NhapHang_Victory_YYYY-MM-DD
9. ZIP workbook nhập/trả của mọi NCC, DanhSachSanPham nếu có hàng mới và báo cáo ngày; ảnh gốc ngoài ZIP.
10. Gửi Zalo khi chủ yêu cầu, lưu bằng chứng thành công và mã kết quả. Chỉ sau bằng chứng mới chạy validator --record và cập nhật kiem-soat/YYYY-MM-DD.json, checkpoint, SoLichSuGiaNhap.xlsx đúng một lần. Nếu ghi sổ lỗi, phục hồi theo bằng chứng, không gửi ZIP lần nữa.
11. Checkpoint ghi phạm vi/thời điểm quét, số nguồn/phiếu, trùng/chờ/lỗi, mã/tổng, file gửi, mã kết quả. Báo link ZIP, số phiếu/NCC, tổng từng NCC/toàn ngày và lỗi cụ thể.