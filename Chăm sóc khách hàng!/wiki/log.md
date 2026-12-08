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
