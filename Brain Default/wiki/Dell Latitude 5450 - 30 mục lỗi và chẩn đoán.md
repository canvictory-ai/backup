---
type: wiki
status: active
tags: [wiki, máy-tính, dell, chẩn-đoán]
created: 2026-12-28
updated: 2026-12-28
source: "[[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]"
---

# Dell Latitude 5450 - 30 mục lỗi và chẩn đoán

Phạm vi là Dell Latitude 5450. Mã đèn được đọc theo nhóm nháy màu hổ phách, rồi nhóm nháy trắng; ví dụ 2,3 là hai nháy hổ phách, dừng, ba nháy trắng. Bảng mã dưới đây là của manual model, không thay bằng bảng mã Latitude đời cũ. Các mã và bước service dành cho kỹ thuật viên Dell; khách chỉ làm bước được Dell hỗ trợ hướng dẫn. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]

## 22 mã đèn chẩn đoán

1. **1,1 - lỗi nhận diện TPM:** ghi lại chu kỳ nháy và triệu chứng khởi động; không tự thay hoặc cấu hình TPM từ xa. Chuyển kỹ thuật viên/Dell. Mã được manual liệt kê, nguyên nhân gốc cụ thể chưa nêu. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
2. **1,2 - lỗi SPI Flash không thể phục hồi:** lỗi firmware/flash được báo ở cấp chẩn đoán; không thử nạp BIOS tùy tiện. Ghi mã và service tag, chuyển hỗ trợ. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
3. **1,3 - cáp bản lề chập, OCP1 kích hoạt:** ngừng gập/mở nhiều lần nếu thấy cáp hoặc bản lề bất thường; không tháo máy, chuyển kỹ thuật viên. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
4. **1,4 - cáp bản lề chập, OCP2 kích hoạt:** cùng nhóm bảo vệ quá dòng thứ hai; ghi đúng mã, không suy ra vị trí linh kiện nếu chưa kiểm tra. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
5. **1,5 - EC không lập trình được i-Fuse:** lỗi điều khiển nhúng mức service; không có thao tác người dùng được manual chỉ định. Lưu mã, chuyển hỗ trợ. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
6. **1,6 - lỗi luồng mã EC tổng quát:** mã không chỉ ra một linh kiện duy nhất; ghi lại hiện tượng và chuyển Dell, không kết luận hỏng bo mạch chỉ từ mã này. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
7. **1,7 - flash không RPMC trên hệ thống Boot Guard đã fuse:** lỗi tương thích/cập nhật firmware ở mức service; không thử BIOS từ nguồn ngoài. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
8. **2,1 - lỗi bộ xử lý:** lưu mã, chạy chẩn đoán trước khởi động nếu máy cho phép; không tháo CPU hoặc bo mạch từ xa. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
9. **2,2 - BIOS/ROM bo mạch lỗi:** ghi mã; nếu Dell SupportAssist BIOS Recovery tự hiện thì làm đúng chỉ dẫn trên màn hình, không ngắt nguồn giữa lúc khôi phục. Nếu không có hướng dẫn tự phục hồi, chuyển hỗ trợ. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
10. **2,3 - không phát hiện RAM:** ghi mã và xác nhận máy có vừa được sửa/nâng cấp không. Không mở máy nếu chưa có hướng dẫn đúng service manual và điều kiện an toàn; chuyển kỹ thuật viên. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
11. **2,4 - lỗi RAM:** lưu mã và kết quả chẩn đoán; không tự reseat/thay RAM khi chưa được Dell hướng dẫn cho máy cụ thể. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
12. **2,5 - lắp RAM không hợp lệ:** hỏi lịch sử thay/nâng cấp nếu khách chưa nêu; so part tương thích theo service tag trước khi kết luận. Không mua/thay theo phỏng đoán. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
13. **2,6 - lỗi bo mạch/chipset:** đây là mô tả nhóm, không xác định chip riêng. Ghi mã và chuyển kiểm tra service. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
14. **2,7 - lỗi màn hình, thông báo SBIOS:** nếu máy vẫn khởi động, ghi lại thông báo và thử LCD-BIST theo hướng dẫn ở mục 30; không kết luận panel hỏng chỉ từ mã. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
15. **2,8 - lỗi đường nguồn LCD trên bo mạch:** mã gợi ý nguồn cấp LCD; cần kỹ thuật viên kiểm tra. Không tự tháo màn hình hay cáp. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
16. **3,1 - lỗi pin cúc áo RTC:** ghi mã và kiểm tra ngày giờ/thiết lập BIOS có bị mất nếu máy vào được BIOS. Thay pin là thao tác service, cần đúng part và quy trình. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
17. **3,2 - lỗi PCI/video:** lưu mã và kết quả ePSA; không tự kết luận GPU rời, bởi mã của manual gộp PCI/video card/chip. Chuyển kỹ thuật viên. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
18. **3,3 - không tìm thấy ảnh phục hồi:** không đồng nghĩa ổ lưu trữ chắc chắn hỏng. Dừng thao tác reset/xóa dữ liệu; xác nhận có backup trước khi dùng phương tiện phục hồi. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
19. **3,4 - ảnh phục hồi tìm thấy nhưng không hợp lệ:** không tiếp tục khôi phục bằng ảnh không rõ nguồn. Xác minh đúng thiết bị và phương tiện Dell, sao lưu dữ liệu trước. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
20. **3,5 - lỗi đường nguồn:** lỗi phần cứng mức bo mạch; dừng thử bật lặp liên tục, ghi mã và chuyển service. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
21. **3,6 - BIOS flash chưa hoàn tất:** giữ nguồn ổn định nếu quy trình recovery đang chạy; không tắt máy. Nếu máy đứng/lặp mã, không tự flash lại, chuyển Dell. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
22. **3,7 - lỗi Management Engine:** ghi mã và lịch sử cập nhật BIOS/firmware gần đây; không cài firmware khác biến thể. Chuyển kỹ thuật viên nếu lỗi còn. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]

## 8 mục chẩn đoán và thao tác an toàn

23. **Không lên nguồn:** kiểm tra ổ cắm và đèn adapter, bỏ qua ổ chia để thử trực tiếp nếu an toàn; dùng adapter tương thích đã biết tốt nếu sẵn có. Latitude 5450 có pin trong, không tự tháo pin để làm hard reset. Nếu vẫn không lên, chuyển kỹ thuật. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
24. **Có logo Dell nhưng đứng hoặc mã nháy:** đây là hướng No POST; tháo thiết bị ngoại vi không thiết yếu, thử khởi động lại một lần và ghi mẫu nháy/beep chính xác. Không lặp tháo lắp linh kiện. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
25. **Qua logo nhưng không vào Windows:** đây là No Boot; vào F12 > Diagnostics nếu làm được, ghi Error Code và Validation Code. Không chọn reset/restore trước khi xác nhận backup. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
26. **Máy chạy nhưng màn hình đen:** thử tăng độ sáng và kết nối màn hình ngoài tương thích để phân biệt màn hình trong với hệ thống; kết quả màn ngoài không tự xác định panel hay cáp. Chạy LCD-BIST mục 30. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
27. **Chạy preboot assessment:** khởi động lại, nhấn F12 tại logo Dell, chọn Diagnostics và làm theo prompt. Có bài test tương tác cần người dùng phản hồi; ghi mã lỗi, validation code và service tag nếu fail. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
28. **Chẩn đoán từ phím tắt Fn + Power:** Dell mô tả đây là cách khởi chạy ePSA trên laptop trong hướng dẫn lỗi POST; chỉ dùng khi máy phản hồi phím nguồn, ghi kết quả thay vì tự áp hướng dẫn model khác. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
29. **Khôi phục hệ điều hành:** nếu SupportAssist OS Recovery mở, có thể quét, sửa, sao lưu hoặc reset theo lựa chọn trên màn hình; reset có thể xóa dữ liệu. Xác nhận sao lưu và model/service tag trước bước có xóa dữ liệu. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]
30. **LCD-BIST:** tắt máy; giữ phím D rồi nhấn Power để chạy kiểm tra màn hình tích hợp theo manual. Ghi nhận có hiển thị các mẫu màu hay không; BIST chỉ khoanh vùng, không tự xác nhận nguyên nhân/cần thay bộ phận. [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]]

## Độ xác minh và giới hạn

Đã đối chiếu manual Dell Latitude 5450 và trang hỗ trợ Dell; chưa thử trực tiếp trên thiết bị. Không có mã service riêng, BIOS/firmware, cấu hình RAM hoặc kết quả thực tế. Các mã LED trong manual dành cho kỹ thuật viên, nên CSKH chỉ ghi nhận mẫu nháy và hướng khách đến kiểm tra phù hợp, không hướng dẫn mở máy.