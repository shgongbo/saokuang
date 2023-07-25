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
# timeString = 1689874848
zoneid = 501
uid = 501000368
kuangchan = getKuangchan(timeString,uid,zoneid)
print(kuangchan)

ori_zifuchuan = b'{"client_ip":"117.176.187.139","bh":1,"cmd":"map.get","rnum":38,"ts":' + str(timeString).encode("utf-8") +b',"deviceid":"AND_","kuangchan":"'+kuangchan.encode("utf-8") +b'","pname":"","uid":501000359,"rplatid":"20383099800","bplat":"9001001","zoneid":"501","system":"android","channelid":"0_28737","appid":9001001,"platid":"3KW_20383099800","access_token":"OWZlZWVhYTg1Y2JmMTA4MThhNjNmNGIyNjlkZDE5ZjE0ZTUyZjQ1Zg==","version":35,"logints":1689874047,"lang":"cn","params":{"goldMine":1,"x2":36,"y2":580,"y1":560,"x1":24}}\x00'
print(ori_zifuchuan)
compress_data = zlib.compress(ori_zifuchuan)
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
# hex = "2A77010100F401789C55515D6B833014DD6FC9B394C4A849843E145AC636EA18B895E645320D7ED444515BE64AFFFB6EDC06DB536ECE3D39E7DC9B2BCADB5ADB29AB7B142342D88AB06845389C54200FBD5728261ECA4D016DA3FA55A92780077B3628A6DC43D30884880BCE021EC0BDD0973AD7B5A36F926D06DCD359D932AF9475062210341CA3372A302358101251DA30136222848AC280F280700AAF7AAB8C8617509E9D1A3030C6341460DEB76A5A1C7C4C39C542708C5D5687032AB0E312403E3BFB1D255CAEE33C4E1A7223658BA183060C06B9AC6E1712CE7CCE280354F5BD437E8420CCAF217D3A64FF4D559EEB71CCA6EEA4DD80CF07D9CAC35B754C4B72F41FCD3EDD04FBB4AA922631C9FDC39C34ED496E77A16C7658A6AFB36C5E882CD76B50BAE861AC3B10A1A187DAAEACED9FDDE28001088B048FDCBAFDA84119E85F51D9B5C5BEB67AF9A80F1FC5BE0F023314B06028881B043AC475F0ED76F70560C28A4EBA348A70000000000000000000000000"
hex = "2A45010100A801789C5550C16EC2300CDDB7F81C21A7A1B445E2B0C3344D53AB21755470A9B21241A049AB264C50C4BFCF61D3B49D62BFF7EC3CBF2B34AD56D6D7BA8739709E4C78329BF0945E9101838F3DCC3983C66C893652B793563B4FC4604F06E662CA60ECACD2818E9113E11D4DCCD22CC3288E5306B2699473B5EF8ECA92A8A856665DBD47C5581CF272658A717558974B2CCA97695EAEC5E6B03FE6D4E7CF4FE74DB51479B51C378F8B056DEEAD348A5684B295FEFEA778ADEA08452A3826116230F6CBFDC7DDC579459641DAEDD09180AEDA4B6B557B17631DA58948083D859E6E414431CB187CAAC1E98EBC8B98F208DB499E6110847B65DF87811F8041DBEDB4FD13C2344602A5DDD154638377394843FC15B47B933B750FD85F7A2A2206467FA74943469EBFCBDBEDE10B514D78A5DF88D3636D9CCFAE246112E72E184574"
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



