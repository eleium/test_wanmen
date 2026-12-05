"""
1,将手机中的照片和视频传到电脑上.
2,将这些照片和视频分类,分别放到 photo,and video directer.
3,根据照片和视频的名称(手机拍摄时候自动生成的,带日期),将拍摄于不同年份/月份的照片和视频,
分别放到不同的文件夹下面,文件夹以年和月份命名."""

import shutil
from pathlib import Path

# source_dir = Path("/home/elei/test/UVA_video/2025424")
# target_dir = {
#     "photo": source_dir / "photo",
#     "video": source_dir / "video",
#     "others": source_dir / "others",
# }

# for path in target_dir.values():
#     path.mkdir(parents=True, exist_ok=True)

# # 1,将.mp4的后缀的文件move到video文件夹,.jpg的后缀的文件,move到video文件夹
# for file in source_dir.rglob("*"):
#     if not file.is_file():
#         continue

#     if file.suffix.lower() == ".mp4":
#         dest = target_dir["video"] / file.name
#         if dest.exists():
#             continue
#         # 如果shutil.move()的第二个参数是文件夹,就把源文件移动到新的文件夹:如果新文件夹下面没有同名文件,就移过去.如果有,就覆盖.
#         # 如果shutil.move()的第二个参数是具体的文件名,就把源文件移过去,命名为新的文件名.如果有同名的文件,就覆盖.
#         # 所以,第二个参数是dest,或者target_dir['video'],结果一样,都是:/home/elei/test/UVA_video/2025424/video/DJI_003.MP4
#         shutil.move(file, target_dir["video"])

#     elif file.suffix.lower() == ".jpg":
#         dest = target_dir["photo"] / file.name
#         if dest.exists():
#             continue
#         shutil.move(file, target_dir["photo"])

#     else:
#         dest = target_dir["others"] / file.name
#         if dest.exists():
#             continue
#         shutil.move(file, target_dir["others"])


# 精简版:


def move_file(base_dir):
    """把文件夹里面的文件,按照类型分别存放"""
    target_folders = [base_dir / "video", base_dir / "photo", base_dir / "others"]

    for file in base_dir.rglob("*"):
        # 稳一手,如果是文件夹,就跳过
        if not file.is_file():
            continue

        # 🚨 终极防御：如果这个文件所在的目录，已经在我们的目标黑名单里，直接跳过！
        # 这样即使重跑无数次脚本，它也不会把 video 里的文件又拿去判断一遍。
        if file.parent in target_folders:
            continue

        if file.suffix.lower() == ".mp4":
            folder_name = "video"
        elif file.suffix.lower() == ".jpg":
            folder_name = "photo"
        else:
            folder_name = "others"

        dest_dir = base_dir / folder_name
        dest_dir.mkdir(parents=True, exist_ok=True)
        # dest要判断是否有重名.后面shutil.move()使用dest,可以防止文件名与文件夹名重名.
        dest = dest_dir / file.name

        # 如果文件夹有同名文件,跳过
        if dest.exists():
            continue
        shutil.move(str(file), str(dest))
        print(f"{file.name} is moved to {dest}")


if __name__ == "__main__":
    base_dir = Path("/home/elei/test/UVA_video/2025424")

    move_file(base_dir)
