---
type: business
provenance: user
origin: javis-learned
created: 2026-12-20
updated: 2026-12-20
source: chat 2026-12-20 (40e0120e)
---
Theo quy trình đã được bạn xác nhận ngày 20/12/2026:
- 18:30: đọc và kiểm tra tệp mới trong nhóm Nhập hàng VICTORY; đồng bộ KiotViet vào master theo chiều KiotViet là nguồn; đối chiếu nhà cung cấp, mã hàng và chứng từ trùng với các ngày trước; lập file nhập/trả theo ngày và nhà cung cấp; chạy script kiểm tra, rà với chứng từ gốc, cập nhật sổ giá nhập rồi gửi ZIP và báo cáo.
- 22:00: chỉ rà chứng từ mới sau lượt chính; có phát sinh thì gửi gói bổ sung, không có thì không gửi.
- 07:30 giờ Việt Nam hằng ngày: rà 22:00 đến hết hôm qua, phiếu sót và phiếu chờ, chỉ báo khi phát sinh. Giữ ngày gửi gốc.
- Áp dụng sáu cải tiến theo [[agents/nhap-hang]] và [[Javis/scripts/HuongDanNhapHang]] cho các lượt: kiểm tra dữ liệu và chặn gửi khi lỗi, chống trùng cả ảnh và liên ngày, lưu tên hàng chủ xác nhận, rà sáng, phân tích giá 30/90 ngày và tự rà cuối lượt có bằng chứng. Giữ cảnh báo từ 10%, chỉ ước tính tiết kiệm khi có dữ liệu tương đương.
- Khi bạn yêu cầu, tra cứu KiotViet, master và sổ lịch sử giá nhập.
