# BASE_DIR = Path(__file__).resolve().parent
# # BASE_DIR已经是路径对象,后续操作不用再套Path()了.

# source_dir = BASE_DIR / "others"
# dir_srt = source_dir / "srt"
# dir_srt.mkdir(parents=True, exist_ok=True)

# dir_lrf = source_dir / "lrf"
# dir_lrf.mkdir(parents=True, exist_ok=True)

# # 把不同后缀的文件移到相应的文件夹里
# for file in source_dir.glob("*"):
#     if not file.is_file():
#         continue
#     # 文件的原路径现在用不到.
#     # file_path_source = Path(file.parent / file.name)

#     # 先拿到后缀符合的文件,再判断文件是否已经存在,所以把文件目标路径放到后缀判断之后.
#     # if file_path_srt.exists() or file_path_lrf.exists():
#     #     continue

#     if file.suffix.lower() == ".srt":
#         file_path_srt = dir_srt / file.name
#         if file_path_srt.exists():
#             continue
#         shutil.move(file, dir_srt)
#     elif file.suffix.lower() == ".lrf":
#         file_path_lrf = dir_lrf / file.name
#         if file_path_lrf.exists():
#             continue
#         shutil.move(file, dir_lrf)

#     # file_time=file.stat().st_mtime
#     # print(file_time)

"""
# 重新写:
# 1,用户输入源文件夹和目标文件夹
source_dir = Path(input("enter source direction:  "))
target_dir = Path(input("enter target direction:  "))

# 2,多个类型一次分好
target_type = ["lrf", "srt", "jpg", "mp4"]

target_dirs = {}
for file_type in target_type:
    folder = target_dir / file_type
    folder.mkdir(parents=True, exist_ok=True)
    target_dirs[file_type] = folder


# 3,如果建立脚本就设定好了目标文件夹:
# target_dir = Path("/home/elei/UVA_video/2025424/other")

# dir_lrf = target_dir / "lrf"
# dir_lrf.mkdir(parents=True, exist_ok=True)

# dir_srt = target_dir / "srt"
# dir_srt.mkdir(parents=True, exist_ok=True)

# 文件按类别分类
for file in source_dir.rglob("*"):
    # 文件夹过滤
    if not file.is_file():
        continue
    # #如果已经搬运过同名文件夹,就跳过
    if file.parent in target_dirs.values():
        continue

    file_suffix = file.suffix.lower().strip(".")
    if file_suffix in target_dirs:
        file_folder = target_dirs[file_suffix]
        file_path = file_folder / file.name
        # if file.suffix.lower() == ".lrf":
        # #如果已经搬运过同名文件夹,就跳过
        # if file.parent==target_dirs['lrf']:
        #     continue
        # file_name=file.name
        # file_path=target_dirs['lrf']/file_name
        # 如果目标文件夹已有同名文件,跳过
        if file_path.exists():
            continue
        shutil.move(file, file_path)
    # elif file.suffix.lower() == ".srt":
    #     # if file.parent==target_dirs['srt']:
    #     #     continue
    #     file_name=file.name
    #     file_path=target_dirs['srt']/file_name
    #     if file_path.exists():
    #         continue
    #     shutil.move(file, target_dirs["srt"])
    #"""

# 干净版:
import shutil
import sys
from pathlib import Path


def operate_file(source_dir, target_dir):
    target_type = ["lrf", "srt", "jpg", "mp4"]

    target_dirs = {}
    for file_type in target_type:
        folder = target_dir / file_type
        folder.mkdir(parents=True, exist_ok=True)
        # 字典的添加键值对: dict{}[key]=value
        target_dirs[file_type] = folder

    for file in source_dir.rglob("*"):
        if not file.is_file():
            continue
        if file.parent in target_dirs.values():
            continue
        file_suffix = file.suffix.lower().strip("")
        if file_suffix in target_dirs:
            file_folder = target_dirs[file_suffix]
            file_path = file_folder / file.name
            if file_path.exists():
                continue
            shutil.move(file, file_path)


if __name__ == "__main__":
    while True:
        source_input = input("Enter source direction:    ").strip()
        if source_input == "q":
            sys.exit()
        if not source_input:
            print("enter the direction now.")
            continue
        source_dir = Path(source_input)
        if not source_dir.exists():
            print("The direction is not exists.")
            continue
        break
    while True:
        target_input = input("Enter target direction:    ").strip()
        if target_input == "q":
            exit()
        if not target_input:
            print("enter the direction now.")
            continue

        target_dir = Path(target_input)
        target_dir.mkdir(parents=True, exist_ok=True)
        break

    operate_file(source_dir, target_dir)
