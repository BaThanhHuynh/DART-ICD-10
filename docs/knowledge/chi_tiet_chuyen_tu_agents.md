# DART-ICD-10 — khối chuyển nguyên văn từ AGENTS.md (15/11/2026)

> Bản gốc sao lưu: `~/.claude/harness/sao-luu/2026-11-15/rut-gon/DART-ICD-10-AGENTS.md`. Nội dung dưới đây là nguyên văn.

## Dòng 6–23 của AGENTS.md cũ

## 0. TRA NHANH — đang làm gì thì mở cái gì

| Đang làm | Mở |
|---|---|
| Chạy lại kết quả xác nhận | §3 — **đúng thứ tự**; sai thứ tự là để việc chọn γ rò rỉ vào phép so sánh |
| Tham số lượt xác nhận (seed, α, δ, lưới γ) | `docs/knowledge/tham_so_xac_nhan.md` |
| Tìm một hàm, một tệp; vai trò từng tệp governance | `docs/knowledge/ban_do_repo.md` · luật cứng governance ở §4 |
| Cần một con số đã khoá | §5 — mỗi số một nguồn duy nhất, đọc từ nguồn, đừng nhớ lại |
| Cần số của MedicalGraph | `docs/knowledge/so_lieu_medicalgraph.md` — README repo đó **lệch** of-record |
| Sắp tuyên bố điều gì trong bài | §6 — sáu nguyên tắc, ba điều cấm tuyên bố |
| Chạm WP4/WP5/WP6/WP7 (sổ mã, pilot) | `docs/knowledge/luat_pilot.md` — năm việc không được làm |
| Kết quả lạ, hành vi không như mong đợi | `docs/knowledge/tri_thuc_bay.md` — **tra trước khi debug** |
| Thêm baseline hoặc họ tập mới | 🔴 `tri_thuc_bay.md` §7.3 — phải đi qua `build_family_sequence` |
| Gói việc nào đang ở đâu | `docs/knowledge/trang_thai_wp.md` |
| Tra một mã mục tri thức (7.3, 5.1…) | `docs/knowledge/chi_muc.md` → tệp nào, dòng nào |
| Truy lại một phiên làm việc cũ | `history/` — mỗi ngày một tệp, `history/CHI_MUC.md` để tra |
| Điều phối người, giao việc | `PHAN_CONG.md` — **không lên git** |
| Đặt tên tệp, ghi CHANGELOG | §10 quy ước |

## Dòng 27–30 của AGENTS.md cũ

- Quy tắc **chính**: `D:\codevstdio\CLAUDE.md` (§1–16) và `C:\Users\dell\.claude\CLAUDE.md`. Quy tắc **phụ**:
  file này — **chỉ làm chặt thêm**. Mâu thuẫn về hành vi → CLAUDE.md thắng; về sự thật dự án (đường dẫn, tên
  module, ngưỡng số liệu) → file này thắng.
- Scratchpad của phiên là nơi duy nhất để tệp tạm. Không để tệp rác trong repo.

## Dòng 55–75 của AGENTS.md cũ

**Tái lập kết quả xác nhận — THỨ TỰ BẮT BUỘC.** γ được chọn trên luồng seed tách rời và khoá vào tệp **trước**
khi bất kỳ lượt xác nhận nào đọc tới. Chạy sai thứ tự là để việc chọn tham số rò rỉ vào phép so sánh:

```bash
.venv/Scripts/python.exe experiments/run_v2.py --config configs/validation_gamma.json --output results/validation_gamma
```

```bash
.venv/Scripts/python.exe experiments/select_gamma.py
```

```bash
sh experiments/run_confirmatory.sh
```

```bash
.venv/Scripts/python.exe experiments/decision_report.py
```

`select_gamma.py` **từ chối khoá** nếu `seed_offset` của validation chồng lấn luồng seed xác nhận. Đó là tính
năng, không phải lỗi.

## Dòng 79–85 của AGENTS.md cũ

Bản đồ mã, thư mục và vai trò từng tệp governance → `docs/knowledge/ban_do_repo.md`. Ba luật cứng ở lại đây:

- 🔴 `dart_icd_v2/families.py` → `build_family_sequence` là **cổng vào duy nhất** cho mọi họ tập.
- 🔴 `governance/WP8_THRESHOLDS.json` là nguồn **duy nhất** của mọi ngưỡng go/no-go + quy tắc đọc CI (DEV-015).
  Sửa một ngưỡng = sửa cả tệp này, cả `WP8_GO_NOGO_RULES_v1.0.md`, cả `DEVIATION_LOG.csv`, trong **cùng một commit**.
- 🔴 `governance/DEVIATION_LOG.csv`: `impact` **đóng băng tại lúc duyệt** — tiến độ về sau ghi ở `applied_on`,
  quyết định đổi thì thêm dòng mới, không sửa dòng cũ (DEV-019).

## Dòng 103–109 của AGENTS.md cũ

- **5.1 Tham số lượt xác nhận** → `docs/knowledge/tham_so_xac_nhan.md` (seed, α, δ, số lần lặp, 12 ô, lưới γ,
  hàm chọn). Phải nhớ: **`λ_T = λ_E = 1,0` là GIẢ ĐỊNH**, báo cáo gốc không cho hệ số (DEV-002).
- **5.2 Kết luận WP3:** **giữ HNCS như biến thể có điều kiện, không phải phương pháp chính vô điều kiện.** Có lợi
  2/12 ô (cả hai đều là `q_mismatch`), có hại 0/12 ô, không phân biệt được với baseline phẳng ở 10/12 ô.
- **5.3 Số của MedicalGraph** → `docs/knowledge/so_lieu_medicalgraph.md`. 🔴 **Không lấy từ `README.md` của repo
  đó** — nó lệch `so_lieu_chot.json` ở MRR/Hit@5; `so_lieu_chot.json` là of-record. **Khoảng cách 87,67 % → 3,31 %
  là toàn bộ lý do DART-ICD tồn tại**: cùng một hệ thống, đề thi do nó ra so với đề thi do bác sĩ ra.

## Dòng 115–120 của AGENTS.md cũ

1. **Không thay đổi** `A_sup`, `A_cond`, `q_vote`, `q_sup` trong pilot nếu chưa có biên bản sửa protocol.
2. **Không dùng cùng một tập dữ liệu** để chọn mô hình, chọn γ, hiệu chỉnh conformal và đánh giá cuối.
3. **Không tuyên bố guarantee trên OOD.** Chỉ báo cáo coverage thực nghiệm, hoặc kết quả sau tái hiệu chỉnh.
4. **Không gọi nhiệm vụ này là clinical coding hoặc chẩn đoán tự động.**
5. **Không chọn lọc chỉ các kịch bản HNCS có lợi.** Phải báo cáo cả kết quả âm.
6. **Mọi thay đổi** mã, guideline, sổ mã, dữ liệu phải có phiên bản, ngày khoá và log sai lệch.

## Dòng 124–127 của AGENTS.md cũ

- **Không tuyên bố tính mới.** WP2 chưa làm. Cấm chữ «first» · «novel» · «đầu tiên».
- **Không tuyên bố gì về lâm sàng.** Mọi bằng chứng là mô phỏng tổng hợp.
- **Không tuyên bố bảo đảm dưới OOD.** Số đo thật: `ood_cross_chapter` coverage tụt về **0,53** so với mục tiêu
  0,90. Mọi phương pháp đều hỏng, như chúng phải thế.

## Dòng 135–138 của AGENTS.md cũ

→ `docs/knowledge/tri_thuc_bay.md`, 10 mục. **Tra trước khi debug** — phần lớn hành vi lạ của repo này đã có lời
giải ở đó. Ba mục hay cần nhất: **§7.3** baseline phải đi qua `build_family_sequence`, không thì mất tính ghép
cặp · **§7.1** γ chọn sai chỗ đảo ngược kết luận khoa học · **§7.9** luôn gọi `.venv/Scripts/python.exe`, đặt
`PYTHONIOENCODING=utf-8`.

## Dòng 142–143 của AGENTS.md cũ

→ `docs/knowledge/trang_thai_wp.md` (đổi thường xuyên nên để ở đó). **Hai nút thắt phải chạy SONG SONG, không
nối tiếp:** nhánh A — định vị phương pháp: WP2 + baseline còn thiếu · nhánh B — chuẩn bị pilot: WP4 + WP5 + WP6.

## Dòng 147–152 của AGENTS.md cũ

→ `PHAN_CONG.md` ở gốc repo. 🔴 **Tệp đó đã được `.gitignore`**, cùng lý do với file này: nó chứa ma trận khối
lượng · độ khó từng người, cố ý không cho lên git. Bản giao việc cho thành viên là
`docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` (có theo dõi), cố ý **không ghi** khối lượng và độ khó — trao đổi với thành
viên thì dùng ngôn ngữ bản đó.

🔴 **`AGENTS.md` và `PHAN_CONG.md` đều KHÔNG được git sao lưu. Mất máy là mất cả hai.**

## Dòng 156–162 của AGENTS.md cũ

- **Đặt tên tệp mới của dự án:** `YYYYMMDD_<workpackage>_<artifact>_vX.Y.ext`. Không dùng tên «final» cho tới khi
  release được khoá.
- **Raw annotation là bất biến.** Mọi bản sửa tạo tệp mới.
- Mọi kết quả phải kèm config, seed, commit hash và thời gian chạy.
- `CHANGELOG.md` tách riêng thay đổi **mã · dữ liệu · protocol · kết quả**, để một thay đổi kết quả không bao giờ
  bị nhầm là thay đổi mã.
- Ánh xạ bố cục repo sang sơ đồ thư mục đánh số của tài liệu hướng dẫn (mục 14.2): `ban_do_repo.md` BD.3.

## Dòng 168–182 của AGENTS.md cũ

- **Giải xong một lỗi khó** → `tri_thuc_bay.md`, dạng *triệu chứng → nguyên nhân → cách sửa → vì sao đúng*. Lỗi đã
  có bản vá vĩnh viễn trong mã thì **xoá khỏi đó**: nó là lịch sử, không còn là tri thức.
- **Cuối mỗi phiên** → `history/YYYY-MM-DD.md` (trần 200 dòng, chạm thì cắt sang `_phan2`). 🔴 Tiêu đề mục dạng
  `### N.3 <nói rõ mục đó là gì>` — **có mã, và tiêu đề tự nói được nội dung**; chỉ mục lấy nguyên câu tiêu đề làm
  mô tả, nên tiêu đề rỗng nghĩa («Việc đã làm») vào chỉ mục vẫn vô dụng.
- `N` là **ngày trong tháng** (phiên 19/09: `19.1`, `19.2`…). Công cụ chỉ nhận tiền tố **1–2 chữ số** hoặc **1–3
  chữ in hoa** — viết `0919.1` thì mục bị bỏ qua lặng lẽ. Mã duy nhất trong cả thư mục: hết tháng dồn tệp cũ sang
  `history/archive/`.
- **Mục cuối cùng của mỗi tệp luôn là «việc còn treo»** — phiên sau đọc đúng mục đó là làm tiếp được. Rồi sinh
  lại hai chỉ mục:

```
python ~/.claude/harness/harness.py chi-muc history history/CHI_MUC.md --ghi-de
python ~/.claude/harness/harness.py chi-muc docs/knowledge docs/knowledge/chi_muc.md --ghi-de
```

## Dòng 184–185 của AGENTS.md cũ

**Đừng để file này phình lại.** Trần **12 KB** (`CLAUDE.md` §12) — nó nạp lại ở mọi lượt gọi. Tri thức tra cứu
mới thì thêm tệp trong `docs/knowledge/` và một dòng trỏ ở §0, không viết thẳng vào đây.
