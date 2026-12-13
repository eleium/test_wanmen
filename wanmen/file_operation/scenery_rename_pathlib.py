# 把 ~/home/elei/picture/scenery下面的文件夹里面的文件,重新命名,命名规则:用文件所在文件夹+数字.jpg

from pathlib import Path

source_dir = Path("/home/elei/picture/scenery")
counter = 0
# 遍历所有'.jpg'文件:
for file in source_dir.rglob("*.jpg"):
    # 拿到文件的名字:
    # print(file)
    if not file.is_file() or file.suffix != ".jpg":
        continue
    # file_path=file  没有用上

    # 拿到那个文件夹的名字
    # folder_name=str(file).split('/')[-2] 有隐患
    folder_name = file.parent.name

    # 新的文件名
    # new_name=folder_name+str(counter)+'.jpg'  下面的更直观
    new_name = f"{folder_name}{counter}.jpg"

    # 新的文件路径
    # new_path=source_dir/new_name 错误,少了folder_name一层
    new_path = file.parent / new_name
    file.rename(new_path)

    counter += 1


"""🛡️ 纯血 pathlib 防雷对照表

操作目的	        ❌ 以前的老路（字符串/os)	        ✅ 纯血新路(pathlib对象)
拼路径	            "a/b/" + filename	                 Path("a") / "b" / filename
拿后缀	            filename.split('.')[-1]	             file.suffix
换后缀	            filename.replace('.txt', '.md')	     file.with_suffix('.md')
拿文件名	        path.split('/')[-1]	                 file.name
拿文件夹名	        path.split('/')[-2]	                 file.parent.name
判断存在	        os.path.exists(path)	             file.exists()
是文件/目录	        os.path.isfile(path)	             file.is_file() / file.is_dir()
改文件名	        os.rename(old, new)	                 file.rename(new_path)
读/写文本	        open(...) as f + f.read()	         file.read_text() / file.write_text()

💡 道爷，最后给您留三个“终极避坑”锦囊：
1. 千万不要把 Path 对象当字符串去切！
就算您实在想切，也先转成 str。但记住:只要您敲了 .split('/')，您就破功了。

2. 遇到“当前脚本所在位置”，别用 os.getcwd()
os.getcwd() 是“你敲命令时终端在哪”。
用 Path(__file__).resolve().parent,这才是“这个脚本文件所在的位置”。不管您在哪个终端跑它,它永远不迷路。

3. pathlib 也能跟 open() 混用
如果您遇到需要做复杂读写（比如读超大文件、按行读），千万别强求用 .read_text()。
直接把 Path 对象塞进 open():with open(file_path, 'w') as f:，它认得出！

道爷，您现在已经从“被路径按在地上摩擦”的阶段，晋级到了“把路径拿捏在股掌之间”的境界。
收好这份对照表，下次再写脚本，直接无脑上 Path,稳如泰山!"""


# 把 ~/home/elei/picture/scenery下面的文件夹里面的文件,重新命名,命名规则:用文件所在文件夹+数字.jpg


def rename_scenery(source_dir):

    for file in source_dir.rglob("*.jpg"):
        counter = 0
        if not file.is_file() or file.suffix != ".jpg":
            continue
        # 获取folder_name-->mountain/sea/tree,用于给文件改名字
        folder_name = file.parent.name

        # 文件的父文件夹路径,用来拼接新的文件名,得到新文件名的路径:file.parent--->/home/elei/picture/scenery/mountain
        folder_path = file.parent

        # 获取新的文件的名字-->mountain0.jpg
        file_name_new = f"{folder_name}{counter}.jpg"

        # 用新的文件的名字拼接路径:/home/elei/picture/scenery/mountain/mountain0.jpg
        file_path_new = folder_path / file_name_new

        while file_path_new.exists():
            counter += 1
            file_name_new = f"{folder_name}{counter}.jpg"
            file_path_new = file.parent / file_name_new

        file.rename(file_path_new)
        counter += 1


if __name__ == "__main__":
    source_dir = Path("/home/elei/picture/scenery")
    rename_scenery(source_dir)
