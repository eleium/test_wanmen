import os

source_dir = "/home/elei/picture/scenery"

for filepath, folders, files in os.walk(source_dir):
    print(filepath)
    counter = 0
    for file in files:
        if "*.jpg" in files:
            print(filepath)
        last_name = filepath.split("\\")[-1]

        renamed = last_name + str(counter) + ".jpg"

        os.rename(os.path.join(filepath, file), os.path.join(filepath, renamed))
        counter += 1
