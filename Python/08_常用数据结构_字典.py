"""
    字典是Python中一种常用的数据类型，用于表示一组键值对（key-value pair）。字典是可变的(mutable)，可以动态添加和删除键值对。

    字典的特点
        无序性：字典中的键值对没有固定的顺序。
        唯一性：字典中的键是唯一的，不会重复。
        可变性：字典中的值是可变的，可以通过键来修改对应的值。

        字典的键必须是hashable的，即不可变类型，例如数字（int、float、bool）、字符串、元组等。列表和字典是不可hashable的，不能作为字典的键。

    字典的创建
        使用大括号({})或dict()函数来创建字典，键值对之间用逗号分隔。
        例如：
            d = {'name': 'Alice', 'age': 30}
            d = dict(name='Alice', age=30)
        注意：创建空字典时，必须使用dict()函数，不能使用{}，因为{}表示空集合。

    字典的基本操作
        1. 添加或修改键值对
            使用赋值语句添加或修改键值对。
            d = {'name': 'Alice', 'age': 30}
            d['age'] = 31
            d['gender'] = 'female'
        2. 删除键值对
            使用del语句删除指定键值对。
            d = {'name': 'Alice', 'age': 30}
            del d['age']
        3. 清空字典
            使用clear()方法清空字典。
            d = {'name': 'Alice', 'age': 30}
            d.clear()
        4. 复制字典
            使用copy()方法复制字典。
            d = {'name': 'Alice', 'age': 30}
            d1 = d.copy()
        5. 字典运算
            字典支持运算，例如合并、比较等。
            d1 = {'name': 'Alice', 'age': 30}
            d2 = {'gender': 'female'}
            d1.update(d2)

    字典的常用方法
        1. 判断键是否在字典中
            使用in和not in运算符判断键是否在字典中。
            d = {'name': 'Alice', 'age': 30}
            print('name' in d)  # True
            print('gender' not in d)  # True
        2. 获取字典的长度
            使用len()函数获取字典的长度。
            d = {'name': 'Alice', 'age': 30}
            print(len(d))  # 2
        3. 遍历字典
            使用for - in语句遍历字典的键或值。
            d = {'name': 'Alice', 'age': 30}
            for key in d:
                print(key, d[key])
        4. 字典的数学运算
            字典不支持数学运算，但可以通过values()方法获取所有值并进行运算。
            d = {'a': 1, 'b': 2, 'c': 3}
            print(sum(d.values()))  # 6
            print(max(d.values()))  # 3
            print(min(d.values()))  # 1
    字典的应用场景
        1. 计数
            使用字典可以方便地统计元素出现的次数。
            lst = ['apple', 'banana', 'apple', 'orange']
            d = {}
            for fruit in lst:
                d[fruit] = d.get(fruit, 0) + 1
            print(d)  # {'apple': 2, 'banana': 1, 'orange': 1}
        2. 分组
            使用字典可以方便地将元素分组。
            lst = [('apple', 1), ('banana', 2), ('apple', 3)]
            d = {}
            for fruit, value in lst:
                d.setdefault(fruit, []).append(value)
            print(d)  # {'apple': [1, 3], 'banana': [2]}
        3. 关系映射
            使用字典可以方便地表示对象之间的关系。
            d = {'Alice': 'Bob', 'Bob': 'Charlie', 'Charlie': 'David'}
            print(d['Alice'])  # Bob
            print(d.get('Eve', 'Unknown'))  # Unknown

    不可变字典：MappingProxyType。
        dict跟MappingProxyType的区别如同list和tuple，MappingProxyType是不可变的，不能添加或删除键值对。MappingProxyType可以作为字典的键或集合的元素，而dict不能。
        MappingProxyType除了不能添加和删除键值对，其他方面更dict一样。
"""