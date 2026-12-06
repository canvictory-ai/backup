---
type: wiki
status: active
tags: [wiki, may-in]
created: 2026-11-24
updated: 2026-12-01
source: "[[Nguồn Xprinter XP-420B User Manual]]"
---

# Xprinter XP-420B - tra cứu lỗi theo model

Phạm vi dưới đây theo mục VI.6.1 trong User Manual dành đúng model XP-420B. Công cụ Diagnostic Tool là nơi hiển thị các trạng thái “Head open”, “Paper end” và “Paper Jam”; đây là thông báo trạng thái, không phải mã service. [[Nguồn Xprinter XP-420B User Manual]]

## Tra cứu lỗi

- **Nguồn không sáng:** kiểm tra phích ổ điện, đầu nguồn vào máy và công tắc. Nếu ổ điện có nguồn mà máy vẫn tắt, dừng kiểm tra tại đây và chuyển kỹ thuật kiểm adapter/nguồn. [[Nguồn Xprinter XP-420B User Manual]]
- **“Head open”:** manual quy nguyên nhân khả dĩ là nắp chưa đóng. Đóng nắp đến khớp; nếu thông báo vẫn còn, kỹ thuật kiểm tra cảm biến nắp. [[Nguồn Xprinter XP-420B User Manual]]
- **“Paper end”:** có thể hết nhãn, lắp sai đường hoặc cài cảm biến sai. Lắp lại giấy theo hướng dẫn, kiểm tra cấu hình cảm biến; nếu còn báo thì hiệu chuẩn cảm biến nhãn trong Diagnostic Tool. Nếu vẫn báo sau hiệu chuẩn, chuyển kỹ thuật. [[Nguồn Xprinter XP-420B User Manual]]
- **“Paper Jam”:** có thể do hiệu chuẩn cảm biến, cỡ nhãn đặt sai hoặc giấy mắc trong cơ cấu. Tắt máy trước; chỉ lấy mảnh giấy nhìn thấy, không dùng vật nhọn. Sau đó cài đúng cỡ nhãn và hiệu chuẩn cảm biến. Nếu giấy kẹt sâu/cơ cấu không quay hoặc lỗi tái diễn, kỹ thuật kiểm tra trực tiếp. [[Nguồn Xprinter XP-420B User Manual]]
- **Không in:** kiểm tra đầu nối dữ liệu; với serial, manual nêu cáp 1:1 và thông số 9600,n,8,1. Với Ethernet, kiểm tra đèn cổng và IP DHCP. Kiểm tra nắp/giá đầu in đóng đúng. Nếu kết nối được mà vẫn không in, kỹ thuật cần kiểm tra cấu hình, bộ nhớ và bo giao tiếp; không tự tháo máy. [[Nguồn Xprinter XP-420B User Manual]]

Manual còn nêu nhảy nhãn khi cỡ giấy sai, cảm biến chưa hiệu chuẩn sau đổi nhãn hoặc cảm biến bụi: xác nhận cỡ nhãn, hiệu chuẩn và chỉ làm sạch bề mặt dễ tiếp cận khi máy đã tắt. Nếu vị trí in lệch, đối chiếu cỡ giấy/khe và offset driver; không chỉnh cơ khí nếu chưa có kinh nghiệm. Chuyển kỹ thuật nếu vệ sinh/hiệu chuẩn đúng mà lỗi còn, có tiếng bất thường, hoặc lỗi liên quan pin RTC/mainboard. [[Nguồn Xprinter XP-420B User Manual]]
