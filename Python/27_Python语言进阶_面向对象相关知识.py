"""
    面向对象相关知识

    三大支柱：封装、继承、多态
"""
"""
    例子：工资结算系统
        
        月薪结算系统 - 部门经理每月15000 程序员每小时200 销售员1800底薪加销售额5%提成
"""
from abc import ABCMeta, abstractmethod


class Employee(metaclass=ABCMeta):
    """员工（抽象类）"""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_salary(self):
        """结算月薪（抽象方法）"""
        pass

class Manager(Employee):
    """部门经理"""

    def get_salary(self):
        return 15000.0
    
class Programmer(Employee):
    """程序员"""

    def __init__(self, name, working_hour=0):
        super().__init__(name)
        self.working_hour = working_hour

    def get_salary(self):
        return 200.0 * self.working_hour
    
class Salesman(Employee):
    """销售员"""

    def __init__(self, name, sales=0.0):
        super().__init__(name)
        self.sales = sales
    
    def get_salary(self):
        return 1800.0 + self.sales * 0.05

class EmployeeFactory:
    """创建员工的工厂（工厂模式 - 通过工厂实现对象使用者和对象之间的解耦合）"""

    @staticmethod       # 使用了静态方法，可以直接通过类名调用create方法，不需要创建EmployeeFactory的实例
    def create(emp_type, *args, **kwargs):
        """创建员工"""
        all_emp_types = {"M": Manager, "P": Programmer, "S": Salesman}
        cls = all_emp_types[emp_type.upper()]       # 获取用户指定的员工类型，并在字典中查找对应的类
        return cls(*args, **kwargs) if cls else None
    
def main():
    """主函数"""
    emps = [
        EmployeeFactory.create('M', '曹操'),
        EmployeeFactory.create('p', '荀彧', 120),
        EmployeeFactory.create('P', '郭嘉', 85),
        EmployeeFactory.create('S', '典韦', 123000),
    ]
    for emp in emps:
        print(f'{emp.name}: {emp.get_salary():.2f}元')

if __name__ == '__main__':
    main()

"""
    类与类之间的关系

        si-a关系：继承
        has-a：关联/聚合/合成
        use-a：依赖
"""
"""
    例子：扑克游戏

    经验：符号常量总是优于字面常量，枚举类型是定义符号常量的最佳选择
"""
from enum import Enum, unique

import random


@unique
class Suite(Enum):
    """花色"""

    SPADE, HEART, CLUB, DIAMOND = range(4)

    def __lt__(self, other):
        return self.value < other.value
    
class Card:
    """牌"""

    def __init__(self, suite, face):
        """初始化方法"""
        self.suite = suite
        self.face = face

    def show(self):
        """显示牌面"""
        suites = ['♠︎', '♥︎', '♣︎', '♦︎']
        faces = ['', 'A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        return f'{suites[self.suite.value]}{faces[self.face]}'
    
    def __repr__(self):
        return self.show()

class Poker:
    """扑克"""

    def __init__(self):
        self.index = 0
        self.cards = [Card(suite, face)
                      for suite in Suite 
                      for face in range(1, 14)]
    
    def shuffle(self):
        """洗牌（随机乱序）"""
        random.shuffle(self.cards)
        self.index = 0
    
    def deal(self):
        """发牌"""
        card = self.cards[self.index]
        self.index += 1
        return card
    
    @property
    def has_more(self):
        return self.index < len(self.cards)
    

class Player:
    """玩家"""

    def __init__(self, name):
        self.name = name
        self.cards = []

    def get_one(self, card):
        """摸一张牌"""
        self.cards.append(card)

    def sort(self, comp=lambda card: (card.suite, card.face)):
        """整理手上的牌"""
        self.cards.sort(key=comp)


def main():
    """主函数"""
    poker = Poker()
    poker.shuffle()
    players = [Player('东邪'), Player('西毒'), Player('南帝'), Player('北丐')]
    while poker.has_more:
        for player in players:
            player.get_one(poker.deal())
    for player in players:
        player.sort()
        print(player.name, end=': ')
        print(player.cards)


if __name__ == '__main__':
    main()


"""
        垃圾回收、循环引用和弱引用
        Python使用了自动化内存管理，这种管理机制以 引用计数 为基础，同时也引入了 标记-清除 和 分代收集 两种机制为辅的策略。

        导致引用计数 +1 的情况：
            - 对象被创建，例如 a = 23
            - 对象被引用，例如 b = a
            - 对象被作为参考，传入到一个函数中，例如 f(a)
            - 对象被作为一个元素，存储在容器中，例如 list1 = [a, a]
        导致引用计数 -1 的情况：
            - 对象的别名被显式销毁，例如 del a
            - 对象的别名被赋予新的对象，例如 a = 24
            - 一个对象离开它的作用域，例如 f函数执行完毕时，f函数中的局部变量（全局变量不会）
            - 对象所在的容器被销毁，或从容器中删除对象
        引用计数可能会导致循环引用问题，而循环引用会导致内存泄露，如下面的代码所示。为了解决这个问题，Python中引入了“标记-清除”和“分代收集”。
        在创建一个对象的时候， 对象被放在第一代中，如果在第一代的垃圾检查中对象活了下来，该对象就会被放到第二代中，
        同理在第二代的垃圾检查中对象存活下来，该对象就会被放到第三代中。
"""
# 循环引用会导致内存泄露 - Python除了引用计数还引入了标记清除和分代回收
# 在Python 3.6以前如果重写 __del__ 魔术方法会导致循环引用处理失效
# 如果不想造成循环引用可以使用弱引用
list1 = [1]
list2 = [2]
list1.append(list2)
list2.append(list1)

"""
        以下情况会导致垃圾回收：
            - 调用 gc.collect()
            - gc 模块的计数器达到阈值
            - 程序退出
        如果循环引用中两个对象都定义了 __del__ 方法，gc 模块不会销毁这些不可达对象，因为 gc 模块不知道应该先调用哪个对象的 __del__ 方法，这个问题在Python 3.6中得到了解决
        也可以通过 weakerf 模块构造弱引用的方式来解决循环引用的问题。

    魔法属性和方法（请参考《Python魔法方法指南》）
        有几个小问题请大家思考：
            - 自定义的对象能不能使用运算符做运算？
                能。需要通过在类中定义“魔术方法”实现。比如，两个对象相加，就需要定义 __add__ 方法；如果想染该对象支持小于比较，就定义 __lt__ 方法。这样，当使用 + 或 < 符号时，Python会自动调用对应的方法。
            - 自定义的对象能不能放到 set 中？能去重吗？
                能。但前提是必须支持哈希和相等性比较。具体来说，需要定义 __hash__ 方法来返回一个整数哈希值，以及 __eq__ 方法来判断两个对象是否相等。只有同时实现了这两个方法，对象才能作为set的元素，并且set才能正确地识别并去除重复对象。如果只定义了其中一个，通常对导致TypeError。
            - 自定义的对象能不能作为 dict 的键？
                能。同样需要实现 __hash__ 和 __eq__ 方法。因为dict内部使用哈希表来存储数据，所以键必须是可哈希的（即不可变或手动实现哈希），并且能够准确判断是否重复。
            - 自定义的对象能不能使用上下文语法？
                能。即 with 语句。需要实现上下文管理器协议。具体来说，你需要定义 __enter__和__exit__两个方法。__enter__和__exit__会在进入with块时执行，通常返回要使用的资源对象；__exit__会在退出with块时执行，无论是否正常退出，用于清理资源，比如关闭文件或释放连接。

    混入（Mixin）     
        例子：自定义字典限制只有在指定的Key不存在时才能在字典中设置键值对。      
"""
class SetOnceMappingMixin:
    """自定义混入类"""
    __slots__ = ()

    def __setitem__(self, key, value):
        if key in self:
            raise KeyError(str(key) + ' already set')
        return super().__setitem__(key, value)
    
class SetOnceDict(SetOnceMappingMixin, dict):
    """自定义字典"""
    pass

my_dict = SetOnceDict()
try:
    my_dict['username'] = 'jackfrued'
    my_dict['username'] = 'hellokitty'
except KeyError:
    pass
print(my_dict)

"""
    元编程和元类
        对象是通过类创建的，类是通过元类创建的，元类提供了创建类的元信息。所有的类都直接过间接的继承自 object，所有的元类都直接或间接的继承自 type。
"""
# 例子：用元类实现单例模式
import threading

class SingletonMeta(type):
    """自定义元类"""

    def __init__(cls, *args, **kwargs):
        cls.__instance = None
        cls.__lock = threading.RLock()
        super().__init__(*args, **kwargs)
    
    def __call__(cls, *args, **kwds):
        if cls.__instance is None:
            with cls.__lock:
                if cls.__instance is None:
                    cls.__instance = super().__call__(*args, **kwds)
        return cls.__instance

class President(metaclass=SingletonMeta):
    """总统（单例类）"""
    pass

"""
    面向对象设计原则
        - 单一职责原则（ S RP） - 一个类只做该做的事（类的设计要高内聚）
        - 开闭原则（ O CP） - 软件实体应该对扩展开放对修改关闭
        - 依赖倒转原则（DIP） - 面向抽象编程（在弱语言中已经被弱化）
        - 里氏替换原则（ L SP） - 任何时候可以用子类对象替换掉父类对象
        - 接口隔离原则（ I SP） - 接口要小而专不要大而全（Python中没有接口的概念）
        - 合成聚合复用 原则（CARP） - 优先使用强关联关系而不是继承关系复用代码
        - 最少知识原则（迪米特法则，Lo D ） - 不要给没有必然联系的对象法消息
        取上面单独的字母放在一起称为面向对象的 SOLID 原则
    
    GoF设计模式
        - 创建型模式：单例、工厂、建造者、原型
        - 结构型模式：适配器、门面（外观）、代理
        - 行为型模式：迭代器、观察者、状态、策略
        例子：可拔插的哈希算法（策略模式）
"""
class StreamHasher:
    """哈希摘要生成器"""

    def __init__(self, alg='md5', size=4096):
        self.size = size
        alg = alg.lower()
        self.hasher = getattr(__import__('hashlib'), alg.lower())()
    
    def __call__(self, stream):
        return self.to_digest(stream)
    
    def to_digest(self, stream):
        """生成十六进制形式的摘要"""
        for buf in iter(lambda: stream.read(self.size), b''):
            self.hasher.update(buf)
            return self.hasher.hexdigest()
    
def main():
    """主函数"""
    hasher1 = StreamHasher()
    file_path = r"M:\Users\wwx1276593\GitCode\Enhance\Python\Other\python-3.14.6-embed-amd64.zip"
    with open(file_path, 'rb') as stream:
        print(hasher1.to_digest(stream))
    hasher2 = StreamHasher('sha1')
    with open(file_path, 'rb') as stream:
        print(hasher2(stream))

if __name__ == '__main__':
    main()

"""
    对象的拷贝

    核心在于明白“引用”和“值”的区别，以及嵌套对象的处理方式。

    Python中的变量更像是一个标签，贴在内存中的某个对象上。当我们谈论“复制”时，我们实际上是在讨论如何创建新的标签或新的内存空间。
        
    浅拷贝（Shallow Copy）：浅拷贝会创建一个新对象，但是这个对象里面存储的仍然是原对象中子对象的引用（地址）。

        特点：
            - 外层容器（如字典、列表）是新的，在内存中有独立的地址。
            - 内层元素（如果元素本身也是可变对象，如列表中的列表）仍然指向原来的内存地址。
            - 修改外层容器的结构（比如增加或删除顶层元素），不会影响原对象。
            - 修改内层可变对象的值，会影响原对象，因为它们共享同一个子对象。

        实现方式：
            - 使用 copy 模块中的 copy()函数
            - 对于列表，可以使用切片操作 [:]
            - 对于字典，可以使用  dict.copy() 方法或 dict() 构造函数

    深拷贝（Deep Copy）：深拷贝不仅创建了新对象，还递归地复制了所有层级的子对象。也就是说，新对象和原对象在内存中是完全独立的，没有任何共享的可变子对象。

        特点：
            - 外层容器是新的
            - 内层元素（无论嵌套多少层）也是全新的副本，拥有独立的内存地址。
            - 修改深拷贝对象的任何部分，都不会影响原对象，反之亦然
        
        实现方法：
            - 使用 copy 模块中的 deepcopy() 函数

    关键区别总结
        |特性|浅拷贝|深拷贝|
        |:---|:---|:---|
        |外层对象|新建独立对象|新建独立对象|
        |内层可变对象|共享原对象的引用|递归创建全新副本|
        |内层不可变对象（如数字、字符串）|通常无影响（因不可变）|通常无影响（因不可变）|
        |性能|较快，内存占用少|较慢，内存占用多|
        |使用场景|只需要复制外层结构，且确定不会修改内部嵌套的可变对象时|需要完全独立的副本，后续可能修改任何层级的数据时|
    
    常见误区与注意事项
        1.不可变对象的特殊性
            对于整数、字符串、元组等不可变对象，浅拷贝和深拷贝的效果在“值”上看起来是一样的。因为不可变对象不能被修改，即使共享引用也不会出问题。但在内存地址上，Python可能会优化（如小整数缓存），导致它们指向同一块内存，但这不影响逻辑正确性。
        2.自定义类对象的复制
            copy 模块对内置类型支持良好。对于自定义类，默认情况下 deepcopy 会尝试递归复制实例的 __dict__。但囚你的对象包含不可拷贝的资源（如文件句柄、网络连接），可能需要实现 __deepcopy__ 方法来处理这些特殊情况。
        3.循环引用
            deepcopy 能够处理循环引用（即对象A包含B，B又包含A）的情况，它会记住已经复制过的对象，避免无限递归。而简单的递归手动实现可能会陷入死循环。
        4.什么时候用哪种？
            - 如果你只是想要一个副本用来读取或展示，且结构很浅，或者你确定不会修改嵌套的可变部分，浅拷贝更高高效。
            - 如果你要对副本进行复杂的修改，且不确定是否会影响到原数据，或者数据结构非常复杂、嵌套很深，深拷贝更安全。
"""
import copy

# 原始数据：一个包含嵌套列表的列表
original_list = [[1, 2, 3], [4, 5, 6]]

# 执行浅拷贝
shallow_copied_list = copy.copy(original_list)

# 或者使用切片方式（只适用于列表）
# shallow_copied_list = original_list[:]

print('原始对象 ID：', id(original_list))
print('浅拷贝对象 ID：', id(shallow_copied_list))
# 这两个ID不同，说明外层列表是新的

print('内部第一个元素 ID(原)：', id(original_list[0]))
print('内部第一个元素 ID(浅)：', id(shallow_copied_list[0]))
# 这两个ID相同，说明内层列表是共享的

# 测试修改
shallow_copied_list[0].append(99)   # 修改内部嵌套结构

print("原始列表：", original_list)
print("浅拷贝列表：", shallow_copied_list)
# 输出结果
# 原始列表： [[1, 2, 3, 99], [4, 5, 6]]
# 浅拷贝列表： [[1, 2, 3, 99], [4, 5, 6]]
# 可以看到，修改了浅拷贝的内部元素，原对象也被影响了



# 执行深拷贝
deep_copied_list = copy.deepcopy(original_list)

print('内部第一个元素 ID(原)：', id(original_list[0]))
print('内部第一个元素 ID(浅)：', id(deep_copied_list[0]))
# 这两个ID不同，说明内层列表也是独立复制的

# 测试修改
deep_copied_list[0].append(99)

print("原始列表：", original_list)
print("浅拷贝列表：", deep_copied_list)
# 输出结果
# 原始列表： [[1, 2, 3], [4, 5, 6]]
# 浅拷贝列表： [[1, 2, 3, 99], [4, 5, 6]]
# 原对象没有受到影响