"""
    集合是Python中一种常用的数据类型，用于表示一组唯一的元素。集合是可变的(mutable)，可以动态添加和删除元素。

    集合的特点
        无序性：集合中的元素没有固定的顺序。
        互异性：集合中的元素是唯一的，不会重复。
        确定性：集合中的元素是确定的，可以通过元素的值来唯一标识。

        集合的元素必须是hashable的，即不可变类型，例如数字（int、float、bool）、字符串、元组等。列表和字典是不可hashable的，不能作为集合的元素。

    集合的创建
        使用大括号({})或set()函数来创建集合，元素之间用逗号分隔。
        例如：
            s = {1, 2, 3}
            s = set([1, 2, 3])
        注意：创建空集合时，必须使用set()函数，不能使用{}，因为{}表示空字典。

    集合的基本操作
        1. 添加元素
            使用add()方法添加单个元素，使用update()方法添加多个元素。
            s = {1, 2, 3}
            s.add(4)
            s.update([5, 6])
        2. 删除元素
            使用remove()方法删除指定元素，如果元素不存在则抛出异常；
            使用discard()方法删除指定元素，如果元素不存在则不做任何操作；
            使用pop()方法随机删除一个元素并返回。
            s = {1, 2, 3}
            s.remove(2)
            s.discard(4)
            s.pop()
            集合无序，所以不能用del删除，del删除需用index索引，而集合没有索引。
        3. 清空集合
            使用clear()方法清空集合。
            s = {1, 2, 3}
            s.clear()
        4. 复制集合
            使用copy()方法复制集合。
            s = {1, 2, 3}
            s1 = s.copy()
        5. 集合运算
            交集：s1 & s2 或 s1.intersection(s2)
            并集：s1 | s2 或 s1.union(s2)
            差集：s1 - s2 或 s1.difference(s2)
            对称差集：s1 ^ s2 或 s1.symmetric_difference(s2)    # 属于s1或s2，但不同时属于s1和s2的元素

            s1 |= s2, 相当于 s1 = s1 | s2, 等同于s1.update(s2)
            s1 &= s2, 相当于 s1 = s1 & s2, 等同于s1.intersection_update(s2)
            s1 -= s2, 相当于 s1 = s1 - s2, 等同于s1.difference_update(s2)
            s1 ^= s2, 相当于 s1 = s1 ^ s2, 等同于s1.symmetric_difference_update(s2)

    集合的常用方法
        1. 判断元素是否在集合中
            使用in和not in运算符判断元素是否在集合中。
            s = {1, 2, 3}
            print(1 in s)  # True
            print(4 not in s)  # True
        2. 获取集合的长度
            使用len()函数获取集合的长度。
            s = {1, 2, 3}
            print(len(s))  # 3
        3. 遍历集合
            使用for - in语句遍历集合。
            s = {1, 2, 3}
            for i in s:
                print(i)
        4. 集合的数学运算
            集合支持数学运算，例如求和、求积等。
            s = {1, 2, 3}
            print(sum(s))  # 6
            print(max(s))  # 3
            print(min(s))  # 1
    集合的应用场景
        1. 去重
            使用集合可以快速去重。
            lst = [1, 2, 2, 3, 4, 4, 5]
            s = set(lst)
            print(s)  # {1, 2, 3, 4, 5}
        2. 交集、并集、差集
            使用集合可以方便地计算交集、并集、差集等。
            s1 = {1, 2, 3}
            s2 = {2, 3, 4}
            print(s1 & s2)  # {2, 3}
            print(s1 | s2)  # {1, 2, 3, 4}
            print(s1 - s2)  # {1}
        3. 关系判断
            使用集合可以方便地判断两个集合的关系，例如子集、超集等。
            s1 = {1, 2, 3}
            s2 = {2, 3}
            print(s2.issubset(s1))  # True
            print(s1.issuperset(s2))  # True
            print(s1.isdisjoint(s2))  # False; 判断两个集合有没有相同元素，没有相同元素则返回True，反之返回False



    不可变集合：frozenset。
        set跟frozenset的区别如同list和tuple，frozenset是不可变的，不能添加或删除元素。frozenset可以作为字典的键或集合的元素，而set不能。
        frozenset除了不能添加和删除元素，其他方面更set一样。
"""
s = {1, 2, 3, 4, 5}
print(s)
# s.remove(2)
# print(s)
s.discard(4)
print(s)
s.pop()
print(s)


set1 = {1, 2, 3, 4, 5}
set2 = set()
set3 = set("hello")
set4 = {'apple', ('banana', 'cherry')}
set5 = set([1, 2, 3])
set6 = {num for num in range(1, 20) if num % 3 == 0 or num % 7 == 0}

print(set1)
print(set2, type(set2))
print(set3)
print(set4)
print(set5)
print(set6)

set1 = {'Python', 'C++', 'Java', 'Kotlin', 'Swift'}
for elem in set1:
    print(elem)

set1 = {1, 2, 3, 4, 5, 6, 7}
set2 = {2, 4, 6, 8, 10}

# 交集
print(set1 & set2)                      # {2, 4, 6}
print(set1.intersection(set2))          # {2, 4, 6}

# 并集
print(set1 | set2)                      # {1, 2, 3, 4, 5, 6, 7, 8, 10}
print(set1.union(set2))                 # {1, 2, 3, 4, 5, 6, 7, 8, 10}

# 差集
print(set1 - set2)                      # {1, 3, 5, 7}
print(set1.difference(set2))            # {1, 3, 5, 7}

# 对称差
print(set1 ^ set2)                      # {1, 3, 5, 7, 8, 10}
print(set1.symmetric_difference(set2))  # {1, 3, 5, 7, 8, 10}