'''给表格中的每一个员工建立一个文件夹,文件夹的名字是员工的名字'''
import os

from openpyxl import load_workbook


def xlsx_operate(source_file, target_dir):

    # 建立目标文件夹
    os.makedirs(target_dir, exist_ok=True)

    # 1,读取excel文件,获得一个excel文件对象,可以看做成一个字典,字典的value是众多的sheet
    work_book = load_workbook(source_file)

    # 2,读取这个excel文件的某一个sheet,像读取字典的key,得到value一样,得到一个类似列表的sheet对象.里面有行\列等
    work_sheet = work_book["工作表1"]

    # 3,遍历这个sheet的所有行,这个列表就是众多 行和列组成的.现在只对行操作
    # ws = [x for x in work_sheet.rows]

    # 将work_sheet对象的rows转化为列表
    ws = list(work_sheet.rows)

    # 推导式的原来写法:
    # for ws in work_sheet.rows:

    # 4,遍历这个sheet的行内容:从第一行开始(不读取第0行,因为第0行一般是A,B,C,D等每一列的头部名称)
    # 因为用的是推导式写法,就不需要缩进
    for i in ws[1:]:
        # print(i)

        # 可以对这个行的内容进行切片操作,当作一个列表
        # print(i[0].value, i[1].value, i[2].value, i[3].value)

        # 因为要给每个员工建立文件夹,以他们的名字命名文件夹最佳,所以取每个人的名字,
        name = i[0].value
        # 如果name不是空的,就继续
        if not name:
            continue
        # 将名字字符串化,并去除前后空格以便后续操作
        name_str = str(name).strip()

        # 创建文件
        os.makedirs(os.path.join(target_dir, name_str), exist_ok=True)

        # 拿到这个文件的拼接路径,(可以多个参数拼接)
        file_path = os.path.join(target_dir, name_str, f"{name_str}资料.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"姓名:{i[0].value}\n")
            f.write(f"职业:{i[1].value}\n")
            f.write(f"年龄:{i[2].value}\n")
            f.write(f"学历:{i[3].value}\n")


if __name__ == "__main__":
    source_file = "/home/elei/test/staff.xlsx"
    target_dir = "/home/elei/learning/staff_task"

    xlsx_operate(source_file, target_dir)
