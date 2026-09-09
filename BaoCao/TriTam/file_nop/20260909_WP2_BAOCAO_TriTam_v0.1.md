# Báo cáo Trí Tâm — 2026-09-09

Phạm vi phiên: khởi động WP2 và rà soát đầu vào WP3 bổ sung. Trích xuất tài liệu được trợ lý hỗ trợ; chưa thay thế hai người đọc độc lập. Các đường dẫn dưới đây tính từ gốc repo.

## 1. Đã làm

| Việc | Sản phẩm | Trạng thái |
|---|---|---|
| A1 — chiến lược tìm kiếm | `BaoCao/TriTam/file_nop/20260909_WP2_SEARCH_PROTOCOL_v1.0.md` | Đã soạn trước lượt tìm web mới; quy định 12 chuỗi lõi, bảy nguồn, tiêu chí và khử trùng. Chưa phải biên bản duyệt của trưởng nhóm. |
| Thực hiện discovery | `BaoCao/TriTam/du_lieu/20260909_WP2_SEARCH_LOG_v0.1.json` | Đã chạy 24 truy vấn web, gồm 12 chuỗi lõi và 12 truy vấn bổ sung để truy nguyên bài/nguồn. Không phải export trực tiếp cơ sở dữ liệu. |
| A3 — ma trận khởi tạo | `BaoCao/TriTam/du_lieu/20260909_WP2_NOVELTY_MATRIX_v0.1.csv` và bản `.md` cùng tên trong `file_nop/` | 20 công trình ứng viên; đủ chín cột, bao phủ bốn nhóm bắt buộc. Chưa nghiệm thu A3. |
| Hồ sơ nguồn | `BaoCao/TriTam/du_lieu/20260909_WP2_EVIDENCE_v0.1.json` | ID, URL gốc, phiên bản khi xác minh được, mức đọc, vị trí nguồn và trích xuất. Phần lớn ở mức abstract; một số có đọc các mục toàn văn liên quan. |
| A2 — bộ đọc độc lập | `BaoCao/TriTam/du_lieu/20260909_WP2_SCREENING_TriTam_v0.1.csv` và `20260909_WP2_SCREENING_BaThanh_v0.1.csv`; hướng dẫn trong `file_nop/20260909_WP2_SCREENING_GUIDE_v0.1.md` | Đã chuẩn bị hai phiếu trống. Chưa có quyết định của Trí Tâm hoặc Bá Thành. |
| Rà baseline | `BaoCao/TriTam/file_nop/20260909_WP3B_BASELINE_AUDIT_v0.1.md` | Đã phân biệt chức năng có sẵn, adaptation họ tập và tái tạo calibrator gốc. Chưa sửa mã. |
| Sổ cá nhân | `AGENTS.md` | Điền tệp trống theo mẫu; giữ phần A/B, điền C1–C7, cập nhật nơi nộp tại phần D theo quy ước hiện hành. Git bỏ qua tệp. |

Chưa thay đổi kết luận WP3, tham số đã khóa hoặc trạng thái nghiệm thu trong governance. Bản CSV/Markdown ma trận là hai cách trình bày cùng dữ liệu, không phải hai nguồn bằng chứng độc lập.

## 2. Cách kiểm chứng

Chạy từ `D:/Dart-ICD/DART-ICD-10`:

```powershell
$env:PYTHONIOENCODING='utf-8'
& .venv/Scripts/python.exe BaoCao/TriTam/du_lieu/20260909_WP2_verify_v1.0.py
```

Output thật, exit 0; log đầy đủ tại `BaoCao/TriTam/du_lieu/20260909_WP2_VERIFICATION_v1.0.txt`:

```text
PASS: 20 unique candidate works; matrix has 9 columns; all rows match source evidence IDs/URLs.
PASS: both screening files have matching 20 IDs; all human decisions/reasons/dates/notes remain blank.
PASS: 24 executed web queries recorded; 7 direct database searches remain pending; PRISMA counts null.
PASS: AGENTS.md preserves template introduction and parts A/B; TriTam parts C1-C7 populated.
PASS: .gitignore:18:AGENTS.md	AGENTS.md
PASS: no tracked diff in algorithms, runners, tests, configs, locked gamma or results.
```

Mức kiểm chứng: tính nhất quán tệp và trạng thái bàn giao, không xác nhận đúng toàn bộ nội dung khoa học. Abstract/đoạn toàn văn được đối chiếu thủ công qua URL nguồn; chưa audit định lý đầy đủ. Script được lưu cho lần đối chiếu bộ v0.1; phiếu có quyết định sau này phải tạo phiên bản mới. Không chạy unit tests thuật toán hoặc mô phỏng vì chưa sửa phần đó.

Đầu phiên đã chạy `.venv/Scripts/python.exe governance/generate_manifest.py --check`, trả exit 1 với output:

```text
Manifest is stale: 2 added, 0 removed, 5 changed.
added: docs/document/~$RT_ICD_BaoCao_ChiTiet_KetQua_Va_NoiDung_DaThucHien_31-07-2026.docx
added: uv.lock
changed: AGENTS.md
changed: BaoCao/BaThanh/du_lieu/20260905_WP1_verification_log_v1.0.txt
changed: dart_icd_simulation_v2.egg-info/PKG-INFO
changed: dart_icd_simulation_v2.egg-info/SOURCES.txt
changed: pyproject.toml
```

Đây là trạng thái trước các sản phẩm WP2 mới. Không chạy lại để khẳng định manifest cuối phiên đạt, không tái sinh manifest. Các tệp mới cần được trưởng nhóm rà trước lần cập nhật manifest tiếp theo. Không sửa các thay đổi `pyproject.toml`/`uv.lock` có sẵn của người dùng.

## 3. Chưa làm được

- Chưa có export truy vấn trực tiếp từ bảy cơ sở dữ liệu. Chưa thử quyền truy cập Scopus/WoS/IEEE/ACM, nên chưa kết luận chúng bị chặn. Việc tìm web được ghi riêng.
- Chưa có hai lượt đọc độc lập, chưa giải quyết bất đồng, chưa có luồng PRISMA với số đếm đầy đủ.
- Chưa đọc toàn văn và xác minh điều kiện guarantee/code/data của mọi công trình. Ma trận có 20 ứng viên không có nghĩa đạt ngưỡng 20–30 bài đã nghiệm thu.
- Chưa chốt gap statement hoặc claim. Việc đó thuộc Bá Thành sau ma trận hoàn chỉnh.
- Chưa cài baseline mới, chưa bổ sung DEV-006 vào runner, chưa chạy xác nhận hoặc thống kê hiệu ứng mới.
- Chưa xử lý manifest toàn repo. Đặc biệt việc manifest liệt kê sổ `AGENTS.md` cá nhân và metadata cài đặt cục bộ cần Bá Thành rà trong WP1.

## 4. Giả định đã dùng

- Bá Thành vẫn là người đọc thứ hai theo báo cáo 05/09; cần đổi nếu nhóm phân công lại. Chưa gửi tin nhắn hoặc phiếu qua kênh ngoài repo.
- Tìm web chỉ là discovery khởi tạo; số kết quả không biết giữ `null`, không thay bằng 0 hoặc tổng URL nhìn thấy.
- Ngày chốt tìm kiếm là 09/09/2026. Bài nền trước 2021 giữ ngoại lệ để truy nguồn baseline; preprint và bản venue được gộp vào một công trình khi đã đối chiếu được.
- Phần chưa được abstract/đoạn đã đọc hỗ trợ ghi “chưa xác minh”; không suy diễn thành “không có”.
- Dùng tên tệp có ngày theo `BaoCao/README.md`. Các tên ngắn không có ngày trong bảng phân công được ánh xạ bằng danh sách sản phẩm §1, không tạo thêm bản sao dễ lệch nhau.

## 5. Kết quả âm / điều không như mong đợi

- Manifest đã không đạt từ đầu phiên, dù tệp sổ cá nhân được Git bỏ qua. Không thể coi cây làm việc này là một release đã kiểm chứng sạch.
- Tài liệu phân công gọi nhóm risk ablation là còn thiếu, nhưng mã/cấu hình đã có các chế độ tương ứng. Cần rà mức hoàn thiện thay vì cài lại từ đầu.
- Abstract không đủ để xác định một baseline “cùng guarantee”; ghi chú Monte Carlo CP trong audit cho thấy phải kiểm biến thể và correction trước khi thiết kế chạy.
- Một số truy vấn rộng trả kết quả ngoài phạm vi; danh sách hiện tại là tập ứng viên được trợ lý trích xuất để khởi động, chưa phải danh sách tuyển đầy đủ dùng cho PRISMA. Không dùng việc tìm được 20 bài để tuyên bố đã hoàn thành rà soát.

## 6. Đề xuất việc tiếp theo

1. Trí Tâm và Bá Thành dùng hai phiếu độc lập, đọc title/abstract trước khi xem ma trận trích xuất; quyết định gốc phải được giữ lại.
2. Thực thi protocol trực tiếp trên các cơ sở dữ liệu, lưu export và nhật ký; xác định người có quyền truy cập các nguồn cần tài khoản. Bổ sung ứng viên rồi sàng lọc theo cùng quy trình.
3. Đọc toàn văn ưu tiên các ID target và CRC trong ma trận; hoàn thiện điều kiện guarantee, công thức, nguồn code/data và phần khác biệt với DART.
4. Viết đặc tả baseline trước khi cài, thống nhất adaptation với Bá Thành/Minh Hiền nếu thay calibrator; xử lý DEV-006 cùng lượt sửa runner.
5. Bá Thành rà các nguyên nhân manifest và phạm vi tệp nên băm; khi tích hợp sản phẩm WP2 mới mới cập nhật manifest có chủ đích.

`AGENTS.md` đã ghi trạng thái, giả định, câu hỏi và kết quả âm của phiên này. Không sao chép giá trị kết quả mô phỏng mới vào sổ riêng.
