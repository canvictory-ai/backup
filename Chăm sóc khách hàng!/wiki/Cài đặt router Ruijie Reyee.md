---
type: wiki
status: active
tags: [wiki, mạng, ruijie, reyee, router]
created: 2026-12-06
updated: 2026-12-06
source: [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]], [[Nguồn Reyee Series Implementation Cookbook]]
---

# Cài đặt router Ruijie Reyee

## Phạm vi

Ruijie/Reyee có router Wi-Fi gia đình dòng RG-EW và gateway dòng RG-EG. Quy trình, menu, địa chỉ quản trị và mật khẩu mặc định khác theo model, hardware revision, vùng và firmware; trước khi hướng dẫn thao tác cụ thể, yêu cầu ảnh tem đáy máy hoặc mã model đầy đủ. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]] [[Nguồn Reyee Series Implementation Cookbook]]

## Chuẩn bị trước khi cấu hình

1. Ghi chính xác model, hardware revision và firmware nếu máy đã từng cài.
2. Xác định topology: modem/ONT đang bridge hay đang làm router; router Ruijie dùng làm router chính, access point hay thiết bị mở rộng.
3. Xin đúng thông tin WAN từ nhà mạng: PPPoE username/password, DHCP hay static IP; hỏi thêm VLAN Internet/IPTV/VoIP, yêu cầu MAC binding hoặc DNS tùy gói mạng. Không tự đoán thông số.
4. Nếu đang thay router đã chạy, chụp lại cấu hình WAN, LAN, Wi-Fi, VLAN và sao lưu cấu hình trước khi thay đổi.
5. Chuẩn bị máy tính/điện thoại, dây Ethernet và nguồn điện ổn định. Chỉ cập nhật firmware lấy đúng model và vùng từ trang hỗ trợ chính thức.

## Cấu hình router gia đình dòng RG-EW

1. Nối cổng WAN của router với cổng LAN của modem/ONT theo topology đã xác định. Kết nối máy tính vào cổng LAN của router hoặc vào SSID cài đặt ghi trên nhãn/được hướng dẫn cho đúng model.
2. Mở trình duyệt đến địa chỉ quản trị in trên nhãn hoặc trong hướng dẫn đúng model. Với RG-EW300N, guide ReyeeOS 1.380 ghi địa chỉ mặc định `192.168.110.1`; đây không phải giá trị mặc định đã xác minh cho mọi router Ruijie. Mật khẩu đầu tiên cũng phải lấy từ nhãn hoặc đúng tài liệu model. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]]
3. Chạy wizard cấu hình. Chọn WAN theo thông tin ISP: PPPoE nhập tài khoản nhà mạng; DHCP để router nhận thông số từ thiết bị upstream; Static IP chỉ nhập bộ IP, subnet mask, gateway và DNS đã được cấp. Nếu tài liệu đúng model có chức năng lấy tài khoản PPPoE từ router cũ, chỉ dùng khi cả hai thiết bị tương thích. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]]
4. Đặt SSID, mật khẩu Wi-Fi và vùng/quốc gia theo nơi lắp đặt. Dùng mã bảo mật mạnh và bảo mật do firmware hỗ trợ; tránh để Wi-Fi mở nếu không có chủ đích. Lưu thay đổi và chờ thiết bị áp cấu hình, sau đó kết nối lại bằng SSID mới. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]]
5. Đổi mật khẩu quản trị khỏi mật khẩu mặc định. Lưu bản sao lưu cấu hình sau khi hoàn tất. Khôi phục cài đặt gốc sẽ xóa cấu hình hiện tại, vì vậy không nhấn giữ Reset để thử khi chưa có bản sao lưu hoặc chưa được chủ thiết bị đồng ý. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]]

## Cấu hình gateway dòng Reyee RG-EG

1. Kết nối PC vào LAN của EG hoặc switch trong mạng cục bộ. Cookbook dùng eWeb tại `192.168.110.1`; nếu không mở được, xem địa chỉ gateway trên tem/tài liệu đúng model và kiểm tra default gateway trên PC. [[Nguồn Reyee Series Implementation Cookbook]]
2. Chạy `Network Setup` → `Start Setup`. Đặt tên project/mạng và mật khẩu quản trị; chọn kịch bản phù hợp với topology thực tế. [[Nguồn Reyee Series Implementation Cookbook]]
3. Cấu hình WAN bằng PPPoE, DHCP hoặc Static IP theo thông số ISP. PPPoE cần username/password; Static IP cần IP, subnet, gateway và DNS nhà mạng cung cấp. [[Nguồn Reyee Series Implementation Cookbook]]
4. Đặt SSID, mật khẩu Wi-Fi và vùng/quốc gia; tạo mạng rồi chờ cấu hình đồng bộ. Nếu triển khai gateway cùng switch và AP Reyee, dùng Ruijie Cloud App theo quy trình project để phát hiện thiết bị và quản lý theo topology. [[Nguồn Reyee Series Implementation Cookbook]]
5. Với VLAN, dual-WAN, VPN, captive portal hoặc mạng doanh nghiệp, lấy sơ đồ hiện tại và yêu cầu ISP/IT trước khi đổi. Cấu hình sai có thể làm mất kết nối cho nhiều thiết bị; dùng menu đúng phiên bản eWeb và xác minh từng VLAN/cổng sau khi lưu. [[Nguồn Reyee Series Implementation Cookbook]]

## Kiểm tra sau khi lưu

- Máy khách nhận IP, subnet, gateway và DNS hợp lệ.
- Truy cập được trang quản trị ở địa chỉ mới, WAN báo online và có phiên Internet.
- Thử lần lượt một máy bằng dây và một thiết bị bằng Wi-Fi; kiểm tra truy cập địa chỉ IP trước, sau đó kiểm tra phân giải tên miền.
- Nếu dùng cloud, xác nhận thiết bị online và cấu hình đã đồng bộ. EG có công cụ ping, traceroute và DNS lookup để khoanh vùng lỗi. [[Nguồn Reyee Series Implementation Cookbook]]

## Khoanh vùng lỗi cơ bản

- **Không vào được eWeb:** kiểm tra thiết bị đang nối đúng LAN/SSID cài đặt, máy khách nhận IP tự động, đọc default gateway bằng `ipconfig`, rồi mở đúng địa chỉ trên nhãn hoặc guide model. Không mặc định dùng `192.168.110.1` cho mọi model.
- **WAN không lên:** kiểm tra modem/ONT, đúng cổng WAN, loại kết nối, PPPoE credentials, VLAN hoặc ràng buộc MAC từ nhà mạng. Không reset nhà mạng hoặc đổi VLAN khi chưa biết thông số.
- **Có Wi-Fi nhưng không có Internet:** kiểm tra IP/gateway của máy khách, trạng thái WAN, DNS và thử thiết bị thứ hai. Nếu router mới nối sau một router khác, xác định có cần router mode, AP mode hay repeater/WISP theo thiết kế; không đổi mode chỉ để thử vì có thể tạo xung đột hoặc double NAT. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]] [[Nguồn Reyee Series Implementation Cookbook]] [[Lỗi cơ bản hệ thống mạng]]
- **Quên mật khẩu hoặc định reset:** trước tiên thử thông tin quản trị đã lưu và sao lưu nếu còn truy cập được. Reset gốc xóa cấu hình; hướng dẫn bước reset theo đúng model và chỉ làm khi người dùng chấp thuận mất cấu hình hiện tại. [[Nguồn Ruijie Reyee - hướng dẫn RG-EW1200G PRO và RG-EW300N]]

## Giới hạn

Đây là quy trình nền tảng cho Reyee RG-EW và RG-EG, không thay thế tài liệu model cụ thể. Khi người dùng gửi mã model, ảnh nhãn, ảnh cổng hoặc màn hình lỗi, đối chiếu lại hardware revision, firmware và khu vực trước khi đưa địa chỉ, mật khẩu mặc định, menu hay lệnh chính xác.
