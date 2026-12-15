from pathlib import Path

from docx import Document  # 导入word 文档
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT  # 段落的操作
from docx.oxml.ns import qn  # 中文支持
from docx.shared import Mm, Pt, RGBColor  # 文字的大小磅数/字号
from openpyxl import load_workbook

base_dir = Path("/home/elei/test/wanmen/file_operation")
guests = base_dir / "guests"
guests.mkdir(parents=True, exist_ok=True)

wb = load_workbook(base_dir / "VIP_guest.xlsx")
ws = wb.worksheets[0]

for row in list(ws.iter_rows())[1:]:
    data = [data.value for data in row]

    if data[1] != "男":
        continue
    name = data[0]

    # 创建word文档
    invitation_doc = Document()
    invitation_doc.styles["Normal"].font.name = "Sarasa Mono SC"
    invitation_doc.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Sarasa Mono Sc")

    # 创建段落:标题:
    p1 = invitation_doc.add_paragraph()
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER  # 居中

    # 创建文字
    run_text_p1 = p1.add_run("万门客户答谢大会")
    run_text_p1.font.size = Pt(20)

    # 创建段落2:正标签
    p2 = invitation_doc.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run_text_p2 = p2.add_run("邀请函")
    # 本段落更改字体:
    run_text_p2.font.name = "宋"
    run_text_p2._element.rPr.rFonts.set(qn("w:eastAsia"), "宋")
    run_text_p2.font.size = Pt(36)

    # 创建段落p_customer抬头
    p_customer = invitation_doc.add_paragraph()
    p_customer.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    run_text = p_customer.add_run(f"尊敬的  {name}先生:")
    run_text.font.size = Pt(20)
    # 本段落的文字颜色
    run_text.font.color.rgb = RGBColor(120, 56, 170)

    # 创建段落3:正文
    p3 = invitation_doc.add_paragraph()
    p3.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    run_text_p3 = p3.add_run("        欢迎来参加万门大学客户答谢大会,请于2020年10月1日早9点到总部大门.")
    run_text_p3.font.size = Pt(20)

    # 创建段落4:添加logo
    p4 = invitation_doc.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run_text_p4 = p4.add_run()
    run_text_p4.add_picture(str(base_dir / "logo.png"), width=Mm(40))

    invitation_doc.save(guests / f"{name}.docx")
