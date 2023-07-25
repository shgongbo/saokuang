import zlib

data1 =b'{"client_ip":"117.176.187.139","bh":1,"cmd":"map.get","rnum":20,"ts":1689866251,"deviceid":"AND_","kuangchan":"3897642389707589G074zku83204183","pname":"","uid":501000309,"rplatid":"20383076460","bplat":"9001001","zoneid":"501","system":"android","channelid":"0_28737","appid":9001001,"platid":"3KW_20383076460","access_token":"MWYyYzQ5YWUwZGI2Nzg5M2MyYmJkZmExYjY2ZTViZDhiNTJlOTcxMg==","version":35,"logints":1689865881,"lang":"cn","params":{"goldMine":1,"x2":6,"y2":9,"y1":-0,"x1":1}}\x00'

compress_data = zlib.compress(data1)
print(compress_data)
print(compress_data.hex())

# data2 = b'{"client_ip":"117.176.187.110","bh":1,"cmd":"map.get","rnum":10,"ts":1688568404,"deviceid":"AND_","kuangchan":"38908y5g43900108920348J77213g5a545104231","pname":"","uid":500000882,"rplatid":"20378613330","bplat":"9001001","zoneid":"500","system":"android","channelid":"0_28737","appid":9001001,"platid":"3KW_20378613330","access_token":"OGJmMWE2Yzg0OGUwMWZmOThjZGJkOGVjNjA3YWNhNDYyZDAxYTM2Yg==","version":35,"logints":1688568389,"lang":"cn","params":{"goldMine":1,"x2":6,"y2":9,"y1":-0,"x1":1}} '
# compress_data = zlib.compress(data2)
# print(compress_data)
# print(compress_data.hex())
