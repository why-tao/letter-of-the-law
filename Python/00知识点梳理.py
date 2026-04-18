# add = lambda x, y: x + y
# print(add(2, 3))


# greet = lambda: "Hello World!"
# print(greet())


# add = lambda x, y: x + y
# print(add(2, 3))

# # 没有参数的labmda
# greet = lambda: "Hello World!"
# print(greet())

# # 带条件表达式的lambda
# max_val = lambda a, b: a if a > b else b
# print(max_val(10, 20))

# # lambda在 map 中使用
# numbers = [1, 2, 3, 4, 5]
# squared = list(map(lambda x: x**2, numbers))
# print(squared)

# numbers = [1, 2, 3, 4, 5, 6]
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# print(even_numbers)

# students = [
#     {"name": "Alice", "score": 20}, 
#     {"name": "Bob", "score": 22},
#     {"name": "Charlie", "score": 23}
# ]
# sorted_students = sorted(students, key=lambda student: student["score"], reverse=True)
# print(sorted_students)

# squares = [x**2 for x in range(1, 6)]
# print(squares)

# even_squares = [x for x in range(10) if x % 2 == 0]
# print(even_squares)

# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# flattened = [num for row in matrix for num in row]
# print(flattened)

# filtered = [num for row in matrix for num in row if num % 2 == 0]
# print(filtered)

# words = ['apple', 'banana', 'cherry']
# lengths = [len(word) for word in words]
# print(lengths)

# def count_up(n):
#     i = 0
#     while i < n:
#         yield i
#         i += 1

# for num in count_up(5):
#     print(num)
# print(list(count_up(5)))

# def my_decorator(func):
#     def wrapper():
#         print("Before the function call.")
#         result = func()
#         print("After the function call.")
#         return result
#     return wrapper

# @my_decorator
# def say_hello():
#     print("Hello!")

# say_hello()


# # 异常处理
# try:
#     result = 10 / 0
# except ZeroDivisionError as e:
#     print("Exception message:", e)
# else:
#     print("Result:", result)


# import math
# from datetime import datetime

# print(math.sqrt(16))
# print(datetime.now())


# # 面向对象

# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
    
#     def bark(self):
#         print(f"{self.name}今年{self.age}岁了，想出门的时候就会汪汪汪！")

# my_dog = Dog("Bug", 3)
# my_dog.bark()


# # 继承
# class Animal:
#     def __init__(self, type, name, age):
#         self.type = type
#         self.name = name
#         self.age = age
    
#     def sleep(self):
#         print(f"{self.type}在睡觉。")

# class Cat(Animal):
#     def speak(self):
#         print(f"{self.name}是{self.age}岁的{self.type}，喜欢喵喵叫！")

# cat = Cat("猫", "小白", 2)
# cat.speak()
# cat.sleep()

# # 多态：不同类使用同名方法，行为不同

# class Dog():
#     def __init__(self, type, name, age):
#         self.type = type
#         self.name = name
#         self.age = age

#     def speak(self):
#         print(f"{self.name}是{self.age}岁的{self.type}，喜欢汪汪叫！")

# class Cat(Animal):
    
#     def speak(self):
#         print(f"{self.name}是{self.age}岁的{self.type}，喜欢喵喵叫！")

# for animal in [Dog("狗", "旺财", 3), Cat("猫", "小白", 2)]:
#     animal.speak()


# import os

# print(os.getcwd())
# print(os.listdir())
# os.makedirs("new_directory", exist_ok=True) # 新建目录
# os.rmdir("new_directory") # 删除目录

# import sys

# print(sys.platform)
# print(sys.version)

# import re

# text = "abcde1234fghi567jklmn"
# match = re.search(r"\d+", text)
# print(match.group())

# import json

# data = {
#     "name": "Alice",
#     "age": 30,
#     "city": "New York"
# }

# json_string = json.dumps(data)
# print(json_string, type(json_string))

# with open(r"M:\\Users\\wwx1276593\\GitCode\\TW\\Python\\00知识点梳理.md", "r", encoding="utf-8") as file:
#     content = file.read()
#     print(content)

# with open(r"M:\\Users\\wwx1276593\\GitCode\\TW\\Python\\00知识点梳理.md", "a", encoding="utf-8") as file:
#     file.write("### 2.迭代器与生成器")


# # 可迭代对象（Iterable）是指可以返回一个迭代器的对象，如list、str、dict、tuple、set等。
# # 迭代器（Iterator）是一个实现了迭代协议的对象，包含 __iter__() 和 __next__() 方法。
# nums = [1, 2, 3]
# it = iter(nums)     # 将一个可迭代对象（如列表）转换为迭代器对象，即创建迭代器

# while True:
#     try:
#         print(next(it))     # 从迭代器中逐个取元素，如果没有下一个项目会抛出“StopIteration”异常
#         # print(next(it))
#         # print(next(it))
#         # print(next(it))
#     except StopIteration:
#         break

# # for循环本质上是通过iter()和next()来实现的
# for item in nums:
#     print(item)

# # 等价于

# my_iter = iter(nums)
# while True:
#     try:
#         print(next(my_iter))
#     except StopIteration:
#         break

# class MyNumbers:
#     def __iter__(self):
#         self.n = 1
#         return self

#     def __next__(self):
#         if self.n <= 5:
#             result = self.n
#             self.n += 1
#             return result
#         else:
#             raise StopIteration

# myclass = MyNumbers()
# myiter = iter(myclass)

# while True:
#     try:
#         print(next(myiter))
#     except StopIteration:
#         break

# # 生成器

# # 生成器表达式: 与列表推导式类似，但使用圆括号而不是括号
# gen = (x * x for x in range(5))

# for num in gen:
#     print(num)

# # 使用 yield 关键字定义生成器函数
# def count_up_to(n):
#     i = 1
#     while i <= n:
#         yield i
#         i += 1

# gen1 = count_up_to(5)

# for num in gen1:
#     print(num)

# def simple_generator():
#     yield 1
#     yield 2
#     yield 3

# gen = simple_generator()
# print(next(gen))  # 输出生成器对象
# print(next(gen))
# print(next(gen))

# def fibonacci():
#     a, b = 0, 1
#     while True:
#         yield a
#         a, b = b, a + b

# # 使用生成器生成前10个斐波那契数
# for i, num  in enumerate(fibonacci()):
#     if i >= 10:
#         break
#     print(num)


# l = [5, 3, 2, 6, 9]
# for index, num in enumerate(l):
#     print(f"索引: {index}, 值: {num}")

# # 装饰器

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("开始执行")
#         result = func(*args, **kwargs)
#         print("结束执行")
#         return result
#     return wrapper

# @my_decorator
# def add(a, b):
#     return a + b

# print(add(3, 5))

# def outer(x):
#     def inner(y):
#         return x + y
#     return inner

# add_five = outer(5)
# print(add_five(10))     # add_five是inner函数，相当于inner(10)，故y=10
