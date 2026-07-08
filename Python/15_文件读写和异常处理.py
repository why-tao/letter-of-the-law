"""
    对数据进行持久化的场景，所谓的持久化是指将数据从无法长久保存数据的存储介质（通常是内存）转移到可以长久保存数据的存储介质（通常是硬盘）中。
    实现数据持久化最直接简单的方式就是通过文件系统将数据保存到文件中。

    计算机的文件系统是一种存储和组织九三级数据的方法，它使得对数据的访问和查找变得容易，
    文件系统使用文件和树型目录的抽象逻辑概念代替了硬盘、光盘、闪存等物理设备的数据块概念，
    用户使用文件系统来保存数据时，不必关心数据实际保存在硬盘的哪个数据块上，只需要记住这个文件的路径和文件名。
    在写入新数据之前，永不不必关心硬盘上的哪个数据块没有被使用，硬盘上的存储空间管理（分配和释放）功能由文件系统自动完成，用户只需要几注数据被写入到了哪个文件中。


    打开和关闭文件

        使用 Python 内置的 open 函数来打开文件，在使用 open 函数时，可以通过函数的参数指定文件名、操作模式和字符编码等信息，接下来就可以对文件进行读写操作了。

        'r': 读取（默认）
        'w': 写入（会先截断之前的内容）
        'x': 写入，如果文件已经存在会产生异常
        'a': 追加，将内容写入到已有文件的末尾
        'b': 二进制模式
        't': 文本模式（默认）
        '+': 更新（既可以读又可以写）

        使用 open 函数打开文件成功后会返回一个文件对象，通过这个对象，我们就可以实现对文件的读写操作
        如果打开失败， open 函数会引发异常。如果要关闭打开的文件,可以是使用文件对象的close方法,在结束文件操作时释放掉这个文件

    读写文本文件

        用 open 函数打开文件时，需要指定文件名并将文件的操作模式设置为 'r', 如果不指定，默认值也是'r';
        如果需要指定字符编码，可以传入 encoding 参数，如果不指定，默认值是 None, 那么在读取文件时使用的是操作系统默认的编码。

        上下文管理器语法

    异常处理机制

        使用 Python 的异常机制对可能在运行时发生状况的代码进行适当的处理。
        Python中和异常相关的关键字有五个,分别是 try、except、else、finally和raise

        try 后面的 except 语句不是必须的，finally语句也不是必须的，但是二者必须要有一个；
        except语句可以有一个或多个，多个except会按照书写的顺序依次匹配指定的异常，如果异常已经处理就不会进入后续的except语句；
        except语句中还可以通过元组同时指定多个异常类型进行描述；
        except 语句后如果不指定异常类型，则默认捕获所有异常；
        捕获异常后可以使用raise要再次抛出，但是不建议捕获并抛出同一个异常；
        不建议在不清楚逻辑的情况下捕获所有异常，这可能会掩盖程序中严重的问题


        不要使用异常机制来处理正常业务逻辑或控制程序流程，即不要滥用异常机制

"""

with open(r'M:\\Users\\wwx1276593\\GitCode\\Enhance\\Python\\Other\\file1.txt', 'r', encoding='utf-8') as f:
    # print(f.read())       # 读取全部文件
    # for line in f:
    #     print(line, end='')     # 逐行读取

    lines = f.readlines()       # 将文件按行读取到一个列表容器中
    for line in lines:
        print(line, end='')

file = None
try:
    with open (r'M:\\Users\\wwx1276593\\GitCode\\Enhance\\Python\\Other\\file1.txt', 'a', encoding='utf-8') as f1:
        f1.write('\n标题：《致橡树》')
        f1.write('\n作者：舒婷')
        f1.write('\n时间：1977年3月')
except FileNotFoundError:
    print('无法打开指定文件！')
except LookupError:
    print('指定了未知的编码！')
except UnicodeDecodeError:
    print('读取文件时解码错误！')
else:       # try 中的代码没有出现异常时会执行，而且else中的代码不会再进行异常捕获
    pass
finally:    # 总是执行代码块；调用了sys模块的exit函数终止python程序，finally块中的代码块任然会被执行（因为exit函数的本质是引发了 SystemExit 异常）
    pass 

"""
    Python中所有的异常都是 BaseException 的子类型，他有四个直接子类，分别是：SystemExit、KeyboardInterrupt、GeneratorExit和Exception。
    其中，SystemExit 表示解释器请求退出，KeyboardInterrupt是用户中断程序执行（按下Ctrl+C），GeneratorExit表示生成器发生异常通知退出，
    Exception类，是常规异常类型的父类型，很多的异常都是直接或简介的继承自 Exception 类。
    如果Python内置的异常类型不能满足应用程序的需要，我们可以自定义异常类型，而自定义的异常类型也应该直接或间接继承自 Exception 类，当然还可以更具需要重写或添加方法

    在Python中，可以使用 raise 关键字来引发异常（抛出异常对象），而调用者可以通过 try……except……结构来捕获并处理异常。
    例如在函数中，当函数的执行条件不满足时，可以使用抛出异常的方式来告知调用者问题的所在，而调用者可以通过捕获处理异常来使得代码从异常中回复。

BaseException
 +-- SystemExit
 +-- KeyboardInterrupt
 +-- GeneratorExit
 +-- Exception
      +-- StopIteration
      +-- StopAsyncIteration
      +-- ArithmeticError
      |    +-- FloatingPointError
      |    +-- OverflowError
      |    +-- ZeroDivisionError
      +-- AssertionError
      +-- AttributeError
      +-- BufferError
      +-- EOFError
      +-- ImportError
      |    +-- ModuleNotFoundError
      +-- LookupError
      |    +-- IndexError
      |    +-- KeyError
      +-- MemoryError
      +-- NameError
      |    +-- UnboundLocalError
      +-- OSError
      |    +-- BlockingIOError
      |    +-- ChildProcessError
      |    +-- ConnectionError
      |    |    +-- BrokenPipeError
      |    |    +-- ConnectionAbortedError
      |    |    +-- ConnectionRefusedError
      |    |    +-- ConnectionResetError
      |    +-- FileExistsError
      |    +-- FileNotFoundError
      |    +-- InterruptedError
      |    +-- IsADirectoryError
      |    +-- NotADirectoryError
      |    +-- PermissionError
      |    +-- ProcessLookupError
      |    +-- TimeoutError
      +-- ReferenceError
      +-- RuntimeError
      |    +-- NotImplementedError
      |    +-- RecursionError
      +-- SyntaxError
      |    +-- IndentationError
      |         +-- TabError
      +-- SystemError
      +-- TypeError
      +-- ValueError
      |    +-- UnicodeError
      |         +-- UnicodeDecodeError
      |         +-- UnicodeEncodeError
      |         +-- UnicodeTranslateError
      +-- Warning
           +-- DeprecationWarning
           +-- PendingDeprecationWarning
           +-- RuntimeWarning
           +-- SyntaxWarning
           +-- UserWarning
           +-- FutureWarning
           +-- ImportWarning
           +-- UnicodeWarning
           +-- BytesWarning
           +-- ResourceWarning
"""

class InputError(ValueError):
    """自定义异常类型"""
    pass

def fac(num):
    """求阶乘"""
    if num < 0:
        raise InputError('只能计算非负整数的阶乘')
    if num in (0, 1):
        return 1
    return num * fac(num - 1)

flag = True
while flag:
    num = int(input('n = '))
    try:
        print(f'{num} != {fac(num)}')
        flag = False
    except InputError as err:
        print(err)

"""
    读写二进制文件

        在使用 open 函数打开文件时，如果要进行读操作，操作模式是'rb',如果要进行写操作,操作模式是'wb'。
        读写文本文件时,read方法的返回值以及write方法的参数是str对象(字符串),
        而读写二进制文件时,read方法的返回值以及write方法的参数是bytes-like对象(字符串)。
"""
try:
    with open('guido.jpg', 'rb') as file1:
        data = file1.read()
    with open('吉多.jpg', 'wb') as file2:
        file2.write(data)
except FileNotFoundError:
    print('指定文件无发打开')
except IOError:
    print('读写文件时出现错误')
print('程序执行结束')

"""
    如果要复制的图片文件很大，一次将文件内容直接读入内存中可能会造成造成非常大的内存开销，为了减少对内存的占用，
    可以为read方法传入size参数来指定每次读取的字节数，通过循环读取和写入的方式来完成上面的操作
"""
try:
    with open('guido.jpg', 'rb') as file1, open('吉多.jpg', 'wb') as file2:
        data = file1.read(512)
        while data:
            file2.write(data)
            data = file1.read()
except FileNotFoundError:
    print('指定的文件无法打开')
except IOError:
    print('读写文件时出现错误')
print('程序执行结束')