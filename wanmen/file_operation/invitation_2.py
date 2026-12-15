from pathlib import Path

from docx import Document
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT  # 段落操作
from docx.oxml.ns import qn  # 中文支持
from docx.shared import Mm, Pt, RGBColor
from openpyxl import load_workbook


def invitation(base_dir, name, gender, job):

    VIP = base_dir / "invitation" / "VIP"
    VIP.mkdir(parents=True, exist_ok=True)

    Media = base_dir / "invitation" / "MEDIA"
    Media.mkdir(parents=True, exist_ok=True)

    # 建文档,全局字体
    paper = Document()
    paper.styles["Normal"].font.name = "simsun"
    paper.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "simsun")

    # 建段落标题:
    p1 = paper.add_paragraph()
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run_p1 = p1.add_run("Python 学堂毕业典礼")
    run_p1.font.size = Pt(26)

    # 正标题:
    p2 = paper.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run_p2 = p2.add_run("邀请函")
    run_p2.font.size = Pt(36)
    run_p2.font.name = "黑体"
    run_p2._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run_p2.font.color.rgb = RGBColor(120, 140, 60)

    # 抬头段落
    p3 = paper.add_paragraph()
    p3.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

    if gender == "男" and job == "嘉宾":
        run_p3 = p3.add_run(f"尊敬的 {name}先生: ")
        run_p3.font.size = Pt(20)

    elif gender == "女" and job == "嘉宾":
        run_p3 = p3.add_run(f"尊敬的 {name}女士:")
        run_p3.font.size = Pt(20)

    elif job == "媒体":
        run_p3 = p3.add_run(f"欢迎 {name}老师:")
        run_p3.font.size = Pt(20)

    # 正文段落:
    p4 = paper.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run_p4 = p4.add_run("        欢迎参加2026年度表彰大会,请在12月12日9点到达总部大楼会议室.")
    run_p4.font.size = Pt(20)
    run_p4.font.name = "楷体"
    run_p4._element.rPr.rFonts.set(qn("w:eastAsia"), "楷体")
    run_p4.font.color.rgb = RGBColor(170, 200, 40)

    # 引入logo
    p5 = paper.add_paragraph()
    p5.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    run_p5 = p5.add_run()
    run_p5.add_picture(str(base_dir / "logo.png"), width=Mm(40))

    target = Media if job == "媒体" else VIP
    paper.save(str(target / f"{name}.docx"))


if __name__ == "__main__":
    base_dir = Path("/home/elei/test/wanmen/file_operation")
    wb = load_workbook(base_dir / "VIP_guest.xlsx")
    ws = wb.worksheets[0]

    for cell in list(ws.iter_rows())[1:]:
        row = [data.value for data in cell]

        invitation(base_dir, row[0], row[1], row[2])
