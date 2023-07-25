import zlib
import math
import time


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
# timeString = 1689897585
zoneid = 501
uid = 501000359


ori_zifuchuan = b'{"client_ip":"117.176.187.139","bh":1,"cmd":"mail.list","rnum":13,"zoneid":"501","ts":' + str(timeString).encode("utf-8") +b',"access_token":"YmM0MzY1ZTAyMzg3ZGE0ZTU5NmQwNjZlOTlhZjgyOWM2MmFmMzIxZg==","pname":"","platid":"3KW_20383099800","rplatid":"20383099800","system":"android","channelid":"0_28737","uid":501000359,"version":35,"bplat":"9001001","appid":9001001,"logints":1689897555,"lang":"cn","params":{"type":2,"mineid":10977,"maxeid":10977}}\x00'

print(ori_zifuchuan)
compress_data = zlib.compress(ori_zifuchuan)
ori_length = len(ori_zifuchuan)
new_length = len(compress_data) + 23
ori_1,ori_2 = get_two_position_from_int(ori_length)
new_1,new_2 = get_two_position_from_int(new_length)

msgid = "2A" + new_1+new_2 +"0100" + ori_1+ ori_2
total_zifuchuan = msgid+compress_data.hex()

import socket
hex  = total_zifuchuan + "9DB6885F88D75D697CC846B28813FCDF"
print(hex)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('bigship-3k-web11.raygame1.com', 15006)
# hex = "2A77010100F401789C55515D6B833014DD6FC9B394C4A849843E145AC636EA18B895E645320D7ED444515BE64AFFFB6EDC06DB536ECE3D39E7DC9B2BCADB5ADB29AB7B142342D88AB06845389C54200FBD5728261ECA4D016DA3FA55A92780077B3628A6DC43D30884880BCE021EC0BDD0973AD7B5A36F926D06DCD359D932AF9475062210341CA3372A302358101251DA30136222848AC280F280700AAF7AAB8C8617509E9D1A3030C6341460DEB76A5A1C7C4C39C542708C5D5687032AB0E312403E3BFB1D255CAEE33C4E1A7223658BA183060C06B9AC6E1712CE7CCE280354F5BD437E8420CCAF217D3A64FF4D559EEB71CCA6EEA4DD80CF07D9CAC35B754C4B72F41FCD3EDD04FBB4AA922631C9FDC39C34ED496E77A16C7658A6AFB36C5E882CD76B50BAE861AC3B10A1A187DAAEACED9FDDE28001088B048FDCBAFDA84119E85F51D9B5C5BEB67AF9A80F1FC5BE0F023314B06028881B043AC475F0ED76F70560C28A4EBA348A70000000000000000000000000"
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



