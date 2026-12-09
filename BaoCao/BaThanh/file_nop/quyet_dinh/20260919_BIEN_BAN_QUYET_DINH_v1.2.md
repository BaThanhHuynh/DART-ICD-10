# Biên bản quyết định — v1.2

- **Ngày:** 2026-09-19
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Nối tiếp:** `20260916_WP8_BIEN_BAN_QUYET_DINH_v1.1.md`
- **Phạm vi:** kỳ này không chỉ WP8. Năm quyết định thuộc WP3 (randomized-U), WP1 (quy tắc
  ghi sai lệch), WP1 (đồng bộ bảng kiểm kê), quy tắc so sánh F-01, và WP1 (đổi đầu mối
  điều phối).
- **Căn cứ:**
  - `BaoCao/TriTam/file_nop/20260918_WP3B_DE_XUAT_DEVIATION_U_v0.1.md` — đề xuất randomized-U
  - `BaoCao/TriTam/du_lieu/20260918_WP3B_RANDOMIZED_U_AB_v0.1/` — chứng cứ A/B một ô, 200 dataset
  - `BaoCao/TriTam/file_nop/20260918_F01_COMPARISON_PROTOCOL_v1.1.md` — quy tắc so ba tầng
  - `BaoCao/TriTam/file_nop/20260916_GOVERNANCE_DE_XUAT_TriTam_v0.1.md` — đề xuất governance
  - `BaoCao/TriTam/du_lieu/20260916_GOVERNANCE_DOCX_AUDIT_v0.1.json` — so từng trường DEV-006/008
  - `BaoCao/MinhHien/file_nop/20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md` §5 — Minh Hiền
    đồng thuận quy tắc so ba tầng ngày 15/09

> 🔴 **Trạng thái dữ liệu khi ra năm quyết định này: vẫn chưa có một ca pilot nào.** Sổ mã WP4
> chưa khoá, 20 ca đào tạo chưa bác sĩ nào gán. Không quyết định nào dưới đây đụng tới α, δ,
> lưới γ hay γ đã khoá.

---

## Quyết định 1 — Duyệt sửa randomized-U, trong phạm vi hẹp

**Chốt: duyệt, có điều kiện.** Ghi thành **DEV-018**.

**Vấn đề.** Hai họ dựa trên điểm có ngẫu nhiên hoá — APS và RAPS — rút vector U từ
`default_rng([method.seed, stream])`. Trong đó không có `dataset_seed`, nên **cùng một vector
U được dùng lại ở cả 200 lần lặp**. Hệ quả: bộ Monte Carlo đang đo biến thiên của dữ liệu khi
U đã bị giữ cố định ở đúng một lần rút, chứ không lấy trung bình trên U. Độ bất định báo ra
vì thế nhỏ hơn thực tế.

**Sửa được duyệt.** Truyền `dataset_seed` vào chỗ dựng họ tập và rút U bằng
`default_rng([method.seed, dataset_seed, stream])`, luồng calibration = 1, test = 2. Giữ
chung số ngẫu nhiên giữa APS và RAPS để hai họ vẫn so được với nhau.

**Bốn điều không đổi:** α, δ, lưới γ, `k_reg`, `lambda` và γ đã khoá giữ nguyên; bộ sinh dữ
liệu không đụng tới; kết quả of-record không bị thay; các họ tất định (flat, HNCS, CRSVP) không
liên quan vì chúng không rút U.

**Vì sao duyệt được mà không phải chạy lại cả lưới.** Quyết định A của DEV-012 vẫn đứng: giữ
of-record, không sửa bộ sinh dữ liệu. Sửa U nằm gọn trong phương án A — chỉ chạy lại các biến
thể có ngẫu nhiên hoá, vào **thư mục mới**, dán nhãn bổ sung. Và theo điều kiện của DEV-008,
APS/RAPS vốn **không vào G2**, nên không ô nào của bảng quyết định có thể lật vì thay đổi này.

**Năm bài kiểm bắt buộc phải xanh trước khi vá mã production:**

1. cùng `method` / `dataset` / `stream` thì U lặp lại đúng;
2. đổi `dataset` thì U đổi;
3. calibration và test dùng hai luồng khác nhau;
4. thêm hoặc đổi thứ tự phương pháp **không** làm đổi dữ liệu;
5. các phương pháp tất định giữ nguyên từng bit.

**Chưa áp dụng.** Vá mã và viết test là việc của Trí Tâm.

---

## Quyết định 2 — Ký quy tắc so sánh F-01 v1.1

**Chốt: ký, áp dụng từ 19/09.** Ghi vào `ARTIFACT_STATUS.csv`, không cần dòng sai lệch vì
đây là quy tắc kiểm chứng, không đổi protocol khoa học nào.

Từ nay mọi phép so hai tệp đi qua ba tầng: **băm bytes nguyên bản** (kiểm toàn vẹn) → **băm
sau khi đổi CRLF thành LF** (chuẩn cho tệp văn bản mới) → **so CSV theo khoá** (kiểm schema,
khoá duy nhất, rồi so từng chuỗi giá trị).

Hai điều cấm đi kèm: không coi lệch bytes là bất đồng về phương pháp, và **không dùng sai số
cho phép để xoá một khác biệt giá trị** ở tầng ba.

Minh Hiền đã đồng thuận nội dung này ngày 15/09. Chữ ký hôm nay chỉ chuyển nó từ «đã thống
nhất» thành «bắt buộc».

---

## Quyết định 3 — Trường `impact` đóng băng tại lúc duyệt

**Chốt: không thêm cột, không thêm tệp.** Ghi thành **DEV-019**.

**Vấn đề Trí Tâm phát hiện.** Commit `e16ecaa` đã **ghi đè** trường `impact` của DEV-006 và
DEV-008 bằng một bản cập nhật tiến độ ngày 12/09. Hai trường `approved_by` và `applied_on` vẫn
còn, nên hai dòng vẫn đọc như đã được duyệt — trong khi **câu chữ mà chữ ký đó duyệt đã bị
thay**. Git còn lịch sử, nhưng sổ thì không.

**Quy tắc từ nay:**

| Trường | Chứa gì |
|---|---|
| `impact` | Sai lệch này **làm gì**, đúng như lúc duyệt. Đóng băng, không sửa về sau |
| `applied_on` | Ngày, và **đã xảy ra gì kể từ đó**. Đây là chỗ ghi tiến độ |
| dòng mới | Khi bản thân **quyết định** đổi, không phải khi tiến độ đổi |

**Đã áp ngược lại:** trả `impact` của DEV-006 và DEV-008 về nguyên văn lúc duyệt, dời câu chữ
tiến độ 12/09 sang `applied_on`. Không mất chữ nào — chỉ đổi chỗ.

**Vì sao từ chối hai phương án Trí Tâm đưa ra.** Một sổ cập nhật riêng, hoặc một cột
`status_update`, đều tạo ra nơi thứ hai để tra cùng một sự thật. `CLAUDE.md` §12 có một luật
cho việc này: một nguồn cho mỗi sự thật. Vấn đề ở đây là **thói quen ghi**, không phải thiếu
chỗ ghi — và thói quen thì sửa bằng luật, không sửa bằng schema.

---

## Quyết định 4 — Đồng bộ bảng kiểm kê cho lưới 200 seed

**Chốt: `complete_scientifically_accepted`.**

Dòng `results/wp3b_confirmatory_20260911` trong `ARTIFACT_STATUS.csv` vẫn ghi
`complete_pending_scientific_review`, chậm hơn `DEVIATION_LOG.csv` ba ngày — DEV-008 đã nghiệm
thu khoa học từ 16/09 sau lượt rà độc lập của Minh Hiền.

Cùng loại lỗi với DEV-016: **một dòng khai sai trong sổ che mất trạng thái thật.** Lần trước
nó che một việc chưa ai làm; lần này nó che một việc đã xong. Cả hai đều nguy hiểm như nhau.

Bốn điều cấm dùng vẫn giữ và nói rõ hơn: không thay kết quả of-record (DEV-012 đã chốt giữ);
CP không vào G2; không so hơn kém về kích thước tập giữa CP và họ dual-risk; không tuyên bố
bảo đảm dưới lệch phân phối.

---

## Quyết định 5 — Chuyển đầu mối điều phối phần Trí Tâm sang Minh Hiền

**Chốt: chuyển điều phối, giữ riêng vai rà độc lập.** Ghi thành **DEV-020**.

Từ 19/09, Minh Hiền là đầu mối cho WP2 và WP3-bổ sung. **Trí Tâm vẫn làm phần việc của
mình**; Minh Hiền duyệt, đôn đốc và báo lại. Tôi làm việc trực tiếp với Minh Hiền và
Văn Hoàng.

**Một thứ không chuyển theo: vai rà độc lập WP3B. Tôi giữ.**

Lý do cụ thể, không phải nguyên tắc chung: lượt rà ngày 15/09 của Minh Hiền **chính là
bằng chứng** để DEV-008 được nghiệm thu khoa học. Nếu cô ấy vừa chịu trách nhiệm phần
WP3B vừa rà phần đó, thì hai chuyện xảy ra cùng lúc: DEV-008 yếu đi **về sau**, và năm
bài kiểm bắt buộc của DEV-018 không còn ai xác nhận độc lập.

DEV-008 **giữ nguyên hiệu lực**, vì lượt rà 15/09 diễn ra trước thay đổi này và theo
cách sắp xếp cũ. Từ 19/09 trở đi, năm bài kiểm của DEV-018 và mọi lượt nghiệm thu WP3B
về sau do tôi ký.

Đã cập nhật bảng phân công ở `AGENTS.md` §9.1, bảng rủi ro §9.3, và
`docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` §3.1 — bản thành viên đọc được.

**Rủi ro mới tôi tự ghi cho mình:** Minh Hiền đang nợ hai món code (DEV-014, DEV-015)
và hai món tài liệu. Giao thêm việc điều phối có thể làm bốn món đó đứng lại. Dấu hiệu
phải can thiệp: hết kỳ tới mà `analyze_pilot.py` vẫn chưa đọc `WP8_THRESHOLDS.json`.

---

## Việc còn treo, không quyết được ở đây

**Bản Word báo cáo 31/07 đổi bytes giữa hai commit** (`894ab6c` và `0a42c37`). Văn bản chính
giống nhau, nhưng bytes và nhiều phần XML khác. Kiểm text không chứng minh được bố cục mọi
trang còn nguyên, và **không ai xác định được lần lưu đó là vô ý hay có chủ ý** — người biết
là người đã mở tệp. Giữ nguyên tệp hiện hành cho tới khi có câu trả lời. Nếu là lưu nhầm thì
khôi phục nguyên blob `894ab6c` trong một commit riêng, không kéo theo `pyproject`/`uv.lock`.

---

## Kiểm chứng

Chạy ngày 2026-09-19 trên nhánh `main`, sau khi áp DEV-017…DEV-020.

```
.venv/Scripts/python.exe -m unittest discover -s tests
Ran 181 tests

OK
```

```
.venv/Scripts/python.exe governance/generate_manifest.py --check
Manifest matches the tree
```

Không tệp mã nguồn nào bị sửa trong kỳ này. Bốn quyết định trên đều là quyết định quản trị.
