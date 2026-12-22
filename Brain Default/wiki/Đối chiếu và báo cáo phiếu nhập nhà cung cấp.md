---
type: wiki
status: active
tags: [wiki]
origin: javis-learned
created: 2026-12-12
updated: 2026-12-19
source: [[conversations/2026-12-12]]
---
Khi xử lý phiếu nhập, ưu tiên mã KiotViet nếu tên hàng và model/thuộc tính phù hợp; nếu không khớp thì dùng mã nhà cung cấp, và chỉ tạo mã HH.AI khi phiếu không có mã nhà cung cấp. [[conversations/2026-12-12]]
Trước khi gửi file, đối chiếu từng dòng hàng và đơn giá với phiếu gốc; giá mặt hàng nào không ghi trên phiếu thì để giá là 0. Không cộng công nợ cũ vào tiền nhập. [[conversations/2026-12-12]] [[conversations/2026-12-19]]
Khi báo cáo và gửi gói file nén trong ngày, liệt kê từng nhà cung cấp, tổng tiền từng bên và tổng tiền tất cả nhà cung cấp cộng lại. [[conversations/2026-12-12]]

## Quy tắc xử lý chứng từ và nhà cung cấp

- Khi đọc nhóm Nhập hàng VICTORY, chỉ lấy dữ liệu nghiệp vụ từ ảnh và file đính kèm; bỏ qua nội dung trao đổi dạng tin nhắn chữ trong nhóm. Dùng thời điểm gửi ảnh/file để xếp ngày. Nếu ảnh/file mờ, bị cắt hoặc thiếu dữ kiện thì đánh dấu chưa xác minh, không suy đoán. [[Danh sách nhà cung cấp Victory]]
- Trước khi đưa ảnh/file vào workbook, phải xác minh có thể truy xuất lại từ Zalo tại thời điểm tổng hợp. Lịch sử hoặc cache đã lưu có thể còn giữ ảnh sau khi thu hồi, nên bản ghi lịch sử không đủ để chứng minh ảnh còn hiệu lực. Nếu không truy xuất lại được, loại khỏi file và tổng tiền, ghi nhận mã tin là ảnh đã thu hồi/không còn truy cập được. [[attachments/nhap-hang-victory/checkpoint.json]]
- **Chống trùng liên ngày:** khi đối chiếu trùng, phải kiểm tra nhà cung cấp + số phiếu (và nội dung mặt hàng/số tiền) với **cả các ngày trước** trong `checkpoint.json`, không chỉ trong cùng ngày. Nếu 2 chứng từ y hệt nhau (cùng NCC, cùng số phiếu/nội dung/giá tiền), kể cả khác loại chứng từ như *Đơn đặt hàng* và *Phiếu xuất kho*, xem là trùng và chỉ nhập 1 lần ở ngày đầu tiên. [[conversations/2026-12-19]]
- Mọi phiếu được gửi vào nhóm Nhập hàng VICTORY đều được đưa vào file nhập của ngày gửi tin, kể cả hóa đơn chưa phát hành, hàng chưa giao hoặc chứng từ có nguyên nhân chưa hoàn tất khác. Không loại phiếu chỉ vì trạng thái phát hành/giao hàng. [[Danh mục mã hàng Victory]]
- Nhận diện nhà cung cấp bằng thông tin trên chứng từ. Nếu địa chỉ hoặc mã số thuế khớp với danh sách nhà cung cấp đã biết, chủ động gán chứng từ cho nhà cung cấp đó. [[Danh mục mã hàng Victory]]
- Nếu chứng từ không có thông tin nào đủ để nhận diện nhà cung cấp, vẫn tạo file riêng trong ngày với tên NCC1, NCC2, NCC3... theo thứ tự phát hiện; không bỏ phiếu và không tự đoán tên. [[Danh mục mã hàng Victory]]
- Thiếu số hóa đơn không ngăn việc nhập phiếu nếu người dùng đã xác nhận không cần số đó. Ghi nhận chứng từ theo ngày gửi nhóm và giữ các dữ liệu còn đọc được. [[Danh mục mã hàng Victory]]
- Khi hóa đơn tách tiền hàng và VAT, đơn giá nhập phải bao gồm VAT; kiểm tra theo tổng thanh toán để tránh cộng thuế hai lần. [[Danh mục mã hàng Victory]]
- Trước khi gửi, kiểm tra từng dòng với ảnh/chứng từ gốc, gồm tên, mã, đơn vị, số lượng, đơn giá đã gồm VAT và tổng tiền; báo cáo đủ từng nhà cung cấp, tổng tiền từng bên và tổng chung. [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]]

