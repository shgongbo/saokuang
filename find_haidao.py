import zlib
import math
import time
import json
import winsound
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
def find_kuangdian_haidao(x1,x2,y1,y2):
    timeString = int(time.time())
    zoneid = 501
    uid = 501000376
    kuangchan = getKuangchan(timeString,uid,zoneid)


    ori_zifuchuan = b'{"client_ip":"117.176.187.139","bh":1,"cmd":"map.get","rnum":1,"ts":' + str(timeString).encode("utf-8") +b',"deviceid":"AND_","kuangchan":"'+kuangchan.encode("utf-8") +b'","pname":"","uid":'+str(uid).encode("utf-8")+b',"rplatid":"20383093510","bplat":"9001001","zoneid":"501","system":"android","channelid":"0_28737","appid":9001001,"platid":"3KW_20383093510","access_token":"ZjhkYTc2MDljMGViZGFkOTU5NDY2OTkzODE5ZGI5YzYxY2EyOTg5Mw==","version":35,"logints":1689905570,"lang":"cn","params":{"goldMine":1,"x2":'+ str(x2).encode("utf-8")+b',"y2":'+ str(y2).encode("utf-8")+b',"y1":'+ str(y1).encode("utf-8")+b',"x1":'+ str(x1).encode("utf-8")+b'}}\x00'
    compress_data = zlib.compress(ori_zifuchuan)
    ori_length = len(ori_zifuchuan)
    new_length = len(compress_data) + 23
    ori_1,ori_2 = get_two_position_from_int(ori_length)
    new_1,new_2 = get_two_position_from_int(new_length)

    msgid = "2A" + new_1+new_2 +"0100" + ori_1+ ori_2
    total_zifuchuan = msgid+compress_data.hex()

    import socket
    hex  = total_zifuchuan + "00000000000000000000000000000000"
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = ('bigship-3k-web11.raygame1.com', 15006)
    # hex = "2A77010100F401789C55515D6B833014DD6FC9B394C4A849843E145AC636EA18B895E645320D7ED444515BE64AFFFB6EDC06DB536ECE3D39E7DC9B2BCADB5ADB29AB7B142342D88AB06845389C54200FBD5728261ECA4D016DA3FA55A92780077B3628A6DC43D30884880BCE021EC0BDD0973AD7B5A36F926D06DCD359D932AF9475062210341CA3372A302358101251DA30136222848AC280F280700AAF7AAB8C8617509E9D1A3030C6341460DEB76A5A1C7C4C39C542708C5D5687032AB0E312403E3BFB1D255CAEE33C4E1A7223658BA183060C06B9AC6E1712CE7CCE280354F5BD437E8420CCAF217D3A64FF4D559EEB71CCA6EEA4DD80CF07D9CAC35B754C4B72F41FCD3EDD04FBB4AA922631C9FDC39C34ED496E77A16C7658A6AFB36C5E882CD76B50BAE861AC3B10A1A187DAAEACED9FDDE28001088B048FDCBAFDA84119E85F51D9B5C5BEB67AF9A80F1FC5BE0F023314B06028881B043AC475F0ED76F70560C28A4EBA348A70000000000000000000000000"
    try:
        client_socket.connect(server_address)
        client_socket.sendall(bytes.fromhex(hex))

        recvData = client_socket.recv(10240)
        zifuchuan = bytes.fromhex(recvData.hex()[14:])
        data = zlib.decompress(zifuchuan)
        # print(data)
        return data
    except Exception as e:
        print("aaa")
        print(e)

    client_socket.close()
def generate_list(center_x,center_y,distance):
    block_list = []
    x_list = []
    y_list = []
    x_old = 0
    y_old = 0

    for x in range(12, 601, 12):
        x_list.append((x_old, x))
        x_old = x
    for y in range(20, 601, 20):
        y_list.append((y_old, y))
        y_old = y
    for x in x_list:
        for y in y_list:
            if math.pow(x[0]-center_x,2) + math.pow(y[0]-center_y,2) <= math.pow(distance,2):
                block_list.append((x[0],x[1],y[0],y[1],math.pow(x[0]-center_x,2) + math.pow(y[0]-center_y,2)))
    def real_distance(a):
        return a[4]
    block_list.sort(key=real_distance)
    return block_list
if __name__ == "__main__":
    x = 301
    y = 302
    distance = 200
    block_list = generate_list(x,y,distance)
    number = 1
    with open("map_%s.txt" % int(time.time()),"w+",encoding="utf-8") as file:
        for block in block_list:
                print("now block is %s" % number)
                number += 1
                try:
                    kuangchanshuju_ori = find_kuangdian_haidao(block[0],block[1],block[2],block[3])
                    kuangchanshuju = kuangchanshuju_ori.decode("utf-8")
                    json_object = json.loads(kuangchanshuju[:-1])
                    object_list = json_object["data"]["map"]
                    for kuangdian in object_list:

                        file.write(str(kuangdian))
                        file.write("\n")
                        # if str(kuangdian[3]) == "7" and int(kuangdian[4]) == 1:
                        if str(kuangdian[3]) == "7":
                            print("1" *100)
                            file.write("1" * 100)
                            file.write("\n")
                            print(kuangdian)
                            print("2" *100)
                            winsound.Beep(500, 1000)
                except Exception as e:
                    print("s" * 100)
                    print(e)
                    print(kuangchanshuju)
                    print(block)
                    print(kuangchanshuju_ori)
                    print("e" * 100)
                    exit(0)
                    continue
                time.sleep(1.5)






