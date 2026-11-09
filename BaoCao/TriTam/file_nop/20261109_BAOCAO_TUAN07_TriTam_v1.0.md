- **Đã làm:** Sửa báo cáo baseline WP3B v1.6 cho khớp log thật, 102 dòng bảng không đổi. Lập danh mục 670 mã (661 có abstract) và soạn hướng dẫn đọc *giữ / loại / chưa chắc*. Sửa kết luận HNCS sau khi đối chiếu 168 dòng kết quả. Chạy đủ 15/15 truy vấn IEEE, thêm 49 mã mới, nâng danh mục lên 719 mã.
- **Còn lại:** ACM mới chạy 0/15 truy vấn vì phiên Basic không có Advanced Search. Còn phải kiểm tay các nhóm nghi trùng và sàng lọc hai người cho 49 mã mới. Một DOI chưa rõ ngày xuất bản. Chưa chạy lại toàn bộ mô phỏng HNCS trên môi trường độc lập, và chưa đủ bằng chứng để khẳng định hai lần chạy baseline dùng cùng dữ liệu đầu vào.
- **Cần hỗ trợ:** Anh Thành rà báo cáo baseline, chốt phiên bản danh mục, quyết ba đề xuất trong hướng dẫn đọc và duyệt kết luận HNCS. Anh Hiền rà hình thức phiếu. Cần thêm quyền truy cập ACM có Advanced Search để chạy 15 truy vấn còn lại.

# Báo cáo tuần 07 — Trí Tâm | 09/11/2026

Mốc dữ liệu: main cục bộ tại commit 3577b05, trước commit báo cáo này. PASS dưới đây chỉ áp dụng cho phép kiểm được nêu, không thay cho nghiệm thu độc lập.

## 1. Sản phẩm và kiểm chứng

| Việc · commit | Sản phẩm và cách kiểm | Trạng thái |
|---|---|---|
| 7.1 · 20b7115 | [Baseline v1.6](20261109_WP3B_BASELINE_REPORT_v1.6.md) dẫn log 14/10 (Python 3.12.14, NumPy 2.3.5). Đối chiếu 102 dòng bảng với v1.5 và SHA-256 LF của blob Git với [biên nhận](../du_lieu/20261109_WP3B_V1_6_CHECK_v1.0.json). | PASS hồ sơ sửa S1/S2; PENDING Thành rà. Raw thiếu fingerprint dataset và cả hai khối ghi git_dirty=true. |
| 7.2 · 6525bd2 | [Registry v2](../du_lieu/20261109_WP2_MASTER_REGISTRY_v2.csv): 670 ID duy nhất, 13 cột, 661 abstract đối chiếu bản xuất. [Bảng đối soát](20261109_WP2_COUNT_RECONCILIATION_v1.0.csv) tách 668 quyết định lịch sử khỏi 670 mã; 669/670 là hai mã ACL thêm sau. | PASS cấu trúc và đối soát; PENDING Tâm kiểm tay nhóm nghi trùng, Hiền rà và Thành chốt phiên bản. |
| 7.3 · 91c3dd1 | [Hướng dẫn B1](20261109_WP2_SCREENING_GUIDELINE_v2.0.md) và [bảng mã](../du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv): script A2 của Hiền đọc đúng 2 mã E và 4 mã U trên phiếu giả. | PASS kiểm tương thích đã thử; PENDING Hiền rà hình thức, Thành quyết ba phương án. Khóa sau B1, trước lượt đọc chính. |
| 7.4 · 5d2c81b | [Quyết định v2.0](20261109_DECISION_WP3_v2.0.md) và [D06](20261109_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.0.md): tái tạo bảng 7 chỉ số × 12 ô × 2 đối chứng. Có 0 dòng worse so với flat và 6 so với CRSVP-3; giữ kết quả coverage OOD khoảng 0,52–0,53, dưới mục tiêu 0,90. | PASS trích bảng; PENDING Thành duyệt, tái lập mô phỏng độc lập ở đợt B. |
| 7.5 · 3577b05 | [Nhật ký truy vấn](../du_lieu/20261109_WP2_SEARCH_LOG_v1.0.csv) và [nguồn IEEE](../du_lieu/20261109_WP2_IEEE_EXPORTS_v1.0/README.md): 62 lượt, 59 DOI. Đến cutoff 09/09: 52 trong hạn, 6 sau hạn, 1 chưa rõ ngày; 3/52 trùng DOI cũ. [Registry v2.1](../du_lieu/20261109_WP2_MASTER_REGISTRY_v2.1.csv) giữ 670 dòng cũ, thêm WP2-671–719. | PASS kiểm dữ liệu IEEE; PENDING toàn mục do ACM chưa chạy, còn kiểm ngày và rà trùng. |

## 2. Nhật ký gửi

Theo Tâm ngày 09/11, các gói đã được commit; Tâm không nắm thời gian gửi chính xác và dự kiến nhắn riêng Hiền sau khi commit hết. Mốc commit ở mục 1 chứng minh có sản phẩm trên Git cục bộ, không xác lập ngày gửi, việc đã push hay người nhận đã đọc.

| Gói | Người nhận theo Tâm / bước liên hệ | Ngày, kênh và xác nhận |
|---|---|---|
| 7.1 — WP3B v1.6 | Bá Thành | Chưa xác minh lần gửi riêng; chưa có biên nhận. |
| 7.2 và 7.5 — registry 670/719, vướng ACM | Bá Thành; Tâm dự kiến nhắn Minh Hiền đường dẫn registry | Chưa có ngày/kênh gửi được xác nhận. |
| 7.3 — hướng dẫn và mã | Minh Hiền rà phiếu; Bá Thành quyết ba đề xuất | Nhắn riêng Hiền sau khi commit; chưa có biên nhận từ hai người. |
| 7.4 — kết luận WP3 và D06 | Bá Thành | Chưa xác minh lần gửi riêng; chưa có biên nhận. |

## 3. Phần Tâm làm và phần AI hỗ trợ

Tâm cung cấp ba dòng mở đầu, thông tin người nhận và ý kiến cho ba câu hỏi quy tắc. Codex (trợ lý dựa trên GPT-6; không có mã bản dựng cụ thể trong hồ sơ) hỗ trợ biên tập, viết script, kiểm số, đối chiếu log, vận hành truy vấn/xuất IEEE và tổng hợp báo cáo. Bảng registry không chứa nhãn quyết định hay lý do cũ; không ghi các thao tác của AI thành lượt đọc của Tâm hoặc Hiền.

## 4. Lệch so với phiếu và giới hạn

- ACM Advanced Search chưa dùng được trong phiên Basic: 0 truy vấn thực chạy, **số kết quả chưa biết**. Scopus/WoS vẫn ghi hạn chế truy cập. Không có PRISMA cuối.
- Sao lưu dùng ZIP bất biến và README ánh xạ tệp nguồn. Không gộp các mã chỉ vì tiêu đề gần giống. DOI chưa rõ ngày xuất bản vẫn nằm ngoài lần nhập này.
- Không coi tái tạo bảng WP3 là tái lập mô phỏng. Không dùng audit hoặc kappa cũ thay cho hai phiếu đọc độc lập.

## 5. Kết quả cần lưu ý

Ở q_mismatch, HNCS cho tập nhỏ hơn nhưng bỏ sót khối lượng chuyên gia nhiều hơn CRSVP-3. Kết luận giữ HNCS như biến thể có điều kiện so với flat không đổi. Trong WP2, 719 là số mã danh mục, không phải số bài cuối cùng được giữ.

## 6. Việc tiếp theo

Tâm thông báo sớm vướng ACM cho Thành; gửi Hiền registry v2 và hướng dẫn để rà hình thức trước hạn 11/11, nêu rõ 49 mã mới ở v2.1 thuộc đợt bổ sung. Ghi nhật ký khi gửi thật. Tâm kiểm các nhóm nghi trùng; Thành chốt ba quy tắc, rà WP3B và kết luận HNCS. Chưa bắt đầu lượt đọc chính trước khi khóa phiếu và hướng dẫn.
