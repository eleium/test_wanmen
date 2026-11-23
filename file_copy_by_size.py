# 根据文件的大小,操作文件,比如copy,move等

import shutil
from pathlib import Path


def copy_size(source_dir, target_dir):
    target_dir.mkdir(parents=True, exist_ok=True)
    for file in source_dir.rglob("*.mp3"):
        if file.resolve() == Path(__file__).resolve():
            continue
        if any(
            part in file.parts
            for part in ("t_venv", "venv", ".venv", "env", "site-packages")
        ):
            continue
        if not file.is_file():
            continue

        file_size = file.stat().st_size / 1024 / 1024
        if file_size > 10:
            dest = target_dir / file.name
            if not dest.exists():
                shutil.copy2(file, dest)


if __name__ == "__main__":
    source_dir = Path("/home/elei/test/林忆莲")
    target_dir = Path("/home/elei/learning/size_dir")

    copy_size(source_dir, target_dir)
