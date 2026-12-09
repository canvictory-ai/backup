---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, laptop, lenovo, thinkpad, chandoan]
created: 2026-12-09
updated: 2026-12-09
source: [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
---

# ThinkPad T14 Gen 4 P14s Gen 4 - mã lỗi và chẩn đoán

## Phạm vi model

Tài liệu áp dụng cho ThinkPad T14 Gen 4 machine type 21HD, 21HE, 21K3, 21K4 và ThinkPad P14s Gen 4 machine type 21HF, 21HG, 21K5, 21K6. Có cấu hình Intel/AMD. Xác nhận tên đầy đủ và machine type trên nhãn hoặc BIOS trước khi dùng; mã và linh kiện có thể khác giữa cấu hình. Manual là tài liệu dịch vụ, nhiều bước sửa chữa chỉ dành cho kỹ thuật viên được đào tạo. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

## 19 mã POST và hành động hãng nêu

- **0177:** dữ liệu SVP/checksum mật khẩu supervisor sai. Manual nêu thay system board, chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0183:** CRC thiết lập bảo mật EFI sai. Vào ThinkPad Setup để tự sửa thiết lập, lưu bằng F10; nếu không hết thì dịch vụ kiểm tra system board. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0187:** lỗi truy cập EEPROM. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0188:** vùng RFID serialization không hợp lệ. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0189:** checksum vùng cấu hình RFID sai. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0190:** pin yếu nghiêm trọng. Sạc pin; nếu lỗi còn lặp, cần kiểm tra pin đúng model. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0191:** yêu cầu thay đổi từ xa bảo mật không hợp lệ. Manual nêu vào Setup và lưu thiết lập bằng F10; nếu vẫn lỗi, chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0199:** vượt số lần thử mật khẩu bảo mật. Vào ThinkPad Setup để xóa bộ đếm và lưu bằng F10; không tự suy đoán hoặc thử mật khẩu liên tục. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0270:** lỗi đồng hồ thời gian thực (RTC). Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **0271:** kiểm tra ngày giờ. Đặt lại ngày giờ trong ThinkPad Setup; nếu lặp, thay pin coin-cell và đặt lại là thao tác dành cho kỹ thuật viên. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **1802:** card mạng không được phép. Tắt máy; việc tháo card bên trong và kiểm tra tiếp thuộc dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **1820:** gắn nhiều hơn một đầu đọc vân tay ngoài. Tắt máy và chỉ để đầu đọc đã cấu hình cho xác thực chính. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2100:** không phát hiện SSD/HDD chính. Sao lưu nếu còn truy cập được; tháo lắp lại M.2 hoặc thay ổ là bước dịch vụ, không tự mở máy theo bảng bảo trì. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2110:** lỗi đọc SSD/HDD chính. Ưu tiên sao lưu dữ liệu còn truy cập được; kiểm tra lại theo quy trình dịch vụ, mã không tự kết luận ổ là nguyên nhân duy nhất. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2200:** machine type và serial không hợp lệ. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2201:** UUID máy không hợp lệ. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2202:** tên sản phẩm không hợp lệ. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2203:** cấu hình hệ thống không hợp lệ. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
- **2204:** dữ liệu cấu hình hệ thống không hợp lệ. Chuyển dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

Các mã trên là theo manual hai dòng model, không phải chẩn đoán trực tiếp máy khách. Khi nhiều mã hiện cùng lúc, xử lý mã đầu tiên trước vì lỗi gốc có thể tạo thêm mã giả. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

## Mục nghiên cứu 20-30: triệu chứng và chẩn đoán an toàn

20. **Thông báo lỗi cảm biến nhiệt.** Manual quy định kiểm tra dịch vụ/system board; khách ghi nguyên văn thông báo và ngừng các lần khởi động lặp nếu máy quá nóng hoặc có mùi bất thường. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
21. **Máy báo pin không được hỗ trợ và không sạc.** Dùng đúng pin Lenovo được chỉ định cho cấu hình; tránh pin phồng/nóng, việc thay pin cần kiểm tra tương thích theo machine type. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
22. **Máy báo pin không chính hãng/không được ủy quyền.** Máy có thể tiếp tục khởi động nhưng không sạc; ưu tiên pin đúng mã tương thích, không coi khả năng khởi động là xác nhận pin an toàn. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
23. **Màn hình đen kèm tiếng beep.** Dùng Lenovo SmartBeep theo đúng hướng dẫn, đặt điện thoại gần máy và nhấn Fn để phát lại beep; ghi lại mã ứng dụng. Không suy mã từ số tiếng bíp nghe thoáng qua. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
24. **Không beep, đèn nguồn sáng, màn hình trống và không POST.** Manual bắt đầu bằng LCD Self Test; bước mở máy/cắm lại connector hoặc RAM là công việc dịch vụ. Ghi lại kết quả test để chuyển kỹ thuật. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
25. **Màn hình trống trong POST nhưng máy đang bật.** Thực hiện LCD Self Test; các bước tháo lắp RAM hoặc thay bo mạch không dành cho người dùng phổ thông. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
26. **Esc, F1, F4 chớp tuần tự sau thay RAM, đổi thiết lập mã hóa bộ nhớ hoặc cập nhật BIOS.** Đây có thể là memory retraining. Chờ vài phút tới logo; không nhấn nguồn để ngắt quá trình. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
27. **Esc chớp, tiếp đến Esc+F1, rồi Esc+F1+F4 cùng chớp khi màn hình đen.** BIOS có thể đang tự phục hồi; chờ quá trình hoàn tất và không ngắt nguồn. Nếu không về logo, ghi thời gian/mẫu đèn và chuyển hỗ trợ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
28. **LCD đen cần phân biệt panel với đường hiển thị.** Cắm nguồn AC, tắt bằng giữ nút nguồn khoảng 7 giây, sau đó nhấn Fn + Ctrl trái + nguồn để chạy LCD Self Test. Năm màu hiện tuần tự cho thấy panel chạy test; đây không xác nhận toàn bộ đường hiển thị của máy. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
29. **Kiểm tra UEFI trước khi vào Windows.** Khi logo hiện, nhấn F10 nhiều lần và chạy test theo danh sách có trên model, như storage, memory, battery, CPU, display, fan, keyboard, mouse, PCIe hoặc touch. Ghi mã/kết quả; danh sách có thể khác cấu hình. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
30. **Máy treo chập chờn.** Manual cảnh báo nguyên nhân có thể là phần mềm hoặc tác động môi trường, không nhất thiết lỗi phần cứng. Quy trình kỹ thuật chạy kiểm tra system board dạng loop ít nhất 10 lần; nếu không phát hiện lỗi thì không thay FRU. Người dùng ghi điều kiện tái hiện và gửi log, không tự tháo máy. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

## Còn thiếu và giới hạn

- Chưa biết machine type, cấu hình Intel/AMD, BIOS/UEFI hay trạng thái thực tế của bất kỳ máy khách nào; cần đối chiếu trước khi hướng dẫn cụ thể.
- Chưa xác minh phần cứng. Các bước thay RAM/SSD, mở máy, thay pin coin-cell, tháo card hoặc thay system board là phần việc dịch vụ.
- Báo cáo 30 mục: [[Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-09]].
