"""
    面向对象编程（OOP）是一种编程范式（programming paradigm），它使用“对象”来表示数据和方法。
    OOP的主要特点包括封装、继承和多态。

    面向对象编程：把一组数据和处理数据的方法组成对象（object），把行为相同的对象归纳为类（class），通过封装（encapsulation）隐藏对象的内部细节，通过继承（inheritance）实现类的特化和泛化，通过多态（polymorphism）实现基于对象类型的动态分派。

    类是一个抽象的概念，对象是一个具体的概念。
    类是对象的蓝图和模板，对象是累的实例，是可以接受消息的实体。

    一切皆为对象，对象都有属性和行为，每个对象都是独一无二的，而且对象一定属于某个类。
    对象的属性是对象的静态特征，对象的行为是对象的动态特征。
    我们把拥有共同特征的对象的属性和行为都抽取出来，就可以定义一个类。

    类中的函数称为方法，方法就是对象的行为，也就是对象可以接收的消息。
    
    初始化方法
        __init___方法

        
    面向对象的支柱

        封装：隐藏一切可以隐藏的实现细节，只向外暴露简单的调用接口。
            我们在类中定义的对象方法就是一种封装，这种封装可以让我们在创建对象之后，只需要给对象发送一个消息就可以执行方法中的代码，也就是说我们在只知道方法的名字和参数（方法的外部视图），不知道方法内部实现细节（方法的内部视图）的情况下就完成了对方法的使用。
        继承
        多态

    
        面向对象编程其实就是一个三步走的问题。
            第一步定义类
            第二步创建对象
            第三部给对象发消息
"""

class Student:
    """学生类"""
    def __init__(self, name, age):
        """初始化方法"""
        self.name = name
        self.age = age

    def study(self, course_name):
        print(f'{self.name}正在学习{course_name}.')
    
    def play(self):
        print(f'{self.name}正在玩耍.')

# 定义好一个类之后，可以使用构造器语法来创建对象（在类名后跟上圆括号就是所谓的构造器语法）。 
    # 我们定义的变量其实保存的是一个对象在内存中的逻辑地址（位置），通过这个逻辑地址，我们就可以在内存中找到这个对象。所以 stu3 = stu2 这样的赋值语句并没有创建新的对象，只是用一个新的变量保存了已有对象的地址。
stu1 = Student('Alice', 20)
stu2 = Student('Bob', 22)
# print(stu1)
# print(stu2)
# print(hex(id(stu1)), hex(id(stu2)))


# 通过 类.方法 调用方法
     # 第一个参数是接收消息的对象
     # 第二个参数是学习的课程名称
# Student.study(stu1, 'Python编程')

# 通过 对象.方法 调用方法
    # 点前面的对象就是接收消息的对象
    # 只需要传入第二个参数课程名称
# stu1.study('Python编程')

# Student.play(stu2)
# stu2.play()



"""
    时钟

    要求：定义一个类描述数字时钟，提供走字和显示时间的功能。
"""
import time

# 定义始终类
class Clock:
    """数字时钟"""

    def __init__(self, hour=0, minute=0, second=0):
        """初始化方法
        :param hour: 时
        :param minute: 分
        :param second: 
        """
        self.hour = hour
        self.min = minute
        self.sec = second

    def run(self):
        """走字"""
        self.sec += 1
        if self.sec == 60:
            self.sec = 0
            self.min += 1
            if self.min == 60:
                self.min = 0
                self.hour += 1
                if self.hour == 24:
                    self.hour = 0
    
    def show(self):
        """显示时间"""
        return f'{self.hour:0>2d}:{self.min:0>2d}:{self.sec:0>2d}'

# 创建时钟对象
# clock = Clock(23, 59, 58)
# while True:
#     # 给时钟对象发消息读取时间
#     print(clock.show())
#     # 休眠1秒钟
#     time.sleep(1)
#     # 给时钟对象发消息使其走字
#     clock.run()


"""
    平面上的点
    
    要求：定义一个类描述平面上的点，提供计算到另一个点距离的方法
"""

class Point:
    """平面上的点"""

    def __init__(self, x=0, y=0):
        """初始化方法
        :param x: x坐标
        :param y: y坐标
        """
        self.x = x
        self.y = y
        # self.x, self.y = x, y

    def distance_to(self, other):
        """计算到另一个点的距离
        :param other: 另一个点
        :return: 距离
        """
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def __str__(self):
        """字符串表示"""
        return f'({self.x}, {self.y})'
    
p1 = Point(3, 5)
p2 = Point(6, 9)
print(p1)   # 调用对象的__str__方法：直接打印对象 print(obj) 或使用str(obj) 转换时，Python会自动调用该方法。必须返回一个字符串。 
print(p2)
print(p1.distance_to(p2))











"""面向对象编程

类是抽象的，对象是具体的，有了类就能创建对象，有了对象就可以接收消息，这就是面向对象编程的基础。

定义类的过程是一个抽象的过程，找到对象公共的属性属于数据抽象，找到对象公共的方法属于行为抽象。


"""