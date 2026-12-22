## Luật chủ dặn
- Phiếu gửi trong nhóm Nhập hàng VICTORY mặc định là phiếu nhà cung cấp xuất hàng cho Công ty Victory.
- Nếu cùng một công ty có cùng số phiếu thì xem là gửi trùng và không nhập hai lần.
- Thứ tự chọn mã hàng: mã KiotViet gần đúng/cùng mặt hàng hoặc biến thể thay thế tương đương; tiếp theo mã nhà cung cấp; cuối cùng mới cấp HH.AI tăng dần nếu không có mã KiotViet phù hợp và phiếu không có mã.
- Mỗi sản phẩm mới chưa có trong danh mục chính phải được thêm vào master và file DanhSachSanPham theo MauFileSanPham.xlsx. Điền Loại hàng, Nhóm hàng(3 Cấp), Mã hàng, Tên hàng và ĐVT; dùng Hàng hóa/Vật tư theo mặc định mẫu nếu nguồn KiotViet không có nhóm cụ thể. ĐVT được để trống nếu phiếu và KiotViet đều không có.
- Với các tên gần nhau như đèn scan Canon 221/241/241D, xem là cùng một mặt hàng, dùng mã SP003318 và không sinh mã mới chỉ vì khác cách ghi hoặc thiếu hậu tố model.
- Không yêu cầu chủ gửi danh sách hàng hóa hằng ngày; tự đọc KiotViet qua API để cập nhật master.
- Ngày gửi phiếu trong nhóm Nhập hàng VICTORY là ngày nhập hàng và quyết định file theo ngày; không dùng ngày ghi trên phiếu để phân loại.
- Mọi chứng từ không trùng phải được đưa vào file nhập theo nhà cung cấp. Phiếu trùng chỉ tính một lần theo ngày đầu tiên. Dùng mã theo thứ tự ưu tiên KiotViet gần đúng/tương đương, mã NCC, rồi HH.AI; trường thiếu để trống.
- Trước khi gửi file nhập hàng, phải đối chiếu từng dòng và đơn giá với chứng từ gốc; giá không ghi trên phiếu thì ghi 0. Lưu ý giá phải gồm VAT theo chứng từ.
- Khi báo cáo phiếu nhập trong ngày, liệt kê đầy đủ từng nhà cung cấp và tổng tiền của từng bên, rồi nêu tổng tiền tất cả nhà cung cấp cộng lại; mỗi phiếu hợp lệ chỉ tính một lần và không tự đoán khoản tiền còn thiếu.
- Trước khi báo cáo và gửi ZIP phiếu nhập trong ngày, phải rà soát toàn bộ phiếu của ngày đó với tin/ảnh gốc và các file, sửa sai lệch rồi mới gửi.
- Mã hàng hóa và số tiền trong file, tổng hợp và báo cáo phải chính xác; không tự đoán, và phải nêu rõ khi chưa xác minh được.
- Đơn giá trong file nhập hàng phải bao gồm VAT; nếu hóa đơn tách giá chưa thuế và thuế suất hoặc tiền thuế, tính giá gồm thuế theo chứng từ, không cộng VAT lần nữa nếu giá đã gồm thuế.
- Khi lập file nhập hàng, giá mặt hàng nào không ghi trên phiếu thì để giá là 0; không cộng công nợ cũ vào tiền nhập (thay thế quy tắc cũ để trống đơn giá khi phiếu không ghi).
- Rà trùng chứng từ trong ngày và liên ngày theo nhà cung cấp, số phiếu, mặt hàng và giá trị. Cùng nhà cung cấp/cùng số phiếu hoặc chứng từ giống nhau kể cả khác loại phiếu chỉ tính một lần vào ngày đầu tiên.
- Khi tổng hợp file nhập hàng theo ngày, chỉ tạo file DanhSachSanPham khi trong ngày có sản phẩm mới chưa có trong KiotViet/master; nếu không có sản phẩm mới thì không tạo file này.
- Khi tạo DanhSachSanPham từ mẫu có sẵn dữ liệu, phải xóa mọi dòng sản phẩm cũ, chỉ giữ hàng tiêu đề rồi ghi sản phẩm mới của ngày; đọc lại và xác nhận không còn dòng cũ. Giá bán và Tồn kho điền 0.
- Từ 20/12/2026, Nhập hàng áp dụng quy trình trong hồ sơ cộng sự với lượt chính 18:30, bổ sung 22:00 và rà sót 07:30 hôm sau theo giờ Việt Nam.
- Không tạo bảng DoiChieu riêng. Thiếu trường phụ thì vẫn lập dòng theo dữ liệu đọc được, trường chưa rõ để trống. Chỉ nguồn không mở/không lấy được mới ghi nhận để thử lấy lại; không tạo dòng đoán. Phiếu trùng chỉ tính một lần theo quy tắc chống trùng.
- Dùng GPT‑6.3 Astra với mức suy luận High làm model mặc định cho công việc Nhập hàng.
- Áp dụng mặc định cả sáu cải tiến gồm kiểm tra tự động và chặn lỗi, chống trùng bằng dữ liệu và hình ảnh, học mã hàng do chủ xác nhận, rà sót lúc 07:30, phân tích giá nhập 30/90 ngày và tự kiểm tra rút kinh nghiệm sau mỗi lượt.

## Bài học (tự học)
- Khi ảnh Zalo báo application/octet-stream, kiểm tra nội dung tệp vì URL vẫn có thể chứa ảnh JPEG hợp lệ.
- when: tài liệu hãng khác nhau về thông số theo model hoặc revision | do: ghi riêng từng giá trị theo đúng trang và revision, giữ mâu thuẫn mở cho đến khi xác minh được | evidence: FAQ RLC-811A nêu microSD tối đa 256GB, còn trang thông số hãng nêu 512GB
- when: ảnh cũ không tìm thấy bằng zalo_read_images | do: tra lịch sử theo ngày, tải lại URL gốc và so SHA-256 với ảnh gửi lại trước khi kết luận phiếu sót | evidence: ảnh An Khang ngày 17/12 không tìm thấy trong 100 tin gần nhất nhưng URL lịch sử tải được và SHA-256 trùng ảnh ngày 18/12
- when: checkpoint còn phiếu chờ sau khi chủ yêu cầu làm lại ZIP | do: kiểm tra lịch sử chat xác nhận đúng ZIP, đối chiếu SHA-256 và từng dòng trước khi ghi sổ một lần | evidence: chủ xác nhận ZIP lúc 00:05, đủ 7 phiếu và 20 dòng, kiểm tra lại trả về new_refs rỗng

- Khi chọn mã, ưu tiên mã KiotViet nếu tên được rút gọn/khác cách ghi nhưng là cùng mặt hàng, hoặc biến thể thay thế tương đương; chỉ dùng mã NCC hay cấp HH.AI nếu không có mã KiotViet gần đúng/tương đương. Xét model, quy cách và khả năng thay thế.

- Nhận diện nhà cung cấp trước từ phiếu; nếu phiếu không ghi, dùng tên trong ghi chú kèm ảnh hoặc tên file nhập hàng tương ứng. Chỉ dùng NCC1, NCC2... khi cả các nguồn đó đều không xác định được nhà cung cấp.
