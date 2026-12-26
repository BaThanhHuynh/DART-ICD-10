# Hướng dẫn việc tiếp theo — Trí Tâm · v1.9

- **Ngày:** 2026-12-26 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.6
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261226_DECISION_AND_DEVIATION_v1.6.md`) QĐ39, QĐ40, QĐ43–QĐ45; DEV-060.
- **Thay v1.8 (22/12).** Hai việc của v1.8 đã xong. Bản này có một việc mới, và **sửa một câu sai của chính anh** ở hướng
  dẫn v1.4 dòng 269, v1.5 dòng 276. Mọi lệnh anh đã chạy thử; số ghi trong bản là số lệnh in ra.

## Nhận xét bài đã nộp

- **Nhiệm vụ 1 v1.8 (so cột phiếu A, `f5cc968`) — PASS, sớm 1 ngày.** Hai sha256 khớp; chỉ `reader_id` và
  `prior_exposure` khác, mỗi cột 50 ô. Giờ đọc ghi «không nhớ»: nhận, vì v1.8 cho phép.
- **Nhiệm vụ 2 v1.8 (bảng tiếp xúc R_A, `93e3b41`) — PASS, sớm 5 ngày.** Anh chạy lại `dem`: `DEM: PASS`, `co 334`,
  `khong_nho 335`, `DUOC DOC 0`; sha256 `6f9ea404…f502` khớp log.
- **Nhật ký AI v1.1 — PASS.** Ghi rõ từng lần Codex làm gì, và Codex không điền ô nào của bảng tiếp xúc.
- **Làm tốt:** ghi thẳng trong nhật ký rằng em đã đọc abstract cả 669 bài và có xem đề xuất AI khi quyết định, dù điều
  đó bất lợi cho em. Nhờ vậy nhóm khai đúng được trong bài báo.
- **Cần sửa:** v1.8 bảo tệp so cột **tự viết**, nhưng nhật ký dòng 7 ghi Codex chép nội dung vào tệp. Lần này nhận vì
  chỉ chép nguyên đầu ra lệnh. Lần sau «tự viết» nghĩa là tự gõ.
- **Lượt chính WP2 (QĐ40):** em và Minh Hiền **đọc cả 669 bài**, đúng phân công của thầy. Luật «không AI» tuần trước của anh chặt
  hơn thầy yêu cầu, anh đã sửa (QĐ45). Bài nào cũng ghi `prior_exposure = true`. **Đừng sửa bảng đã khoá.** Lượt chính mở khi
  anh khoá guideline v2.4; trước đó chưa đọc.

## Tóm tắt 30 giây

- **Việc duy nhất (29/12):** PRISMA v1.3, bỏ câu sai «26 truy vấn arXiv chưa chạy xong».
- **Lượt chính WP2 mở sau khi anh khoá guideline v2.4.** Chưa tạo phiếu đọc, chưa đọc bài nào.
- **Không sửa bảng tiếp xúc, registry v2.2 hay tệp đã nộp.**

| # | Nhiệm vụ | v1.8 | Hạn |
|---|---|---|---|
| 1 | PRISMA v1.3 (đính chính số truy vấn arXiv) | mới | **29/12** |

**Luật chung của nhóm** nay nằm ở thư mục `rules/`. Đọc `rules/LUAT_CHUNG.md`, `rules/DUNG_AI.md`, `rules/WP2.md` trước khi làm.
`AGENTS.md` trên máy em vẫn là sổ riêng, `git pull` không đụng tới.

Lệnh viết cho Git Bash, đứng ở gốc repo, sau `git pull`.

## Nhiệm vụ

### 1. PRISMA v1.3 · hạn 29/12

**Để làm gì:** PRISMA v1.2 đang tự nhận thiếu 26 truy vấn arXiv, trong khi không thiếu truy vấn nào. Câu này lên bài báo
là khai sai. 26 là số **lượt thử** hỏng (22 `not_run_rate_limit`, 4 `retrieval_failed`) trong nhật ký; script chạy lại
sau đó và mọi truy vấn đều có lượt `complete`. Anh đếm lượt thành truy vấn, em chép theo hướng dẫn của anh.

**Làm thế nào:**

1. Tự kiểm lại trước khi sửa:

```bash
PYTHONIOENCODING=utf-8 python -c "
import json,collections
for v in ('20260911_WP2_DATABASE_EXPORTS_v0.3','20260917_WP2_DATABASE_EXPORTS_v0.4'):
    q=collections.defaultdict(list)
    for x in json.load(open('BaoCao/TriTam/du_lieu/'+v+'/search_log.json',encoding='utf-8')):
        if x['database']=='arxiv': q[x['query_id']].append(x['status'])
    print(v[-4:], len(q), 'truy van, xong', sum('complete' in s for s in q.values()), ', luot ghi', sum(map(len,q.values())))
"
```

   Phải in hai dòng: `v0.3 12 truy van, xong 12 , luot ghi 12` và `v0.4 15 truy van, xong 15 , luot ghi 41`. Ra khác thì
   dừng, nhắn Minh Hiền nguyên đầu ra.
2. Tạo bản mới, v1.2 giữ nguyên:

```bash
cp BaoCao/TriTam/file_nop/20261201_WP2_PRISMA_v1.2.md BaoCao/TriTam/file_nop/<YYYYMMDD>_WP2_PRISMA_v1.3.md
```

3. Trong v1.3 sửa đúng năm chỗ, **tự viết**:
   - Dòng 1: `v1.2` → `v1.3`, ngày mới.
   - Dòng 3: thêm một câu «Bản này thay v1.2, đính chính số truy vấn arXiv (QĐ43)».
   - Dòng 12: bỏ chữ «(số tối thiểu)» sau **804**.
   - Dòng 16: thay cả đoạn. Nói ba ý: v0.3 chạy đủ 12/12 truy vấn, v0.4 đủ 15/15; nhật ký v0.4 có 41 lượt ghi vì 26 lượt
     bị chặn hoặc lỗi rồi chạy lại; 804 là tổng lượt bản ghi của mọi truy vấn arXiv đã hoàn tất.
   - Dòng 25: bỏ vế «26 truy vấn arXiv chưa hoàn tất hoặc», giữ vế các cơ sở dữ liệu chưa truy cập.
4. Không đổi con số nào khác. ACM, Scopus, WoS **vẫn** ghi chưa truy cập.

**Nộp:** commit `docs(wp2): PRISMA v1.3 corrects arXiv query completion`, push, nhắn Minh Hiền mã commit. Có dùng AI (kể cả
chỉ chạy lệnh) thì ghi vào nhật ký mới `<YYYYMMDD>_WP2_NHAT_KY_DUNG_AI_v1.2.md`.

## Không được làm

- Không để AI ghi vào ô phiếu nào, không hỏi AI nhãn hay lý do giữ/loại. Dùng AI dịch, tóm tắt abstract thì được, nhưng ghi nhật ký
  (công cụ, phiên bản, đoạn nguồn, đầu ra) và quyết từ abstract gốc.
- Không sửa bảng tiếp xúc, log khoá, phiếu A v1.1, registry v2.2, PRISMA v1.2 hay tệp đã nộp nào. Sửa = tệp mới.
- Không tạo phiếu đọc lượt chính, không đọc abstract trước khi anh mở (QĐ37, QĐ40).
- Không chạy lại truy vấn arXiv: không thiếu truy vấn nào.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact` (hệ quả của một điểm lệch, đóng băng lúc duyệt).
- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`).
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn Minh Hiền qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút
thì nhắn ngay, đừng đoán.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Lệnh sau ra `0` (trên v1.2 ra `2`):

```bash
grep -c "26 truy vấn" BaoCao/TriTam/file_nop/<PRISMA v1.3>
```

- ☐ Lệnh sau ra `0` (trên v1.2 ra `2`):

```bash
grep -c "tối thiểu" BaoCao/TriTam/file_nop/<PRISMA v1.3>
```

- ☐ Lệnh sau ra `5` (chỉ năm dòng của v1.2 bị thay):

```bash
diff BaoCao/TriTam/file_nop/20261201_WP2_PRISMA_v1.2.md BaoCao/TriTam/file_nop/<PRISMA v1.3> | grep -c "^<"
```

- ☐ `git status --short` không có dòng `M` (không sửa tệp cũ).
