---
type: wiki
status: active
tags: [wiki, lenovo, laptop, chẩn đoán]
created: 2026-12-25
updated: 2026-12-25
source: [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
---

# ThinkPad T14 Gen 5 - 30 mục lỗi và chẩn đoán

## Phạm vi

Áp dụng theo HMM Lenovo cho T14 Gen 5 Intel machine type 21ML/21MM và AMD 21MC/21MD. Cần đọc đúng mã máy trên tem hoặc BIOS. Manual là tài liệu service; khách chỉ nên làm bước ngoài máy, dùng chẩn đoán có sẵn hoặc theo hướng dẫn an toàn. Các bước tháo máy, reseat linh kiện, đo pin CMOS và thay FRU chuyển kỹ thuật viên. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]

## 30 mục đã đối chiếu

### 19 mã POST

1. **0177:** Dữ liệu SVP/checksum EEPROM sai, dừng POST; manual hướng tới thay system board, chuyển kỹ thuật viên. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
2. **0183:** CRC cài đặt bảo mật EFI sai; vào ThinkPad Setup để tự hiệu chỉnh, lưu bằng F10; nếu còn lỗi, kỹ thuật viên xử lý bo mạch. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
3. **0187:** Lỗi truy cập dữ liệu EEPROM EEAIA; manual chỉ định service system board. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
4. **0188:** Vùng thông tin RFID serialization không hợp lệ; service system board. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
5. **0189:** Checksum vùng cấu hình RFID EEPROM sai; service system board. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
6. **0190:** Pin xuống mức tới hạn; cắm sạc trước, nếu lặp lại cần kiểm tra pin. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
7. **0191:** Yêu cầu thay đổi bảo mật từ xa không hợp lệ; vào ThinkPad Setup, lưu bằng F10; nếu còn lỗi chuyển service. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
8. **0199:** Vượt số lần thử mật khẩu bảo mật; vào ThinkPad Setup để reset số lần thử và lưu F10; không thử đoán mật khẩu. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
9. **0270:** Lỗi đồng hồ thời gian thực; cần dịch vụ kiểm tra. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
10. **0271:** Kiểm tra ngày giờ; đặt lại trong ThinkPad Setup. Nếu lặp lại, service kiểm tra pin coin-cell. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
11. **1802:** Card mạng không được phép; tắt máy và tháo card được chỉ ra nếu là phụ kiện ngoài. Không tự mở máy để tháo card nội bộ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
12. **1820:** Có nhiều đầu đọc vân tay ngoài; tắt máy, chỉ để lại đầu đọc đã cấu hình xác thực. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
13. **2100:** Không nhận SSD chính; HMM nêu reseat SSD rồi thay SSD/bo mạch trong quy trình service. Sao lưu dữ liệu nếu máy còn truy cập được; không tự tháo ổ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
14. **2110:** Lỗi đọc SSD chính; ưu tiên giữ an toàn dữ liệu, ngừng thao tác ghi/format và chuyển kỹ thuật viên để kiểm tra ổ. HMM nêu reseat/thay SSD trong quy trình service. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
15. **2200:** Machine Type hoặc Serial Number không hợp lệ; cần dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
16. **2201:** UUID máy không hợp lệ; xử lý system board thuộc dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
17. **2202:** Product Name không hợp lệ; cần dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
18. **2203:** Cấu hình hệ thống không hợp lệ; cần dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
19. **2204:** Dữ liệu cấu hình hệ thống không hợp lệ; cần dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]

### 3 thông báo lỗi

20. **Thermal sensing error:** HMM hướng tới system board; khách nên ngừng tác vụ nặng, để máy thoáng và chuyển kỹ thuật, không tự mở máy. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
21. **Pin không được hệ thống hỗ trợ, không sạc:** đối chiếu đúng pin Lenovo/được ủy quyền dành cho máy; không tiếp tục dùng pin phồng, nóng bất thường hoặc hư vỏ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
22. **Pin không chính hãng/không được ủy quyền:** máy có thể khởi động nhưng không sạc; kiểm tra mã pin và chuyển đơn vị dịch vụ nếu chưa rõ tương thích. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]

### 8 quy trình và triệu chứng

23. **Vantage Hardware Scan:** chạy quét phần cứng và xem kết quả; nếu chưa tự khắc phục được, lưu log để cung cấp khi liên hệ hỗ trợ. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
24. **UEFI Diagnostics:** khi logo Lenovo xuất hiện, nhấn F10 nhiều lần; có thể kiểm tra Storage, Memory, Battery, CPU, Display, FAN, Keyboard, Mouse, PCI Express và Touch. Tùy cấu hình, danh sách có thể khác. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
25. **Không beep, đèn nguồn sáng, màn hình đen/không POST:** HMM bắt đầu bằng LCD Self Test và kiểm tra kết nối; reseat RAM/đổi bo mạch là việc service. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
26. **Memory retraining:** Esc, F1, F4 chớp lần lượt sau thay RAM, đổi cài đặt Total Memory Encryption hoặc cập nhật BIOS; chờ vài phút, không nhấn giữ nguồn để ngắt. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
27. **UEFI BIOS tự phục hồi:** các đèn Esc/F1/F4 cho biết tiến độ; chờ hoàn tất, không tắt máy hoặc ngắt nguồn giữa quá trình. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
28. **LCD Self Test:** cắm adapter, tắt máy bằng cách giữ nguồn khoảng 7 giây, sau đó nhấn đồng thời Fn + Ctrl trái + nguồn. Nếu năm màu hiển thị tuần tự thì LCD hoạt động; bài test tự thoát khoảng 20 giây. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
29. **Pin không sạc khi đang dùng:** dùng adapter đúng loại đi kèm; kiểm tra trạng thái pin trong Windows/Vantage. HMM hướng dẫn thử từ mức pin 50% trở xuống và để pin về nhiệt độ phòng nếu chưa sạc; tháo pin/đổi bo mạch là bước service. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
30. **Treo chập chờn:** lỗi đơn lẻ có thể do phần mềm hoặc yếu tố ngoài; HMM yêu cầu kỹ thuật chạy system-board diagnostic loop ít nhất 10 lượt, không thay FRU nếu không tái hiện lỗi. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]

## Mức xác minh và giới hạn

Đã đối chiếu tài liệu Lenovo cho model/family, chưa kiểm tra máy thực tế. Mã POST, bước service và tùy chọn phần cứng có thể khác theo machine type/cấu hình. Đặc biệt 2100/2110 liên quan đến SSD nên ưu tiên bảo toàn dữ liệu; không format hoặc cài lại hệ điều hành trước khi xác định dữ liệu đã sao lưu. [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]]
