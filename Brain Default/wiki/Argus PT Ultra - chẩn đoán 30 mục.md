---
type: wiki
status: active
tags: [wiki, camera, reolink]
created: 2026-12-30
updated: 2026-12-30
source: [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
---

# Argus PT Ultra - chẩn đoán 30 mục

Phạm vi là Reolink Argus PT Ultra. Hướng dẫn theo tài liệu hãng, chưa thử trên thiết bị thực tế. Trước khi làm cần đọc model, hardware version, firmware và phiên bản App/Client trong System Information. Tài liệu chính thức đúng model chia các nhóm nguồn/sạc, khởi tạo, live view, phát hiện, lưu trữ, mạng, tích hợp và firmware. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]

## Nguồn, pin và lắp đặt

1. **Camera không bật:** kiểm tra công tắc/nút nguồn theo thiết kế đúng hardware version, nạp pin bằng phương thức được hãng hỗ trợ rồi quan sát đèn/trạng thái. Không tháo pin tích hợp. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
2. **Pin tụt nhanh:** xem tần suất sự kiện, thời lượng live view, tín hiệu Wi-Fi, nhiệt độ và trạng thái sạc; so sánh qua cùng khoảng thời gian. Hãng không đảm bảo một thời lượng cố định cho mọi môi trường. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
3. **Không nhận sạc USB-C:** thử cáp/adapter phù hợp, kiểm tra cổng khô sạch và trạng thái LED; không ép đầu cắm hoặc chọc vật kim loại vào cổng. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
4. **Tấm pin mặt trời không nạp:** kiểm tra kết nối, hướng và che bóng; xác nhận biểu tượng/trạng thái charging trong ứng dụng. Sản lượng phụ thuộc nắng và điều kiện lắp, chưa kết luận pin lỗi chỉ từ một ngày ít nắng. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
5. **Khởi động lần đầu không xong:** sạc đủ để cài, bật camera đúng cách và làm theo quy trình Initial Setup trong hub model; ghi chính xác câu thoại/âm báo nếu dừng. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
6. **QR Wi-Fi không quét:** tăng sáng màn hình, làm sạch ống kính và điều chỉnh khoảng cách/góc theo hướng dẫn trong App; nếu thất bại, dùng nhánh troubleshooting Initial Setup thay vì reset liên tục. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
7. **Không kết nối được router:** kiểm tra mật khẩu, băng tần được hỗ trợ, cường độ sóng tại vị trí camera và yêu cầu Wi-Fi trong hub; thử cài gần router để phân biệt vấn đề sóng với camera. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
8. **Camera bị rớt Wi-Fi:** kiểm tra RSSI/vị trí, nhiễu và router; ghi thời điểm rớt. Đổi một yếu tố mỗi lần để xác định yếu tố tác động. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
9. **Lắp ngoài trời:** chọn vị trí trong giới hạn nhiệt độ hãng, cố định giá đỡ và đóng kín nắp cao su/cổng; không để cổng USB-C hở trước mưa. Xem lại hình và kết nối sau lắp. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]

## Hình ảnh, PTZ và âm thanh

10. **Live view không mở:** kiểm tra camera online, pin, kết nối LAN/WAN của điện thoại và thử chất lượng luồng thấp hơn nếu App hỗ trợ; đối chiếu từ thiết bị xem khác. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
11. **Hình mờ:** lau mặt kính ngoài bằng khăn mềm, kiểm tra hơi nước/vật cản và thử lại ở ánh sáng tốt; không tháo cụm ống kính. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
12. **PTZ không quay:** kiểm tra live view và lệnh điều khiển trong App, thử pan/tilt riêng rồi khởi động lại từ ứng dụng; ghi hướng nào không chạy. Không xoay cưỡng bức bằng tay. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
13. **Góc đặt lại sau khi điều khiển:** chọn Guard Position phù hợp và thử gọi lại vị trí; hub nêu hỗ trợ một guard position và tối đa 32 preset. Số vị trí của từng firmware cần kiểm tra trong giao diện thực. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
14. **Không thấy preset/patrol:** kiểm tra menu của model và App/firmware hiện hành; khả năng PTZ nêu trong thông số không đồng nghĩa mọi chức năng tuần tra đều có trên biến thể. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
15. **Ảnh ban đêm tối:** kiểm tra chế độ đèn, vật cản và khoảng cách mục tiêu; so sánh ảnh live với bản ghi. Hãng công bố tầm chiếu IR tối đa khoảng 10m trong điều kiện nêu. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
16. **Spotlight không bật:** xem lịch/thiết lập spotlight và điều kiện kích hoạt chuyển động; thử bật thủ công trong App nếu có. Kiểm tra pin trước khi tăng thời lượng đèn. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
17. **Đàm thoại hai chiều lỗi:** kiểm tra quyền microphone của điện thoại, âm lượng loa và biểu tượng mic/speaker trong App; thử từng chiều và ghi chiều lỗi. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
18. **Âm báo tùy chỉnh không phát:** xem thiết lập Audio Alarm, trạng thái loa và điều kiện kích hoạt; thử phát trong tình huống an toàn, không thử lúc có thể làm phiền người xung quanh. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]

## Phát hiện và ghi hình

19. **Bỏ sót chuyển động:** kiểm tra vùng/độ nhạy, khoảng cách PIR và vật cản; thực hiện lượt đi thử qua vùng. PIR góc ngang công bố 120°, tầm chỉnh tối đa 10m nhưng hiệu quả phụ thuộc cảnh. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
20. **Báo động giả:** điều chỉnh vùng và độ nhạy từng bước, lưu thử nghiệm trước/sau; kiểm tra cây, côn trùng, ánh sáng và nguồn nhiệt trong cảnh. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
21. **Không nhận diện người/xe/thú:** xác nhận loại smart detection xuất hiện trong giao diện đúng firmware, khu vực và tài khoản; thử cảnh có mục tiêu rõ, không suy rộng từ PIR cơ bản. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
22. **Thông báo điện thoại không tới:** kiểm tra lịch push trong camera, quyền thông báo của hệ điều hành, trạng thái nền của App và sự kiện trong danh sách; nếu sự kiện có mà push thiếu, tập trung kiểm tra điện thoại. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
23. **Email cảnh báo không gửi:** rà địa chỉ nhận, thiết lập email và kết nối mạng; kiểm tra thư rác và thử sự kiện mới để phân biệt lỗi gửi với lỗi phát hiện. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
24. **Không thấy bản ghi SD:** kiểm tra thẻ được nhận, lịch ghi chuyển động và mốc giờ; dung lượng tối đa đang mâu thuẫn giữa trang Support Hub (128GB) và product FAQ (512GB), cần kiểm tra đúng hardware version trước khi chọn thẻ. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
25. **Không phát lại/tải đoạn video:** xác nhận camera ghi sự kiện ở khoảng thời gian đó, bộ lọc ngày giờ và quyền lưu trên điện thoại; thử một clip ngắn rồi kiểm tra file tải về. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
26. **Cần xóa hoặc định dạng thẻ:** trước tiên xuất/sao lưu đoạn cần giữ; chỉ format từ giao diện camera nếu chấp nhận mất nội dung, sau đó tạo sự kiện thử và xác nhận playback. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]

## Kết nối và bảo trì

27. **FTP không có trong menu:** kiểm tra hardware version và bảng FTP tương thích của Reolink; model cùng tên có bản hỗ trợ và không hỗ trợ. Không bật dịch vụ hay mở cổng ngoài nếu chưa cần. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
28. **Không thêm được vào NVR/Home Hub:** tra model camera, hardware version, firmware camera và phiên bản NVR/Hub trong danh sách tương thích mới nhất; không suy ra từ việc thấy camera online trên App. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
29. **Firmware update lỗi:** ghi hardware version và firmware hiện tại, chỉ chọn gói đúng biến thể trong hub chính hãng; đảm bảo pin đủ và mạng ổn định, không ngắt nguồn giữa cập nhật. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]
30. **Reset để xử lý lỗi:** trước khi reset thử nguồn, Wi-Fi, App và reboot. Nếu cần reset, xác định máy dùng lỗ reset hay nút nguồn/reset theo hardware version; báo trước vì cấu hình sẽ về mặc định rồi cài lại từ đầu. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]]

## Xác minh và phần còn thiếu

Đủ 30 mục theo nhóm chức năng/hướng dẫn xử lý của hub hãng và các bảng tương thích. Mức xác minh: tài liệu hãng đúng tên model, chưa thử máy thực tế. Còn chưa xác minh hardware version/firmware của thiết bị cụ thể; dung lượng SD tối đa mâu thuẫn 128GB/512GB; danh sách tương thích NVR và FTP thay đổi theo revision. Không có mã service riêng hoặc bằng chứng kết quả thử nghiệm trên máy. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]] [[Lỗi cơ bản camera IP và hệ thống giám sát]]

Links to: Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số, Nghiên cứu thiết bị công nghệ - Reolink Argus PT Ultra - 30 mục - 2026-12-30
