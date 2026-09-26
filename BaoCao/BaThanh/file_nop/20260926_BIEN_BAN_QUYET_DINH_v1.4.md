# Biên bản quyết định — v1.4

- **Ngày:** 2026-09-26
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Nối tiếp:** `20260923_BIEN_BAN_QUYET_DINH_v1.3.md`
- **Phạm vi:** hai việc đang chờ chữ ký Bá Thành — DEV-018 (gói rà của Trí Tâm, 22/09) và
  mục 3 thư Văn Hoàng 23/09 — cùng một chốt quản trị về `history/`.
- **Căn cứ:**
  - `BaoCao/TriTam/file_nop/20260922_DEV018_GOI_RA_SOAT_v0.1.md` — gói rà DEV-018
  - `BaoCao/TriTam/du_lieu/20260922_DEV018_CANDIDATE_v0.1.patch` và `.json` — bản vá và hash
  - `tests/test_randomized_u.py` — năm kiểm nghiệm thu
  - `BaoCao/VanHoang/file_nop/20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md` mục 1, phần «Mục 3»
  - `governance/DEVIATION_LOG.csv` — DEV-012, DEV-018, DEV-019
- **Cách làm:** phần kiểm kỹ thuật do trợ lý AI làm theo ủy quyền của Bá Thành trong phiên
  26/09. Bá Thành không tự đọc bản vá; quyết định ký là của Bá Thành. Ghi rõ để không ai
  đọc nhầm đây là một lượt rà của người.

> 🔴 **Vẫn chưa có một ca pilot nào.** Không quyết định nào dưới đây đụng tới α, δ, lưới γ,
> γ đã khoá hay kết quả of-record.

---

## Quyết định 1 — Ký nghiệm thu bản vá ứng viên DEV-018

**Chốt: ký.** DEV-018 được duyệt có điều kiện ngày 19/09: năm kiểm phải đạt trước khi bản vá
vào production, và mọi kết quả mới gắn nhãn bổ sung. Điều kiện thứ nhất nay đã thoả.

**Đã kiểm** (26/09, trên bản sao `git worktree` riêng tách từ `df3adaa`, xoá ngay sau khi kiểm):

| Kiểm | Kết quả |
|---|---|
| Hash `dart_icd_v2/simulation.py`, `experiments/run_v2.py` hiện tại so với hash `before` trong tệp `.json` | Khớp — bản vá viết trên đúng mã đang chạy |
| `git apply` bản vá | Áp sạch; hash sau vá khớp hash `candidate` |
| Năm kiểm trên mã hiện tại, `PYTHONHASHSEED=0` | Kiểm 1–3 đỏ, 4–5 xanh — khớp log `BEFORE` của Trí Tâm |
| Năm kiểm trên bản vá | 5/5 xanh |
| Toàn bộ suite trên bản vá, `PYTHONHASHSEED=0` | 212 test, OK |

**Rà nội dung:**

- Bản vá chỉ đổi đúng thứ DEV-018 duyệt: RNG `[method.seed, dataset_seed, stream]`,
  calibration = 1, test = 2 (`_SPLIT_STREAM`). Không chạm bộ sinh dữ liệu, α, δ, γ.
- Cả bốn chỗ gọi `build_case_sequences` trong mã chạy (hai trong `simulation.py`, hai trong
  `run_v2.py`) đều truyền dataset seed.
- Khoá cache trong `run_v2._task_worker` không chứa dataset seed, nhưng cache chỉ sống trong
  một task, tức một dataset seed. U không lẫn giữa các dataset.
- Năm kiểm khớp một-một với năm điều kiện của DEV-018. Kiểm 1 kiểm luôn việc APS và RAPS
  dùng chung U khi cùng method seed.

**Hai ghi chú, không chặn việc áp:**

1. `build_case_sequences` để `dataset_seed = 0` làm mặc định. Chỗ gọi mới quên truyền seed sẽ
   lặng lẽ dùng một U cho mọi dataset — đúng lỗi DEV-018. Kiểm 1–2 chỉ canh hai runner hiện
   có. Khi áp, nên cân nhắc bỏ giá trị mặc định để quên truyền là báo lỗi ngay.
2. Kiểm 5 chỉ xanh khi `PYTHONHASHSEED=0` — `docs/knowledge/tri_thuc_bay.md` §7.12.

**Việc tiếp theo — Trí Tâm:** áp bản vá vào production; chạy riêng các biến thể randomized
vào một thư mục bổ sung mới, ghi `PYTHONHASHSEED` và runtime; không thay raw of-record
(DEV-012 phương án A). Sau khi áp, kiểm 1–3 của bộ test chuẩn phải xanh.

**Ghi sổ:** cột `applied_on` của DEV-018 cập nhật ngày 26/09. Cột `impact` giữ nguyên (DEV-019).

---

## Quyết định 2 — 20 ca đào tạo WP5 nằm ngoài cổng WP6

**Chốt: xác nhận.** Trả lời mục 3 thư Văn Hoàng ngày 23/09.

20 ca trong `BaoCao/VanHoang/du_lieu/20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv` là ca tự
dựng, không chứa dữ liệu bệnh nhân thật (`AGENTS.md` §2: mọi nhãn và mọi cây trong repo là
tổng hợp). Luật WP6 «không đưa ca thật vào workbook và không gửi gì cho bác sĩ trước khi có
xác nhận đạo đức» vì vậy không chặn buổi thử guideline trên 20 ca này.

**Giới hạn của xác nhận này:**

- Chỉ áp cho 20 ca đào tạo và buổi thử guideline.
- Pilot 100 ca (WP7) và mọi ca có nguồn thật vẫn phải qua đủ cổng WP6. Hồ sơ
  `20260911_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.2.md` vẫn chưa nộp.
- Không ghi tên thật của bác sĩ vào repo; chỉ dùng mã `D01`–`D07`, `ADJ01`.

**Hệ quả:** Văn Hoàng gửi được thư mời ba bác sĩ (mục 2 cùng tệp) sau khi điền các ô `[…]`
(số giờ, khoảng ngày, người gửi).

---

## Quyết định 3 — `history/` giữ trên git

**Chốt: giữ**, như quyết định 19/09. Commit `2b14e23` của Trí Tâm (24/09) gỡ `history/` khỏi
theo dõi trên nhánh của Trí Tâm; main sau khi gộp (`df3adaa`) vẫn theo dõi cả bốn tệp. Giữ
nguyên trạng thái của main, không sửa `.gitignore`. Lý do: nhật ký là thứ nối các phiên và các
máy với nhau; bỏ khỏi git thì mất máy là mất nhật ký.

---

## Việc chưa làm được trong repo

- Hẹn hội đồng chọn 12–15 mã; mời bác sĩ duyệt 23 mã và 20 ca; mời ba bác sĩ thử guideline;
  ký nộp hồ sơ WP6. Cả bốn việc cần người thật. Thư nháp đã có sẵn ở
  `BaoCao/VanHoang/file_nop/20260923_WP5_THU_MOI_VA_CAU_HOI_v1.0.md` (mục 2 và 3).
- Commit: Bá Thành tự làm.
