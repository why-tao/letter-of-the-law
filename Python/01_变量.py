"""
    变量和类型
"""

# 整形（int）

print(0b100)  # 二进制整数
print(0o100)  # 八进制整数
print(100)    # 十进制整数
print(0x100)  # 十六进制整数

# 浮点型（float）
print(123.456)    # 数学写法
print(1.23456e2)  # 科学计数法

# 字符串（str）
print("Hello")
print('Hello')

# 布尔型（bool）
print(True)
print(False)


'''
    变量命名

规则部分：
    规则1：变量名由字母、数字和下划线构成，数字不能开头。
    规则2：大小写敏感。
    规则3：变量名不要跟 Python 的关键字重名，尽可能避开 Python 的保留字。

惯例部分：
    惯例1：变量名通常使用小写英文字母，多个单词用下划线进行连接。
    惯例2：受保护的变量用单个下划线开头。
    惯例3：私有的变量用两个下划线开头。
'''

'''
    变量使用
'''

a = 45        # 定义变量a，赋值45
b = 12        # 定义变量b，赋值12
print(a, b)   # 45 12
print(a + b)  # 57
print(a - b)  # 33
print(a * b)  # 540
print(a / b)  # 3.75

a = 100
b = 123.45
c = 'hello, world'
d = True
print(type(a))  # <class 'int'>
print(type(b))  # <class 'float'>
print(type(c))  # <class 'str'>
print(type(d))  # <class 'bool'>


'''
    可以通过 Python 内置的函数来改变变量的类型，下面是一些常用的和变量类型相关的函数。

        int()：将一个数值或字符串转换成整数，可以指定进制。
        float()：将一个字符串（在可能的情况下）转换成浮点数。
        str()：将指定的对象转换成字符串形式，可以指定编码方式。
        chr()：将整数（字符编码）转换成对应的（一个字符的）字符串。
        ord()：将（一个字符的）字符串转换成对应的整数（字符编码）。
'''

a = 100
b = 123.45
c = '123'
d = '100'
e = '123.45'
f = 'hello, world'
g = True
print(float(a))         # int类型的100转成float，输出100.0
print(int(b))           # float类型的123.45转成int，输出123
print(int(c))           # str类型的'123'转成int，输出123
print(int(c, base=16))  # str类型的'123'按十六进制转成int，输出291
print(int(d, base=2))   # str类型的'100'按二进制转成int，输出4
print(float(e))         # str类型的'123.45'转成float，输出123.45
print(bool(f))          # str类型的'hello, world'转成bool，输出True
print(int(g))           # bool类型的True转成int，输出1
print(chr(a))           # int类型的100转成str，输出'd'
print(ord('d'))         # str类型的'd'转成int，输出100