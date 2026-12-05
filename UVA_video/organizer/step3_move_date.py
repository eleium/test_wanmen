# 3,根据照片和视频的名称,将拍摄于不同年份/月份的照片和视频,分别放到不同的文件夹下面,文件夹以年和月份命名.

# 解读:1要先提取文件的名称中的年份/月份,当作新文件夹的名称
#     2,把相应的文件移到相应的新文件夹里面.


# import shutil
# from pathlib import Path


# def move_file_date(source_dir):

#     for file in source_dir.glob("*"):
#         if not file.is_file():
#             continue
#         file_name = file.name
#         folder_name_date = file_name[:6]
#         # print(folder_name_date)

#         # 如果用f-str拼,要把f放到最外面.
#         # target_dir = Path(f"/home/elei/test/UVA_video/2025424/{folder_name_date}")
#         # 或者直接用变量名folder_name_date:
#         # target_dir=Path('/home/elei/test/Uva_video/2025424')  / folder_name_date

#         # 如果是给别人用,路径跟我的本地不同,就要请出parent大神:(同级使用,glob,如果多级,就要多个parent)
#         target_dir = file.parent.parent / folder_name_date

#         target_dir.mkdir(parents=True, exist_ok=True)

#         new_name = target_dir / file.name
#         if new_name.exists():
#             continue
#         #  移动文件（传新路径或者文件夹都可以，因为move都能完成.传完整路径更稳
#         shutil.move(file, new_name)
#     # print(type(target_dir))

#     print(f"ok,files from {source_dir} are moved to {target_dir}")


# if __name__ == "__main__":
#     source_dir = Path("/home/elei/test/UVA_video/2025424/photo")

#     move_file_date(source_dir)

import shutil
from pathlib import Path


def move_file_date(source_dir):
    # # 判断文件夹是否空的.第一种方法
    # if not any(source_dir.iterdir()):
    #     print("director is empty.")
    #     #用return 来结束函数.注意不要用break,continue,那是for ,while循环用的.
    #     return

    # # 判读文件夹是否为空,第二种方法:
    # if len(list(source_dir.iterdir())) == 0:
    #     print(f"{source_dir} is empty.")
    #     return

    # 解决空文件夹的方法,用计数器
    counter = 0
    category_name = source_dir.name
    for file in source_dir.glob("*"):
        if not file.is_file():
            continue

        file_name = file.name
        folder_name_date = file_name[:6]

        target_dir = file.parent.parent / folder_name_date / category_name
        target_dir.mkdir(parents=True, exist_ok=True)

        new_name = target_dir / file.name
        if new_name.exists():
            continue

        shutil.move(file, new_name)
        counter += 1

    if counter == 0:
        # 几种方法都可以避免空文件夹,但是核心是不能出现{target_dir}:空文件夹,for循环不执行,不产生target_dir,报错.
        print(f"ok,there is no file in  {source_dir}. mission failed.")


if __name__ == "__main__":
    source_dir = Path("/home/elei/test/UVA_video/2025424/photo")

    move_file_date(source_dir)
    move_file_date(Path("/home/elei/test/UVA_video/2025424/video"))


"""咱们把 .name 的三种情况扒光：

1. 尾部是文件
    Path("/home/elei/test/abc.txt").name 👉 "abc.txt"（返回带后缀的纯文件名）

2. 尾部是文件夹
    Path("/home/elei/test/photo").name 👉 "photo"（返回文件夹名）

3. 您问的核心：尾部有斜杠怎么办？
您猜得完全正确！如果有斜杠，它会自动往前退一级。
    Path("/home/elei/test/photo/").name 👉 依然是 "photo"!
    
    果您想取文件的后缀（比如 .txt),您之前用的是 file.suffix。那么问题来了:
如果这个路径是个文件夹（比如 .../photo),它的 .suffix 是什么？
    答案：是空字符串 ''。因为文件夹没有后缀，只有名字。
    如果您有个奇葩文件夹叫 我的照片.2024,它的 .suffix 就是 .2024。
此外，.name 有个双胞胎兄弟叫 .stem。
    如果是文件：.name 是 abc.txt,.stem 是 abc。
    如果是文件夹（.../photo):.name 是 photo,.stem 也是 photo(因为它没有后缀可以砍）。"""
