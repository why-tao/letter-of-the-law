"""
    CSV(Comma Separated Values) 全称逗号分隔值文件是一种简单、通用的文件格式，被广泛的应用于应用程序(数据库、电子表格等)数据的导入和导出以及异构系统之间的数据交换。

    1.纯文本，使用某种字符集(如ASCII、Unicode、GB2312)
    2.又一条条的记录组成(典型的是每行与一条记录)
    3.每条记录被分隔符(如逗号、分号、制表符等)分隔为字段(列)
    4.每条记录都有同样的字段序列

"""

import csv
import random

file = './Python/Other/scores.csv'
with open(file, 'w') as f:
    # writer = csv.writer(f, delimiter='|', quoting=csv.QUOTE_ALL)      # delimiter 指定分隔符；quoting 包围的方式；quotechar 包围值的字符（默认双引号）
    writer = csv.writer(f)      
    writer.writerow(['姓名','语文','数学','英语'])
    names = ['关羽','张飞','赵云','马超','黄忠']
    for name in names:
        scores = [random.randrange(50, 101) for i in range(3)]
        scores.insert(0, name)
        writer.writerow(scores )

"""
    从csv文件读取数据


"""

with open(file, 'r') as f:
    reader = csv.reader(f, delimiter='|')
    for data_list in reader:
        print(reader.line_num, end='\t')
        for elem in data_list:
            print(elem, end='\t') 
        print()

"""
    pandas库是Python数据分析的神器之一。pandas中封装了名为read_csv和to_csv的函数用来读写CSV文件，其中read_csv会将读取到的数据变成一个DataFrame对象，
    而DataFrame就是pandas库中最重要的类型，它封装了一系列用于数据处理的方法（清洗、转换、聚合等）；而to_csv会将DataFrame对象中的数据写入CSV文件，完成数据的持久化。
"""