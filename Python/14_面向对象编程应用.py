"""
    例1：扑克游戏

    简单起见，我们的扑克只有52张牌（没有大小王），游戏需要将 52 张牌发到 4 个玩家的手上，
    每个玩家手上有 13 
    

    使用面向对象编程方法，首先要从问题的需求中找到对象并抽象出对应的类，此外还要找到对象的属性和行为。
    可以从需求的描述中找出名词和动词，名词通常就是对象或者是对象的属性，而动词通常是对象的行为。
    扑克游戏中至少有三类对象，分别是牌、扑克和玩家，牌、扑克、玩家三个类也并不是孤立的。
    类和类之间的关系可以粗略的分为 is-a关系（继承）、has-a（关联）、和use-a关系（依赖）。
    很明显扑克和牌是 has-a 关系，因为一副扑克有（has-a）52张牌；
    玩家和牌之间有关联关系还有依赖关系，因为玩家手上有（has-a）牌而且玩家使用了（use-a）牌。

    牌的属性显而易见，有花色和数字。我们可以用0~3的四个数字来代表四种不同的花色，
    但是这样的代码可读性非常糟糕，因为我们并不知道黑桃、红心、梅花、方片跟0~3之间的对应关系。
    如果一个变量的取值只有有限多个选项，我们可以使用枚举。
    与C、Java等语言不同的是，Python中没有生命枚举类型的关键字，但是可以通过继承 enum 模块的 Enum 类来创建枚举类型。
"""

from enum import Enum
import random

class Suite(Enum):
    """ 花色 枚举"""
    SPADE, HEART, CLUB, DIAMOND = range(4)

    # 定义枚举类型其实就是定义符号常量，如SPADE、HEART等。
    # 每个符号常量都有与之对应的值，这样表示黑桃就可以不用数字0，而是用 Suite.SPADE；
    # 同理，表示方块可以不用数字3，而是用 Suite.DIAMOND。
    # 注意，使用常量符号肯定是优于使用字面常量的，因为能够读懂英文就能够理解符号常量的含义，代码可读性会提升很多。
    # Python中的枚举类型是可迭代类型，简单的说就是可以将枚举类型放到 for-in 循环中，依次取出每一个符号常量对应的值

# for suite in Suite:
#     print(f"{suite}: {suite.value}")


class Card:
    """牌"""
    def __init__(self, suite, face):
        self.suite = suite
        self.face = face

    def __repr__(self):
        suite = "♥♠♣♦"
        faces = ['', 'A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        return f'{suite[self.suite.value]}{faces[self.face]}'
    
    # 运算符重载
    # < __lt__  less than
    # > __gt__  
    # <= __le__
    # >= __ge__
    # == __eq__
    # != __ne__
    def __lt__(self, other):
        if self.suite == other.suite:
            return self.face < other.face           # 花色相同比较点数的大小
        return self.suite.value < other.suite.value # 花色不同比较花色对应的值

# card1 = Card(Suite.SPADE, 5)
# card2 = Card(Suite.HEART, 13)
# print(card1)
# print(card2)


class Poker:
    """扑克"""

    def __init__(self):
        self.cards = [Card(suite, face) for suite in Suite for face in range(1, 14)]    # 52张牌构成的列表
        self.current = 0    # 记录发排位置的属性

    def shuffle(self):
        """洗牌"""
        self.current = 0
        random.shuffle(self.cards)  # 通过random模块的shuffle函数实现随机乱序

    def deal(self):
        """发牌"""
        card = self.cards[self.current]
        self.current += 1
        return card
    
    @property
    def has_next(self):
        """还有没有牌可以发"""
        return self.current < len(self.cards)



poker = Poker ()
print(poker.cards)      # 洗牌前的牌
poker.shuffle()
print(poker.cards)      # 洗牌后的牌


class Player:
    """玩家"""

    def __init__(self, name):
        self.name =  name
        self.cards = []     # 玩家手上的牌
    
    def get_one(self, card):
        """摸牌"""
        self.cards.append(card)
    
    def arrange(self):
        """整理手上的牌"""
        self.cards.sort()

players = [Player('东邪'), Player('西毒'), Player('南帝'), Player('北丐')]

# 将牌轮流发到每个玩家手上，没人13张
for i in range(13):
    for player in players:
        player.get_one(poker.deal())
# 玩家整理手上的牌输出名字和手牌
for player in players:
    player.arrange()
    print(f'{player.name}: ', end='')
    print(player.cards)



"""
    例2：工资结算系统

    某公司有三种类型的员工，分别是部门经理、程序员和销售员。需要设计一个工资结算系统，根据提供的员工信息来计算员工的月薪。
    其中，部门经理的月薪是固定 15000 元；程序员按工作时间（以小时为单位）支付月薪，每小时 200 元；销售员的月薪由 1800 元底薪加上销售额 5% 的提成两部分构成。


    通过对上述需求的分析，可以看出部门经理、程序员、销售员都是员工，有相同的属性和行为，
    那么我们可以先设计一个名为 Employee 的父类，再通过继承的方式从这个父类派生出部门经理、程序员和销售员三个子类。
    很显然，后续的代码不会创建 Employee 类的对象，因为我们需要的是具体的员工对象，所以这个类可以设计成专门用于继承 的抽象类。
    Python语言中没有定义抽象类的关键字，但是可以通过 abc 模块中名为 ABCMeta 的元类来定义抽象类。
"""

from abc import ABCMeta, abstractmethod

class Employee(metaclass=ABCMeta):
    """员工"""

    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def get_salary(self):
        """结算月薪"""
        pass

"""
    下面的员工类中，get_salary的方法用于结算月薪，但是由于没有确定是哪一类员工，所以结算月薪虽然是员工的公共行为但这里却没有办法实现。
    对于暂时不发实现的方法，我们可以使用 abstractmethod 装饰器将其声明为抽象方法，
    所谓的抽象方法就是只声明没有实现的方法，声明这个方法是为了让子类去重写这个方法。
"""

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
        return 200 * self.working_hour

class Salesman(Employee):
    """销售员"""

    def __init__(self, name, sales=0):
        super().__init__(name)
        self.sales = sales
    
    def get_salary(self):
        return 1800 + self.sales * 0.05

"""
    上面的 Manager、Programmer、Salesman 三个类都继承自 Employee，三个类都分别重写了 get_salary 方法。
    重写就是子类对父类已有的方法重新做出实现。三个子类中的 get_salary 各不相同，所以这个方法在程序运行时会产生多态行为，
    多态简单的说就是调用相同的方法，不同的子类对象做不同的事情。

    由于程序员和销售需要分别录入本月的工作时间和销售额，所以在下面的代码中，我们使用了 Python 内置的 isinstance 函数来判断员工对象的类型。
    我们之前讲过 tpye 函数也能识别对象的类型，但是 instance 函数更加强大，因为它能判断出一个对象是不是某个继承结构下的子类型，
    你可以简单的理解为 type 函数是对对象类型的精准匹配，而 isinstance 函数是对对象类型的模糊匹配。
"""

emps = [Manager('刘备'), Manager('曹操'), Programmer('诸葛亮'), Programmer('荀彧'), Salesman('张辽')]

for emp in emps:
    if isinstance(emp, Programmer):
        emp.working_hour = int(input(f'请输入{emp.name}本月工作时间: '))
    elif isinstance(emp, Salesman):
        emp.sales = float(input(f'请输入{emp.name}本月销售额: '))
    print(f'{emp.name}本月工资为: ￥{emp.get_salary():.2f}元')