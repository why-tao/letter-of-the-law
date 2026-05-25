'''
    Python语言中的运算符

按照运算符的优先级从高到低

[]、[:]                                                             索引、切片
**                                                                  幂
~、+、-                                                             按位取反、正好、符号
*、/、%、//                                                         乘、除、模、整除
+、-                                                                加、减
>>、<<                                                              右移、左移
&                                                                   按位与
^、|                                                                按位异或、按位或
<=、<、>、>=                                                        小于等于、小于、大于、大于等于
==、!=                                                              等于、不等于
is、is not                                                          身份运算符
in、not in                                                          成员运算符
not、or、and                                                        逻辑运算符
=、+=、-=、*=、/=、%=、//=、**=、&=、|=、^=、>>=、<<=                 复制运算符


如果搞不清楚一个表达式中运算符的优先级，可以使用圆括号（小括号）来确保运算的执行顺序
'''


print(321 + 12)     # 加法运算，输出333
print(321 - 12)     # 减法运算，输出309
print(321 * 12)     # 乘法运算，输出3852
print(321 / 12)     # 除法运算，输出26.75
print(321 // 12)    # 整除运算，输出26
print(321 % 12)     # 求模运算，输出9
print(321 ** 12)    # 求幂运算，输出1196906950228928915420617322241


# 算术运算的优先级
print(2 + 3 * 5)           # 17
print((2 + 3) * 5)         # 25
print((2 + 3) * 5 ** 2)    # 125
print(((2 + 3) * 5) ** 2)  # 625


# 赋值运算符和复合赋值运算符

a = 10
b = 3
a += b        # 相当于：a = a + b
a *= a + 2    # 相当于：a = a * (a + 2)
print(a)      # 大家算一下这里会输出什么？ a = 13 * 15 = 195


# 海象运算符

# SyntaxError: invalid syntax
# print((a = 10))
# 海象运算符
print((a := 10))  # 10
print(a)          # 10


# 比较运算符和逻辑运算符的使用
flag0 = 1 == 1
flag1 = 3 > 2
flag2 = 2 < 1
flag3 = flag1 and flag2
flag4 = flag1 or flag2
flag5 = not flag0
print('flag0 =', flag0)     # flag0 = True
print('flag1 =', flag1)     # flag1 = True
print('flag2 =', flag2)     # flag2 = False
print('flag3 =', flag3)     # flag3 = False
print('flag4 =', flag4)     # flag4 = True
print('flag5 =', flag5)     # flag5 = False
print(flag1 and not flag2)  # True
print(1 > 2 or 2 == 3)      # False


# 将华氏温度转换为摄氏温度

f = float(input('请输入华氏温度: '))
c = (f - 32) / 1.8
print('%.1f华氏度 = %.1f摄氏度' % (f, c))   # %.1f 一位浮点数，%d int类型，%s str类型
print(f"{f:.1f}华氏度 = {c}摄氏度")     # {f:.1f} 和 {c:.1f} 也可以看成{f}和{c}


# 输入半径计算圆的周长和面积
import math

# 方法一
radius = float(input('请输入圆的半径: '))
perimeter = 2 * 3.1416 * radius
area = 3.1416 * radius * radius
print('面积: %.2f' % area)
print("周长：%.2f" % perimeter)


# 方法二
perimeter = 2 * math.pi * radius
area = math.pi * radius ** 2
print(f'面积: {area = :.2f}')
print(f"周长：{perimeter = :.2f}")



# 输入年份，闰年输出True，平年输出False

year = int(input('请输入年份: '))
is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0
print(f'{is_leap = }')