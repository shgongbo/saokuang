x_list = [0, 12, 13, 25, 26, 38, 39, 51, 52, 64, 65, 77, 78, 90, 91, 103, 104, 116, 117, 129, 130, 142, 143, 155, 156, 168, 169, 181, 182, 194, 195, 207, 208, 220, 221, 233, 234, 246, 247, 259, 260, 272, 273, 285, 286, 298, 299, 311, 312, 324, 325, 337, 338, 350, 351, 363, 364, 376, 377, 389, 390, 402, 403, 415, 416, 428, 429, 441, 442, 454, 455, 467, 468, 480, 481, 493, 494, 506, 507, 519, 520, 532, 533, 545, 546, 558, 559, 571, 572, 584, 585, 597, 598, 600]
y_list = [0, 20, 21, 41, 42, 62, 63, 83, 84, 104, 105, 125, 126, 146, 147, 167, 168, 188, 189, 209, 210, 230, 231, 251, 252, 272, 273, 293, 294, 314, 315, 335, 336, 356, 357, 377, 378, 398, 399, 419, 420, 440, 441, 461, 462, 482, 483, 503, 504, 524, 525, 545, 546, 566, 567, 587, 588, 600]
# x_list = [65, 77, 78, 90, 91, 103, 104, 116, 117, 129, 130, 142, 143, 155, 156, 168, 169, 181, 182, 194, 195, 207, 208, 220, 221, 233, 234, 246, 247, 259, 260, 272, 273, 285, 286, 298, 299, 311, 312, 324, 325, 337, 338, 350, 351, 363, 364, 376, 377, 389, 390, 402, 403, 415, 416, 428, 429, 441, 442, 454, 455, 467, 468, 480, 481, 493, 494, 506, 507, 519, 520, 532, 533, 545, 546, 558, 559, 571, 572, 584, 585, 597, 598, 600]

def get_block_list():
    #block like this (x0,x1,y0,y1,(x0+x1)/2,(y0+y1)/2)
    x_index = 0;
    block_list = []
    while x_index < len(x_list):
        y_index = 0;
        while y_index < len(y_list):
            block_list.append((x_list[x_index],x_list[x_index+1],y_list[y_index],y_list[y_index+1],(x_list[x_index]+x_list[x_index+1])/2,(y_list[y_index]+y_list[y_index+1])/2))
            y_index +=2
        x_index += 2
    return block_list

kuang_xitu = {
    "2":40,
    "4":136,
    "6":252,
    "8":408,
    "10":608,
    "12":850,
    "14":1150,
    "16":1510,
    "18":1930,
    "20":2420,
    "22":2980,
    "24":3610,
    "26":4330,
    "28":5130,
    "30":6020,
    "32":7020,
    "34":8100,
    "36":9300,
    "38":10600,
    "40":12000,
    "42":13600,
    "44":15200,
    "46":17000,
    "48":19000,
    "50":21000
}
#使用3个账号扫，速度会快3倍
"""
u28j41x10h79p44
l69j77g34y40e21
b85x62x75d54q94
"""
account_1 = {
    "account":"cjjd_pt_001",
    "uid":481000123,
    "access_token":"OWRhZGYyYjE3MWMzN2JiYWVjYmNlNDllYTIxNjVhYzVlMzU3YmI5NQ==",
    "logints":1722227977
}
account_2 = {
    "account":"cjjd_pt_002",
    "uid":481000140,
    "access_token":"NjMxNzY3MTM5MWNiMWU5Yzc2MjdjOGM4MDlmN2MzZTAzZmJmZWJkOA==",
    "logints":1722228308
}
account_3 = {
    "account":"cjjd_pt_003",
    "uid":481000156,
    "access_token":"NDJlNTA2YzA0ZTUxMjIyMWE1ZTU4Mjg2MmEyODAyNzE1N2NiYjNlNQ==",
    "logints":1722228563
}
account_4 = {
    "account":"cjjd_pt_004",
    "uid":481000170,
    "access_token":"OTMyYjljZWE0NjQxZGQ0ZWQzOTE1MDAyNzY3ZGI2NmM4MmQ3NjMyNw==",
    "logints":1722228841
}
account_5 = {
    "account":"cjjd_pt_005",
    "uid":481000197,
    "access_token":"ZDUwNGU0NmVjODMwZmRmZTI1MzNmMzc5ZTNmNmJkOGU1MTAyMzhiZQ==",
    "logints":1722229195
}
account_6 = {
    "account":"cjjd_pt_006",
    "uid":481000219,
    "access_token":"NDVmYTc2MDU2MjRmZjc2MjQ0NTY4ZWU0ZWUxMGIyNDc1ZDk3YWQyZQ==",
    "logints":1722229465
}

