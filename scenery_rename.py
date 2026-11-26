import os


def rename_file(source_dir):

    for filepath, folders, files in os.walk(source_dir):
        counter = 0
        for file in files:
            if not file.endswith(".jpg"):
                continue
            old_path = os.path.join(filepath, file)

            # 拿到工作用的,要用于新文件命名的文件夹名字:
            folder_last = filepath.lower().split("/")[-1]

            # 新的文件名:
            new_file_name = folder_last + str(counter) + ".jpg"

            # 新的文件路径,也是新的文件名
            new_path = os.path.join(filepath, new_file_name)

            # 如果新文件名已经存在,就跳过不理会.用一个while循环,如果已有mountain0.jpg,为了防止不停的产生mountain0.jpg:
            while os.path.exists(new_path):
                counter += 1
                # 重新获取新文件的名字和路径
                new_file_name = folder_last + str(counter) + ".jpg"
                new_path = os.path.join(filepath, new_file_name)

            # 用新文件名,重新命名旧的文件名:
            os.rename(old_path, new_path)
            counter += 1


if __name__ == "__main__":
    source_dir = "/home/elei/picture/scenery"

    rename_file(source_dir)

"""发现规律了吗？
    os.path.exists、os.rename、open 这种动作型函数，全部要 old_path 或 new_path(完整路径）。
    split、endswith、字符串拼接 f"{xxx}.jpg" 这种计算型操作，全部要 file 或 new_file_name(纯文件名）。
    
    linux中,一个文件的名字就是路径,是磁盘上的具体位置:/home/elei/picture/scenery/mountain/'abc.jpg'.
    而所谓的文件名是为了看代码的人易读的:'abc.txt
    纯文件名，是路径的最后一部分。
    完整路径，是文件夹路径 + 纯文件名。"""
