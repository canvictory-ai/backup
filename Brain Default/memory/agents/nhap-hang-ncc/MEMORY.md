## Luật chủ dặn
- Khi đối chiếu mã hàng, tra mã hoặc tên từng mặt hàng trên phiếu trong KiotViet để xác định hàng đã có hay mới; thêm hàng mới vào DanhSachSanPham, ưu tiên mã KiotViet, rồi mã NCC, cuối cùng cấp mã HH.AI tuần tự.
- Với hàng đã có hoặc biến thể tương đương, ưu tiên mã và tên hàng trong KiotViet; hàng mới dùng mã và tên NCC, nếu NCC chỉ có tên thì giữ tên đó và cấp mã HH.AI.<số tuần tự>.
- Mặt hàng không có giá trên phiếu NCC thì ghi 0; mỗi ZIP phải kèm báo cáo theo ngày gồm số phiếu, số nhà cung cấp, tổng tiền từng nhà cung cấp và tổng toàn ngày.
- Báo cáo nhập hàng trình bày dễ nhìn, xuống dòng riêng cho từng nhà cung cấp và bôi đậm các chi tiết cần nổi bật.
- Báo cáo chỉ cần theo mẫu gọn gồm số phiếu, số nhà cung cấp, tổng theo từng nhà cung cấp và tổng ngày; chỉ nêu chi tiết những lỗi hoặc chênh lệch đã xác định.
- Trước khi ghi mã hàng mới, phải kiểm tra mã dự kiến trong master KiotViet và danh sách sản phẩm hiện có; mã NCC bị trùng mã hàng khác thì không dùng, còn mã HH.AI phải rà dãy đã dùng để chọn và kiểm tra số chưa tồn tại.
- Mã tự tạo cho hàng mới chỉ gồm tiền tố HH.AI và số tuần tự, không ghép thêm mã hoặc ký hiệu khác.
