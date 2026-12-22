---
type: wiki
status: active
tags: [wiki, nghien-cuu, thiet-bi-cong-nghe, hikvision, nvr, camera]
created: 2026-12-16
updated: 2026-12-16
source: [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
---

# Nghiên cứu thiết bị công nghệ - Hikvision NVR - 30 mục - 2026-12-16

Rà Wiki trước: đã có bốn nhánh DVR/NVR cơ bản (IP conflict, playback đứng, tiếng bíp, không có bản ghi sau khi bật motion) trong [[Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-06]], trang lỗi camera tổng quát và nguồn Hikvision/Reolink cũ. Không lặp lại bốn nhánh đó. Lượt này mở rộng theo manual NVR Hikvision V5.04.000 (UD39811B-A, 2025) và hai bài hỗ trợ hãng về mạng PoE riêng, bổ sung camera qua switch. Manual không gắn riêng model; menu và tính năng cần xác nhận model/firmware trước khi làm. Chưa thử phần cứng thực tế. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]

## Xem trực tiếp và luồng camera (8 mục)

1. **No Resource hoặc đen một số ô khi xem nhiều kênh:** manual nêu sub-stream sai độ phân giải/bitrate hoặc lỗi kết nối sub-stream. Giảm theo manual xuống dưới 720p và 2048 Kbps; xác nhận từng ô lên hình. Xác minh cao, model cần đối chiếu. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
2. **Cảnh báo mật khẩu camera yếu:** đổi sang mật khẩu mạnh, cập nhật credential lưu trong NVR/client; xác nhận cảnh báo hết và camera online. Manual khuyến nghị tối thiểu 8 ký tự, gồm ít nhất ba nhóm ký tự. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
3. **Stream type not supported:** khả năng codec camera không được NVR hỗ trợ. Đối chiếu đúng model, đổi sang codec chung được hỗ trợ rồi thử live và playback; không cập nhật firmware như bước đầu. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
4. **Cần xác nhận dùng H.265:** xem encoding type trên thanh live view cho từng kênh, rồi xác nhận bằng mẫu playback/export nếu cần. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
5. **Camera bên thứ ba không mở được qua RTSP:** chỉ dùng Custom Protocol khi camera có RTSP; lấy URL stream chính/phụ từ hãng camera, kiểm tra port/protocol. Không chia sẻ URL chứa credential; nghiệm thu bằng live ổn định. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
6. **Không biết RTSP path:** không đoán từ ví dụ trong manual; cần đúng model camera, URL hãng cung cấp, IP và port. Xác nhận live và ghi thử. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
7. **Camera cắm cổng PoE sau NVR không hiện trong SADP ở LAN chính:** có thể camera nằm trong mạng riêng của NVR. Dùng đúng interface/mạng theo model để dò, không reset hoặc đổi subnet hàng loạt. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
8. **Thiếu cổng PoE, thêm camera qua switch ngoài:** nối switch vào LAN NVR, đặt các camera và NVR cùng subnet, kích hoạt/cấu hình IP rồi Quick Add hoặc add thủ công; lập danh sách IP để tránh trùng. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]

## Mạng và tương thích (5 mục)

9. **NVR báo IP conflict:** tìm thiết bị trùng IP trước khi đổi; ghi lại IP/subnet/gateway và chọn địa chỉ duy nhất theo quy hoạch mạng. Nghiệm thu truy cập, camera và client. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
10. **Camera đổi IP lúc thêm:** manual Hikvision đời trước nêu camera và NVR khác subnet trên cùng switch có thể bị chuyển IP; dùng Custom Add theo manual đó. Hành vi phụ thuộc model/firmware, cần xác minh trước. [[Nguồn Hikvision Reolink - chẩn đoán camera]]
11. **Camera offline sau khi add:** kiểm tra IP, port, credential, subnet và đường mạng từ NVR. Chỉ sửa theo dữ liệu đã xác nhận; nghiệm thu online và live. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
12. **NVR không tới được IP camera:** kiểm tra cáp, VLAN/subnet, gateway và IP; dùng công cụ Network Detection nếu model có. Thử từ đúng mạng camera và ghi cấu hình trước khi đổi. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
13. **Remote live/playback đòi mã khóa sau khi bật stream encryption:** nhập đúng encryption key đã cấu hình và bảo quản khóa ở nơi an toàn; manual lưu ý khóa này đồng bộ với mã xác minh Hik-Connect. Nghiệm thu bằng live, playback và file tải xuống trên thiết bị được phép. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]

## PTZ và âm thanh (4 mục)

14. **PTZ Coaxitron không phản hồi:** chỉ áp dụng khi tín hiệu HDTVI và camera hỗ trợ; kiểm tra protocol, baud rate, địa chỉ. Bộ chuyển đổi quang có thể ảnh hưởng; việc tháo thử tuyến do kỹ thuật viên. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
15. **PTZ RS-485 không phản hồi:** kiểm tra dây, protocol, địa chỉ và thông số đầu-cuối; manual nêu Pelco làm ví dụ. Không đấu dây khi đang cấp nguồn; nghiệm thu từng chiều điều khiển. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
16. **PTZ đi sai chiều hoặc preset không gọi:** xác định kiểu điều khiển, protocol, địa chỉ và baud rate trước khi sửa; thử lệnh có kiểm soát. Manual nêu các thông số giao thức nhưng không chỉ ra một mã lỗi preset cụ thể, nên cần xác minh model. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
17. **Âm thanh ghi/xem kém:** kiểm tra thiết bị thu, nhiễu đường truyền và tham số audio; thử đoạn ghi ngắn trong điều kiện tương tự. Không tự đấu dây điện. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]

## Ghi hình và phát lại (8 mục)

18. **Timeline có khoảng trống:** nếu kênh đặt ghi Event, không có sự kiện thì khoảng trống có thể đúng thiết kế. Kiểm tra kiểu lịch và playback một thời điểm đã biết. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
19. **Khoảng trống bất thường:** xem log đúng khoảng giờ để tìm HDD error, record exception, thiết bị hoặc camera offline; đối chiếu thời điểm trước khi kết luận. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
20. **Không tìm thấy clip:** xác nhận giờ hệ thống, thời gian, kênh, điều kiện tìm kiếm và trạng thái HDD đọc/ghi. Không khởi tạo ổ khi chưa xác nhận dữ liệu cần giữ. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
21. **Playback lệch giờ sự kiện:** so sánh giờ NVR, camera và máy khách; kiểm tra múi giờ, NTP và DST. Xác nhận bằng sự kiện mới sau đồng bộ. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
22. **Lịch ghi liên tục không chạy:** xác nhận đúng kênh, enable, kiểu lịch, các khung giờ và lưu cấu hình; nghiệm thu bằng playback sau thời điểm đó. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
23. **Ngày nghỉ không ghi như thường:** kiểm tra Holiday enable, mode, ngày bắt đầu/kết thúc và lịch ghi ngày nghỉ; không chỉ nhìn lịch tuần. Tính năng tùy model. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
24. **Playback kém nét nhưng live rõ:** kiểm tra thông số ghi, độ phân giải và bitrate; chỉ tăng sau khi kiểm tra dung lượng lưu, băng thông và khả năng camera/NVR. Thay đổi chỉ tác động bản ghi mới. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
25. **Cần khoanh vùng lỗi ghi/phát lại theo hệ thống:** xem Running Info để đối chiếu thông tin recording, HDD, network, stream và chẩn đoán đồng bộ giờ; dùng cùng thời điểm/kênh để so sánh thay vì reset ngay. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]

## Sự kiện, lưu trữ và bảo mật (5 mục)

26. **Motion không kích hoạt:** kiểm tra đúng kênh, vùng, enable, arming schedule, linkage và target human/vehicle nếu dùng AI. Thử có kiểm soát rồi xem event log. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
27. **Motion báo dư hoặc bỏ sót:** xác nhận vùng và nguồn phân tích trước, sau đó chỉnh sensitivity từng bước; cao hơn thì dễ kích hoạt hơn theo manual. Thử cùng bối cảnh, không áp một mức chung mọi nơi. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
28. **Cần cảnh báo mất tín hiệu video:** bật Video Loss đúng kênh, lịch và linkage; thử chỉ khi được phép, xác nhận event/log đúng kênh. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
29. **Cần phát hiện camera bị che:** bật Video Tampering đúng kênh, vùng, sensitivity, lịch và linkage; kiểm thử có kiểm soát. Cảnh báo không tự chứng minh có xâm nhập. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]
30. **HDD/RAID exception hoặc cấu hình báo động:** kiểm tra trạng thái HDD/array và log, cấu hình event hint/buzzer/email nếu model hỗ trợ. Không initialize/format, tạo RAID, rút hoặc thay ổ trước khi xác nhận backup và đúng model. [[Nguồn hãng Hikvision NVR - User Manual V5.04.000]]

## Kết quả rà độ phủ

- Hoàn thiện 30 mục theo manual và hỗ trợ chính hãng; chưa thử thiết bị thực tế.
- Còn thiếu: mã lỗi/service theo model; firmware theo serial/khu vực; phân biệt DVR analog và NVR; nghiệm thu theo từng model/topology.
- Nhóm/model chuyển sang: Hikvision Network Video Recorder trong phạm vi User Manual V5.04.000. Chưa đánh dấu đủ độ phủ cho model NVR riêng lẻ nào.
- Loại trừ bốn nhánh đã có trong nghiên cứu 2026-12-06. Liên quan: [[Lỗi cơ bản camera IP và hệ thống giám sát]].

Links to: Nguồn hãng Hikvision NVR - User Manual V5.04.000, Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-06, Lỗi cơ bản camera IP và hệ thống giám sát
