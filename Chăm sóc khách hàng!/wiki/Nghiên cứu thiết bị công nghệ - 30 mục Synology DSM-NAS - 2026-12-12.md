---
type: wiki
status: active
tags: [wiki, synology, nas, dsm, troubleshooting]
created: 2026-12-12
updated: 2026-12-12
source: [[Nguồn Synology - DSM và lưu trữ]]
---

# Nghiên cứu thiết bị công nghệ - 30 mục Synology DSM/NAS - 2026-12-12

Rà Wiki: đã có hướng dẫn DSM/NAS tổng quát và một số dấu hiệu cơ bản cho ổ đĩa, mạng, cài DSM, SMART và SMB. Lượt này bổ sung các nhánh xử lý sâu hơn cho Synology DSM 7.x và tính năng áp dụng DSM 7 series, không giả định một model NAS cụ thể. Đường dẫn menu có thể khác theo phiên bản DSM và gói cài; chưa kiểm tra phần cứng thực tế. Mỗi mục được đối chiếu tài liệu hãng. [[Nguồn Synology - DSM và lưu trữ]]

## Lưu trữ và ổ đĩa (10 mục)

1. **Storage Pool báo Degraded.** Xem Overview và trạng thái từng ổ trong Storage Manager, xác nhận ổ gặp sự cố và sao lưu dữ liệu còn đọc được. Chỉ chạy Repair sau khi xác nhận đúng ổ thay thế tương thích, đúng dung lượng yêu cầu và hiểu RAID/pool hiện tại; không rút thử ổ hoặc khởi tạo pool. Nghiệm thu bằng trạng thái pool/volume Healthy sau khi tiến trình hoàn tất. [[Nguồn Synology - DSM và lưu trữ]]
2. **Storage Pool báo Crashed.** Đây là trạng thái cần ưu tiên bảo toàn dữ liệu. Không tạo pool mới, không format/initialize ổ, không chạy các thao tác sửa không rõ tác động. Ghi lại cảnh báo, cấu hình RAID, thứ tự ổ và lịch sử thay ổ; ngừng ghi nếu dữ liệu quan trọng và cần chuyên gia phục hồi. [[Nguồn Synology - DSM và lưu trữ]]
3. **System partition degraded.** Trong DSM 7, xem Storage Manager > Overview và HDD/SSD. Nếu có lệnh Repair của hệ thống, chạy theo giao diện hãng và đợi hoàn tất; ổ còn “System Partition Failed” có thể cần thay. Sao lưu trước mọi thay ổ; thay lần lượt theo hướng dẫn đúng model/pool. [[Nguồn Synology - DSM và lưu trữ]]
4. **System partition crashed.** Tài liệu hãng yêu cầu backup rồi mới reset Mode 2 và cài lại DSM; đây không phải bước thử đầu tiên khi chưa có bản sao dữ liệu. Xác nhận backup đọc được, ghi lại cấu hình và thông tin model trước khi làm; nếu không có backup thì dừng để đánh giá phục hồi. [[Nguồn Synology - DSM và lưu trữ]]
5. **Ổ báo “System Partition Failed”.** Phân biệt lỗi phân vùng hệ thống với tình trạng toàn bộ ổ hỏng; kiểm tra sức khỏe HDD/SSD và trạng thái pool trước khi quyết định thay ổ. Nếu ổ thuộc pool, không deactivate hoặc rút ổ nếu chưa xác định quy trình repair đúng DSM/RAID. [[Nguồn Synology - DSM và lưu trữ]]
6. **Ổ báo Warning/Critical/Crashed hoặc Access Error.** Xem Health Info, SMART và log; ưu tiên sao lưu, kiểm tra lỗi truyền/ổ và thay ổ theo khuyến nghị khi đã xác định. SMART Attention Required không tự nó chốt ổ hỏng, nhưng không nên bỏ qua hoặc tiếp tục stress test khi NAS đang tải cao. [[Nguồn Synology - DSM và lưu trữ]]
7. **SMART test chạy rất lâu.** SMART có thể kéo dài khi I/O đang bận. Kiểm tra trạng thái test, tải NAS và tình trạng ổ; tránh chạy lặp test dồn dập. Đợi test hoàn tất trong thời gian phù hợp rồi đọc kết quả cùng tình trạng pool và log. [[Nguồn Synology - DSM và lưu trữ]]
8. **Không tạo được Data Scrubbing.** Tính năng hỗ trợ Btrfs hoặc pool SHR từ 3 ổ, RAID 5/6/F1; thư mục muốn kiểm tra/sửa cần bật data checksum. Kiểm tra RAID/filesystem, checksum và trạng thái pool; pool degraded tạm bị loại khỏi lịch. Không suy ra lỗi thiết bị chỉ từ nút Scrubbing bị vô hiệu. [[Nguồn Synology - DSM và lưu trữ]]
9. **Data Scrubbing làm pool chuyển sang Running.** Đây là trạng thái trong khi tiến trình chạy; đợi hoàn tất và xác nhận pool về Healthy. Scrubbing không thay thế backup. Nếu pool bất thường hoặc thiết bị tắt đột ngột khi ghi dữ liệu, kiểm tra trạng thái và lịch sau khi NAS hoạt động ổn định. [[Nguồn Synology - DSM và lưu trữ]]
10. **Hyper Backup chậm bất thường.** Kiểm tra pool/volume, hoạt động repair/RAID, dung lượng volume (trên 90% có thể làm chậm), mức sử dụng ổ/CPU và giới hạn băng thông. Lịch backup ngoài giờ và chia task nhiều file nhỏ nếu phù hợp; nghiệm thu bằng log task hoàn tất và kiểm tra restore mẫu. [[Nguồn Synology - DSM và lưu trữ]]

## Backup và phục hồi (8 mục)

11. **Hyper Backup chuyển “Restore Only”.** Hãng cho biết trạng thái này xuất hiện khi integrity check phát hiện dữ liệu backup đích hỏng; task dừng ghi thêm để tránh hư hại. Kiểm tra nguồn/đích, lỗi ổ và khả năng file .hbk bị di chuyển/sửa; nếu file bị sửa, hoàn tác vị trí rồi relink và chạy integrity check. Sau khắc phục, thường cần tạo task mới. Không xóa bản backup cũ trước khi xác nhận phục hồi. [[Nguồn Synology - DSM và lưu trữ]]
12. **Backup báo “timeout waiting for integrity check”.** Mỗi task chỉ chạy một tiến trình; task backup chờ integrity check tối đa ba giờ, quá thời hạn sẽ bị bỏ qua. Kiểm tra task còn chạy và hiệu năng đích; điều chỉnh lịch để integrity check và backup không chồng nhau. [[Nguồn Synology - DSM và lưu trữ]]
13. **Task Hyper Backup không chạy theo lịch.** Kiểm tra lịch, task queue, integrity check đang chiếm phiên, thông báo/log và trạng thái đích. Không xóa rồi tạo lại ngay khi chưa xác định lịch sử phiên bản hoặc xác nhận có bản backup thay thế. Kiểm chứng bằng chạy thủ công một phiên nhỏ và xem trạng thái hoàn tất. [[Nguồn Synology - DSM và lưu trữ]]
14. **Integrity check báo lỗi.** Giữ nguyên kho backup, kiểm tra tình trạng ổ đích và log, xem có file .hbk bị đổi chỗ hoặc sửa ngoài Hyper Backup không. Không ghi đè backup khả dụng; xác định khả năng restore dữ liệu trước khi tạo lại task. [[Nguồn Synology - DSM và lưu trữ]]
15. **File .hbk bị di chuyển.** Hãng lưu ý Hyper Backup có thể không đọc được kho khi cấu trúc/đường dẫn bị thay đổi. Nếu biết vị trí ban đầu, khôi phục đúng thư mục, relink task rồi integrity check. Không đổi tên/xóa các thành phần bên trong kho backup. [[Nguồn Synology - DSM và lưu trữ]]
16. **USB backup không nhận hoặc báo không tương thích.** Xác nhận thiết bị lưu trữ nằm trong danh sách tương thích, kết nối và trạng thái nhận diện. Không format ổ USB có dữ liệu cần giữ; sao chép an toàn dữ liệu hiện có trước mọi thao tác tạo filesystem hoặc task mới. [[Nguồn Synology - DSM và lưu trữ]]
17. **Restore cần khóa mã hóa.** Xác minh có recovery key/password đã lưu và đúng kho backup trước khi bắt đầu. Không reset hay xóa task; nếu mất khóa, ghi rõ dữ liệu mã hóa có thể không khôi phục được. Kiểm chứng bằng chọn một tệp/thư mục thử ở vị trí đích riêng. [[Nguồn Synology - DSM và lưu trữ]]
18. **Mở rộng pool hoặc thay ổ dung lượng lớn.** Xác minh RAID hỗ trợ cách mở rộng, ổ thuộc danh sách tương thích, pool bình thường và backup hoàn tất. Thay từng ổ một theo thứ tự hướng dẫn của hãng, đợi repair xong trước ổ tiếp theo; không thay đồng thời. Nghiệm thu mỗi bước bằng trạng thái Healthy và dung lượng sau khi mở rộng. [[Nguồn Synology - DSM và lưu trữ]]

## Mạng và chia sẻ file (7 mục)

19. **Không tìm thấy NAS trên LAN.** Kiểm tra Power LED, cáp/cổng LAN, link router/switch, cùng subnet và firewall máy tính. Sau khi đổi ISP/router, xác minh NAS và máy khách vẫn cùng LAN. Tránh Mode 2 reset khi chưa sao lưu và xác định đúng model. [[Nguồn Synology - DSM và lưu trữ]]
20. **Power LED tắt hoặc nhấp nháy, không truy cập được.** Đèn tắt có thể nghĩa thiết bị chưa bật hoặc vấn đề nguồn; nhấp nháy có thể đang khởi động/tắt. Kiểm tra nguồn ngoài và chờ khởi động ổn định theo hướng dẫn, không rút điện khi NAS đang ghi. Nếu đèn cảnh báo/nguồn bất thường kéo dài, dừng thao tác và kiểm tra tại chỗ. [[Nguồn Synology - DSM và lưu trữ]]
21. **DSM, ping và dịch vụ file đều không tới được NAS.** Tách lỗi nguồn, link LAN, IP/subnet, gateway và firewall. Thử một máy trong cùng LAN và công cụ Synology Assistant; nếu không thấy IP, kiểm tra DHCP/router. Chỉ đổi IP sau khi ghi lại cấu hình tĩnh và chắc chắn địa chỉ mới không xung đột. [[Nguồn Synology - DSM và lưu trữ]]
22. **SMB không mở được shared folder.** Xác nhận NAS/PC cùng LAN, dịch vụ SMB bật, quyền user/share đúng, volume còn bình thường và firewall không chặn SMB. Kiểm tra truy cập bằng IP nội bộ để tách lỗi phân giải tên. Tránh mở SMB ra Internet; dùng VPN/giải pháp truy cập an toàn của tổ chức. [[Nguồn Synology - DSM và lưu trữ]]
23. **Tên NAS không truy cập được nhưng IP hoạt động.** Có thể do phân giải tên/mDNS/NetBIOS hoặc thông tin credential đã lưu. Thử tên máy đầy đủ và IP, xóa credential cũ ở máy khách chỉ khi biết mật khẩu hiện hành; không đổi quyền share để chữa lỗi tên. [[Nguồn Synology - DSM và lưu trữ]]
24. **User thấy NAS nhưng bị Access Denied.** Kiểm tra quyền share và quyền filesystem của đúng user/group, trạng thái tài khoản và credential cache phía máy khách. Quyền bị từ chối không chứng minh volume hỏng. Dùng tài khoản kiểm tra đã được cấp quyền tối thiểu cần thiết, không chia sẻ tài khoản admin. [[Nguồn Synology - DSM và lưu trữ]]
25. **Không truy cập DSM sau khi đổi router.** Xác định IP mới qua router/DHCP hoặc công cụ Synology Assistant; kiểm tra subnet và cáp. Không áp dụng IP, cổng quản trị hoặc thao tác reset của model khác; trước khi đổi cấu hình LAN cần lưu thông số mạng đang dùng. [[Nguồn Synology - DSM và lưu trữ]]

## Đăng nhập, cập nhật và bảo mật (5 mục)

26. **DSM báo authorization failure cho admin.** Có thể do mật khẩu sai hoặc auto-block vì đăng nhập lặp; xem Log Center nguồn IP, bảo vệ tài khoản và cảnh báo bảo mật. Nếu không nhận ra nguồn IP, đổi mật khẩu qua tài khoản quản trị hợp lệ, bật 2FA/firewall và giới hạn cổng công khai; không tắt auto-block chỉ để bỏ cảnh báo. [[Nguồn Synology - DSM và lưu trữ]]
27. **Tài khoản bị auto-block.** Xác minh IP máy quản trị và nguồn đăng nhập trước khi bỏ chặn; xem máy/app nào đang dùng mật khẩu cũ. Cập nhật credential ở client hợp lệ, bật account protection và giới hạn truy cập mạng. Không whitelist IP lạ khi chưa xác nhận. [[Nguồn Synology - DSM và lưu trữ]]
28. **Mất điện thoại 2FA.** Dùng phương thức thay thế/recovery đã cấu hình, như mã dự phòng hoặc email xác minh nếu đã bật. Tránh reset NAS vì quên mã; sau khi vào được, cấu hình thiết bị dự phòng và lưu recovery code an toàn. [[Nguồn Synology - DSM và lưu trữ]]
29. **Không nhận email mã xác minh.** DSM chỉ gửi mã qua địa chỉ đã xác minh hoặc cấu hình mail sender hợp lệ. Kiểm tra Personal > Account và cấu hình Notification > Email bằng tài khoản quản trị; không gửi mã OTP hoặc mật khẩu cho người hỗ trợ. [[Nguồn Synology - DSM và lưu trữ]]
30. **DSM báo Connection failed khi cập nhật/dùng tiện ích.** Thử máy tính cùng LAN, kiểm tra gateway/DNS/proxy và firewall; chỉ sửa DNS/proxy khi có quyền và ghi lại cấu hình cũ để hoàn nguyên. Nếu DSM không truy cập được, xử lý kết nối LAN trước. Xác nhận lại kết nối và phiên bản DSM trước khi thử cập nhật lần nữa. [[Nguồn Synology - DSM và lưu trữ]]

## Độ xác minh và phần còn thiếu

Độ xác minh cao cho ý nghĩa triệu chứng và các bước menu được mô tả trong Synology Knowledge Center áp dụng DSM 7 series hoặc phiên bản ghi trong từng tài liệu. Chưa xác minh trực tiếp model NAS, RAID, filesystem, ổ, gói Hyper Backup hay hiện trạng dữ liệu của thiết bị cụ thể. Các bước repair, thay ổ, reset Mode 2, cài lại DSM, format hoặc khôi phục đều cần xác nhận model, trạng thái pool, backup đọc được và điều kiện tại chỗ trước khi hướng dẫn thao tác. Mục tiếp tục học: đối chiếu khác biệt theo model DS và DSM 7.2/7.3, giới hạn tương thích ổ theo từng NAS, cùng triệu chứng Hyper Backup theo từng loại đích.
