#coding:utf-8
import time

import redis

from math import pow,sqrt
r =redis.Redis(host="localhost",port=6379)
type_list_standard = [1, 2, 3, 4, 5]
level_list_standard = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48,
                           50]
#1:铁 2:铝 3:钛 4:石油 5:稀土
type_list = [1,2,3,4,5]
level_list = [44]
other_peopel_min_level = 35
other_person_list = []
distance_to_other= 70
safe_list = [[506,480],[228,296]]
my_x = 506
my_y = 480

# level_list = [2]
def get_points_by_x_y(xmin,xmax,ymin,ymax):
    with open("map.txt", "r") as f:
        while True:
            line = f.readline()
            info_list = line.split("_")
            x = int(info_list[1])
            y = int(info_list[2])
            type = int(info_list[3])
            level = int(info_list[4])
            if (x <= xmax) and (x>=xmin) and (y<=ymax) and (y>=ymin) and (type in type_list) and (level in level_list):
                r.lpush("points","%s_%s_%s_%s" % (x,y,type,level))
def get_points_by_center(x_center,y_center,distance_min,distance):
    print(other_person_list)
    with open("map.txt", "r") as f:
        block_list = []
        while True:
            line = f.readline()
            if "_" not in line:
                break
            info_list = line.split("_")

            x = int(info_list[1])
            y = int(info_list[2])
            type = int(info_list[3])
            level = int(info_list[4])
            if (pow(x-x_center,2)+pow(y-y_center,2) <= pow(distance,2)) and (type in type_list) and (level in level_list) \
                    and (pow(x-x_center,2)+pow(y-y_center,2) > pow(distance_min,2)):
                flag = False
                for other_people in other_person_list:
                    other_x = other_people[0]
                    other_y = other_people[1]
                    if (pow(x-other_x,2)+pow(y-other_y,2) < pow(distance_to_other,2)):
                        flag = True
                        # if x ==185 and y == 221:
                        #     print(other_people)
                        break
                if not flag:
                    block_list.append(("%s_%s_%s_%s" % (x,y,type,level),int(sqrt(pow(x-x_center,2)+pow(y-y_center,2)))))
        def second_key(block):
            return block[1]
        block_list.sort(key=second_key)
        print(block_list)

def find_all_other_people():    
    with open("person.txt","r",encoding="utf-8") as file:
        while True:
            line = file.readline()
            if not line:
                break
            line_split = line.split("_")
            temp_x = int(line_split[1])
            temp_y = int(line_split[2])
            level = line_split[3]
            if int(level) < other_peopel_min_level:
                continue
            if [temp_x,temp_y] not in safe_list:

                other_person_list.append([temp_x,temp_y,level])
            
if __name__ == "__main__":
    find_all_other_people()
    r.flushall()
    start_time = time.time()
    """
    type == 0:根据坐标获得点
    type==1，根据距离获得点
    """
    type = 1
    xmin=0
    xmax=300
    ymin=0
    ymax=300
    x_center =my_x
    y_center = my_y
    distance_min =0
    distance = 110
    if type == 0:
        get_points_by_x_y(xmin,xmax,ymin,ymax)
    if type == 1:
        get_points_by_center(x_center,y_center,distance_min,distance)
