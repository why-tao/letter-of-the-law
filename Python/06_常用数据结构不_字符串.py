"""
    字符串是Python中一种常用的数据类型,用于表示文本数据。字符串是不可变的(immutable)，一旦创建就不能修改。
    字符串的创建
    使用单引号（'）或双引号（"）来创建字符串，内容可以是任意字符。

    转义字符
        \ 表示转义字符，例如换行符(\n)、制表符(\t)、回车符(\r)等。
    
    字符的特殊表示
        \ 后面跟一个八进制或十六进制数来表示字符，例如：
            八进制：\101 表示字符 'A'
            十六进制：\x41 表示字符 'A'
        \n 后面跟Unicode码点来表示字符，例如：\u0041 表示字符 'A'


    字符串的运算
        拼接(+)和重复(*)

        比较运算：比的是每个字符对应的编码的大小，从第一个字符开始比，如果第一个字符相同，那就比第二个字符，以此类推
            可以使用 ord() 函数来获取字符的编码
                print(ord('A'))  # 65
                print(ord('B'))  # 66
                print(ord('a'))  # 97
                print(ord('b'))  # 98

        成员运算
            in 和 not in

        获取字符串长度
            len()
        
        索引和切片
            字符串的索引和切片更列表、元组几乎没有区别。但字符串是不可变类型，所以不能通过索引运算修改字符串中的字符

        遍历: for - in
            s = 'Hello, World!'
            方式一
            for c in s:
                print(c)
            方式二
            for i in range(len(s)):
                print(s[i])

    字符串的常用方法
        1. 查找
            可以使用 find() index()方法 从前向后 查找子串的位置。
            s = 'Hello, World!'
            print(s.find('World'))  # 7
            print(s.find('Python'))  # -1, find()方法找不到指定的字符串返回-1
            print(s.find('World', 9))   # -1

            使用rfind() rindex()方法 从后向前 查找子串的位置

        2. 替换
            可以使用replace()方法替换子串。
            s = 'hello, good world'
            print(s.replace('o', '@'))     # hell@, g@@d w@rld
            print(s.replace('o', '@', 3))  # hell@, g@@d world  3是指替换次数

        3. 分割
            可以使用split()方法将字符串分割成多个子串，并放到列表中
            s = 'Hello, World!'
            print(s.split(', '))  # ['Hello', 'World!']
            s.lstrip()
            s.rstrip()

        4. 连接
            可以使用join()方法将多个子串连接成一个字符串。
            lst = ['Hello', 'World!']
            print(', '.join(lst))  # Hello, World!

            s = 'I love Python'
            print(s.split(' '))  # ['I', 'love', 'Python']
            print('~'.join(s.split(' ')))   # 默认就是' '，可以省略

        5. 大小写
            首字母大写：str.capitalize()
            每个单词首字母大写：str.title()
            全部大写：str.upper()
            全部小写：str.lower()
            字符串是不可变类型，所有的操作都会返回一个新的字符串。原来变量的值并不会发生变化

        6. 性质判断
            s.isalnum() 判断是否是字母和数字组成
            s.isalpha() 判断是否是字母组成
            s.isdigit() 判断是否是数字组成
            s.isspace() 判断是否是空白字符组成

            s.startswith() 判断是否以指定字符串开头
            s.endswith() 判断是否以指定字符串结尾

        7. 编码和解码
            s.encode(encoding='utf-8')  # 编码
            s.decode(encoding='utf-8')  # 解码

    字符串的格式化
        1. f-string（Python 3.6+）
            可以使用f-string进行字符串格式化。
            name = 'Alice'
            age = 30
            print(f'Name: {name}, Age: {age}')

        2. format()方法
            可以使用format()方法进行字符串格式化。
            name = 'Alice'
            age = 30
            print('Name: {}, Age: {}'.format(name, age))

        3. %格式化
            可以使用%运算符进行字符串格式化。
            name = 'Alice'
            age = 30
            print('Name: %s, Age: %d' % (name, age))
        
        4.  {:2f}       # 保留小数点后两位
            {:+.2f}     # 带符号保留小数点后两位
            {:.0f}      # 不带小数
            {:0>10d}    # 左边补0,补够10位
            {:x<10d}    # 右边补x,补够10位
            {:>10d}     # 右对齐;左边补空格,补够10位
            {:<10d}     # 左对齐;右边补空格,补够10位
            {:,}        # 以千位分隔
            {:.2%}      # 百分比
            {:.2e}      # 科学计数法

        5. 居中、左对齐、右对齐
            s = 'hello, world'
            s.center(20, "*")   # ****hello, world****
            s.ljust(20)         #         hello, world
            s.rjust(20, "~")    # hello, world~~~~~~~~
            s.zfill(20)         # 00000000hello, world
            '-35'.zfill(6)      # -00035
"""
s = '加油'
e = s.encode(encoding='utf-8')
print(e)

print(e.decode(encoding='utf-8'))

l = s.split(' ')  # ['I', 'love', 'Python']
print('~'.join(l))

s = 'hello, good world'
print(s.replace('o', '@'))     # hell@, g@@d w@rld
print(s.replace('o', '@', 3))  # hell@, g@@d world

name = 'Alice'
age = 30
print(f'Name: {name}, Age: {age:.2f}')

s = 'hello, world'
print(s.center(20, "*"))
print(s.rjust(20))
print(s.ljust(20, "~"))
print(s.zfill(20))
print('-35'.zfill(6))

# 定义一个字符串
s1 = '\'Hello, \nWorld!\''
# 定义一个多行字符串
s2 = '''Hello,
World!'''
s3 = r"Hello,\nWorld!"      # 原始字符串：使用了 r 或 R 前缀，表示字符串中的转义字符不会被处理

# 字符串查找
s = 'Hello, World!'
# print(s.find('World'))  # 7
# print(s.find('Python'))  # -1
# print(s.find('World', 9))   # -1
# print(s.index('World'))  # 7
# print(s.index('Python'))  # 抛出异常
# print(s.index('World', 9))   # 抛出异常
print(s.rfind("o"))  # 8
print(s.rindex("o"))  # 8
print(s.rfind("o", 0, 4))  # -1
print(s.rindex("o", 0, 5))  # 4

# 字符串替换
print(s1.replace('World', 'Python'))  # Hello, Python!
 
# 字符串分割
print(s1.split(', '))  # ['Hello', 'World!']

# 字符串连接
lst = ['Hello', 'World!']
print(', '.join(lst))  # Hello, World!

# 字符串格式化
name = 'Alice'
age = 30
print(f'Name: {name}, Age: {age}')
print('Name: {}, Age: {}'.format(name, age))
print('Name: %s, Age: %d' % (name, age))

s1 = '\it \is \time \to \read \now'
s2 = r'\it \is \time \to \read \now'
print(s1)
print(s2)

l = [1]
l1 = [1] * 6
print(l)
print(l1,len(l1))