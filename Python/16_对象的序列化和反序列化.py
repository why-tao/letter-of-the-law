"""
    JSON 是 JavaScript Object Notation 的缩写。它结构紧凑而且是纯文本，任何操作系统和编程语言都能处理纯文本，这就是实现跨语言跨平台数据交换的前提条件。
    目前JSON基本上已经取代了XML（可扩展标记语言）作为异构系统间交换数据的真实标准。

    json 模块提供了字典与JSON双向转换的支持：json模块

        dump - 将Python对象处理成JSON格式序列化到文件中
        dumps- 将Python对象处理成JSON格式的字符串
        load - 将文件中的JSON数据反序列化成对象
        loads- 将字符串的内容反序列化成Python对象

        序列化(serialization)：是指将数据结构或对象状态转换为可以存储或传输的形式，这样在需要的时候能够恢复到原先的状态，而且通过序列化的数据重新获取字节时，可以利用这些字节来产生原始对象的副本（拷贝）。
        反序列化(deserialization)：从一系列字节中提取数据结构的操作。

"""

# import json
# from pathlib import Path

# my_dict = {
#     'name': "骆昊",
#     'age': 40,
#     'friends': ["王大锤", "白元芳"],
#     'cars': [
#         {"brand": "BMW", "max_speed": 240},
#         {"brand": "Benz", "max_speed": 280},
#         {"brand": "Audi", "max_speed": 280}
#     ],
# }

# file_path = Path('./Python/Other/data.json')    # 文件相对路径要以Terminal中的路径为基准进行，如此时Terminal中进入的路径为M:\Users\wwx1276593\GitCode\Enhance> 
# with open(file_path, 'w') as f:
#     json.dump(my_dict, f)

# with open(file_path, 'r') as f1:
#     my_dict1 = json.load(f1)
#     print(type(my_dict1))
#     print(my_dict1)



"""
    pip 包管理工具

    json 模块在数据序列化和反序列化时性能并不是非常理想，为了解决这个问题，可以使用第三方库 ujson 来替换 json。

    pip install ujson
"""

import ujson
from pathlib import Path

my_dict = {
    'name': "骆昊",
    'age': 40,
    'friends': ["王大锤", "白元芳"],
    'cars': [
        {"brand": "BMW", "max_speed": 240},
        {"brand": "Benz", "max_speed": 280},
        {"brand": "Audi", "max_speed": 280}
    ],
}

file_path = Path('./Python/Other/data.json')    # 文件相对路径要以Terminal中的路径为基准进行，如此时Terminal中进入的路径为M:\Users\wwx1276593\GitCode\Enhance> 
with open(file_path, 'w') as f:
    ujson.dump(my_dict, f)

with open(file_path, 'r') as f1:
    my_dict1 = ujson.load(f1)
    # print(type(my_dict1))
    # print(my_dict1)


"""
    使用网络API获取数据

    绝大多数网络数据服务（或称之为网络API）都是基于HTTP或HTTPS提供JSON格式的数据，
    我们可以通过Python程序发送HTTP请求给指定的URL（统一资源定位符），这个URL就是所谓的网络API，
    如果请求成功，它会返回HTTP响应，而HTTP响应的消息体中就有我们需要的JSON格式的数据。《HTTP协议入门》https://www.ruanyifeng.com/blog/2016/08/http.html
"""

import requests




params = {
    'key': '5eeaae1879638973dd88d3cd2b954207'       # 天聚数行网站：https://www.tianapi.com/console/
}

resp = requests.get('https://apis.tianapi.com/guonei/index', params=params, verify=False)
if resp.status_code == 200:
    data_model = resp.json()
    # print(data_model)
    for news in data_model['result']['newslist']:
        print(news['title'])
        print(news['url'])
        print('-' * 60)
