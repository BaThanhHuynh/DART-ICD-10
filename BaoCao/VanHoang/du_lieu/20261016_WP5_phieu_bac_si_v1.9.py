"""Phieu gan nhan Excel cho bac si (buoi thu WP5) va bo doc nguoc ve CSV cua workbook v1.2.

Mot tep Excel cho moi bac si: trang "Bat dau" (huong dan + tien do), 20 trang ca (moi ca mot
trang, chon bang danh sach tha xuong, o kiem tra tu bao loi), trang "So ma" (15 ma).

    uv run --no-project --with openpyxl python <tep nay> tao --ra <thu muc moi> D01 D02 D03
    .venv/Scripts/python.exe <tep nay> doc --ra <thu muc moi> PHIEU_D01.xlsx PHIEU_D02.xlsx ...
    uv run --no-project --with openpyxl python <tep nay> tao --gan-lai <danh_sach_gan_lai.json> --ra <thu muc moi> D01

`tao` can openpyxl (chi nguoi dung phieu can, qua `uv run --with`). `doc` chi dung thu vien
chuan, nen chay duoc trong `.venv` cua repo. `doc` ghi annotations.csv, plausibility.csv,
wp5_ngoai_so_ma.csv (round 1, hoac 2 voi phieu gan lai) cung hai mau rong debrief/adjudication, roi kiem bang
20261016_WP5_workbook_check_v1.3.py --du-lieu <thu muc>. Bo cuc o duoi la nguon duy nhat
cho ca hai lenh.

v1.1 (13/10/2026): doc so ma v1.1 (huong dan v1.3, DEV-024); bo cuc, cong thuc, kiem tra va `doc` khong doi.
v1.2 (13/10/2026): `doc` tu choi trang ca thieu ma ca (F1) hoac ma bac si (F2) thay vi ghi ma rong.
`tao` khong doi, nen phieu van mang so v1.1.
v1.3 (13/10/2026): doc so ma v1.2 (QD-E, DEV-025), nen phieu mang so v1.2. Bo cuc, cong thuc, kiem tra va `doc` khong doi.
v1.4 (14/10/2026): `doc` bao ro so ca co o KIEM TRA rong. Tep luu bang cong cu khac Excel (vd openpyxl)
khong co gia tri tinh san cua cong thuc, nen v1.3 bo qua buoc kiem nay ma khong bao (DEV-028).
`tao` khong doi, nen phieu van mang so v1.2.
v1.5 (14/10/2026): `tao --gan-lai` dung phieu vong 2 (M13, huong dan v1.4 muc 8): chi bac si chinh cua danh
sach, chi cac ca trong danh sach, theo dung thu tu cua danh sach (da xao bang seed khoa truoc), sau khi kiem
cases_sha256. Cung bo cuc va so ma voi phieu vong 1; o an F3 = 2, `doc` doc o nay de ghi round. Phieu vong 1
khong co F3 va duoc doc la round 1, nen `tao` khong --gan-lai cho ra phieu v1.2 nhu cu.
v1.6 (14/10/2026, KHOA 16/10/2026 sau buoi trao doi 15/10, DEV-031): sua sau vong 1 (bao cao vong 1 muc 4). Doc so ma v1.3
(cot "Loai tru khi" cua N41, N70, N83, N94, O00). Trang "Bat dau": buoc 3 them cau "ghi ma nao"; quy tac them
luat "Loai tru" va luat gioi/tuoi (QD-C), quy tac 1 them cau chia diem khong theo ty le co dinh (huong dan v1.5).
Phieu vong 1 mang so v1.3, phieu gan lai v1.1. Trang ca, cong thuc, kiem tra va `doc` khong doi.
15/10/2026: them `tao --kiem-sau-trao-doi <danh sach>` cho lan gan lai 5-10 ca kho sau buoi trao
doi (huong dan v1.4 muc 7): ca ba bac si, chi cac ca trong danh sach, theo thu tu cua danh sach (sinh bang
20261015_WP5_chon_ca_kiem_sau_trao_doi_v1.0.py, kiem cases_sha256). Khong co o F3, nen `doc` ghi round 1 vao
thu muc moi: day la lan gan dau tien theo huong dan moi, khong phai vong 2 test-retest (M13).
v1.7 (16/10/2026, DEV-036): doc so ma v1.4 = 15 ma cua WP4_CODEBOOK_v1.0 (DEV-033), bang ma 23 -> 15 dong.
Trang "Bat dau": buoc 3 viet lai cau "ghi ma nao" (B1, nhom quyet 16/10), muc "Vi du" them hai vi du dang
ma X/Y/Z (khong dung ma that, de khoi trung dap an ca dao tao); quy tac them co bat buoc "Can loai tru chua
ngoai tu cung", luat K21 (khong dung ma trieu chung R) va luat N70/N73 (huong dan v1.6). Phieu vong 1 mang
so v1.4, phieu gan lai v1.2, phieu kiem sau trao doi v1.1. Trang ca, cong thuc, kiem tra va `doc` khong doi
ngoai so dong cua bang ma.
v1.8 (16/10/2026, DEV-042): `doc` doc out_of_codebook_flag trong configs/pilot_analysis.json. Co bat thi
annotations.csv them cot out_of_codebook (tu cau 2, cung nguon voi wp5_ngoai_so_ma.csv) va mau adjudication.csv
them cot out_of_codebook_final - hai cot tuy chon cua tu dien workbook v1.2. Co tat thi `doc` nhu v1.7.
`tao` khong doi, nen phieu van mang so v1.4. Kiem bang 20261016_WP5_workbook_check_v1.3.py.
v1.9 (16/10/2026, DEV-047): doc so ma bac si v1.5 (DEV-045: cot "Loai tru khi" cua N70, N83 them ve cat hai buong
trung theo D02, D03). Chi doi hang CODEBOOK va so phieu, vi trang "So ma" doi o hai dong: phieu vong 1 mang so v1.5,
phieu gan lai v1.3, phieu kiem sau trao doi v1.2. Bo cuc, cong thuc, kiem tra va `doc` khong doi.
"""
import argparse
import csv
import hashlib
import json
import re
import sys
import zipfile
from datetime import date, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
CASES = HERE / "20260910_WP5_TRAINING_CASES_BLIND_v0.1.csv"
CODEBOOK = HERE / "20261016_WP5_SO_MA_CHO_BAC_SI_v1.5.csv"
WORKBOOK = HERE / "20260921_WP5_WORKBOOK_v1.2"
CONFIG = HERE.parents[2] / "configs" / "pilot_analysis.json"   # DEV-042: doc doc out_of_codebook_flag

# Bo cuc trang ca: nguon duy nhat cho `tao` va `doc`.
R_NARR, R_Q1, R_Q2, R_DESC, R_HEAD = 4, 6, 7, 8, 10
R_FIRST = 11                                   # 15 ma: R_FIRST .. R_LAST
R_LAST = R_FIRST + 14
R_TOTAL, R_PRIMARY, R_HINT = R_LAST + 2, R_LAST + 3, R_LAST + 4
R_DATE, R_MIN, R_NOTE_LBL, R_NOTE = R_LAST + 6, R_LAST + 7, R_LAST + 8, R_LAST + 9
R_STATUS = R_LAST + 11
META_CASE, META_ANN = "F1", "F2"               # cot F an: ma ca, ma bac si
META_ROUND = "F3"                              # cot F an: vong; chi phieu gan lai co, trong = vong 1

LABEL = {"Ủng hộ": "supported", "Cần thêm thông tin": "conditional", "Loại trừ": "contradicted"}
Q1_OK, Q1_NO = "Đủ", "Không đủ"
Q2_NO, Q2_YES = "Không", "Có - nằm ngoài sổ mã"


def _read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- tao
def _ca_gan_lai(path: Path, cases: list[dict], annotators: list[str]) -> list[dict]:
    ds = json.loads(path.read_text(encoding="utf-8"))
    ids = ds["cases"]
    if hashlib.sha256("\n".join(ids).encode("utf-8")).hexdigest() != ds["cases_sha256"]:
        sys.exit(f"{path}: cases_sha256 khong khop danh sach ca - tep da bi sua, sinh lai bang select_retest.py")
    if annotators != [ds["primary_annotator"]]:
        sys.exit(f"Phieu gan lai chi cho bac si chinh {ds['primary_annotator']} (M13), khong cho {annotators}")
    by_id = {c["case_id"]: c for c in cases}
    missing = [i for i in ids if i not in by_id]
    if missing:
        sys.exit(f"{path}: ca khong co trong {CASES.name}: {missing}")
    return [by_id[i] for i in ids]


def _ca_kiem(path: Path, cases: list[dict]) -> list[dict]:
    ds = json.loads(path.read_text(encoding="utf-8"))
    ids = ds["cases"]
    if hashlib.sha256("\n".join(ids).encode("utf-8")).hexdigest() != ds["cases_sha256"]:
        sys.exit(f"{path}: cases_sha256 khong khop danh sach ca - tep da bi sua, sinh lai bang script chon ca")
    by_id = {c["case_id"]: c for c in cases}
    missing = [i for i in ids if i not in by_id]
    if missing:
        sys.exit(f"{path}: ca khong co trong {CASES.name}: {missing}")
    return [by_id[i] for i in ids]


def tao(out_dir: Path, annotators: list[str], gan_lai: Path | None = None, kiem: Path | None = None) -> None:
    from openpyxl import Workbook
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
    from openpyxl.worksheet.datavalidation import DataValidation

    cases, codes = _read_csv(CASES), _read_csv(CODEBOOK)
    assert len(cases) == 20 and len(codes) == 15
    vong, ten = "1", "20261016_WP5_PHIEU_GAN_NHAN_{}_v1.5.xlsx"
    if gan_lai:
        cases, vong, ten = _ca_gan_lai(gan_lai, cases, annotators), "2", "20261016_WP5_PHIEU_GAN_LAI_{}_v1.3.xlsx"
    if kiem:
        cases, ten = _ca_kiem(kiem, cases), "20261016_WP5_PHIEU_KIEM_SAU_TRAO_DOI_{}_v1.2.xlsx"
    n = len(cases)
    out_dir.mkdir(parents=True, exist_ok=False)

    F = "Arial"
    base, bold = Font(name=F, size=11), Font(name=F, size=11, bold=True)
    big = Font(name=F, size=15, bold=True)
    INPUT = PatternFill("solid", fgColor="FFF4CC")
    HEAD = PatternFill("solid", fgColor="DCE6F1")
    thin = Side(style="thin", color="BFBFBF")
    box = Border(left=thin, right=thin, top=thin, bottom=thin)
    wrap = Alignment(wrap_text=True, vertical="top")

    def put(ws, ref, value, font=base, fill=None, edit=False, align=wrap):
        c = ws[ref]
        c.value, c.font, c.alignment = value, font, align
        if fill:
            c.fill = fill
        if edit:
            c.fill, c.border = INPUT, box
            c.protection = Protection(locked=False)
        return c

    def status_colours(ws, ref):
        for formula, colour in ((f'LEFT({ref},1)="✓"', "C6EFCE"), (f'LEFT({ref},3)="Lỗi"', "FFC7CE"),
                                (f'LEFT({ref},4)="Còn "', "FFEB9C")):
            ws.conditional_formatting.add(ref, FormulaRule(formula=[formula],
                                          fill=PatternFill("solid", fgColor=colour, bgColor=colour)))

    for ann in annotators:
        wb = Workbook()
        start = wb.active
        start.title = "Bắt đầu"
        start.column_dimensions["A"].width = 12
        start.column_dimensions["B"].width = 95
        loai = "Phiếu gán lại (vòng 2)" if vong == "2" else ("Phiếu gán lại sau buổi trao đổi" if kiem
                                                                  else "Phiếu gán nhãn")
        put(start, "A1", f"{loai} — buổi thử hướng dẫn DART-ICD ({n} ca tự dựng)", big, align=None)
        put(start, "A2", f"Mã của anh/chị: {ann}  (đã ghi sẵn, không cần sửa). Tên thật không ghi ở đâu trong tệp.",
            bold, align=None)
        if vong == "2":
            put(start, "A3", f"Gán lại: làm như lần trước, nhưng không mở lại phiếu lần trước. Thứ tự ca đã đổi. "
                f"Tối đa 2 giờ cho cả {n} ca.", bold, align=None)
        if kiem:
            put(start, "A3", "Gán lại theo hướng dẫn mới: làm như vòng 1, nhưng không mở lại phiếu vòng 1 và tài "
                "liệu buổi trao đổi. Thứ tự ca đã đổi.", bold, align=None)
        steps = [
            ("Bước 1", "Bấm vào «Ca 01» ở bảng tiến độ bên dưới (hoặc tab «Ca 01» ở đáy màn hình). Đọc lời kể."),
            ("Bước 2", "Trả lời 2 câu: lời kể có đủ thông tin không; chẩn đoán anh/chị nghĩ tới có nằm ngoài 15 mã không."),
            ("Bước 3", "Ở bảng 15 mã: chỉ chọn nhận định cho mã mà lời kể có ít nhất một dữ kiện về CHÍNH mã đó, "
                       "theo các cột «Gợi ý … khi» của trang «Sổ mã»: «Ủng hộ», «Cần thêm thông tin» hoặc «Loại trừ». "
                       "Mã chỉ «có thể nghĩ tới» (cùng vùng đau, hoặc nằm ở cột «Dễ nhầm với» của mã khác) mà lời kể "
                       "không có dữ kiện nào như thế: để trống, KHÔNG chọn «Cần thêm thông tin». Ca «Không đủ» cũng "
                       "theo luật này. Xem ví dụ 2 và 3 bên dưới."),
            ("Bước 4", "Chia 100 điểm cho các mã «Ủng hộ» (chỉ các mã này). Mã chính là mã «Ủng hộ» có điểm cao nhất "
                       "(hoà điểm thì chọn một trong các mã đó)."),
            ("Bước 5", "Ghi ngày, số phút làm ca này, câu hỏi nếu có. Ô KIỂM TRA cuối trang xanh «✓ Xong» là xong ca."),
            ("Khi xong", "Lưu tệp (Ctrl+S) và gửi lại nguyên tệp này cho người gửi thư. Có thể làm nhiều lần, "
                         "tệp giữ nguyên phần đã điền."),
        ]
        r = 4
        for k, v in steps:
            put(start, f"A{r}", k, bold)
            put(start, f"B{r}", v)
            r += 1
        r += 1
        put(start, f"A{r}", "Quy tắc", bold)
        for v in ["1. 100 điểm chỉ chia giữa các mã «Ủng hộ», theo mức tin vào từng mã. Hai mã ngang nhau: 50–50; "
                  "ba mã: 34–33–33. Không có tỷ lệ cố định giữa nguyên nhân và biến chứng, hay giữa hai tầng của "
                  "một bệnh.",
                  "2. Mã «Cần thêm thông tin» và «Loại trừ» không có điểm.",
                  "3. Chọn «Không đủ» thông tin thì không có mã «Ủng hộ» nào (vẫn được có mã «Cần thêm thông tin»). "
                  "Chẩn đoán nằm ngoài 15 mã thì chọn «Có» ở câu 2, đừng chọn «Không đủ».",
                  "4. «Loại trừ» chỉ khi chắc chắn: cơ quan đã cắt bỏ, giới tính không thể mắc, hoặc lời kể nói rõ "
                  "điều làm mã đó không thể có. Vắng một triệu chứng chính chưa đủ. Mã gộp nhiều vị trí chỉ "
                  "«Loại trừ» khi loại được mọi vị trí.",
                  "5. Mã không thể mắc vì giới hoặc tuổi mà lời kể không gợi tới: để trống, không ghi «Loại trừ».",
                  "6. BẮT BUỘC: ca nữ tuổi sinh đẻ có đau bụng dưới hoặc hố chậu, kèm chậm kinh hoặc ra máu bất "
                  "thường → ghi «Cần loại trừ chửa ngoài tử cung» vào ô «Câu hỏi hoặc chỗ khó» cuối trang ca. Sổ mã "
                  "không có mã chửa ngoài tử cung.",
                  "7. Không dùng mã triệu chứng R (R06, R07, R10, R12) thay cho K21. Đau ngực khi gắng sức: ghi cờ "
                  "tim mạch vào ô «Câu hỏi hoặc chỗ khó».",
                  "8. Viêm phần phụ hay viêm vùng chậu nói chung đều ghi N70. N73 không có trong sổ mã."]:
            put(start, f"B{r}", v)
            r += 1
        r += 1
        put(start, f"A{r}", "Ví dụ", bold)
        for v in ["Cách điền, không phải đáp án của ca nào. Mỗi ví dụ là một ca riêng.",
                  "1. Mã X «Ủng hộ» 70 điểm, mã Y «Ủng hộ» 30 điểm, mã Z «Cần thêm thông tin» để trống điểm → mã "
                  "chính là X.",
                  "2. Lời kể nói đã mổ cắt bỏ cơ quan của mã X → mã X «Loại trừ».",
                  "3. Lời kể có dấu hiệu ở cột «Gợi ý «Ủng hộ» khi» của mã Y. Mã Z nằm ở cột «Dễ nhầm với» của Y, "
                  "nhưng lời kể không có dữ kiện nào ở các cột của Z → Y «Ủng hộ»; Z để trống, không chọn «Cần "
                  "thêm thông tin»."]:
            put(start, f"B{r}", v)
            r += 1
        put(start, f"A{r}", "Màu", bold)
        put(start, f"B{r}", "Ô nền vàng nhạt là ô anh/chị điền. Các ô khác đã khoá để khỏi xoá nhầm.")
        start[f"B{r}"].fill = INPUT
        r += 2
        put(start, f"A{r}", "Tiến độ", bold)
        first_prog = r + 1
        for i, case in enumerate(cases, start=1):
            rr = first_prog + i - 1
            name = f"Ca {i:02d}"
            c = put(start, f"A{rr}", name, Font(name=F, size=11, color="0563C1", underline="single"), align=None)
            c.hyperlink = f"#'{name}'!A1"
            put(start, f"B{rr}", f"='{name}'!B{R_STATUS}", align=None)
            status_colours(start, f"B{rr}")
        last_prog = first_prog + n - 1
        put(start, f"A{last_prog + 1}", "Đã xong", bold)
        put(start, f"B{last_prog + 1}", f'=COUNTIF(B{first_prog}:B{last_prog},"✓*")&" / {n} ca"', bold, align=None)

        for i, case in enumerate(cases, start=1):
            ws = wb.create_sheet(f"Ca {i:02d}")
            for col, w in (("A", 11), ("B", 72), ("C", 26), ("D", 12)):
                ws.column_dimensions[col].width = w
            ws.column_dimensions["F"].hidden = True
            put(ws, META_CASE, case["case_id"])
            put(ws, META_ANN, ann)
            if vong == "2":
                put(ws, META_ROUND, vong)
            put(ws, "A1", f"Ca {i:02d} / {n}", big, align=None)
            back = put(ws, "C1", "← Về trang đầu", Font(name=F, color="0563C1", underline="single"), align=None)
            back.hyperlink = "#'Bắt đầu'!A1"
            put(ws, "A3", "Lời kể của người bệnh (ca tự dựng, không phải bệnh nhân thật):", bold, align=None)
            ws.merge_cells(f"A{R_NARR}:D{R_NARR}")
            put(ws, f"A{R_NARR}", case["narrative_vi"], Font(name=F, size=13), align=wrap)
            ws.row_dimensions[R_NARR].height = 20 * (len(case["narrative_vi"]) // 95 + 2)

            put(ws, f"A{R_Q1}", "Câu 1", bold)
            put(ws, f"B{R_Q1}", "Lời kể có đủ thông tin để gán ít nhất một mã không?")
            put(ws, f"C{R_Q1}", Q1_OK, edit=True)
            put(ws, f"A{R_Q2}", "Câu 2", bold)
            put(ws, f"B{R_Q2}", "Chẩn đoán anh/chị nghĩ tới có nằm NGOÀI 15 mã bên dưới không?")
            put(ws, f"C{R_Q2}", Q2_NO, edit=True)
            put(ws, f"B{R_DESC}", "Nếu có: chẩn đoán đó là gì (ghi ngắn)?")
            put(ws, f"C{R_DESC}", None, edit=True)
            ws.row_dimensions[R_DESC].height = 32

            for col, v in zip("ABCD", ["Mã", "Nhóm bệnh (chi tiết ở trang «Sổ mã»)", "Nhận định", "Điểm"]):
                put(ws, f"{col}{R_HEAD}", v, bold, HEAD)
            for j, code in enumerate(codes):
                rr = R_FIRST + j
                put(ws, f"A{rr}", code["current_code"], bold)
                put(ws, f"B{rr}", code["current_name_vi"])
                put(ws, f"C{rr}", None, edit=True)
                put(ws, f"D{rr}", None, edit=True)
                ws.row_dimensions[rr].height = 15 * (len(code["current_name_vi"]) // 75 + 1) + 3
            rng = f"$C${R_FIRST}:$C${R_LAST}"
            for label, colour in (("Ủng hộ", "C6EFCE"), ("Cần thêm thông tin", "FFEB9C"), ("Loại trừ", "E7E6E6")):
                ws.conditional_formatting.add(f"A{R_FIRST}:B{R_LAST}", FormulaRule(
                    formula=[f'$C{R_FIRST}="{label}"'], fill=PatternFill("solid", fgColor=colour, bgColor=colour)))

            C, D, A = f"C{R_FIRST}:C{R_LAST}", f"D{R_FIRST}:D{R_LAST}", f"A{R_FIRST}:A{R_LAST}"
            put(ws, f"B{R_TOTAL}", "Tổng điểm các mã «Ủng hộ» (phải bằng 100):", bold)
            put(ws, f"D{R_TOTAL}", f'=SUMIF({C},"Ủng hộ",{D})', bold, align=None)
            put(ws, f"B{R_PRIMARY}", "Mã chính (mã «Ủng hộ» điểm cao nhất; không có mã «Ủng hộ» thì để trống):", bold)
            put(ws, f"C{R_PRIMARY}", None, edit=True)
            put(ws, f"B{R_HINT}", f'=IF(COUNTIF({C},"Ủng hộ")=0,"",'
                                  f'"Gợi ý: mã điểm cao nhất là "&INDEX({A},MATCH(MAX({D}),{D},0)))',
                Font(name=F, italic=True, color="595959"), align=None)
            put(ws, f"B{R_DATE}", "Ngày gán (ngày/tháng/năm):", bold)
            put(ws, f"C{R_DATE}", None, edit=True).number_format = "DD/MM/YYYY"
            put(ws, f"B{R_MIN}", "Thời gian làm riêng ca này (phút):", bold)
            put(ws, f"C{R_MIN}", None, edit=True)
            put(ws, f"A{R_NOTE_LBL}", "Câu hỏi hoặc chỗ khó (về hướng dẫn, về mô tả mã) — ghi ngay khi gặp:", bold,
                align=None)
            put(ws, f"B{R_NOTE}", None, edit=True)
            ws.row_dimensions[R_NOTE].height = 60

            q1, q2, desc = f"$C${R_Q1}", f"$C${R_Q2}", f"$C${R_DESC}"
            p, dt, mn = f"$C${R_PRIMARY}", f"$C${R_DATE}", f"$C${R_MIN}"
            s, t = f'COUNTIF({C},"Ủng hộ")', f'SUMIF({C},"Ủng hộ",{D})'
            checks = [
                (f'AND(COUNTA({C})=0,{q1}="{Q1_OK}",{q2}="{Q2_NO}",{dt}="",{mn}="")', '"Chưa làm ca này"'),
                (f'OR({q1}="",{q2}="")', '"Còn thiếu: trả lời câu 1 và câu 2"'),
                (f'COUNTIFS({C},"<>Ủng hộ",{D},">0")>0', '"Lỗi: chỉ mã «Ủng hộ» mới có điểm — xoá điểm ở mã khác"'),
                (f'AND({q1}="{Q1_NO}",{s}>0)', '"Lỗi: đã chọn «Không đủ» thông tin thì không có mã «Ủng hộ»"'),
                (f'AND({s}>0,{t}<>100)', f'"Lỗi: tổng điểm các mã «Ủng hộ» phải bằng 100 (đang là "&{t}&")"'),
                (f'AND({s}>0,{p}="")', '"Còn thiếu: chọn mã chính"'),
                (f'AND({p}<>"",COUNTIFS({A},{p},{C},"Ủng hộ")=0)', '"Lỗi: mã chính phải là một mã «Ủng hộ»"'),
                (f'AND({p}<>"",COUNTIFS({A},{p},{D},MAX({D}))=0)',
                 '"Lỗi: mã chính phải là mã «Ủng hộ» có điểm cao nhất (hướng dẫn mục 4)"'),
                (f'AND(COUNTA({C})=0,{q1}="{Q1_OK}",{q2}="{Q2_NO}")',
                 '"Còn thiếu: chưa chọn nhận định cho mã nào (lời kể thiếu thông tin thì chọn «Không đủ» ở câu 1)"'),
                (f'AND({q2}="{Q2_YES}",{desc}="")', '"Còn thiếu: ghi chẩn đoán nằm ngoài sổ mã"'),
                (f'OR({dt}="",{mn}="")', '"Còn thiếu: ngày gán và số phút"'),
            ]
            formula = '"✓ Xong"'
            for cond, msg in reversed(checks):
                formula = f"IF({cond},{msg},{formula})"
            put(ws, f"A{R_STATUS}", "KIỂM TRA", Font(name=F, size=12, bold=True), align=None)
            put(ws, f"B{R_STATUS}", "=" + formula, Font(name=F, size=13, bold=True), align=wrap)
            status_colours(ws, f"B{R_STATUS}")
            put(ws, "B2", f"=B{R_STATUS}", bold, align=None)
            status_colours(ws, "B2")

            for ref, dv in (
                (f"C{R_Q1}", DataValidation(type="list", formula1=f'"{Q1_OK},{Q1_NO}"')),
                (f"C{R_Q2}", DataValidation(type="list", formula1=f'"{Q2_NO},{Q2_YES}"')),
                (C, DataValidation(type="list", formula1='"' + ",".join(LABEL) + '"')),
                (D, DataValidation(type="whole", operator="between", formula1="0", formula2="100",
                                   error="Điểm là số nguyên từ 0 đến 100.", showErrorMessage=True)),
                (f"C{R_PRIMARY}", DataValidation(type="list", formula1=f"=$A${R_FIRST}:$A${R_LAST}")),
                (f"C{R_DATE}", DataValidation(type="date", operator="between", formula1="46023", formula2="46752",
                                              error="Nhập ngày dạng ngày/tháng/năm, năm 2026 hoặc 2027.",
                                              showErrorMessage=True)),
                (f"C{R_MIN}", DataValidation(type="decimal", operator="between", formula1="0.1", formula2="600",
                                             error="Nhập số phút, ví dụ 7 hoặc 7,5.", showErrorMessage=True)),
            ):
                ws.add_data_validation(dv)
                dv.add(ref)
            ws.freeze_panes = f"A{R_NARR + 1}"   # loi ke dung yen khi cuon bang 15 ma
            ws.protection.sheet = True
            ws.protection.formatColumns = ws.protection.formatRows = False

        book = wb.create_sheet("Sổ mã")
        heads = [("current_code", "Mã", 7), ("current_name_vi", "Nhóm bệnh", 30),
                 ("chapter_block", "Chương / nhóm ICD-10", 26), ("clinical_scope", "Phạm vi", 34),
                 ("inclusion_notes", "Gợi ý «Ủng hộ» khi", 40), ("conditional_notes", "Gợi ý «Cần thêm thông tin» khi", 40),
                 ("contradiction_notes", "Gợi ý «Loại trừ» khi", 40), ("confusable_codes", "Dễ nhầm với", 14)]
        put(book, "A1", "Sổ mã 15 nhóm (hội đồng chọn 16/10) — mô tả là bản nháp; thấy sai hoặc thiếu, xin ghi vào ô câu hỏi của ca",
            bold, align=None)
        for k, (key, title, w) in enumerate(heads):
            col = chr(ord("A") + k)
            book.column_dimensions[col].width = w
            put(book, f"{col}2", title, bold, HEAD)
            for j, code in enumerate(codes):
                put(book, f"{col}{j + 3}", code[key].replace(";", ", ") if key == "confusable_codes" else code[key])
        for j, code in enumerate(codes):
            longest = max(len(code[k]) / w for k, _, w in heads)
            book.row_dimensions[j + 3].height = 15 * (int(longest) + 1) + 3
        book.freeze_panes = "B3"
        book.protection.sheet = True

        for ws in wb.worksheets:
            ws.sheet_view.zoomScale = 110
            ws.sheet_properties.pageSetUpPr.fitToPage = True   # in ra: vua mot trang ngang
            ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        path = out_dir / ten.format(ann)
        wb.save(path)
        print("da tao", path)


# ---------------------------------------------------------------- doc
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"


def _sheets(path: Path) -> dict[str, dict[str, str]]:
    """{ten trang: {o: gia tri}} chi bang thu vien chuan; ngay de dang so seri cua Excel."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")).iter(f"{REL}Relationship")}
        out = {}
        for sh in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
            target = rels[sh.get(f"{{{NS['r']}}}id")].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            cells = {}
            for c in ET.fromstring(z.read(target)).iter(f"{{{NS['m']}}}c"):
                kind, v = c.get("t"), c.find("m:v", NS)
                if kind == "inlineStr":
                    val = "".join(t.text or "" for t in c.iter(f"{{{NS['m']}}}t"))
                elif v is None:
                    continue
                elif kind == "s":
                    val = shared[int(v.text)]
                else:
                    val = v.text or ""
                cells[c.get("r")] = val.strip()
            out[sh.get("name")] = cells
    return out


def _iso(value: str, where: str) -> str:
    if re.fullmatch(r"\d+(\.0+)?", value):
        return (date(1899, 12, 30) + timedelta(days=int(float(value)))).isoformat()
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", value)
    if m:
        return date(int(m[3]), int(m[2]), int(m[1])).isoformat()
    raise ValueError(f"{where}: ngay gan {value!r} khong doc duoc")


def doc(out_dir: Path, files: list[Path]) -> None:
    ann_rows, pl_rows, ooc_rows, errors, chua_tinh = [], [], [], [], []
    ooc_on = json.loads(CONFIG.read_text(encoding="utf-8")).get("out_of_codebook_flag") is True
    for path in files:
        for name, cells in _sheets(path).items():
            if not name.startswith("Ca "):
                continue
            where = f"{path.name} / {name}"
            case, ann = cells.get(META_CASE, ""), cells.get(META_ANN, "")
            if not case or not ann:
                errors.append(f"{where}: thieu ma ca (o {META_CASE}) hoac ma bac si (o {META_ANN}); cot an F bi mat, "
                              "thuong do phieu bi luu lai hoac chep sang tep khac - xin lai tep goc")
                continue
            g = lambda r, col="C": cells.get(f"{col}{r}", "")  # noqa: E731
            rnd = cells.get(META_ROUND) or "1"
            if rnd not in ("1", "2"):
                errors.append(f"{where}: vong {rnd!r} o {META_ROUND} la")
                continue
            if not g(R_STATUS, "B"):
                chua_tinh.append(where)
            elif g(R_STATUS, "B") != "✓ Xong":
                errors.append(f"{where}: o kiem tra = {g(R_STATUS, 'B')!r}")
                continue
            supported = []
            for r in range(R_FIRST, R_LAST + 1):
                label = g(r)
                if not label:
                    continue
                if label not in LABEL:
                    errors.append(f"{where}: nhan dinh {label!r} o C{r} la")
                    continue
                pts = g(r, "D") or "0"
                pl_rows.append([case, ann, rnd, g(r, "A"), LABEL[label], str(int(float(pts)))])
                if LABEL[label] == "supported":
                    supported.append(g(r, "A"))
            try:
                minutes = float(g(R_MIN).replace(",", "."))
                day = _iso(g(R_DATE), where)
            except ValueError as exc:
                errors.append(f"{where}: {exc}")
                continue
            la_ooc = "true" if g(R_Q2) == Q2_YES else "false"
            ann_rows.append([case, ann, rnd, day, g(R_PRIMARY), "true" if g(R_Q1) == Q1_NO else "false",
                             str(round(minutes * 60)), g(R_NOTE, "B")] + ([la_ooc] if ooc_on else []))
            ooc_rows.append([case, ann, la_ooc, g(R_DESC), ""])
    if errors:
        sys.exit("Chua doc duoc, sua trong phieu roi chay lai:\n  " + "\n  ".join(errors))
    out_dir.mkdir(parents=True, exist_ok=False)   # du lieu goc bat bien: khong ghi de

    def write(name, header, rows):
        with open(out_dir / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(rows)

    write("annotations", ["case_id", "annotator_id", "round", "annotated_at", "primary_code", "insufficient",
                          "time_spent_sec", "notes"] + (["out_of_codebook"] if ooc_on else []), ann_rows)
    write("plausibility", ["case_id", "annotator_id", "round", "code", "class", "points"], pl_rows)
    write("wp5_ngoai_so_ma", ["case_id", "annotator_id", "la_ngoai_so_ma", "mo_ta_chan_doan_kha_di", "ghi_chu"],
          ooc_rows)
    for name in ("debrief", "adjudication"):
        (out_dir / f"{name}.csv").write_bytes((WORKBOOK / f"{name}.csv").read_bytes())
    if ooc_on:  # mau v1.2 chi co cot bat buoc; cot tuy chon cua tu dien them o day (DEV-042)
        mau = (WORKBOOK / "adjudication.csv").read_text(encoding="utf-8").rstrip("\n")
        (out_dir / "adjudication.csv").write_text(mau + ",out_of_codebook_final\n", encoding="utf-8", newline="")
    print(f"da ghi {out_dir}: {len(ann_rows)} phieu, {len(pl_rows)} dong diem. Kiem tiep bang "
          f"20261016_WP5_workbook_check_v1.3.py --du-lieu {out_dir}")
    if chua_tinh:
        print(f"CANH BAO: {len(chua_tinh)} trang ca co o KIEM TRA rong (tep khong luu bang Excel nen cong thuc "
              f"chua duoc tinh). Buoc kiem '✓ Xong' KHONG chay cho cac trang nay; workbook_check la buoc kiem "
              f"bat buoc. Tep: {sorted({w.split(' / ')[0] for w in chua_tinh})}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="lenh", required=True)
    t = sub.add_parser("tao")
    t.add_argument("--ra", type=Path, required=True)
    t.add_argument("ma", nargs="+")
    t.add_argument("--gan-lai", type=Path)
    t.add_argument("--kiem-sau-trao-doi", type=Path)
    d = sub.add_parser("doc")
    d.add_argument("--ra", type=Path, required=True)
    d.add_argument("tep", nargs="+", type=Path)
    a = p.parse_args()
    if a.lenh == "tao" and a.gan_lai and a.kiem_sau_trao_doi:
        sys.exit("Chon mot trong --gan-lai va --kiem-sau-trao-doi")
    tao(a.ra, a.ma, a.gan_lai, a.kiem_sau_trao_doi) if a.lenh == "tao" else doc(a.ra, a.tep)
