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
level_list = [18,20,22,24,26,28,30,32,34,36]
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
    searched_points = []
    try:
        with open("searched_points.txt", "r") as file:
            while True:
                point = file.readline()
                if not point:
                    break
                point = point[:-1]
                searched_points.append(point)
    except:
        print("Don't exist searched.txt")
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
            point_x_y = str(x) + "_" + str(y)
            if point_x_y not in searched_points and (pow(x-x_center,2)+pow(y-y_center,2) <= pow(distance,2)) and (type in type_list) and (level in level_list) \
                    and (pow(x-x_center,2)+pow(y-y_center,2) > pow(distance_min,2)):
                block_list.append(("%s_%s_%s_%s" % (x,y,type,level),int(sqrt(pow(x-x_center,2)+pow(y-y_center,2)))))
        def second_key(block):
            return block[1]
        block_list.sort(key=second_key)
        for block in block_list:
            r.lpush("points","%s_%s" % (block[0],block[1]))

if __name__ == "__main__":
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
    x_center =500
    y_center =5
    distance_min =0
    distance =130
    if type == 0:
        get_points_by_x_y(xmin,xmax,ymin,ymax)
    if type == 1:
        get_points_by_center(x_center,y_center,distance_min,distance)
"""木兮50公里内没有48,50的所有，100公里内没有48,50的稀土石油"""