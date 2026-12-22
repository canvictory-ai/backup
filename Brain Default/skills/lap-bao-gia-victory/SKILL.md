---
name: Lập báo giá Victory
description: Lập, kiểm tra và xuất báo giá Victory theo yêu cầu, bảng giá bán buôn và mẫu công ty. Dùng khi người dùng yêu cầu tạo hoặc sửa báo giá.
group: Bán hàng
updated: '2026-12-22'
---
## Khi nào dùng
Dùng khi người dùng yêu cầu lập mới hoặc sửa báo giá Victory. Câu hỏi giá đơn giản không cần tạo báo giá thì trả lời trực tiếp.

## Quy tắc quyết định
- Làm liền mạch từ yêu cầu đến file HTML cuối. Không dừng ở khâu tra cứu, kế hoạch hoặc lời hứa.
- Tận dụng thông tin khách hàng, mặt hàng và điều khoản đã có trong danh mục, mẫu và ghi nhớ. Không hỏi lại dữ kiện đã rõ.
- Giá người dùng ghi rõ trong yêu cầu là giá áp dụng cho báo giá đó. Nếu người dùng không ghi giá, tra đúng mặt hàng/biến thể trong `Bang_gia_ban_buon.xlsx`. Không lấy giá của báo giá khách khác làm giá chung và không tự bịa giá.
- Mặc định số lượng 1 nếu không nêu; VAT 8% nếu người dùng không chỉ định khác; dùng điều khoản và thông tin khách hàng đã lưu.
- Chỉ hỏi một câu ngắn khi mặt hàng có nhiều biến thể thật sự khác nhau và yêu cầu không cho biết chọn biến thể nào, hoặc có mâu thuẫn làm thay đổi khách hàng, mặt hàng hay giá. Nếu có thể xác định duy nhất từ dữ liệu hiện có thì tự làm tiếp.
- Mặc định mỗi sản phẩm có ảnh. Tìm ảnh đúng mẫu trên mạng, loại nền nếu cần và đưa vào báo giá; nếu người dùng yêu cầu không ảnh cho lần đó thì bỏ ảnh.
- Không tự thêm phí, chiết khấu, tồn kho, vận chuyển hay cam kết chưa được yêu cầu/có căn cứ.

## Chuẩn bị
1. Mở `bao-gia/mau-bao-gia-victory.html` làm mẫu chuẩn.
2. Tra khách hàng trong `wiki/Danh sach khach hang Victory.csv`; dùng đúng pháp nhân, mã số thuế, địa chỉ và thông tin đã lưu.
3. Tra đúng hàng và biến thể. Giữ nguyên mô tả ngắn gọn từ yêu cầu/bảng kê; không thêm cấu hình không có căn cứ.
4. Lấy số báo giá tiếp theo từ sổ theo dõi hiện hành, không hỏi lại nếu sổ xác định được số.

## Cách làm
1. Chốt dữ liệu bằng thông tin người dùng đã cung cấp và dữ liệu có sẵn; áp dụng các mặc định ở trên.
2. Sao từ mẫu chuẩn và thay đúng trường cần thiết. Không lấy một báo giá cũ làm mẫu nếu có thể dùng mẫu chuẩn.
3. Tạo hoặc sửa file HTML ngay. Nếu tác vụ công cụ lỗi, thử cách phù hợp khác trong phạm vi quyền hiện có; không chỉ dừng ở việc nói sẽ làm.
4. Đọc lại file đích, xác nhận đã có nội dung yêu cầu, ảnh nếu được yêu cầu, thông tin khách hàng, số báo giá, giá và điều khoản. Tính lại số lượng × đơn giá, VAT và tổng.
5. Nếu file tạo thành công, gửi liên kết trực tiếp trong câu trả lời. Nếu thật sự bị chặn, nêu đúng lỗi và phần đã làm; không tuyên bố hoàn tất.

## Bố cục và dữ liệu
- Giữ nhận diện, logo, bảng và khoảng ký theo mẫu chuẩn. Chỉ thay thông tin giao dịch được yêu cầu.
- Giữ chi tiết mặt hàng theo nguồn; không chèn mã nội bộ vào tên hàng. Không giữ lại thông tin khách hàng cũ khi thay khách.
- Đặt phần tổng hợp thuế ngay sau bảng hàng; không ghi VAT trên từng dòng. Tách tiền hàng theo mức thuế, VAT và tổng thanh toán theo mẫu.
- Ảnh phải hiển thị trong ô sản phẩm và được thu nhỏ phù hợp; khi in PDF bằng Chromium, tắt header/footer trình duyệt.

## Lịch sử lỗi cần tránh
- VIC-23-2026 từng được xác nhận sửa nhưng file chưa đổi: mở lại đúng file và xác nhận nội dung thực sự đổi.
- VIC-57-2026 từng bị rút gọn/sai cấu hình hàng: giữ đúng nội dung nguồn, không tự suy đoán.
- VIC-59-2026 từng sai trình bày VAT: theo đúng bố cục mẫu.
- VIC-71-2026 từng giữ thông tin khách cũ: tra lại toàn bộ thông tin khi đổi khách.
- VIC-80-2026 từng nhận nhầm khách từ file đang mở: dùng khách do người dùng chỉ rõ, không đoán từ tài liệu khác.

## Trả kết quả
Trả lời ngắn bằng tiếng Việt: số báo giá, khách hàng, tổng thanh toán và link file HTML. Chỉ nói file đã tạo/sửa khi tệp thực tế tồn tại và đã được mở kiểm tra.