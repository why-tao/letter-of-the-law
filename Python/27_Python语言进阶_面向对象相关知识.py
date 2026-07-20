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
    对象的复制
        深复制/深拷贝/深度克隆
        浅复制/浅拷贝/影子克隆
    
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
            - 自定义的对象能不能放到 set 中？能去重吗？
            - 自定义的对象能不能作为 dict 的键？
            - 自定义的对象能不能使用上下文语法？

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
        pass
