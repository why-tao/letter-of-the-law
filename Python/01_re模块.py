import re


# match()
pattern = r"hello"
result = re.match(pattern, "hello world")
print(result.group())       # hello

result = re.match(pattern, "world hello")
print(result)       # None

# search()
pattern = r"world"
result = re.search(pattern, "hello world")
print(result.group())       # world

result = re.search(pattern, "world hello")
print(result.group())       # world

# findall()
pattern = r"\d+"
result = re.findall(pattern, "abc123def456ghi789")
print(result)       # ['123', '456', '789']

# finditer()
pattern = r"\d+"
result = re.finditer(pattern, "abc123def456ghi789")
for match in result:
    print(match.group())   # 123 456 789

# sub()
pattern = r"\d+"
result = re.sub(pattern, "*", "abc123def456ghi789")     # 将所有数字替换为*
print(result)       # abc*def*ghi*

# split()
pattern = r"\d+"
result = re.split(pattern, "abc123def456ghi789jkl")        # 根据数字进行分割，返回一个列表
print(result)       # ['abc', 'def', 'ghi', 'jkl']

# compile()
pattern = r"\d+"
regex = re.compile(pattern)
result = regex.findall("abc123def456ghi789")
print(result)       # ['123', '456', '789']

# 验证邮箱地址
# pattern = r"^[\w\d.+-]+@[\w\d\-]+\.[\w\d\-.]+$"
pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
email = "123test@exam66ple.com.cn"
result = re.match(pattern, email)
print(result.group())       # 123test@exam66ple.com.cn

emails = re.findall(pattern, email)
for e in emails:
    print(e)

# 提取URL
text = "请访问我们的官方网站：https://www.example.com 或 http://example.org"
pattern = r"https?://\S+"
urls = re.findall(pattern, text)
print(urls)

# 提取日期
text = "重要会议时间：2023-09-15下午02:00"
pattern = r"\d{4}-\d{2}-\d{2}"
dates = re.findall(pattern, text)
print(dates)

# 提取HTML标签内容
html = "<div class='container'><p>Hello,\nWorld!</p></div>"
pattern = r"<div class='container'><p>(.*?)</p></div>"
content = re.search(pattern, html, re.DOTALL).group(1)      # re.DOTALL 匹配换行符
print(content)

# 匹配特定格式的电话号码

pattern = r"(\d{3})-(\d{4})-(\d{4})"      # 此处需要加3对()，不然就只会有group(1)
phone = "123-4567-8910"
result = re.match(pattern, phone)
print(result.group())       # 123-4567-8910

if result:
    print("匹配成功")
    print("区号：", result.group(1))
    print("前四位：", result.group(2))
    print("后四位：", result.group(3))
else:
    print("匹配失败")

# 分组和命名分组
pattern = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
date = "2026-04-03"
match = re.match(pattern, date)
if match:
    print("年份：", match.group("year"))
    print("月份：", match.group("month"))
    print("日期：", match.group("day"))

# 非贪婪匹配
text = "<div>hello</div><div>world</div>"
pattern = r"<div>(.*?)</div>"        # 贪婪匹配会输出：['hello</div><div>world']
matches = re.findall(pattern, text)
print(matches)       # ['hello', 'world'] 

# 转义字符
pattern = r"\$100"
text = "这个商品的价格是$100"
match = re.search(pattern, text)
if match:
    print("匹配成功", match.group())
else:
    print("匹配失败")

# 使用`re.IGNORECASE`忽略大小写
pattern = r"hello"
text = "Hello, World!"
match = re.search(pattern, text, re.IGNORECASE)
if match:
    print("匹配成功", match.group())
else:
    print("匹配失败")

# 使用`re.MULTILINE`多行匹配
text = """Hello, World!
Python!
Regex!"""
pattern = r"^Python!$"
match = re.search(pattern, text, re.MULTILINE)      # 不加 re.MULTILINE 参数，只有第一行会被匹配，输出：匹配失败
if match:
    print("匹配成功", match.group())
else:
    print("匹配失败")


# 使用`re.DOTALL`匹配换行符
text = """Hello, World!
Python!
Regex!"""
pattern = r"^Hello.*$"
match = re.search(pattern, text, re.DOTALL)
if match:
    print("匹配成功", match.group())
else:
    print("匹配失败")


text = "hello, world! this is a test."
pattern = r"\b\w+\b"        # \b 表示单词边界，和`^`、`$`不同，`^`和`$`分别表示字符串的开始和结束，而`\b`表示单词的边界，可以匹配单词的开头或结尾。
words = re.findall(pattern, text)
print(words)       # ['hello', 'world', 'this', 'is', 'a', 'test']

# 提取IP地址
text = "服务器地址是 192.168.1.1 和-10.0.0.1"   # 使用\b，ip地址前后要有“空格”、“-”等特殊符号才可以
pattern = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
ips = re.findall(pattern, text)
print(ips)       # ['192.168.1.1', '10.0.0.1']

# 提取文本中的所有邮箱
text = "联系邮箱是 test@example.com 和 test2@example.com"
pattern = r"[a-zA-Z0-9_+-.]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
emails = re.findall(pattern, text)
print(emails)       # ['test@example.com', 'test2@example.com']

# 提取文本中的所有URL
text = "请访问我们的官方网站：https://www.example.com 或 http://example.org"
pattern = r"https?://\S+"
urls = re.findall(pattern, text)
print(urls)

pattern = r"(\d{3})-(\d{4})-(\d{4})"
print(re.compile(pattern, re.DEBUG))