---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, may-in, zebra, rfid, cutter]
created: 2026-12-10
updated: 2026-12-10
source: [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
---

# Zebra ZT411-ZT421 - 30 RFID và cutter linerless

Phạm vi là các lỗi và thao tác theo tùy chọn RFID và linerless cutter trong User Guide chính hãng Zebra ZT411/ZT421. Chỉ áp dụng mục RFID nếu máy đã lắp RFID; chỉ áp dụng mục cutter khi có đúng linerless cutter. Không suy rộng sang cutter tiêu chuẩn hoặc model khác. Xác minh theo tài liệu hãng, chưa kiểm tra thiết bị thực tế. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## RFID

1. **Máy dừng tại vị trí inlay.** Máy có thể hiệu chuẩn chiều dài tới inlay thay vì khe giữa nhãn; đặt hành động Power Up/Head Close là FEED rồi chạy hiệu chuẩn cảm biến thủ công. Kiểm tra nhãn sau hiệu chuẩn. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
2. **Máy loại bỏ mọi nhãn RFID.** Khả năng là media chưa được hiệu chuẩn; hiệu chuẩn thủ công theo hướng dẫn model rồi in thử, kiểm tra tỷ lệ nhãn bị loại bỏ. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
3. **Tag RFID không được nhận dạng/hỗ trợ.** ZT411/ZT421 trong guide này hỗ trợ tag Gen 2; xác nhận đúng loại tag với nhà cung cấp, không cố ghi tag khác chuẩn. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
4. **Không giao tiếp được với RFID reader.** Tắt máy, chờ ít nhất 10 giây rồi bật lại; nếu lỗi còn, dừng và chuyển dịch vụ kiểm tra reader/đầu nối. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
5. **Ghi RFID chập chờn khi có nguồn RF gần đó.** Nhiễu từ reader cố định hoặc nguồn RF khác là nguyên nhân hãng nêu; thử đặt máy xa nguồn đó và giữ cửa media đóng trong khi lập trình. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
6. **Cài đặt trong phần mềm thiết kế nhãn ghi đè cài đặt trên máy.** So khớp thiết lập phần mềm với printer; thử một nhãn cấu hình đã biết để xác nhận giá trị có được giữ. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
7. **Tag nằm trong thông số nhưng tỷ lệ ghi thấp do vị trí lập trình.** Kiểm tra RFID programming position trên máy và phần mềm thiết kế; chỉnh về vị trí được chỉ định hoặc mặc định phù hợp rồi thử một lô nhỏ. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
8. **Lệnh RFID ZPL/SGD sai.** Kiểm tra format và cú pháp lệnh gửi tới máy; thử format tối giản, không thay đổi nhiều tham số cùng lúc. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
9. **Nhiều tag trên cuộn bị void dù từng tag riêng có vẻ đạt chuẩn.** Kiểm tra thông số vị trí transponder so với vùng cho phép của máy; xác nhận với nhà cung cấp tag, không tăng công suất ghi để bù vật tư sai quy cách. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
10. **Đọc/ghi yếu do mức công suất RFID.** Đoạn hướng dẫn hãng yêu cầu điều chỉnh read/write power; chỉ đổi từng mức theo RFID Programming Guide và kiểm tra kết quả trên mẫu, vì cấu hình phụ thuộc tag và vùng triển khai. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
11. **Tỷ lệ ghi thấp cùng firmware printer/reader cũ.** Xác minh phiên bản cả hai thành phần và model/option trước khi nâng cấp; dùng firmware đúng thiết bị, không ngắt nguồn khi cập nhật. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
12. **Menu RFID hoặc thông tin RFID không xuất hiện sau khi tắt/bật nhanh.** Reader có thể chưa khởi tạo; chờ ít nhất 10 giây khi tắt nguồn rồi bật lại, sau đó kiểm tra menu và in nhãn cấu hình mới. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
13. **Firmware nạp không đúng phiên bản cho máy.** Xác minh phiên bản theo đúng printer/reader trước khi nạp lại; nếu không rõ biến thể, dừng và hỏi kỹ thuật/Zebra. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
14. **Máy không liên lạc được với RFID subsystem.** Khởi động lại theo khoảng chờ 10 giây; nếu còn lỗi, không tự tháo cụm reader, chuyển kỹ thuật kiểm tra reader hoặc kết nối. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
15. **Đèn DATA nháy liên tục sau khi tải firmware printer/reader.** Quá trình tải có thể thất bại; tắt máy, chờ 10 giây, bật lại và thử tải lại firmware đúng bản. Nếu tiếp diễn, chuyển hỗ trợ kỹ thuật. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Linerless cutter

16. **LED cutter tắt.** Cutter có thể không được cấp nguồn; xác nhận công tắc máy đang bật và nguồn ngoài ổn định. Kiểm tra cáp 10-pin/đầu nối bo mạch là việc kỹ thuật viên, cần ngắt điện trước khi mở máy. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
17. **LED xanh sáng liên tục.** Cutter đã sẵn sàng; nạp đúng linerless media và chạy feed/in thử để xác nhận đường giấy. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
18. **LED vàng nhấp nháy.** Cutter báo kẹt; chỉ sau khi đã gỡ kẹt an toàn, đóng cutter và feed một nhãn để xóa trạng thái, rồi kiểm tra LED xanh. Không chạm lưỡi dao. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
19. **LED đỏ sáng liên tục.** Cutter đang mở; đóng cho phẳng và đúng khớp. Nếu cụm không ngồi đúng, dừng vận hành và nhờ kỹ thuật lắp lại. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
20. **LED đỏ nhấp nháy.** Cảm biến lấy nhãn hoặc cảm biến trạng thái cutter không được phát hiện; dừng máy và chuyển kỹ thuật kiểm tra cảm biến/đầu nối thay vì nối tắt. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
21. **Nhãn đầu tiên dài hơn các nhãn sau.** Power Up Action hoặc Head Close Action có thể tạo chuyển động cấp giấy ban đầu; đặt No Motion nếu quy trình yêu cầu nhãn đầu dài bằng các nhãn sau, rồi in thử. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
22. **Lỗi giấy lặp lại với linerless media.** Offset quá thấp làm tăng nguy cơ kẹt; đối chiếu dpi và giá trị mặc định của đúng máy trong guide, không tự đặt offset gần 0. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
23. **PAPER ERROR do media quấn quanh platen roller.** Tắt máy và tránh cạo/đè dao vào bề mặt trục. Gỡ theo hướng dẫn dịch vụ; nếu phải tháo trục hoặc vật liệu dính chặt, chuyển kỹ thuật viên. Không dùng dung môi trên platen linerless. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
24. **Media gấp nếp mắc giữa platen và cutter.** Dừng in; dùng thao tác nhả vật liệu theo guide, kiểm tra đường media và xác nhận chế độ Linerless Cut. Nếu cần tháo trục/cụm dao thì chuyển kỹ thuật. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
25. **Media trôi sang phải khiến cảm biến lấy nhãn không thấy.** Canh mép trong của media nằm dưới cảm biến, đặt cuộn đúng trên hanger và chỉnh guides vừa chạm mép; feed thử một nhãn. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
26. **Media không đi xuyên qua cutter.** Nạp lại theo đường linerless cutter, bảo đảm vật liệu đi qua cụm dao trước khi đóng đầu in; in/feed thử. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
27. **Thông báo CUTTER ERROR vì cụm cutter đang mở.** Đóng hẳn cụm, mở/đóng đầu in để xóa lỗi rồi nhấn PAUSE nếu bảng điều khiển yêu cầu; không chạm lưỡi dao. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
28. **CUTTER ERROR do mảnh giấy chặn cảm biến đóng.** Chỉ người có thẩm quyền mới mở cụm sau khi xác nhận cách ly nguồn; dùng dụng cụ nhựa, không dùng kim loại, để gỡ mảnh vụn. Nếu phải tháo cutter, chuyển kỹ thuật viên. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
29. **Lệnh trên nhãn làm đổi cài đặt linerless.** Kiểm tra label format và đặt đúng Linerless Cut mode cùng media Continuous theo cấu hình hãng; xác nhận bằng configuration label và bản in thử. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
30. **Nhãn in dài hơn chiều dài đã cấu hình.** Linerless offset và giá trị ^LT dương có thể cộng vào chiều dài in; nếu muốn chiều dài không tăng, đặt ^LT bằng 0 theo hướng dẫn hãng rồi đo nhãn in thử. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Xác minh và giới hạn

Ý nghĩa dấu hiệu và nhánh xử lý được tài liệu Zebra ghi trực tiếp, độ xác minh cao cho ZT411/ZT421 có đúng option. Đây không phải xác nhận lỗi trên máy thực tế. Model ZT411/ZT421, độ phân giải, loại RFID/tag, firmware, cutter và trạng thái bảo hành cần được xác nhận trước hướng dẫn thay đổi cấu hình. Các thao tác mở cụm cutter, kiểm tra dây, vệ sinh lưỡi hoặc thay bộ phận dành cho người có đào tạo; sao lưu cấu hình trước khi đổi hoặc reset thông số. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

Liên quan: [[Zebra ZT411-ZT421 - 30 lỗi và cách chẩn đoán]] · [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
