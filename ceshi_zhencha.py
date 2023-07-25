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
timeString = int(time.time())
timeString = 1689904402
zoneid = 501
uid = 501000369
kuangchan = getKuangchan(timeString,uid,zoneid)
print(kuangchan)

ori_zifuchuan = b'{"client_ip":"117.176.187.139","bh":1,"cmd":"map.scout","rnum":79,"zoneid":"501","rplatid":"20383107200","ts":' + str(timeString).encode("utf-8") +b',"access_token":"NWVmYWU2NzNjMTVmNzVjYTQ0NTI4MTY3ZjhkMTQ0MGExZWQ3MWQzZA==","pname":"","bplat":"9001001","kuangchan":"'+kuangchan.encode("utf-8") +b'","system":"android","channelid":"0_28737","uid":501000369,"version":35,"appid":9001001,"platid":"3KW_20383107200","logints":1689902450,"lang":"cn","params":{"target":{"y":259,"x":233}}}\x00'
# ori_zifuchuan = b'{"client_ip":"117.176.187.139","bh":1,"cmd":"map.scout","rnum":79,"zoneid":"501","rplatid":"20383107200","ts":1689904402,"access_token":"NWVmYWU2NzNjMTVmNzVjYTQ0NTI4MTY3ZjhkMTQ0MGExZWQ3MWQzZA==","pname":"","bplat":"9001001","kuangchan":"7794g5h6389793528129af908643904183","system":"android","channelid":"0_28737","uid":501000369,"version":35,"appid":9001001,"platid":"3KW_20383107200","logints":1689902450,"lang":"cn","params":{"target":{"y":262,"x":245}}}\x00'

print(ori_zifuchuan)
compress_data = zlib.compress(ori_zifuchuan)
print(compress_data)
ori_length = len(ori_zifuchuan)
new_length = len(compress_data) + 23
ori_1,ori_2 = get_two_position_from_int(ori_length)
new_1,new_2 = get_two_position_from_int(new_length)

msgid = "2A" + new_1+new_2 +"0100" + ori_1+ ori_2
total_zifuchuan = msgid+compress_data.hex()

import socket
hex  = total_zifuchuan + "00000000000000000000000000000000"
print(hex)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('bigship-3k-web11.raygame1.com', 15006)
# hex = "2A5D010100C801789C5550DF6B833010DEDF92672917A3C6087DD8C3186328145CA57D912C4DAD56A3681CADA5FFFB2E6563EC2977F75DBE1F7723AAADB5B1653D908450CA5794472B1AE3CB04F1C8E78924D423AA3B20DCC96135A97EB6088C66EE481221B6F446D70E0E813A6068A57DF43EB09851E03E00CEED844C512C04B0908347A4527A9A4ADB9FB5C1E5ACD876BBE2C3CF96AC49F36D972DDB66976F20CBDF8234DFB17D733AA7D8A7AF2F977DB16169B159F6CFEB35320F46761A299C5D278EA500A0F0B0739EA5A9D4493A0DCE4550C52965B1E000E2D8E0DA514888028080C60CD7A7EB64350623D21CC61E636076FC6C74FB8804A51F73C6713ABB3E742AC022E1912F3D4E758F2A2CC46CC3E0E01F17E8F0F724ECBD28FF9FA5EDABDAFCDDC60F42BC4D8B9E715B19974E8EB243FC46AC1C2B6D5D752589CF91F7826FC8EFF7FBD337B8F07FF039E46A8B00B775A516C1D3175B78F47E"
try:
    client_socket.connect(server_address)
    client_socket.sendall(bytes.fromhex(hex))

    recvData = client_socket.recv(10240)
    zifuchuan = bytes.fromhex(recvData.hex()[14:])
    data = zlib.decompress(zifuchuan)
    print(data)
except Exception as e:
    print("aaa")
    print(e)

client_socket.close()



