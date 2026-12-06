---
type: wiki
status: active
tags: [wiki, cài-đặt, thiết bị-công-nghệ]
created: 2026-12-04
updated: 2026-12-04
source: [[Tài liệu hãng - Google Home và Matter]]
---

# Cài đặt nhà thông minh và thiết bị IoT

## Chuẩn bị
Xác nhận model, ứng dụng hãng, chuẩn kết nối (Wi-Fi/Bluetooth/Zigbee/Thread/Matter), băng tần mạng, hub cần thiết, tài khoản chủ nhà và vị trí thiết bị. Đọc yêu cầu nguồn và chế độ ghép nối trong manual.

## Thêm thiết bị
1. Cấp nguồn hoặc sạc thiết bị; kết nối điện thoại vào mạng cần dùng.
2. Với thiết bị không Matter, cài và thiết lập trước bằng ứng dụng của nhà sản xuất. Với Matter, kiểm tra thiết bị/hub tương thích, ứng dụng hệ sinh thái và các yêu cầu mạng của hệ đó.
3. Đưa thiết bị vào pairing mode theo manual. Trong ứng dụng, chọn thêm thiết bị, quét QR hoặc nhập mã cài đặt; hoàn tất các bước ghép.
4. Gán đúng phòng, tên dễ hiểu và quyền thành viên. Chỉ liên kết dịch vụ bên thứ ba sau khi chủ nhà đồng ý.
5. Thử điều khiển tại chỗ, từ xa và automation đã tạo. Ghi rõ điều kiện phụ thuộc Internet/hub nếu có.

Với Google Home/Matter, nguồn chính thức yêu cầu thiết bị Matter, hub tương thích và IPv6 trong mạng Wi-Fi; thiết bị bên thứ ba không Matter cần được cài trong ứng dụng hãng trước khi liên kết. Yêu cầu khác nhau giữa hệ sinh thái. [[Tài liệu hãng - Google Home và Matter]]

## Bảo mật và khôi phục
Đổi mật khẩu mặc định, bật MFA nếu có, cập nhật firmware, giới hạn quyền chia sẻ và không mở cổng router tùy tiện. Nếu ghép thất bại, kiểm tra nguồn, Wi-Fi, mã QR, pairing mode và hub trước khi factory reset; reset có thể xóa cấu hình/automation đã lưu.
## Ghép nối thất bại
- Xác nhận thiết bị có nguồn, đang ở pairing mode đúng theo manual, điện thoại có Bluetooth/quyền mạng cục bộ cần thiết và đang dùng mạng mà hệ sinh thái yêu cầu. Kiểm tra mã QR/mã cài đặt, khoảng cách tới hub/router và tương thích Matter/hub trước khi thử lại. [[Tài liệu hãng - Google Home và Matter]]
- Với thiết bị Matter, kiểm tra đúng ứng dụng/hub hỗ trợ, phiên bản phần mềm và yêu cầu mạng của hệ sinh thái. Với thiết bị không Matter, hoàn tất liên kết trong ứng dụng của hãng trước khi thêm dịch vụ bên thứ ba. [[Tài liệu hãng - Google Home và Matter]]
- Trước khi factory reset hoặc unlink, kiểm tra trang trạng thái dịch vụ của hãng. Khi dịch vụ đang gián đoạn, tránh reset hoặc gỡ liên kết vì thiết bị có thể không ghép lại được cho đến khi dịch vụ phục hồi. Chỉ reset sau khi báo trước khả năng mất phòng, automation và cấu hình. [[Tài liệu hãng - Google Home và Matter]]

## Bảo mật và nghiệm thu
Đổi thông tin mặc định, cập nhật firmware, giới hạn người được chia sẻ quyền và không mở port router tùy tiện. Thử điều khiển tại chỗ, từ xa, automation, thông báo khi mất kết nối và hành vi khi Internet/hub không hoạt động; giải thích rõ tính năng nào phụ thuộc cloud. [[Tài liệu hãng - Google Home và Matter]]

