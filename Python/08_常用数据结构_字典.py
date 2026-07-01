"""
    字典的创建
        d = {'name': 'Alice', 'age': 30}
        
        # 使用dict()函数创建字典
        d = dict(name='Alice', age=30)

        # 通过Python内置函数zip()将两个列表组合成一个字典
        d = dict(zip('ABCDE','12345'))
        d = dict(zip('ABCDE', range(1, 10)))
        
        # 用字典生成式语法创建字典
        d = {x: x ** 3 for x in range(1, 6)}

        注意：创建空字典时，必须使用dict()函数，不能使用{}，因为{}表示空集合。

    len(): 返回字典中键值对的数量。

    字典的运算
        字典中的键必须是不可变类型（如字符串、数字、元组），而值可以是任意类型。
        字典的键是唯一的，如果重复，后面的值会覆盖前面的值。
        字典的值可以是任意类型，包括另一个字典。

    dict.get("key", default=None)
        通过 key 来获取对应的值，如果不存在该 key，则默认返回None
    dict.keys()
        返回字典中所有的键
    dict.values()
        返回字典中所有的值
    dict.items()
        返回字典中所有的键值对
    
    dict1.update(dict2)     Python 3.9+中可以使用：dict1 |= dict2
        将dict2中的键值对更新到dict1中，如果有重复的键，则会覆盖dict1中的值。

    dict.pop(key)
        删除指定键及其对应的值，并返回被删除的值。如果键不存在，则引发KeyError。

    dict.popitem()
        随机删除一个键值对，并返回该键值对组成的二元组。如果字典为空，则引发KeyError。

    dict.clear()
        清空字典

    del dict[key]
        删除指定键及其对应的值。如果键不存在，则引发KeyError。
"""
person = {'name': '王大锤', 'age': 55, 'height': 168, 'weight': 60, 'addr': '成都市武侯区科华北路62号1栋101'}

# 索引运算
# person['age'] = 25
# person['height'] = 178
# person['tel'] = '13122334455'
# person['signature'] = '你的男朋友是一个盖世垃圾，他会踏着五彩祥云去迎娶你的闺蜜'
# print(person)

# print(person['tel'])
# print(person.get('signature'))
# print(person.get('email', '没有找到email'))  # 如果键不存在，返回默认值
# print(person.get("address"))


# for key, value in person.items():
#     print(f'{key}:\t{value}')

person1 = {'age': 24, 'height': 178, 'weight': 60, 'addr': '成都市武侯区科华北路62号1栋101', 'signature': '你的男朋友是一个盖世垃圾，他会踏着五彩祥云去迎娶你的闺蜜'}

# person.update(person1)  # 更新字典
# person |= person1       # 更新字典,Python 3.9+
# print(person)

# print(person1.pop('signature'))  # 删除指定键值对，并返回该键值对的值
# print(person1)

# print(person.popitem())  # 随机删除一个键值对，并返回该键值对组成的二元组
# print(person)

# person.clear()  # 清空字典
# print(person)

# print(person.popitem())  # 随机删除一个键值对，并返回该键值对组成的二元组，字典为空，则引发KeyError
# print(person)

# del person['addr']  # 删除指定键值对
# print(person)

# sentence = input("请输入一段话：")
# Man is distinguished, not only by his reason, but by this singular passion from other animals, which is a lust of the mind, that by a perseverance of delight in the continued and indefatigable generation of knowledge, exceeds the short vehemence of any carnal pleasure.
# counter = {}
# for char in sentence:
#     if "A" <= char <= "Z" or "a" <= char <= "z":
#         counter[char] = counter.get(char, 0) + 1
# sorted_keys = sorted(counter, key=counter.get, reverse=True)
# for key in sorted_keys:
#     print(f'{key} 出现了 {counter[key]} 次')

stocks = {
    'AAPL': 191.88,
    'GOOG': 1186.96,
    'IBM': 149.24,
    'ORCL': 48.44,
    'ACN': 166.89,
    'FB': 208.09,
    'SYMC': 21.29
}
stocks2 = {key: value for key, value in stocks.items() if value > 100}
print(stocks2)