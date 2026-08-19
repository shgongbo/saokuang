import zlib
import math
import time
import json
import winsound
from game_info import *
def getKuangchan(timeStamp,uid,zid):
    timeStamp = str(timeStamp)
    uid = str(uid)
    zid = str(zid)
    b1 = math.floor(math.floor(int(timeStamp[7:])) *4.1415)  % 3
    b2 = math.floor(int(timeStamp[6:]) % 7)
    b3 = math.floor(int(timeStamp[5:]) % 6)
    b4 = math.floor(int(uid) *3.1415 % 9)
    b5 = math.floor(int(uid) % 3)
    b6 = math.floor(int(uid) % 4)
    b7 = math.floor(int(zid) *5.57 % 3)
    b8 = math.floor(int(zid) * 7.78)
    b9 = math.floor(int(zid) * 8.35)
    b10 = math.floor(int(timeStamp[8:]) * 3.5541)
    b11 = math.ceil(int(timeStamp[9:]) * 1.5541)

    if b10 % 2 == 0:
        b5 = math.floor(int(uid) %3)
        b2 = 7
    elif b10 %3 == 0:
        b1 = math.ceil(b1 * b10 % 4)
    elif b11 < 3:
        b7 = math.floor(b7 * 1.23123)
    elif b11 > 3 and b11 < 8:
        b7 = math.floor(b7 *5.12)
    else:
        b8 = math.ceil(b8*1.235)

    tb = ["4u5h", "894n", "g5h6", "45", "y5g4", "6g5v", "g45t", "M4f55", "5s6V", "4646", "g8M1", "642", "g7v0",
          "11y7", "647n", "9J5g", "j8m0", "98f7", "903n", "146T", "884n", "f3M9", "4gf6", "9fa9", "6699", "Mg80", "5g",
          "fakp", "8fja", "0ak0", "m2z35", "t8j0", "j9fa", "4f67m", "h9o0g", "80j9", "9f9j", "902m", "9hs8", "6h8n",
          "32m9", "7z8", "78j1", "8"]
    tb2 = ["9fj9", "j4f6", "64", "gy6h", "g5a5", "a6m7", "Grv2", "6656", "j7m5", "8739", "f9a06", "589G", "9af9",
           "a4D6G", "8J77", "9jG5", "9j67", "8fi6", "9a65", "g64g", "t6m3t", "4zku8", "9jf9", "M8iy", "0O0j", "G26D",
           "1iz5G", "8839", "0ag50", "8fu9", "8h9h", "56", "0o08"]
    ttbb = tb[math.floor(math.floor(int(timeStamp[8:])) % 20)]
    mbbd = str(b4*b1*b8+b3*b5) + ttbb + str(b4*b5+b8)+str(b2*b3*b8)
    ttbb2 = tb2[math.floor(math.floor(int(timeStamp[8:])) % 30)]
    ttbb3 = tb2[math.floor(math.floor(int(timeStamp[7:])) % 30)]
    mbbd = mbbd + str(b3*b4+b11*b1) + ttbb3 + str(b7*b5) + str(b5+b11+b3)
    mbbd = mbbd + ttbb2+str(b1+b2+20+b4+10+b7) + str(b5*b3+b7*b1)+str(b2*b3*b6*b7+b9)
    return mbbd
def get_two_position_from_int(length):
    hex_decimal = hex(length)
    hex_decimal_new = hex_decimal[2:]
    while  len(hex_decimal_new) <4:
        hex_decimal_new = "0" + hex_decimal_new
    first_position = hex_decimal_new[2:]
    second_positoon = hex_decimal_new[0:2]
    return first_position,second_positoon
def find_kuangdian_haidao(x1,x2,y1,y2,account_info):
    timeString = int(time.time())
    jsonData = """{"client_ip":"211.83.111.42","bh":1,"cmd":"map.get","rnum":9,"ts":1705565851,"deviceid":"AND_","kuangchan":"78906423946236645589G054zku83924233","pname":"","uid":507000689,"rplatid":"20417503450","bplat":"9001001","zoneid":"507","system":"android","channelid":"0_30389","appid":9001001,"platid":"3KW_20417503450","access_token":"OTEwYTdjODg3NDM0MGVlMzM2ZDJmMWUyZjJlMWIzYTc1N2VhMDYxYw==","version":35,"logints":1705565834,"lang":"cn","params":{"goldMine":1,"x2":387,"y2":259,"y1":240,"x1":376}} """
    dataobj = json.loads(jsonData)
    zoneid = 507
    kuangchan = getKuangchan(timeString, account_info["uid"], zoneid)
    dataobj["ts"] = str(timeString)
    dataobj["kuangchan"] = kuangchan
    dataobj["uid"] = account_info["uid"]
    dataobj["logints"] = account_info["logints"]
    dataobj["access_token"] = account_info["access_token"]
    dataobj["params"] = {"goldMine":1,"x2":x2,"y2":y2,"y1":y1,"x1":x1}
    # 将修改后的 Python 字典转换回 JSON 字符串
    jsonData = json.dumps(dataobj)

    bData = jsonData.encode('utf8')
    compress_data = zlib.compress(bData)



    ori_length = len(bData)
    new_length = len(compress_data) + 23
    ori_1,ori_2 = get_two_position_from_int(ori_length)
    new_1,new_2 = get_two_position_from_int(new_length)

    msgid = "2A" + new_1+new_2 +"0100" + ori_1+ ori_2
    total_zifuchuan = msgid+compress_data.hex()

    import socket
    hex  = total_zifuchuan + "00000000000000000000000000000000"
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = ('bigship-3k-web14.raygame1.com', 15007)
    try:
        client_socket.connect(server_address)
        client_socket.sendall(bytes.fromhex(hex))

        recvData = client_socket.recv(10240)
        zifuchuan = bytes.fromhex(recvData.hex()[14:])
        data = zlib.decompress(zifuchuan)
        return data
    except Exception as e:
        print(e)

    client_socket.close()

def scan_main():
    block_list = get_block_list()
    number = 1
    person_list = []
    with open("map.txt", "a", encoding="utf-8") as file:
        for block in block_list:
                print("now block is %s" % number)
                number += 1
                try:
                    if number % 2 == 0:
                        kuangchanshuju_ori = find_kuangdian_haidao(block[0],block[1],block[2],block[3],account_1)
                    if number % 2 == 1:
                        kuangchanshuju_ori = find_kuangdian_haidao(block[0],block[1],block[2],block[3],account_2)

                    print("block:%s success" % str(block))
                    kuangchanshuju = kuangchanshuju_ori.decode("utf-8")
                    json_object = json.loads(kuangchanshuju[:-1])
                    object_list = json_object["data"]["map"]
                    for kuangdian in object_list:
                        if int(kuangdian[3]) in [1,2,3,4,5]:
                            file.write(str("%s_%s_%s_%s_%s"  % (kuangdian[0],kuangdian[1],kuangdian[2],kuangdian[3],kuangdian[4])))
                            file.write("\n")
                            print(kuangdian)
                        if int(kuangdian[3]) == 6:
                            with open("person.txt", "a", encoding='utf-8') as file_person:
                                    file_person.write(str("%s_%s_%s_%s_%s"  % (kuangdian[0],kuangdian[1],kuangdian[2],kuangdian[4],kuangdian[7])))
                                    file_person.write("\n")

                except Exception as e:
                    print("s" * 100)
                    print(e)
                    print(kuangchanshuju)
                    print(block)
                    print(kuangchanshuju_ori)
                    print("e" * 100)
                    exit(0)
                    continue
                time.sleep(0.75)

start_time = time.time()
scan_main()
end_time = time.time()
print(end_time-start_time)






