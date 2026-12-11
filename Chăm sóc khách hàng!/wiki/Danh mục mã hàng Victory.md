---
type: wiki
status: active
tags: [wiki, Victory, product-catalog, inventory-codes]
created: 2026-12-09
updated: 2026-12-11
source: [[Danh sách sản phẩm và mã hàng KiotViet]]
aliases: [danh mục mã hàng Victory, catalog KiotViet]
---

# Danh mục mã hàng Victory

Trang này là điểm tra cứu mã nội bộ khi đối chiếu phiếu bán/giao hàng của nhà cung cấp với danh mục KiotViet của Victory. Bản nhập ban đầu có 4.245 dòng hàng với các cột Loại hàng, Nhóm hàng(3 Cấp), Mã hàng, Mã vạch, Tên hàng và ĐVT; tất cả 4.245 mã trong bản nhập đều khác nhau. [[Danh sách sản phẩm và mã hàng KiotViet]]

Bản nguồn nguyên trạng được lưu tại [[Danh sách sản phẩm và mã hàng KiotViet]]. Bản làm việc để quản lý mã mới nằm tại `attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx`; khi thêm mã mới, chỉ cập nhật bản làm việc, không sửa bản nguồn. Thực tế tính đến 2026-12-09, sau khi hợp nhất một dòng trùng về mã SP002286, bản làm việc có 4.248 sản phẩm với mã duy nhất. [[attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx]] [[Danh sách sản phẩm và mã hàng KiotViet]]

## Quy tắc đối chiếu

1. Tìm ứng viên trong toàn bộ master, không chỉ tìm tên trùng nguyên văn. So mã hàng/barcode trước, sau đó hãng, model cốt lõi, các mã model nêu trong tên, thông số phân biệt, đơn vị/thuộc tính, tên gọi và mã nhà cung cấp. Chuẩn hóa hoa/thường, dấu, dấu câu, dấu gạch và khoảng trắng; không bỏ qua khác biệt model hay thông số quan trọng. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
2. Nếu mã/barcode trùng, hoặc hãng và model cốt lõi trùng và phần khác chỉ là cách viết/tên tương thích bổ sung, dùng mã và tên canonical của công ty. Chủ xác nhận vỏ Xigmatek XA20/XG20 và cách ghi XA20/XG20/XA22 là cùng mặt hàng, dùng SP002286. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
3. Không gộp khác biệt thực chất như model/generation, dung lượng, kích thước, kết nối, chuẩn, phiên bản, khu vực hoặc thuộc tính. Nếu có nhiều ứng viên hoặc khác biệt chưa rõ, hỏi chủ trước khi cấp mã mới. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
4. Trước khi kết luận không khớp, đối chiếu danh mục KiotViet mới nhất đã đồng bộ vào master qua kết nối API. Nếu API chưa đọc đủ dữ liệu hoặc bị lỗi, không coi mặt hàng là chắc chắn chưa có; để chờ xác minh. Khi đã xác nhận chưa có, giữ mã/tên nhà cung cấp; nếu phiếu không có mã, cấp mã duy nhất theo dạng HH.AI.<số tăng dần> và thêm hàng vào bản làm việc. [[Quy tắc đối chiếu mã hàng phiếu nhập]] Với mặt hàng đèn scan Canon 221/241/241D, các tên gần nhau như “Đèn máy Scan 241”, “Đèn Scan máy in Canon 221/241” và “Đèn Scan 241D” được xem là cùng mặt hàng; dùng mã công ty SP003318 làm mã chuẩn, không tạo mã mới cho khác biệt tên/model ghi thiếu hậu tố.

## Mã AI đã cấp

- `HH.AI.0001` — Keyboard Lenovo YOGA slim 7-13ACN05. Danh mục gốc có `SP019160` cho Lenovo Yoga Slim 7 12ACN05, khác số model; vì phiếu Trường An ghi 13ACN05 và không có mã nhà cung cấp, mã mới được cấp riêng. [[Danh sách sản phẩm và mã hàng KiotViet]] [[attachments/nhap-hang-victory/Laptop Truong An.xlsx]] [[Quy tắc đối chiếu mã hàng phiếu nhập]]

## Sản phẩm mới đã bổ sung

Mặt hàng mới chưa có mã trong danh mục gốc đã được thêm vào master cùng workbook nhập sản phẩm. Mã lấy từ phiếu nhà cung cấp hoặc cấp theo quy tắc HH.AI; đơn vị để trống khi phiếu không ghi. Dòng vỏ Xigmatek ghi thêm XA22 đã được hợp nhất về mã có sẵn SP002286 theo xác nhận của chủ. [[attachments/nhap-hang-victory/Cong ty TNHH Khanh Toan.xlsx]] [[attachments/nhap-hang-victory/Laptop Truong An.xlsx]]

- `HH.AI.0001` — Keyboard Lenovo YOGA slim 7-13ACN05 — ĐVT chưa có trên phiếu.
- `Nguon_Xigmatek_Nexx350` — Nguồn máy tính Xigmatek X - Power III Nexx 350 (250W,230v) — Chiếc.

## File làm việc và quy tắc đầu ra theo ngày

- Bản nguồn đã nhập: [[Danh sách sản phẩm và mã hàng KiotViet]]
- Master tích lũy, giữ danh mục qua nhiều ngày: `attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx`. Lịch 18:30 đọc trực tiếp danh sách hàng hóa qua kết nối KiotViet API, đồng bộ mã, tên, mã vạch và đơn vị mới/cập nhật vào master; chủ không cần gửi file danh sách hàng hóa hàng ngày. Không xóa dữ liệu cũ chỉ vì API không trả về trong một truy vấn.
- `attachments/nhap-hang-victory/MauFileSanPham.xlsx` là mẫu cấu trúc và mặc định: Loại hàng = Hàng hóa, Nhóm hàng(3 Cấp) = Vật tư, Giá bán = 0, Tồn kho = 0. Các cột sản phẩm cần điền gồm Mã hàng, Tên hàng, ĐVT; các cột khác để trống.
- Mỗi ngày tạo file đầu ra riêng chỉ chứa dữ liệu phát sinh trong ngày gửi phiếu. Ngày gửi tin phiếu trong nhóm Zalo quyết định ngày nhập hàng và ngày của file; không dùng ngày ghi trên chứng từ. Nếu xử lý muộn, vẫn phân phiếu theo ngày tin được gửi. Mỗi nhà cung cấp có file riêng; file danh sách sản phẩm ngày đó chỉ gồm sản phẩm mới từ các phiếu gửi trong ngày ấy và chưa có trong KiotViet/master trước khi xử lý. Không đưa phiếu, dòng hàng hoặc sản phẩm từ ngày khác vào file của ngày đó.
- Các file đầu ra trong ngày được gom thành `NhapHang_Victory_YYYY-MM-DD.zip` nếu có phiếu mới hợp lệ. Ngày không có phiếu mới thì không tạo ZIP và không gửi file.
- Các file phiếu theo nhà cung cấp và các ZIP theo ngày nằm trong `attachments/nhap-hang-victory/`.

Links to: Danh sách sản phẩm và mã hàng KiotViet, Quy tắc đối chiếu mã hàng phiếu nhập
Linked from: Danh sách sản phẩm và mã hàng KiotViet, Quy tắc đối chiếu mã hàng phiếu nhập