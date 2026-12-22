# Quyết định và điểm lệch · v1.5 (D01)

- **Ngày:** 2026-12-22 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI, theo uỷ quyền trong phiên.
  **Bá Thành ký 22/12/2026** QĐ33–QĐ38 có hiệu lực từ ngày ký. QĐ35 (người đọc A chỉ đọc bài chưa dính AI) và QĐ36 (Minh
  Hiền tự viết lại mục 2–3 báo cáo B1) là hai lựa chọn Bá Thành chốt trong phiên 22/12.
- **Thay cho:** `20261209_DECISION_AND_DEVIATION_v1.4.md` (giữ nguyên). v1.5 thêm QĐ33–QĐ38, ghi DEV-059 vào
  `governance/DEVIATION_LOG.csv`, cập nhật trạng thái WP. QĐ1–QĐ32 giữ như v1.4.
- **Quy tắc giữ nguyên** (GVHD mục 8): mỗi dòng «xong» dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL / PENDING.
- **Giới hạn của bản soạn (§6.4):** trợ lý chỉ kiểm cấu trúc, băm, chạy lại lệnh và rà nguồn gốc. Trợ lý **không** đọc
  hay đánh giá nội dung nhãn, lý do sàng lọc, mục «Bài lệch» và «Nguyên nhân» của báo cáo B1.

## 1. Quyết định ngày 22/12

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ33 | **Dữ liệu chỉ do người làm (`AGENTS.md` §6.4, 19/12).** AI không viết, gán, dịch, tóm tắt, đề xuất, sửa hay rà nội dung dữ liệu nghiên cứu; chỉ viết và chạy mã, dựng phiếu trống, kiểm cấu trúc, băm, chép máy móc, rà nguồn gốc. Người đã xem đầu ra AI về một mục thì không đọc, không gán mục đó. Thay phần «AI dịch / tóm tắt» của DEV-049 và bước «AI chuẩn hoá mã» của guideline v2.3. Phiếu trống cho người làm lại: `BaoCao/BaThanh/file_nop/20261219_MAU_GAN_NHAN_v1.0/`. | `history/2026-12-19.md` mục 19.1 | **DEV-059** | **Bá Thành ký ngày 22/12** |
| QĐ34 | **Nhận bài Văn Hoàng 16/12 — PASS cả ba.** Xoá 6 tệp thừa (`ce21d5c`); D07 v1.3 ghi chữ ký WP8 (`898686e`); WP6 v1.5, D08 v1.4 chỉ sửa đường dẫn (`07f1596`). Mọi ô nghiệm thu của hướng dẫn v2.0 đạt; 0 đường dẫn gãy trong ba tệp. Nộp 16/12, sớm hơn hạn 17–19/12. **WP8: chữ ký QC đủ** (dòng 192 tệp gốc, `7a515a7`). | Ba commit trên; `git ls-files` ba tệp thừa ra 0 | — | **Bá Thành ký ngày 22/12** |
| QĐ35 | **Nhận bài Trí Tâm 11–18/12 và WP2 lượt chính.** (a) Nhật ký dùng AI (`419887f`) PASS, trễ 1 ngày. Phiếu 05/12 không khoá được vì phiếu chuẩn trống (nhãn AI nằm ở bản review riêng ngoài repo, đã băm): nhận bảng băm 12 tệp (Zalo 13/12) thay log `PHIEU_AI`. Bằng chứng 05/12 giữ ngoài repo; chỉ bảng băm lên git, nhãn AI không lên git. (b) Thêm 70 dòng vào cuối nhật ký đã nộp (`b5f5821`, `git diff --numstat` ra `70 0`): nhận làm ngoại lệ vì phiếu BS2 của Minh Hiền cho thêm ở cuối; từ nay sửa = tệp mới. (c) Phiếu A v1.1 khoá 18/12 16:21:58, trễ 5 ngày; `kiem` PASS, `chua doc: 0`. Codex đã chép `R_A` và `true` vào 100 ô cột F, N trước khi khoá: từ nay AI không ghi vào ô nào của phiếu. Tâm tự chạy so cột giữa bản gốc và bản khoá. (d) **Lượt chính:** Tâm vẫn là người đọc A, nhưng chỉ đọc bài Tâm chưa từng thấy đầu ra AI. Trong tệp sàng lọc của Tâm, 621/669 bài lượt chính có quyết định AI (DEV-017), nên người đọc A đọc được nhiều nhất 48 bài. Cả hai người đọc lập và khoá bảng tiếp xúc theo từng bài trước khi mở lượt chính. | `BaoCao/TriTam/du_lieu/20261218_WP2_B1_KHOA_LOG_v1.0.csv`; `BaoCao/MinhHien/file_nop/20261221_RA_BAI_TRI_TAM_v1.3.md`; `BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py` | DEV-059 | **Bá Thành ký ngày 22/12** |
| QĐ36 | **B1 — báo cáo Minh Hiền v1.0.** Mục 1 (số) PASS: chạy lại lệnh so ra đúng (n = 50, đồng thuận thô 42/50, kappa 0,7133), JSON trùng từng trường. Mục 2–3: dòng 62 ghi Claude soạn cột «câu guideline» và hai cột «nguyên nhân» ngày 21/12, sau ngày ra §6.4 → **Làm lại.** Minh Hiền tự viết lại mục 2–3 ở v1.1, không AI, ghi rõ đã từng xem bản AI soạn. B1 vẫn dùng để góp ý guideline (tập huấn, không vào kappa chính); mục 4 thêm giới hạn §6.4: người đọc A đã thấy nhãn AI cả 50 bài. Không phải lỗi riêng của em: §6.4 chưa có dòng DEV, chưa báo nhóm trước 21/12. | `BaoCao/MinhHien/file_nop/20261221_WP2_B1_BAO_CAO_v1.0.md` dòng 62; `BaoCao/MinhHien/du_lieu/20261221_WP2_B1_KAPPA_v1.0.json` | DEV-059 | **Bá Thành ký ngày 22/12** |
| QĐ37 | **Mở lượt chính WP2 khi đủ ba điều:** hai bảng tiếp xúc đã khoá; báo cáo B1 v1.1 đạt; Bá Thành chốt guideline v2.4 (bỏ bước AI, sửa theo B1 v1.1). Trước đó không ai tạo phiếu lượt chính. | — | DEV-059 | **Bá Thành ký ngày 22/12** |
| QĐ38 | **Hạn mới.** Trí Tâm: so cột + giờ đọc **24/12**; bảng tiếp xúc R_A **28/12**. Minh Hiền: báo cáo B1 v1.1 **27/12**; bảng tiếp xúc R_B **28/12**; rà bài Tâm **29/12**. Văn Hoàng: diễn tập bộ phiếu trống bằng chữ giả **29/12**. | Ba tệp `20261222_NHAN_XET_*` | — | **Bá Thành ký ngày 22/12** |

## 2. Trạng thái từng WP

| WP | Trạng thái | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đã khoanh nguyên nhân hash seed | QĐ27; chờ GVHD chọn (a) hay (b) | PENDING |
| WP2 | B1 đã so (tập huấn, dính AI phía A) | Báo cáo B1 v1.1; hai bảng tiếp xúc; guideline v2.4 (QĐ37). Sàng lọc cũ (640 quyết định AI) và ma trận chỉ là lịch sử (DEV-059) | PENDING |
| WP3 | Kết luận đã hiệu đính | Baseline v1.7 PASS (QĐ29). Chờ quyết: mã mô phỏng do AI viết có tính là vi phạm §6.4 không | PASS (baseline) |
| WP4 | Sổ mã v1.0/v1.1 dính AI | Làm lại bằng phiếu 1 (hội đồng / bác sĩ). Khi khoá: đổi `CODEBOOK_FILE` trong `experiments/analyze_pilot.py` + dòng DEV | PENDING |
| WP5 | 20 ca cũ dính AI (`synthetic_ai_draft`) | Làm lại bằng phiếu 2 (người viết ca). Quy tắc gán nhãn do người viết (.txt) trước khi sinh phiếu 3 | PENDING |
| WP6 | Phòng khám thay HĐĐĐ (QĐ16) | Hồ sơ v1.5, D08 v1.4 (`07f1596`); chưa có văn bản phòng khám | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3; pilot chưa thu ca nào | Đóng |
| WP8 | Rules v1.1 ký đủ | Chữ ký QC Văn Hoàng 10/12 (`7a515a7`, QĐ34) | PASS (rules) |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

## 3. Mười tệp nộp (GVHD mục 8)

| Mã | Tệp hiện có | Người | Trạng thái |
|---|---|---|---|
| D01 | tệp này | Bá Thành | v1.5, Bá Thành ký ngày 22/12 |
| D02 | `20261113_WP2_MASTER_REGISTRY_v2.2.csv` | Trí Tâm | Khoá (DEV-053) |
| D03 | `WP2_DOUBLE_SCREENING_v2.csv` | Trí Tâm, Minh Hiền | PENDING — sau QĐ37 |
| D04 | `BaoCao/TriTam/file_nop/20261201_WP2_PRISMA_v1.2.md` | Trí Tâm | PASS 02/12; dựng lại sau lượt chính |
| D05 | `WP2_NOVELTY_MATRIX_VERIFIED` | Trí Tâm, Minh Hiền | PENDING; ma trận cũ dính AI (DEV-059) |
| D06 | `20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md` | Trí Tâm | Duyệt 16/11 |
| D07 | `BaoCao/VanHoang/file_nop/20261216_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md` | Văn Hoàng | v1.3 PASS (QĐ34) |
| D08 | `BaoCao/VanHoang/file_nop/20261216_WP6_ETHICS_AND_CASE_PROVENANCE_v1.4.md` | Văn Hoàng, Bá Thành | v1.4 PASS (QĐ34) |
| D09 | `BaoCao/MinhHien/file_nop/20261121_WP8_PREPILOT_VALIDATION_v1.0.md` | Minh Hiền | Nộp 21/11 |
| D10 | `BaoCao/BaThanh/file_nop/gui_thay/20261130_WEEKLY_REPORT_v1.1.md` | Bá Thành | Nháp 30/11 |

## 4. Việc riêng của Bá Thành

Làm trong phiên 22/12: rà bài 11–21/12 của ba người · DEV-059 · tệp này · hai script
(`BaoCao/BaThanh/du_lieu/20261222_WP2_bang_tiep_xuc_v1.0.py`, `…/20261222_WP2_so_cot_phieu_v1.0.py`) · ba hướng
dẫn `20261222_NHAN_XET_*`.

Còn lại, chỉ Bá Thành làm được:

1. Đã ký tệp này (Bá Thành ký ngày 22/12). Commit + push **trước 23/12** cùng `governance/DEVIATION_LOG.csv`, hai script, bộ phiếu trống
   `BaoCao/BaThanh/file_nop/20261219_MAU_GAN_NHAN_v1.0/`, script `BaoCao/BaThanh/du_lieu/20261219_WP5_mau_gan_nhan_v1.0.py`,
   ba hướng dẫn và nhật ký 19/12, 22/12. Thành viên chỉ có những gì đã push.
2. Zalo: báo cả nhóm luật §6.4 (thành viên chưa đọc được `AGENTS.md`, tệp đó không lên git); gửi ba .docx.
3. Chốt guideline WP2 v2.4 sau B1 v1.1 (QĐ37). Đây là quy tắc sàng lọc: Bá Thành tự viết, không AI.
4. Quyết vùng xám §6.4: mã mô phỏng WP3 và các script do AI viết.
5. Tìm hội đồng / bác sĩ điền phiếu 1 và người viết ca điền phiếu 2 (WP4, WP5).
6. Vẫn treo: thư GVHD (`20261130_THU_GVHD_BON_CAU_HOI_v1.0.md`), văn bản phòng khám, bốn câu mục 7 kế hoạch thử ca
   mới của Văn Hoàng, báo cáo tuần 2.
