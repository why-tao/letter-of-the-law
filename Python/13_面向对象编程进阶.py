"""
可见性和属性装饰器

    私有：private   在类的外面无法直接访问，但是类里面的 study 方法可以通过 self.__name 访问该属性
    保护：protected 
    公开：public

    __name 表示一个私有属性
    _name 表示一个保护属性
    name 表示一个公开属性

动态属性

    __slots__ = ('name', 'age') # 限制动态属性的添加，只能添加 name 和 age 属性

静态方法和类方法

        举一个例子

            定义一个三角形类，通过传入三条边的长度来构造三角形，并提供计算周长和面积的方法。
            计算周长和面积肯定是三角形对象的方法。
            但是穿件三角形对象时，传入的三条边未必能构造出三角形，为此我们可以先写一个方法来验证给定的三条边长是否可以构成三角形，
            这种方法很显然就不是对象方法，因为在调用这个方法时三角形还没有创建出来。
            我们可以把这类方法设计为静态方法或类方法，也就是说这类方法不是发送给三角形对象的消息，而是发送给三角形类的消息。


    @staticmethod    # 静态方法
    def is_valid(a, b, c):
        return a + b > c and a + c > b and b + c > a

    @classmethod    # 类方法
    def is_valid(cls, a, b, c):
        return a + b > c and a + c > b and b + c > a

    静态方法和类方法都可以直接使用 类名.方法名 的方式来调用
    区别在于，类方法的第一个参数是类对象本身，而静态方法则没有这个参数

    对象方法、类方法、静态方法都可以通过 类名.方法名 的方式来调用，区别在于方法的第一个参数到底是普通对象还是类对象，还是没有接收消息的对象。

    静态方法通常可以直接写成一个独立的函数，因为它并没有跟特定的对象绑定

    可以给下面计算三角形周长和面积的方法添加一个 property 装饰器（Python内置类型），这样三角形类的 per人meter 和 area 就变成了两个属性，
    不再通过调用方法的方式来访问，而是用对象访问属性的方式直接获得
    
继承和多态

    通过 继承，可以从已有的类创建新类，实现对已有类代码的复用。

    继承的语法是在定义类的时候，在类名后的括号中指定当前类的父类。如果定义一个类的时候没有指定它的父类是谁，那么默认的父类就是object类。
    object类是Python中的顶级类，多有类都是它的子类，要么直接继承它，要么间接继承它。

    Python语言允许多重继承，一个类可以有一个或多个父类

    在子类的初始化方法中，可以通过 super().__init__()来调用父类初始化方法，super函数式python内置函数的专门为获取当前对象的父类对象而设计的。

    子类除了可以通过继承得到父类提供的属性和方法外，还可以自定义特有的属性和方法，所以子类比父类拥有的更多的能力。

    在实际开发中，我们经常会用子类对象去替换一个父类对象，这是面向对象编程中一个常见的行为，也叫做“里氏替换原则”（List Substitution Principle）


    子类继承父类的方法后，还可以对方法进行重写（重新实现该方法），不同的子类可以对父类的同一个方法给出不同的实现版本，
    这样方法在程序运行时就会表现出多态行为（调用相同的方法，做了不同的事）。多态是面向对象编程中最精髓的部分。
"""


class Student:

    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    # 对象方法
    def study(self, course_name):
        print(f'{self.__name}正在学习{course_name}.')

stu = Student('Alice', 20)
stu.study('Python编程')
# print(stu.__name)       # AttributeError: 'Student' object has no attribute '__name'
stu.sex = "男"             # 给学生对象动态添加sex属性
# 对象._类名__属性
# print(stu._Student__name)   #  Python 语言并没有从语义上做出最严格的限定，也就是说上面的代码如果你愿意，用 stu._Student__name 的方式仍然可以访问到私有属性 __name


class Student:
    __slots__ = ('name', 'age') # 限制动态属性的添加，只能添加 name 和 age 属性

    def __init__(self, name, age):
        self.name = name
        self.age = age

stu = Student('大铁锤', 20)
# 给学生对象动态添加sex属性
# stu.sex = "男"      # AttributeError: 'Student' object has no attribute 'sex'


class Triangle(object):
    """三角形"""

    def __init__(self, a, b, c):
        """初始化方法"""
        self.a = a
        self.b = b
        self.c = c

    @staticmethod
    def is_valid(a, b, c):
        """判断三条边长能否构成三角形（静态方法）"""
        return a + b > c and a + c > b and b + c > a

    # @classmethod
    # def is_valid(cls, a, b, c):
    #     """判断三条边长能否构成三角形（类方法）"""
    #     return a + b > c and a + c > b and b + c > a

    @property
    def perimeter(self):
        """计算三角形的周长"""
        return self.a + self.b + self.c

    @property
    def area(self):
        """计算三角形的面积"""
        # s = self.perimeter() / 2  # 半周长
        s = self.perimeter / 2  # perimeter方法增加 property 装饰器后，此处不需要括号
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5  # 海伦公式
    
# if Triangle.is_valid(3, 4, 5):
#     t = Triangle(3, 4, 5)
#     print(f'周长: {t.perimeter()}')
#     print(f'面积: {t.area()}')
# else:
#     print('无法构成三角形')

# 增加 property 装饰器后
if Triangle.is_valid:
    t = Triangle(3, 4, 5)
    print(f'周长：{t.perimeter}')
    print(f"面积：{t.area}")
else:
    print('.............')




class Person:
    """人类"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name}正在吃饭")
    
    def sleep(self):
        print(f"{self.name}正在睡觉")

class Student(Person):
    """学生"""

    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self, course_name):
        print(f"{self.name}正在学习{course_name}")

class Teacher(Person):
    """老师"""

    def __init__(self, name, age, title):
        super().__init__(name, age)
        self.title = title
    
    def teach(self, course_name):
        print(f"{self.name}{self.title}正在讲授{course_name}")

stu1 = Student("孙悟空", 2026)
stu2 = Student("猪八戒", 1800)
tea1 = Teacher("唐三藏", 800, "和尚")
stu1.eat()
stu2.sleep()
tea1.eat()
stu1.study("紧箍咒")
tea1.teach("紧箍咒")
stu2.study("七十二变")