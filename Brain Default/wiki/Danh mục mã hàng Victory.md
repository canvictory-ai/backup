---
type: wiki
status: active
tags: [wiki, Victory, product-catalog, inventory-codes]
created: 2026-12-09
updated: 2026-12-19
source: [[Danh sách sản phẩm và mã hàng KiotViet]]
aliases: [danh mục mã hàng Victory, catalog KiotViet]
---

# Danh mục mã hàng Victory

Trang này là điểm tra cứu mã nội bộ khi đối chiếu phiếu bán/giao hàng của nhà cung cấp với danh mục KiotViet của Victory. Bản nhập ban đầu có 4.245 dòng hàng với các cột Loại hàng, Nhóm hàng(3 Cấp), Mã hàng, Mã vạch, Tên hàng và ĐVT; tất cả 4.245 mã trong bản nhập đều khác nhau. [[Danh sách sản phẩm và mã hàng KiotViet]]

Bản nguồn nguyên trạng được lưu tại [[Danh sách sản phẩm và mã hàng KiotViet]]. Bản làm việc để quản lý mã mới nằm tại `attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx`; khi thêm mã mới, chỉ cập nhật bản làm việc, không sửa bản nguồn. Thực tế tính đến 2026-12-09, sau khi hợp nhất một dòng trùng về mã SP002286, bản làm việc có 4.248 sản phẩm với mã duy nhất. [[attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx]] [[Danh sách sản phẩm và mã hàng KiotViet]]

## Quy tắc đối chiếu

1. Đồng bộ và tra danh mục KiotViet mới nhất trước khi chọn mã. So tên sản phẩm sau khi chuẩn hóa hoa/thường, dấu và dấu câu; ưu tiên mã KiotViet cả khi tên bị rút gọn/khác cách ghi nhưng nhận diện được cùng mặt hàng, hoặc biến thể có thể thay thế tương đương. Xét model, quy cách và khả năng thay thế; không gộp khác biệt thực chất như dung lượng, kích thước, kết nối, chuẩn, phiên bản hoặc khu vực nếu không tương đương. Nếu API lỗi hoặc không đọc đủ dữ liệu, để chờ xác minh. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
2. Nếu không có sản phẩm tên khớp trong KiotViet, dùng mã, tên và đơn vị ghi trên phiếu nhà cung cấp. Dùng mã nhà cung cấp khi không có mã KiotViet gần đúng hoặc biến thể thay thế tương đương. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
3. Nếu phiếu không có mã nhà cung cấp thì mới cấp mã nội bộ duy nhất dạng HH.AI.<số tăng dần>, sau khi xác nhận KiotViet không có tên sản phẩm khớp. Nếu phiếu có mã thì giữ mã đó khi không có tên khớp trong KiotViet. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
4. Các trường hợp chủ đã xác nhận cùng mặt hàng: vỏ Xigmatek XA20/XG20/XA22 dùng mã SP002286; đèn scan Canon 221/241/241D, gồm “Đèn máy Scan 241”, dùng mã SP003318.

## Mã AI đã cấp

- `HH.AI.0001` — Keyboard Lenovo YOGA slim 7-13ACN05. Danh mục gốc có `SP019160` cho Lenovo Yoga Slim 7 12ACN05, khác số model; vì phiếu Trường An ghi 13ACN05 và không có mã nhà cung cấp, mã mới được cấp riêng. [[Danh sách sản phẩm và mã hàng KiotViet]] [[attachments/nhap-hang-victory/Laptop Truong An.xlsx]] [[Quy tắc đối chiếu mã hàng phiếu nhập]]

## Sản phẩm mới đã bổ sung

Mặt hàng mới chưa có mã trong danh mục gốc đã được thêm vào master cùng workbook nhập sản phẩm. Mã lấy từ phiếu nhà cung cấp hoặc cấp theo quy tắc HH.AI; đơn vị để trống khi phiếu không ghi. Dòng vỏ Xigmatek ghi thêm XA22 đã được hợp nhất về mã có sẵn SP002286 theo xác nhận của chủ. [[attachments/nhap-hang-victory/Cong ty TNHH Khanh Toan.xlsx]] [[attachments/nhap-hang-victory/Laptop Truong An.xlsx]]

- `HH.AI.0001` — Keyboard Lenovo YOGA slim 7-13ACN05 — ĐVT chưa có trên phiếu.
- `Nguon_Xigmatek_Nexx350` — Nguồn máy tính Xigmatek X - Power III Nexx 350 (250W,230v) — Chiếc.

## File làm việc và quy tắc đầu ra theo ngày

- Bản nguồn đã nhập: [[Danh sách sản phẩm và mã hàng KiotViet]]
- Master tích lũy, giữ danh mục qua nhiều ngày: `attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx`. Lịch 18:30 đọc trực tiếp danh sách hàng hóa qua kết nối KiotViet API, đồng bộ mã, tên, mã vạch và đơn vị mới/cập nhật vào master; chủ không cần gửi file danh sách hàng hóa hàng ngày. Không xóa dữ liệu cũ chỉ vì API không trả về trong một truy vấn.
- `attachments/nhap-hang-victory/MauFileSanPham.xlsx` là mẫu cấu trúc và mặc định: Loại hàng = Hàng hóa, Nhóm hàng(3 Cấp) = Vật tư, Giá bán = 0, Tồn kho = 0. Sau khi đồng bộ KiotViet và cập nhật master, chỉ tạo DanhSachSanPham khi có hàng mới. Xóa toàn bộ dòng sản phẩm cũ có sẵn trong mẫu, chỉ giữ tiêu đề rồi ghi hàng mới của ngày; đọc lại để chắc chắn không còn hàng cũ. Điền Loại hàng, Nhóm hàng(3 Cấp), Mã hàng, Tên hàng và ĐVT; dùng Hàng hóa/Vật tư nếu KiotViet không có nhóm cụ thể. ĐVT để trống nếu cả chứng từ và KiotViet đều không có. [[attachments/nhap-hang-victory/MauFileSanPham.xlsx]]
- Mỗi ngày tạo file đầu ra riêng chỉ chứa dữ liệu phát sinh trong ngày gửi phiếu. Ngày gửi tin phiếu trong nhóm Zalo quyết định ngày nhập hàng và ngày của file; không dùng ngày ghi trên chứng từ. Nếu xử lý muộn, vẫn phân phiếu theo ngày tin được gửi. Mỗi nhà cung cấp có file riêng; **chỉ tạo file `DanhSachSanPham` của ngày đó khi có sản phẩm mới** chưa có trong KiotViet/master trước khi xử lý; nếu không có sản phẩm mới thì không tạo file `DanhSachSanPham`. Không đưa phiếu, dòng hàng hoặc sản phẩm từ ngày khác vào file của ngày đó.

- Khi đọc nhóm, chỉ dùng ảnh và file đính kèm làm nguồn dữ liệu phiếu; bỏ qua tin nhắn trao đổi dạng chữ. Dùng ngày gửi ảnh/file để xếp ngày nhập. Tổng hợp mọi ảnh/tệp thành file nhập theo nhà cung cấp; không tạo bảng DoiChieu riêng và không loại chứng từ vì còn thiếu trường phụ. Trường không có hoặc không đọc được thì để trống, không suy đoán.
- Mọi phiếu gửi vào nhóm đều được nhập theo ngày gửi, kể cả hóa đơn chưa phát hành hoặc hàng chưa giao. Dùng thông tin trên phiếu để đặt tên nhà cung cấp; nếu không xác định được thì tạo file NCC1, NCC2... theo thứ tự phát hiện. Thiếu số hóa đơn không phải lý do loại phiếu.
- Giá nhập gồm VAT khi chứng từ tách thuế; file nhập giữ nguyên số lượng, đơn giá, giảm giá và thông tin dòng đọc được trên nguồn.
- Các file đầu ra trong ngày được gom thành `NhapHang_Victory_YYYY-MM-DD.zip` nếu có phiếu mới hợp lệ. Ngày không có phiếu mới thì không tạo ZIP và không gửi file.
- Các file phiếu theo nhà cung cấp và các ZIP theo ngày nằm trong `attachments/nhap-hang-victory/`.

Links to: Danh sách sản phẩm và mã hàng KiotViet, Quy tắc đối chiếu mã hàng phiếu nhập
Linked from: Danh sách sản phẩm và mã hàng KiotViet, Quy tắc đối chiếu mã hàng phiếu nhập
