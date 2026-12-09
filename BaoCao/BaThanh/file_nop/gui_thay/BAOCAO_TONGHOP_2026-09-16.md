# Báo cáo tổng hợp — 2026-09-16

- **Người viết:** Bá Thành (trưởng nhóm)
- **Kỳ báo cáo:** 06/09 → 16/09. Kỳ này **gộp hai vòng tuần** — bản tổng hợp gần nhất trước
  đây là 05/09, và tôi đã bỏ lỡ vòng 12/09. Xem mục 5.
- **Khung:** §4.2 tài liệu phân công (sáu mục bắt buộc)
- **Dữ liệu kèm theo:** `BaoCao/BaThanh/du_lieu/20260916_TONGHOP_*`

---

## 1. Đã làm

### 1.1. Bốn quyết định đã ký — biên bản `20260916_WP8_BIEN_BAN_QUYET_DINH_v1.1.md`

Cả bốn đều ra **khi chưa có một ca pilot nào**. Đó là điều kiện để chúng có giá trị.

| Việc | Chốt | Mã sai lệch |
|---|---|---|
| Quy tắc đọc khoảng tin cậy cho bốn vế không phải tỷ lệ (G3b, G5a, G5b, G1c) | Phương án (B): chỉ theo khoảng tin cậy, bỏ biên 8 điểm | **DEV-014** |
| VH-5: mẫu số cho các đại lượng chia cho số ca | `in_codebook` | **DEV-013** |
| Nghiệm thu lưới 200 seed WP3B, và xử lý lỗi phụ thuộc hash seed | Nghiệm thu; giữ kết quả of-record; ghi thành hạn chế vĩnh viễn | cập nhật **DEV-008**, **DEV-012** |
| Gom ngưỡng về một tệp máy đọc được | Duyệt; đã tạo `governance/WP8_THRESHOLDS.json` | **DEV-015** |

### 1.2. Bốn nhiệm vụ trưởng nhóm

| Nhiệm vụ | Sản phẩm | Trạng thái |
|---|---|---|
| T1 — gap statement | `WP2_GAP_STATEMENT_v0.1.md` | **Bị chặn.** Xem mục 3 |
| T2 — quy tắc go/no-go | `WP8_GO_NOGO_RULES_v1.0.md` | **Xong.** Thêm §1.1 qua DEV-014; chuyển ngưỡng sang tệp JSON qua DEV-015 |
| T3 — khung manuscript | `WP11_MANUSCRIPT_OUTLINE_v0.1.md` | **Bị chặn.** Cùng lý do với T1 |
| T4 — điều phối, tổng hợp, sai lệch | Tài liệu này + DEV-013…DEV-016 + ba tệp phản hồi | **Xong kỳ này** |

### 1.3. Dọn quản trị — hai lỗi của chính tôi

**Lỗi 1 — hai dòng khai sai trong bảng kiểm kê.** `governance/ARTIFACT_STATUS.csv` ghi
`Annotation protocol v1.1` và `Pilot workbook v1.1` là **đã xong**. Tôi quét cả repo lẫn tệp
nén bàn giao 31/07: **không có tệp nào như thế tồn tại**. Hai dòng ấy được chép từ bảng kiểm kê
01/09 mà không ai kiểm.

Hệ quả thật: hai tệp đó là thứ cần để chạy buổi thử 20 ca với bác sĩ, mà buổi thử ấy là cửa bắt
buộc trước pilot 100 ca. Một dòng khai sai trong sổ đã che mất một việc chưa ai làm, suốt hơn
một tuần. Đã sửa về `not_found` và ghi **DEV-016**.

**Lỗi 2 — danh sách băm lệch.** `governance/MANIFEST.csv` đã lệch **186 tệp mới và 8 tệp đã
đổi**, vì tôi không sinh lại sau hai đợt nộp bài (PR #5, PR #6 và các tệp Văn Hoàng tải lên).
Trong 8 tệp đã đổi có ba tài liệu đã khoá. Tôi đã đọc diff của cả ba: không giá trị khoá nào bị
đổi lặng lẽ. Đã sinh lại, hiện băm **652 tệp**.

Theo bảng rủi ro của tôi, dấu hiệu phải can thiệp với trưởng nhóm là «có tuần không cập nhật
`DEVIATION_LOG.csv`». Dấu hiệu đó đã bật và tôi là người bỏ sót nó.

### 1.4. Nhận xét gửi ba thành viên

Gửi trực tiếp cho Văn Hoàng, Trí Tâm và Minh Hiền ngày 16/09, **không lưu thành tệp trong
repo**. Nội dung từng phần việc và từng người đã nằm sẵn ở mục 3, mục 5 và mục 6 của báo cáo
này, nên giữ thêm một bản riêng chỉ tạo ra hai nguồn cho cùng một sự thật.

---

## 2. Cách kiểm chứng

Chạy ngày 2026-09-16 trên nhánh `main`, sau khi áp DEV-013…DEV-016.

```
.venv/Scripts/python.exe -m unittest discover -s tests
Ran 181 tests in 11.879s

OK
```

```
.venv/Scripts/python.exe experiments/analyze_pilot.py --data BaoCao/MinhHien/du_lieu/pilot_gia_v0.2
  SAP 1.0 | kappa=fleiss | insufficient=own_category | js_unit=case
  VH-5 co OUT_OF_CODEBOOK: tat (chua chot)
  Schema: hop le - da kiem truoc khi tinh, khong bo qua dong nao
```

Dòng thứ hai xác nhận điều quan trọng: chốt mẫu số **không** làm đổi hành vi hiện tại, vì cờ
VH-5 vẫn tắt chờ Văn Hoàng.

```
.venv/Scripts/python.exe governance/generate_manifest.py
Wrote governance\MANIFEST.csv with 652 files (version 2.1.1).
```

Trạng thái trước khi sinh lại lưu ở `du_lieu/20260916_TONGHOP_MANIFEST_CHECK_truoc_v1.0.txt`.

**Cách tôi kiểm hai tệp v1.1 có thật không tồn tại:** quét toàn cây repo theo tên tệp, rồi liệt
kê nội dung `docs/document/DART_ICD_Simulation_v2.0.zip`. Không có kết quả nào ở cả hai chỗ.

---

## 3. Chưa làm được

| Việc | Vướng ở đâu |
|---|---|
| **Gap statement lên v1.0** (T1) | `ARTIFACT_STATUS.csv` cấm định vị bài trước khi có ma trận tính mới. Ma trận của Trí Tâm đang ở v0.3 và mới xong **3/7 nguồn**. Viết v1.0 bây giờ là vi phạm chính luật tôi đặt ra |
| **Khung manuscript lên v1.0** (T3) | Cùng lý do |
| **Mã ẩn danh bác sĩ chính** | Chờ Văn Hoàng. Mã do sổ gán nhãn sinh ra, mà sổ chưa tồn tại |
| **Bật cờ VH-5** (bước 2 của DEV-013) | Chờ Văn Hoàng. Bật cờ là thêm cột vào sổ gán nhãn, thuộc protocol gán nhãn |
| **F-01** | Chờ Trí Tâm đề xuất. Tâm viết quy tắc ba tầng nên Tâm đề xuất, tôi ký |
| **Báo cáo tổng hợp vòng 12/09** | Không viết. Bản này gộp luôn vào |

---

## 4. Giả định đã dùng

1. **Mẫu số `in_codebook` giả định benchmark WP9 sẽ giới hạn trong phạm vi sổ mã.** Quy tắc của
   Minh Hiền là «mẫu số nên là quần thể mà quyết định nói tới». Nếu sau này WP9 quyết giữ lại
   ca ngoài sổ mã thì DEV-013 phải sửa, và phải sửa **trước** khi nhìn dữ liệu.
2. **Mã DEV-013 dùng cho toàn bộ mục VH-5, chia hai bước** — mẫu số áp hôm nay, cờ chờ Văn
   Hoàng. Tôi chọn cách này để giữ đúng chỗ tham chiếu mà Minh Hiền đã ghi sẵn trong cấu hình
   và trong tệp phản hồi của em ấy, thay vì cấp số mới rồi phải sửa hai nơi.
3. **«Đúng tiến độ» hiểu theo tiêu chí xong việc và thứ tự việc** trong tài liệu phân công, vì
   repo không ghi ngày hạn cho từng người.

---

## 5. Kết quả âm và điều không như mong đợi

Mục này bắt buộc không để trống. Kỳ này nó dài hơn mục 1, và đó là thông tin.

**5.1. Đường tới hạn đứng yên năm ngày.** Từ 11/09 tới 16/09 không có tệp nào mới của Văn Hoàng.
Sổ mã v1.0 chưa có, hội đồng chưa chọn mã, 20 ca đào tạo chưa bác sĩ nào đụng vào — tệp ca chỉ
có bốn cột mô tả, không có chỗ nào để bác sĩ ghi kết quả. Không có sổ mã thì không thử guideline;
không thử guideline thì không mở pilot; không có pilot thì toàn bộ phần thống kê đã dựng xong
của Minh Hiền không có gì để chạy.

**5.2. Lựa chọn mẫu số của tôi làm dòng GO dễ đạt hơn.** Chọn `in_codebook` nâng xác suất G1a
đạt từ **39,9% lên 50,0%** ở mức bất đồng thật 20%. Tôi ghi thẳng con số này vào DEV-013 thay vì
để nó im. Thứ duy nhất giữ cho lựa chọn ấy không phải là chọn-cho-có-lợi là việc nó được chốt
trước khi có dữ liệu — không phải vì tôi trong sáng, mà vì thứ tự thời gian kiểm chứng được.

**5.3. Kết quả of-record không tái lập được qua các hash seed khác nhau.** Trí Tâm phát hiện bộ
sinh dữ liệu duyệt qua một tập hợp không sắp xếp, nên cùng một seed NumPy vẫn cho dữ liệu khác
nhau; em ấy đếm được 320 314 giá trị lệch giữa hai lượt. Tôi quyết giữ kết quả cũ vì không quyết
định nào bị lật, nhưng đây là một **hạn chế vĩnh viễn** chứ không phải chuyện đã khép. Đã ghi
thành hạn chế số 11 trong `docs/KNOWN_LIMITATIONS.md`.

**5.4. Một test đỏ vì thay đổi của tôi.** Chốt mẫu số làm
`test_the_flag_without_a_decided_denominator_is_refused` hỏng. Nguyên nhân gốc không nằm ở quyết
định mà ở test: nó dựng trạng thái cần kiểm bằng cách **mượn giá trị `null` trong tệp cấu hình
thật**, tức phụ thuộc vào một thứ nó không kiểm soát. Đã sửa đúng một dòng để test tự đặt giá
trị. Chỗ bảo vệ trong mã vẫn nguyên và vẫn được kiểm.

**5.5. Hai lỗi quản trị của chính tôi**, đã nêu ở mục 1.3: bảng kiểm kê khai sai hai dòng suốt
hơn một tuần, và danh sách băm lệch tới 186 tệp.

**5.6. Một mã sai lệch được nhắc trước khi nó tồn tại.** Dòng tiêu đề commit `ab0972e` ghi
«DEV-013» trong khi sổ lúc đó mới đến DEV-012. Không gây hậu quả — cờ vẫn tắt nên không hành vi
nào đổi — nhưng người đọc `git log` sẽ đi tìm một dòng không có thật. Đã nhắc Minh Hiền.

**5.7. Ranh giới G2 vẫn sát.** HNCS có lợi ở đúng **2/12** ô, bằng chằn chặn ngưỡng. Lưới 200
seed mới cho đúng 2/12, cùng hai ô `q_mismatch`. Nếu baseline bổ sung làm mất một trong hai ô
thì phương pháp chính chuyển sang Flat dual-risk.

---

## 6. Đề xuất việc tiếp theo

| # | Việc | Ai | Vì sao trước |
|---|---|---|---|
| 1 | Trả lời hai câu: cột `out_of_codebook`, và mã bác sĩ chính | **Văn Hoàng** | Mỗi câu 5 phút, mở khoá cho Minh Hiền chạy tiếp và khép DEV-013 |
| 2 | Sổ mã **v1.0** — hội đồng chọn 12–15 mã trong 23 mã ứng viên | **Văn Hoàng** | Đầu đường tới hạn. Không có nó thì không có gì phía sau |
| 3 | Dựng workbook v1.1 và annotation protocol v1.1 | **Văn Hoàng** | Hai tệp này **không tồn tại** (DEV-016). Lấy danh sách trường từ schema v0.3 của Minh Hiền |
| 4 | Ma trận tính mới lên **v1.0** — tải nốt 4 nguồn, hoặc ghi rõ không tiếp cận được | **Trí Tâm** | Đang chặn T1 và T3 của tôi. Tuyệt đối không đếm nguồn không tải được thành 0 |
| 5 | `WP8_POWER_v1.0.md` | **Minh Hiền** | Sản phẩm được giao, đang ở v0.1. Là câu trả lời cho «100 ca có đủ không» |
| 6 | Chuyển `analyze_pilot.py` sang đọc tệp ngưỡng; cài quy tắc đọc CI | **Minh Hiền** | Tới khi xong, tài liệu và mã lệch nhau ở bốn vế — đã ghi rõ chỗ lệch trong §1.1 |
| 7 | Đề xuất hướng xử lý F-01 | **Trí Tâm** | Tôi ký sau |
| 8 | Nộp hồ sơ đạo đức WP6 | **Văn Hoàng** | Cửa cứng: chưa duyệt thì không dùng ca thật nào |

---

## 7. Báo cáo thầy — được nói gì và không được nói gì

Phần này để tránh việc kể thành tích vượt quá bằng chứng đang có.

**Được nói:**

- WP1 và WP3 đã xong và khoá. Bộ quy tắc go/no-go được khoá **trước** khi có bất kỳ dữ liệu
  pilot nào, và mọi sửa đổi từ đó tới nay đều có dòng sai lệch kèm ngày.
- WP3-bổ sung có lưới 200 seed đầy đủ, đã qua một lượt rà độc lập của người thứ hai trong nhóm.
- Nhóm tự tìm ra một lỗi tái lập của chính mình, ghi lại thay vì bỏ qua, và quyết định xử lý
  dựa trên bằng chứng so sánh hai lượt.

**Không được nói:**

- **Không tuyên bố tính mới.** WP2 mới xong 3/7 nguồn và 586 bài chưa sàng. Cấm chữ «first»,
  «novel», «đầu tiên».
- **Không tuyên bố gì về lâm sàng.** Chưa có một ca bác sĩ gán nào. Mọi con số trong repo là mô
  phỏng tổng hợp.
- **Không tuyên bố bảo đảm dưới dịch chuyển phân phối.** Số đo thật: coverage ở
  `ood_cross_chapter` tụt về **0,53** so với mục tiêu 0,90. Mọi phương pháp đều hỏng ở đó, đúng
  như chúng phải thế.

**Nếu thầy hỏi «bao giờ có pilot»:** câu trả lời trung thực là *chưa hẹn được*, và lý do nằm ở
mục 6 việc 1–3. Tôi không đưa ngày cho tới khi sổ mã v1.0 có thật.
