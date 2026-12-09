---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, laptop, lenovo, nghien-cuu]
created: 2026-12-09
updated: 2026-12-09
source: [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]
---

# Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-09

Rà Wiki và các lượt nghiên cứu 2026-12-06 đến 2026-12-08. Không có trang hiện hữu cho ThinkPad T14 Gen 4/P14s Gen 4; chọn cặp model mới theo machine type trong manual Lenovo. Các mục dưới đây là nội dung tài liệu hãng, không phải kiểm tra máy thực tế. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

## 19 mã POST

1. **0177:** checksum dữ liệu mật khẩu SVP sai; chuyển dịch vụ.
2. **0183:** CRC thiết lập bảo mật EFI sai; vào ThinkPad Setup, lưu F10; nếu còn thì dịch vụ.
3. **0187:** lỗi truy cập EEPROM; dịch vụ.
4. **0188:** vùng RFID serialization không hợp lệ; dịch vụ.
5. **0189:** checksum vùng cấu hình RFID sai; dịch vụ.
6. **0190:** pin yếu nghiêm trọng; sạc pin và kiểm tra nếu mã lặp.
7. **0191:** yêu cầu thay đổi từ xa bảo mật không hợp lệ; lưu cấu hình Setup bằng F10.
8. **0199:** vượt số lần thử mật khẩu; reset bộ đếm trong Setup, không thử mật khẩu liên tục.
9. **0270:** lỗi RTC; dịch vụ.
10. **0271:** đặt lại ngày giờ trong Setup; nếu lặp, dịch vụ kiểm tra pin coin-cell.
11. **1802:** card mạng không được phép; tắt máy, kiểm tra/tháo card bên trong do dịch vụ.
12. **1820:** có nhiều đầu đọc vân tay ngoài; chỉ giữ đầu đọc đã cấu hình.
13. **2100:** không phát hiện SSD/HDD chính; sao lưu nếu có thể, tháo lắp M.2 thuộc dịch vụ.
14. **2110:** lỗi đọc SSD/HDD chính; bảo toàn dữ liệu và chuyển kiểm tra dịch vụ.
15. **2200:** machine type/serial không hợp lệ; dịch vụ.
16. **2201:** UUID không hợp lệ; dịch vụ.
17. **2202:** tên sản phẩm không hợp lệ; dịch vụ.
18. **2203:** cấu hình hệ thống không hợp lệ; dịch vụ.
19. **2204:** dữ liệu cấu hình hệ thống không hợp lệ; dịch vụ. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

## 11 triệu chứng và quy trình

20. Cảm biến nhiệt báo lỗi: ghi nguyên văn, ngừng thử lặp nếu máy quá nóng; chuyển dịch vụ.
21. Pin không được hỗ trợ và không sạc: xác nhận đúng pin theo machine type.
22. Pin không chính hãng/được ủy quyền: máy có thể boot nhưng không sạc; chỉ dùng pin tương thích được Lenovo chỉ định.
23. Màn hình đen kèm beep: Lenovo SmartBeep giải mã bằng app; đặt điện thoại cạnh máy và nhấn Fn phát lại âm.
24. Không beep, đèn nguồn sáng, màn hình trống và không POST: bắt đầu bằng LCD Self Test; mở máy/cắm lại linh kiện thuộc dịch vụ.
25. Màn hình trống khi POST: dùng LCD Self Test; không tự tháo RAM.
26. Esc, F1, F4 chớp tuần tự: có thể là memory retraining sau thay RAM, đổi cài đặt mã hóa hoặc BIOS; chờ, không ngắt nguồn.
27. Esc rồi Esc+F1 rồi Esc+F1+F4 cùng chớp: BIOS có thể đang tự phục hồi; chờ và không ngắt nguồn.
28. LCD đen: cắm AC, tắt bằng giữ nguồn khoảng 7 giây, nhấn Fn+Ctrl trái+nguồn; năm màu tuần tự cho thấy LCD Self Test chạy.
29. UEFI diagnostics: nhấn F10 lúc logo; chọn test có sẵn cho storage, memory, battery, CPU, display, fan, keyboard, mouse, PCIe hoặc touch.
30. Treo chập chờn: kỹ thuật loop test system board ít nhất 10 lần; nếu không có lỗi thì không thay FRU. [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]]

## Phạm vi và mục còn thiếu

- Xác minh cao đối với ý nghĩa mã và các trình tự hãng ghi; chưa xác minh máy vật lý hoặc cấu hình cụ thể.
- Phạm vi đúng machine type: T14 Gen 4 21HD/21HE/21K3/21K4; P14s Gen 4 21HF/21HG/21K5/21K6. Cấu hình Intel/AMD và FRU thay đổi theo máy.
- Các mục mở máy, thay linh kiện và thay bo mạch dành cho đơn vị dịch vụ; cần machine type, cấu hình và kết quả diagnostics trước khi tư vấn một ca thực tế.
- Trang model: [[ThinkPad T14 Gen 4 P14s Gen 4 - mã lỗi và chẩn đoán]]. Nguồn hãng: [[Nguồn Lenovo ThinkPad T14 Gen 4 P14s Gen 4 - lỗi và chẩn đoán]].
