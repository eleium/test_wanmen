import os
from pathlib import Path

from docx import Document  # 导入word 文档
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT  # 段落的操作
from docx.oxml.ns import qn  # 中文支持
from docx.shared import Mm, Pt  # 文字的大小磅数/字号
from openpyxl import load_workbook

"""一,场景模拟: invitation 邀请函
公司举办答谢客户会议,要制作100份邀请函.已经有一份嘉宾名单,包括用户姓名,性别和身份.
要求:
1,制作两个不同的邀请函模板,根据用户不同的身份,选择不同的模板.(客户嘉宾guest,和媒体media各一种.)
2,根据用户不同的性别(男,女),对应女士/先生的称呼.
3,使用python全自动生成Word邀请函,并放在不同的目录下.(嘉宾guest和媒体media)

思路:
1,根据excel,对重要的数据节点整理和保存.取得客户的身份/性别.
2,编写邀请函两种
3,根据不同身份生成的的邀请函放存到不同的目录下."""



def template_male(name):
    # 建立一个word文档
    word_document = Document()  # 创建word文档对象
    #中文支持:
    word_document.styles["Normal"].font.name = "Sarasa Mono Sc"
    word_document.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Sarasa Mono Sc")

    # 创建段落p1 标题
    p1 = word_document.add_paragraph()  # 在word 中添加段落
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER  # 这个段落居中 .alignment:居中

    # 添加文字
    run_text_p1 = p1.add_run("万门大学客户大会")
    run_text_p1.font.size = Pt(20)

    # 添加段落p2 邀请函三个字,大标题
    p2 = word_document.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # 添加文字
    run_text_p2 = p2.add_run("邀请函")
    run_text_p2.font.name='simsun'
    run_text_p2._element.rPr.rFonts.set(qn('w:eastAsia'),'simsun')
    run_text_p2.font.size = Pt(36)

    # 添加段落p_customer
    p_customer = word_document.add_paragraph()
    p_customer.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # 添加文字:
    run_text_cust = p_customer.add_run(f"尊敬的 {name} 先生:")
    run_text_cust.font.color.rgb=RGBcolor(170,44,112)
    run_text_cust.font.size = Pt(20)

    # 创建段落p3
    p3 = word_document.add_paragraph()
    # 添加文字
    run_text_p3 = p3.add_run("        诚邀请您参加由万门大学组织的客户答谢会.请于2020年10月1日在北京万门大学总部准时出席.")
    run_text_p3.font.name='宋'
    run_text_p3.font._element.rPr.rFonts.set(qn('w:eastAsia'),'simsun')
    run_text_p3.font.size = Pt(16)

    # 添加段落p4,插入公司logo图片
    p4 = word_document.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # 添加文字:
    run_text_p4 = p4.add_run()
    run_text_p4.add_picture("/home/elei/test/wanmen/file_operation/logo.png", width=Mm(40))

    Guest = "/home/elei/test/wanmen/file_operation/guest"
    os.makedirs(Guest, exist_ok=True)
    word_document.save(os.path.join(Guest, f'{name}.docx'))


def template_female(name):
    # 建立一个word文档
    word_document = Document()  # 创建word文档对象
    word_document.styles["Normal"].font.name = "Sarasa Mono Sc"
    word_document.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Sarasa Mono Sc")

    # 创建段落p1
    p1 = word_document.add_paragraph()  # 在word 中添加段落
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER  # 这个段落居中 .alignment:居中

    # 添加文字
    run_text_p1 = p1.add_run("万门大学客户大会")
    run_text_p1.font.size = Pt(20)

    # 添加段落p2
    p2 = word_document.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # 添加文字
    run_text_p2 = p2.add_run("邀请函")
    run_text_p2.font.size = Pt(36)

    # 添加段落p3
    p_customer = word_document.add_paragraph()
    p_customer.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # 添加文字:
    run_text_cust = p_customer.add_run(f"尊敬的  {name}女士")
    run_text_cust.font.size = Pt(20)

    # 创建段落p3
    p3 = word_document.add_paragraph()
    # 添加文字
    run_text_p3 = p3.add_run("        诚邀请您参加由万门大学组织的客户答谢会.请于2020年10月1日在北京万门大学总部准时出席.")
    run_text_p3.font.size = Pt(16)

    # 添加段落p4,插入公司logo图片
    p4 = word_document.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # 添加文字:
    run_text_p4 = p4.add_run()
    run_text_p4.add_picture("/home/elei/test/wanmen/file_operation/logo.png", width=Mm(40))

    Guest = "/home/elei/test/wanmen/file_operation/guest"
    os.makedirs(Guest, exist_ok=True)
    word_document.save(os.path.join(Guest, "%s.docx" % name))


def template_media(name):
    # 建立一个word文档
    word_document = Document()  # 创建word文档对象
    word_document.styles["Normal"].font.name = "Sarasa Mono Sc"
    word_document.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Sarasa Mono Sc")

    # 创建段落p1
    p1 = word_document.add_paragraph()  # 在word 中添加段落
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER  # 这个段落居中 .alignment:居中

    # 添加文字
    run_text_p1 = p1.add_run("万门大学客户大会")
    run_text_p1.font.size = Pt(20)

    # 添加段落p2
    p2 = word_document.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # 添加文字
    run_text_p2 = p2.add_run("邀请函")
    run_text_p2.font.size = Pt(36)

    # 添加段落p3
    p_customer = word_document.add_paragraph()
    p_customer.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # 添加文字:
    run_text_cust = p_customer.add_run("尊敬的 %s 老师" % name)
    run_text_cust.font.size = Pt(20)

    # 创建段落p3
    p3 = word_document.add_paragraph()
    # 添加文字
    run_text_p3 = p3.add_run("        诚邀请您参加由万门大学组织的客户答谢会.请于2020年10月1日在北京万门大学总部准时出席.")
    run_text_p3.font.size = Pt(16)

    # 添加段落p4,插入公司logo图片
    p4 = word_document.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # 添加文字:
    run_text_p4 = p4.add_run()
    run_text_p4.add_picture("/home/elei/test/wanmen/file_operation/logo.png", width=Mm(40))

    Media = "/home/elei/test/wanmen/file_operation/media"
    os.makedirs(Media, exist_ok=True)
    word_document.save(os.path.join(Media, "%s.docx" % name))

def creator():
    wb = load_workbook("/home/elei/test/wanmen/file_operation/VIP_guest.xlsx")
    ws = wb.worksheets[0]

    for cell in list(ws.iter_rows())[1:]:
        row = [data.value for data in cell]

        if row[1] == "男" and row[2] == "嘉宾":
            template_male(row[0])

        elif row[1] == "女" and row[2] == "嘉宾":
            template_female(row[0])

        elif row[2] == "媒体":
            template_media(row[0])

if __name__=='__main__':
    creator()
