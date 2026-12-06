---
type: wiki
status: active
tags: [wiki, cài-đặt, thiết bị-công-nghệ]
created: 2026-12-04
updated: 2026-12-04
source: [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]
---

# Cài đặt POS và thiết bị mã vạch

## Xác nhận hệ thống
Ghi model máy tính/POS, hệ điều hành, phần mềm bán hàng, model máy in hóa đơn và máy quét, cổng kết nối USB/Serial/Ethernet/Bluetooth, khổ giấy, ngăn kéo tiền và vị trí thiết bị. Kiểm tra driver, utility và firmware đúng model từ trang hãng. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]

## Máy in hóa đơn USB
1. Đặt máy nơi thông thoáng, lắp cuộn giấy đúng mặt nhiệt và đóng nắp.
2. Cài driver/utility đúng model theo hướng dẫn Epson trước khi cấu hình cổng.
3. Kết nối USB, cấp nguồn và bật máy. Mở utility, chọn máy/cổng USB, cấu hình giao diện mạng chỉ khi cần.
4. In trang test từ driver. Sau đó chọn đúng máy in và khổ giấy trong phần mềm POS.
5. In thử hóa đơn thực tế, kiểm tra chiều giấy, nội dung tiếng Việt, cắt giấy và ngăn kéo tiền nếu có. Cáp ngăn kéo và lệnh mở ngăn kéo phụ thuộc máy in/POS.

## Máy quét mã vạch
1. Kết nối đầu thu/cradle hoặc cáp đúng sơ đồ của model.
2. Ghép cặp máy quét không dây nếu dùng cradle.
3. Dùng chế độ mặc định USB HID để thử quét vào trình soạn thảo văn bản. Nếu phần mềm cần cổng COM hoặc giao thức khác, chỉ đổi bằng barcode cấu hình tương ứng trong manual.
4. Kiểm tra mã vạch mẫu, ký tự đầu/cuối, bố cục bàn phím và dữ liệu trả về trong POS.

## Khoanh vùng
Nếu scanner gõ dữ liệu vào text editor nhưng POS không nhận, kiểm tra trường nhập, focus, định dạng và cài đặt POS. Nếu máy in test từ Windows được nhưng POS không in, kiểm tra máy in/cổng đang chọn, khổ giấy và quyền của ứng dụng. Tránh đổi nhiều cấu hình cùng lúc.
## Khoanh vùng lỗi máy in hóa đơn
1. Kiểm tra giấy đúng loại/mặt nhiệt, nắp đóng kín, nguồn và đèn trạng thái. Với Epson TM-T20III, manual mô tả trạng thái đèn và lỗi như hết giấy, nắp mở, dao cắt hoặc đầu in quá nóng; để máy nguội tự nhiên nếu báo nhiệt, không chạm đầu in. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]
2. In self-test theo tổ hợp nút trong manual đúng model. Nếu self-test lỗi, tập trung vào giấy, cơ cấu hoặc máy; nếu self-test đạt nhưng Windows không in, kiểm tra driver/cổng; nếu Windows test đạt nhưng POS không in, kiểm tra máy in, khổ giấy, giao diện và cấu hình trong POS. Trình tự self-test phụ thuộc model nên không áp dụng nút bấm của máy khác. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]
3. Với lỗi cắt giấy hoặc kéo giấy, kiểm tra nắp, giấy kẹt và báo trạng thái trước; không kéo cưỡng bức dao cắt. Làm theo hướng dẫn tháo kẹt của đúng model, ngắt nguồn trước khi xử lý cơ cấu nếu manual yêu cầu. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]

## Khoanh vùng lỗi scanner
- Scanner không sáng/không kết nối: xác nhận cáp, cổng host, nguồn cradle, ghép nối không dây và giao diện host đã chọn đúng theo manual. Với USB HID, thử quét vào trình soạn thảo văn bản trước; nếu có dữ liệu tại đó nhưng POS không nhận, kiểm tra trường nhập/focus và cấu hình POS. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]
- Scanner phát tiếng báo nhưng không trả dữ liệu: xác nhận mã vạch được hỗ trợ, host interface, vùng/bố cục bàn phím và cấu hình hậu tố. Chỉ dùng barcode cấu hình từ manual dành cho đúng model; quét nhầm barcode cấu hình có thể đổi giao thức hoặc định dạng đầu ra. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]

## Nghiệm thu quầy
In một hóa đơn thực tế có tiếng Việt, thử cắt giấy/ngăn kéo nếu có; quét nhiều loại mã đang dùng và xác nhận mã trả về đúng; đóng/mở lại POS để chắc cấu hình còn lưu. Ghi model, cổng, driver/firmware và cấu hình quan trọng, không ghi thông tin thanh toán hoặc dữ liệu khách vào ảnh test. [[Tài liệu hãng - cài đặt POS và thiết bị mã vạch]]

