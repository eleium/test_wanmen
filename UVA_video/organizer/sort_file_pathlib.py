import datetime
import shutil
from pathlib import Path

# 第一个版本有重大问题:rglob('*')会动态的一直扫描穿透,而后面用了month_dir=file.parent/year/month,
# 也是动态的建立文件夹,造成无限套娃:

# source_dir = Path("/home/elei/test/UVA_video/2025424/others")
# # 不能用: for file in source_dir.rglob('*'):  因为后面要用file.parent,将会陷入无尽的套娃穿透.
# # 因为rglob会一直钻透到最后.
# # glob,rglob 都是有参数 通配符或者具体的字符'.jpg'等,更具体到文件的类型上.
# # 而iterdir,拿出所有的东西,如果有刚刚建立的file.parent/month,就不往下找了,而if not file.is_file(),防住了文件夹.不会套娃.
# for file in source_dir.rglob("*"):
#     if not file.is_file():
#         continue
#     # 复习os方法获得文件的修改时间:
#     # timestamp=os.path.getmtime(file)
#     # realtime=time.localtime(timestamp)
#     # dt=time.strftime('%Y-%m-%d',realtime)
#     # year,month,day=dt.split('-')

#     # 取得文件的时间戳
#     timestamp = file.stat().st_mtime
#     realtime = datetime.datetime.fromtimestamp(timestamp)

#     year = f"{realtime.year}"
#     # f-str字符串的d表示十进制,2表示保留两位数,0表示如果只有一位数,用0充满这两位数. 01,02.
#     month = f"{realtime.month:02d}"

#     # year_dir = file.parent / year
#     # month_dir = year_dir / month
#     # 简化:
#     month_dir = file.parent / year / month
#     # 判断这个文件是否已经在文件夹里面:防止刚新建的文件夹,又被glob扫描,形成套娃执行.
#     if file.is_relative_to(month_dir):
#         continue
#     file_name = file.name
#     file_path = month_dir / file_name
#     # 判断这个文件是否已经存在,防止覆盖.
#     if file_path.exists():
#         continue
#     # 确认要移动了，才创建文件夹（避免产生大量空文件夹）
#     month_dir.mkdir(parents=True, exist_ok=True)

#     shutil.move(str(file), str(file_path))
#     print(f"ok,file is moved to {month_dir}.")


# # 重新写:
# 以静制动版本:静态的路径,静态的文件列表


def sort_file(source):
    files = []
    for file in source.rglob("*"):
        # 判断是否文件夹
        if file.is_file():
            files.append(file)

    # types = [] 建立文件类型列表,没有用处.多此一举.后面直接用file.suffix来拼路径就行.

    for file in files:
        # types.append(file.suffix.lower().strip("."))
        # 获取时间戳:
        timestamp = file.stat().st_mtime
        dt = datetime.datetime.fromtimestamp(timestamp)

        year = str(dt.year)
        month = f"{dt.month:02d}"
        file_name = file.name

        # 防止无后缀文件
        file_type = file.suffix.lower().strip(".")
        if not file_type:
            file_type = "unknown file"

        # for file_type in types:
        # 最关键的一步:用绝对路径从头往后建立文件夹,而不是用file.parent从后往前找,绝对路径一次成型,可以防止套娃.
        month_dir = source / file_type / year / month

        file_path = month_dir / file_name
        # 判断是否有同名,放覆盖:
        if file_path.exists():
            continue
        # 防止套娃:
        if file.is_relative_to(month_dir):
            continue

        month_dir.mkdir(parents=True, exist_ok=True)

        shutil.move(str(file), str(file_path))
        print(f"files are moved to {file_path}.")


if __name__ == "__main__":
    source = Path("/home/elei/test/UVA_video/2025424/others")
    sort_file(source)

    # exists() 管的是“名字冲突”,防止覆盖,is_relative_to() 管的是“位置重合”,防止路径套娃。

    """
💡 道爷的“防乱三条铁律”（建议收藏）

既然您已经悟到了，以后写文件自动化脚本，不管什么语言，默念这三条：
1,先拍快照，再动手：处理文件前，先把所有文件路径抓到一个 List 里。别在遍历文件夹的过程中执行移动或删除。
2,锚定绝对路径:所有的目标文件夹,永远从你指定的那个“根目录(Base)”往后拼，绝不用 file.当前所在位置 去拼。
3,先判断，后建夹：目标文件夹的 mkdir 永远放在所有 if ... continue 判断的最后面。

你之前的代码之所以完美收官，就是因为你不知不觉中把这些静态的规则全部用上了。"""


# 抄一遍无注释版本:


def sort_file(source):
    # 归集文件,从动态转为静态
    files = []
    for file in source.rglob("*"):
        # 判断是否文件夹
        if file.is_file():
            files.append(file)

    for file in files:
        # 获取时间戳:
        timestamp = file.stat().st_mtime
        dt = datetime.datetime.fromtimestamp(timestamp)

        year = str(dt.year)
        month = f"{dt.month:02d}"
        file_name = file.name

        # 防止无后缀文件,无后缀的单独归一个'unknown file'文件夹
        file_type = file.suffix.lower().strip(".")
        if not file_type:
            file_type = "unknown file"

        # 最关键的一步:用绝对路径从头往后建立文件夹,而不是用file.parent从后往前找,绝对路径一次成型,可以防止套娃.
        month_dir = source / file_type / year / month

        file_path = month_dir / file_name
        # 判断是否有同名,放覆盖:
        if file_path.exists():
            continue
        # 防止套娃:
        if file.is_relative_to(month_dir):
            continue

        # 所有条件都符合,再建立目标文件夹.
        month_dir.mkdir(parents=True, exist_ok=True)

        shutil.move(str(file), str(file_path))
        print(f"files are moved to {file_path}.")


if __name__ == "__main__":
    source = Path("/home/elei/test/UVA_video/2025424/others")

    sort_file(source)
