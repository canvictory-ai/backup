---
type: wiki
status: active
tags: [wiki, máy-in, canon]
created: 2026-12-29
updated: 2026-12-29
source: "[[Nguồn Canon LBP246dw - User Guide]]"
---
# Canon imageCLASS LBP246dw - 30 mục lỗi và chẩn đoán

Phạm vi: LBP246dw theo User's Guide Canon LBP246dw/LBP243dw. Chẩn đoán dưới đây dựa trên tài liệu, chưa thử máy thật. Trước khi thao tác, đọc chính xác thông báo trên LCD và chỉ làm bước người dùng có thể tiếp cận an toàn. [[Nguồn Canon LBP246dw - User Guide]]

## Không in và trạng thái tác vụ
1. **Không in, chưa biết nguyên nhân:** xem trạng thái/lịch sử in và tìm mã lỗi dạng #xxx; xử lý theo thông báo cụ thể. Kết quả: ghi nhận mã và trạng thái trước khi đổi cài đặt. [[Nguồn Canon LBP246dw - User Guide]]
2. **Test page in được nhưng tài liệu không:** kiểm tra khổ giấy/thiết lập in trong ứng dụng và driver; in lại một trang thử. [[Nguồn Canon LBP246dw - User Guide]]
3. **Không in qua Wi-Fi:** kiểm tra trạng thái kết nối, SSID và khóa mạng; xác nhận máy in và máy gửi lệnh cùng mạng dự kiến. [[Nguồn Canon LBP246dw - User Guide]]
4. **Không in qua LAN dây:** kiểm tra cáp Ethernet và trạng thái switch, sau đó kiểm tra cấu hình mạng máy in. [[Nguồn Canon LBP246dw - User Guide]]
5. **Không in qua USB:** xác nhận cáp/kết nối USB và chọn đúng máy in trong driver; thử trang test. [[Nguồn Canon LBP246dw - User Guide]]
6. **Không in qua print server:** kiểm tra hàng đợi và đường kết nối tới print server; nhờ quản trị viên xác nhận quyền/cấu hình nếu môi trường công ty. [[Nguồn Canon LBP246dw - User Guide]]
7. **Thông báo “No response from host”:** máy chưa kết nối đúng mạng; kiểm tra cấu hình máy và mạng, thử lại đường Wi-Fi hoặc Ethernet tương ứng. [[Nguồn Canon LBP246dw - User Guide]]
8. **Thông báo “No reply from destination”:** kiểm tra cáp Ethernet và switch; chưa kết luận lỗi máy in nếu chưa kiểm tra đường mạng. [[Nguồn Canon LBP246dw - User Guide]]
9. **Bản in bị hạn chế:** có thể do Department ID Management; hỏi quản trị viên về ID/PIN và quyền in, không tự thay đổi chính sách. [[Nguồn Canon LBP246dw - User Guide]]
10. **Bảng điều khiển báo Key Lock:** phím bị hạn chế; quản trị viên cần gỡ khóa qua Remote UI theo quyền được cấp. [[Nguồn Canon LBP246dw - User Guide]]

## Mạng không dây và xác thực
11. **Không tìm thấy access point:** kiểm tra kiểu kết nối, SSID/khóa mạng, khoảng cách và vật cản; nếu dùng WPS, thao tác nút router trong khoảng thời gian máy yêu cầu. [[Nguồn Canon LBP246dw - User Guide]]
12. **Sai encryption key:** đối chiếu khóa mạng của router rồi nhập lại trên máy; không đổi bảo mật router tùy tiện. [[Nguồn Canon LBP246dw - User Guide]]
13. **Wi-Fi không kết nối:** khởi động lại máy in rồi cấu hình lại kết nối; nếu còn lỗi, kiểm tra môi trường sóng và bảo mật router. [[Nguồn Canon LBP246dw - User Guide]]
14. **WPS thất bại:** thử lại sau khi chờ; xác nhận router hỗ trợ WPS và thiết bị ở vị trí phù hợp, hoặc dùng kiểu kết nối khác. [[Nguồn Canon LBP246dw - User Guide]]
15. **Đạt giới hạn thiết bị trên access point:** router đã đủ số client; quản trị viên kiểm tra giới hạn/thiết bị đang kết nối trước khi gỡ client. [[Nguồn Canon LBP246dw - User Guide]]
16. **Easy Connection via PC hết thời gian:** manual ghi chế độ thiết lập cápless timeout sau 30 phút; khởi động lại chế độ và hoàn tất kết nối theo màn hình. [[Nguồn Canon LBP246dw - User Guide]]
17. **Direct Connection tự ngắt:** kết nối với thiết bị di động lại; nếu lặp lại, ghi thời điểm và thông báo để khoanh vùng. [[Nguồn Canon LBP246dw - User Guide]]
18. **Thiết bị di động không bắt được kết nối trực tiếp:** kết nối trong vòng 5 phút sau khi SSID và khóa mạng hiện trên máy. [[Nguồn Canon LBP246dw - User Guide]]
19. **IEEE 802.1X không xác thực do sai phương thức:** đối chiếu phương thức xác thực trên máy và RADIUS server; việc chỉnh cần quản trị mạng. [[Nguồn Canon LBP246dw - User Guide]]
20. **IEEE 802.1X báo sai thông tin:** quản trị viên kiểm tra password, khóa/chứng thư và CA certificate đã cấu hình. [[Nguồn Canon LBP246dw - User Guide]]
21. **Chứng thư máy chủ hết hạn hoặc không đúng:** kiểm tra hạn và chuỗi chứng thư RADIUS, đăng ký CA phù hợp theo chính sách mạng. [[Nguồn Canon LBP246dw - User Guide]]
22. **IEEE 802.1X không có phản hồi:** kiểm tra đường mạng, cáp/switch và thông tin xác thực; không tự tắt xác thực doanh nghiệp để né lỗi. [[Nguồn Canon LBP246dw - User Guide]]

## Giấy, hộp mực và chất lượng
23. **No Paper:** nạp đúng giấy cần cho tác vụ/báo cáo và đặt đúng cỡ, loại giấy trên máy. [[Nguồn Canon LBP246dw - User Guide]]
24. **Paper jammed:** lấy giấy kẹt theo vị trí và hướng dẫn trên máy/manual; nếu in không tự tiếp tục, gửi lại lệnh sau khi xác nhận đường giấy thông thoáng. [[Nguồn Canon LBP246dw - User Guide]]
25. **Size/Settings Mismatch:** đồng bộ cỡ giấy trong khay, bảng điều khiển và driver; kiểm tra thanh chặn giấy vừa khít, không ép chặt. [[Nguồn Canon LBP246dw - User Guide]]
26. **Hộp mực gần hết:** chuẩn bị hộp thay; bản in có thể nhạt nếu cố in tiếp. Xác nhận mã vật tư theo thị trường trước khi mua. [[Nguồn Canon LBP246dw - User Guide]]
27. **Báo cartridge hết tuổi thọ:** thay cartridge theo quy trình của máy; nếu cảnh báo vẫn còn sau thay đúng cách, liên hệ đơn vị dịch vụ. [[Nguồn Canon LBP246dw - User Guide]]
28. **Cartridge communication error:** lắp lại cartridge; nếu thông báo lặp lại, dừng thử liên tục và liên hệ dịch vụ. Tài liệu nêu khả năng lắp sai, cartridge hỏng hoặc không tương thích/chất lượng không được đảm bảo. [[Nguồn Canon LBP246dw - User Guide]]
29. **Báo lỗi cartridge không chính hãng/không đảm bảo:** ghi nhận nguyên văn thông báo và xác minh cartridge đang dùng; manual khuyến nghị dùng vật tư Canon chính hãng. Không kết luận cartridge giả chỉ từ một dấu hiệu. [[Nguồn Canon LBP246dw - User Guide]]
30. **Memory full:** kiểm tra tác vụ lỗi và hủy tác vụ đó hoặc dùng Skip Error theo chỉ dẫn; nếu là Secure Print, in/xóa dữ liệu bảo mật đang lưu theo quy trình và quyền của người dùng. [[Nguồn Canon LBP246dw - User Guide]]

## Giới hạn
Manual có nội dung về cùng dòng LBP243dw; các bước cần xác nhận tính năng có áp dụng LBP246dw trước khi hướng dẫn chi tiết. Chưa có kiểm tra thực tế, firmware, mã service riêng, tình trạng cartridge/giấy hoặc cấu hình thiết bị khách. Thao tác quản trị 802.1X, Department ID, Remote UI và thay đổi mạng doanh nghiệp cần người có quyền quản trị.
