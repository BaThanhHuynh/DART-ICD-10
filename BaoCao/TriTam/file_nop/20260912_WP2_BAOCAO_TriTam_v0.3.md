# Báo cáo WP2 — Trí Tâm — 2026-09-12 — v0.3

## 1. Đã làm

Theo ủy quyền của Trí Tâm, xác nhận đồng ý **quyết định sàng lọc** trong `20260911_WP2_SCREENING_CONSENSUS_v1.0.csv`: 18 giữ để đối chiếu toàn văn, WP2-018 và WP2-019 chuyển sang tài liệu nền. Không sửa tệp consensus đã chốt. WP2-015 được giữ làm đối chiếu nhiều LLM judges, không gọi đó là đánh giá của bác sĩ.

Đã đối chiếu toàn văn 18 bài và cập nhật `../du_lieu/20260912_WP2_NOVELTY_MATRIX_v0.3.csv`, giữ đúng chín cột. Mỗi dòng có URL toàn văn và lý do giữ; các điều kiện bảo đảm, phần đã đọc và SHA-256 PDF nằm trong [ghi chú toàn văn](20260912_WP2_FULLTEXT_REVIEW_v0.3.md). Hai bài loại có lý do và URL ở cuối ghi chú. Đây là ma trận đối chiếu phục vụ rà soát, chưa là bằng chứng khẳng định tính mới.

**Cả phiếu Trí Tâm và phiếu Bá Thành đều có AI hỗ trợ.** Việc hai phiếu đồng ý, hoặc cùng chấp thuận nhận xét AI, không tạo ra hai lượt đọc độc lập của con người. Xóa dấu trích dẫn AI cũng không thay đổi nguồn gốc đó. Xác nhận ở đây chỉ áp dụng các quyết định giữ/loại, không xác nhận diễn giải “đọc độc lập” trong tài liệu cũ. Người dùng sẽ kiểm tra lại sản phẩm.

Đã xuất trực tiếp PubMed qua E-utilities, arXiv qua Atom API và metadata XML chính thức của ACL Anthology. Tệp gốc, truy vấn, thời điểm, số lượng và hash nằm tại `../du_lieu/20260911_WP2_DATABASE_EXPORTS_v0.3/` và `../du_lieu/20260911_WP2_ACL_EXPORT_v0.3/`. Không dùng kết quả tìm kiếm web thay cho export cơ sở dữ liệu.

Đã cấp mã WP2-021–WP2-606 cho 586 bản ghi mới và thêm vào **cả hai** phiếu `20260912_WP2_SCREENING_TriTam_v0.3.csv` và `20260912_WP2_SCREENING_BaThanh_v0.3.csv`. Mỗi phiếu có 606 bản ghi. Hai mươi dòng cũ được giữ nguyên giá trị để bảo toàn lịch sử; 586 dòng mới để trống decision/ngày đọc. Abstract và toàn bộ nguồn truy vết nằm trong `20260911_WP2_RECORD_REGISTRY_v0.3.json`. URL toàn văn ở dòng mới là liên kết metadata cung cấp, không có nghĩa đã tải hoặc đọc bài đó.

## 2. Cách kiểm chứng

Lệnh từ gốc repo: `.venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260912_WP2_verify_v0.3.py`. Output thật và hash sản phẩm: `../du_lieu/20260912_WP2_VERIFICATION_v0.3.json`. Kiểm số dòng/cột, tập mã giữa hai phiếu, bảo toàn dữ liệu cũ, decision mới trống và đối chiếu 18 mã với consensus. Bảng CSV được kiểm lại giá trị và xem bản dựng trước/sau khi xuất.

Số PRISMA **một phần**, tính từ các phản hồi trực tiếp, tại `../du_lieu/20260911_WP2_PRISMA_PARTIAL_v0.3.json`:

| Bước | Số thật | Diễn giải |
|---|---:|---|
| Lượt xuất hiện qua 12 truy vấn/nguồn | 622 | Có lặp trong và giữa truy vấn |
| arXiv sau khử lặp nội bộ | 456 | Có nhiều bài không đúng phạm vi, chưa loại tại bước tìm |
| PubMed sau khử lặp nội bộ | 149 | Không coi mọi bản ghi là nghiên cứu conformal liên quan |
| ACL sau khử lặp nội bộ | 2 | Tìm trên metadata chính thức đã khóa snapshot |
| Bản ghi nhận diện từ ba nguồn | 607 | Tổng số duy nhất trong từng nguồn |
| Lặp giữa nguồn | 10 | Khử lặp xác định, không fuzzy |
| Bản ghi trực tiếp duy nhất | 597 | Trước sàng lọc |
| Bài discovery cũ không được tìm lại | 9 | Trong 20 bài cũ, 11 được tìm lại |
| Hợp với danh sách cũ | 606 | 597 + 9 |
| Đã sàng lọc ban đầu | 20 | Consensus 18 giữ, 2 loại |
| Bản ghi mới chờ sàng lọc | 586 | Không được tính là đã đọc |
| Bài giữ ban đầu đã đối chiếu toàn văn | 18 | Chưa phải tổng included của review hoàn tất |
| Scopus / WoS / IEEE / ACM | Chưa có | Giá trị thiếu, không phải 0 |

Khử lặp bằng DOI, arXiv ID, ID cơ sở dữ liệu hoặc tiêu đề chuẩn hóa khớp chính xác. Không gộp mờ; giữ mã 20 bài gốc và provenance từng truy vấn. Cần rà thêm các trường hợp cùng công trình nhưng khác tiêu đề/phiên bản trước PRISMA cuối.

## 3. Chưa làm được

Chưa xuất bốn nguồn Scopus, Web of Science, IEEE Xplore, ACM DL. Người dùng xác nhận chưa có quyền truy cập. Lần thử giao diện công khai gặp 403 với Scopus/WoS và lỗi mở URL của công cụ với IEEE/ACM; các lỗi này không chứng minh số kết quả bằng 0. Không sử dụng cơ chế vượt kiểm soát truy cập. WP2 chưa đạt yêu cầu tìm đủ bảy nguồn.

Chưa sàng lọc 586 bản ghi mới, chưa có PRISMA cuối, chưa thiết lập hai lượt đọc độc lập và chưa đạt ngưỡng ma trận 20–30 bài đã rà. Chưa chạy mã tác giả hoặc kiểm độc lập mọi chứng minh. Một số liên kết code/data chưa được xác minh; không biến “có URL” thành “đã tái lập”.

## 4. Giả định đã dùng

Giữ biểu thức 12 truy vấn trong protocol, triển khai cú pháp theo nguồn. PubMed dùng Title/Abstract và hạn ngày xuất bản đến 2026-09-09; arXiv dùng `all:` và hạn ngày nộp đầu tiên đến 2026-09-09. Một bản sửa arXiv truy xuất sau mốc cần được nhận diện bằng version/URL và không coi nội dung sửa sau mốc là đã có trước mốc.

ACL dùng snapshot XML chính thức commit `3ea0b566dfaee462915563ef1bd0f6586257b384`, được website hiển thị cho bản dựng ngày 09/09. So phrase trên title/abstract sau NFKC, casefold, chuẩn hóa dấu câu, AND trong nhánh và OR giữa nhánh; không stemming. Đây là **khác biệt triển khai so với tìm trên giao diện**, cần Bá Thành rà phương pháp trước khi gọi là tìm kiếm đủ chuẩn. Không đồng nhất trường tìm/cách xử lý ngày giữa ba nguồn. Metadata tháng/năm ACL được giữ để sàng lọc, không suy ra ngày xuất bản chính xác từ ngày snapshot.

Nguồn mô tả metadata ACL: [ACL Anthology development](https://aclanthology.org/info/development/). Thời điểm tải và nội dung trả về nằm trong search logs. Xuất trực tiếp không đồng nghĩa tìm kiếm có recall đầy đủ; phạm vi rộng vẫn chứa nghiên cứu ngoài đề tài.

## 5. Kết quả âm / điều không như mong đợi

CRC và Learn then Test đã xử lý nhiều loss; không thể gọi việc kết hợp hai loss là mới. Nhiều target trong PLL chỉ chứa một nhãn đúng ẩn; không tương đương tập nhãn chấp nhận được của DART. APS khác ablation `flat_mass`. WP2-003 ở phiếu Bá Thành cũ có URL trỏ sang WP2-004; ma trận mới dùng đúng PDF 2411.04852v2 và giữ nguyên phiếu cũ làm lịch sử.

WP2-012 và WP2-015 có bước lập luận bảo đảm cần người phụ trách lý thuyết rà thêm. Ghi nhận này là yêu cầu kiểm chứng, chưa là kết luận bác bỏ bài. Việc giữ bài trong ma trận không có nghĩa chấp nhận mọi guarantee của bài.

Kiểm tra xuất bảng phát hiện dòng WP2-016 trong nguồn phiếu Trí Tâm có dấu phẩy ở notes chưa được quote đúng, tạo hai trường tràn. Bản v0.3 nối lại nội dung notes bằng dấu phẩy và bỏ dấu quote dư cuối; không đổi decision hoặc tệp lịch sử. Đây là ngoại lệ sửa cú pháp CSV đối với phát biểu bảo toàn dòng cũ ở trên, được ghi trong JSON kiểm chứng.

## 6. Đề xuất việc tiếp theo

Trí Tâm và Bá Thành kiểm tra ma trận/ghi chú toàn văn, đặc biệt các cờ lý thuyết và khác biệt target. Nhờ người có quyền truy cập hợp lệ xuất bốn nguồn còn thiếu, lưu truy vấn, bộ lọc, số kết quả và tệp gốc. Sau đó khử lặp trên registry hiện hành, cấp mã tiếp theo và sàng lọc cả bản ghi mới, không đánh lại mã cũ. Chỉ chốt PRISMA cuối và đánh giá tính mới khi đủ bằng chứng, đồng thời khai báo AI đúng thực tế.
