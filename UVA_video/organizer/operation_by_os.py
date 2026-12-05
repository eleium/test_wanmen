import os
import shutil

src_files = "/home/elei/test/UVA_video/2025424/others"

# os.listdir()遍历参数路径下的所有文件和文件夹(只在本层),并返回字符串组成的列表.
for file in os.listdir(src_files):
    # 因为os.listdir()返回的是字符串,所以可以用'string' in 来判断
    if "jpg" in file:
        file_name = src_files + "/" + file
        # shutil.copy(文件名,目标目录)
        shutil.copy2(file_name, "newWorld_1/image")
