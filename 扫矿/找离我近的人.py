import math
my_x = 523
my_y = 20
level_min = 35
person_list = []
with open("person.txt","r",encoding="utf-8") as file:
    while True:
        line = file.readline()
        print(line)
        if not line:
            break
        line_split = line.split("_")
        temp_x = int(line_split[1])
        temp_y = int(line_split[2])
        level = line_split[3]
        if int(level) < level_min:
            continue
        name = line_split[4]
        temp_distance = math.sqrt(math.pow((my_x-temp_x),2) +math.pow((my_y-temp_y),2))
        person_list.append([temp_x,temp_y,level,name,temp_distance])
        def fourth_key(block):
            return block[4]
        person_list.sort(key=fourth_key)
print(person_list)