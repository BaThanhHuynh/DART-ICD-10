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

## Bổ sung 13/12

- Codex dùng trong lượt ngày 11/12: không rõ phiên bản.
- Thư mục lưu các bản review v1.0–v1.4: D:\Dart-ICD\B1_bang_chung_0512. Đã băm trước khi chuyển và kiểm lại SHA-256 sau khi chuyển; đủ năm bản XLSX và các tệp review CSV, Markdown đi kèm.
- BS1: SHA-256 của sheet1.xml trong phiếu chuẩn 05/12 là 1da92aba9a3eef6c9394b40c469c1b16f5af6d64feb19571cc7f45b084657968. Mã này khác mã tham chiếu trong phiếu bổ sung. SHA-256 toàn tệp vẫn khớp mã trước và sau lần thử khóa 11/12.
- Ngày 13/12, Codex hỗ trợ băm, chuyển tệp và bổ sung nhật ký ở BS1–BS2. Lượt hỗ trợ này dùng đường dẫn và metadata tệp, không dùng tiêu đề hay abstract và không đề xuất nhãn hoặc lý do.

### BS3 thực hiện ngày 14/12

C-①. Kết quả lệnh đọc metadata phiếu chuẩn ngày 05/12

```text
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Excel Compatible / Openpyxl 3.1.5</Application><AppVersion>3.1</AppVersion></Properties>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:creator>openpyxl</dc:creator><dcterms:created xsi:type="dcterms:W3CDTF">2026-12-05T09:16:27Z</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">2026-12-05T09:16:27Z</dcterms:modified></cp:coreProperties>
docProps/app.xml 205
docProps/core.xml 459
xl/theme/theme1.xml 10140
xl/worksheets/sheet1.xml 155626
xl/worksheets/sheet2.xml 1525
xl/worksheets/sheet3.xml 1513
xl/styles.xml 3165
_rels/.rels 534
xl/workbook.xml 676
xl/_rels/workbook.xml.rels 799
[Content_Types].xml 1257
```

C-②. Kết quả `git -C "D:\Dart-ICD\B1_bang_chung_0512" rev-parse --show-toplevel`

```text
fatal: not a git repository (or any of the parent directories): .git
```

Git xác nhận thư mục lưu review nằm ngoài repo. Kết quả `git rev-parse --show-toplevel` khi chạy tại repo là `D:/Dart-ICD/DART-ICD-10`.

C-③. Theo nhật ký phiên 05/12, v1.4 bỏ hai câu trích chat trong trang `Doc_truoc` của tệp XLSX, giữ nguyên 50 quyết định và nguồn AI hỗ trợ. Hai tệp CSV v1.3 và v1.4 có cùng SHA-256.

C-④. Theo nhật ký phiên 05/12, Tâm xác nhận đã đọc lại abstract và chốt toàn bộ đề xuất AI. Ghi chép không có lần sửa nhãn khi chốt, giờ xem hay tệp hoặc màn hình đã dùng để xem đề xuất.

Codex hỗ trợ chạy hai lệnh BS3 và ghi lại kết quả ngày 14/12. Lượt này dùng metadata và ghi chép phiên ngày 05/12, không mở bản review và không đề xuất nhãn hoặc lý do.

C-④ bổ sung theo xác nhận của Trí Tâm ngày 14/12. Tâm không nhớ khoảng giờ xem đề xuất tối 05/12. Tâm xem trên tệp Markdown và CSV, đọc lại abstract và chốt toàn bộ đề xuất AI, không sửa nhãn nào trước khi chốt.

### Chốt BS3 ngày 18/12

Theo phiếu chốt BS3 ngày 18/12, Minh Hiền đã tái tạo đúng từng byte phiếu chuẩn 05/12 bằng openpyxl 3.1.5 khi không có lxml. SHA-256 của `sheet1.xml` là `1da92aba9a3eef6c9394b40c469c1b16f5af6d64feb19571cc7f45b084657968`.

Cả 50 nhãn trong bản chốt ngày 05/12 đều do AI đề xuất và được giữ nguyên. Trích nguyên văn câu trả lời trong tin BS3 ngày 14/12.

> C-④. Em không nhớ khoảng giờ xem đề xuất AI tối 05/12. Em xem trên tệp Markdown và CSV, đọc lại abstract rồi chốt toàn bộ đề xuất AI. Em không sửa nhãn nào trước khi chốt.

### Nhật ký dùng AI trong nhiệm vụ 2

| Ngày | Công cụ và phiên bản | Đầu vào | AI trả ra gì | Kết quả được dùng vào đâu |
|---|---|---|---|---|
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Lệnh tạo phiếu R_A, đường dẫn registry B1 của 50 bài và bảng mã của nhóm. | Chạy lệnh `tao` của nhóm. Phiếu có 50 bản ghi, 2 mã E và 4 mã U. AI không đề xuất nhãn hoặc lý do. | Tạo `20261218_WP2_B1_PHIEU_DOC_A_v1.1.xlsx` để Trí Tâm tự đọc và ghi quyết định. |
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Phiếu A v1.1 vừa tạo, đường dẫn registry và bảng mã. | Chạy `kiem`, đối chiếu tên cột và các danh sách chọn. Kiểm tra cấu trúc đạt, 50 bài chưa đọc và 0 bài thiếu khỏi phiếu. AI không đề xuất nhãn hoặc lý do. | Kiểm tra phiếu trước buổi đọc. |
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Kết quả `tao`, `kiem`, hạn khóa Trí Tâm xác nhận và tin BS3. | Soạn tin tiến độ và ghi nhật ký. AI không đề xuất nhãn hoặc lý do. | Chuẩn bị tin báo tiến độ 0/50 ngay sau khi tạo phiếu và bổ sung BS2. |
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Tệp `20261218_WP2_B1_PHIEU_DOC_A_v1.1_TriTam.xlsx` do Trí Tâm gửi, phiếu trống v1.1 và quy định tuần 10. | Chạy `kiem` và đối chiếu biểu mẫu. Phiếu có đủ 50 quyết định, nhưng 50 dòng đều ghi `Tri Tam` ở cột F và `false` ở cột N. AI không đề xuất nhãn hoặc lý do. | Xác định hai trường cần Trí Tâm xác nhận trước khi khóa. |
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Xác nhận của Trí Tâm về lượt tự đọc và chốt 50 bài, cùng yêu cầu sửa cột F và N trước khi khóa. | Chép `R_A` vào `F2:F51` và `true` vào `N2:N51` trên bản nộp. Đối chiếu với tệp nhận từ Trí Tâm cho thấy chỉ 100 ô này thay đổi. AI không đề xuất hoặc sửa nhãn hay lý do. | Ghi đúng mã người đọc và việc đã tiếp xúc với đề xuất AI của cả 50 bài ngày 05/12. |
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Bản nộp đã chỉnh hai cột, registry B1 và bảng mã của nhóm. | Chạy `kiem` và `khoa`. Đủ 50 bản ghi, không còn bài chưa đọc hay thiếu khỏi phiếu. AI không đề xuất nhãn hoặc lý do. | Khóa phiếu A v1.1 bằng script nhóm lúc 16:21:58 ngày 18/12 và đối chiếu SHA-256 với log. |
| 18/12/2026 | Codex, không rõ phiên bản ứng dụng | Phiếu đã khóa, log và đầu ra lệnh kiểm. | Kiểm lại bản đã khóa, chép kết quả và SHA-256 vào tin nhắn dự thảo. AI không đề xuất nhãn hoặc lý do. | Chuẩn bị thông báo kết quả cuối buổi cho Minh Hiền và Bá Thành trước khi push. |

### Kết quả khóa phiếu A v1.1

Trí Tâm xác nhận đã tự đọc và chốt cả 50 bài trong lượt v1.1. Trường `prior_exposure` ghi nhận việc đã xem nhãn AI trong lượt ngày 05/12.

- SHA-256 của tệp Trí Tâm gửi trước khi chỉnh F và N là `b28c39b7a596dac322f5094bb113d5d0dcb2a99d63fa859644a4d85e494bdf32`.
- [Phiếu A v1.1](../du_lieu/20261218_WP2_B1_PHIEU_DOC_A_v1.1.xlsx) có SHA-256 `d2636a904d10f2f0ca9048b241341fcda5bb87d819572e989dd5a9620b80756d`, khớp với dòng duy nhất trong [log khóa](../du_lieu/20261218_WP2_B1_KHOA_LOG_v1.0.csv).
