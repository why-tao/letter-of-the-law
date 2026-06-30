"""
    替换
        list[index] = "新的元素"
        使用索引找到对应元素，并重新赋值就可以改变对应位置的元素
    添加
        list.append("需要增加的元素")
        list.insert(index, "需要增加的元素")
    删除
        list.remove("需要删除的元素")
        list.pop(index)
        list.clear()
        del list[index]
    索引
        索引位置: list.index("需要查找的元素", start_index可选)
        计数: list.count("需要查找的元素")
    排序
        list.sort()     # 在直接原列表上进行修改并返回；只适用于列表
        list.reverse()  # 元素反转

        sorted(list, key=None, reverse=True)   # 返回一个新列表，不改变原列表；适用于所有可迭代对象

    列表生成式
        [i for i in range(1, 100) if i % 3 == 0 or i % 5 == 0]
        [i ** 2 for i in items]
        [i for i in items if i > 50]

    列表的嵌套
        list[index][index]
"""
import random

scores = [[random.randrange(60, 101) for _ in range(3)] for _ in range(5)]
# print(scores)

# items = []
# for i in range(1, 100):
#     if i % 3 == 0 or i % 5 == 0:
#         items.append(i)
# print(items)

# items2 = [i ** 2 for i in items]
# # print(items2)

# items3 = [i for i in items if i > 50]
# print(items3)

# print([i for i in range(1, 100) if i % 3 == 0 or i % 5 == 0])

# import random

# counters = [0] * 6
# print(counters)
# for _ in range(6000):
#     face = random.randrange(1, 7)
#     counters[face - 1] += 1
# for face in range(1, 7):
#     print(f"Face {face}: {counters[face - 1]}")



languages = ['Python', 'Java', 'C++','Python', 'Kotlin']
# 逆序
# l = languages[::-1]
# print(l)
# languages.sort()
# print(languages)
# languages.reverse()
# print(languages)
# l1 = sorted(languages, key=str.lower, reverse=True)  # 按照字母顺序排序，忽略大小写，逆序
# print(l1)

# 添加
# languages.append('JavaScript')  # 添加到末尾
# languages.insert(1, "SQL")  # 添加到指定位置

# ['Python', 'SQL', 'Java', 'C++', 'Kotlin', 'JavaScript']

# 删除
# if "Java" in languages:
#     languages.remove("Java")
# if "Kotlin" in languages:
#     languages.remove("Kotlin")
# print(languages)  # ['Python', 'SQL', 'C++', 'JavaScript']

# temp = languages.pop(1)
# print(temp)
# print(languages)  # ['Python', 'C++', 'JavaScript']
# languages.append(temp)
# print(languages)  # ['Python', 'C++', 'JavaScript', 'SQL']
# languages.clear()
# print(languages)  # []

# if "Python" in languages:
#     languages.remove("Python")

# del languages[3]  # 删除指定位置的元素
# print(languages)  # ['Python', 'SQL', 'C++', 'JavaScript']

# red_balls = list(range(1, 34))
# selected_balls = []

# for i in range(6):
#     index = random.randrange(len(red_balls))
#     selected_balls.append(red_balls.pop(index))
# selected_balls.sort()

# for ball in selected_balls:
#     print(f'\033[031m{ball:0>2d}\033[0m', end=' ')

# blue_ball = random.randrange(1, 17)
# print(f'\n\033[034m{blue_ball:0>2d}\033[0m')

# n = int(input("生成几注号码: "))
# redballs = [i for i in range(1, 34)]
# blueballs = [i for i in range(1, 17)]

# for i in range(n):
#     selectedballs = random.sample(redballs, 6)
#     for ball in selectedballs:
#         print(f'\033[031m{ball:0>2d}\033[0m', end=' ')

#     blueball = random.choice(blueballs)
#     print(f'\n\033[034m{blueball:0>2d}\033[0m')

from rich.console import Console
from rich.table import Table

# 生成控制台
console = Console()

n = int(input("生成几注号码: "))
redballs = [i for i in range(1, 34)]
blueballs = [i for i in range(1, 17)]

# 创建表格并添加表头
table = Table(title="双色球号码", show_header=True, header_style="bold magenta")
table.add_column("注号", style="bold green")
table.add_column("红球", style="bold red")
table.add_column("蓝球", style="bold blue")

for i in range(n):
    selectedballs = random.sample(redballs, 6)
    selectedballs.sort()
    blueball = random.choice(blueballs)

    table.add_row(f"{i + 1}", " ".join(f"{ball:0>2d}" for ball in selectedballs), f"{blueball:0>2d}")

console.print(table)