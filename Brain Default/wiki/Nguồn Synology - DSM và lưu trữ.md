---
type: wiki
status: active
tags: [wiki, nguon, synology, nas, dsm]
created: 2026-12-06
updated: 2026-12-12
url: "https://kb.synology.com/DSM/tutorial/How_to_install_DSM"
---

# Nguồn Synology - DSM và lưu trữ

- Nhà phát hành: Synology Knowledge Center.
- Đối chiếu nguồn ban đầu: 2026-12-06; bổ sung tài liệu DSM 7 series ngày 2026-12-12.
- [Cài DSM](https://kb.synology.com/DSM/tutorial/How_to_install_DSM): Web Assistant hoặc Synology Assistant, yêu cầu NAS có ổ tương thích, đã bật và cùng mạng nội bộ với máy tính.
- [Không tìm thấy NAS](https://kb.synology.com/en-ph/DSM/tutorial/Unable_to_Locate_NAS): cùng LAN/subnet, thử công cụ khác, cáp/cổng LAN và firewall; tháo ổ chỉ theo hướng dẫn khắc phục đã nêu, không khởi tạo lại khi cần giữ dữ liệu.
- [Ý nghĩa Not Initialized](https://kb.synology.com/en-global/DSM/tutorial/Why_HDD_SSD_Not_Initialized) và [trạng thái bất thường của ổ](https://kb.synology.com/en-global/DSM/tutorial/Drive_in_abnormal_statuses): tài liệu áp dụng DSM 6.2-7.1.1 ở trang tình trạng ổ, các trạng thái không đồng nghĩa nhau.
- [SMART FAQ](https://kb.synology.com/en-global/DSM/tutorial/What_is_SMART): Attention Required cần theo dõi cùng trạng thái ổ; test có thể chậm khi I/O bận.
- [Không truy cập thư mục SMB/AFP](https://kb.synology.com/th-th/DSM/tutorial/Why_cant_access_shared_folder): dịch vụ file, quyền người dùng, guest và giới hạn truy cập Internet.
- [System partition degraded/crashed](https://kb.synology.com/en-global/DSM/tutorial/What_to_do_when_system_partition_failed): phân biệt trạng thái, repair phân vùng hoặc backup và reset theo trường hợp; DSM 7.2+ hiển thị tình trạng ổ hệ thống tại HDD/SSD.
- [Data Scrubbing](https://kb.synology.com/en-global/DSM/help/DSM/StorageManager/storage_pool_data_scrubbing?version=7): giới hạn Btrfs/SHR từ ba ổ/RAID 5/6/F1, checksum và pool degraded/crashed.
- [Hyper Backup chuyển Restore Only](https://kb.synology.com/en-us/DSM/tutorial/What_can_I_do_when_the_Hyper_Backup_tasks_status_changes_to_Restore_Only): integrity check phát hiện kho đích hỏng, kiểm tra hệ thống, relink hoặc tạo task mới.
- [Hyper Backup chạy lâu](https://kb.synology.com/en-me/DSM/tutorial/Hyper_Backup_backup_speed_longer_than_expected): kiểm tra pool, volume, ổ, CPU, giới hạn băng thông và lịch.
- [Hyper Backup timeout chờ integrity check](https://kb.synology.com/en-my/DSM/tutorial/Hyper_Backup_task_fails_with_integrity_check): một tiến trình/task; backup chờ integrity check tối đa ba giờ.
- [Không kết nối NAS qua LAN](https://kb.synology.com/en-af/DSM/tutorial/What_can_I_do_to_troubleshoot_NAS_connection_problems): kiểm tra đèn nguồn và khoanh vùng kết nối cục bộ.
- [Authorization failure cho admin](https://kb.synology.com/en-ca/DSM/tutorial/Why_do_I_keep_receiving_login_failure_message): auto-block, log và các khuyến nghị bảo mật như 2FA, firewall, giới hạn cổng công khai.
- [Thiết lập DSM 2FA](https://kb.synology.com/index.php/en-in/DSM/help/DSM/SecureSignIn/2factor_authentication): phương thức xác minh thứ hai, recovery email và thiết bị tin cậy.
- [DSM Connection failed](https://kb.synology.com/en-in/DSM/tutorial/DSM_update_why_connection_failed): kiểm tra cùng LAN, gateway/DNS và proxy.
- [Tạo storage pool](https://kb.synology.com/en-global/DSM/help/DSM/StorageManager/storage_pool_create_storage_pool) và [khôi phục Hyper Backup](https://kb.synology.com/index.php/en-global/DSM/help/HyperBackup/restore): yêu cầu pool/ổ và khóa mã hóa cho khôi phục khi có cấu hình mã hóa.
- Tổng hợp thao tác cài đặt/backup: [[Tài liệu hãng - cài đặt NAS và sao lưu]].
- Báo cáo lượt nghiên cứu: [[Nghiên cứu thiết bị công nghệ - 30 mục Synology DSM-NAS - 2026-12-12]].
- Báo cáo nền tảng trước đó: [[Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-06]].
