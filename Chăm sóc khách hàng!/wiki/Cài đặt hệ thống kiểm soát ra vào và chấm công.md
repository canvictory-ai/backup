---
type: wiki
status: active
tags: [wiki, cài-đặt, thiết bị-công-nghệ]
created: 2026-12-04
updated: 2026-12-04
source: [[Tài liệu hãng - kiểm soát ra vào UniFi Access]]
---

# Cài đặt hệ thống kiểm soát ra vào và chấm công

## Khảo sát và thiết kế
Xác nhận loại cửa/khóa (fail-safe hay fail-secure), nguồn và dòng tải, đầu đọc, bộ điều khiển, nút thoát, cảm biến cửa, mạng, số người dùng và phần mềm. Kiểm tra yêu cầu thoát hiểm, PCCC và quy định công trình trước khi đấu nối. Mạch khóa cửa liên quan an toàn sinh mạng; phần đấu nối điện và khóa nên do kỹ thuật viên đủ chuyên môn thực hiện. [[Tài liệu hãng - kiểm soát ra vào UniFi Access]]

## Cài đặt logic
1. Cài console/phần mềm quản lý tương thích với model.
2. Kết nối hub/controller và reader theo sơ đồ hãng, cấp đúng loại nguồn hoặc PoE được model yêu cầu.
3. Nhận/adopt thiết bị vào hệ thống quản lý.
4. Tạo người dùng/nhóm và phương thức mở cửa được hỗ trợ. Chỉ cấp quyền cửa và khung giờ cần thiết.
5. Cấu hình lịch làm việc, ngày nghỉ và quyền khách theo chính sách đơn vị.
6. Kiểm tra từng cửa: người được cấp quyền, người không có quyền, lịch hết hạn, nút thoát và cảnh báo cửa. Xác minh hành vi khi mất điện/mất mạng theo thiết kế khóa và yêu cầu an toàn.
7. Với chấm công, kiểm tra múi giờ, lịch ca, cách đồng bộ người dùng và xuất thử một báo cáo.

Không hướng dẫn đấu tắt relay, vô hiệu nút thoát hoặc bỏ qua yêu cầu thoát hiểm. Cấu hình thực tế phụ thuộc controller, reader, loại khóa và sơ đồ công trình.
## Thiết bị ngoại tuyến: trình tự chẩn đoán
1. Xác định chính xác controller/reader và trạng thái trong ứng dụng. Kiểm tra nguồn PoE/adapter và ngân sách PoE của switch, link Ethernet, đầu bấm/cáp, VLAN, DHCP và khả năng kết nối tới console. [[Tài liệu hãng - kiểm soát ra vào UniFi Access]]
2. Kiểm tra firmware tương thích, log thiết bị và trạng thái console; ghi lại thông tin hỗ trợ trước khi khởi động lại. Chỉ reset sau khi đã xuất log, xác nhận quyền truy cập quản trị và hiểu ảnh hưởng tới lịch/quyền cửa. [[Tài liệu hãng - kiểm soát ra vào UniFi Access]]
3. Nếu thiết bị online nhưng cửa không vận hành đúng, kiểm tra chính sách truy cập, lịch, nhóm người dùng, trạng thái cửa và sơ đồ dây bởi kỹ thuật viên tại chỗ. Không hướng dẫn bypass relay, cảm biến, nút thoát hoặc liên động an toàn. [[Tài liệu hãng - kiểm soát ra vào UniFi Access]]

## Nghiệm thu và bàn giao
Thử thẻ/người được cấp quyền, người không có quyền, lịch ngoài giờ, nút thoát, cảm biến cửa, cảnh báo và hành vi mất mạng/nguồn theo thiết kế được phê duyệt. Xác minh yêu cầu thoát hiểm/PCCC tại công trình; phần thử mạch khóa và đấu nối phải do người có chuyên môn chịu trách nhiệm. Với chấm công, thử múi giờ, ca qua ngày, đồng bộ nhân sự và xuất báo cáo mẫu. [[Tài liệu hãng - kiểm soát ra vào UniFi Access]]

