"""
    if elif else
"""
height = float(input("身高(cm)："))
weight = float(input("体重(kg)："))
bmi = weight / (height / 100) ** 2
print(f"bmi = {bmi}")

if bmi < 18.5:
    print("偏瘦")
elif bmi < 24:
    print("正常")
else:
    print("偏胖")

"""
    match case
"""

status_code = int(input("响应状态码："))
match status_code:
    case 400: description = 'Bad Request'
    case 401: description = 'Unauthorized'
    case 403: description = 'Forbidden'
    case 404: description = 'Not Found'
    case 405: description = 'Method Not Allowed'
    case 418: description = 'I am a teapot'
    case 429: description = 'Too many requests'
    case _: description = 'Unknown Status Code'     # _ 起到通配符的作用，case _ 只能放到最后
print('状态码描述:', description)


status_code = int(input('响应状态码: '))
match status_code:
    case 400 | 405: description = 'Invalid Request'
    case 401 | 403 | 404: description = 'Not Allowed'
    case 418: description = 'I am a teapot'
    case 429: description = 'Too many requests'
    case _: description = 'Unknown Status Code'
print('状态码描述:', description)




"""
    for 循环
"""
# 从1到100的偶数求和
total = 0
for i in range(2, 101, 2):
    total += i
print(total)
print(sum(range(2, 101, 2)))


"""
    while 循环
"""
# 从1到100的偶数求和
total = 0
i = 2
while True:
    total += i
    i += 2
    if i > 100:
        break
print(total)

total = 0
for i in range(1, 101):
    if i % 2 != 0:
        continue
    total += i
print(total)


"""
    打印乘法口诀表
"""
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f'{i}×{j}={i * j}', end='\t')
    print()


"""
    玩家第一次摇骰子如果摇出了 7 点或 11 点，玩家胜；
    玩家第一次如果摇出 2 点、3 点或 12 点，庄家胜；
    玩家如果摇出其他点数则游戏继续，玩家重新摇骰子，如果玩家摇出了 7 点，庄家胜；
    如果玩家摇出了第一次摇的点数，玩家胜；其他点数玩家继续摇骰子，直到分出胜负。

    为了增加代码的趣味性，我们设定游戏开始时玩家有 1000 元的赌注，每局游戏开始之前，玩家先下注，
    如果玩家获胜就可以获得对应下注金额的奖励，如果庄家获胜，玩家就会输掉自己下注的金额。游戏结束的条件是玩家破产（输光所有的赌注）。
"""