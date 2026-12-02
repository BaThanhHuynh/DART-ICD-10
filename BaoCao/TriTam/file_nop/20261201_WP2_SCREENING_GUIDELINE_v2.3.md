# WP2 — Hướng dẫn sàng lọc v2.3 • 01/12/2026

Bản này thay 20261116_WP2_SCREENING_GUIDELINE_v2.2.md. Các bản trước (v2 ngày 08/11, v2.0 ngày 09/11, v2.1 ngày 13/11, v2.2 ngày 16/11) giữ làm lịch sử, không dùng.

**Bản tập huấn B1 — quy tắc đã chốt 16/11/2026 (Bá Thành, DEV-054).** Chưa phải bản khóa cho lượt chính; bản đó ra sau B1 (mục «Cách điền và khóa»). Trí Tâm là người đọc A, Minh Hiền là người đọc B. Hiền đối chiếu hình thức phiếu, mã và định dạng. AI hỗ trợ diễn đạt và chuẩn hóa mã, không điền phiếu đọc. Thay đổi so với v2.1: ba câu hỏi quy tắc đã có quyết định; bảng mã E/U là bảng duy nhất; U04 không còn dùng cho ba câu hỏi đó.

## Phạm vi — nguyên văn protocol v1.4 §2

(a) Partial/set/distribution/credal conformal; (b) hierarchical/structured set prediction, representation complexity; (c) CRC/multi-risk/selective prediction; (d) bất đồng chuyên gia trong medical text/coding/differential diagnosis có thông tin đối sánh. Không bắt buộc miền y khoa cho bài phương pháp. Survey dùng truy tìm tài liệu, không coi là baseline gốc. Không loại chỉ vì chưa lấy được toàn văn hoặc có kết quả âm.

Không loại chỉ vì thiếu code hoặc tài liệu không phải tiếng Việt (protocol v1.1). Không dùng lịch sử, từ khóa, ngôn ngữ hay miền ứng dụng để thay việc đọc abstract gốc.

## Tra nhãn và mã

**include**: có căn cứ thuộc phạm vi; ghi đoạn nguồn vào supporting_text. Đây là lượt sàng lọc đầu. **exclude**: có đủ căn cứ ngoài phạm vi; ghi đúng một mã E, không nối văn xuôi vào ô mã. **uncertain**: ghi **đúng một** mã U, không nối văn xuôi vào ô mã, và câu hỏi chưa giải quyết. Chưa đọc thì để decision trống; uncertain là một nhãn riêng.

Ví dụ chỉ nêu câu hỏi để người đọc tự đối chiếu, không gán nhãn cho bài. Số thứ tự theo phiếu 30 bài dùng ngày 13/10.

| Mã và định nghĩa | Giữ khi / loại khi | Ví dụ biên trong tập huấn |
|---|---|---|
| E01 — thuật ngữ trùng chữ nhưng khác nghĩa, không có nội dung thuộc (a)–(d). | Giữ khi có bằng chứng cho ít nhất một nhóm; loại theo E01 khi nghĩa của thuật ngữ đã rõ và không có liên hệ nào khác. | Dòng 15, TeMLM: “conformance checklist” kiểm cái gì? Ngoài thuật ngữ đó, abstract có thông tin đối sánh nào theo (d)? |
| E02 — mục tiêu và đầu ra ngoài cả bốn nhóm, không do trùng chữ. | Giữ khi phương pháp hoặc dữ liệu đối sánh thuộc phạm vi; loại theo E02 khi nguồn đủ để xác định ngoài cả bốn nhóm. Thiếu thông tin thì dùng U. | Dòng 4, Ensemble Methods for Multi-label Classification: tập con các nhãn dùng để xây bộ phân loại hay là tập dự đoán trả cho người dùng? |

Không có mã E riêng cho survey: survey liên quan ghi theo quy tắc 3 bên dưới; survey ngoài cả bốn nhóm loại theo E02 như mọi bài khác.

| Mã U | Khi nào dùng | Câu hỏi cần ghi vào unresolved_question |
|---|---|---|
| U01 | Abstract thiếu thông tin | Thiếu thông tin nào để xác định mục tiêu hoặc đầu ra? |
| U02 | Cần toàn văn | Phải kiểm phần phương pháp, định lý hay dữ liệu nào? |
| U03 | Nghi cùng công trình | Cần đối chiếu định danh, phiên bản hay nhóm tác giả nào? |
| U04 | Nghi ngoài phạm vi | Chưa rõ mối liên hệ nào với (a)–(d)? |

Không tự đổi uncertain thành exclude. **Bảng mã duy nhất:** [20261109_WP2_MA_LOAI_E_v1.0.csv](../du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv) (E01–E02, U01–U04; SHA-256 `f8dd5dae059ec1fd6dc4caa004ba3fb7fc6ff8434118802a7c225be7015ef812`), dùng cho tham số `--ma` của script. 20261108_WP2_MA_LY_DO_v0.1.csv của Minh Hiền ngừng dùng từ 16/11; giữ tệp làm lịch sử, không xóa.

## Quy tắc đã chốt 16/11/2026

Ba câu hỏi Tâm nêu ngày 09/11. Bá Thành chấp nhận cả ba đề xuất (DEV-054). Quy tắc áp cho mọi bài từ B1; không gán lại nhãn cũ.

1. **Hồi quy/hiệu ứng điều trị:** Tên phương pháp hoặc việc trả về một khoảng **không đủ** để xếp vào (a). Đọc rộng hơn để biết phương pháp thực sự xử lý điều gì; vẫn xét riêng (b)–(d). Chưa chứng minh được (a) không có nghĩa là ngoài toàn bộ phạm vi. Đủ căn cứ ngoài cả bốn nhóm thì E02; chưa đủ thì U01 hoặc U02.
2. **Ngoài ma trận chính:** Chưa so trực tiếp được với DART **không đủ** để loại ở bước đầu. Đọc mục tiêu và cách làm trước, rồi mới xét khả năng so sánh. Không dùng quyết định cũ của bài khác làm tiền lệ.
3. **Survey dùng để truy nguồn:** Survey A liên quan đến (a)–(d) ghi **include**. supporting_text bắt đầu bằng `[survey]`, nêu đoạn nguồn và định danh bài gốc B đã truy (record_id nếu có trong registry, nếu không thì DOI hoặc arXiv). So phương pháp dựa trên bài gốc B, không dựa trên A. Bài B chưa có trong registry đã khóa thì ghi vào danh sách «nguồn khác» của PRISMA, không thêm dòng vào registry. Survey liên quan mà **chưa truy được bài gốc B** thì ghi **uncertain + U02**, unresolved_question «chưa truy được bài gốc B».

## Cách điền và khóa

- Không sửa record_id, title, authors, year, abstract_original. Điền reader_id, decision, exclusion_reason (chỉ mã E khi exclude), uncertainty_reason (chỉ mã U khi uncertain), unresolved_question (bắt buộc với uncertain), supporting_text (đoạn từ nguồn), read_date (YYYY-MM-DD), fulltext_needed và prior_exposure (true/false). Thiếu abstract thì ghi rõ nguồn thiếu, không tự viết chứng cứ thay nguồn. Ghi U02 thì `fulltext_needed = true`.
- DEV-049: tự quyết định dựa trên abstract gốc. Nếu dùng AI dịch/tóm tắt, lưu riêng công cụ, phiên bản, đoạn nguồn, đầu ra và phạm vi theo reader_id/record_id; không hỏi AI để có nhãn hoặc lý do. Không xem lại lịch sử AI, danh sách 191 bài hay phiếu người kia. Tâm đánh dấu prior_exposure=true ở bài đã thấy quyết định AI, gồm 640 bài đã tiếp xúc; dấu này không làm phiếu thành mù hoàn toàn.
- B1 gồm 30 bài của lượt 13/10 và tối đa 20 bài mới, rút từ registry v2.2 đã khóa (DEV-053). Với toàn bộ 30 bài cũ, cả Trí Tâm (đọc 23/09) và Minh Hiền (đọc 13/10) đều ghi prior_exposure = true trên phiếu riêng. Với bài mới, mỗi người ghi theo tiếp xúc thực tế của mình. Hai người điền riêng; chạy kiem, rồi khoa để ghi SHA-256 từng phiếu trước khi trao đổi. Sau khóa, thảo luận xem ba quy tắc đã chốt có gây bất đồng không; không họp chốt bài riêng. B1 không tính vào kappa chính. Lệnh tạo (chỉ sau khi v2.3 được Minh Hiền rà PASS): `PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py tao --output "<tệp phiếu>" --reader R_A --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv`. Lệnh kiểm: `PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py kiem "<tệp phiếu>" --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv`. Lệnh khóa: `PYTHONIOENCODING=utf-8 uv run --offline --no-project --with openpyxl python BaoCao/MinhHien/du_lieu/20261127_WP2_reader_form_v1.1.py khoa "<tệp phiếu>" --registry BaoCao/BaThanh/du_lieu/20261127_WP2_B1_REGISTRY_v1.0.csv --ma BaoCao/TriTam/du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv --log BaoCao/TriTam/du_lieu/20261201_WP2_B1_KHOA_LOG_v1.0.csv`. Thay `<tệp phiếu>` bằng đường dẫn phiếu riêng; đổi ngày trong tên tệp log theo ngày tạo.
- Sau B1: sửa hướng dẫn theo nguyên nhân bất đồng, không sửa nhãn tập huấn. Bá Thành chốt phiên bản, ngày khóa hướng dẫn cùng biểu mẫu trước lượt chính. Không bắt đầu đọc chính khi chưa khóa.
- Lượt chính: hai phiếu riêng, khóa SHA-256 trước đối chiếu. Tính đồng thuận thô, kappa ba nhãn và CI trước phân xử; công bố mẫu số, giữ nguyên uncertain. Sau đó ghi xung đột, lý do nguyên văn, người phân xử, ngày và căn cứ riêng. Không loại cuối khi còn câu hỏi chưa giải quyết.

**Dòng nộp:** v2.3 đóng năm điểm FAIL ngày 25/11 (DEV-058) · Minh Hiền rà hình thức ngày 02/12/2026: PASS — dòng 15 PASS (uncertain ghi đúng một mã U, như exclude); dòng 33 PASS (grep tên bảng mã cũ ra đúng một dòng, là câu ngừng dùng bảng mã lý do v0.1); dòng 41 PASS (survey liên quan chưa truy được bài gốc B → uncertain + U02, unresolved_question «chưa truy được bài gốc B»); dòng 45 PASS (U02 thì fulltext_needed = true); dòng 47 PASS (kiem, khoa ghi đủ đường dẫn script reader_form v1.1, --registry, --ma; ba tệp có trong repo) · so v2.2 chỉ đổi dòng 1, 3, 15, 41, 45, 47 và dòng nộp · B1 bắt đầu được.
