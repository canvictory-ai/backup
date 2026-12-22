---
type: wiki
status: active
tags: [wiki, laptop, lenovo, chẩn-đoán]
created: 2026-12-19
updated: 2026-12-19
source: [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]], [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
---

# ThinkPad X13 Detachable Gen 1 - 30 mã lỗi và chẩn đoán

Phạm vi là ThinkPad X13 Detachable Gen 1 theo Hardware Maintenance Manual Lenovo, bản đầu tháng 06/2026, cập nhật 23/09/2026. Không áp dụng danh sách này cho ThinkPad X13 Gen 1 dạng laptop thông thường. Các mã dưới đây là chỉ dấu khoanh vùng; thay linh kiện là quy trình dịch vụ, không phải kết luận hỏng chắc chắn nếu chưa chạy chẩn đoán. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]

## 19 mã POST mới

1. **0177, dữ liệu supervisor password trong EEPROM sai checksum.** Manual chỉ định thay system board; khách nên chụp nguyên văn mã và liên hệ dịch vụ, không tìm cách xóa mật khẩu hoặc ghi lại EEPROM. **Xác minh cao theo HMM, chưa kiểm tra máy thực tế.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
2. **0183, checksum cài đặt bảo mật EFI sai.** Vào ThinkPad Setup để hệ thống tự sửa, lưu bằng F10 rồi kiểm tra khởi động lại; nếu lỗi còn, HMM chỉ định dịch vụ thay system board. Không đổi thiết lập bảo mật khác khi chưa biết ảnh hưởng. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
3. **0187, không truy cập được dữ liệu EAIA trong EEPROM.** Đây là hướng lỗi lưu trữ thông tin hệ thống; HMM chỉ định thay system board bởi dịch vụ. Ghi lại mã và serial, không tự can thiệp bo mạch. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
4. **0188, vùng thông tin serialization RFID không hợp lệ.** HMM chỉ định dịch vụ thay system board; không suy ra đây là lỗi thẻ RFID rời. Ghi mã POST và chuyển kỹ thuật viên. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
5. **0189, checksum vùng cấu hình RFID trong EEPROM không đúng.** HMM chỉ định thay system board; không tự ghi lại cấu hình hoặc BIOS. Xác nhận sau sửa bằng khởi động lại và xem lỗi POST còn hay không. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
6. **0190, pin xuống mức nghiêm trọng.** Cắm bộ đổi nguồn AC tương thích và chờ sạc, sau đó xác nhận máy nhận sạc và mã biến mất; nếu vẫn báo, HMM nêu thay pin. Không tiếp tục xả pin sâu để thử lại. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
7. **0191, yêu cầu thay đổi bảo mật từ xa không hợp lệ.** HMM hướng dẫn mở ThinkPad Setup, lưu cài đặt hiện tại bằng F10; nếu vẫn lỗi, chuyển dịch vụ kiểm tra system board. Khách cần ghi nhận liệu cài đặt bảo mật vừa được quản trị viên thay đổi hay không. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
8. **0199, vượt số lần thử mật khẩu bảo mật.** Mở ThinkPad Setup để bộ đếm thử lại được reset rồi lưu bằng F10; nếu lỗi tái diễn, HMM chỉ định kiểm tra/thay system board bởi dịch vụ. Không đoán hoặc thử liên tục mật khẩu. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
9. **0270, lỗi đồng hồ thời gian thực (RTC).** HMM yêu cầu dịch vụ kiểm tra; ghi lại mã và xem riêng giờ hệ thống có bị sai hay không. Không hướng dẫn tháo máy chỉ để thay pin RTC. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
10. **0271, cần kiểm tra ngày và giờ.** Đặt lại thời gian trong ThinkPad Setup, lưu và khởi động lại; nếu thời gian tiếp tục mất, HMM nêu thay pin RTC rồi đặt lại giờ, nên giao kỹ thuật viên. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
11. **1802, phát hiện card mạng không được cho phép.** Tắt máy và ghi nhận card mới gắn gần đây; thao tác tháo card nội bộ thuộc kỹ thuật viên. HMM nêu tháo card rồi kiểm tra lại, nếu còn lỗi cần dịch vụ đánh giá system board. **Xác minh cao theo HMM; không xác minh card cụ thể trên máy.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
12. **1820, có hơn một đầu đọc vân tay ngoài được gắn.** Tắt máy, chỉ giữ đầu đọc đã cấu hình trong hệ điều hành rồi khởi động lại; kiểm tra nhận diện vân tay. Không gỡ cấu hình sinh trắc nếu chưa rõ thiết bị nào đang được dùng. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
13. **2100, không phát hiện SSD chính.** Nếu ổ còn đọc được, ưu tiên sao lưu dữ liệu. HMM đưa thứ tự kỹ thuật viên lắp lại SSD M.2, thay SSD rồi kiểm tra system board; không tự tháo máy nếu chưa đủ điều kiện bảo dưỡng. **Xác minh cao theo HMM, chưa kiểm tra ổ thực tế.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
14. **2110, lỗi đọc SSD chính.** Sao lưu ngay dữ liệu còn truy cập được và hạn chế ghi thêm lên ổ; HMM nêu kỹ thuật viên lắp lại SSD M.2, thay SSD rồi mới xét system board. Mã không cho biết dữ liệu đã mất hay nguyên nhân vật lý cụ thể. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
15. **2200, Machine Type hoặc Serial Number không hợp lệ.** HMM yêu cầu bảo dưỡng; ghi lại mã và thông tin trên nhãn máy để dịch vụ đối chiếu. Không tự ghi serial bằng tiện ích không rõ nguồn. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
16. **2201, UUID máy không hợp lệ.** HMM chỉ định thay system board bởi dịch vụ; mã không phải lỗi cấu hình Wi-Fi hay tài khoản Windows. Ghi mã POST và chuyển kỹ thuật viên. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
17. **2202, tên sản phẩm không hợp lệ.** HMM yêu cầu bảo dưỡng; không tự nạp lại dữ liệu định danh hệ thống. Xác nhận sau sửa bằng khởi động lại và kiểm tra mã còn xuất hiện không. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
18. **2203, cấu hình hệ thống không hợp lệ.** HMM yêu cầu bảo dưỡng; lưu lại ảnh lỗi POST và chuyển trung tâm dịch vụ để xác minh cấu hình đúng serial/model. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
19. **2204, dữ liệu cấu hình hệ thống không hợp lệ.** HMM yêu cầu bảo dưỡng. Không tự sửa vùng cấu hình BIOS; nghiệm thu bằng cách khởi động lại và xác nhận lỗi không lặp lại, các thông tin định danh được nhận đúng. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]

## 3 mã đèn còn thiếu so với lượt trước

20. **0281, lỗi bộ điều khiển nhúng tổng quát.** Nhận diện theo nhịp LED amber 4 lần rồi white 1 lần; HMM chỉ định thay system board bởi dịch vụ. Ghi lại chu kỳ đèn trước khi máy tắt. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
21. **0287, lỗi đồ họa rời.** Nhịp amber 3 lần, white 2 lần; HMM chỉ định kỹ thuật viên lắp lại/thay card đồ họa rời, sau đó mới xét system board. Chuyển dịch vụ, không mở tablet để xử lý. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
22. **0288, lỗi hiển thị.** Nhịp amber 3 lần, white 3 lần; kỹ thuật viên kiểm tra cáp/panel. Có thể thử màn hình ngoài nếu máy hoạt động và có thiết bị phù hợp: màn ngoài lên hình hướng về panel, không lên hình thì cần kiểm tra system board. **Xác minh cao theo HMM, chưa kiểm tra máy thực tế.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]

## 8 triệu chứng không lặp mã

23. **Thông báo “Thermal sensing error”.** HMM chỉ định thay system board; người dùng nên tắt máy nếu máy nóng bất thường, để nguội tự nhiên và chuyển dịch vụ, không tiếp tục chạy tải để thử. Kết quả cần xác nhận sau sửa là không còn cảnh báo và máy vận hành ổn định. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
24. **Thông báo pin lắp vào không được hỗ trợ và không sạc.** Lenovo yêu cầu dùng đúng pin Lenovo tương thích; có thể nhấn Esc để tiếp tục khởi động theo thông báo, nhưng cần xác nhận mã pin theo serial/model trước khi mua hoặc thay. **Xác minh cao theo HMM; chưa xác định biến thể pin của máy cụ thể.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
25. **Thông báo hệ thống không hỗ trợ pin không chính hãng/được ủy quyền.** Máy có thể tiếp tục khởi động nhưng pin có thể không sạc; đối chiếu part number và thay bằng pin tương thích được Lenovo ủy quyền. Nghiệm thu bằng trạng thái sạc, không chỉ dựa vào máy bật được. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
26. **Đèn nguồn sáng nhưng không bíp, màn hình đen và không POST.** Thử Display Self Test theo mục 28; nếu vẫn không vào POST, HMM yêu cầu kiểm tra kết nối/memory và system board. Các bước mở máy là dành cho dịch vụ; người dùng ghi nhận đèn, âm thanh và thiết bị gắn ngoài. **Xác minh cao theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
27. **Esc, F1 và F4 nhấp nháy lần lượt khi POST.** HMM mô tả đây là memory retraining, có thể xuất hiện sau thay memory module hoặc đổi thiết lập Total Memory Encryption. Chờ quá trình POST hoàn tất, không ngắt nguồn giữa chừng; nếu lặp lại, ghi lại thao tác trước đó và chạy chẩn đoán của Lenovo. **Xác minh cao theo HMM; nguyên nhân cụ thể tùy sự kiện trước lỗi.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
28. **Màn hình đen, cần phân biệt panel với phần còn lại.** Khi máy đang nối AC, giữ nút nguồn khoảng 7 giây để tắt; nhấn đồng thời Volume Up và nút nguồn. Năm màu hiện lần lượt trong khoảng 20 giây nghĩa là màn hình vượt qua self-test; nếu không hiện, chuyển dịch vụ. **Xác minh cao theo HMM; thao tác không xóa dữ liệu.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
29. **Màn hình quá tối hoặc không chỉnh được độ sáng.** Trước tiên chạy self-test ở mục 28; nếu self-test hoạt động, kiểm tra phím/thiết lập độ sáng trong hệ điều hành. HMM xếp tiếp theo là kiểm tra kết nối màn hình và panel bởi dịch vụ; chưa đủ căn cứ để kết luận panel hỏng chỉ từ biểu hiện này. **Xác minh cao về quy trình khoanh vùng theo HMM.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]
30. **Máy treo ngắt quãng, không có mã POST cụ thể.** Ghi lại điều kiện tái hiện và thiết bị ngoại vi; chạy chẩn đoán Lenovo. HMM đề nghị kỹ thuật viên chạy kiểm tra system board lặp ít nhất 10 lần; nếu không phát hiện lỗi thì không thay linh kiện, nếu có mã chẩn đoán thì sửa theo CRU/FRU đó rồi chạy lại xác nhận. **Xác minh cao theo HMM; chưa thử trên máy thực tế.** [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]]

## Phạm vi, an toàn và phần còn thiếu

- Đã chắt lọc 30 mục mới so với nhóm 8 mã LED đã ghi trong báo cáo 07/12: 19 mã POST, 3 mã LED và 8 triệu chứng. Mỗi mục dựa trên Hardware Maintenance Manual Lenovo cho đúng X13 Detachable Gen 1.
- Các hướng thay system board, SSD, card hoặc tháo máy là chỉ dẫn service trong HMM. Tư vấn từ xa chỉ nên thu mã/ảnh, hỏi điều kiện bảo hành và hướng dẫn thao tác ngoài máy an toàn; sao lưu trước khi can thiệp ổ lưu trữ.
- **Chưa xác minh:** không có máy thật để chạy self-test/diagnostic; chưa đối chiếu serial, MTM, cấu hình memory/SSD và BIOS của thiết bị khách; chưa có kết quả sửa chữa nghiệm thu thực tế.
- **Độ phủ:** bộ 30 mã/triệu chứng theo HMM hiện đủ cho tra cứu ban đầu. Nếu mở rộng lượt sau vẫn ở dòng này, nên tìm riêng firmware/BIOS, Windows recovery và phụ kiện bàn phím/pen theo đúng MTM, thay vì lặp bảng mã POST.

Liên quan: [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]] · [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]] · [[Nghiên cứu thiết bị công nghệ - ThinkPad X13 Detachable Gen 1 - 30 mục - 2026-12-19]]
