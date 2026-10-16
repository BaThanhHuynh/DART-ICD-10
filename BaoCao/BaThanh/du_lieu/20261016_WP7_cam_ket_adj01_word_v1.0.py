"""Dựng bản Word «Cam kết bảo mật của người phân xử ADJ01» để đính kèm thư mời.

Gốc: mẫu cam kết ở hồ sơ WP6 v0.3 mục 4 (`20261016_WP6_HO_SO_DU_LIEU_DAO_DUC_v0.3.md`). Chỉnh cho vai
người phân xử theo mục 3 (quyền truy cập) và mục 5 (xoá bản sao cục bộ), và theo biên bản v1.5 QĐ13.
Ô [họ tên], ngày, chữ ký để trống cho người ký. Không có tên hay liên hệ của bác sĩ nào trong tệp này.

    uv run --no-project --with python-docx python BaoCao/BaThanh/du_lieu/20261016_WP7_cam_ket_adj01_word_v1.0.py
"""
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "file_nop" / "20261016_WP7_GOI_MOI_ADJ01_v1.0" / "20261016_WP7_CAM_KET_BAO_MAT_ADJ01_v1.0.docx"

INTRO = ("Tôi, [họ tên], tham gia nghiên cứu DART-ICD với vai trò người phân xử độc lập, "
         "mã ẩn danh ADJ01, cam kết:")

CAM_KET = [
    "Chỉ dùng tài liệu được giao cho mục đích phân xử trong nghiên cứu này.",
    "Không sao chép, chụp, chia sẻ ca bệnh, nhãn của các bác sĩ hay kết luận của tôi ra ngoài kênh "
    "nhóm nghiên cứu chỉ định.",
    "Không tìm cách xác định danh tính người được mô tả trong ca. Nếu nhận ra dấu hiệu định danh còn "
    "sót, tôi dừng lại và báo ngay cho Văn Hoàng (phụ trách dữ liệu và kiểm soát chất lượng gán nhãn "
    "của nhóm).",
    "Không tìm cách biết danh tính các bác sĩ đã gán nhãn. Mã ẩn danh là đủ cho việc phân xử.",
    "Chỉ ghi kết luận của tôi vào bảng phân xử. Không sửa, không ghi đè nhãn của bất kỳ bác sĩ nào: "
    "nhãn của từng bác sĩ giữ nguyên.",
    "Phân xử độc lập: không trao đổi với bác sĩ khác về ca hay nhãn, trừ qua kênh nhóm nghiên cứu "
    "chỉ định.",
    "Hiểu rằng nhiệm vụ này không phải chẩn đoán xác định, không thay bác sĩ điều trị và không phải "
    "mã hoá hồ sơ bệnh án.",
    "Xoá các bản sao cục bộ khi xong phần việc của tôi, theo hướng dẫn của nhóm, và xác nhận việc xoá "
    "bằng văn bản cho người phụ trách dữ liệu.",
]

QUYEN = [
    ("Được đọc", "Ca đã bỏ thông tin định danh (bản mù). Nhãn của từng bác sĩ, chỉ mang mã ẩn danh."),
    ("Được ghi", "Chỉ bảng phân xử."),
    ("Không có quyền", "Dữ liệu gốc có định danh (nghiên cứu không thu). Bản khoá thiết kế của ca. "
                       "Bảng ghép mã ẩn danh với tên."),
    ("Thời hạn", "Cấp từ ngày tôi ký cam kết này. Thu hồi khi tôi xong phần phân xử."),
]

PLACEHOLDER = re.compile(r"(\[[^\]]+\])")

doc = Document()
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
doc.core_properties.author = "Nhóm DART-ICD"
doc.core_properties.title = "Cam kết bảo mật của người phân xử ADJ01"


def fill(p, text):
    """Ô [..] cần người ký điền: tô vàng để không bị bỏ sót."""
    for part in PLACEHOLDER.split(text):
        if not part:
            continue
        r = p.add_run(part)
        if PLACEHOLDER.fullmatch(part):
            r.bold = True; r.font.highlight_color = WD_COLOR_INDEX.YELLOW


doc.add_heading("Cam kết bảo mật của người phân xử — DART-ICD", level=0)
p = doc.add_paragraph(); r = p.add_run("Mẫu v1.0 · mã ẩn danh ADJ01. Xin không chuyển tiếp.")
r.italic = True; r.font.color.rgb = RGBColor.from_string("595959")

fill(doc.add_paragraph(), INTRO)
for item in CAM_KET:
    fill(doc.add_paragraph(style="List Number"), item)

doc.add_heading("Quyền truy cập của người phân xử", level=2)
t = doc.add_table(rows=0, cols=2); t.style = "Table Grid"
for nhan, nd in QUYEN:
    cells = t.add_row().cells
    cells[0].text = ""; cells[0].paragraphs[0].add_run(nhan).bold = True
    cells[1].text = nd
doc.add_paragraph()

doc.add_paragraph("Ngày: ……/……/…………")
doc.add_paragraph("Chữ ký: ……………………………………")

all_text = "\n".join(p.text for p in doc.paragraphs) + "\n" + "\n".join(
    c.text for row in t.rows for c in row.cells)
assert "[họ tên]" in all_text and "ADJ01" in all_text
assert not re.search(r"@|\d{8,}", all_text), "không được có email hay số điện thoại"
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print("Đã ghi", OUT.name, "| cam kết:", len(CAM_KET), "| đoạn:", len(doc.paragraphs))
