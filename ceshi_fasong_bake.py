import zlib
import math
import time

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
    print(math.floor(math.floor(int(timeStamp[8:])) % 20) +1)
    print(ttbb)
    mbbd = str(b4*b1*b8+b3*b5) + ttbb + str(b4*b5+b8)+str(b2*b3*b8)
    ttbb2 = tb2[math.floor(math.floor(int(timeStamp[8:])) % 30)]
    ttbb3 = tb2[math.floor(math.floor(int(timeStamp[7:])) % 30)]
    mbbd = mbbd + str(b3*b4+b11*b1) + ttbb3 + str(b7*b5) + str(b5+b11+b3)
    mbbd = mbbd + ttbb2+str(b1+b2+20+b4+10+b7) + str(b5&b3+b7*b1)+str(b2*b3*b6*b7+b9)
    return mbbd
def get_two_position_from_int(length):
    hex_decimal = hex(length)
    hex_decimal_new = hex_decimal[2:]
    while  len(hex_decimal_new) <4:
        hex_decimal_new = "0" + hex_decimal_new
    first_position = hex_decimal_new[2:]
    second_positoon = hex_decimal_new[0:2]
    return first_position,second_positoon
timeString = int(time.time())
# timeString = 1689853679
zoneid = 501
uid = 501000309
kuangchan = getKuangchan(timeString,uid,zoneid)
ori_zifuchuan = b'{"client_ip":"117.176.187.139","bh":1,"cmd":"map.get","rnum":32,"ts":' + str(timeString).encode("utf-8") +b',"deviceid":"AND_","kuangchan":"'+kuangchan.encode("utf-8") +b'","pname":"","uid":501000309,"rplatid":"20383076460","bplat":"9001001","zoneid":"501","system":"android","channelid":"0_28737","appid":9001001,"platid":"3KW_20383076460","access_token":"MWYyYzQ5YWUwZGI2Nzg5M2MyYmJkZmExYjY2ZTViZDhiNTJlOTcxMg==","version":35,"logints":1689852564,"lang":"cn","params":{"goldMine":1,"x2":6,"y2":9,"y1":-0,"x1":1}}\x00'

compress_data = zlib.compress(ori_zifuchuan)
ori_length = len(ori_zifuchuan)
new_length = len(compress_data) + 23
ori_1,ori_2 = get_two_position_from_int(ori_length)
new_1,new_2 = get_two_position_from_int(new_length)
print(ori_1,ori_2)
print(new_1,new_2)
msgid = "2A" + new_1+new_2 +"0100" + ori_1+ ori_2
print(msgid)
total_zifuchuan = msgid+compress_data.hex()
print(total_zifuchuan)

import socket
hex  = total_zifuchuan + "F3F3EE0B70F18B710000000000000000"
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('bigship-3k-web11.raygame1.com', 15006)
try:
    client_socket.connect(server_address)
    print("ok1")
    client_socket.sendall(bytes.fromhex(hex))
    print("ok2")

    recvData = client_socket.recv(10240)
    # 打印接收到的数据
    # print(recvData)
    # print('the receive message is:%s' % recvData.hex())
    zifuchuan = bytes.fromhex(recvData.hex()[14:])
    data = zlib.decompress(zifuchuan)
    print(data)
except Exception as e:
    print("aaa")
    print(e)

client_socket.close()

exit(0)



def get_two_position_from_int(length):
    hex_decimal = hex(length)
    hex_decimal_new = hex_decimal[2:]
    while  len(hex_decimal_new) <4:
        hex_decimal_new = "0" + hex_decimal_new
    first_position = hex_decimal_new[2:]
    second_positoon = hex_decimal_new[0:2]
    return first_position,second_positoon
print(get_two_position_from_int(new_length))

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
    print(math.floor(math.floor(int(timeStamp[8:])) % 20) +1)
    print(ttbb)
    mbbd = str(b4*b1*b8+b3*b5) + ttbb + str(b4*b5+b8)+str(b2*b3*b8)
    ttbb2 = tb2[math.floor(math.floor(int(timeStamp[8:])) % 30)]
    ttbb3 = tb2[math.floor(math.floor(int(timeStamp[7:])) % 30)]
    mbbd = mbbd + str(b3*b4+b11*b1) + ttbb3 + str(b7*b5) + str(b5+b11+b3)
    mbbd = mbbd + ttbb2+str(b1+b2+20+b4+10+b7) + str(b5&b3+b7*b1)+str(b2*b3*b6*b7+b9)
    return mbbd

print(getKuangchan("1689837877","501000319","501"))
print(str(int(time.time())))