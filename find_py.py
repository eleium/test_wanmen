import shutil
from pathlib import Path

source_dir = Path("/home/elei/learning")
target_dir = Path("/home/elei/test")
target_dir.mkdir(parents=True, exist_ok=True)

# 获取本脚本文件的磁盘路径
script_path = Path(__file__).resolve()

for file in source_dir.rglob("*.py"):
    if not file.is_file():
        continue
    # 如果有脚本同名文件,就跳过,不拷贝
    if file.resolve() == script_path:
        continue
    # 如果目标文件夹有同名文件,就跳过
    if (target_dir / file.name).exists():
        continue

    shutil.copy2(file, target_dir / file.name)
