# WP2 — Hướng dẫn sàng lọc v2.1 • 13/11/2026

Bản này thay 20261108_WP2_SCREENING_GUIDELINE_v2.md (nháp, không dùng) và 20261109_WP2_SCREENING_GUIDELINE_v2.0.md.

**Bản tập huấn B1 — PENDING, chưa khóa.** Trí Tâm là người đọc A, Minh Hiền là người đọc B. Hiền đối chiếu hình thức phiếu, mã và định dạng; Bá Thành quyết các câu hỏi quy tắc. AI hỗ trợ diễn đạt và chuẩn hóa mã từ trao đổi với Tâm, không điền phiếu đọc.

## Phạm vi — nguyên văn protocol v1.4 §2

(a) Partial/set/distribution/credal conformal; (b) hierarchical/structured set prediction, representation complexity; (c) CRC/multi-risk/selective prediction; (d) bất đồng chuyên gia trong medical text/coding/differential diagnosis có thông tin đối sánh. Không bắt buộc miền y khoa cho bài phương pháp. Survey dùng truy tìm tài liệu, không coi là baseline gốc. Không loại chỉ vì chưa lấy được toàn văn hoặc có kết quả âm.

Không loại chỉ vì thiếu code hoặc tài liệu không phải tiếng Việt (protocol v1.1). Không dùng lịch sử, từ khóa, ngôn ngữ hay miền ứng dụng để thay việc đọc abstract gốc.

## Tra nhãn và mã

**include**: có căn cứ thuộc phạm vi; ghi đoạn nguồn vào supporting_text. Đây là lượt sàng lọc đầu. **exclude**: có đủ căn cứ ngoài phạm vi; ghi đúng một mã E, không nối văn xuôi vào ô mã. **uncertain**: điền mã U và câu hỏi chưa giải quyết. Chưa đọc thì để decision trống; uncertain là một nhãn riêng.

Các mã E dưới đây là **đề xuất tập huấn**. Ví dụ chỉ nêu câu hỏi để người đọc tự đối chiếu, không gán nhãn cho bài. Số thứ tự theo phiếu 30 bài dùng ngày 13/10.

| Mã và định nghĩa | Giữ khi / loại khi | Ví dụ biên trong tập huấn |
|---|---|---|
| E01 — thuật ngữ trùng chữ nhưng khác nghĩa, không có nội dung thuộc (a)–(d). | Giữ khi có bằng chứng cho ít nhất một nhóm; loại theo E01 khi nghĩa của thuật ngữ đã rõ và không có liên hệ nào khác. | Dòng 15, TeMLM: “conformance checklist” kiểm cái gì? Ngoài thuật ngữ đó, abstract có thông tin đối sánh nào theo (d)? |
| E02 — mục tiêu và đầu ra ngoài cả bốn nhóm, không do trùng chữ. | Giữ khi phương pháp hoặc dữ liệu đối sánh thuộc phạm vi; loại theo E02 khi nguồn đủ để xác định ngoài cả bốn nhóm. Thiếu thông tin thì dùng U. | Dòng 4, Ensemble Methods for Multi-label Classification: tập con các nhãn dùng để xây bộ phân loại hay là tập dự đoán trả cho người dùng? |

Không đưa E03 về survey của nháp 08/11 vào bảng mã: cách ghi nhận survey đang chờ quyết. Nếu lý do loại duy nhất thuộc một trong ba câu hỏi đang chờ Bá Thành quyết (hồi quy/hiệu ứng điều trị, ngoài ma trận chính, survey dùng để truy nguồn), ghi decision = uncertain, uncertainty_reason = U04 và chép câu hỏi tương ứng vào unresolved_question. Để trống exclusion_reason. Không dùng E02 trong trường hợp này.

| Mã U | Khi nào dùng | Câu hỏi cần ghi vào unresolved_question |
|---|---|---|
| U01 | Abstract thiếu thông tin | Thiếu thông tin nào để xác định mục tiêu hoặc đầu ra? |
| U02 | Cần toàn văn | Phải kiểm phần phương pháp, định lý hay dữ liệu nào? |
| U03 | Nghi cùng công trình | Cần đối chiếu định danh, phiên bản hay nhóm tác giả nào? |
| U04 | Nghi ngoài phạm vi | Chưa rõ mối liên hệ nào với (a)–(d)? |

Không tự đổi uncertain thành exclude. Dùng [20261109_WP2_MA_LOAI_E_v1.0.csv](../du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv) cho tham số `--ma` của script. Bảng này gồm E01–E02 và U01–U04, thay 20261108_WP2_MA_LY_DO_v0.1.csv của Minh Hiền.

## Câu hỏi quy tắc chờ quyết

Đây là ý kiến Tâm nêu trong trao đổi ngày 09/11, được Codex hỗ trợ biên tập cho rõ. Cả ba **chờ Bá Thành quyết**; không ghi nhãn mới cho bất kỳ bài nào.

1. **Hồi quy/hiệu ứng điều trị:** Từ tên phương pháp hoặc việc trả về một khoảng có đủ để xếp vào (a) không? **Đề xuất của Tâm:** Chưa đủ; đọc rộng hơn để biết phương pháp thực sự xử lý điều gì. **Lý do:** từ khóa không cho biết nhãn đầu vào có dạng partial/set/distribution/credal. Một khoảng đầu ra có thể biểu thị bất định về một đại lượng liên tục. Khi đọc, vẫn xét riêng (b)–(d); chưa chứng minh (a) không đồng nghĩa ngoài toàn bộ phạm vi.
2. **Ngoài ma trận chính:** Chưa thể so trực tiếp với DART có đủ để loại ở bước đầu không? **Đề xuất của Tâm:** Chưa. Đọc mục tiêu và cách làm để xem có liên hệ nào, rồi mới xét khả năng so sánh. **Lý do:** abstract có thể chưa đủ thông tin về phương pháp. Không dùng quyết định cũ của một bài khác làm tiền lệ.
3. **Survey dùng để truy nguồn:** Ghi nhận bài tổng quan liên quan và bài gốc thế nào? **Đề xuất của Tâm:** Ghi include cho survey liên quan dùng làm nền và truy nguồn. Ghi riêng vai trò của survey A và liên kết “tìm thấy B qua A”; so phương pháp dựa trên bài gốc B. **Lý do:** A cho biết các hướng nghiên cứu trước và vị trí của DART; B mới là nguồn để hiểu và đối chiếu phương pháp. Đây chưa phải quy tắc chung đã duyệt cho mọi survey.

## Cách điền và khóa

- Không sửa record_id, title, authors, year, abstract_original. Điền reader_id, decision, exclusion_reason (chỉ mã E khi exclude), uncertainty_reason (chỉ mã U khi uncertain), unresolved_question (bắt buộc với uncertain), supporting_text (đoạn từ nguồn), read_date (YYYY-MM-DD), fulltext_needed và prior_exposure (true/false). Thiếu abstract thì ghi rõ nguồn thiếu, không tự viết chứng cứ thay nguồn.
- DEV-049: tự quyết định dựa trên abstract gốc. Nếu dùng AI dịch/tóm tắt, lưu riêng công cụ, phiên bản, đoạn nguồn, đầu ra và phạm vi theo reader_id/record_id; không hỏi AI để có nhãn hoặc lý do. Không xem lại lịch sử AI, danh sách 191 bài hay phiếu người kia. Tâm đánh dấu prior_exposure=true ở bài đã thấy quyết định AI, gồm 640 bài đã tiếp xúc; dấu này không làm phiếu thành mù hoàn toàn.
- B1 gồm 30 bài của lượt 13/10 và tối đa 20 bài mới. Với toàn bộ 30 bài cũ, cả Trí Tâm (đọc 23/09) và Minh Hiền (đọc 13/10) đều ghi prior_exposure = true trên phiếu riêng. Với bài mới, mỗi người ghi theo tiếp xúc thực tế của mình. Hai người điền riêng; chạy kiem, rồi khoa để ghi SHA-256 từng phiếu trước khi trao đổi. Ba trường hợp quy tắc ở trên chỉ thảo luận ở B1 sau khóa; không họp chốt bài riêng. B1 không tính vào kappa chính.
- Sau B1: sửa hướng dẫn theo nguyên nhân bất đồng, không sửa nhãn tập huấn. Thành chốt quy tắc, phiên bản, ngày khóa hướng dẫn cùng biểu mẫu trước lượt chính. Không bắt đầu đọc chính khi chưa khóa.
- Lượt chính: hai phiếu riêng, khóa SHA-256 trước đối chiếu. Tính đồng thuận thô, kappa ba nhãn và CI trước phân xử; công bố mẫu số, giữ nguyên uncertain. Sau đó ghi xung đột, lý do nguyên văn, người phân xử, ngày và căn cứ riêng. Không loại cuối khi còn câu hỏi chưa giải quyết.

**Dòng nộp BS4:** Cập nhật quy tắc U04, khai báo tiếp xúc và bảng mã tập huấn · đối chiếu phiếu bổ sung, bảng mã và ba đề xuất gốc · PASS kiểm nội dung; PENDING Hiền rà hình thức, Bá Thành quyết quy tắc và khóa hướng dẫn sau B1.
