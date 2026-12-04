---
type: wiki
status: active
tags: [wiki, cài-đặt, thiết bị-công-nghệ]
created: 2026-12-04
updated: 2026-12-04
source: [[Tài liệu hãng - cài đặt NAS và sao lưu]]
---

# Cài đặt NAS và lưu trữ mạng

## Trước khi lắp
Xác nhận model NAS, số khay, danh sách ổ tương thích, dung lượng hữu dụng dự kiến, số người dùng, loại dữ liệu, quyền truy cập, nhu cầu snapshot/backup và nơi đặt bản sao thứ hai. Thống nhất cửa sổ bảo trì. RAID hoặc storage pool không thay thế backup. [[Tài liệu hãng - cài đặt NAS và sao lưu]]

## Lắp và cài hệ điều hành
1. Lắp ổ đĩa tương thích vào đúng khay theo Hardware Installation Guide. Cắm NAS vào LAN có DHCP và cấp nguồn.
2. Từ máy tính cùng mạng, dùng công cụ phát hiện của hãng hoặc địa chỉ quản trị trong hướng dẫn model.
3. Cài hệ điều hành NAS theo wizard, đọc kỹ cảnh báo xóa dữ liệu trên ổ.
4. Tạo tài khoản quản trị riêng, mật khẩu mạnh và MFA nếu thiết bị hỗ trợ. Tắt hoặc đổi thông tin đăng nhập mặc định.
5. Cập nhật hệ điều hành và ứng dụng theo hướng dẫn tương thích của hãng.
6. Tạo storage pool/volume theo nhu cầu dung lượng, khả năng chịu lỗi và số ổ. Xác minh lựa chọn trước khi xác nhận vì khởi tạo có thể xóa dữ liệu.
7. Tạo thư mục chia sẻ, người dùng/nhóm và quyền tối thiểu cần thiết. Kết nối một máy trạm để thử đọc/ghi.

## Backup và nghiệm thu
Tạo backup task bằng Hyper Backup hoặc công cụ hãng, chọn nguồn, đích độc lập và lịch. Kiểm tra trạng thái lần chạy đầu. Thử khôi phục một file vào vị trí khác trước khi bàn giao. Ghi lại địa chỉ quản trị, người giữ thông tin khôi phục, dung lượng, quyền chia sẻ và lịch backup theo quy trình bảo mật của khách. [[Tài liệu hãng - cài đặt NAS và sao lưu]]
## Thiết kế pool, quyền và bảo vệ dữ liệu
- Trước khi tạo pool, kiểm tra sức khỏe ổ, danh sách ổ tương thích của NAS, số khay và mức chịu lỗi/dung lượng mong muốn. RAID/pool có thể bảo vệ trước một số lỗi ổ đĩa nhưng không thay thế bản backup độc lập. Việc tạo hoặc thay đổi pool có thể xóa dữ liệu; đọc kỹ cảnh báo trên đúng phiên bản DSM trước khi xác nhận. [[Tài liệu hãng - cài đặt NAS và sao lưu]]
- Tạo nhóm người dùng theo vai trò, thư mục chia sẻ riêng và chỉ cấp quyền cần thiết. Kiểm tra quyền đọc/ghi bằng tài khoản người dùng thật, bật thùng rác/quota khi phù hợp, và bảo vệ khóa giải mã ở nơi tách biệt nếu thư mục được mã hóa. [[Tài liệu hãng - cài đặt NAS và sao lưu]]
- Bật xác thực nhiều yếu tố cho tài khoản quản trị nếu model/hệ điều hành hỗ trợ. Tránh mở giao diện quản trị trực tiếp ra Internet; ưu tiên VPN hoặc phương thức truy cập từ xa chính thức đã được tổ chức duyệt. [[Tài liệu hãng - cài đặt NAS và sao lưu]]

## Sao lưu và khôi phục
- Tạo tác vụ backup đến đích độc lập, ví dụ thiết bị khác hoặc kho lưu trữ được phê duyệt; theo dõi lần chạy đầu và cảnh báo. Đồng bộ thư mục không đồng nghĩa backup nếu thao tác xóa/lỗi có thể đồng bộ sang đích. [[Tài liệu hãng - cài đặt NAS và sao lưu]]
- Nghiệm thu bằng cách khôi phục thử một file vào thư mục khác và mở kiểm tra. Với backup mã hóa, xác nhận đã lưu khóa/mật khẩu giải mã; không có khóa có thể không khôi phục được dữ liệu. [[Tài liệu hãng - cài đặt NAS và sao lưu]]

## Khoanh vùng truy cập mạng
Nếu NAS không được phát hiện, xác nhận nguồn, link đèn Ethernet, cáp/cổng switch, DHCP/VLAN và địa chỉ IP trước khi reset. Nếu mở NAS bằng IP nhưng không bằng tên, kiểm tra phân giải tên/mạng máy trạm; nếu đăng nhập được nhưng không thấy share, kiểm tra quyền thư mục, giao thức chia sẻ và firewall. Không đổi nhiều thông số mạng cùng lúc; ghi lại IP và cấu hình trước khi sửa. [[Tài liệu hãng - cài đặt NAS và sao lưu]]

