import zipfile
from pathlib import Path


def zip_file(source_dir, target_dir):
    target_dir.mkdir(parents=True, exist_ok=True)
    with (
        zipfile.ZipFile(target_dir / "abc.zip", "w", zipfile.ZIP_DEFLATED) as z,
        open(target_dir / "abc.txt", "w", encoding="utf-8") as w,
    ):
        for file in source_dir.glob("*.py"):
            z.write(file, arcname=file.name)
            w.write(f"{file.name}\n")


if __name__ == "__main__":
    source_dir = Path("/home/elei/learning/old_move")
    target_dir = Path("/home/elei/learning/zip_folder")
    zip_file(source_dir, target_dir)
