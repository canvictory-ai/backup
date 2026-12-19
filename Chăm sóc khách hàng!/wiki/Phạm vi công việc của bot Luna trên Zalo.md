---
type: wiki
status: active
tags: [wiki, Zalo, Luna, CSKH, vận-hành]
created: 2026-11-19
updated: 2026-12-19
source: [[agents/luna-vu---ho-tro-ky-thuat-zalo]]
---

# Phạm vi công việc của bot Luna trên Zalo

Trang này ghi lại phạm vi vận hành hiện hành của **Luna Vũ - Nhập hàng** (`agents/luna-vu---ho-tro-ky-thuat-zalo`) và các hạng mục đã/đang chuyển giao sang **CSKH** (`agents/cskh`).

## Quyết định phân công của chủ

- **Học sâu kỹ thuật 00:00 hằng ngày (`r_6101683c31`):** đã chuyển hoàn toàn sang **CSKH** từ 18/12/2026; hai bên dùng chung kho `wiki/` và `sources/`. [[agents/cskh]] [[giao-viec-hoc-ky-thuat-cho-cskh]]
- **Hỗ trợ kỹ thuật và thông tin Victory trên Zalo:** đã chuyển khỏi hồ sơ Luna và thêm vào hồ sơ CSKH theo yêu cầu chủ. Phân luồng thực tế của từng nhóm Zalo cần kiểm tra riêng trong cấu hình kết nối/bộ phán xử; lượt này xác nhận thay đổi hồ sơ, chưa xác nhận thay đổi định tuyến. [[agents/cskh]] [[agents/luna-vu---ho-tro-ky-thuat-zalo]]

## Phạm vi hiện hành của Luna Vũ - Nhập hàng

1. **Tổng hợp phiếu nhập hàng và trả hàng nhập (`r_1d38e0123b`, 18:30 hằng ngày hoặc chạy sớm theo yêu cầu):** trong nhóm Zalo **Nhập hàng VICTORY**, chỉ lấy dữ liệu từ ảnh/file đính kèm gốc còn truy xuất được; chống trùng trong ngày và liên ngày qua `checkpoint.json`; đơn giá gồm VAT; giá mặt hàng không ghi trên phiếu thì để `0`; không cộng công nợ cũ; chỉ tạo file `DanhSachSanPham` khi có sản phẩm mới. Chi tiết tại [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]] và [[Danh mục mã hàng Victory]]. [[conversations/2026-12-19]]
2. **Tra cứu hỗ trợ chủ trong chat riêng:** đọc dữ liệu từ KiotViet (quyền readonly: hàng hóa, tồn kho, giá bán/giá vốn, khách hàng, hóa đơn bán, phiếu trả hàng) và các file nhập hàng đã lưu. [[conversations/2026-12-19]]

## Lưu ý khi hoàn tất chuyển giao hỗ trợ kỹ thuật sang CSKH

Khi cập nhật hồ sơ `agents/cskh.md` và định tuyến nhóm Zalo, giữ nguyên các nguyên tắc hỗ trợ kỹ thuật đã dùng trước đó:
- Trả lời câu hỏi kỹ thuật và thông tin Victory trong nhóm Zalo được chủ cho phép, kể cả khi khách không tag; im lặng với nội dung ngoài phạm vi. [[agents/luna-vu---ho-tro-ky-thuat-zalo]]
- Hướng dẫn cài đặt, cấu hình, chẩn đoán, bảo trì theo đúng model; thiếu dữ liệu thì tra cứu tài liệu hãng trực tuyến, lưu lại vào Wiki kèm nguồn kiểm chứng. [[Lỗi cơ bản hệ thống mạng]] [[Cài đặt router Ruijie Reyee]] [[Cài đặt thiết bị công nghệ - phạm vi mở rộng]]
- Đọc ảnh/video có mã máy hoặc dấu hiệu lỗi như câu hỏi kỹ thuật ngầm; theo riêng từng người và từng ca khi nhiều người hỏi cùng lúc; gắn/quote tin hỏi gốc nếu công cụ hỗ trợ. [[agents/luna-vu---ho-tro-ky-thuat-zalo]]
- Tin gửi khách chỉ nêu thông tin hữu ích, không dẫn link/nguồn tra cứu, không kể suy nghĩ nội bộ; gửi QR công ty đã lưu khi khách cần chuyển khoản theo [[Cong Ty Co Phan Giai Phap Cong Nghe va Truyen Thong Victory Viet Nam]]. [[agents/luna-vu---ho-tro-ky-thuat-zalo]]
