---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, mang, may-tinh, nghien-cuu]
created: 2026-12-11
updated: 2026-12-11
source: [[Nguồn hãng Google Nest Wifi - trạng thái đèn và khắc phục mạng]], [[Nguồn Apple - khởi động macOS và Recovery]]
---

# Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-11

Rà catalog và các lượt gần nhất: loại trừ Brother/Epson/Canon/Pantum/Xprinter, TP-Link, Zebra RFID/cutter, Windows upgrade và Lenovo ThinkPad đã có độ phủ gần đây. Chọn hai vùng còn trống theo đúng sản phẩm/nhánh hệ điều hành: Google Nest Wifi và macOS startup. Các hướng dẫn dưới đây được xác minh theo tài liệu hãng, không phải thử nghiệm thiết bị thực tế. [[Nguồn hãng Google Nest Wifi - trạng thái đèn và khắc phục mạng]] [[Nguồn Apple - khởi động macOS và Recovery]]

## Google Nest Wifi: đèn và kết nối (15 mục)

1. **Nest Wifi Pro router, không sáng:** có thể mất nguồn hoặc đã tắt đèn trạng thái trong ứng dụng; kiểm tra adapter, ổ cắm và thiết lập độ sáng trước khi kết luận hỏng.
2. **Nest Wifi Pro, trắng sáng liên tục:** thiết bị online; trạng thái bình thường.
3. **Nest Wifi Pro, trắng nhấp nháy nhanh:** đang khởi động hoặc cập nhật; chờ hoàn tất, không rút nguồn trong lúc cập nhật.
4. **Nest Wifi Pro, xanh dương nhấp nháy chậm:** sẵn sàng cài đặt qua Google Home.
5. **Nest Wifi Pro, xanh dương nhấp nháy nhanh:** đang ghép nối; đợi hoàn tất.
6. **Nest Wifi Pro, vàng nhấp nháy chậm:** lỗi mạng hoặc mất WAN; kiểm tra Ethernet hai đầu và modem/router đã bật.
7. **Nest Wifi Pro, vàng nhấp nháy nhanh:** lỗi trong quá trình thiết lập; đợi đèn xanh dương chậm rồi thử ghép nối lại.
8. **Nest Wifi Pro, đỏ nhấp nháy nhanh:** lỗi nghiêm trọng theo bảng trạng thái; chỉ reset sau khi đã loại trừ nguồn và kết nối, nếu đèn vẫn đỏ thì chuyển hỗ trợ.
9. **Nest Wifi router, vàng nhấp nháy:** lỗi mạng; kiểm tra cáp modem, nguồn modem và router.
10. **Nest Wifi router, đỏ sáng:** lỗi nghiêm trọng; kiểm tra nguồn, khởi động lại, reset theo hướng dẫn đúng model nếu vẫn lỗi.
11. **Nest Wifi point, vàng nhấp nháy chậm:** lỗi kết nối mesh/WAN; kiểm tra đường nối tới modem/router chính và thử restart point trong Home app.
12. **Nest Wifi point, không sáng:** có thể mất nguồn hoặc đèn bị dim; thử tương tác bằng lệnh thoại/chạm điều khiển âm lượng để phân biệt đèn tắt với thiết bị mất nguồn.
13. **Nest Wifi point, đỏ sáng:** thiết bị báo lỗi; reset theo model chỉ sau khi đã thử khởi động lại, nếu vẫn đỏ thì liên hệ hỗ trợ.
14. **Google Wifi point, cam nhấp nháy:** không có Internet; kiểm tra Ethernet giữa point chính và modem.
15. **Nest/Google Wifi point báo offline hoặc mesh yếu:** kiểm tra nguồn, cáp và khoảng cách; chạy Mesh test, đưa điểm gần router/mesh node hơn, thoáng và tránh tường dày. Chỉ factory reset sau các bước kiểm tra và restart vì cần thiết lập lại thiết bị. [[Nguồn hãng Google Nest Wifi - trạng thái đèn và khắc phục mạng]]

**Giới hạn:** màu/nhịp đèn khác nhau theo Nest Wifi Pro, Nest Wifi router, Nest Wifi point và Google Wifi point. Trước khi kết luận cần xác nhận đúng đời thiết bị; các bước reset có thể cần thêm cấu hình lại. Chưa kiểm chứng phần cứng thực tế. [[Nguồn hãng Google Nest Wifi - trạng thái đèn và khắc phục mạng]]

## Mac: dấu hiệu khởi động và xử lý an toàn (15 mục)

16. **Thư mục có dấu hỏi nhấp nháy:** startup disk không sẵn sàng hoặc không có macOS hoạt động; vào Recovery, chạy First Aid. Không erase ổ trước khi có bản sao lưu và xác nhận chủ máy đồng ý.
17. **Vòng tròn gạch chéo:** macOS trên startup disk không tương thích với máy; dùng Recovery kiểm tra ổ rồi cài macOS tương thích.
18. **Quả địa cầu kèm dấu chấm than:** Internet Recovery thất bại; kiểm tra Internet, thử Ethernet/mạng khác và tổ hợp Recovery phù hợp.
19. **Mã -2001F, -2002F hoặc -2003F ở Internet Recovery:** Apple xếp nhóm này vào lỗi mạng/kết nối; thử mạng khác hoặc Ethernet, không suy diễn thành lỗi ổ đĩa.
20. **Apple logo/thanh tiến trình lâu khi nâng cấp:** có thể tiến trình cài đặt kéo dài và thanh tạm dừng; chờ đủ lâu, không ngắt nguồn giữa cập nhật nếu không có dấu hiệu treo kéo dài.
21. **Apple logo lặp khởi động:** tháo phụ kiện không thiết yếu, thử Recovery và Disk Utility; chỉ cài lại sau khi đánh giá dữ liệu cần giữ.
22. **Màn hình đen/xám/xanh nhưng máy có dấu hiệu bật:** tắt bằng giữ nút nguồn tối đa 10 giây rồi thử Recovery; nếu vào được, chạy First Aid và khởi động lại.
23. **Mac Apple silicon/T2 vẫn màn hình trống, không vào Recovery:** có thể cần revive/restore firmware; dừng thao tác tự phát và xác nhận model, tình trạng backup trước khi tiếp tục.
24. **Dấu chấm than trong vòng tròn:** có thể là firmware cần revive/restore trên máy Apple silicon hoặc T2; không tự thực hiện khi chưa xác nhận model và có máy Mac phụ trợ phù hợp.
25. **Options với biểu tượng bánh răng trên Apple silicon:** là màn hình startup options; chọn startup disk để khởi động bình thường hoặc Options để vào Recovery.
26. **Mac Intel cần Recovery cục bộ:** tắt máy, bật và giữ Command-R đến Apple logo/quả địa cầu; dùng bàn phím tích hợp hoặc bàn phím có dây nếu tổ hợp phím không nhận.
27. **Mac Apple silicon cần Recovery:** tắt máy, giữ nút nguồn đến Loading startup options, chọn Options > Continue.
28. **Cần phân biệt lỗi phần mềm khởi động:** Safe Mode trên Apple silicon đi qua startup options và giữ Shift khi chọn Continue in Safe Mode; Intel giữ Shift ngay khi bật đến màn hình đăng nhập.
29. **Cần chẩn đoán phần cứng:** Apple Diagnostics mở từ startup options bằng Command-D trên Apple silicon hoặc phím D khi khởi động Intel; ghi lại mã kết quả trước khi chuyển sửa chữa.
30. **Mac không bật:** kiểm tra adapter/cáp/ổ điện, giữ nút nguồn khoảng 10 giây, tháo phụ kiện và thử lại; reset SMC chỉ áp dụng máy Intel đời phù hợp, không áp dụng Apple silicon. [[Nguồn Apple - khởi động macOS và Recovery]]

**Giới hạn:** tổ hợp phím và khả năng Recovery khác nhau giữa Apple silicon và Intel. Xóa ổ, cài lại hệ điều hành, revive/restore firmware có nguy cơ mất dữ liệu hoặc yêu cầu thiết bị phụ; phải xác nhận model, backup và điều kiện tại chỗ trước khi hướng dẫn. Không có mã lỗi nào được ngoại suy ngoài nhóm Apple nêu rõ. Chưa thử trên thiết bị thực. [[Nguồn Apple - khởi động macOS và Recovery]]

## Độ phủ và bước nghiên cứu tiếp

- Hoàn thiện 30 mục trong hai họ chủ đề chưa thấy trong catalog. Google Nest có tham chiếu đúng biến thể đèn; Mac có nhánh Apple silicon/Intel và ghi rõ thao tác rủi ro.
- Chưa có kiểm chứng thực địa, không có ảnh/model khách cụ thể và không đánh giá tình trạng thiết bị thật.
- Đợt kế tiếp chuyển sang model/nhóm mới còn mỏng trong NAS hoặc camera, rà catalog trước khi chọn; ưu tiên tài liệu đúng phiên bản firmware.
