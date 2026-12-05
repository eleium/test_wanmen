from pathlib import Path

# 导入的两种方法:
# 1,导入模块,不导入具体的函数,后面调用的时候要把模块名写道函数的前面
import step1_move

# 2,导入具体的函数,可以直接调用
from step2_rename import rename_file

from UVA_video.organizer.step3_move_date import move_file_date


def main():
    base_dir = Path("/home/elei/test/UVA_video/2025424")
    step1_move.move_file(base_dir)

    source_dir = Path("/home/elei/test/UVA_video/2025424/photo")
    rename_file(source_dir)
    move_file_date(source_dir)

    print("mission completed.")


if __name__ == "__main__":
    main()


"""主程序(main.py):是所有路径的唯一源头，只管传路径。
模块(step1~3):只负责干活,给啥路径就处理啥路径,如果没给(None),就大声喊出来。
绝对安全：所有写死的绝对路径，全部被集中到了 main.py 里，以后想换个手机导入的文件夹，只要改 main.py 里的一行就行！

def main():
    # 您想处理哪个目录，就在主程序里定义
    base_dir = Path('/home/elei/test/UVA_video/2025424')
    
    # 依次派发任务，把路径喂给它们
    step1_move.move_file(base_dir)
    
    source_dir = base_dir / "photo"
    rename_file(source_dir)
    move_file_date(source_dir)

if __name__ == "__main__":
    main()

    """
