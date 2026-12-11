# Nhật ký dùng AI cho phiếu B1 người đọc A

Ngày lập 11/12/2026. Nhật ký được soạn với hỗ trợ của Codex để Trí Tâm đối chiếu trước khi nộp. Các lượt ngày 05/12 được phục dựng từ ghi chép phiên làm việc và [nhật ký gửi v1.3, dòng 88](20261205_NHAT_KY_GUI_TUAN08_v1.3.md). Phiên bản công cụ ngày 05/12 không có trong ghi chép.

| Ngày | Công cụ và phiên bản | Đầu vào | AI trả ra gì | Kết quả được dùng vào đâu |
|---|---|---|---|---|
| 05/12/2026 | Codex, không rõ phiên bản | Yêu cầu tạo phiếu chuẩn R_A và tệp registry 50 bài chứa tiêu đề, abstract. | Chạy lệnh tạo phiếu chuẩn và kiểm cấu trúc. Không đề xuất nhãn hoặc lý do trong lượt này. | Tạo phiếu A v1.0 với các trường đọc còn trống. |
| 05/12/2026 | Codex, không rõ phiên bản | Yêu cầu tạo bản review riêng cho 50 bài. Nội dung xét là abstract của 50 bài. Ghi chép không xác định tiêu đề có được dùng để xét hay không. | Đề xuất nhãn và lý do cho cả 50 bài, kèm trích đoạn và câu hỏi cho bài chưa chắc. | Dùng bản review riêng để tham khảo khi đọc lại abstract và chốt các đề xuất ngày 05/12. |
| 05/12/2026 | Codex, không rõ phiên bản | Xác nhận của Trí Tâm sau khi đọc lại abstract và bản review 50 bài hiện có. | Chép các quyết định và lý do đồng ý với đề xuất AI sang bản review v1.1. Không đề xuất nhãn mới. | Ghi nhận kết quả chốt có tham khảo AI trong bản review riêng. |
| 05/12/2026 | Codex, không rõ phiên bản | Xác nhận ngày đọc và phạm vi đọc abstract của 50 bài đã chốt. | Ghi ngày và phạm vi đọc vào bản review v1.2. Không đề xuất nhãn hoặc lý do mới. | Bổ sung nguồn gốc đọc abstract trong bản review riêng. |
| 05/12/2026 | Codex, không rõ phiên bản | Thông tin tiếp xúc trước do Trí Tâm cung cấp cho 50 dòng trong bản review. | Chép thông tin tiếp xúc trước vào bản review v1.3. Không đề xuất nhãn hoặc lý do mới. | Bổ sung metadata lịch sử cho bản review 05/12. |
| 05/12/2026 | Codex, không rõ phiên bản | Yêu cầu bỏ các câu trích chat trong phần ghi chú của bản review 50 bài. | Tạo bản review v1.4 đã bỏ các câu trích chat và giữ dấu vết AI hỗ trợ. Không đề xuất nhãn hoặc lý do mới. | Giữ bản review riêng và ghi việc tham khảo đề xuất AI trong nhật ký gửi v1.3. |
| 11/12/2026 | Codex | Phiếu việc tuần 10, hướng dẫn v1.7, ghi chép phiên 05/12 và đường dẫn phiếu A v1.0 để chạy lệnh nhóm. Không đưa tiêu đề hoặc abstract vào lượt hỗ trợ này. | Chạy kiểm, thử khóa phiếu chuẩn và đối chiếu SHA-256. Soạn nhật ký từ các nguồn đã ghi. Không đề xuất nhãn hoặc lý do. | Ghi nhận kết quả thử khóa và tình trạng chờ hướng dẫn giữ bằng chứng. |

## Kết quả thử khóa ngày 11/12

Chạy tại gốc repo bằng PowerShell.

```powershell
$env:PYTHONIOENCODING = "utf-8"
uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py kiem BaoCao/TriTam/du_lieu/20261205_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py khoa BaoCao/TriTam/du_lieu/20261205_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv --log BaoCao/TriTam/du_lieu/20261205_WP2_B1_KHOA_LOG_PHIEU_AI_v1.0.csv
```

```text
Da doc: 0 (include 0, exclude 0, uncertain 0) · chua doc: 50 · thieu khoi phieu: 0
KIEM: PASS (khong co loi chan)
KHONG KHOA: 50 ban ghi chua co quyet dinh
```

Phiếu chuẩn 05/12 chưa khóa. SHA-256 trước và sau khi thử khóa đều là `63519d8b7bf56fe016eb31c7e606fd762d26690acff421ddd08d5b2f3a95f39b`. Lệnh trả mã 1 và chưa tạo log `PHIEU_AI`.

Ngày 05/12, bản review riêng đã dùng nhãn AI đề xuất để tham khảo nên kết quả đó không dùng để so B1 (QĐ30). Việc tạo phiếu A v1.1 đang chờ hướng dẫn của Minh Hiền về cách giữ bằng chứng. Lượt v1.1 sẽ đọc lại và gán lại từ đầu, không nhìn nhãn AI.
