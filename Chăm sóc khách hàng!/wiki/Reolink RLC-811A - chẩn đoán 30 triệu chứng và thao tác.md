---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, camera, reolink, rlc-811a]
created: 2026-12-17
updated: 2026-12-17
source: "[[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]"
---

# Reolink RLC-811A - chẩn đoán 30 triệu chứng và thao tác

Phạm vi là camera PoE RLC-811A, không phải các mẫu RLC khác. Trang hỗ trợ hãng liệt kê ít nhất hai hardware version `IPC_523128M8MP` và `IPC_560B158MP` cùng nhánh firmware khác nhau. Ghi hardware version, firmware và app/client trước khi nâng cấp; các bước dưới đây được xác minh theo tài liệu hãng, chưa thử trên thiết bị thực tế. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]

## Nguồn/PoE và khởi tạo

1. **Camera không lên nguồn qua PoE:** dùng cổng/injector/switch IEEE 802.3af, 48V active và kiểm tra link Ethernet. Không dùng passive PoE không rõ chuẩn. Nghiệm thu bằng đèn/link và camera xuất hiện trên app. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
2. **Cấp nguồn bằng adapter:** model hỗ trợ DC 12V/1A; adapter này chỉ cấp nguồn, Ethernet vẫn cần cho mạng. Xác nhận đúng cực/nhãn adapter, không chập thử dây. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
3. **Không tìm thấy khi cài lần đầu:** kiểm tra nguồn/link, cắm vào cùng mạng LAN, thử app/client trên thiết bị khác và xác nhận điện thoại không đang ở guest/VLAN tách biệt. Ghi model router/switch và kết quả dò tìm. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
4. **Cáp bấm không có link:** dùng cáp Ethernet 8 pin CAT5 trở lên và sơ đồ T-568B; kiểm tra đầu bấm, sau đó thử cáp đã biết tốt. Không kết luận camera hỏng chỉ từ một sợi cáp. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
5. **Camera không vào mạng qua router PoE:** xác nhận cổng router thật sự có PoE chuẩn hỗ trợ, vì cổng LAN thông thường truyền dữ liệu nhưng không cấp điện. Thử một injector/switch PoE chuẩn phù hợp. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
6. **Cần lắp ngoài trời:** siết nắp chống nước ở đầu cáp và che mối nối bằng hộp nối/nắp chống nước; tránh để cáp/đầu nối đọng nước. Nghiệm thu trực quan phần gioăng và đầu nối trước khi đưa vào vận hành. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]

## Hình ảnh, zoom và ban đêm

7. **Hình xem trực tiếp đen hoặc không có preview dù thiết bị online:** thử Clear/Fluent, một thiết bị khách và một mạng khác; xác định live view hay chỉ một client bị lỗi trước khi reset. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
8. **Luồng xem giật hoặc không tải ổn định:** chuyển giữa Clear và Fluent, so sánh trong LAN và từ mạng ngoài; nếu chỉ lỗi ngoài LAN, kiểm tra uplink/WAN trước camera. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
9. **Ảnh quá rộng hoặc thiếu chi tiết ở vùng xa:** RLC-811A có ống kính thay tiêu cự 2.7-13.5 mm; điều chỉnh zoom/quang học theo giao diện hỗ trợ và cố định lại khớp gá. Xác nhận trường nhìn sau chỉnh. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
10. **Ảnh mờ do mặt ngoài ống kính ẩm:** lau nhẹ bằng khăn khô, mềm; không dùng hóa chất mạnh hoặc tháo kính. Nếu sương ở bên trong còn kéo dài, chụp ảnh và chuyển hãng/kỹ thuật. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
11. **Ảnh đêm có màu nhưng quá tối khi tắt spotlight:** đây là hành vi dự kiến; hãng nêu spotlight bật mới có ảnh màu ban đêm, tắt spotlight thì ảnh đêm đen trắng. Chọn lại chế độ theo nhu cầu và môi trường. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
12. **Spotlight không sáng khi phát hiện:** xác nhận camera có ghi nhận sự kiện người/xe, chế độ spotlight và lịch; thử bật thủ công. Nếu phát hiện cũng không có, xử lý nhánh Smart Detection thay vì thay đèn ngay. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
13. **Ảnh ban đêm mờ do sương/nước bên trong:** không mở thân camera. Với ẩm ngoài, lau khô; kiểm tra vị trí tránh nơi nước tụ và bảo vệ đuôi cáp. Ẩm vẫn còn thì gửi ảnh live view cho hỗ trợ. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]

## Phát hiện và thông báo

14. **Không phát hiện người/xe/thú:** kiểm tra vị trí/góc nhìn, vật cản, detection zone, độ nhạy và kích cỡ đối tượng. Thử đi ngang qua vùng quan sát và đối chiếu clip/event. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
15. **Phát hiện bỏ sót khi đối tượng đi thẳng vào camera:** xem góc lắp và vùng mục tiêu; tránh hướng gần thẳng xuống nền hoặc bị cây che. Thử hướng di chuyển ngang và giữ nguyên các thông số khác để so sánh. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
16. **Báo động giả do cây cối/nền chuyển động:** thêm vùng không phát hiện cho khu vực gây nhiễu, chỉnh độ nhạy từng bước rồi đánh giá cùng điều kiện ánh sáng. Không loại bỏ vùng cần giám sát. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
17. **Có clip nhưng không phân loại người/xe/thú:** kiểm tra bộ lọc event, cấu hình smart detection và firmware; tải mẫu clip rõ để đối chiếu, đừng nhầm nhãn “motion/others” với bằng chứng camera không ghi. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
18. **Có phát hiện nhưng không có push:** kiểm tra app được phép gửi notification trong cài đặt điện thoại, công tắc push trên camera và lịch loại sự kiện. Gửi thử một sự kiện có kiểm soát. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
19. **Push đến trễ hoặc lúc có lúc không:** kiểm tra mạng Internet, chế độ tiết kiệm dữ liệu/pin và Do Not Disturb của Android; so sánh push với event log/clip trên camera. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
20. **Push không hoạt động ngoài mạng nhà:** kiểm tra truy cập app qua một Wi-Fi khác hoặc dữ liệu di động, ghi UID và phiên bản app; không mở cổng router tùy tiện. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
21. **Không gửi email cảnh báo:** kiểm tra sự kiện được nhận diện và lịch email; thử một lần với điều kiện cố định và kiểm tra thư rác/kết nối gửi đi. Xác minh thông tin máy chủ mail riêng theo nhà cung cấp. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]

## Ghi hình, thẻ nhớ và tích hợp

22. **Không cần NVR nhưng vẫn muốn ghi:** có thể ghi vào microSD cắm trong camera; kiểm tra thẻ và cấu hình lịch/ghi sự kiện. Không giả định model bắt buộc phải có recorder. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
23. **Storage báo No SD card/Not detected hoặc 0GB:** lắp lại đúng chiều khi camera đã tắt, xác nhận thẻ tương thích và FAT32; thử thẻ khác đạt chuẩn. Sao lưu trước khi format vì thao tác sẽ xóa dữ liệu. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
24. **SD nhận nhưng không có clip:** kiểm tra lịch ghi, vùng/thời gian, trạng thái ghi và sự kiện; tạo một sự kiện thử rồi tìm lại đúng mốc giờ. Không format thẻ khi chưa kiểm tra clip cần giữ. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
25. **Playback không tìm thấy đoạn mong muốn:** đồng bộ ngày giờ/NTP, chọn đúng camera và khoảng thời gian; đối chiếu có clip trên SD/NVR không trước khi kết luận mất dữ liệu. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
26. **Định dùng NVR hãng thứ ba:** FAQ khuyến nghị tránh NVR bên thứ ba để có tương thích tốt nhất. Trước triển khai, đối chiếu danh sách tương thích, firmware và giao thức thực sự hỗ trợ; nghiệm thu cả live, playback và event. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
27. **Tích hợp Synology/QNAP/Blue Iris/RTSP/ONVIF không nhận camera:** kiểm tra bật đúng dịch vụ/cổng/tài khoản trên camera và đúng model/firmware trong danh sách tương thích. Chỉ mở dịch vụ cần thiết, đặt mật khẩu mạnh và thử LAN trước. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
28. **FTP không có file:** xác nhận FTP đang bật, lịch/event kích hoạt, địa chỉ máy chủ, thư mục và quyền tài khoản; gửi một event thử và xem log đích. Không chia sẻ mật khẩu FTP trong nhóm. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]

## Cấu hình, firmware và bảo trì

29. **Không tải được trang cấu hình/detection:** thử app/client trên máy khác, mạng khác và stream khác; đối chiếu tương thích NVR. Chỉ sau khi lưu cấu hình mới cân nhắc nâng cấp firmware hoặc restore/reset. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
30. **Nâng cấp firmware hoặc hard reset:** trước hết đọc hardware version trên thiết bị/trang thông tin; chọn đúng nhánh firmware `IPC_523128M8MP` hoặc `IPC_560B158MP`. Ghi cấu hình và tài khoản, đảm bảo nguồn ổn định; không ngắt nguồn khi cập nhật. Reset chỉ là bước cuối vì có thể xóa cấu hình và cần thiết lập lại. Nghiệm thu bằng live view, ghi thử, thông báo và playback. [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]

## Độ phủ

- **Hoàn thiện:** 30 mục về nguồn/lắp đặt, hình ảnh, phát hiện, push, lưu trữ/tích hợp và firmware; nội dung có tài liệu hỗ trợ chính hãng, mức xác minh cao theo tài liệu đúng model và bài hỗ trợ được hãng áp dụng.
- **Còn thiếu:** quy trình service/phần cứng, mã lỗi có số cụ thể, tương thích với từng hardware revision NVR bên thứ ba, xác nhận cỡ thẻ tối đa vì FAQ và trang spec có khác biệt về mức dung lượng; không tự chốt con số trước khi tra đúng bản firmware/hardware.
- **Đã chuyển sang:** Reolink RLC-811A đã có trang chuyên model, độ phủ tương đối đầy đủ cho xử lý cấp người dùng. Lượt sau chuyển sang model máy tính còn mỏng, ví dụ ThinkPad X13 Detachable Gen 1 để đào sâu biến thể và mã đèn.

Liên quan: [[Lỗi cơ bản camera IP và hệ thống giám sát]], [[Nguồn hãng Reolink RLC-811A - hướng dẫn và sự cố]]
