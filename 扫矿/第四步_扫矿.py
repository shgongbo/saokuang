import json
import zlib
import math
import time

import struct
import socket
import redis
#必须要先一个个试一试，不然会被封号
#数据必须是：{"client_ip":"117.176.186.14","bh":1,"cmd":"map.scout","rnum":12,"zoneid":"481","rplatid":"17695912274","ts":1722423068,"access_token":"MjM5YzBkNGQwNTVlM2FjNTkxMWFjYzE5MDkyNmIzOWI1OWNlNGIwYg==","pname":"","bplat":"9003001","kuangchan":"462285s6V46323697646j7m5019j7m53984016","system":"android","channelid":"274_36767","uid":481000256,"version":51,"appid":9003095,"platid":"3KW_17695912274","logints":1722423010,"lang":"cn","params":{"target":{"y":289,"x":220}}}，不然会被封号，最后必须要有target

class ByteArrayBinaryWriter:
    def __init__(self, initial_size=1024):
        self.buffer = bytearray(initial_size)
        self.position = 0
        self.initial_size = initial_size
    def ensure_capacity(self, needed):
        current_size = len(self.buffer)
        if self.position + needed > current_size:
            new_size = max(current_size * 2, self.position + needed)
            self.buffer.extend(bytearray(new_size - current_size))

    def write_int(self, value):
        self.ensure_capacity(4)
        packed_data = struct.pack('<i', value)
        self.buffer[self.position:self.position + 4] = packed_data
        self.position += 4

    def write_short(self, value):
        self.ensure_capacity(2)
        packed_data = struct.pack('<h', value)
        self.buffer[self.position:self.position + 2] = packed_data
        self.position += 2

    def write_float(self, value):
        self.ensure_capacity(4)
        packed_data = struct.pack('<f', value)
        self.buffer[self.position:self.position + 4] = packed_data
        self.position += 4

    def write_bool(self, value):
        self.ensure_capacity(1)
        packed_data = struct.pack('<?', value)
        self.buffer[self.position:self.position + 1] = packed_data
        self.position += 1

    def write_byte(self, value):
        self.ensure_capacity(1)
        self.buffer[self.position] = value
        self.position += 1

    def write_string(self, value):
        encoded_str = value.encode('utf-8')
        str_len = len(encoded_str)
        self.write_int(str_len)
        self.ensure_capacity(str_len)
        self.buffer[self.position:self.position + str_len] = encoded_str
        self.position += str_len

    def write_bytes(self, data):
        data_len = len(data)
        self.ensure_capacity(data_len)
        self.buffer[self.position:self.position + data_len] = data
        self.position += data_len
    def get_bytes(self):
        # return bytes(self.buffer[:self.position])
        return bytes(self.buffer[:self.initial_size])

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


if __name__ == '__main__':
    #使用方法：经过测试，发现，大约扫30个矿左右，就会有验证码，此时程序会自动关闭，需要在模拟器中手动点击一个矿点侦察，就可以解决问题。所以使用时候，要开着模拟器
    r = redis.Redis(host="localhost", port=6379)
    number = 0
    while True:
        kuangdian = r.rpop("points")
        if not kuangdian:
            break
        kuangdian_info  = kuangdian.decode("utf-8").split("_")
        kuangdian_x = kuangdian_info[0]
        kuangdian_y = kuangdian_info[1]
        with open("searched_points.txt","a+") as file:
            file.write("%s_%s" % (kuangdian_x,kuangdian_y))
            file.write("\n")
        juli = kuangdian_info[4]
        print("number is %s" % number)
        number += 1
        # 第一个tcp请求
        timeString = int(time.time())
        zoneid = 481

        import re

        zifuchuan = '2A61010100CF01789C5550D16A833014DDB7E4594A62A289421F06BA32861646A1F449B234585B1345E3565BFAEFBB11066B2024B9E7E6DC73CE1DA9B6D1D6554D8F5244085F111EAF8880CD5080BE4E28250152E608A891FD6A54DDE40018EC64504A9300DD3AAB1B0F33413CD0B7D22D6F204A222170C83D931B818987A1A09C321A20A9941EC7CA75176DA1B93CE7B77273888AECF253EEDFDA43F87E3DEC142B4C3E6FB3D76BB9CFE762F779DE66F9AD30D0B72B4D59AFD7C0DC5B69345078B97E385C138C29C65ECE6592B65627E9677026188B286721A138E198449265F10613BC9C0C6386490C9FC679741AEC21698F4307662001A0B0BA5D8C81A18AC63CE6509F7C059C635802D2F8D6C3D874302D82D864DF7B78519344A0F42F1AFAB1AF9EE369BBBAB1FF320AA3188AA01DBA95F52EE5200DE077E4E4506BE76F334A433FF40A27168FC7E3E51714F5817D36418079CD0C81C0D74C26A0ECF178FA'
        one = zifuchuan[14:]
        two = bytes.fromhex(one)
        shuju1 = zlib.decompress(two)
        shuju1 = shuju1.decode("utf-8")[:-1]
        uid_pattern = re.compile('uid":([\\d]*),')

        uid = int(uid_pattern.findall(shuju1)[0])


        kuangchan = getKuangchan(timeString, uid, zoneid)
        # 解析 JSON 字符串为 Python 字典
        jsonData = shuju1
        dataobj = json.loads(jsonData)
        dataobj["ts"] = str(timeString)
        dataobj["kuangchan"] = kuangchan
        dataobj["uid"] = uid
        dataobj["params"] = {"target": {"y": kuangdian_y, "x": kuangdian_x}}
        # 将修改后的 Python 字典转换回 JSON 字符串
        jsonData = json.dumps(dataobj)
        # exit(0)
        # print(jsonData)

        bData = jsonData.encode('utf8')
        compress_data = zlib.compress(bData)
        compress_data_len = len(compress_data)
        allLen = compress_data_len + 23
        dataLen = len(bData)
        writer = ByteArrayBinaryWriter(allLen)  # 整个长度,创建字节流
        writer.write_byte(0x2a)  # 写入固定头
        writer.write_short(allLen)  # 写入整个数据长度
        writer.write_short(1)  # 写入固定头
        writer.write_short(dataLen)  # 写入未压缩前长度
        writer.write_bytes(compress_data)  # 写入压缩数据
        hexBin = writer.get_bytes()  # 得到组好的数据
        # print(hexBin)

        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # server_address = ('bigship-3k-web11.raygame1.com', 15006)
        server_address = ('bigship-android-web08.raygame1.com', 15001)

        try:
            client_socket.connect(server_address)
            client_socket.sendall(hexBin)

            recvData = client_socket.recv(10240)
            zifuchuan = bytes.fromhex(recvData.hex()[14:])

            data = zlib.decompress(zifuchuan)
            if "captchaTs" in str(data):
                r.lpush("points",kuangdian)
                exit(0)
            decode_data = data.decode("utf-8")[:-1]
            if "defenserName" in decode_data:
                print("1" *100)
                print("%s %s %s %s" % (kuangdian_x,kuangdian_y,juli,decode_data))
                print("2" * 100)
                import winsound
                winsound.Beep(500,1000)
            else:
                print("%s %s %s %s" % (kuangdian_x,kuangdian_y,juli,str(decode_data)[:200]))
            # return_data_json = json.loads(decode_data)

           # print(return_data_json["data"]["mail"]["report"][0]["content"]["info"])
        except Exception as e:
            print("aaa")
            print(e)

        client_socket.close()
        time.sleep(0.1)
        # exit(0)




