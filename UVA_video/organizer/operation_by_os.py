import os
import shutil
import time
from pathlib import Path

# 第一步,先建立要放置文件的文件夹
src_files = "/home/elei/test/UVA_video/2025424"
path_image = Path("/home/elei/test/UVA_video/2025424/new_world_1/image")
path_image.mkdir(parents=True, exist_ok=True)

path_video = Path("/home/elei/test/UVA_video/2025424/new_world_1/video")
path_video.mkdir(parents=True, exist_ok=True)

# 第二步,把所有文件分类放入不同的文件夹里面.

# os.listdir()遍历参数路径下的所有文件和文件夹(只在本层),并返回字符串组成的列表.
for file in os.listdir(src_files):
    # 因为os.listdir()返回的是字符串,所以可以用'string' in 来判断
    file_name = src_files + "/" + file
    if ".jpg" in file:
        # shutil.copy(文件名,目标目录)
        shutil.move(file_name, path_image)
        # 第三步,将文件按照年份/月份分类

    elif ".mp4" in file:
        shutil.move(file_name, path_video)

for file in os.listdir(path_image):
    file_name = os.path.join(path_image, file)
    # 1获取当前时间:
    modify_time = os.path.getmtime(file_name)
    real_time = time.localtime(modify_time)
    dt_time = time.strftime("%Y-%m-%d", real_time)
    # 获得年份,月份,日期字符串
    year, month, day = dt_time.split("-")

    folder = os.path.join(path_image, year, month)
    os.makedirs(folder, exist_ok=True)
    # 有os.makedirs默认的parents=True,和exist_ok=True兜底,一刀流把不同的for出来的file的年份与月份文件夹一行代码搞定.
    # folder_month=os.path.join(folder_year,month)
    # os.makedirs(folder_month,exist_ok=True)
    shutil.move(file_name, folder)


for file in os.listdir(path_video):
    file_name = os.path.join(path_video, file)

    modify_time = os.path.getmtime(file_name)
    real_time = time.localtime(modify_time)
    data_time = time.strftime("%Y-%m-%d", real_time)
    year, month, day = data_time.split("-")

    folder = os.path.join(path_video, year, month)
    os.makedirs(folder, exist_ok=True)
    shutil.move(file_name, folder)


"""
# 在os中,单独的 file 是文件的名字:dji-88888-33.jpg,
# 而file_name=os.path.join('/home/elei.....',file)是一个完整的文件路径:/home/elei/test...../dji-88888-33.jpg,
# 这个文件操作,比如shutil.copy,move()都要用全路径的file_name,
# 因为file_name才代表这个文件的真实地址,
# 而file不能代表.对它操作,python会在当前目录下寻找.
# 而pathlib就简单了,其中的file 是一个路径对象,本身就含路径:
for file in dir.glob('*'): file就是一个dir对象:/home/elei/test.....88.jpg
    """
