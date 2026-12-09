# Biên bản quyết định — WP8 — v1.1

- **Ngày:** 2026-09-16
- **Người quyết:** Bá Thành (trưởng nhóm)
- **Nối tiếp:** `20260911_WP8_BIEN_BAN_QUYET_DINH_v1.0.md`
- **Căn cứ:**
  - `BaoCao/MinhHien/file_nop/20260911_WP8_PHAN_HOI_BA_THANH_v0.1.md` — bốn việc Minh Hiền gom lại ở cuối tệp
  - `BaoCao/MinhHien/file_nop/20260915_WP8_H4_WP3B_CONFIRMATORY_REVIEW_v0.1.md` — bản rà độc lập lưới 200 seed
  - `BaoCao/TriTam/file_nop/20260912_WP3B_BASELINE_REPORT_v1.0.md` — báo cáo baseline v1.0
  - `BaoCao/TriTam/du_lieu/20260912_WP3B_HASHSEED_PROBE_v1.0.json` — bằng chứng lỗi phụ thuộc hash seed

> 🔴 **Trạng thái dữ liệu khi ra bốn quyết định này: vẫn chưa có một ca pilot nào.** Sổ mã WP4
> chưa khoá, 20 ca đào tạo chưa bác sĩ nào gán. Đây là điều kiện để biên bản có giá trị —
> ngưỡng và mẫu số chốt **sau** khi nhìn thấy dữ liệu thì toàn bộ pilot mất giá trị chứng minh.

---

## Quyết định 1 — Quy tắc đọc khoảng tin cậy cho bốn vế không phải tỷ lệ

**Chốt: phương án (B) — chỉ theo khoảng tin cậy.** Ghi thành **DEV-014**.

Bốn vế G3b (κ), G5b (Spearman), G5a và G1c (JSD trung vị) không đọc được bằng quy tắc §1
của tài liệu go/no-go, vì §1 viết cho tỷ lệ trên n = 100 và biên 8 điểm của nó được hiệu chỉnh
cho đúng độ rộng đó.

Từ nay bốn vế này đọc như sau: **khớp** khi cả khoảng tin cậy 95% nằm phía khớp; **không khớp
rõ** khi cả khoảng nằm phía kia; còn lại là **vùng xám**. Không áp biên 8 điểm.

**Vì sao không chọn (A) hay (C).** Biên 8 điểm không có nghĩa với κ và Spearman — chúng không
phải tỷ lệ, nên phương án (A) sẽ áp một con số hiệu chỉnh cho tỷ lệ lên hai đại lượng khác
loại. Phương án (C), tức giữ cách đọc theo điểm ước lượng, thì giấu mất độ bất định: trên dữ
liệu giả, khoảng tin cậy của κ là [0,310 ; 0,468] và của Spearman là [0,242 ; 0,908] — cả hai
đều chứa ngưỡng của chính mình. Đọc theo điểm ở đó là ra kết luận cứng trên dữ liệu gần như
không có thông tin.

**Hệ quả tôi chấp nhận:** nhiều vế sẽ rơi vào vùng xám hơn. Vùng xám xử theo §4 — thu thêm ca,
hoặc quyết theo hướng thận trọng hơn. Không bao giờ bằng cách nới ngưỡng.

**Đã ghi vào:** `WP8_GO_NOGO_RULES_v1.0.md` §1.1 (mới) · `governance/WP8_THRESHOLDS.json`
→ `reading_rule.ci_only_rule` · `governance/DEVIATION_LOG.csv` DEV-014.

**Còn nợ:** `experiments/analyze_pilot.py` vẫn đọc bốn vế này theo điểm ước lượng. Việc sửa mã
thuộc Minh Hiền. **Tới khi sửa xong, tài liệu và mã lệch nhau ở đúng bốn vế đó** — tôi ghi rõ
chỗ lệch này ngay trong §1.1 thay vì để nó âm thầm, đúng cách Minh Hiền đã làm với vế G1 hồi
10/09.

---

## Quyết định 2 — VH-5: mẫu số cho các đại lượng chia cho N_ca

**Chốt: `in_codebook`.** Ghi thành **DEV-013**.

Mẫu số của mọi đại lượng chia cho số ca — M03 (dòng G6), M05 (dòng G4), M09 (dòng G1) — là
`N_ca` **trừ đi** số ca được phân xử là nằm ngoài sổ mã. Một mẫu số cho cả ba, không trộn.

**Vì sao.** Câu hỏi của pilot là «bác sĩ có bất đồng trên những ca mà sổ mã phủ không». Một ca
nằm ngoài sổ mã là lỗi **độ phủ của sổ mã** — đó là việc của WP4, đo riêng — chứ không phải
chuyện thiếu thông tin lâm sàng. Để lẫn hai loại vào một mẫu số thì G6 và G1 sẽ nói về hai
quần thể khác nhau.

**🔴 Điều tôi phải ghi ra, vì nó bất lợi cho chính lựa chọn của tôi.** Chọn `in_codebook` nâng
P(G1a đạt) từ 39,9% lên 50,0% ở mức bất đồng thật 20%, và nâng P(G6 kích hoạt) từ 1,1% lên
3,1%. Nói cách khác, lựa chọn này làm dòng GO **dễ đạt hơn**. Thứ duy nhất giữ cho nó không
phải là chọn-cho-có-lợi là việc nó được chốt **trước khi có dữ liệu**. Số liệu lấy từ
`BaoCao/MinhHien/du_lieu/20260911_WP8_VH5_MAU_SO_OUTPUT_v0.1.txt`.

**Chưa chốt phần còn lại của VH-5.** Cờ `out_of_codebook_flag` vẫn để `false`. Bật cờ nghĩa là
sổ gán nhãn phải có thêm một cột, mà cột ấy thuộc protocol gán nhãn — **cần Văn Hoàng trả lời
trước**. Bật cờ là bước 2 của cùng dòng DEV-013.

**Đã ghi vào:** `configs/pilot_analysis.json` → `out_of_codebook_denominator: "in_codebook"` ·
`governance/DEVIATION_LOG.csv` DEV-013.

---

## Quyết định 3 — Nghiệm thu lưới 200 seed WP3B, và xử lý DEV-012

**Chốt: nghiệm thu lưới; giữ nguyên kết quả of-record; không sửa bộ sinh dữ liệu.**

**Phần nghiệm thu (DEV-008).** Tôi chấp nhận lưới `results/wp3b_confirmatory_20260911` làm bằng
chứng bổ sung, căn cứ bản rà độc lập của Minh Hiền: checklist F4 đạt 10/10, sai số chuẩn ghép
cặp chỉ bằng 0,016 lần sai số không ghép cặp, 12/12 khối cùng một bộ mã nguồn khớp byte với
bản checkout, và 0/7 200 dòng lệch γ khoá. Điều kiện của DEV-008 giữ nguyên: các comparator
kiểu CP đọc theo §4.3 bản rà 11/09 và **không** vào dòng G2.

**Phần DEV-012 — lỗi phụ thuộc hash seed.** Giữ kết quả of-record, không sửa bộ sinh dữ liệu.

Lý do: hai lượt dữ liệu khác nhau thật — Trí Tâm đếm được 320 314 giá trị lệch — nhưng **không
quyết định nào bị lật**. G2 ra 2/12 ở cả hai lượt, đúng hai ô `q_mismatch`. Năm giá trị đổi
trong bảng quyết định chỉ chuyển qua lại giữa `negligible` và `indistinguishable`, mà hai nhãn
này đều không tính là tốt lên hay xấu đi. Sửa thứ tự duyệt trong bộ sinh sẽ làm dữ liệu
validation đổi theo, tức phải chạy lại toàn bộ lượt chọn γ — chi phí lớn cho một thay đổi không
đổi kết luận nào.

**Đổi lại, tôi chấp nhận một hạn chế vĩnh viễn** và ghi nó ra thay vì giấu: mọi con số ở mức
từng lượt chạy, khi trích ngang hai lượt, **phải nói rõ nó đến từ lượt nào**. Đã ghi thành hạn
chế số 11 trong `docs/KNOWN_LIMITATIONS.md`.

**Đã ghi vào:** `governance/DEVIATION_LOG.csv` — cập nhật ô `impact` của DEV-008 và ô
`approved_by`/`applied_on` của DEV-012 · `docs/KNOWN_LIMITATIONS.md` mục 11 ·
`governance/ARTIFACT_STATUS.csv` giữ nguyên dòng `results/wp3b_confirmatory_20260911`.

---

## Quyết định 4 — Tệp ngưỡng máy đọc được

**Chốt: duyệt.** Ghi thành **DEV-015**. Tệp đã tạo: `governance/WP8_THRESHOLDS.json`.

Tệp này là **nguồn duy nhất** của mọi ngưỡng go/no-go. Nội dung chép nguyên từ bảng §2 của
`WP8_GO_NOGO_RULES_v1.0.md` sau DEV-010 và DEV-011, cộng quy tắc đọc CI của DEV-014. Không có
con số nào mới.

**Vì sao.** DEV-010 đã cho thấy rủi ro này có thật chứ không phải lo xa: dòng G1 đổi trong tài
liệu, còn trong mã thì không có gì báo hiệu, và chỗ lệch tồn tại cho tới khi Minh Hiền đọc ra.
Hai bản sao của một ngưỡng là nhiều hơn một bản.

**Luật sửa từ nay:** đổi một ngưỡng thì phải đổi cả tệp JSON, cả tài liệu go/no-go, và ghi một
dòng trong `DEVIATION_LOG.csv` — **trong cùng một commit**.

**Còn nợ, thuộc Minh Hiền:** chuyển `analyze_pilot.py` sang đọc tệp này và dừng khi thiếu tệp;
xoá hằng `THRESHOLDS` ở dòng 61; viết một test kiểm mỗi giá trị trong JSON xuất hiện đúng ở
dòng tương ứng của bảng §2.

---

## Việc vẫn chưa chốt được, và vì sao

| Việc | Vướng ai | Vì sao tôi không tự chốt |
|---|---|---|
| Mã ẩn danh của bác sĩ chính (`retest_primary_annotator`) | **Văn Hoàng** | Mã ẩn danh do sổ gán nhãn sinh ra. Sổ chưa tồn tại, nên chưa có mã nào để chọn. Chốt bừa `D01` bây giờ là đặt tên cho một thứ chưa có |
| Bật cờ `out_of_codebook_flag` (bước 2 của DEV-013) | **Văn Hoàng** | Bật cờ nghĩa là thêm một cột vào sổ gán nhãn và một cột vào bảng phân xử. Đó là protocol gán nhãn, không phải phân tích |
| F-01: ghi thành ngoại lệ tái lập hay chuyển sang phép cộng chính xác | **Trí Tâm** | Tâm là người viết quy tắc ba tầng và là người phải sống với hệ quả. Tôi chờ đề xuất của Tâm rồi ký |
| Gap statement lên v1.0 | **Trí Tâm** | `ARTIFACT_STATUS.csv` cấm định vị bài trước khi có ma trận tính mới. Ma trận đang ở v0.3 và mới xong 3/7 nguồn. Viết v1.0 bây giờ là vi phạm chính luật tôi đặt ra |

---

## Chữ ký

| Vai trò | Người | Ngày | Ghi chú |
|---|---|---|---|
| Trưởng nhóm | Bá Thành | **2026-09-16** | Ký bốn quyết định trên khi chưa có dữ liệu pilot |
| Statistics | Minh Hiền | *(chờ)* | Xác nhận DEV-013 và DEV-014 khớp SAP v1.0, sau khi sửa `analyze_pilot.py` |
| Literature + Algorithm | Trí Tâm | *(chờ)* | Xác nhận phần DEV-008 và DEV-012 ở quyết định 3 |
| Data + Annotation QC | Văn Hoàng | *(chờ)* | Trả lời hai việc còn vướng ở bảng trên |

Ba chữ ký chờ **không** chặn hiệu lực của bốn quyết định. Muốn sửa thì đường duy nhất là ghi
deviation, đúng luật ở đầu tài liệu go/no-go.
