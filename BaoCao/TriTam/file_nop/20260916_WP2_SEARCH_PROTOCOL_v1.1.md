# WP2 — Protocol tìm kiếm và sàng lọc v1.1

Ngày ghi trước lượt export mới: 16/09/2026 (Asia/Saigon). Người phụ trách: Trí Tâm.
Nguồn giao việc: PhieuGopY_20260915_TriTam_Tuan01.docx. Bản v1.0 ngày 09/09 giữ nguyên.
Đây là cập nhật quy trình WP2, không sửa protocol mô phỏng hoặc thay phê duyệt của trưởng nhóm.

## 1. Thay đổi so với v1.0

| Ngày | Thay đổi | Lý do | Ảnh hưởng |
|---|---|---|---|
| 16/09 | Khai báo ai_assist và tách đề xuất AI khỏi quyết định/xác nhận người dùng | Phiếu cũ có AI hỗ trợ; không thể coi là hai lượt đọc độc lập | Giữ provenance cũ, không chuyển phê duyệt AI thành lượt đọc độc lập |
| 16/09 | Thay conformal trần bằng cụm CP ở PubMed | Giảm bài đồng âm ngoài lĩnh vực | Số hit thay đổi do truy vấn, không coi bài không tìm lại là đã loại |
| 16/09 | Giới hạn arXiv cs.*, stat.*, math.ST | Giảm vật lý/hình học đồng âm | Có nguy cơ bỏ bài liên ngành ngoài category; ghi nhận giới hạn recall |
| 16/09 | Thêm Q13–Q15 gần miền | Bổ sung coding, multilabel, noisy labels | Cấp mã mới, không đánh lại mã cũ |
| 16/09 | Ghi quy tắc đề xuất loại đồng âm và kiểm tay mẫu 10% | Tránh loại hàng loạt không có kiểm chứng | Mọi quyết định loại vẫn cần người đọc xác nhận; cờ từ khóa không phải quyết định |
| 16/09 | Hash sau chuẩn hóa LF; log giờ thực tế | Hash Windows cũ phụ thuộc CRLF | Hash mới có quy ước rõ; không sửa hash hoặc export lịch sử |

## 2. Phạm vi và tiêu chí

Giữ câu hỏi và tiêu chí (a) partial/set/distribution/credal conformal; (b) hierarchical/structured set prediction, representation complexity; (c) CRC/multi-risk/selective prediction; (d) bất đồng chuyên gia trong medical text/coding/differential diagnosis có thông tin đối sánh. Không bắt buộc medical cho bài phương pháp. Survey dùng truy tìm tài liệu, không coi là baseline gốc.

Giữ mốc kết thúc **09/09/2026** để không trộn cập nhật thời gian với thay đổi truy vấn. Ưu tiên 2021–2026, nền tảng trước đó giữ ngoại lệ có lý do. Không áp lower-year filter lúc export để tránh mất nền tảng; sàng lọc sau. Version arXiv cập nhật sau mốc được đánh dấu, không coi nội dung sửa là đã có trước mốc.

Không loại do kết quả âm, không code, không tiếng Việt hoặc chưa tải được toàn văn. Toàn văn chưa có là awaiting_full_text. Tuần 01 chưa đọc toàn văn bài mới.

## 3. Chính sách AI và xác nhận

- ai_assist: `none` (không hỗ trợ), `extraction` (tải/trích xuất), `suggestion` (có gợi ý giữ/loại/lý do). Giữ mức phản ánh thực tế; không hạ suggestion thành extraction sau khi duyệt.
- AI ghi `ai_suggested_decision` và `ai_suggested_reason` riêng. `decision` chỉ có khi người dùng phản hồi rõ ràng; lưu approved_by/on và bằng chứng chấp thuận.
- Người dùng ngày 16/09 yêu cầu AI soạn trước để xét duyệt và đã duyệt 20 bài cũ. Ghi là **người dùng duyệt đề xuất AI, không mù**. Không suy ra đã tự đọc từng bài, tự viết lý do hoặc hoàn tất yêu cầu đọc độc lập của phiếu tuần 01.
- Trí Tâm tự đọc và ghi lý do khi thực hiện lượt đọc cá nhân theo phân công. Thời điểm đọc chỉ ghi khi người dùng xác nhận; không dùng ngày trợ lý xuất tệp làm ngày đọc.
- Hai phiếu trước đều AI-assisted. “17/20 đồng ý” chỉ mô tả các giá trị ghi trên phiếu, không chứng minh hai người đọc độc lập. Chuẩn bị đính chính, không tự sửa biên bản người khác.
- Phiếu mù cho Minh Hiền chỉ có title và abstract; tên tệp/mapping không lộ quyết định. Không tính kappa trước khi có phiếu người đọc thật và định nghĩa rõ hai lượt được so.

## 4. Truy vấn triển khai trước khi chạy

Ký hiệu **C** trên PubMed:
`("conformal prediction"[tiab] OR "conformal inference"[tiab] OR "conformal risk"[tiab] OR "prediction set*"[tiab])`.
Trong Q01–Q12, chỉ thay term `conformal` trần bằng C; các cụm đặc hiệu khác giữ nguyên.
Term còn lại được quote và gắn [tiab]; mỗi Q là một truy vấn độc lập.

| Q | Nhánh AND/OR gốc |
|---|---|
| Q01 | "partial labels" AND conformal |
| Q02 | "partially labeled" AND "conformal prediction" |
| Q03 | "ambiguous ground truth" AND conformal |
| Q04 | credal AND conformal |
| Q05 | hierarchical AND conformal |
| Q06 | "representation complexity" AND "conformal prediction" |
| Q07 | "conformal risk control" |
| Q08 | diagnosis AND coding AND conformal |
| Q09 | "selective prediction" AND "medical text" |
| Q10 | "expert disagreement" AND "label distribution" |
| Q11 | ("set-valued target" OR "set target" OR "acceptable labels") AND conformal |
| Q12 | ("multiple risks" OR "multi-risk" OR "risk controlling prediction sets") AND conformal |
| Q13 | conformal AND (ICD OR "clinical coding" OR "medical coding" OR "differential diagnosis") |
| Q14 | conformal AND "multi-label" |
| Q15 | conformal AND ("label noise" OR "noisy labels") |

PubMed thêm ngày xuất bản 1800/01/01–2026/09/09, lưu Query Translation, cảnh báo parser và PMID; không coi truy vấn lỗi là 0 kết quả. arXiv dùng all: cho term/phrase, thêm `(cat:cs.* OR cat:stat.* OR cat:math.ST)` và submittedDate tới 202609092359. Term conformal trên arXiv giữ nguyên, kết hợp bộ lọc category theo phiếu giao việc. Lưu category/updated/version để kiểm sau.

## 5. Export, khử lặp và PRISMA

Chỉ chạy mới PubMed/arXiv tuần này. ACL v0.3 giữ nguyên và ghi rõ chưa chạy v1.1; Scopus/WoS/IEEE/ACM chưa có export vẫn null, không phải 0. Không gộp số hit các lượt tìm để gọi là số bài mới.

Export mới vào `du_lieu/20260917_WP2_DATABASE_EXPORTS_v0.4/` theo tên giao việc. Log ghi thời gian thực tế dù chạy sớm hơn mốc gợi ý trong tên. Ghi query ID, biểu thức gửi, URL, thời gian, totalHits, số xuất, trạng thái, lỗi và từng trang phản hồi. Không ghi đè v0.3. Khi lỗi mạng cho phép retry có log, không bỏ qua trang thiếu rồi báo complete.

Chuẩn hóa CRLF/CR thành LF trên phản hồi văn bản trước lưu; SHA-256 của bytes LF là chuẩn kiểm tệp commit. Có thể lưu thêm digest phản hồi thô trong log để phân biệt chuẩn hóa vận chuyển. Với JSON sinh ra, ghi UTF-8/LF; không tự sửa nội dung XML/abstract.

Nối registry v0.3 theo DOI, arXiv ID, database ID hoặc tiêu đề chuẩn hóa khớp chính xác; không fuzzy. Giữ WP2-001…606; cấp mã mới từ WP2-607 theo thứ tự xác định. Nếu một bản ghi mới nối hai mã cũ, ghi conflict cần rà, không âm thầm xóa/đổi mã. Ghi mọi query/source/version, kể cả bản đã có.

PRISMA v0.4 tách lượt tìm mới, unique trong nguồn, lặp giữa nguồn, khớp registry cũ, mã mới và phần còn chờ. Giữ số legacy riêng; bản ghi cũ không xuất hiện trong tìm mới không tự thành exclude. Quyết định được người dùng duyệt và lượt tự đọc độc lập là hai trạng thái khác nhau. Tổng included của systematic review vẫn chưa chốt.

## 6. Phần lõi và đề xuất loại đồng âm

Ưu tiên 20 bài cũ, 8 mã WP2-114/542/109/518/153/579/028/328, rồi các bản ghi có cụm từ vựng CP trong title/abstract và kết quả Q13–Q15. Tập lõi là hợp mã, khử trùng; số “khoảng 144” trong phiếu phải đếm lại với regex lưu trong script.

Từ vựng CP: conformal prediction/inference/risk/classification/regression; prediction set(s); predictive set(s); risk-controlling prediction. Cờ này chỉ chia thứ tự đọc, không chứng minh bài phù hợp. Trường hợp thiếu abstract, có liên hệ tiêu chí (a)–(d), hoặc dùng selective/structured prediction không chứa CP phải giữ để rà.

Đề xuất nhóm đồng âm chỉ khi title/abstract rõ ràng dùng conformal theo hình học/trường vật lý, conformal coating/antenna hoặc radiotherapy mà không có liên hệ tiêu chí. Không loại chỉ vì regex CP không khớp. Ghi lý do theo mã; decision để trống đến khi có người dùng xác nhận.

Sau khi người đọc xác lập tập loại, lấy mẫu ngẫu nhiên không hoàn lại `ceil(0.10*N_excluded)` từ toàn bộ nhóm loại này bằng seed 20260919 và lưu danh sách. Người dùng tự kiểm nguồn từng bài, ghi pass/reinstate/uncertain và ngày; không để AI đánh dấu đã kiểm tay. Nếu phát hiện bài liên quan, dừng chốt loại hàng loạt và rà lại nhóm cùng lý do. Chưa có quyết định loại thì chưa có mẫu kiểm tay hoàn tất.

Phiếu mù: lấy 30 mã không hoàn lại từ tập lõi có abstract, seed 20260917, thứ tự mã trước lấy mẫu. Lưu manifest mã/thứ tự/hash nội bộ; bản gửi chỉ title/abstract. Thiếu abstract không bịa; ghi số loại khỏi sampling frame. Việc đã gửi và người nhận hoàn tất chỉ ghi khi thực sự xảy ra.

## 7. Hoàn tất và giới hạn

Giữ ma trận chính chín cột. Bản ghi chưa đọc để trống quyết định, báo số còn chờ. Bản v1.1 không tự cấp phép claim tính mới hoặc lâm sàng. Báo cáo tuần dùng sáu mục và chỉ nêu việc đã thực hiện; không ghi ngày tương lai là ngày thực hiện.

Tiêu chí kiểm: protocol trước export; mã cũ bất biến; hash LF kiểm được; thiếu nguồn là null; không nhầm AI-approved với independent-human-read; export và quyết định lịch sử bất biến. Governance, generator, alpha/delta/gamma không sửa trong tuần này.
