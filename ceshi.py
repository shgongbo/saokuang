import zlib

import socket
hex  = '2A6E010100EE01789C55515D6B833014DD6FC9B31493188D853E14CA0A1B5ADA97315F24D36063354AB5EDDAD2FFBE13B7C1160247CFFD38E7DEDC49D1186DC7DCF4644E288D66340A675402A94F3CF2B12773EA91A22D116E553FABF408FA684F2D02A147C6C1A19442465C728F94FA6C0A6D5CFA325DE5C83D9C94AD8ABDB2A0B88CA91F081EFB3EE521153E17893457469983405016B040A0A8B7AAD528C0E7C93513BE3B523268F78D1A2701E6F3488694733E59753C58D71B17CCADB3DF4E508DDFE13A8C1AB689B2E5B1430073C196D5CD94E4E70C33446055DF3BE6A711CCFC0AF2D7B7FCBFA82A0A3D0CF9D81DB49B2FBD656DBA7AA9B37A7B4DDF1291DE764D562FF966B5159BF5CEBCDF0E97843DEFB335E2757948EAE565B35D2CD0E9AC8F83E9D0840B8F345D65ECDFD586B0D1608FD028ACDB8F3AAA16F13BA9BAA64C8CD5D33B7D3232C7A35C01710CA46E0AD040FA783C7D015BB9899289DCEF6E7465725C2F2C716E6D643030'
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('bigship-3k-web11.raygame1.com', 15006)
print(hex)
try:
    client_socket.connect(server_address)
    client_socket.sendall(bytes.fromhex(hex))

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


import zlib
ori = hex
ori_start = ori[:14]
new_string = ori[14:]
two = bytes.fromhex(new_string)
decompressed_string = zlib.decompress(two)
print(decompressed_string)
compressed_string = zlib.compress(decompressed_string)
print("1" * 100)
print(compressed_string.hex())
end_string = ori[14+len(compressed_string.hex()):]
#bh
# new_decompress_string = decompressed_string[:36] +b'2'+ decompressed_string[37:]
#kuangchan
# new_decompress_string = decompressed_string[:112] +b'0g5h63900009af91069af94104175'+ decompressed_string[141:]

place = decompressed_string.find(b'token":"')
new_decompress_string = decompressed_string[:place] + b'token":"MDUzMTUwNjMxMGY3MmI2YmUxNzk1ZTE5MjNmMmIyZGQ2MGRkODI5YQ==' + decompressed_string[place+64:]
# new_decompress_string = decompressed_string
print(new_decompress_string)

place = decompressed_string.find(b'y2":')
new_decompress_string = decompressed_string[:place] + b'y2:119' + decompressed_string[place+6:]
# new_decompress_string = decompressed_string
print(new_decompress_string)



new_compressed_string = zlib.compress(new_decompress_string).hex()

total_string = ori_start + new_compressed_string + end_string


hex  = total_string
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('bigship-3k-web11.raygame1.com', 15006)
try:
    client_socket.connect(server_address)
    client_socket.sendall(bytes.fromhex(hex))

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