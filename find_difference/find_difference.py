#coding:utf-8

list = []
with open('data1.txt',encoding="utf-8") as f:
    while True:
        line = f.readline()
        if line:
            list.append(line)
        else:
            break

list2 = []
with open("data2.txt",encoding="utf-8") as f:
    while True:
        line = f.readline()
        if line:
            list2.append(line)
        else:
            break


list3 = []
for data in list2:
    if data not in list:
        list3.append(data)

print(list3)
print(len(list2))
print(len(list))
with open("difference2.txt","w") as f:
    for data in list3:
        if "json" in data:
            f.write(data)

