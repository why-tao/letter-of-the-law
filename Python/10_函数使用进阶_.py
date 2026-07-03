"""
高阶函数
    把一个函数作为其它函数的参数或返回值的用法，称为高阶函数（Higher-order function）。

    map(function, iterable, …)
        接收一个函数和一个或多个可迭代对象作为参数。它会将传入的函数依次作用于每个元素，并返回一个新的迭代器。
    filter(function, iterable)
        接收一个函数和一个可迭代对象作为参数。这个函数被称为“过滤函数”，它必须返回布尔值（True或False）。它会将传入的函数作用于每个元素，过滤掉返回值为 False 的元素，并返回一个新的迭代器。

Lambda函数

    Lambda函数是一种匿名函数，使用关键字 lambda 定义。它可以接收任意数量的参数，但只能有一个表达式。Lambda函数常用于需要函数作为参数的场合，比如在map()、filter()和sorted()等高阶函数中。 
    关键字lambda，后面跟函数的的参数，如果有多个参数用逗号分割；参数后面是冒号，冒号后面是函数体（表达式）。
    例如：
    add = lambda x, y: x + y
    print(add(3, 5))  # 8

偏函数
    固定函数的某些参数，生成一个新的函数。可以使用functools模块的partial函数来实现偏函数。
    例如：
    int2 = functools.partial(int, base=2)  # 将int函数的base参数固定为2，生成一个新的函数int2
    int8 = functools.partial(int, base=8)  # 将int函数的base参数固定为8，生成一个新的函数int8
    int16 = functools.partial(int, base=16)  # 将int函数的base参数固定为16，生成一个新的函数int16

"""

def is_even(n):
    return n % 2 == 0

def square(n):
    return n * n

old_nums = [35, 12, 8, 99, 60, 52]
new_nums = list(map(square, filter(is_even, old_nums)))
print(new_nums)

new_nums = [n * n for n in old_nums if n % 2 == 0]
print(new_nums)

# sorted()函数会返回排序后的列表对象，而不是直接修改原来的列表。这一点我们称之为 函数的无副作用设计
old_strings = ['in', 'apple', 'zoo', 'waxberry', 'pear']
# 按照字符串的字典序进行排序，也就是按照每个字符的 Unicode 编码值进行比较。对于英文字符来说，字母的顺序是按照字母表顺序排列的，而对于中文字符来说，排序规则则是按照汉字的拼音顺序进行排列。
new_strings = sorted(old_strings)
# 根据字符串长度排序
new_strings = sorted(old_strings, key=len)
print(new_strings)


# lambda函数，匿名函数
new_strings = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, old_nums)))
print(new_strings)

import functools
import operator

# 用一行代码实现计算阶乘的函数
fac = lambda n: functools.reduce(operator.mul, range(2, n + 1), 1)

# 用一行代码实现判断素数的函数
is_prime = lambda x: all(map(lambda f: x % f, range(2, int(x ** 0.5) + 1)))     # 如果传入的序列中所有的布尔值都是True，all函数返回True，否则all函数返回False

# 调用Lambda函数
print(fac(6))        # 720
print(is_prime(37))  # True

int2 = functools.partial(int, base=2)  # 将int函数的base参数固定为2，生成一个新的函数int2
int8 = functools.partial(int, base=8)  # 将int函数的base参数固定为8，生成一个新的函数int8
int16 = functools.partial(int, base=16)  # 将int函数的base参数固定为16，生成一个新的函数int16

print(int("1001"))
print(int2("1001"))
print(int8("1001"))
print(int16("1001"))
