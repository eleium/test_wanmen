import os

# 建议用绝对路径.path='/home/elei/learning/new_move'
path = "new_move"
for filepath, folders, files in os.walk(path):
    print(filepath, folders, files)
