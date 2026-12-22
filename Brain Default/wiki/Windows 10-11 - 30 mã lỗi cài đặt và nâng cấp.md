---
type: wiki
status: active
tags: [wiki, windows, mã-lỗi, máy-tính]
created: 2026-12-08
updated: 2026-12-08
source: [[Nguồn Microsoft - mã lỗi Windows upgrade]]
---

# Windows 10-11 - 30 mã lỗi cài đặt và nâng cấp

Rà Wiki xác nhận nội dung Windows hiện có mới nêu xử lý chung, chưa có trang chắt lọc theo mã lỗi. Ba mươi mục dưới đây được chọn từ bảng Microsoft Support, đối chiếu thêm với tài liệu Microsoft Learn về result/extend code và log. Phạm vi Windows 10/11 chỉ theo mục áp dụng được ghi trên trang; không suy rộng một mã sang mọi phiên bản hoặc thiết bị. Mã xác định hướng điều tra, không tự chứng minh linh kiện hỏng. [[Nguồn Microsoft - mã lỗi Windows upgrade]]

## Mã lỗi và bước xử lý ban đầu

1. **0xC1900223:** lỗi tải/cài bản cập nhật đã chọn; Windows Update có thể tự thử lại. Xác nhận kết nối rồi chờ lần thử tiếp theo trước khi sửa thành phần hệ thống. **Xác minh cao** theo bảng Microsoft Support. [[Nguồn Microsoft - mã lỗi Windows upgrade]]
2. **0xC1900208 - 0x4000C:** ứng dụng không tương thích chặn nâng cấp; xác định ứng dụng bị đánh dấu rồi gỡ chỉ khi có bộ cài và thông tin license để khôi phục. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
3. **0xC1900107:** dọn dẹp lượt cài trước còn chờ; khởi động lại, nếu còn thì dùng Disk Cleanup xóa temporary/system files. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
4. **0x80073712:** tệp Windows Update có thể hỏng hoặc thiếu; Microsoft hướng dẫn DISM RestoreHealth từ Command Prompt quyền quản trị, sau khi sao lưu dữ liệu quan trọng. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
5. **0xC1900200 - 0x20008:** máy có thể không đạt yêu cầu tối thiểu để tải/cài phiên bản Windows đích; đối chiếu yêu cầu hệ thống và model trước khi thử lại. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
6. **0xC1900202 - 0x20008:** cũng thuộc nhóm yêu cầu tối thiểu không đạt; kiểm tra cấu hình, edition và phiên bản Windows mục tiêu, không tìm cách vượt kiểm tra tương thích. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
7. **0x800F0923:** driver hoặc phần mềm có thể không tương thích; cập nhật driver từ đúng hãng/model, xác định ứng dụng hoặc thiết bị bị chặn trước khi gỡ. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
8. **0x80200056:** tiến trình nâng cấp bị gián đoạn do restart/đăng xuất; cắm nguồn và chạy lại khi máy có thể duy trì hoạt động. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
9. **0x800F0922:** có thể không kết nối được máy chủ Windows Update, hoặc phân vùng System Reserved thiếu chỗ; kiểm tra Internet/VPN trước. Không tự sửa kích thước phân vùng vì có thể làm máy không khởi động. **Xác minh cao, nguyên nhân cần phân nhánh.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
10. **0x80070070 - 0x50011:** thiếu dung lượng cho nâng cấp; giải phóng dung lượng ổ hệ thống rồi kiểm tra lại trước khi chạy Setup. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
11. **0x80070070 - 0x50012:** cùng nhóm lỗi thiếu dung lượng; xác minh ổ cài Windows và dung lượng trống, không xóa phân vùng phục hồi theo suy đoán. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
12. **0x80070070 - 0x60000:** cùng nhóm lỗi thiếu dung lượng; dọn tệp cá nhân/temporary có chọn lọc và đảm bảo backup trước khi xóa. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
13. **0x80300024:** thao tác đĩa/partition/volume không được ổ đích hỗ trợ; kiểm tra ổ đích, sơ đồ phân vùng và yêu cầu cài đặt trước khi thay đổi phân vùng. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
14. **0x80070002 - 0x20009:** Setup không tìm thấy tệp; nếu có nhiều ổ không phải ổ cài Windows, Microsoft đề nghị tháo các ổ đó trong quá trình cài. Chỉ làm khi chủ máy xác nhận nhận diện đúng ổ và dữ liệu đã backup. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
15. **0xC1900101 - 0x20017:** lỗi driver; tài liệu Learn liên hệ SAFE_OS/BOOT, driver hoặc cấu hình phần cứng/phần mềm bảo mật. Kiểm tra Device Manager, driver storage/network đúng model và log rollback trước khi gỡ/cập nhật. **Xác minh cao về nhóm nguyên nhân, chưa xác định driver cụ thể.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
16. **0xC1900101 - 0x30017:** Microsoft gộp mã này với lỗi do driver; tháo thiết bị ngoại vi không thiết yếu, đối chiếu driver từ hãng máy và giữ lại mã đầy đủ để tra phase. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
17. **0x8007042B - 0x4000D:** Setup bị tiến trình nền chấm dứt; clean boot giúp khoanh vùng ứng dụng/dịch vụ xung đột. Trên máy công ty cần quản trị viên xử lý chính sách bảo mật. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
18. **0x800700B7 - 0x2000A:** tiến trình nền cũng có thể chặn Setup; kiểm tra phần mềm antivirus/antispyware theo hướng dẫn hãng, không tắt bảo vệ lâu dài. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
19. **0x8007000D:** dữ liệu không hợp lệ; Microsoft gợi ý Windows Update Troubleshooter, cập nhật hệ thống và SFC/DISM. Ghi lại kết quả lệnh thay vì chạy lặp vô hạn. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
20. **0x80070057:** tham số không hợp lệ; Microsoft gợi ý Disk Cleanup, kiểm tra ổ đĩa và reset Windows Update components. Trước thao tác sửa ổ, kiểm tra backup và sức khỏe lưu trữ. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
21. **0x80072F8F:** ngày/giờ/múi giờ sai có thể làm xác thực cập nhật thất bại; đồng bộ thời gian rồi thử lại. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
22. **0x80070020:** tệp đang bị tiến trình khác sử dụng; restart, đóng ứng dụng nền và chỉ xử lý antivirus tạm thời theo hướng dẫn/quyền quản trị. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
23. **0x800F081F:** không tìm thấy tệp nguồn; xác minh bộ cài đúng phiên bản/edition và dùng phương tiện cài Microsoft phù hợp. Sao lưu trước khi chạy in-place upgrade. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
24. **0x80240034:** tải cập nhật bị gián đoạn; kiểm tra kết nối ổn định, thử lại và rà firewall/mạng nếu có dấu hiệu chặn. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
25. **0x800736B3:** tính năng cần dùng nằm trên tài nguyên mạng không khả dụng; kiểm tra SFC, clean boot và dịch vụ Windows Update theo hướng dẫn, đồng thời xác minh nguồn mạng nếu máy dùng cài đặt doanh nghiệp. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
26. **0x80070003:** không tìm thấy đường dẫn; Microsoft gợi ý troubleshooter, reset components và xóa cache Windows Update. Sao lưu/ghi lại tình trạng trước khi xóa cache. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
27. **0x8007001F:** thiết bị gắn vào không hoạt động; ngắt ngoại vi không cần thiết, kiểm tra driver và chỉ thử Safe Mode khi hiểu cách quay lại khởi động bình thường. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
28. **0x80246007:** tệp cập nhật tải xuống bị thiếu/hỏng; xóa temporary update files, khởi động lại Windows Update service hoặc dùng troubleshooter. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
29. **0x8024000B:** gói cập nhật bị thiếu hoặc hỏng; chạy troubleshooter, kiểm tra thành phần hệ thống và reset Windows Update components theo hướng dẫn Microsoft. **Xác minh cao.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]
30. **0x80004005:** lỗi không đặc hiệu; restart và dùng troubleshooter trước, sau đó mới điều tra log để tránh gán nhầm nguyên nhân. **Xác minh cao về mô tả chung, thấp về nguyên nhân nếu chưa có log.** [[Nguồn Microsoft - mã lỗi Windows upgrade]]

## Quy trình phân loại và nghiệm thu

- Ghi nguyên result code và extend code, ví dụ `0xC1900101 - 0x4000D`; result code cho biết nhóm lỗi, extend code cho biết phase/operation. Không bỏ phần sau dấu gạch nối khi tra cứu. [[Nguồn Microsoft - mã lỗi Windows upgrade]]
- Xác nhận Windows version/build, edition, model máy, thời điểm xảy ra, thay đổi gần nhất và backup. Với lỗi rollback, dùng SetupDiag hoặc thu thập Setupact/Setuperr và log rollback theo đường dẫn Microsoft chỉ định; log có thể chứa thông tin hệ thống nhạy cảm nên chỉ gửi qua kênh hỗ trợ phù hợp. [[Nguồn Microsoft - mã lỗi Windows upgrade]]
- Sau xử lý, chạy lại cập nhật một lần và xác nhận hoàn tất, máy khởi động bình thường, Device Manager không có lỗi mới và dữ liệu/ứng dụng còn truy cập được. Nếu lỗi quay lại, chuyển kỹ thuật viên kèm mã đầy đủ và log phù hợp thay vì thử cài lại liên tục. [[Nguồn Microsoft - mã lỗi Windows upgrade]]

## Phạm vi còn thiếu

Chưa lập bảng riêng cho từng hãng/model máy, build Windows và mã SetupDiag; cách sửa phân vùng hoặc driver theo từng thiết bị cần thêm nguồn hãng/model và xác minh backup tại chỗ. Hướng dẫn không xác nhận nguyên nhân phần cứng nếu chưa kiểm tra log và máy thực tế.

Liên quan: [[Cài đặt Windows và Microsoft 365]] · [[Tài liệu hãng - Windows và Microsoft 365]] · [[Nguồn Microsoft - mã lỗi Windows upgrade]]

Links to: Cài đặt Windows và Microsoft 365, Nguồn Microsoft - mã lỗi Windows upgrade, Tài liệu hãng - Windows và Microsoft 365
