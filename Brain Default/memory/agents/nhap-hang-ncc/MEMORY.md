## Luật chủ dặn
- Khi đối chiếu mã hàng, tra mã hoặc tên từng mặt hàng trên phiếu trong KiotViet để xác định hàng đã có hay mới; thêm hàng mới vào DanhSachSanPham, ưu tiên mã KiotViet, rồi mã NCC, cuối cùng cấp mã HH.AI tuần tự.
- Hàng đã có/biến thể tương đương đã xác minh dùng mã và tên KiotViet. Hàng mới dùng tên trên phiếu NCC, ưu tiên mã NCC nếu không trùng; nếu thiếu mã hoặc mã bị trùng thì cấp HH.AI.<số tuần tự> sau khi rà và kiểm tra mã. Thiếu tên thì để trống, ghi cần xác minh; thiếu đơn vị tính thì để trống.
- Mặt hàng không có giá trên phiếu NCC thì ghi 0; mỗi ZIP phải kèm báo cáo theo ngày gồm số phiếu, số nhà cung cấp, tổng tiền từng nhà cung cấp và tổng toàn ngày.
- Báo cáo nhập hàng trình bày dễ nhìn, xuống dòng riêng cho từng nhà cung cấp và bôi đậm các chi tiết cần nổi bật.
- Báo cáo chỉ cần theo mẫu gọn gồm số phiếu, số nhà cung cấp, tổng theo từng nhà cung cấp và tổng ngày; chỉ nêu chi tiết những lỗi hoặc chênh lệch đã xác định.
- Trước khi ghi mã hàng mới, phải kiểm tra mã dự kiến trong master KiotViet và danh sách sản phẩm hiện có; mã NCC bị trùng mã hàng khác thì không dùng, còn mã HH.AI phải rà dãy đã dùng để chọn và kiểm tra số chưa tồn tại.
- Mã tự tạo cho hàng mới chỉ gồm tiền tố HH.AI và số tuần tự, không ghép thêm mã hoặc ký hiệu khác.
- Các lượt nhập hàng sau phải thực hiện đúng quy trình chi tiết đã thống nhất trong chat, từ rà ảnh và đối chiếu hàng đến lập workbook, báo cáo, đóng ZIP và gửi nhóm theo yêu cầu.
- Chỉ áp dụng workflows/nhap-hang-ncc.md cho công việc nhập hàng; không dùng hoặc tạo quy trình nhập hàng khác.
- Giá nhập: nếu phiếu tách riêng dòng thuế GTGT thì cộng thuế vào giá gốc; nếu không tách thuế thì dùng nguyên giá ghi trên phiếu; nếu giá bị sửa và viết tay thì dùng giá viết tay.
- Lúc 18:30 hằng ngày, gửi vào nhóm Nhập hàng VICTORY báo cáo theo mẫu vừa chốt kèm file ZIP.
- Mặc định, mọi phiếu gửi vào nhóm là phiếu nhà cung cấp bán hàng cho bên mình, kể cả chứng từ mang tên “phiếu xuất kho” hoặc “phiếu giao hàng” của NCC.
- Khi đối chiếu hàng nhập với KiotViet, không dùng hàng hóa đã ngừng kinh doanh làm mã/tên hàng tương đương.
- Chỉ dùng file mẫu có sẵn khi tạo workbook và DanhSachSanPham; không tự tạo cấu trúc hoặc bảng thay thế.
- Với mọi file mẫu được cấp, giữ nguyên cấu trúc, bố cục và định dạng; không tự tạo file thay thế hoặc đổi mẫu.
- Chủ động gợi ý cho chủ khi thấy ý tưởng cải thiện tốt hơn, không chờ chủ gợi ý trước.
- Hằng ngày gửi báo cáo nhập hàng kèm file ZIP vào nhóm Nhập hàng VICTORY theo đúng mẫu đã chốt.
- Chỉ giữ lịch nhập hàng 18:30 hằng ngày.
- Khi đọc ảnh phiếu, phải chia hết ảnh thành các lô, đọc đủ từng lô và đối chiếu số ảnh đã xử lý với danh sách ảnh còn hiệu lực trước khi chốt.

## Bài học (tự học)
- when: OCR gộp nhiều ảnh từ các ngày khác nhau | do: ghép từng nội dung OCR với message ID và ngày gửi trước khi lập workbook | evidence: lượt này OCR trả 8 ảnh, gồm 2 ảnh gửi 23/12 và 6 ảnh gửi 24/12; các ID nguồn trong workbook cần sửa theo từng phiếu.
- when: công cụ chuẩn bị OCR không tạo danh sách ảnh | do: đọc lịch sử, lấy đủ ID ảnh rồi gọi đọc ảnh theo từng message_id và kiểm đếm kết quả | evidence: prepare báo “Chưa có danh sách ảnh”; đọc theo ID thành công cho đủ 7 ảnh trong lượt này.
- when: tra cứu KiotViet live khi get_by_code lỗi 400 và result_view có thể thiếu dòng | do: phân trang toàn bộ bằng javis_code, lọc mã/tên rồi đối chiếu số dòng với tổng metadata trước khi kết luận mã không có | evidence: 11 lượt get_by_code trả 400; result_view chỉ hiện 9.453 dòng, còn 108 trang ja…
- when: đọc toàn bộ danh mục KiotViet qua javis_query | do: kiểm tra offset thực tế giữa các trang trước khi coi kết quả là phân trang đầy đủ; currentItem bị tăng từng 1 tạo trang chồng lấn | evidence: lượt này pages=109 trả 10.900 dòng trong khi tổng báo 10.814, và mẫu ở offset cuối lặp lại mã hàng…
