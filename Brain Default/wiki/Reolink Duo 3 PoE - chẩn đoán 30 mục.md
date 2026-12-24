---
type: wiki
status: active
tags: [wiki, camera, reolink]
created: 2026-12-24
updated: 2026-12-24
source: [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
---

# Reolink Duo 3 PoE - chẩn đoán 30 mục

Phạm vi: Reolink Duo 3 PoE. Đây là hướng dẫn theo tài liệu hãng, chưa thử trên thiết bị thực tế. Trước khi thao tác, ghi hardware version, firmware, phiên bản App/Client và cách nối mạng. Tài liệu hỗ trợ model tách rõ mục firmware, reset, mạng, ghi hình, phát hiện và tích hợp; thông số model ghi PoE IEEE 802.3af active 48V, DC 12V/2A, microSD tối đa 512GB, ống kính kép 180° và 16MP. Không dùng thông số/firmware của Duo khác thay cho model này. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]

## Nguồn, lắp đặt và khởi tạo

1. **Không lên nguồn PoE:** thử cáp tốt và cổng PoE khác; kiểm tra thiết bị cấp nguồn hỗ trợ PoE active đúng thông số. Không dùng injector passive. Xác nhận có link và camera xuất hiện trong App/Client. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
2. **Dùng adapter DC:** chỉ dùng nguồn đúng nhãn DC 12V/2A; adapter chỉ cấp điện, Ethernet vẫn cần cho mạng. Kiểm tra camera khởi động rồi mới chẩn đoán kết nối. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
3. **Không thấy camera khi cài lần đầu:** xác nhận nguồn, link Ethernet và điện thoại cùng mạng phù hợp; thử dò bằng App/Client. Ghi kết quả ở từng thiết bị. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
4. **Không có link Ethernet:** thay cáp Cat5 trở lên đã biết tốt, kiểm tra đầu RJ45 và thử cổng khác. Nếu link vẫn mất, ghi lại sơ đồ kết nối trước khi kết luận camera lỗi. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
5. **Lắp tường/trần chưa chắc:** dùng đế và vít phù hợp bề mặt, cố định camera rồi mới chỉnh hướng; tránh để dây/đầu nối chịu lực. Kiểm tra hình sau khi siết. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
6. **Hình bị lệch sau lắp:** nới khớp chỉnh, căn cảnh quan sát rồi siết cố định; kiểm tra lại mép ảnh kép và vùng cần nhìn. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]

## Hình ảnh, đèn và âm thanh

7. **Ảnh mờ hoặc nhòe:** lau nhẹ bề mặt hai ống kính bằng khăn mềm sạch, kiểm tra vật cản/màng bảo vệ và thử xem lại ban ngày. Không tháo cụm quang học. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
8. **Ảnh quá tối ban đêm:** kiểm tra chế độ ngày/đêm, vật cản trước camera và phản xạ gần ống kính; so sánh IR với spotlight nếu cấu hình cho phép. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
9. **Không tự chuyển ngày/đêm:** kiểm tra lịch/chế độ chuyển tự động và khởi động lại từ App nếu giao diện có; ghi firmware trước khi cập nhật. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
10. **Spotlight không sáng:** kiểm tra tùy chọn đèn, lịch và điều kiện kích hoạt; xem trạng thái nguồn, không tháo mở camera để thử. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
11. **Ảnh màu ban đêm không đạt:** xác nhận spotlight được bật và cảnh đủ sáng; phản chiếu gần ống kính có thể làm ảnh lóa. So sánh bản ghi với live view. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
12. **Góc nhìn không như mong muốn:** model dùng ống kính kép, góc ngang danh định 180°; chỉnh vị trí lắp và kiểm tra đường ghép/biên cảnh. Không suy góc dọc từ thông số ngang. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
13. **Không nghe âm thanh:** kiểm tra bật âm thanh trong luồng và âm lượng thiết bị xem; thử live view ở mạng nội bộ. Không kết luận microphone hỏng chỉ từ một ứng dụng. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
14. **Đàm thoại hai chiều không hoạt động:** kiểm tra quyền microphone của App/Client, loa và microphone thiết bị đầu cuối, rồi thử trên mạng nội bộ. Ghi rõ chiều nào bị lỗi. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]

## Phát hiện và ghi hình

15. **Bỏ sót chuyển động:** kiểm tra vùng phát hiện, độ nhạy, kích thước đối tượng và lịch ghi/thông báo; thử đi qua vùng quan sát để kiểm nghiệm. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
16. **Báo động giả:** loại vùng cây rung/đường xe khỏi vùng phát hiện nếu phù hợp, điều chỉnh độ nhạy từng bước và kiểm tra lại cùng cảnh. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
17. **Không có thông báo điện thoại:** kiểm tra lịch thông báo trong camera, quyền notification của hệ điều hành và kết nối App; đối chiếu xem sự kiện có được ghi lại không. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
18. **Không ghi lên microSD:** kiểm tra thẻ được nhận, trạng thái/định dạng trong giao diện và lịch ghi; sao lưu dữ liệu cần giữ trước khi định dạng. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
19. **Không phát lại được:** xác nhận khoảng thời gian, lịch ghi và bộ lọc sự kiện; thử xem từ App/Client khác để tách lỗi thiết bị khỏi lỗi ứng dụng. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
20. **Không tải được đoạn ghi:** thử đoạn ngắn và kiểm tra dung lượng/ quyền lưu của thiết bị xem; giữ camera hoạt động trong khi tải. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
21. **Thẻ SD đầy:** kiểm tra chính sách ghi vòng lặp và dung lượng dùng được. Trước thao tác xóa/định dạng, xác nhận đã sao lưu đoạn cần giữ. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
22. **Time lapse thiếu đoạn:** kiểm tra lịch, thời lượng, dung lượng lưu và giờ hệ thống; đối chiếu một khoảng có sự kiện với file xuất. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]

## Mạng, tích hợp và bảo trì

23. **Xem LAN được nhưng xem từ xa lỗi:** tách thử trong LAN và mạng ngoài; kiểm tra UID/thiết lập kết nối từ xa cùng tình trạng internet. Tránh mở cổng tùy tiện. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
24. **Camera chập chờn:** thử cáp và cổng switch/NVR khác, sau đó thử cấu hình mạng đơn giản; ghi thời điểm và kết quả trước khi đổi cấu hình router. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
25. **Không thêm được vào NVR:** kiểm tra tương thích model/firmware NVR, kênh còn trống, IP duy nhất và thông tin đăng nhập; thử cáp/cổng khác. Một số camera Duo có thể chiếm hai kênh, cần kiểm tra bảng tương thích đúng NVR. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
26. **Phần mềm bên thứ ba không kết nối:** kiểm tra bật các cổng cần dùng trong cài đặt mạng nâng cao và xác nhận phần mềm hỗ trợ giao thức/cấu hình của camera; chỉ bật dịch vụ cần thiết. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
27. **Không xem được bằng RTSP/ONVIF:** xác nhận cổng dịch vụ đã bật, IP và thông tin đăng nhập; đối chiếu tài liệu ứng dụng bên thứ ba. Không chia sẻ mật khẩu qua nhóm công khai. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
28. **Không kết nối NAS/Blue Iris:** xác minh tương thích phần mềm và cấu hình luồng/port theo hướng dẫn hãng; thử trước trên một máy khách trong LAN. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
29. **Nâng cấp firmware:** đọc model, hardware version và phiên bản hiện tại; chỉ lấy firmware dành đúng biến thể, đảm bảo nguồn/mạng ổn định và không ngắt điện giữa chừng. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]
30. **Reset khi lỗi chưa rõ:** ưu tiên kiểm tra nguồn, cáp, App/Client và phiên bản trước. Reset cứng sẽ khôi phục mặc định và cần cài lại; chỉ thực hiện khi chủ thiết bị chấp nhận mất cấu hình. [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]]

## Mức xác minh và phần còn thiếu

Các mục trên được chắt lọc từ trang hỗ trợ và thông số chính thức của Duo 3 PoE, chưa thử nghiệm thiết bị thực tế. Cần xác minh theo hardware version/firmware của máy cụ thể trước nâng cấp, tích hợp NVR hoặc thay đổi cấu hình mạng. Tài liệu đã mở chưa cung cấp mã service phần cứng riêng và ma trận tương thích đầy đủ theo từng NVR; không khẳng định các điểm này.
