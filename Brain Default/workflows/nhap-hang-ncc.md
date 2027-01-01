---
type: workflow
name: Nhập hàng NCC
slug: nhap-hang-ncc
status: active
group: Vận hành
description: Tiếp nhận chứng từ nhà cung cấp, đối chiếu hàng hóa, lập workbook nhập/trả và báo cáo theo quy trình hiện hành.
steps:
  - agent: nhap-hang-ncc
    task: "Thực hiện quy trình nhập hàng NCC theo yêu cầu hoặc lịch chạy: {{input}}"
created: 2026-12-23
updated: 2027-01-01
---

# Quy trình nhập hàng NCC

## Quy trình áp dụng

1. Đọc checkpoint bền gần nhất và chỉ lấy tin Zalo mới hơn checkpoint trong nhóm **Nhập hàng VICTORY**, phân trang đến hết phần tin mới. Bỏ qua ảnh đã thu hồi; đếm riêng ảnh và phiếu. Nếu công cụ phiếu không trả đủ ảnh, đọc trực tiếp từng tin ảnh còn hiệu lực theo message_id và chia lô theo giới hạn công cụ đến hết danh sách. Ghi lại ID cùng trạng thái đọc; nếu lượt bị gián đoạn, tiếp tục từ ID chưa xử lý. Không quét lại các ngày đã chốt. Ngày gửi ảnh quyết định ngày nhập; ngày in khác thì ghi chú.
2. Mặc định, mọi phiếu gửi vào nhóm là phiếu nhà cung cấp bán hàng cho bên mình, kể cả chứng từ mang tên “phiếu xuất kho” hoặc “phiếu giao hàng” của NCC; đó là NCC xuất hàng bán cho công ty mình. Chỉ loại khỏi nhập hàng khi chứng từ thể hiện rõ đây là hàng bên mình xuất bán/hoàn trả theo chiều ngược lại. Ghi chú loại chứng từ nếu cần.
3. Đọc từng ảnh, lấy nhà cung cấp, tên hàng, mã, đơn vị, số lượng, giá, VAT và tổng. Thiếu số phiếu hoặc đơn vị không làm dừng lượt; thông tin không có thì để trống, không đoán. Giá không ghi trên phiếu = 0; không cộng công nợ cũ.
4. Đối chiếu từng tên/mã hàng với hàng hóa đang kinh doanh trong KiotViet. Không dùng hàng đã ngừng kinh doanh để xác nhận mã/tên tương đương. Khi cần xác nhận trạng thái live, tìm mã trong danh mục hàng hóa để lấy ID rồi gọi chi tiết theo ID và đọc `isActive`; `true` là đang kinh doanh, `false` là đã ngừng kinh doanh. Nếu endpoint tra trực tiếp theo mã lỗi, dùng cách tìm trong danh mục rồi tra theo ID, không suy luận từ lỗi đó. Nếu hàng đang kinh doanh đã có hoặc biến thể tương đương đã xác minh, dùng tên và mã KiotViet. Nếu hàng mới, dùng tên và mã NCC khi có; nếu NCC không ghi mã thì cấp HH.AI.<số tuần tự>, sau khi kiểm tra dãy mã đã dùng. Thêm mọi hàng mới vào DanhSachSanPham.xlsx theo đúng mẫu. Thiếu đơn vị thì để trống.
5. Tạo workbook nhập/trả theo từng nhà cung cấp và DanhSachSanPham từ đúng các file mẫu đã được cấp. Với tất cả file mẫu, không tự tạo file thay thế hoặc đổi cấu trúc, bố cục hay định dạng; giữ nguyên sheet, tiêu đề, cột và kiểu trình bày, chỉ xóa dữ liệu mẫu và điền dữ liệu cần thiết. **Mỗi dòng Excel phải được đối chiếu đồng thời với đúng ảnh nguồn, đúng nhà cung cấp và đúng mã/tên in trên dòng hàng.** Chỉ ghi dòng sau khi cả ba thông tin khớp; gắn ID ảnh nguồn để truy lại. Không cần số phiếu trong file. Tạo DanhSachSanPham chỉ khi có hàng mới.
6. Tính tổng theo phiếu, nhà cung cấp và ngày từ tiền hàng trên chứng từ; ghi rõ chênh lệch hoặc thông tin chưa rõ trong báo cáo. Báo cáo gồm ngày, số ảnh, số phiếu, số nhà cung cấp, tổng từng NCC và tổng ngày.
7. Chạy validator, sửa lỗi có thể tự xử lý. Cảnh báo hoặc trường phụ thiếu được ghi chú nhưng không chặn bản nháp. Đóng ZIP gồm workbook, DanhSachSanPham nếu có và báo cáo; ảnh gốc ở ngoài ZIP.
8. Vào 18:30 hằng ngày theo giờ Việt Nam, xử lý phần tin mới sau checkpoint. Nếu không có phiếu mới hoặc thay đổi cần ghi nhận, không tạo ZIP và không gửi tin. Nếu còn lỗi hoặc dữ liệu chưa đọc hết, giữ checkpoint trước phần chưa xử lý và báo rõ điểm vướng. Khi đã xử lý hết phiếu mới, chốt workbook, báo cáo và ZIP rồi gửi vào nhóm **Nhập hàng VICTORY**. Chỉ đánh dấu checkpoint hoàn tất sau khi xác nhận gửi thành công; chống gửi lặp nếu bước ghi sổ lỗi.
9. Báo chủ số ảnh/phiếu/NCC, tổng theo NCC và ngày, link ZIP, tình trạng gửi và các điểm cần kiểm tra.

## Lịch

- Lịch duy nhất: 18:30 hằng ngày theo giờ Việt Nam, gửi báo cáo theo mẫu đã chốt kèm file ZIP vào nhóm **Nhập hàng VICTORY**.

## Quy tắc mã, tên và báo cáo

- Mã hàng có trong KiotViet: dùng mã và tên KiotViet.
- Hàng mới: dùng mã/tên NCC nếu có; nếu thiếu mã NCC thì dùng HH.AI.<số tuần tự>, rà trùng trước khi ghi.
- Tên không đọc được thì để trống, không tự đặt. Đơn vị không ghi thì để trống.
- Giá thành sản phẩm lấy theo phiếu: nếu phiếu tách riêng dòng thuế GTGT thì giá thành = giá gốc + thuế GTGT tương ứng; nếu không tách thuế thì dùng nguyên giá ghi trên phiếu. Nếu giá đã được sửa và viết tay trên phiếu thì ưu tiên giá viết tay.
## Mẫu báo cáo gửi nhóm

Dùng đúng bố cục sau, thay bằng số liệu của ngày đang xử lý:

**Báo cáo nhập hàng ngày DD/MM/YYYY**

- **Số ảnh:** …
- **Số phiếu:** …
- **Số nhà cung cấp:** …
- **Tổng tiền hàng:** **…đ**

Theo nhà cung cấp:

- **Tên NCC 1:** …đ
- **Tên NCC 2:** …đ
- Mỗi NCC nằm trên một dòng riêng; bôi đậm tên NCC và số tiền.

**Ghi chú:** Chỉ thêm mục này khi có lỗi, chênh lệch hoặc chi tiết cần lưu ý đã xác định cụ thể; nêu ngắn gọn các số liệu liên quan. Nếu không có điểm cần lưu ý thì bỏ mục Ghi chú. Không thêm nhận định mơ hồ.
