# Kiểm soát nhập hàng Victory

Áp dụng từ 20/12/2026 và cập nhật theo chỉ dẫn mới nhất của chủ: tổng hợp toàn bộ ảnh/tệp thành file nhập theo nhà cung cấp, không tạo bảng đối chiếu riêng. Thư mục gốc là `attachments/nhap-hang-victory`. Lưu hồ sơ cả ngày tại `NhapHang_Victory_YYYY-MM-DD`. Xem [[Danh mục mã hàng Victory]].

## Chuẩn bị độc lập từ chứng từ

1. Lấy đủ trang tin nhóm đúng ngày giờ Việt Nam và so đầu cuối với checkpoint. Ghi danh sách tệp trước khi nhập Excel, kể cả tệp thu hồi, bản gửi lại, ảnh nhiều trang. Mỗi tệp có ID duy nhất (mã tin, thêm số thứ tự nếu nhiều tệp). Đếm riêng số tệp và số phiếu nhìn thấy, nhiều trang của một phiếu tính một. Nguồn không mở/không đọc được thì ghi nhận để thử lấy lại, không tạo dòng nhập đoán; thiếu trường phụ thì vẫn lập dòng theo phần đọc được và để trống trường thiếu. Xác minh truy cập lại trên Zalo trước khi gửi. Lưu bản gốc riêng trong thư mục con nguon/ theo ID, không thêm vào ZIP. Đọc đủ trang, không dùng tin chữ hoặc dữ liệu Excel đầu ra để tạo số đối chiếu.
2. Đọc từng ảnh/tệp mới và ghi chứng từ vào file nhập theo nhà cung cấp. Dùng tên nhà cung cấp trên chứng từ; nếu phiếu không ghi thì lấy tên trong ghi chú kèm ảnh hoặc tên file tương ứng. Chỉ khi cả ba nguồn đều không xác định được mới đặt NCC1, NCC2... theo thứ tự. Rà trùng trong ngày và liên ngày theo nhà cung cấp, số phiếu, mặt hàng và giá trị. Cùng nhà cung cấp/cùng số phiếu hoặc chứng từ giống nhau kể cả khác loại phiếu chỉ tính một lần vào ngày đầu tiên.
3. Lần nào chủ xác nhận tên hoặc sửa mã, thêm hoặc cập nhật ngay bản ghi alias, canonical_code, confirmed_by, recorded, source trong TenHangDaXacNhan.json sau khi so master, ghi mã dễ nhầm vào note. Đồng bộ product_alias_mappings trong checkpoint. Lưu bằng chứng sửa đổi, tránh hai mã hiệu lực cho cùng tên. Nếu tên phụ thuộc NCC/model thì ghi tên đầy đủ có thuộc tính phân biệt, không gán tên chung. Đọc lại trước khi áp dụng. Không học từ dự đoán.
4. Tạo ChungTu.json UTF-8 ngay trong thư mục ngày từ dữ liệu đọc độc lập. Ví dụ cấu trúc minh họa, thay toàn bộ bằng dữ liệu thật.

```json
{
  "date":"2026-12-20","source_count":1,"document_count":1,
  "sources":[{"id":"id-tin","sent":"2026-12-20T15:00:00+07:00","path":"nguon/id-tin.jpg","verified":true,"document_count":1}],
  "documents":[{"ref":"2026-12-20/id-tin/1","ids":["id-tin"],"status":"ok","supplier":"NCC mẫu","number":"P01","kind":"nhap","file":"NCC mau.xlsx",
    "line_count":1,"lines":[{"row":2,"source_name":"Tên ghi trên phiếu","code":"MA_MAU","unit":"Cái","qty":2,"price":100000,"vat":"excluded","rate":10,"amount":220000}],
    "printed":220000,"total":220000}],
  "new_codes":[],"suppliers":{"NCC mẫu":{"nhap":220000,"tra":0}},"totals":{"nhap":220000,"tra":0}
}
```

- Mỗi ref duy nhất theo ngày/tin/phiếu. Khai đủ ids của từng phiếu và document_count trên từng tệp nếu chứa nhiều phiếu. Với nguồn không truy cập/không đọc được, dùng verified=false và ghi reason để thử lấy lại. Chứng từ duplicate thêm first_date và first_ref của lần đầu, không tạo dòng Excel và không cộng tiền. Không chuyển phiếu sang pending chỉ vì thiếu trường phụ; vẫn lập dòng theo phần đọc được.
- Với phiếu ok, number để trống nếu thực sự không có. Mỗi dòng khai row theo số hàng Excel từ 2. Nếu master thiếu đơn vị, cần unit_verified=true chỉ khi đã đối chiếu được đơn vị trên nguồn. price là giá in trước giảm, vat là included nếu đã gồm thuế, excluded kèm rate theo % hoặc tax là tiền thuế của dòng trước giảm, missing và price=0 chỉ khi thực sự không ghi giá. Không đọc được giá thì chờ. kind=tra lấy giá trả, ghi thêm purchase_price nếu có giá nhập. Giảm giá Excel dùng số tiền trên đơn vị hoặc phần trăm theo thang 100. Chỉ quy đổi khi có căn cứ. Thành tiền amount sau giảm, làm tròn đồng theo chứng từ. Không tự phân bổ khoản chưa rõ.
- printed là tổng in (null khi không in), total là số hạch toán đã loại công nợ cũ. Khi khác nhau hoặc thiếu tổng in phải so lại, ghi explanation và chỉ đặt resolved=true khi có căn cứ rõ. Báo cả chênh lệch. Không rõ thì đưa phiếu về pending. Tự cộng độc lập theo từng NCC và cả ngày tách nhap và tra. Danh sách new_codes lấy từ chênh lệch với master trước khi thêm mã mới.
- Chỉ đặt các file Excel theo mẫu nhập/trả và DanhSachSanPham nếu có mã mới trong thư mục ngày. Không tạo DoiChieu.xlsx. Mỗi chứng từ không trùng phải có dòng nhập theo dữ liệu đọc được; phiếu trùng chỉ tính một lần theo ngày đầu tiên. Trường thiếu thì để trống. Trước khi lập DanhSachSanPham, xóa mọi dòng sản phẩm cũ trong mẫu, giữ tiêu đề và chỉ ghi mã mới sau khi đã đồng bộ KiotViet/cập nhật master; đọc lại xác nhận không còn hàng cũ. Điền Loại hàng, Nhóm hàng(3 Cấp), Mã hàng, Tên hàng, ĐVT; mặc định Hàng hóa/Vật tư nếu KiotViet không có nhóm cụ thể, Giá bán và Tồn kho là 0. Mọi dòng nhập ưu tiên mã KiotViet nếu tên rút gọn/khác cách ghi nhưng cùng hàng hoặc biến thể thay thế tương đương; kế tiếp mã NCC, cuối cùng mới cấp HH.AI tuần tự. Đưa bản làm việc khác vào thư mục con.

## Kiểm tra và gửi

Chạy tại gốc vault, thay ngày thực tế trong đường dẫn.

```sh
python Javis/scripts/validate_import_workbooks.py attachments/nhap-hang-victory/NhapHang_Victory_YYYY-MM-DD
```

- Dùng script để phát hiện lỗi định dạng file. Không tạo bảng DoiChieu riêng; rà trùng theo quy tắc đã nêu. Không loại phiếu vì còn trường phụ chưa rõ; giữ nguyên nguồn và để trống trường thiếu. Gói gửi gồm file nhập của toàn bộ nhà cung cấp trong ảnh/tệp đã nhận.
- Cùng mã, đơn vị, giá gồm VAT, loại giá 0, hàng trả, phiếu trùng và giá không tương đương. Đọc prices để báo mức biến động từ 10%, thấp nhất 30/90 ngày, giá gần đây từng NCC và cao hơn trung vị 90 ngày (tối thiểu 3 dòng giá hợp lệ). So lại lần gần nhất theo giờ gửi nếu nhiều giá cùng ngày. Kiểm cả các lượt trước trong ngày qua sổ và hồ sơ gốc. Chỉ báo ước tính tiết kiệm sau khi kiểm tên NCC, quy cách, chiết khấu, lượng, vận chuyển, bảo hành và điều kiện tương đương. Lấy lượng nhân chênh lệch giá với lần gần nhất của NCC khác, ghi ngày tham chiếu và nêu rõ đây là giá lịch sử. Thiếu dữ liệu thì ghi chưa đủ cơ sở.
- Sau khi có bằng chứng gửi thành công chạy lại cùng lệnh thêm --record để lưu chỉ mục kiem-soat/YYYY-MM-DD.json, sau đó mới cập nhật checkpoint và SoLichSuGiaNhap.xlsx theo ref/dòng đúng một lần. Lưu mã kết quả gửi. Nếu ghi sổ lỗi thì phục hồi từ xác nhận gửi, tuyệt đối không gửi lại. Nếu phiếu đã gửi phải điều chỉnh, giữ bản cũ, lập báo cáo sửa và đối chiếu trước khi thay chỉ mục.
- Cuối mỗi lượt, kể cả không có phiếu, kiểm tra số nguồn, phiếu sót/trùng/chờ, mã và đơn vị, giá, VAT, tổng, file thực gửi và lỗi chủ đã sửa. Ghi thời điểm quét thành công, số liệu và việc chưa xong trong checkpoint theo ngày/lượt, không đẩy mốc qua đoạn chưa quét. Tra lại mục chờ ở lượt sau. Lưu bài học theo cơ chế JAVIS_LESSON khi có bằng chứng mới, không biến suy đoán thành luật. Không tự sửa luật của chủ.
