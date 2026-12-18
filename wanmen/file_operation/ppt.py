from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Cm, Pt

"""二,场景模拟: 家具厂的ppt需求

你在一家生成家具的企业,负责产品的物料管理,公司的产品种类丰富,型号繁多,并且定期更新.
你们公司的网站上需要定期更新产品的PPT文档,供客户下载,公司还有很多展示大屏,也需要轮播产品的PPT,
公司的摄影部门已经做好了产品图片的分类文件夹,并且给每个图片以产品名称和型号命名,
产品介绍文档存在Excel中,产品分类是第一列,产品名称和型号是第二列,产品说明是第三列.
你需要将每一类产品做成一个PPT,里面存放这类产品的产品名称型号/产品图片/产品说明.格式如下:

python自动化思路:
1,构建一个PPT样式模板
2,从Excel中读取产品分类/产品名称/型号/和产品说明
3,根据产品名称/型号,匹配文件夹中的图片名字,并写入PPT中.
"""

# ppt文件的创建步骤:
# 1,文件对象pptx--> 2,页面slide--> 3,shape框子--> 4段落paragraph-->文字或图片或音视频 --> pptx.save(完整路径文件名)


ppt = Presentation()  # 创建一个ppt演示文稿对象:presentation-->演示\陈述\展示的意思.

# 创建一个slide:  幻灯片.这里表示ppt的一页.
slide1 = ppt.slides.add_slide(ppt.slide_layouts[1])  # 标准ppt模板布局第二款.  layout:-->版式,模板,布局.也就是新建一个ppt页面.
# 在当前的slide获取所有的shape(框子)
shape = slide1.shapes.placeholders  # 获取现在的布局内的所有'框子'.shape:-->形状,框子
# 注意:placeholder:占位.---->其实就是在定位要修改的'框子'.
# 跟字典赋值一样: {}key=value
shape[0].text = "第一个框子的标题"
# 给这个标题改字体,必须把这个标题先转化为一个段落.(不要用add,不是新增段落.)
pp = shape[0].text_frame.paragraphs[0]
pp.font.size = Pt(24)

shape[1].text = "第二个框子的标题"

# 在shape框子里面可以添加段落:
# 段落1(可以是一行,也可以是多行)
paragraph1 = shape[0].text_frame.add_paragraph()  # 在第一个框子里面,添加一个段落
paragraph1.text = "内容是:上山打老虎"
paragraph1.font.size = Pt(20)
paragraph1.name = "宋体"

# 段落2
p2 = shape[0].text_frame.add_paragraph()  # 在第一个框子里面添加第二个段落
p2.font.size = Pt(20)
p2.text = "老狼请吃鸡"
p2.font.name = "黑体"
p2.font.color.rgb = RGBColor(170, 88, 20)

p3 = shape[1].text_frame.add_paragraph()  # 第二个框子里面添加段落
p3.text = "12345,上山打老虎"
p3.font.name = "song"
p3.font.size = Pt(24)

p4 = shape[1].text_frame.add_paragraph()
p4.text = "星期天的早晨雾茫茫"
p4.font.size = Pt(20)


slide2 = ppt.slides.add_slide(ppt.slide_layouts[6])
new_shape_text = slide2.shapes.add_textbox(Cm(2), Cm(2), Cm(15), Cm(20))

# 增加段落
p3 = new_shape_text.text_frame.add_paragraph()
p3.font.name = "黑体"
p3.text = "今天好运气"
p3.alignment = PP_ALIGN.CENTER

# 在第二页slide[1]的第二个段落添加图片:
p4 = new_shape_text

ppt.save("/home/elei/test/wanmen/file_operation/aaa.pptx")
