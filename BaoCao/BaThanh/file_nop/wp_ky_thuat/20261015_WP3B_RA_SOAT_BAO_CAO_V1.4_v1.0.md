# Rà độc lập báo cáo WP3B v1.4 của Trí Tâm

Ngày 15/10/2026. Đối tượng: `BaoCao/TriTam/file_nop/20261014_WP3B_BASELINE_REPORT_v1.4.md` (commit
`9aeb637`). Trợ lý AI rà thay Bá Thành, như lần rà DEV-018 ở biên bản v1.6. Vai rà độc lập WP3B là
của Bá Thành (DEV-020): phiếu này **chưa có hiệu lực** cho tới khi Bá Thành đọc và ký vào biên bản.
Không sửa báo cáo của Trí Tâm, không sửa `docs/DECISION_WP3.md` hay `tri_thuc_bay.md`.

## 1. Kết luận

- **Số đúng.** 624/624 giá trị trong ba bảng khớp với số tính lại từ raw. Sáu khoảng trong lời văn
  cũng đúng.
- **Ghép cặp theo seed đứng vững.** Chạy lại `aps_dual`, `raps_dual` ô `unbalanced_30__id_moderate` bằng mã hiện tại: 400/400 dòng, 46/46 cột giống hệt lưới 11/09. Seed s ở hai khối là cùng một bộ dữ liệu.
- **Lời văn đề xuất cần sửa hai chỗ trước khi áp vào tài liệu** (mục 3, R4 và R5). Cả hai đều là kết
  quả âm hoặc kết quả kém nổi bật đang bị bỏ khỏi đoạn tóm tắt. Nguyên tắc 6.1.5 cấm chọn lọc kết quả.
- **Đồng ý đổi hai tiêu đề** như Trí Tâm đề xuất (R6).

## 2. Đã kiểm gì, kiểm thế nào

Script riêng `BaoCao/BaThanh/du_lieu/20261015_WP3B_ra_soat_v1.0.py`, log
`20261015_WP3B_RA_SOAT_LOG_v1.0.txt` cùng thư mục. Script không import script của Trí Tâm.

1. Đọc thẳng `simulation_v2_runs.csv` của 12 ô ở hai khối. Comparator «Gốc» là `aps_dual`, `raps_dual`
   trong `results/wp3b_confirmatory_20260911/` (đã kiểm `randomize = False` ở mọi dòng). Khối DEV018
   là `aps_rand_dual`, `raps_rand_dual` trong `results/wp3b_dev018_supplementary_20260929/`. Mỗi
   (ô, phương pháp) đủ seed 0–199, không trùng; cây và kịch bản mỗi dòng khớp tên ô.
2. Tính mean và MCSE (SD ddof=1 chia √200), hiệu ghép cặp theo seed, phần trăm tương đối và MCSE theo
   delta method có hiệp phương sai ghép cặp. Cách tính này trùng cách báo cáo mục 2 mô tả.
3. Đọc từng dòng bảng của báo cáo: 48 dòng khối, 24 dòng hiệu, 24 dòng phần trăm. So từng số với số
   tính lại, dung sai nửa đơn vị chữ số cuối. Sai lệch lớn nhất 4,99 × 10⁻⁷ ở bảng 6 chữ số thập phân.
4. Chạy lại một ô bằng mã hiện tại (mục R3).

Môi trường lúc rà: Python 3.14.7, numpy 2.5.2 — không phải môi trường chuẩn 3.13 + 2.5.3. Việc tính
lại chỉ đọc CSV nên không phụ thuộc môi trường; lượt chạy lại ở R3 thì có (xem R3).

## 3. Phát hiện

| Mã | Mức | Nội dung |
|---|---|---|
| R1 | Đạt | 624/624 số khớp (384 số bảng khối, 192 số bảng hiệu, 48 số bảng phần trăm) |
| R2 | Đạt | Khoảng trong lời văn đúng: APS bốn ô dễ, size −68,703 … −63,782 %, precision +143,271 … +173,936 %; overconfident APS +45,630 … +50,171 %; OOD precision APS −30,750 … −24,054 %, RAPS −32,097 … −25,700 % |
| R3 | Đạt | Chạy lại `aps_dual`, `raps_dual` ô `unbalanced_30__id_moderate` (200 seed, `PYTHONHASHSEED=0`, mã ở `94bd332`, cấu hình lấy từ `configs/wp3b/` chỉ giữ hai phương pháp này): 400/400 dòng, 46/46 cột trùng từng ký tự với lưới 11/09. Vậy bộ sinh dữ liệu hiện tại cho đúng dữ liệu 11/09 theo seed, nên ghép cặp với khối DEV018 (chạy trên mã đã vá) là hợp lệ. Giới hạn: một ô trên 12; chạy trên Python 3.14.7, không phải môi trường chuẩn. Không thay được dấu vân tay dữ liệu mà báo cáo mục 3 nói còn thiếu |
| R4 | **Phải sửa** | Ở cả 8 cặp (bốn ô dễ × APS/RAPS), MM **tăng** +0,043 … +0,070 (MCSE ≤ 0,0031, tức trên 13 MCSE), tương đối +32 … +59 %. IC chỉ tăng +0,006 … +0,011. Nghĩa là tập nhỏ hơn và «chính xác» hơn nhưng bỏ sót nhiều khối lượng chuyên gia hơn hẳn. Đoạn đề xuất chỉ viết «IC và MM phải đọc cùng», không nói chiều. Đoạn hiện có ở `DECISION_WP3.md` dòng 95–108 và `tri_thuc_bay.md` §7.5 cũng không nói. Người đọc sẽ hiểu ngẫu nhiên hoá là lợi thuần ở ô dễ |
| R5 | **Phải sửa** | Đoạn tóm tắt bỏ 4/12 ô (`high_ambiguity`, `q_mismatch`): APS size −24,3 … −21,1 %, precision +34,5 … +64,1 %; RAPS size −20,4 … −11,2 %, precision +31,3 … +36,0 %. Số có trong bảng, nhưng đoạn văn chỉ nêu ô dễ, OOD và overconfident |
| R6 | Đồng ý | Tiêu đề «Randomization matters more than the choice of set family» (`DECISION_WP3.md` dòng 95) và «Randomization quan trọng hơn cả việc chọn họ tập» (`tri_thuc_bay.md` §7.5) không được v1.4 kiểm. So randomized với không randomized cùng họ không nói gì về chọn họ tập. Tiêu đề Trí Tâm đề xuất đúng mức |
| R7 | Nên sửa | Tên báo cáo «tác động DEV018» dễ hiểu nhầm. v1.4 đo **tác động của ngẫu nhiên hoá** (rand mới so với không rand). Tác động của **chính DEV-018** là rand cũ (U dùng chung) so với rand mới: tính lại được 89/96 cặp (ô × họ × chỉ số) dời quá 3 MCSE, khớp biên bản v1.6 |
| R8 | Nhỏ | Đoạn tóm tắt chỉ nêu overconfident cho APS; RAPS +44,1 … +46,4 % |

## 4. Đề xuất lời văn (Bá Thành quyết)

Thay đoạn tiếng Anh Trí Tâm đề xuất bằng đoạn có thêm R4, R5:

> In the DEV-018 supplementary comparison against the matching non-randomized family, APS changes
> mean set size by −63.8% to −68.7% and precision by +143.3% to +173.9% across `id_moderate` and
> `long_tail` on both trees, **but missed expert mass rises by +0.043 to +0.070 (absolute) in all
> eight family × cell pairs there, while intersection coverage rises by only +0.006 to +0.011.**
> **Under `high_ambiguity` and `q_mismatch`, size falls by 11–24% and precision rises by 31–64%.**
> Under `ood_cross_chapter`, precision falls by 24.1–30.8% (APS) and 25.7–32.1% (RAPS). Under
> `overconfident_shift`, mean set size rises by 45.6–50.2% (APS) and 44.1–46.4% (RAPS). Ranges are
> min–max over cells, not confidence intervals; per-cell MCSEs are in WP3B report v1.4. These
> supplementary results do not replace the of-record grid.

Đoạn tiếng Việt cho `tri_thuc_bay.md` §7.5 sửa tương tự: thêm một câu «MM tăng +0,043 … +0,070 ở cả
tám cặp ô dễ» và một câu cho `high_ambiguity`/`q_mismatch`.

Áp vào `DECISION_WP3.md`, `tri_thuc_bay.md`, `WP2_GAP_STATEMENT_v0.1.md` là sửa tài liệu đã nghiệm
thu: cần quyết định ghi biên bản, thêm dòng CHANGELOG nhóm «kết quả»; không đổi số of-record.

## 5. Không thuộc phiếu này

Không xét lại DEV-012, không nâng supplementary thành of-record, không xét hash đầu vào và kiểm AST mà
báo cáo mục 2 nói tới (đã nghiệm thu ở biên bản v1.6 QĐ2–QĐ3).
