# 3,根据照片和视频的名称,将拍摄于不同年份/月份的照片和视频,分别放到不同的文件夹下面,文件夹以年和月份命名.

# 解读:1要先提取文件的名称中的年份/月份,当作新文件夹的名称
#     2,把相应的文件移到相应的新文件夹里面.


import shutil
from pathlib import Path


def move_file_date(source_dir):

    for file in source_dir.glob("*"):
        if not file.is_file():
            continue
        file_name = file.name
        folder_name_date = file_name[:6]
        # print(folder_name_date)

        # 如果用f-str拼,要把f放到最外面.
        # target_dir = Path(f"/home/elei/test/UVA_video/2025424/{folder_name_date}")
        # 或者直接用变量名folder_name_date:
        # target_dir=Path('/home/elei/test/Uva_video/2025424')  / folder_name_date

        # 如果是给别人用,路径跟我的本地不同,就要请出parent大神:(同级使用,glob,如果多级,就要多个parent)
        target_dir = file.parent.parent / folder_name_date

        target_dir.mkdir(parents=True, exist_ok=True)

        new_name = target_dir / file.name
        if new_name.exists():
            continue
        #  移动文件（传新路径或者文件夹都可以，因为move都能完成.传完整路径更稳
        shutil.move(file, new_name)
    # print(type(target_dir))

    print(f"ok,files from {source_dir} are moved to {target_dir}")


if __name__ == "__main__":
    source_dir = Path("/home/elei/test/UVA_video/2025424/photo")

    move_file_date(source_dir)
