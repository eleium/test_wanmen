# 2,根据照片和视频的名称(手机拍摄时候自动生成的,带日期),将拍摄于不同年份/月份的照片和视频,
# 分别放到不同的文件夹下面,文件夹以年和月份命名.


from pathlib import Path


def rename_file(source_dir):

    for file in source_dir.glob("*"):
        # 刚刚移动完文件,肯定没有文件夹.但是为了通用,加一层过滤.
        if not file.is_file():
            continue
        # 防止以后再次运行,不停的追加前缀.如果只运行一次,不需要.
        if file.name.startswith("20250406_"):
            continue
        file_name = file.stem
        file_new_name = f"20250406_{file_name}{file.suffix.lower()}"
        file_new_path = file.parent / file_new_name

        # 也是为了防止以后再次运行,覆盖已有的文件.第一次运行不需要.
        counter = 0
        while file_new_path.exists():
            # 在已有计数上增加,避免同名.
            counter += 1
            file_new_name = f"20250406_{file_name}_{counter}{file.suffix.lower()}"
            file_new_path = file.parent / file_new_name

        file.rename(file_new_path)


if __name__ == "__main__":
    source_dirs = {
        "photo": Path("/home/elei/test/UVA_video/2025424/photo"),
        "video": Path("/home/elei/test/UVA_video/2025424/video"),
    }

    # 加个循环,不管有多少个文件夹需要处理,遍历就是:
    for source_dir in source_dirs.values():
        rename_file(source_dir)


# 再次练习,不用计数器,用日期+原文件名:但是需要加个时间戳
# import time

# source_dir=Path('/home/elei/test/UVA_video/2025424')

# for file in source_dir.glob('*'):
#     if not file.is_file():
#         continue
#     #第二次运行,防止覆盖已改名文件
#     if file.name.startswith('20250406_'):
#         continue
#     folder=file.parent

#     file_new_name=f'20250406_{file.suffix.lower()}'
#     file_new_path=folder/file_new_name

#     #防止覆盖已有文件,如果已有,后面的文件序号升一位.
#     while file_new_path.exists():

#         timestamp=int(time.time()*1000)
#         file_new_name=f'20250406_{timestamp}{file.suffix.lower()}'
#         file_new_path=folder/file_new_name

#     file.rename(file_new_path)
#
