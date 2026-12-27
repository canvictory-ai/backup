---
type: wiki
status: active
tags: [wiki, camera, reolink, troubleshooting]
created: 2026-12-27
updated: 2026-12-27
source: "[[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]"
---
# Reolink TrackMix PoE - 30 mục lỗi và chẩn đoán

Phạm vi là camera Reolink TrackMix PoE. Các mục dưới đây là hướng khoanh vùng an toàn theo hub hỗ trợ, manual và FAQ hãng; chưa thử trên thiết bị thực. Hub có các khối thông số mâu thuẫn về Auto Tracking và tốc độ PTZ, đồng thời firmware phụ thuộc hardware version. Xác nhận nhãn model/hardware version, firmware và app/client trước khi hướng dẫn tính năng hay cập nhật firmware. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]

## Nguồn và cài đặt ban đầu (6 mục)

1. **Camera không lên:** kiểm tra nguồn đang dùng là PoE IEEE 802.3af 48V active hoặc adapter DC 12V/2A đúng nhãn; xem đèn/link cổng Ethernet. Không thử dây nguồn trần. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
2. **Có nguồn nhưng app không tìm thấy:** kiểm tra cáp/link, camera và điện thoại cùng mạng LAN; thử tìm bằng Reolink Client trên máy tính trong cùng mạng. Nếu vẫn không thấy, ghi model router/switch và trạng thái đèn để khoanh vùng. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
3. **Không có link Ethernet:** thử cáp 8 pin đã biết tốt và một cổng switch khác; kiểm tra cổng PoE có đúng chuẩn active. Chưa kết luận camera hỏng chỉ từ một cáp. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
4. **Cài đặt lần đầu bị dừng ở khởi tạo:** đi theo mục Initial setup cho TrackMix PoE trong hub, kiểm tra ứng dụng/client và làm theo trạng thái hiển thị; không reset trước khi ghi nhận lỗi đang gặp. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
5. **Không nhận adapter:** xác nhận adapter đúng đầu nối và thông số 12V/2A trên tài liệu model; không thay adapter có điện áp khác. Nếu nhãn thiết bị khác, ưu tiên nhãn của đúng máy và dừng cấp nguồn khi không khớp. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
6. **Lắp ngoài trời, đầu nối có nguy cơ ẩm:** lắp nắp chống nước ở đầu cáp và che mối nối theo hướng dẫn lắp đặt; quan sát gioăng/đầu nối trước khi cấp nguồn. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]

## Hình ảnh, âm thanh và phát hiện (6 mục)

7. **Live view không mở:** thử xem trên app và Client, kiểm tra camera còn online và stream; giảm tải bằng substream để phân biệt vấn đề mạng với cấu hình stream. Ghi thông báo lỗi nguyên văn. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
8. **Hình bị giật hoặc tải chậm:** so sánh Main Stream và Sub Stream, kiểm tra link mạng và thử trên thiết bị khách khác; chỉ đổi bitrate/frame rate sau khi ghi lại cấu hình ban đầu. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
9. **Hình đêm tối hoặc quá sáng:** kiểm tra chế độ ngày/đêm, IR và spotlight; thử tắt/bật spotlight trong app/client và quan sát lại cùng góc cảnh. Không khẳng định hỏng đèn nếu chưa thử theo môi trường thực. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
10. **Không đổi góc PTZ:** thử lệnh pan/tilt trong app/client khi camera online; kiểm tra vùng hành trình có vật cản. Thông số điều khiển thay đổi giữa các khối thông số của hub, nên xác nhận hardware version trước khi kết luận giới hạn tốc độ/góc. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
11. **Không thấy hai khung hình hoặc zoom như mong đợi:** kiểm tra chế độ hiển thị theo FAQ riêng về dual-view/auto-zoom; so sánh app với trình duyệt và ghi phiên bản. Hub có khác biệt mô tả tracking theo biến thể, cần xác nhận firmware trước kết luận tính năng. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
12. **Không có cảnh báo người/xe/thú cưng:** kiểm tra loại phát hiện, vùng hoạt động, lịch và độ nhạy; thử một sự kiện có thể quan sát được. Pet detection được FAQ ghi là beta cho mèo/chó, không xem việc thiếu nhận diện thú khác là lỗi đã xác minh. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]

## Ghi hình và lưu trữ (6 mục)

13. **Không có video playback:** kiểm tra lịch ghi hình, nguồn lưu trữ đã cấu hình và khoảng thời gian đang xem; tạo sự kiện thử rồi kiểm tra lại timeline. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
14. **Không ghi theo chuyển động:** kiểm tra motion detection đang bật, lịch ghi motion và vùng phát hiện; thực hiện thử có người đi qua vùng đó, rồi đối chiếu thời điểm sự kiện. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
15. **Không ghi liên tục:** xác nhận đã chọn recording schedule 24/7 và thiết bị lưu trữ đang khả dụng; không mặc định camera đang ghi liên tục vì mặc định hãng nêu là motion-triggered. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
16. **Không có thẻ SD trong danh sách:** tháo nguồn trước khi kiểm tra khe theo hướng dẫn, xác nhận thẻ đúng chiều và khả năng tương thích theo hub. Thông số hub nêu tối đa 512GB nhưng cần đối chiếu revision/firmware cụ thể. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
17. **Cần ghi nhưng chưa lắp microSD:** FAQ xác nhận microSD là tùy chọn; có thể dùng FTP theo cấu hình hỗ trợ. Nếu cần xem/tải playback thuận tiện từ camera, hãng khuyến nghị thẻ microSD. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
18. **Playback có nhưng tải clip thất bại:** kiểm tra quyền truy cập, mạng và dung lượng/đường lưu trên thiết bị đang tải; thử một đoạn ngắn và ghi thông báo lỗi trước khi thay cấu hình lưu trữ. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]

## Mạng và tích hợp (6 mục)

19. **Camera offline trên app:** kiểm tra nguồn/link Ethernet trước, sau đó xác nhận router cấp mạng và thử Client trong LAN; ghi IP, subnet, gateway nếu đọc được. Chưa đổi IP/reset khi chưa lưu cấu hình hiện hành. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
20. **Thêm vào phần mềm bên thứ ba không được:** FAQ nói RTSP và các cổng khác có thể bị tắt mặc định; kiểm tra Device Settings > Network > Advanced > Port Settings trong Reolink Client. Chỉ bật cổng cần dùng và giới hạn truy cập mạng. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
21. **RTSP/ONVIF không kết nối:** xác nhận đúng địa chỉ, tài khoản, mật khẩu và cổng đã bật; thử trong LAN trước khi mở truy cập từ xa. Cổng/giao diện có thể khác theo firmware, nên chụp phiên bản và trang Port Settings. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
22. **Không xem được qua trình duyệt:** thử trình duyệt được hub liệt kê (Edge, Chrome, Firefox, Safari), kiểm tra truy cập LAN và đăng nhập. Nếu app vẫn xem được, ghi lại trình duyệt/phiên bản để tách lỗi client. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
23. **Không gửi FTP:** kiểm tra FTP đang bật, địa chỉ máy chủ/port/tài khoản và quyền ghi thư mục; thử kết nối nội bộ trước. Không gửi thông tin đăng nhập FTP vào nhóm công khai. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
24. **Không đồng bộ giờ hoặc lịch ghi lệch:** kiểm tra ngày giờ, múi giờ và NTP trong cài đặt; xác nhận giờ hiển thị sau khi lưu trước khi kết luận lịch ghi lỗi. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]

## Bảo trì và xử lý sự cố (6 mục)

25. **Không nghe tiếng hoặc không đàm thoại:** kiểm tra quyền micro/loa của app-client và volume thiết bị; thử ghi/xem âm thanh rồi thử đàm thoại hai chiều. FAQ xác nhận có mic và loa tích hợp, nhưng chưa thử thiết bị thực tế. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
26. **Spotlight không bật/tắt theo mong muốn:** thử điều khiển thủ công qua Reolink App/Client theo FAQ, rồi kiểm tra thiết lập bật theo chuyển động. Không tháo cụm đèn. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
27. **Camera mất quyền truy cập:** dùng tài khoản đã được cấp và kiểm tra user management; không chia sẻ mật khẩu admin. Nếu quên mật khẩu, chỉ dùng quy trình khôi phục/reset của manual sau khi chủ thiết bị chấp nhận cấu hình lại. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
28. **Cần khởi động lại hoặc khôi phục:** ưu tiên Reboot trong cài đặt. Restore/reset có thể làm mất cấu hình, nên ghi lại cấu hình và xác nhận người quản lý trước khi thực hiện. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
29. **Định nâng firmware:** đọc hardware version và firmware từ System Information, chỉ lấy gói tương ứng đúng nhánh trên hub; giữ nguồn ổn định và không ngắt điện khi nâng. Nếu revision chưa rõ thì chưa cập nhật. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
30. **Không hoạt động cùng Home Hub/NVR:** kiểm tra hướng dẫn tương thích riêng trong hub, model và firmware của Hub/NVR, rồi thử thêm camera trong LAN. Không khẳng định mọi NVR bên thứ ba hỗ trợ đầy đủ dual-view/PTZ; ma trận tương thích chi tiết chưa xác minh. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]

## Mức xác minh và phần cần bổ sung
30 mục được chắt lọc theo Support Hub, User Manual và FAQ chính hãng; chưa thử thiết bị thực tế. Cần xác minh theo máy cụ thể: hardware version/firmware, sự khác nhau về Auto Tracking và tốc độ PTZ trên các khối thông số, cùng ma trận tương thích NVR/Hub theo revision. [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]]
