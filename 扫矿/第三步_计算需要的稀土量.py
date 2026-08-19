#coding:utf-8
import time

import redis

from game_info import *
r =redis.Redis(host="localhost",port=6379)




if __name__ == "__main__":

    start_time = time.time()
    points_number = r.llen("points")
    xitu =0
    for index in range(0,points_number):
        point = r.lindex("points",index)
        point_str = point.decode("utf-8")
        point_level = point_str.split("_")[3]
        print(point_str)
        print(point_level)
        xitu = kuang_xitu[point_level] + xitu
    print("总矿点数为%s" % r.llen("points"))
    print("总需要的稀土为%s" % xitu)