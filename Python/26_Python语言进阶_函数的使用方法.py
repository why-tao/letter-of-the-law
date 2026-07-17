"""
函数的使用方法

"""
# - 将函数视为“一等公民”
#     - 函数可以赋值给变量
#     - 函数可以作为函数的参考
#     - 函数可以作为函数的返回值
# - 高阶函数的用法（filter、map以及它们的替代品）
items1 = list(map(lambda x:x ** 2, filter(lambda x:x % 2, range(1, 10))))       # filter(func, iterable)将传入的函数func作用于每一个元素，根据func返回的是True还是False，决定保留或丢弃该元素；map(func, iterable)将传入的函数func依次作用于可迭代对象的每一个元素，并返回一个新的迭代器
items2 = [x ** 2 for x in range(1, 10) if x % 2]    # map 等价写法：[x ** 2 for x in number]; filter 等价写法：[x for x in numbers if x % 2 == 0]
print(items1, items2)   # x % 2 隐式地利用非零为真的特性来筛选奇数
# - 位置参数、可变参数、关键字参数、命名关键字参数
# - 参数的元信息（代码可读性问题）
# - 匿名函数和内联函数的用法（lambda函数）
# - 闭包和作用域问题
#   - Python搜索变量的LEGB顺序（Local>>>Embedded>>>Global>>>Built-in）
#   - golbal 和 nonlocal 关键字的作用
#       - global：声明或定义全局变量（要么直接使用现有的全局作用域的变量，要么定义一个变量放到全局作用域）
#       - nonlocal：声明使用嵌套作用域的变量（嵌套作用域必须存在该变量，否则报错）
# - 函数装饰器（使用装饰器的取消装饰器）
#   - 例子：输出函数执行时间的装饰器
from functools import wraps
from time import time


def record_time(func):
    """自定义装饰函数的装饰器"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        print(f'{func.__name__}:{time() - start}秒')
        return result
    
    return wrapper
# 如果装饰器不希望跟 print 函数耦合，可以编写可以参数化的装饰器。
def record(output):
    """可以参数化的装饰器"""

    def decorate(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time()
            result = func(*args, **kwargs)
            output(func.__name__, time() - start)
            return result
        return wrapper
    
    return decorate

class Record():
    """通过定义类的方式定义装饰器"""

    def __init__(self, output):
        self.output = output

    def __call__(self, func):
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time()
            result = func(*args, **kwargs)
            self.output(func.__name__, time() - start)
            return result
        
        return wrapper
# 由于对带装饰功能的函数添加了@warps装饰器，可以通过 func.__warpped__ 方式获得被装饰之前的函数或类来取消装饰的作用。
# 例子：用装饰器来实现单例模式
def singleton(cls):
    """装饰类的装饰器"""
    instances = {}

    @wraps(cls)
    def wrapper(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    
    return wrapper

@singleton
class President:
    """总统（单例类）"""
    pass
# 提示：上面的代码中用到了闭包(closure)，不知道你是否已经意识到了。还没有一个小问题就是，上面的代码并没有实现线程安全的单例，如果要实现线程安全的单例应该怎么做呢？
# 线程安全的单例装饰器
from threading import RLock

def singleton(cls):
    """线程安全的单例装饰器"""
    instances = {}
    locker = RLock()

    @wraps(cls)
    def wrapper(*args, **kwargs):
        if cls not in instances:
            with locker:
                if cls not in instances:
                     [cls] = cls(*args, **kwargs)
        return instances[cls]

    return wrapper
# 上面的代码用到了 with 上下文语法来进行锁操作，因为锁对象本身就是上下文管理器对象（支持__enter__ 和 __exit__ 魔术方法）。
# 在 wrapper 函数中，我们想先做了一次不带锁的检查，然后再做带锁的检查，这样做比直接加锁检查性能更要好，
# 如果对象已经创建就没有必须再去加锁而是直接返回该对象就可以了。