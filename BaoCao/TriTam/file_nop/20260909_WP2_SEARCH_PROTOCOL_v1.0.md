# WP2 — Protocol tìm kiếm và sàng lọc

- Người phụ trách: Trí Tâm; người đọc thứ hai: Bá Thành, theo báo cáo tổng hợp 05/09/2026.
- Phiên bản: v1.0, ghi trước lượt tìm kiếm mới ngày 09/09/2026 (Asia/Saigon).
- Phạm vi khóa: câu hỏi, tiêu chí, chuỗi truy vấn và quy trình của đợt WP2 này. Đây không phải phê duyệt của trưởng nhóm và không sửa protocol mô phỏng.
- Mọi sửa đổi tạo phiên bản mới và ghi lý do, ngày, ảnh hưởng vào nhật ký WP2; thay đổi protocol dự án chuyển Bá Thành xử lý deviation.

## 1. Câu hỏi và phạm vi

So sánh DART-ICD với các công trình về target tập/nhãn không đầy đủ, ground truth mơ hồ/phân bố chuyên gia, cấu trúc cây và hiệu chỉnh nhiều rủi ro. Khác biệt phải nằm ở target, guarantee hoặc cấu trúc đầu ra; ngôn ngữ và dataset chỉ là bối cảnh.

Ưu tiên công trình 2021–2026, ngày kết thúc tìm kiếm 09/09/2026. Giữ các nền tảng trước 2021 nếu cần cho baseline hoặc định nghĩa guarantee, ghi rõ ngoại lệ thời gian. Bài sau ngày kết thúc không thuộc đợt này. Không giới hạn quốc gia/ngôn ngữ khi tìm; thiếu bản đọc được phải ghi lý do, không ngầm loại.

## 2. Tiêu chí giữ và loại

Giữ nghiên cứu gốc hoặc bài nền tảng có ít nhất một liên hệ trực tiếp: (a) conformal với partial/set/distribution/credal targets; (b) hierarchical/structured set prediction hoặc representation complexity; (c) conformal risk control, nhiều rủi ro, selective prediction; (d) đánh giá bất đồng chuyên gia trong medical text/coding/differential diagnosis có giá trị đối sánh. Bài survey chỉ làm nguồn truy tìm thêm, không tính là baseline gốc.

Loại theo thứ tự: trùng công trình → ngoài phạm vi → chỉ ứng dụng thông thường không có thông tin đối sánh → không phải nghiên cứu gốc (chuyển danh sách nền) → không truy cập được toàn văn (ghi là chưa đánh giá, không diễn giải như đã đọc). Không loại vì kết quả âm, không có code hay không dùng tiếng Việt. Không suy ra guarantee từ tên bài.

## 3. Chuỗi lõi phải chạy

Mỗi chuỗi là một truy vấn độc lập, không gộp thành một truy vấn rất dài. Truy vấn rộng không áp điều kiện medical bắt buộc để tránh bỏ baseline phương pháp.

| ID | Chuỗi nguyên văn |
|---|---|
| Q01 | "partial labels" conformal |
| Q02 | "partially labeled" "conformal prediction" |
| Q03 | "ambiguous ground truth" conformal |
| Q04 | credal conformal |
| Q05 | hierarchical conformal |
| Q06 | "representation complexity" "conformal prediction" |
| Q07 | "conformal risk control" |
| Q08 | diagnosis coding conformal |
| Q09 | "selective prediction" "medical text" |
| Q10 | "expert disagreement" "label distribution" |
| Q11 | ("set-valued target" OR "set target" OR "acceptable labels") conformal |
| Q12 | ("multiple risks" OR "multi-risk" OR "risk controlling prediction sets") conformal |

Q01–Q10 bao phủ các nhóm từ khóa bắt buộc trong phân công; Q11–Q12 mở rộng cách gọi. Với giao diện không nhận Boolean, chạy từng nhánh OR riêng và lưu chuỗi thực tế. Không tự ghi số hit khi giao diện không trả số.

## 4. Bảy cơ sở dữ liệu và cách ghi nhận

| Cơ sở dữ liệu | Trường dự kiến | Thực hiện và bằng chứng bắt buộc |
|---|---|---|
| Scopus | TITLE-ABS-KEY | Q01–Q12 trong title/abstract/keywords; lưu truy vấn giao diện tạo, bộ lọc năm và export RIS/CSV. Cần quyền truy cập nếu bị chặn. |
| Web of Science | Topic (TS) | Q01–Q12; lưu collection/index, truy vấn, bộ lọc, export. |
| IEEE Xplore | All Metadata | Q01–Q12; ghi trường thực tế, bộ lọc và export. |
| ACM Digital Library | Title/Abstract hoặc All fields khi không có lựa chọn gộp | Q01–Q12; lưu trường thực tế và export. |
| PubMed | Title/Abstract, rồi mở rộng All Fields nếu cần | Q01–Q12; kiểm Query Translation/Search Details và lưu truy vấn được dịch. |
| ACL Anthology | Tìm trên Anthology | Q01–Q12; lưu giao diện/engine, URL và danh sách kết quả. Nếu là Google/site search phải ghi đúng là tìm web, không coi là truy vấn cơ sở dữ liệu độc lập. |
| arXiv | All fields; đối chiếu abstract/title | Q01–Q12; lưu ID, version, ngày gửi và ngày cập nhật; nối preprint với bản venue. |

Chuỗi có toán tử phụ thuộc nền tảng phải kiểm cú pháp trên giao diện trước khi chạy; bảng này không khẳng định đã xác nhận mọi cú pháp. Log luôn lưu chuỗi gửi thực tế, không chỉ Q-ID. Mỗi Q-ID chưa chạy trên cơ sở dữ liệu nào vẫn ở trạng thái `not_run`.

Tìm web trên nguồn gốc (arXiv, PMLR, OpenReview, ACL, nhà xuất bản, trang tác giả) được dùng để khởi tạo ứng viên và truy tìm trích dẫn. Ghi riêng `web_discovery`; không thay thế export trực tiếp từ bảy cơ sở dữ liệu và không được dùng số kết quả web làm mẫu số PRISMA.

## 5. Khử trùng và sàng lọc độc lập

1. Lưu export nguyên bản bất biến cùng database, ngày giờ, truy vấn, số kết quả (để trống nếu không biết), URL và người thực hiện.
2. Khử trùng theo DOI, arXiv ID rồi title chuẩn hóa + tác giả/năm; giữ liên kết mọi bản và chọn bản xuất bản/toàn văn phù hợp. Đổi tên bài giữa preprint và venue phải đối chiếu tác giả/ID, không đếm hai công trình.
3. Đánh mã WP2-001… cho các công trình. Hai bảng đọc độc lập cùng ID, title, abstract/source; không hiển thị quyết định của người kia. Quyết định: `include`, `exclude`, `uncertain`; bắt buộc lý do khi loại.
4. Bảng do trợ lý chuẩn bị chỉ là hỗ trợ trích xuất, không thay cho hai người đọc độc lập. Trí Tâm và Bá Thành tự ghi quyết định. Không điền hộ, không giả lập đồng thuận.
5. Sau khi cả hai nộp mới ghép bảng, đếm bất đồng, thảo luận và ghi người/ngày/cách giải quyết. Không sửa quyết định gốc. Toàn văn không lấy được ghi `awaiting_full_text`.
6. Lập luồng PRISMA từ export và log khử trùng thật: identified → duplicates removed → screened → excluded → full text sought/retrieved → full text excluded (lý do) → included. Để trống số chưa có, không ghi 0 thay cho chưa chạy.

## 6. Trích xuất và ma trận

Ma trận chính có đúng chín cột: `Công trình`, `Target`, `Output`, `Guarantee`, `Hierarchy`, `Multiple risks`, `Medical context`, `Code/data`, `Khác gì DART-ICD`.

Hồ sơ nguồn tách riêng gồm ID, URL/DOI/arXiv, phiên bản, ngày truy cập, đoạn/mục hỗ trợ, mức đọc (`metadata`, `abstract`, `full_text`), trạng thái sàng lọc và điểm còn cần kiểm. Mỗi kết luận guarantee phải có điều kiện/đối tượng rủi ro; abstract không nói thì ghi `chưa xác minh`, không ghi `không có`. Không suy ra clinical validity từ tác vụ medical.

Đầu ra khởi tạo là v0.1 và có thể ít hơn ngưỡng nghiệm thu. Chỉ phát hành ma trận v1.0 khi có 20–30 công trình phù hợp đã qua sàng lọc và đối chiếu toàn văn, bao phủ ít nhất partial-label, ambiguous-ground-truth, hierarchical CP và CRC. Phân biệt bản sao baseline gốc với adaptation vào DART dual-risk. Trưởng nhóm chốt gap statement; ma trận không tự cấp phép claim tính mới.

## 7. Bàn giao và tiêu chí hoàn tất

- `BaoCao/TriTam/file_nop/`: protocol, ma trận đọc được, báo cáo sáu mục.
- `BaoCao/TriTam/du_lieu/`: log tìm kiếm, ứng viên/nguồn, hai bảng sàng lọc độc lập, CSV ma trận, log kiểm chứng.
- Đặt tên có ngày, WP và phiên bản theo `BaoCao/README.md`; đường dẫn chính xác liệt kê trong báo cáo để Bá Thành tìm được.
- A1 hoàn thành khi protocol và các chuỗi tìm kiếm đã được ghi; việc thực thi đầy đủ bảy cơ sở dữ liệu theo dõi riêng, không suy ra từ việc A1 có tệp.
- A2 hoàn thành khi có hai lượt đọc độc lập, giải quyết bất đồng và số luồng có truy vết.
- A3 hoàn thành khi ma trận đạt ngưỡng, đủ chín cột, có bằng chứng toàn văn và quyết định sàng lọc. Chưa đạt thì giữ v0.1.

## 8. Điểm kỹ thuật để chuyển sang WP3 bổ sung

Kiểm tra mã hiện có trước khi cài baseline: `flat_intersection`, `flat_mass`, `flat_dual` đã được cấu hình trong `configs/validation.json`; không đánh dấu nhóm risk là hoàn toàn chưa lập trình. Partial-label và ambiguous-target có thể khác ở calibration/target thay vì set constructor: phải đọc công thức nguồn, đặc tả rõ adaptation và rà soát protocol trước khi ép vào cùng giao diện. Không đổi tên flat rồi coi là một baseline công bố mới.

Đọc γ từ `governance/LOCKED_PARAMETERS.json`, giữ dữ liệu/seed ghép cặp, giữ raw run-level results. DEV-006 (commit và thời gian chạy trong metadata) đi cùng lượt sửa runner. Chưa chạy lại xác nhận khi mới lập protocol WP2.
