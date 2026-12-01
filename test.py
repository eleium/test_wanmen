message = ""
while message != "q":
    message = input("输入名字,按'q'退出.  ")
    print(f"hello {message}.")
    break


message = input("请输入名字,按q退出  ")
while message != "q":
    print(f"你好 {message}.")
    # break


"""在message = q的情况下, 赋值的位置在循环内,将完成一次完整的循环,
   如果在循环外,第一步就被判断为False,不执行了,写不写break 都行.
   如果message != q,就必须写上break,否则就是死循环."""

from pathlib import Path


def rename_file(source_dir):
    for file in source_dir.rglob("*.jpg"):
        counter = 0
        if not file.is_file() or file.suffix != ".jpg":
            continue
        folder_name = file.parent.name
        folder_path = file.parent
        new_name = f"{folder_name}{counter}.jpg"
        new_path = folder_path / new_name

        while new_path.exist():
            counter += 1
            new_name = f"{folder_name}{counter}.jpg"
            new_path = folder_path / new_name

            file.rename(new_path)
            counter += 1


if __name__ == "__main__":
    source_dir = Path("/home/elei/picture/scenery")
    rename_file(source_dir)
