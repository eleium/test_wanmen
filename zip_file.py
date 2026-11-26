"""将new_move的文件,压缩打包到zip_folder中,起名字叫'new_move.zip',并写一个压缩内容清单'new_move.txt'."""

import zipfile
from pathlib import Path

source_dir = Path("/home/elei/learning/new_move")
target_dir = Path("/home/elei/learning/zip_folder")
target_dir.mkdir(parents=True, exist_ok=True)

with (
    zipfile.ZipFile(target_dir / "new_move.zip", "w") as z,
    open(target_dir / "new_move.txt", "w", encoding="utf-8") as w,
):
    for file in source_dir.glob("*.py"):
        if file.is_file():
            z.write(file, arcname=file.name)
            w.write(file.name + "\n")


# 📜 道爷的《压缩心法》完整版：
import zipfile
from pathlib import Path

# 1. 设定源文件夹，取文件
source_dir = Path("/home/elei/learning/old_move")

# 2. 设定目标文件夹（存放压缩包和清单），没有就创建
target_dir = Path("/home/elei/learning/zip_folder")
target_dir.mkdir(parents=True, exist_ok=True)

# 3. 用 with 语句打开“盒子”(ZipFile) 和“清单”(txt)，免得忘记关门
# 注意：用 ZIP_DEFLATED 启用真正的压缩，而不是只打包
with (
    zipfile.ZipFile(target_dir / "backup.zip", "w", zipfile.ZIP_DEFLATED) as z,
    open(target_dir / "backup.txt", "w", encoding="utf-8") as w,
):
    # 4. 遍历/过滤文件，把源文件塞进盒子，顺便写进清单
    for file in source_dir.glob("*.py"):
        if file.is_file():
            # z.write 负责把源文件放进盒子，arcname 负责剥离长路径（笔误纠正：是 arcname）
            z.write(file, arcname=file.name)

            # w.write 负责把纯文件名和换行符写进文本清单
            w.write(file.name + "\n")

print("道爷，压缩和清单已双双出炉！")
