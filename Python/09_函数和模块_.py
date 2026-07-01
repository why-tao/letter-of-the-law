"""
    函数是对功能相对独立且重复使用的代码的封装

    函数的定义
        def function_name(parameters):
            # 函数体
            return value

    函数的调用
        function_name(arguments)

    函数的参数
        位置参数(a, b, c)       (a, b, c, /) 在参数列表中用“/” 设置强制位置参数：只能按照位置参数来接收参数值的参数； (*, a, b, c) 用“*” 设置命名关键字参数：只能通过“参数名=参数值”的方式来传递和接收参数。
        默认参数(a, b=2, c=3)     带默认值的参数必须放在不带默认值的参数之后
        可变参数(*args)
        可变关键字参数(*args, **kwargs)
        命名关键字参数(a: int, b: str, c: float)

    常见的不需要import就能用的内置函数
        abs(-1.3)           # 绝对值
        max([1, 2, 3])      # 最大值
        min([1, 2, 3])      # 最小值
        sum([1, 2, 3])      # 求和
        len("hello")        # 计算长度
        pow(2, 3)           # 计算2的3次方
        round(2.5)          # 四舍五入
"""

from math import factorial as f

# # /表示强制位置参数
# def make_judement(a, b, c, /):
#     """
#     判断三条边能否构成三角形
#     """
#     return a + b > c and b + c > a and a + c > b

# print(make_judement(3, 4, 5))

# # *表示命名关键字参数
# def make_judement(*, a, b, c):
#     """
#     判断三条边能否构成三角形
#     """
#     return a + b > c and b + c > a and a + c > b

# print(make_judement(a=3, b=4, c=5))

# def make_judement(a, b, c=5):
#     """
#     判断三条边能否构成三角形
#     """
#     return a + b > c and b + c > a and a + c > b

# print(make_judement(3, 4, c=5))

# def sum(a: int, b: str, *, c: float):
#     """
#     *号后面必须用关键词参数
#     """
#     return a + int(b) + c

# print(sum(1, "2", c=3.0))


"""
    例1：随机验证码
"""
import random
import string

ALL_CHARS = string.digits + string.ascii_letters            # 数字+大小写字母：0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ

def generate_code(*, code_len=4):
    return ''.join(random.sample(ALL_CHARS, code_len))      # sample() 无放回抽样
# print(generate_code(code_len=6))
# print(ALL_CHARS, type(ALL_CHARS))
# print(random.sample(ALL_CHARS, 6))
# print(random.choices(ALL_CHARS, k=66))                      #  choices() 有放回抽样，且k是关键字参数


"""
    例2：判断素数
"""
def is_prime(num: int) -> bool:
    """
    判断一个数是否是素数
    :param num: 大于1的正整数
    :return: 如果num是素数返回True，否则返回False
    """
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True
print(is_prime(112))

"""
    例3：最大公约数和最小公倍数
"""
def lcm(x: int, y: int) -> int:
    """
    求最小公倍数
    """
    return x * y // gcd(x, y)

def gcd(x: int, y: int) -> int:
    """
    求最大公约数
    """
    while y != 0:
        x, y = y, x % y
    return x

print(gcd(12, 18))
print(lcm(12, 18))

"""
    例4：数据统计
"""
def ptp(data):
    """极差（全距）"""
    return max(data) - min(data)


def mean(data):
    """算术平均"""
    return sum(data) / len(data)


def median(data):
    """中位数"""
    temp, size = sorted(data), len(data)
    if size % 2 != 0:
        return temp[size // 2]
    else:
        return mean(temp[size // 2 - 1:size // 2 + 1])


def var(data, ddof=1):
    """方差"""
    x_bar = mean(data)
    temp = [(num - x_bar) ** 2 for num in data]
    return sum(temp) / (len(temp) - ddof)


def std(data, ddof=1):
    """标准差"""
    return var(data, ddof) ** 0.5


def cv(data, ddof=1):
    """变异系数"""
    return std(data, ddof) / mean(data)


def describe(data):
    """输出描述性统计信息"""
    print(f'均值: {mean(data)}')
    print(f'中位数: {median(data)}')
    print(f'极差: {ptp(data)}')
    print(f'方差: {var(data)}')
    print(f'标准差: {std(data)}')
    print(f'变异系数: {cv(data)}')

import statistics

print(statistics.mean([1, 2, 3, 4, 5]))
print(statistics.median([1, 2, 3, 4, 5]))
print(statistics.stdev([1, 2, 3, 4, 5]))
print(statistics.variance([1, 2, 3, 4, 5]))

"""
    例5：双色球随机选号
"""

RED_BALLS = list(range(1, 34))  # 红球号码范围
BLUE_BALLS = [i for i in range(1, 17)]  # 蓝球号码范围

def choose():
    """
    生成一组随机号码
    :return: 保存随机号码的列表
    """
    selected_balls = random.sample(RED_BALLS, 6)
    selected_balls.sort()  # 将红球号码排序
    selected_balls.append(random.choice(BLUE_BALLS))
    return selected_balls

def display(balls):
    """
    格式输出一组号码
    :param balls: 保存随机号码的列表
    """
    for ball in balls[:-1]:
        print(f'\033[031m{ball:0>2d}\033[0m', end=' ')
    print(f'\n\033[034m{balls[-1]:0>2d}\033[0m')

n = int(input("生成几注号码："))
for i in range(n):
    display(choose())