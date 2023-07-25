import os

# 当前目录
base_dir = 'D:/script'

def find_files(base_dir):
    # print("find_files:%s" % base_dir)
    files = [os.path.join(base_dir, file) for file in os.listdir(base_dir)]

    for file in files:
        if os.path.isdir(file):
            find_files(file)
        else:
            with open(file, encoding="utf-8") as f:
                print("open file %s" % file)
                while True:
                    try:
                        line = f.readline()
                        if "4.1415" in line:
                            print(line)
                        if not line:
                            break
                    except Exception as e:

                        break
find_files(base_dir)
