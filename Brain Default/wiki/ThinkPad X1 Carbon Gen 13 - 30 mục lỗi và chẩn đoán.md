---
type: wiki
status: active
tags: [wiki, máy-tính, lenovo, chẩn-đoán]
created: 2026-12-31
updated: 2026-12-31
source: "[[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]"
---

# ThinkPad X1 Carbon Gen 13 - 30 mục lỗi và chẩn đoán

Phạm vi là ThinkPad X1 Carbon 13th Gen (2025). Các bước tự kiểm tra dưới đây theo User Guide Lenovo; mã đèn và thao tác thay linh kiện thuộc phạm vi HMM, cần dịch vụ. Chưa xác minh trên thiết bị thực. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Khởi động và mã đèn

1. **Máy không khởi động:** kiểm tra đèn nguồn, bộ sạc/cáp và ổ điện; nếu qua ổ chống sét thì kiểm tra ổ đang bật. Thử bật lại, nếu vẫn lỗi ghi lại trạng thái đèn và chuyển hỗ trợ. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
2. **Mã 0001, reset nền tảng không hoàn tất:** ngắt nguồn, dùng lỗ reset khẩn cấp nếu máy có; nếu không có, giữ nút nguồn khoảng 7 giây rồi cắm nguồn bật lại. Nếu vẫn lỗi, thay bo mạch là việc của dịch vụ. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
3. **Mã 0002, lỗi bus nội bộ:** mã hướng tới lỗi phần cứng; HMM chỉ định dịch vụ thay bo mạch. Ghi lại chu kỳ đèn, không tự mở máy. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
4. **Mã 0283, lỗi tài nguyên PCI:** HMM yêu cầu dịch vụ kiểm tra thiết bị PCIe/M.2 rồi mới xét bo mạch; không tháo linh kiện tại chỗ nếu không có chuyên môn. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
5. **Mã 0284, lỗi chức năng TCG, có thể liên quan xác thực mã BIOS:** không kết luận BIOS hỏng chắc chắn; ghi mã và chuyển dịch vụ kiểm tra bo mạch. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
6. **Mã 0285, lỗi TCG, có thể khởi tạo TPM:** đây là mô tả khả năng của Lenovo, không đủ xác nhận TPM hỏng; chuyển dịch vụ. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
7. **Mã 0286, lỗi đồ họa tích hợp:** HMM chỉ định thay bo mạch bởi dịch vụ; mã chưa tự xác nhận linh kiện hỏng nếu chưa chạy quy trình chẩn đoán. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
8. **Mã 0288, lỗi màn hình:** kỹ thuật viên kiểm tra cáp/panel; người dùng có thể thử màn hình ngoài. Màn ngoài hoạt động gợi ý nhánh panel; không hoạt động thì cần kiểm tra sâu hơn. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Nguồn và pin

9. **Không thấy đèn nguồn:** cắm bộ sạc Lenovo đúng công suất vào ổ đang hoạt động, kiểm tra hai đầu cáp và thử khởi động lại. Nếu adapter/cáp có hư hại nhìn thấy, ngừng dùng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
10. **Không sạc:** kiểm tra công suất adapter được hỗ trợ, đầu cắm sạch/chắc, tải ứng dụng và nhiệt độ; đặt máy nơi thoáng mát. Không dùng bộ sạc không rõ chuẩn. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
11. **Sạc chậm:** thoát ứng dụng tải nặng, để máy mát và dùng adapter đúng công suất; nếu tiếp diễn, chạy Battery gauge reset trong Vantage theo hướng dẫn hãng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
12. **Pin dừng ở mức thấp hơn 100%:** kiểm tra Smart Charge trong Vantage; ngưỡng sạc thông minh có thể giữ pin dưới 100%. Chỉ tắt nếu người dùng muốn sạc đầy theo nhu cầu. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
13. **Pin báo dung lượng bất thường:** chạy Battery gauge reset trong Vantage; thao tác này không thay thế chẩn đoán pin hư hoặc phồng. Nếu pin biến dạng/nóng bất thường, ngừng sử dụng và chuyển kỹ thuật. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Màn hình, bàn phím và thao tác nhập

14. **Màn hình đen nhưng máy có vẻ đang chạy:** kiểm tra độ sáng và kết nối màn ngoài; nếu mã 0288, chuyển dịch vụ kiểm tra cáp/panel. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
15. **Màn hình ngoài không hiển thị:** kiểm tra cáp/đầu vào màn hình, cắm lại, thử cổng hoặc màn khác tương thích; sau đó cập nhật/hoàn tác driver nếu lỗi bắt đầu sau cập nhật. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
16. **Bàn phím gõ sai ký tự:** kiểm tra bố cục trong Settings > Time & language > Language & region; chọn đúng keyboard layout trước khi xử lý phần cứng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
17. **Bàn phím không nhận:** kiểm tra trạng thái trong Device Manager; có thể gỡ driver rồi khởi động lại để Windows nhận lại. Nếu bàn phím tích hợp vẫn lỗi, cần kiểm tra dịch vụ. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
18. **Đèn nền bàn phím không sáng:** thử Fn+Space để đổi mức/ bật đèn; nếu chưa được, kiểm tra driver bàn phím trong Device Manager. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
19. **Touchpad không phản hồi:** kiểm tra phím tắt bật/tắt touchpad, sau đó kiểm tra driver trong Device Manager; nếu chỉ lỗi sau cập nhật, ghi lại phiên bản gần nhất. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
20. **Chuột ngoài không hoạt động:** bật nguồn chuột, kiểm tra pin/dongle hoặc thử cổng USB khác; thử chuột khác để phân biệt lỗi chuột với cổng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Kết nối và thiết bị ngoại vi

21. **Không kết nối Bluetooth:** bật Bluetooth, tắt Airplane mode, sạc thiết bị ngoại vi và đặt trong phạm vi; nếu còn lỗi, xóa thiết bị rồi ghép đôi lại. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
22. **Bluetooth chập chờn khi cắm USB:** thử đưa thiết bị USB không chống nhiễu ra xa; Lenovo lưu ý một số USB không được che chắn có thể gây nhiễu. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
23. **Wi-Fi không kết nối:** xác nhận Wi-Fi bật và Airplane mode tắt, thử mạng khác hoặc khởi động router; ghi rõ lỗi xảy ra với một mạng hay tất cả mạng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
24. **Cổng USB không nhận thiết bị:** kiểm tra cáp, dị vật nhìn thấy ở cổng và thử cổng khác; không chọc vật kim loại vào cổng. Xác nhận cổng có hỗ trợ chức năng cần dùng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
25. **USB ngắt kết nối sau sleep:** khởi động lại, kiểm tra driver USB; thay đổi USB selective suspend chỉ khi người dùng đồng ý vì có thể ảnh hưởng tiêu thụ điện. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Hệ điều hành, lưu trữ và firmware

26. **Máy treo/không phản hồi:** chờ ngắn, đóng ứng dụng treo; nếu vẫn kẹt, giữ nút nguồn khoảng 10 giây để tắt, chờ khoảng một phút rồi bật lại. Có thể mất dữ liệu chưa lưu. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
27. **Máy chậm:** kiểm tra ứng dụng khởi động, dung lượng trống và cập nhật Windows; theo dõi nhiệt độ và đóng ứng dụng tải nặng trước khi kết luận lỗi phần cứng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
28. **SSD không hiện trong Windows:** kiểm tra Disk Management/Device Manager và cập nhật driver/firmware qua Vantage; nếu ổ có dữ liệu quan trọng, sao lưu trước. Không đổi phân vùng hay khởi tạo ổ khi chưa xác nhận dữ liệu. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
29. **Không vào được Windows hoặc không có mạng:** cắm nguồn AC, bật máy và nhấn F10 ngay để mở UEFI Diagnostics; chạy test theo màn hình và lưu mã/kết quả. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]
30. **Màn hình đen trong lúc BIOS tự khôi phục:** không ngắt nguồn hoặc nhấn nút tắt; đợi logo xuất hiện. Lenovo mô tả đèn Esc, rồi Esc+F1, rồi Esc+F1+F4 báo các giai đoạn tiến trình trên một số model. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Mức xác minh và giới hạn

Các triệu chứng, công cụ và mã LED trên đã đối chiếu User Guide/FAQ/Diagnostics Lenovo cho X1 Carbon 13th Gen (2025), chưa thử trực tiếp. HMM dùng chung X1 Carbon Gen 13 và X1 2-in-1 Gen 10. Machine type, cấu hình, firmware và mã service của thiết bị cụ thể chưa được xác nhận. Tháo máy, ngắt pin trong, tháo M.2, kiểm tra cáp hoặc thay FRU chỉ dành cho kỹ thuật viên. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]]

## Liên kết

- [[ThinkPad T14 Gen 5 - 30 mục lỗi và chẩn đoán]]
- [[Lỗi cơ bản hệ thống mạng]]
- [[Cài đặt thiết bị công nghệ - phạm vi mở rộng]]