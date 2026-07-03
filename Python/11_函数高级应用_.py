"""
    装饰器
        用一个函数装饰另外一个函数并为其提供额外的能力 的语法现象。

        @装饰器函数    语法糖

        functools模块的wraps函数也是一个装饰器，将它放在wrapper函数上，可以被帮我们保留被装饰之前的函数，这样在取消装饰器时，可以通过被装饰函数的__wrapped__属性获得被装饰之前的函数

    递归调用
        函数自己调用自己。
        def factorial(n):
            if n in (1, 0):      # 递归的收敛条件（终止条件）
                return 1
            return n * factorial(n - 1)     # 递归公式，找到递归公式才有机会使用递归调用

        函数调用会通过内存中称为“栈”（stack）的数据结构来保存当前代码的执行现场，函数调用结束后会通过这个栈结构恢复之前的执行现场。
        栈是一种先进后出的数据结构。每进入一个函数调用，栈就会增加一层栈帧（stack frame），栈帧就是保存当前代码执行现场的结构；
        每当函数调用结束，栈就会减少一层栈帧。通常，内存中的栈空间很小，无法支持过深的递归调用，否则会导致栈溢出（stack overflow）错误。
        所以递归调用一定要确保能够快速收敛。
        官方Python解释器（CPython）默认将函数调用的栈结构最大深度设置为1000层。如果超出报RecursionError。不过可以使用sys模块的setrecursionlimit()函数来修改这个限制。但不建议这么做。


"""
import random
import time


def record_time(func):

    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'花费时间: {end - start:.2f}秒')
        return result
    
    return wrapper

@record_time
def download(filename):
    """下载文件"""
    print(f'开始下载{filename}.')
    time.sleep(random.random() * 6)
    print(f'{filename}下载完成.')

@record_time
def upload(filename):
    """上传文件"""
    print(f'开始上传{filename}.')
    time.sleep(random.random() * 8)
    print(f'{filename}上传完成.')

# download('MySQL从删库到跑路.avi')
# upload('Python从入门到住院.pdf')

#############################################################################

# start = time.time()
# download('MySQL从删库到跑路.avi')
# end = time.time()
# print(f'花费时间: {end - start:.2f}秒')

# start = time.time()
# upload('Python从入门到住院.pdf')
# end = time.time()
# print(f'花费时间: {end - start:.2f}秒')


# download = record_time(download)
# upload = record_time(upload)
# download('MySQL从删库到跑路.avi')
# upload('Python从入门到住院.pdf')

#############################################################################

import random
import time

from functools import wraps     
# functools模块的wraps函数也是一个装饰器，将它放在wrapper函数上，可以被帮我们保留被装饰之前的函数，这样在取消装饰器时，可以通过被装饰函数的__wrapped__属性获得被装饰之前的函数

def record_time(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'{func.__name__}执行时间: {end - start:.2f}秒')
        return result

    return wrapper


@record_time
def download(filename):
    print(f'开始下载{filename}.')
    time.sleep(random.random() * 6)
    print(f'{filename}下载完成.')


@record_time
def upload(filename):
    print(f'开始上传{filename}.')
    time.sleep(random.random() * 8)
    print(f'{filename}上传完成.')


# 调用装饰后的函数会记录执行时间
# download('MySQL从删库到跑路.avi')
# upload('Python从入门到住院.pdf')
# 取消装饰器的作用不记录执行时间
# download.__wrapped__('MySQL必知必会.pdf')
# upload.__wrapped__('Python从新手到大师.pdf')


"""
    递归调用
"""

def fac(num):
    """
    计算阶乘
    """
    if num in (0, 1):
        return 1
    return num * fac(num - 1)

print(fac(5))



# lru_cache函数是一个带参数的装饰器函数，我们将其置于上面的函数fib1之上，它可以缓存该函数的执行结果从而避免在递归调用的过程中产生大量的重复运算。
from functools import lru_cache


# 使用LRU缓存优化斐波那契数列
@lru_cache(maxsize=128)
def fib1(n):
    """
    计算斐波那契数列
    """
    if n in (1, 2):
        return 1
    return fib1(n - 1) + fib1(n - 2)

for i in range(1, 51):
    print(fib1(i))


def fib2(n):
    """
    计算斐波那契数列
    """
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# for i in range(1, 51):
#     print(fib2(i))
