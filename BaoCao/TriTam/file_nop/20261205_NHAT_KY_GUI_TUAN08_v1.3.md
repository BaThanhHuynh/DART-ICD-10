# Nhật ký gửi tuần 08 và tuần 09 — v1.3 — 05/12/2026

Bản bổ sung sau giao nhận, giữ nguyên v1.0–v1.2; tên TUAN08 theo phiếu bổ sung ngày 02/12. AI hỗ trợ chép bằng chứng và đối chiếu Git, không thay người nhận xác nhận.

## Gửi và nhận gói ngày 01/12

[Ảnh Zalo do Tâm cung cấp ngày 05/12](../du_lieu/20261205_TUAN09_ZALO_BIEN_NHAN_v1.0.png) thể hiện tin gửi lúc **10:28 ngày 03/12/2026**, liệt kê đủ năm mã commit. Tin trả lời lúc **08:41**, dưới nhãn «Hôm qua», nói rõ «Anh đã nhận đủ năm commit tuần 09, ngày 04/12». Ngày nhận lấy từ nội dung tin, không chỉ suy từ nhãn tương đối. Người nhận Minh Hiền theo lời Tâm và nội dung trao đổi; ảnh cắt không có tiêu đề cuộc trò chuyện.

| Việc | Commit | Ngày giờ đẩy theo phiếu 02/12 | Gửi qua Zalo | Biên nhận |
|---|---|---|---|---|
| 1 · Guideline v2.3 | 513eb32 | 01/12/2026 23:35 | 03/12/2026 10:28 | Đã nhận 04/12/2026 08:41 |
| 3 · CHANGELOG | 30363a6 | 01/12/2026 23:35 | 03/12/2026 10:28 | Đã nhận 04/12/2026 08:41 |
| 4 · Baseline v1.7 | 9c572ab | 01/12/2026 23:35 | 03/12/2026 10:28 | Đã nhận 04/12/2026 08:41 |
| 5 · PRISMA v1.2 | 893fbe7 | 01/12/2026 23:35 | 03/12/2026 10:28 | Đã nhận 04/12/2026 08:41 |
| 0 · Nhật ký v1.2 và ảnh 26/11 | ecec6bd | 01/12/2026 23:35 | 03/12/2026 10:28 | Đã nhận 04/12/2026 08:41 |

Tin gửi ghi rõ baseline «(d) PASS theo kiểm nguồn gốc; nhờ anh chuyển anh Thành duyệt». Biên nhận nhận bài không phải quyết định duyệt (d) của Bá Thành.

## Đối chiếu Git

Lệnh theo phiếu, chạy ngày 05/12:

```powershell
git log --author="Tri Tam" --since=2026-12-01 --format="%h %ad %s" --date=format:"%d/%m %H:%M"
```

```text
ecec6bd 01/12 23:35 docs(tritam): record week09 deliverables and Zalo delivery evidence
893fbe7 01/12 23:35 docs(wp2): reconcile raw search counts and duplicate groups
9c572ab 01/12 23:35 docs(wp3b): verify baseline provenance and close check d
30363a6 01/12 23:35 docs: changelog records DEV-055 code change on 2026-11-16
513eb32 01/12 23:35 docs(wp2): screening guideline v2.3 closes form-review findings
```

`%ad` là giờ tác giả commit; không phải phép đo giờ push. Giờ đẩy 23:35 ngày 01/12 được phiếu bổ sung 02/12 xác nhận. Các mã trên có trong main hiện tại. `git pull --ff-only origin main` ngày 05/12 trả `Already up to date.`; HEAD lúc kiểm `6454ebade8bc99fc84ce03a8ca169b0dad9a341e`.

## Bằng chứng lần 26/11

[Ảnh cũ](../du_lieu/20261201_TUAN08_ZALO_GUI_HIEN_v1.0.png) chỉ thể hiện ngày 26/11/2026, giờ 11:11 và tin «anh kiem tra commit nha anh». Ảnh không hiện người nhận, mã commit hay trả lời. Không dùng biên nhận mới cho gói 01/12 để suy rằng mọi tệp của đợt 25–26/11 đã được xác nhận riêng.

## Trễ hạn

| Việc | Hạn | Thực tế có bằng chứng | Số ngày trễ |
|---|---|---|---:|
| 1 | 28/11/2026 | Đẩy 01/12/2026 23:35 | 3 |
| 3 | 28/11/2026 | Đẩy 01/12/2026 23:35 | 3 |
| 4 | 30/11/2026 | Đẩy 01/12/2026 23:35 | 1 |
| 5 | 30/11/2026 | Đẩy 01/12/2026 23:35 | 1 |
| 0 theo phiếu tuần 09 | Trong ngày nộp 01/12 | Nhắn đủ mã 03/12; nhận 04/12 | Gửi sau ngày nộp 2 ngày; biên nhận sau 3 ngày |
| BS1 theo phiếu bổ sung | 03/12/2026 | Gửi 03/12 10:28; nhận 04/12 08:41 | Gửi đúng hạn; đủ biên nhận sau hạn 1 ngày |
| BS2 | 04/12/2026 | Chuẩn bị v1.3 ngày 05/12; chưa xác nhận nộp v1.3 | Đến ngày soạn đã quá hạn 1 ngày; ngày nộp thực tế chưa có |

Không có bằng chứng đã báo trước hạn 28/11. Không tự đổi hạn hoặc ghi có thông báo mà chưa có nguồn. Tin nhận của Hiền nhắc thêm BS1 nếu gửi sau 03/12; ảnh cho thấy tin gửi đúng ngày 03/12, nên không ghi BS1 gửi muộn.

## Đính chính

1. Baseline v1.7 dòng 3: câu «chưa tính là đã nộp» phản ánh lúc soạn. Tệp đã đẩy ở commit `9c572ab` ngày 01/12/2026 lúc 23:35 theo phiếu bổ sung; đã được Hiền xác nhận nhận ngày 04/12. Chưa có quyết định duyệt (d) của Bá Thành trong bằng chứng này.
2. Baseline v1.7 dòng 185: câu «Trí Tâm kiểm rồi commit/push…» là lời hướng dẫn còn sót, không phải một mục việc đã thực hiện tại lúc viết. Bằng chứng hiện tại xác nhận commit/push và gửi/nhận theo bảng trên; không dùng câu đó làm chứng cứ hành động.
3. PRISMA v1.2 dòng 7: câu mô tả cách cộng «PubMed, arXiv: cộng v0.3 + v0.4…» được yêu cầu cụ thể ở **phiếu tuần 09 ngày 28/11, mục C-⑥**. Lệnh tính đến từ hướng dẫn v1.4. Đính chính nguồn câu mô tả, không thay số liệu hay cách đếm.

Ba đính chính chỉ ghi tại đây; baseline v1.7, PRISMA v1.2 và các bản nhật ký cũ không sửa.

## Trạng thái B1 và phần còn chờ

Đã xác minh commit `42c91e9` của Minh Hiền có trong main; dòng nộp guideline v2.3 ghi rà hình thức ngày 02/12/2026 **PASS**. Tin Zalo nói đã lên main từ 03/12 và cho bắt đầu B1 với vai R_A. Điều kiện guideline đã được đáp ứng; không tự ghi PASS thay Hiền.

Hạn B1 vẫn 05/12. Việc tự đọc và quyết định 50 bài do Tâm thực hiện. Phiếu và log khóa không đưa lên Git trước khi Hiền báo đã khóa phiếu của mình; gửi SHA-256 trước buổi so, không lộ phân bố nhãn. Biên nhận hiện tại không nói Hiền đã khóa phiếu B1. Baseline (d) vẫn chờ Bá Thành duyệt qua Hiền; ACM chưa có phản hồi mới trong ảnh.

Ngày 05/12 đã thử lệnh tạo phiếu được giao (chỉ đổi ngày tên tệp), nhưng chưa tạo được XLSX:

```powershell
$env:PYTHONIOENCODING = 'utf-8'
uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py tao --output BaoCao/TriTam/du_lieu/20261205_WP2_B1_PHIEU_DOC_A_v1.0.xlsx --reader R_A --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv
```

Lần đầu lỗi quyền ghi cache; chạy lại đúng lệnh với quyền truy cập cache thông thường trả mã 1:

```text
No solution found when resolving `--with` dependencies:
Because openpyxl was not found in the cache and you require openpyxl, we
can conclude that your requirements are unsatisfiable.
```

Sau lỗi trên, ngày 05/12 Tâm cho phép rõ trong chat: «sao bro ko tu tai ve openpyxl ve di, ko saoo dau». Theo ủy quyền này, đã chạy `uv run --no-project --with openpyxl python -c "import openpyxl; print('openpyxl', openpyxl.__version__)"`, tải vào môi trường riêng của uv, kết quả `openpyxl 3.1.5`. Không sửa dependencies hoặc mã repo. Đây là bước bổ sung môi trường theo yêu cầu Tâm, ngoài chỉ dẫn ban đầu chờ Hiền khi thiếu cache; không ghi Hiền đã duyệt bước này.

Chạy lại nguyên lệnh offline ở trên thành công: `Da tao BaoCao\TriTam\du_lieu\20261205_WP2_B1_PHIEU_DOC_A_v1.0.xlsx: 50 ban ghi, 2 ma E, 4 ma U`. Kiểm đọc lại: 50 dòng có mã, đúng thứ tự và nội dung nguồn, reader R_A; các ô quyết định, lý do, ngày đọc và prior_exposure đều trống. Biểu mẫu có 1000 hàng định dạng sẵn, không phải 1000 bài; 5 dropdown giữ nguyên từ script nhóm. Không thay bố cục mẫu hoặc điền hộ người đọc.

Phiếu chuẩn chỉ giữ cục bộ, không thuộc commit BS2 và chưa khóa. Sau đó Tâm xác nhận đã đọc abstract ngày 05/12/2026 và chốt các đề xuất trong bản review riêng có AI hỗ trợ; thông tin prior_exposure đã được chép theo xác nhận của Tâm. Bản review này không phải phiếu đọc độc lập đã khóa của nhóm. Việc 6 còn đối chiếu cách tiếp nhận bản AI-assisted và kiểm/khóa theo quy trình; chưa có xác nhận Hiền đã khóa phiếu của anh. Chưa có bằng chứng đã gửi thông báo mới qua Zalo. Hạn 05/12 không tự đổi.

Đã ghi đủ giao nhận năm commit, trễ hạn và ba đính chính · đối chiếu ảnh Zalo, Git log và dòng PASS của Hiền · PASS kiểm hồ sơ BS2; chờ Tâm kiểm, commit/push nhật ký v1.3 và Hiền rà.
