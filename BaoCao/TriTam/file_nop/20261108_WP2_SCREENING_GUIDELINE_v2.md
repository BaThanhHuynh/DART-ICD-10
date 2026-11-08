# WP2 — Hướng dẫn sàng lọc tiêu đề và abstract v2 (bản tập huấn)

Lập ngày 08/11/2026 theo hướng dẫn GVHD mục 2.1–2.4. **PENDING — chưa khóa cho lượt chính.** Trí Tâm chuẩn bị; Minh Hiền rà cách áp dụng và biểu mẫu; Bá Thành quyết định phiên bản. Ngày khóa, người duyệt và mã phiên bản khóa: chưa có. Bốn nhóm dưới đây kế thừa mục 2 của protocol v1.4 ngày 05/10; không mở phiếu cũ để tra ví dụ khi đọc. Hướng dẫn không thay truy vấn, cutoff hay quyết định lịch sử.

## 1. Một câu hỏi cho mỗi bản ghi

Đọc abstract gốc: bài giải quyết vấn đề gì, đầu ra là gì, và chi tiết nào cho thấy bài liên quan ít nhất một nhóm dưới đây?

| Nhóm | Dấu hiệu cần tìm |
|---|---|
| (a) | Phương pháp conformal dùng nhãn một phần, nhãn dạng tập, phân phối nhãn hoặc credal set. |
| (b) | Quan hệ phân cấp hoặc ràng buộc cấu trúc tham gia vào tập dự đoán, cách biểu diễn tập hay độ phức tạp biểu diễn. |
| (c) | Conformal risk control, nhiều rủi ro hoặc selective prediction: xác định rủi ro nào được xét, hoặc khi nào mô hình nhận/từ chối dự đoán. Không bắt buộc mọi phương pháp selective đều có định lý conformal. |
| (d) | Bất đồng chuyên gia trong văn bản y khoa, gán mã hoặc chẩn đoán phân biệt, có thông tin dùng để đối sánh. |

Một nhóm là đủ để giữ đọc tiếp. Miền ngoài y khoa, kết quả âm hoặc chưa lấy được toàn văn không phải lý do loại. Không suy từ một từ khóa. Survey có thể phục vụ truy nguồn; ghi rõ mục đích, không biến survey thành một baseline gốc.

## 2. Ba nhãn và mã lý do

- **include:** có bằng chứng cụ thể dẫn tới ít nhất một nhóm. Ghi nhóm và đoạn nguồn; đây là giữ để đánh giá tiếp, chưa phải nghiên cứu cuối cùng.
- **exclude:** nguồn đủ thông tin để xác định ngoài cả bốn nhóm. Ghi một mã chính và một câu nêu đối tượng/đầu ra thực tế. E01: thuật ngữ trùng chữ nhưng khác nghĩa; E02: phương pháp đích khác và không có liên hệ (a)–(d); E03: tài liệu ngoài phạm vi đánh giá chính, ví dụ tổng quan chỉ dùng truy nguồn. Với E03 ghi nơi theo dõi truy nguồn nếu có. Nếu survey có thông tin đối sánh thuộc phạm vi, đánh giá thông tin đó trước.
- **uncertain:** có điểm chưa giải quyết. Ghi mã, câu hỏi cụ thể, nguồn hoặc hành động cần kiểm: U01 abstract thiếu/không đủ thông tin; U02 cần toàn văn để phân biệt hai cách hiểu; U03 nghi cùng công trình; U04 nghi ngoài phạm vi nhưng bằng chứng chưa đủ. Không ghi uncertain thành ô trống, không tự đổi thành exclude.

**Ví dụ giả định để tập huấn, không lấy từ phiếu dự án:**

| Tình huống | Cách ghi |
|---|---|
| Tập dự đoán là các nút trên cây loài; thực nghiệm cho kết quả âm | include (b); ghi câu mô tả đầu ra trên cây. |
| Abstract mô tả lớp phủ “conformal” và chỉ đo độ bền của lớp phủ | exclude E01; ghi nghĩa vật liệu và đại lượng đo. |
| Chỉ có tiêu đề “Dự đoán trong hệ phân cấp”, không có abstract | uncertain U01; hỏi phân cấp nằm trong dữ liệu hay trong tập đầu ra; tìm abstract theo URL/DOI. |
| Abstract nói “chọn lọc” nhưng không rõ chọn đặc trưng hay từ chối dự đoán | uncertain U02/U04 theo chỗ thiếu; ghi câu hỏi cần giải đáp thay vì đoán. |
| Hai bản có tiêu đề gần nhau, nhóm tác giả chồng lấn | uncertain U03; ghi mã liên quan để đối chiếu DOI/PMID/arXiv, phiên bản và tác giả. Chưa gộp hoặc xóa. |

## 3. Điền phiếu độc lập

Tâm và Hiền dùng cùng danh mục chuẩn, mỗi người một phiếu riêng. Không mở nhãn/lý do AI, danh sách ưu tiên cũ hoặc phiếu của nhau. Nếu đã thấy bài, nhận xét hay đáp án, ghi prior_exposure và mô tả ngắn; không gọi là mù hoàn toàn. Ưu tiên đọc abstract gốc; AI chỉ được dịch/tóm tắt: lưu tên công cụ, phiên bản (không biết thì ghi rõ), đoạn nguồn, đầu ra và phạm vi hỗ trợ. Không hỏi AI nên giữ hay loại và không nhờ AI viết lý do người đọc.

Mỗi dòng có record_id, reader_id, decision, exclusion_reason, uncertainty_reason, supporting_text, read_date (YYYY-MM-DD), fulltext_needed, prior_exposure. supporting_text là đoạn ngắn từ nguồn, thêm vị trí nếu có; nếu không có abstract, ghi rõ nguồn thiếu và phần tiêu đề đã đọc. Lý do loại chỉ điền cho exclude; câu hỏi chưa giải quyết chỉ điền cho uncertain. include ghi nhóm tiêu chí cùng căn cứ. Chưa đọc thì để decision trống trong bản làm việc, không tính là phản hồi. Thông tin AI lưu trong nhật ký đi kèm, nối bằng record_id và reader_id.

## 4. Tập huấn, khóa và đối chiếu

1. Hai người tập huấn trên 30–50 bản ghi riêng, có ví dụ biên. Ghi danh sách mã và nguồn trước khi đọc, tách khỏi mẫu báo cáo đồng thuận chính; vẫn theo dõi đầy đủ mọi bản ghi đủ điều kiện và công khai mẫu số. Hai người điền riêng rồi mới trao đổi chỗ hiểu khác nhau.
2. Chỉnh hướng dẫn theo nguyên nhân bất đồng; ghi thay đổi, ngày và người duyệt. Khóa cùng phiên bản hướng dẫn, danh mục, biểu mẫu và quy tắc mẫu số **trước** lượt chính. Không sửa nhãn tập huấn để tăng kappa.
3. Hai người sàng lọc riêng toàn bộ danh mục đủ điều kiện, kể cả mã bổ sung qua tìm kiếm mới. Khóa từng phiếu có ngày và hash trước khi mở đối chiếu. Kiểm một dòng/người/mã, đủ hai phản hồi; thiếu thì ghi pending.
4. Trên nhãn ban đầu, trước phân xử, lập bảng 3×3, đồng thuận thô, Cohen kappa, CI, mẫu số và mức tiếp xúc/hỗ trợ. Không bỏ uncertain hoặc thay nhãn bằng quyết định về sau. Nếu thấp, phân tích nguyên nhân; chỉ sửa hướng dẫn cho vòng mới có phiên bản.
5. Giữ nguyên hai phiếu; ghi bất đồng vào WP2_CONFLICTS.csv: mã, hai nhãn và lý do nguyên văn, căn cứ, người phân xử, kết luận, ngày. Nếu có include hoặc uncertain thì chưa được loại cuối khi vấn đề chưa giải quyết. Hai uncertain giống nhau vẫn phải xác minh câu hỏi, dù tính là đồng thuận nhãn ban đầu. Không thống nhất được thì chuyển người phân xử độc lập do nhóm chỉ định. Sau phân xử mới chốt tập đọc toàn văn.
6. Nghiệm thu khi mọi mã đủ điều kiện có hai lượt đọc truy vết được, mọi bất đồng đã xử lý, số lượng khớp và có người kiểm độc lập. Kappa và audit cũ chỉ là lịch sử; không dùng thay lượt mới.

**Trước khi khóa:** Hiền rà mã E/U và biểu mẫu; Tâm–Hiền thử 30–50 bài; Thành ghi quyết định phiên bản. Chưa thực hiện ba bước này tại ngày lập.
