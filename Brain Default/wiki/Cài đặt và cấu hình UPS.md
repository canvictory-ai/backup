---
type: wiki
status: active
tags: [wiki, cài-đặt, thiết bị-công-nghệ]
created: 2026-12-04
updated: 2026-12-04
source: [[Tài liệu hãng - lắp đặt và vận hành UPS]]
---

# Cài đặt và cấu hình UPS

## Chọn và chuẩn bị
Ghi điện áp đầu vào, công suất VA/W của UPS, tải cần bảo vệ, thời gian lưu mong muốn và chuẩn phích cắm. So tổng tải với định mức của đúng model, ưu tiên dư tải theo khuyến nghị hãng. Đặt thiết bị trong nhà, khô, thoáng, không che khe gió và có ổ điện tiếp đất phù hợp. [[Tài liệu hãng - lắp đặt và vận hành UPS]]

## Lắp đặt cơ bản
1. Kiểm tra vỏ, dây, ổ cắm và pin ngoài xem có hư hỏng. Không dùng thiết bị hỏng.
2. Đặt UPS ổn định, kết nối nguồn AC theo đúng điện áp và hướng dẫn của model.
3. Trước khi khởi động, đọc màn hình và các cảnh báo hiện có. Khắc phục cảnh báo theo manual.
4. Bật UPS theo thao tác của hãng; kiểm tra trạng thái vận hành bình thường.
5. Kết nối từng tải cần bảo vệ, không vượt định mức. Không cắm tải có công suất lớn ngoài cấu hình được nhà sản xuất cho phép.
6. Nếu cần giám sát/tắt máy tự động, kết nối USB hoặc card mạng theo model, cài phần mềm chính hãng và đặt hành động khi pin yếu.
7. Thử tự kiểm tra theo manual và kiểm tra máy tính/server nhận trạng thái UPS.

## An toàn
UPS và ắc quy có thể duy trì điện áp nguy hiểm ngay cả khi đã rút nguồn AC. Không mở vỏ, nối lại cell hoặc thay pin nếu không được đào tạo và không làm theo quy trình chính hãng. Dừng sử dụng thiết bị phồng, rò, nóng bất thường, có mùi hoặc báo lỗi pin; chuyển cho kỹ thuật điện/đơn vị dịch vụ.
## Tính tải và cấu hình giám sát
- Cộng công suất thực tế của các tải theo nhãn thiết bị, đồng thời kiểm tra cả giới hạn W và VA của UPS; không chọn chỉ theo tổng watt hoặc thời gian lưu ước lượng. Tách tải cần duy trì khỏi tải không thiết yếu và xác nhận thời gian lưu mong muốn theo biểu đồ của đúng model. Eaton khuyến nghị dự phòng khoảng 15% khi sizing trong hướng dẫn của hãng; kiểm tra thêm điều kiện nhiệt độ, pin và hệ số công suất của thiết bị. [[Tài liệu hãng - lắp đặt và vận hành UPS]]
- Khi cần tự tắt máy chủ/máy trạm, nối USB hoặc card quản lý tương thích, cài phần mềm chính hãng, chọn hành động và độ trễ khi mất điện, rồi thử bằng self-test theo quy trình cho phép. Không rút điện tải đột ngột khi đang chạy dịch vụ thật. [[Tài liệu hãng - lắp đặt và vận hành UPS]]

## Xử lý cảnh báo
- Báo quá tải: đối chiếu tải với giới hạn W/VA, tạm loại bỏ tải không thiết yếu rồi kiểm tra lại. Một số dòng Eaton báo quá tải ở mức trên 105% định mức, nhưng ngưỡng và cách hiển thị tùy model; dùng manual của model đang lắp. [[Tài liệu hãng - lắp đặt và vận hành UPS]]
- Báo pin yếu/hết tuổi thọ: kiểm tra thời gian lưu và thông báo tự kiểm tra. Pin phồng, rò, nóng, có mùi, hoặc UPS báo lỗi nội bộ thì ngừng sử dụng an toàn và chuyển kỹ thuật viên/đơn vị dịch vụ; không mở vỏ hay tự thay cell. [[Tài liệu hãng - lắp đặt và vận hành UPS]]

## Checklist nghiệm thu
Xác nhận tải thực tế nằm trong giới hạn; kiểm tra màn hình/đèn bình thường; ghi rõ ổ nào có backup và ổ nào chỉ chống sét nếu model phân tách; thử self-test; xác nhận phần mềm nhận UPS và gửi sự kiện; mô phỏng mất điện chỉ khi được chủ hệ thống đồng ý và không ảnh hưởng tải đang vận hành. [[Tài liệu hãng - lắp đặt và vận hành UPS]]

