# Wiki Log

Nhật ký thời gian (append-only). Mỗi entry: `## [YYYY-MM-DD] loại | tiêu đề` (loại: init/ingest/update/query/lint/migrate).


## [2026-12-06] migrate | Chuyển tri thức kỹ thuật và Victory cho Luna

Sao chép các trang Wiki, nguồn tham chiếu, ghi nhớ thanh toán công ty và ảnh QR liên quan trực tiếp đến phạm vi hỗ trợ của Luna từ Brain Default. Giữ nguyên hồ sơ Luna hiện tại của brain đích và cập nhật liên kết trang phạm vi cài đặt sang slug hiện hành.

## [2026-12-06] migrate | Đồng bộ tri thức Luna từ Brain Default

Đã đối chiếu hai brain và bổ sung toàn bộ Wiki kỹ thuật, nguồn hãng được các trang kỹ thuật dẫn tới, trang phạm vi Zalo, các facts lâu dài riêng của Luna và tài liệu Victory. Không nhập nhật ký chạy hoặc bản ghi hội thoại nguyên văn; các quy tắc cũ đã bị thu hồi về báo giá và xử lý đơn không được khôi phục. Hồ sơ Luna được đồng bộ reasoning, avatar, tags và quy tắc gửi QR.

## [2026-12-06] update | Hoàn thiện tham chiếu sau đồng bộ Luna

Bổ sung hai tài liệu hãng cho ghi chú HP M404dn và Canon LBP3500; cập nhật quy cách vật tư HP theo khu vực, chuyển các liên kết vai Luna sang slug hiện tại, và bỏ liên kết đến nhật ký chat/lô nghiên cứu không chuyển. Đã rà Wiki: 690 trang, 20 nguồn, không còn broken link.

## [2026-12-06] ingest | Học cấu hình router Ruijie/Reyee

Đối chiếu hướng dẫn chính thức Ruijie Reyee cho RG-EW1200G PRO, RG-EW300N và tài liệu triển khai Reyee EG; tạo hai trang nguồn và một quy trình cấu hình nền tảng có phân biệt dòng RG-EW/RG-EG, WAN, Wi-Fi, kiểm tra lỗi và giới hạn theo model. Gắn liên kết hướng dẫn vào hồ sơ Luna.

## [2026-12-06] ingest | Nghiên cứu 30 mục thiết bị công nghệ

Rà độ phủ Wiki (693 trang; mạnh về Brother/Epson/Canon/Xprinter/Pantum và router TP-Link). Bổ sung 30 mục riêng về Epson L3250/L3251 E-5 đến E-11, Dell ePSA/Windows, Hikvision/Reolink, Archer AX55/WAN, Synology DSM/storage và APC UPS. Tạo 6 trang nguồn hãng, một trang tổng hợp, cập nhật wiki/index.md; ghi phạm vi model/firmware và điểm chưa xác minh trực tiếp.

## [2026-12-07] ingest | Nghiên cứu 30 mục thiết bị công nghệ

Rà wiki/index.md, wiki/log.md và bài nghiên cứu ngày 2026-12-06; loại trừ các mã và triệu chứng đã học về Epson L3250/L3251, Dell/Windows, Hikvision/Reolink, Archer AX55, Synology DSM và APC UPS. Đối chiếu 30 mục mới bằng tài liệu chính hãng: 8 mã HP Smart Tank 6000/7000/7300, 8 mã đèn Lenovo ThinkPad X13 Detachable Gen 1, 7 triệu chứng Reolink và 7 trạng thái LED UniFi. Tạo 4 trang nguồn và trang nghiên cứu, cập nhật wiki/index.md. Không xác minh trực tiếp thiết bị thực tế; đã ghi phạm vi model, giới hạn và các bước cần kỹ thuật viên.

## [2026-12-07] ingest | Nghiên cứu 30 mã chẩn đoán Lexmark MX521

Rà Wiki, kết quả lượt phụ thuộc và nghiên cứu 30 mục cùng ngày; xác nhận nhóm Lexmark MX521 và 30 mã chọn từ ba nhóm 121, 128, 133 chưa có trong Wiki. Đối chiếu bảng lỗi phần cứng trong Service Manual Lexmark tháng 11/2026 cho MX521 và các model cùng nền tảng; tạo trang nguồn và trang tổng hợp, cập nhật wiki/index.md. Ghi rõ đây là chẩn đoán service, không xác nhận mã luôn hiển thị cho người dùng; hướng dẫn không tự mở máy và chuyển kỹ thuật viên.

## [2026-12-07] ingest | Nghiên cứu 30 lỗi Zebra ZT411/ZT421

Rà Wiki trước, xác nhận chưa có mục Zebra ZT411/ZT421; đối chiếu User Guide chính hãng bản 2026-12-03 và chắt lọc 30 cảnh báo/triệu chứng cùng bước xử lý an toàn về media, ribbon, đầu in, chất lượng bản in và kết nối. Tạo trang nguồn và trang lỗi theo model, cập nhật báo cáo nghiên cứu và wiki/index.md. Chưa kiểm tra trực tiếp phần cứng; RFID/cutter linerless còn thiếu biến thể theo option, được chuyển thành nhóm nghiên cứu tiếp.

## [2026-12-08] ingest | Nghiên cứu 30 mã lỗi cài đặt và nâng cấp Windows

Rà Wiki xác nhận phần Windows mới có hướng dẫn chung và liên kết tài liệu hãng, chưa có chắt lọc theo mã. Đối chiếu 30 mã/biến thể trong bảng Microsoft Support cho Windows 10/11 và tài liệu Microsoft Learn về result code, extend code, phase và log. Tạo trang nguồn và bài tổng hợp, bổ sung liên kết từ trang hướng dẫn Windows, cập nhật wiki/index.md. Mục còn thiếu: phân rã SetupDiag theo build, mã theo model/driver cụ thể và kiểm tra thực tế từng máy; hướng thay đổi phân vùng/firmware yêu cầu backup, model và xác minh tại chỗ.

## [2026-12-09] ingest | Danh mục sản phẩm và mã hàng KiotViet

Nhập 4.245 sản phẩm và 6 cột từ Excel vào source Markdown; sao chép workbook thành danh mục làm việc. Không thấy mã trùng trong bản nhập. Tạo trang [[Danh mục mã hàng Victory]] và nguồn [[Quy tắc đối chiếu mã hàng phiếu nhập]]. Đối chiếu phiếu đã có, áp mã công ty cho sản phẩm khớp, giữ mã nhà cung cấp khi khác, cấp `HH.AI.0001` cho biến thể Lenovo 13ACN05 vì danh mục chỉ có 12ACN05; cập nhật file phiếu và checkpoint.

## [2026-12-09] update | Lưu mẫu nhập sản phẩm và bổ sung mã mới

Lưu mẫu Excel trống của người dùng thành workbook mẫu và tạo workbook tích lũy sản phẩm mới. Cập nhật master lên 4.248 mã duy nhất, trong đó hai mã nhà cung cấp mới được thêm; ghi ba sản phẩm mới vào workbook nhập sản phẩm, chỉ điền mã hàng, tên hàng và đơn vị tính. Cập nhật lịch kiểm tra nhóm Nhập hàng VICTORY mỗi giờ để tự đối chiếu master và cập nhật hai workbook khi có sản phẩm mới.

## [2026-12-09] update | Thiết lập giá trị mặc định cho file sản phẩm

Đặt Loại hàng = Hàng hóa, Nhóm hàng(3 Cấp) = Vật tư, Giá bán = 0 và Tồn kho = 0 cho các dòng hiện có trong MauFileSanPham.xlsx. Cập nhật lịch theo dõi mỗi giờ để áp dụng bốn giá trị này cho mọi sản phẩm mới được thêm sau này.

## [2026-12-09] update | Gửi workbook phiếu nhập vào nhóm Zalo mỗi ngày

Đổi lịch theo dõi nhóm Nhập hàng VICTORY từ mỗi giờ sang 17:00 hằng ngày. Sau khi cập nhật, gửi MauFileSanPham.xlsx và các workbook của nhà cung cấp có phiếu mới trong ngày vào đúng nhóm; không gửi các file master/template hay workbook của nhà cung cấp không phát sinh. Cấp quyền gửi file Zalo cho lịch theo phạm vi người dùng yêu cầu.

## [2026-12-09] update | Chỉ gửi file khi có phiếu mới

Điều chỉnh lịch 17:00: nếu ngày đó không có phiếu mới hợp lệ thì không gửi file vào nhóm Zalo. Nếu có ít nhất một phiếu mới, mới gửi MauFileSanPham.xlsx và workbook của các nhà cung cấp phát sinh phiếu mới trong ngày.

## [2026-12-09] update | Gửi bộ file nhập hàng dưới dạng ZIP theo ngày

Cập nhật lịch 17:00: khi có ít nhất một phiếu mới hợp lệ, gom MauFileSanPham.xlsx và các workbook nhà cung cấp phát sinh vào thư mục NhapHang_Victory_YYYY-MM-DD, nén thành ZIP và gửi duy nhất gói ZIP vào nhóm. Ngày không có phiếu mới thì không tạo gói và không gửi file.

## [2026-12-09] update | Tiếp tục cấp mã cho mặt hàng mới sau đối chiếu master

Theo chỉnh hướng của chủ, danh sách KiotViet cập nhật trước 17:00 dùng để nhận diện mã nhân viên đã tạo. Nếu sau khi cập nhật master, mặt hàng trên phiếu vẫn chưa có mã nội bộ tương ứng, tiếp tục quy tắc hiện hành: dùng mã nhà cung cấp nếu phiếu có; nếu không có thì cấp HH.AI tuần tự, cập nhật master và workbook sản phẩm. Cập nhật lịch chạy 17:00 theo quy tắc này.

## [2026-12-09] update | Hợp nhất cách ghi vỏ Xigmatek về mã có sẵn

Chủ xác nhận Vỏ cây máy tính Xigmatek XA20/XG20 và cách ghi XA20/XG20/XA22 là cùng mặt hàng. Sửa dòng phiếu Khánh Toàn về mã/tên công ty SP002286; gỡ mã trùng khỏi workbook sản phẩm và master; lưu alias trong checkpoint; cập nhật cách so model trong lịch 18:30. Mã trên KiotViet thực tế không bị chỉnh sửa bởi thao tác này.

## [2026-12-09] update | Áp dụng đối chiếu theo model cốt lõi cho toàn danh mục

Mở rộng quy tắc từ trường hợp Xigmatek sang mọi mặt hàng: tìm ứng viên trên toàn master; so mã/barcode, hãng, model cốt lõi, thuộc tính và thông số; chuẩn hóa khác biệt trình bày nhưng giữ khác biệt thực chất. Dùng mã công ty khi khớp rõ, hỏi chủ khi nhiều ứng viên hoặc chưa rõ, và chỉ cấp mã cho sản phẩm mới đã đối chiếu. Cập nhật lịch 18:30.

## [2026-12-09] ingest | Nghiên cứu 30 mục ThinkPad T14 Gen 4/P14s Gen 4

Rà Wiki và các lượt nghiên cứu 06-08/12; chưa có trang cho ThinkPad T14 Gen 4/P14s Gen 4. Đối chiếu Hardware Maintenance Manual Lenovo đúng machine type 21HD/21HE/21K3/21K4 và 21HF/21HG/21K5/21K6; chắt lọc 19 mã POST, 3 thông báo nguồn/nhiệt, SmartBeep, chẩn đoán UEFI, màn hình đen, tự phục hồi BIOS và kiểm tra treo máy. Tạo trang model, nguồn hãng và báo cáo 30 mục; cập nhật wiki/index.md. Còn thiếu: xác nhận machine type/CPU trên thiết bị thực tế, kiểm tra phần cứng và quy trình service FRU do kỹ thuật viên thực hiện.
… [đã đọc dòng 1-80 trên tổng 168. Đọc tiếp: gọi lại với offset=81]

## [2026-12-10] update | Đồng bộ mã hàng mới SP019163 từ KiotViet

Đối chiếu file danh sách hàng mới do chủ cung cấp; bổ sung SP019163, Cụm trống Pantum O3012D/6702DW/7102DW/3302DW DR412 INKNET, vào master. Không đưa vào MauFileSanPham.xlsx vì mã đã có trong KiotViet. Ghi checkpoint để xử lý lặp an toàn. SP019104 có tên gần giống DR412-DL410, nhưng giữ tách riêng do khác mô tả nhãn và model tương thích; cần rà lại nếu chủ xác nhận chúng cùng một vật tư.

## [2026-12-10] ingest | Bổ sung 30 mục Zebra RFID và cutter linerless

Rà Wiki và báo cáo Zebra ngày 2026-12-07; tập trung đúng phần còn thiếu đã được ghi nhận. Đối chiếu User Guide chính hãng ZT411/ZT421, bổ sung 15 mục RFID và 15 mục linerless cutter, tạo trang chẩn đoán chi tiết và báo cáo ngày 10/12. Cập nhật nguồn Zebra, gắn trang mới vào bài lỗi model và wiki/index.md. Độ xác minh cao theo tài liệu cho đúng option; chưa kiểm tra máy thực tế. Còn cần xác nhận kit/firmware/serial/region và khác biệt phần cứng từng biến thể trước khi chỉ dẫn thao tác tại chỗ.
## [2026-12-11] ingest | Nghiên cứu 30 mục Google Nest Wifi và macOS

Rà catalog và các lượt nghiên cứu gần nhất, chọn hai chủ đề chưa có trong catalog: trạng thái đèn/kết nối Google Nest Wifi và dấu hiệu khởi động macOS. Đối chiếu 15 mục Nest Wifi theo đời router/point và 15 mục Mac theo tài liệu Google/Apple chính hãng; phân biệt Nest Wifi Pro, Nest Wifi, Google Wifi, Apple silicon và Intel. Tạo hai trang nguồn và báo cáo 30 mục, cập nhật wiki/index.md. Xác minh theo tài liệu hãng, chưa thử thiết bị thực; ghi rõ bước có rủi ro dữ liệu/firmware cần model và backup trước khi hướng dẫn.

## [2026-12-12] ingest | tự học từ chat

Đã tạo:
- [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]]

## [2026-12-12] ingest | Nghiên cứu 30 mục Synology DSM/NAS

Rà Wiki và lượt nghiên cứu ngày 06/12: đã có hướng dẫn NAS và nhóm lỗi cơ bản, bổ sung phần vận hành DSM 7 series còn thiếu theo tài liệu Synology Knowledge Center. Chắt lọc 30 mục lưu trữ/pool, system partition, SMART/scrubbing, Hyper Backup, SMB/LAN, đăng nhập và bảo mật; cập nhật trang nguồn Synology, tạo báo cáo riêng và wiki/index.md. Độ xác minh cao theo tài liệu hãng, chưa thử NAS thực tế; còn thiếu phân biệt theo model DS, phiên bản DSM cụ thể, danh sách ổ tương thích và từng loại đích backup.

## [2026-12-13] ingest | tự học từ chat

Đã tạo:
- [[Tính đơn giá nhập kho khi hóa đơn tách thuế GTGT]]
## [2026-12-13] update | Bổ sung quy tắc chứng từ nhập hàng

Cập nhật quy trình nhập hàng: nhận mọi phiếu theo ngày gửi kể cả hóa đơn chưa phát hành/chưa giao; nhận diện nhà cung cấp bằng địa chỉ hoặc mã số thuế; nếu không có dữ liệu nhận diện thì dùng tên file NCC1, NCC2...; không yêu cầu số hóa đơn khi chủ đã xác nhận không cần; giá nhập bao gồm VAT và phải rà từng dòng/tổng tiền trước khi báo cáo. Đồng bộ quy tắc vào checkpoint của lịch theo dõi. [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]]
## [2026-12-13] ingest | Danh sách nhà cung cấp KiotViet

Chuyển workbook người dùng gửi thành source Markdown với 275 dòng nhà cung cấp và các trường mã, tên, địa chỉ, mã số thuế, điện thoại. Tạo trang tra cứu nhà cung cấp, cập nhật wiki index, checkpoint và quy trình lịch 18:30 để đối chiếu theo địa chỉ/mã số thuế; không tự đoán tên khi không có dữ liệu nhận diện. [[Danh sách nhà cung cấp Victory]] [[Danh sách nhà cung cấp KiotViet]]

## [2026-12-13] ingest | Nghiên cứu 30 mục Eaton 5E Gen 2 UPS

Rà Wiki: UPS đã có hướng dẫn tổng quát và nhóm APC, chưa có lượt riêng Eaton 5E Gen 2. Đối chiếu 30 trạng thái, cảnh báo, thao tác vận hành/lắp đặt/nghiệm thu theo Advanced User Guide Eaton; tạo nguồn chính hãng, trang model và báo cáo nghiên cứu, cập nhật wiki/index.md. Xác minh cao theo manual đúng phạm vi model ghi rõ, chưa thử UPS thực tế. Bảng lỗi có điểm gộp quá tải/lỗi pin; để lại xác minh theo LCD/model trước kết luận. Chuyển lượt sau sang camera/đầu ghi hoặc model máy tính còn mỏng.
## [2026-12-14] update | Chỉ dùng ảnh và file đính kèm khi đọc phiếu nhập

Theo yêu cầu của người dùng, cập nhật quy trình để chỉ trích xuất dữ liệu từ ảnh/file gửi trong nhóm Nhập hàng VICTORY, bỏ qua tin nhắn trao đổi dạng chữ trong nhóm. Dùng thời điểm gửi tệp làm ngày phân loại; dữ kiện mờ/cắt/thiếu phải đánh dấu chưa xác minh, không suy đoán. Đồng bộ checkpoint cho lịch tự động. [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]]
## [2026-12-14] ingest | Mẫu file trả hàng nhập nhà cung cấp

Đã thay workbook do AI tạo bằng mẫu Excel người dùng gửi, giữ nguyên tám cột mẫu; chuyển cấu trúc thành source Markdown và tạo trang hướng dẫn. Cập nhật quy trình cuối ngày: nếu có chứng từ trả hàng trong ảnh/file, tạo workbook riêng theo nhà cung cấp từ mẫu, dùng cùng quy tắc đối chiếu nhà cung cấp/mã hàng/VAT, cập nhật sản phẩm mới vào master và file sản phẩm ngày, báo cáo tiền trả tách khỏi tiền nhập. [[Mẫu phiếu trả hàng nhập Victory]] [[MauFileTraHangNhap]]
## [2026-12-14] update | Giá trả lại lấy theo ảnh phiếu trong nhóm

Theo yêu cầu của người dùng, cột Giá trả lại trong workbook trả hàng phải theo đúng giá trên ảnh/file phiếu gửi nhóm, không thay bằng giá phiếu nhập gốc. Cột Giá nhập chỉ lấy từ chứng từ trả nếu ghi; nếu thiếu thì tra phiếu nhập gốc khi có. Quy tắc VAT đã thống nhất vẫn áp dụng nếu ảnh tách thuế. Đồng bộ checkpoint. [[Mẫu phiếu trả hàng nhập Victory]]


## [2026-12-14] update | Xác minh ảnh/file còn truy cập trước khi lập phiếu

Theo yêu cầu người dùng, trước khi đưa từng ảnh/file vào workbook, xác minh lại có thể truy xuất từ Zalo hiện tại. Không dùng riêng lịch sử/cache đã lưu làm bằng chứng ảnh còn hoạt động; ảnh không truy xuất lại được thì loại khỏi file và tổng tiền, ghi nhận mã tin để đối soát. Đồng bộ vào checkpoint theo dõi. [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]] [[attachments/nhap-hang-victory/checkpoint.json]]

## [2026-12-14] ingest | Nghiên cứu 30 thông báo lỗi Brother MFC-L5915DW

Rà trang model: trước lượt này chỉ có ghi chú cảnh báo chung và liên kết nội dung nhóm, chưa có bảng chi tiết 30 thông báo. Đối chiếu bảng Error and Maintenance Messages cùng hướng dẫn kẹt giấy chính hãng áp dụng MFC-L5915DW; tạo trang nguồn, tổng hợp 30 mục, cập nhật trang model và wiki index. Xác minh cao theo guide đúng model/family, chưa thử nghiệm máy thực tế. Giữ nguyên dấu ##, chưa giải mã mã service; thao tác cụm sấy cần chú ý bề mặt nóng. Lượt sau chuyển sang model máy tính hoặc camera còn mỏng. [[Brother MFC-L5915DW - tra cứu lỗi theo model]] [[Nguồn Brother MFC-L5915DW - User Guide lỗi và kẹt giấy]] [[Nghiên cứu Brother MFC-L5915DW - 30 thông báo lỗi và xử lý - 2026-12-14]]

## [2026-12-15] ingest | Nghiên cứu 30 triệu chứng Epson ET-3850

Rà Wiki: chưa có trang ET-3850 riêng, các Epson khác dùng guide riêng nên không suy rộng. Đối chiếu User's Guide/FAQ Epson đúng model, tạo trang nguồn và 30 mục về mạng, nạp giấy/ADF, in/chất lượng, copy/scan và LCD/firmware; cập nhật trang model và wiki index. Xác minh cao theo hướng dẫn hãng, chưa kiểm tra máy thực tế; chưa có mã service nội bộ và firmware/khu vực cụ thể. Đánh dấu đủ độ phủ cho bộ 30 triệu chứng cơ bản theo nguồn hiện có; lượt kế tiếp chuyển sang camera hoặc máy tính còn mỏng. [[Epson ET-3850 - chẩn đoán 30 triệu chứng và thao tác]] [[Nguồn Epson ET-3850 User's Guide]] [[Nghiên cứu thiết bị công nghệ - 30 mục Epson ET-3850 - 2026-12-15]]

## [2026-12-16] ingest | Nghiên cứu 30 mục Hikvision NVR

Rà Wiki, loại trừ bốn nhánh DVR/NVR cơ bản đã có; đối chiếu manual Hikvision NVR V5.04.000 (UD39811B-A, 2025) và hai bài hỗ trợ chính hãng. Chắt lọc 30 mục về luồng camera, mạng, PTZ, âm thanh, ghi hình/phát lại, sự kiện và lưu trữ. Tạo trang nguồn và báo cáo, cập nhật wiki/index.md. Chưa xác minh trên thiết bị thực; chưa gán độ phủ đủ cho model NVR cụ thể vì manual không nêu model duy nhất.

## [2026-12-17] ingest | Nghiên cứu 30 mục Reolink RLC-811A

Rà độ phủ camera trong Wiki: đã có tri thức chung camera IP, Reolink và Hikvision NVR nhưng chưa có trang chuyên model RLC-811A. Đối chiếu hub hỗ trợ/FAQ và tài liệu hãng đúng model, tạo 30 mục theo nguồn/lắp đặt, ảnh/zoom/ban đêm, phát hiện/thông báo, ghi hình/tích hợp và firmware. Tạo trang nguồn, trang chẩn đoán model, báo cáo nghiên cứu; cập nhật trang camera tổng quát và wiki/index.md. Ghi rõ hai hardware version và khác biệt dung lượng microSD 256GB/512GB giữa FAQ và spec; chưa xác minh trực tiếp trên thiết bị. Chuyển lượt kế tiếp sang ThinkPad X13 Detachable Gen 1.

## [2026-12-19] update | Cập nhật quy tắc nhập hàng và trạng thái chuyển giao CSKH

Cập nhật [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]] (giá không ghi trên phiếu để `0`, không cộng nợ cũ; chống trùng cả trong ngày lẫn liên ngày kể cả Đơn đặt hàng vs Phiếu xuất kho), [[Danh mục mã hàng Victory]] (chỉ tạo `DanhSachSanPham` khi có sản phẩm mới), [[Phạm vi công việc của bot Luna trên Zalo]] và `wiki/index.md`. Đã ghi rõ thực tế tính đến 22:06 ngày 19/12/2026: việc sửa 2 file hồ sơ `agents/cskh.md`, `agents/luna-vu---ho-tro-ky-thuat-zalo.md` (do `javis_improve` chặn ở phiên cộng sự) và phân luồng nhóm Zalo còn chờ chủ áp dụng. Đã đính chính gói nhập hàng 19/12 (loại phiếu trùng ITH `DB-2026-0222` 12.096.000đ, tổng còn 5.460.000đ).

## [2026-12-19] ingest | Nghiên cứu 30 mã lỗi ThinkPad X13 Detachable Gen 1

Rà Wiki và báo cáo 07/12: 8 mã LED của đúng model đã có, nên không lặp. Đối chiếu Lenovo Hardware Maintenance Manual SG10957 (bản đầu 06/2026, cập nhật 23/09/2026); bổ sung 19 mã POST, 3 mã LED còn lại 0281/0287/0288 và 8 triệu chứng chẩn đoán an toàn. Tạo trang tổng hợp model, trang nguồn HMM và báo cáo; cập nhật trang nguồn mã đèn, wiki/index.md. Xác minh cao theo manual đúng model, chưa kiểm tra máy thực tế; thao tác tháo/thay linh kiện thuộc đơn vị dịch vụ. Đã đủ độ phủ ban đầu theo HMM. Lượt kế tiếp luân phiên sang máy in; ứng viên chưa có trang riêng: HP Color LaserJet Pro M255dw. [[ThinkPad X13 Detachable Gen 1 - 30 mã lỗi và chẩn đoán]] [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - HMM chẩn đoán phần cứng]] [[Nghiên cứu thiết bị công nghệ - ThinkPad X13 Detachable Gen 1 - 30 mục - 2026-12-19]]

## [2026-12-22] ingest | tự học từ chat

Đã tạo:
- [[Chọn công cụ theo mức tối thiểu để hoàn thành nhiệm vụ]]

## [2026-12-22] vận hành | Chốt mốc số báo giá VIC-177-2026
… [đã đọc dòng 81-160 trên tổng 168. Đọc tiếp: gọi lại với offset=161]

- Cập nhật số gần nhất đã xác minh thành VIC-177-2026, số tiếp theo VIC-178-2026; không lấp các số khuyết theo yêu cầu người dùng. [[Sổ Theo Dõi Số Văn Bản Victory]]
## [2026-12-23] ingest | Nghiên cứu 30 mục HP Color LaserJet Pro M255dw

Đối chiếu User Guide và Reference Guide chính hãng cho dòng M255-M256; tạo 30 mục về kẹt giấy, hộp mực/chất lượng in, mạng LAN, Wi-Fi và Wi-Fi Direct, cùng trang nguồn và báo cáo lượt. Cập nhật wiki/index.md. Chưa kiểm tra máy thực tế; firmware, khu vực và revision thiết bị cụ thể chưa xác minh. Lượt kế tiếp luân phiên sang camera/đầu ghi, chọn model chưa có trang chuyên biệt. [[HP Color LaserJet Pro M255dw - 30 mục lỗi và chẩn đoán]] [[Nguồn HP Color LaserJet Pro M255-M256 User Guide]] [[Nghiên cứu thiết bị công nghệ - HP Color LaserJet Pro M255dw - 30 mục - 2026-12-23]]
## [2026-12-24] ingest | Nghiên cứu 30 mục Reolink Duo 3 PoE

Rà nhật ký: lượt gần nhất là HP Color LaserJet Pro M255dw ngày 23/12; luân phiên sang camera và chọn Duo 3 PoE, chưa có trang chuyên model. Đối chiếu hub hỗ trợ, thông số và hướng dẫn chính hãng; tạo trang nguồn, trang chẩn đoán 30 mục và báo cáo; cập nhật wiki/index.md. Xác minh theo tài liệu hãng, chưa thử máy thực tế. Còn thiếu hardware version/firmware của thiết bị cụ thể, mã service riêng và ma trận tương thích NVR đầy đủ. Lượt kế tiếp: máy tính, chọn model chưa có nghiên cứu chuyên biệt. [[Reolink Duo 3 PoE - chẩn đoán 30 mục]] [[Nguồn hãng Reolink Duo 3 PoE - hỗ trợ và thông số]] [[Nghiên cứu thiết bị công nghệ - Reolink Duo 3 PoE - 30 mục - 2026-12-24]]

## [2026-12-25] ingest | Nghiên cứu 30 mục ThinkPad T14 Gen 5

Rà bàn giao và nhật ký; sau Reolink Duo 3 PoE ngày 24/12, luân phiên sang máy tính. Đối chiếu HMM Lenovo 2025-2026 và User Guide; hoàn thành 30 mục gồm 19 mã POST, 3 thông báo pin/nhiệt và 8 quy trình/triệu chứng. Tạo nguồn hãng, trang model và báo cáo; cập nhật wiki/index.md. Phạm vi T14 Gen 5 Intel 21ML/21MM và AMD 21MC/21MD; xác minh theo tài liệu, chưa kiểm tra máy thực tế. Tháo máy/thay FRU chuyển kỹ thuật viên; khác biệt firmware/cấu hình của máy thực tế chưa xác minh. Lượt kế tiếp: máy in, chọn model Wiki còn mỏng hoặc chưa có nghiên cứu chuyên biệt. [[ThinkPad T14 Gen 5 - 30 mục lỗi và chẩn đoán]] [[Nguồn Lenovo ThinkPad T14 Gen 5 - HMM và hướng dẫn người dùng]] [[Nghiên cứu thiết bị công nghệ - ThinkPad T14 Gen 5 - 30 mục - 2026-12-25]]
## [2026-12-26] quy trình | Chuẩn hóa nguồn mẫu, vai trò giao dịch và sổ số
- Chốt tệp mẫu hiện hành đã duyệt là nguồn chuẩn duy nhất về bố cục/định dạng; Wiki và skill chỉ hướng dẫn điền.
- Bổ sung bước chốt vai trò mua/bán từ chứng từ và yêu cầu rõ của người dùng, kiểm tra vai trò xuyên suốt bộ hồ sơ.
- Bổ sung đối chiếu số với cả sổ và hồ sơ đã phát hành; khi lệch phải rà file thực tế, hòa giải sổ rồi mới cấp số tiếp theo.
- Sổ ghi nhận HĐKT/2026-37/VIC-HTR và BBBGNT/2026-108/VIC-NHA là số gần nhất đã phát hành; số kế tiếp tương ứng 38 và 109.
[[Quy Trình Chuẩn Hóa Hồ Sơ Victory]] [[Sổ Theo Dõi Số Văn Bản Victory]]

## [2026-12-26] vận hành | Gộp nguyên tắc báo giá và cập nhật số kế tiếp

- Skill báo giá dẫn chiếu nguyên tắc điều phối duy nhất trong Wiki để tránh lặp.
- Cập nhật sổ: VIC-181-2026 là số lớn nhất đã phát hành; số tiếp theo VIC-182-2026; bỏ qua số khuyết theo yêu cầu người dùng. [[Sổ Theo Dõi Số Văn Bản Victory]]

## [2026-12-26] quy tắc | Bỏ qua số văn bản bị khuyết
- Quy tắc mới: trong từng dãy, lấy số lớn nhất hiện đã cấp rồi tăng 1; bỏ qua khoảng khuyết/số bị xóa/bỏ sót, không lấp lại và không truy nguyên. [[Quy Trình Chuẩn Hóa Hồ Sơ Victory]] [[Sổ Theo Dõi Số Văn Bản Victory]]

## [2026-12-26] quy trình | Gom quy tắc chung về một trang Wiki
- Đặt [[Quy Trình Chuẩn Hóa Hồ Sơ Victory]] làm nơi duy nhất ghi quy tắc chung. Skill và memory rút còn liên kết; quy tắc riêng từng loại chứng từ vẫn ở trang chuyên biệt. Cập nhật quy tắc lấy số lớn nhất hiện cấp cộng 1.

## [2026-12-26] ingest | Nghiên cứu 30 mục HP LaserJet M209dw

Rà nhật ký: sau ThinkPad T14 Gen 5 ngày 25/12, luân phiên sang máy in; chọn M209dw vì chưa thấy nghiên cứu chuyên model. Đối chiếu tài liệu HP dòng M207-M212 về đèn, giấy, chất lượng in, kết nối Wi-Fi, báo cáo và cartridge; tạo trang nguồn, trang model 30 mục và báo cáo lượt; cập nhật wiki/index.md. Xác minh theo tài liệu hãng dùng chung dòng, chưa thử máy thực tế. Còn thiếu SKU/khu vực, firmware, cartridge và mã service của máy cụ thể; thao tác đáy máy/firmware cần đúng điều kiện an toàn. Lượt kế tiếp: camera hoặc đầu ghi, chọn model chưa có trang chuyên biệt. [[HP LaserJet M209dw - 30 mục lỗi và chẩn đoán]] [[Nguồn HP LaserJet M207-M212 - hướng dẫn và xử lý]] [[Nghiên cứu thiết bị công nghệ - HP LaserJet M209dw - 30 mục - 2026-12-26]]

## [2026-12-27] vận hành | Lập biên bản bàn giao Smart Shirts Hải Hậu

Lập riêng BBBGNT/2026-113 cho dịch vụ sửa máy in Zebra ZT231 theo ảnh người dùng cung cấp và BBBGNT/2026-114 cho hóa đơn 1C26TYY/00000123 gồm 23 dòng hàng. Địa chỉ và MST bên nhận khớp danh mục khách hàng; đại diện bên nhận để trống do chưa có căn cứ. Số tiếp theo 115. [[Sổ Theo Dõi Số Văn Bản Victory]] [[bien-ban/Bien ban ban giao BBBGNT 2026-113 VIC-SSH Smart Shirts Hai Hau Zebra ZT231]] [[bien-ban/Bien ban ban giao BBBGNT 2026-114 VIC-SSH Smart Shirts Hai Hau hoa don 00000123]]


## [2026-12-27] ingest | Nghiên cứu 30 mục Reolink TrackMix PoE

Sau HP LaserJet M209dw ngày 26/12, luân phiên sang camera và chọn TrackMix PoE vì chưa có trang chuyên model. Đối chiếu Support Hub, User Manual và FAQ hãng; tạo nguồn, trang 30 mục và báo cáo, cập nhật wiki/index.md. Xác minh theo tài liệu, chưa thử thiết bị thực tế. Hub có khối thông số không đồng nhất về Auto Tracking/tốc độ PTZ và firmware phụ thuộc hardware version; chưa xác minh revision/firmware cụ thể, mã service và ma trận NVR/Hub đầy đủ. Lượt kế tiếp chuyển sang máy tính, chọn model chưa có trang chuyên hoặc còn mỏng, tránh lặp ThinkPad T14 Gen 5 và X13 Detachable Gen 1. [[Reolink TrackMix PoE - 30 mục lỗi và chẩn đoán]] [[Nguồn hãng Reolink TrackMix PoE - hỗ trợ và FAQ]] [[Nghiên cứu thiết bị công nghệ - Reolink TrackMix PoE - 30 mục - 2026-12-27]]

## [2026-12-28] vận hành | Lập biên bản bàn giao Artiverse Apparel

Lập BBBGNT/2026-115/VIC-AAP theo đơn hàng KH001320 và hóa đơn HD041917: máy quét mã vạch 2D Honeywell 1472GHD (mã 66221274), số lượng 1 cái. Dùng địa chỉ và MST theo hồ sơ khách hàng; để trống ngày lập và đại diện bên nhận. Số tiếp theo 116. [[Sổ Theo Dõi Số Văn Bản Victory]] [[bien-ban/Bien ban ban giao BBBGNT 2026-115 VIC-AAP Artiverse Apparel Honeywell 1472GHD HD041917]]

## [2026-12-28] ingest | Nghiên cứu 30 mục Dell Latitude 5450

Sau Reolink TrackMix PoE ngày 27/12, luân phiên sang máy tính; rà Wiki chưa có nghiên cứu chuyên model Dell Latitude 5450. Đối chiếu manual Latitude 5450, system guide và hướng dẫn hỗ trợ Dell; hoàn thành 30 mục gồm 22 mã đèn đúng model và 8 mục chẩn đoán/khôi phục an toàn. Tạo nguồn hãng, trang model và báo cáo; cập nhật wiki/index.md. Xác minh theo tài liệu, chưa thử máy thực tế; chưa có service tag, cấu hình/firmware và kết quả máy cụ thể. Mã LED dành cho kỹ thuật viên; không hướng dẫn khách tự mở máy. Lượt kế tiếp luân phiên sang máy in, chọn model chưa có nghiên cứu chuyên biệt hoặc Wiki còn mỏng. [[Dell Latitude 5450 - 30 mục lỗi và chẩn đoán]] [[Nguồn Dell Latitude 5450 - manual và hỗ trợ]] [[Nghiên cứu thiết bị công nghệ - Dell Latitude 5450 - 30 mục - 2026-12-28]]

## [2026-12-29] ingest | Nghiên cứu 30 mục Canon imageCLASS LBP246dw

Sau Dell Latitude 5450 ngày 28/12, luân phiên sang máy in; rà Wiki và chọn Canon imageCLASS LBP246dw chưa có báo cáo chẩn đoán chuyên model. Đối chiếu User's Guide Canon LBP246dw/LBP243dw và trang hỗ trợ Canon Việt Nam; hoàn thành 30 mục về không in, kết nối, 802.1X, giấy, cartridge và bộ nhớ. Tạo trang nguồn, trang model và báo cáo; cập nhật wiki/index.md. Xác minh theo manual hãng, chưa thử máy thực tế; firmware/SKU/khu vực, mã service và cấu hình máy cụ thể chưa xác minh. Một số nội dung manual dùng chung LBP243dw, cần xác nhận tính năng theo biến thể. Lượt kế tiếp: camera hoặc đầu ghi, chọn model chưa có nghiên cứu chuyên biệt. [[Nguồn Canon LBP246dw - User Guide]] [[Canon imageCLASS LBP246dw - 30 mục lỗi và chẩn đoán]] [[Nghiên cứu thiết bị công nghệ - Canon imageCLASS LBP246dw - 30 mục - 2026-12-29]]

## [2026-12-30] ingest | Nghiên cứu 30 mục Reolink Argus PT Ultra

Sau Canon imageCLASS LBP246dw ngày 29/12, luân phiên sang camera và chọn Reolink Argus PT Ultra, chưa có trang nghiên cứu chuyên model trong Wiki. Đối chiếu Support Hub đúng model, product FAQ và bảng hỗ trợ FTP/NVR theo hardware version. Tạo trang nguồn hãng, trang chẩn đoán 30 mục và báo cáo; cập nhật wiki/index.md. Xác minh theo tài liệu hãng, chưa thử thiết bị thực tế. Còn chưa rõ hardware version/firmware máy cụ thể; dung lượng microSD không thống nhất giữa Support Hub (128GB) và product FAQ (512GB); FTP/NVR phụ thuộc hardware version. Chưa có mã service riêng. Lượt kế tiếp: máy tính, chọn model chưa có trang chuyên biệt hoặc Wiki còn mỏng. [[Nguồn hãng Reolink Argus PT Ultra - hỗ trợ và thông số]] [[Argus PT Ultra - chẩn đoán 30 mục]] [[Nghiên cứu thiết bị công nghệ - Reolink Argus PT Ultra - 30 mục - 2026-12-30]]

## [2026-12-31] ingest | Nghiên cứu 30 mục ThinkPad X1 Carbon Gen 13

Sau Reolink Argus PT Ultra ngày 30/12, luân phiên sang máy tính; rà Wiki không thấy nghiên cứu chuyên model X1 Carbon Gen 13. Đối chiếu User Guide, FAQ, trang Diagnostics, bảng LED và HMM Lenovo; tạo nguồn hãng, trang 30 mục và báo cáo; cập nhật wiki/index.md. Xác minh theo tài liệu, chưa thử máy thực tế. Còn chưa xác minh machine type/cấu hình/firmware, mã service và tình trạng máy cụ thể; HMM dùng chung X1 Carbon Gen 13 và X1 2-in-1 Gen 10, thay linh kiện dành cho dịch vụ. Lượt kế tiếp luân phiên sang máy in, chọn model chưa có nghiên cứu chuyên biệt hoặc Wiki còn mỏng. [[Nguồn Lenovo ThinkPad X1 Carbon Gen 13 - User Guide và HMM]] [[ThinkPad X1 Carbon Gen 13 - 30 mục lỗi và chẩn đoán]] [[Nghiên cứu thiết bị công nghệ - ThinkPad X1 Carbon Gen 13 - 30 mục - 2026-12-31]]

## [2027-01-01] ingest | tự học từ chat

Đã tạo:
- [[Đọc đủ ảnh theo lô khi xử lý phiếu nhập]]

## [2027-01-01] ingest | Nghiên cứu 30 dấu hiệu Canon LBP6230dw

Tiếp nối lượt máy tính ThinkPad X1 Carbon Gen 13 ngày 31/12, luân phiên sang máy in. Rà Wiki thấy LBP6230dw có trang tra cứu cơ bản nhưng chưa có báo cáo đào sâu 30 mục. Đối chiếu User's Guide chính hãng đúng model, bổ sung 30 tình huống về chất lượng in, giấy, kẹt giấy, kết nối và tác vụ in; cập nhật trang model, nguồn hãng, báo cáo nghiên cứu và wiki/index.md. Xác minh theo tài liệu, chưa thử máy thực tế; hệ điều hành/driver hiện tại, firmware và tình trạng máy cụ thể chưa xác minh. Các thao tác reset cấu hình hoặc xử lý bên trong cần xác nhận điều kiện an toàn và sao lưu trước. Lượt kế tiếp: camera/đầu ghi, chọn model chưa có nghiên cứu chuyên biệt hoặc còn mỏng. [[Canon LBP6230dw - tra cứu lỗi cơ bản]] [[Nguồn Canon LBP6230dw - User Guide]] [[Nghiên cứu Canon LBP6230dw - 30 dấu hiệu và hướng xử lý - 2027-01-01]]
