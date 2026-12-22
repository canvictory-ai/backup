---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, ups, eaton]
created: 2026-12-13
updated: 2026-12-13
source: [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
---

# Eaton 5E Gen 2 - 30 dấu hiệu và thao tác

Phạm vi: Eaton 5E Gen 2 theo Advanced User Guide, tài liệu mang mã model 5E700UD-KR. Hướng dẫn cũng liệt kê biến thể 5E1200UI-KR, 5E1600UI-KR và 5E2200UI-KR, nhưng không mặc định mọi tính năng/đèn giống nhau trên mọi model hoặc khu vực. Xác nhận tem model và bảng điều khiển trước khi áp dụng. Chưa kiểm tra UPS thực tế. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]

## Trạng thái, cảnh báo và lỗi

1. **Đèn xanh sáng:** UPS ở Normal mode, đang cấp điện AC được bảo vệ và sạc pin. Xác nhận không còn cảnh báo hiển thị trước nghiệm thu. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
2. **Đèn xanh nháy mỗi giây, bíp mỗi 5 giây:** UPS đang chạy pin; nguyên nhân thường là mất điện lưới. Lưu công việc và theo dõi nguồn vào. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
3. **Đèn xanh nháy nhanh, bíp mỗi 1,5 giây:** cảnh báo pin yếu, UPS sắp ngắt đầu ra. Tắt ứng dụng và thiết bị theo thứ tự an toàn ngay. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
4. **Tất cả đèn tắt và còi im sau khi hết thời gian lưu:** pin dự phòng đã cạn. Khi điện lưới trở lại, xác nhận UPS tự khởi động và tải lên nguồn lại. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
5. **Đèn xanh nháy mỗi giây, bíp mỗi 5 giây dù điện lưới đang có:** manual nêu nguồn AC chất lượng kém là khả năng thường gặp. Nhờ thợ điện kiểm tra nguồn hoặc thử ổ điện khác phù hợp. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
6. **Thời gian lưu giảm:** nguyên nhân được nêu gồm pin chưa sạc đầy hoặc tải quá mức. Sạc liên tục trên 6 giờ hoặc giảm tải không thiết yếu rồi đánh giá lại. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
7. **Đèn xanh/đỏ luân phiên nháy nhanh, bíp mỗi 1,5 giây:** manual gắn dấu hiệu này với quá tải hoặc lỗi pin. Giảm tải không thiết yếu; nếu cảnh báo còn, cần dịch vụ kiểm tra pin. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
8. **Đèn đỏ sáng, còi liên tục, đầu ra mất:** manual nêu lỗi quạt hoặc lỗi nội bộ. Kiểm tra bên ngoài xem quạt có bị cản; không mở vỏ, chuyển dịch vụ nếu lỗi tiếp tục. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
9. **Quạt không quay kèm đèn đỏ/còi liên tục:** có thể là lỗi quạt theo bảng troubleshooting. Ngắt tải theo quy trình an toàn và liên hệ dịch vụ, không tự tháo máy. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
10. **USB communication fails:** kiểm tra và cắm lại cáp USB; nếu vẫn không kết nối, manual yêu cầu liên hệ dịch vụ. Không suy ra UPS mất chức năng cấp điện chỉ từ lỗi giao tiếp. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
11. **Cảnh báo hiện trên LCD nhưng đầu ra chưa mất:** Eaton phân biệt alarm với fault; nhiều alarm mang tính dự phòng. Đọc thông báo cụ thể và nhật ký, không bỏ qua cảnh báo pin hoặc nhiệt/quạt. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
12. **Fault có đèn đỏ và bíp liên tục:** thường đi cùng thông báo cụ thể trên LCD và fault log. Ghi đúng model, serial, firmware và nội dung lỗi để chuyển dịch vụ. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
13. **UPS không lên sau khi bấm nhanh:** nút có thể chưa được nhấn đủ lâu. Giữ nút hơn 2 giây và xác nhận đèn xanh; nếu đèn đỏ, xử lý cảnh báo trước khi cấp tải. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
14. **Thiết bị tắt khi điện lưới mất dù UPS còn chạy:** kiểm tra dây thiết bị có cắm vào đúng ổ đầu ra UPS và kết nối chắc chắn. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
15. **Đèn đầu tiên nhấp nháy vài giây khi bật:** manual ghi đây là bài kiểm tra pin đầu tiên, hành vi bình thường. Chờ hoàn tất và kiểm tra trạng thái/alarms sau khởi động. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]

## Cấu hình, vận hành và nghiệm thu an toàn

16. **Khởi động UPS:** xác nhận dây nguồn đã cắm, giữ nút trước vài giây theo hướng dẫn và kiểm tra LCD; chỉ tiếp tục khi trạng thái xanh bình thường. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
17. **Khởi động bằng pin khi mất AC:** nhấn nút khi UPS không nối nguồn AC; xác nhận biểu tượng Battery mode và lưu ý cảnh báo khác ngoài trạng thái chạy pin. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
18. **Tắt UPS:** giữ nút khoảng 2 giây; xác nhận còi/đèn báo chuyển Standby và đèn trạng thái tắt. Tính trước ảnh hưởng tới tải đang chạy. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
19. **Tắt tiếng còi tạm thời:** nhấn nút dưới 2 giây; thao tác chỉ mute tạm khi có lỗi hoặc bài test pin thất bại, không xử lý nguyên nhân cảnh báo. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
20. **Cấu hình Silence mode:** để UPS ở Standby rồi giữ nút hơn 11 giây để vào chế độ cấu hình. Xác nhận đúng model và hướng dẫn trước khi đổi tùy chọn. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
21. **Sạc pin:** pin bắt đầu sạc khi cắm AC, kể cả khi chưa bật UPS. Để UPS thường trực với nguồn AC ổn định giúp duy trì mức sạc tốt. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
22. **Lưu kho dài ngày:** nếu cất lâu, tài liệu yêu cầu sạc lại mỗi 6 tháng; sau thời gian lưu dài, Eaton khuyến nghị sạc 48 giờ. Không dùng thiết bị nếu hạn sạc trên nhãn thùng đã quá mà chưa được sạc, hãy hỏi dịch vụ. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
23. **Vị trí lắp:** đặt trên bề mặt phẳng, ổn định, trong nhà khô ráo; chừa khoảng 150 mm gần khe thông gió. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
24. **Kiểm tra tương thích điện:** đối chiếu điện áp nguồn và tổng tải với nhãn model ở mặt sau trước khi đấu nối. Không vượt dòng định mức ghi trên thiết bị. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
25. **Nối nguồn AC:** dùng ổ tường có tiếp địa và dây nguồn phù hợp; kiểm tra dây cắm chắc ở cả UPS lẫn ổ tường. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
26. **Chọn ổ cắm cho tải thiết yếu:** cắm máy tính, màn hình, modem vào ổ Backup/Protected và không vượt dòng định mức. Xác nhận sơ đồ ổ cắm đúng biến thể máy. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
27. **Kiểm tra tải không được cấp khi mất điện:** xác minh tải đang ở ổ có backup, không nhầm với ổ chỉ chống xung nếu bản model có phân tách ổ. Không tự suy rộng cấu hình ổ giữa các biến thể. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
28. **Kết nối giám sát máy tính:** nối cổng USB và dùng Eaton UPS Companion theo hướng dẫn hiện hành cho model/hệ điều hành; kiểm tra máy tính nhận diện trạng thái. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
29. **Bài test pin thất bại:** ghi lại thông báo, model, serial, firmware và ngày xảy ra; không chỉ tắt còi rồi coi UPS đã đạt nghiệm thu. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]
30. **Nghiệm thu sau lắp đặt:** xác nhận đèn xanh/Normal mode, tải cắm đúng ổ và trong giới hạn, không có alarm/fault còn hoạt động; thử chuyển pin chỉ trong cửa sổ bảo trì đã được đồng ý. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]

## Độ xác minh và phần còn thiếu

Các trạng thái và thao tác trên được đối chiếu tài liệu Eaton 5E Gen 2, độ xác minh cao theo tài liệu cho model/biến thể ghi trong nguồn. Chưa thử trên thiết bị thực tế. Bảng lỗi ở một số dòng gộp dấu hiệu quá tải với lỗi pin, nên cần đọc thông báo LCD và xác nhận đúng model trước khi kết luận. Không có mã lỗi số riêng nào được suy diễn trong trang này. Thay pin, sửa quạt, mở vỏ hoặc xử lý điện lưới cần kỹ thuật viên đủ năng lực. [[Nguồn Eaton 5E Gen 2 - Advanced User Guide]]

Links to: Nguồn Eaton 5E Gen 2 - Advanced User Guide, Cài đặt và cấu hình UPS
