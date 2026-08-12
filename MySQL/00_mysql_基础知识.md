# 关系型数据库

## 关系型数据库概述

1. 数据持久化：将数据库保存到能够长久保存数据的存储介质中，在掉电的情况下数据也不会丢失。
2. 数据库发展史：网状数据库、层次数据库、关系型数据库、NoSQL数据库、NewSQL数据库。
3. 关系数据库特点。

    - 理论基础：**关系代数**（集合论、一阶谓词、关系运算）
    - 具体表象：用**二维表**（有行和列）组织数据
    - 编程语言：**结构化查询语言**（SQL）
      - DDL：数据定义语言
      - DML：数据操作语言
      - DCT：数据控制语言
      - TCL：事务控制语言

4. ER模型（实体关系模型）和概念模型图

    ER模型，全称 **实体关系模型**（Entity-Relationship Model），是概念数据模型的高层描述方式。

    - 实体：矩形框
    - 属性：椭圆框
    - 关系：菱形框
    - 重数：1:1（一对一）/ 1:N（一对多）/ M:M（多对多）

5. 关系数据库产品
    
    - Oracle：目前世界上使用最为广泛的数据库管理系统，作为一个通用的数据库系统，它具有完整的数据管理功能；作为一个关系数据库，它是一个完备关系的产品；作为分布式数据库，它实现了分布式处理的功能。在Oracle较新的版本中，还引入了多承租方架构，使用改架构可轻松部署和管理数据库云。
    - DB2：IBM公司开发的、主要运行于 Unix（包括 IBM 自家的 AIX）、Linux、以及 Windows 服务器版等系统的关系数据库产品。DB2 历史悠久且被认为是最早使用 SQL 的数据库产品，它拥有较为强大的商业智能功能。
    - SQL Server：由 Microsoft 开发和推广的关系型数据库产品，最初适用于中小企业的数据管理，但是近年来它的应用范围有所扩展，部分大企业甚至是跨国公司也开始基于它来构建自己的数据管理系统。
    - MySQL：MySQL 是开放源代码的，任何人都可以在 GPL（General Public License）的许可下下载并根据个性化的需要对其进行修改。MySQL 因为其速度、可靠性和适应性而备受关注。
    - PostgreSQL：在 BSD 许可证下发行的开放源代码的关系数据库产品。

### MySQL 基本命令

#### 查看命令

1. 查看所有数据库

    ```mysql
    show database;
    ```

2. 查看所有字符集

    ```mysql
    show character set;
    ```

3. 查看所有的排序规则

    ```mysql
    show collation;
    ```

4. 查看所有的引擎

    ```mysql
    show engines;
    ```

5. 查看所有日志文件

    ```mysql
    show binary logs;
    ```

6. 查看数据库下所有表

    ```mysql
    show tables;
    ```

#### 获取帮助

在MySQL命令行工具中，可以使用`help`命令或`?`来获取帮助，如下所示。

1. 查看`show`命令的帮助：`? show`
2. 查看有哪些帮助内容：`? contents`
3. 获取函数的帮助：`? functions`
4. 获取数据类型的帮助：`? data types`

#### 其他命令

1. 新建/重建服务器链接：`connect` / `resetconnection`
2. 清空当前输入：`\c`。在输入错误时，可以以及使用 `\c` 清空当前输入并重新开始
3. 修改终止符（定界符）：`delimiter`。默认的终止符是`;`，可以使用该命令修改成其他的字符，例如修改为`$`符号，可以用`delimiter $`命令。
4. 打开系统默认编辑器：`edit`。编辑完成保存关闭之后，命令行会自动执行编辑的内容。
5. 查看服务器状态：`status`
6. 修改默认提示符：`prompt`
7. 执行系统命令：`system`。可以将系统命令跟在`system`命令的后面执行，`system`命令也可以缩写成`\!`
8. 执行SQL文件：`source`。`source`命令后面跟SQL文件路径
9. 重定向输出：`tee` / `notee`。可以将命令的输出重定向到指定的文件中。
10. 切换数据库：`use`
11. 显示警告信息：`warnings`
12. 退出命令行：`quit`或`exit`

## SQL详解之DDL

编程语言：**结构化查询语言**（SQL）

- DDL：数据定义语言，主要用于创建、删除、修改数据库中的对象，比如创建、删除和修改二维表，核心的关键字是`create`、`drop`、`alter`。
- DML：数据操作语言，主要负责数据的插入、删除、更新和查询，关键字包括`insert`、`delete`、`update`和`select`。
- DCT：数据控制语言，用于授权和召回权限，核心关键词是`grant`和`revoke`。
- TCL：事务控制语言，通常用于事务控制。

> [!NOTE] 说明
> SQL是不区分大小写的语言，一般情况下我们建议将关键字大写，其他部分小写。

### 建库建表

下面我们来实现一个非常简单的学校选课系统的数据库。我们将数据库命名为school，四个关键的实体分别是学院、老师、学生和课程，其中，学生跟学院是从属关系，这个关系从数量上来讲是多对一关系，因为一个学院可以有多名学生，而一个学生通常只属于一个学院；同理，老师跟学院的从属关系也是多对一关系。一名老师可以讲授多门课程，一门课程如果只有一个授课老师的话，那么课程跟老师也是多对一关系；如果允许多个老师合作讲授一门课程，那么课程和老师就是多对多关系。简单起见，我们将课程和老师设计为多对一关系。学生和课程是典型的多对多关系，因为一个学生可以选择多门课程，一门课程也可以被多个学生选择，而关系型数据库需要借助中间表才能维持维持两个实体的多对多关系。最终，我们的学校选课系统一共有五张表，分别是学院表（tb_college）、学生表（tb_student）、教师表（tb_teacher）、课程表（tb_course）和选课记录表（tb_record），其中选课记录表就是维持学生跟课程多对多关系的中间表。

```SQL
-- 如果存在名为school的数据库就删除它
DROP DATABASE IF EXISTS `school`;

-- 创建名为school的数据库并设置默认的字符集和排序方式
CREATE DATABASE `school` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

-- 切换到school数据库上下文环境
USE `school`;

-- 创建学院表
CREATE TABLE `tb_college`
(
`col_id`    int unsigned AUTO_INCREMENT      COMMENT '编号',
`col_name`  varchar(50)  NOT NULL            COMMENT '名称',
`col_intro` varchar(500) NOT NULL DEFAULT '' COMMENT '介绍',
PRIMARY KEY (`col_id`)
);

-- 创建学生表
CREATE TABLE `tb_student`
(
`stu_id`    int unsigned NOT NULL           COMMENT '学号',
`stu_name`  varchar(20)  NOT NULL           COMMENT '姓名',
`stu_sex`   boolean      NOT NULL DEFAULT 1 COMMENT '性别',
`stu_birth` date         NOT NULL           COMMENT '出生日期',
`stu_addr`  varchar(255) DEFAULT ''         COMMENT '籍贯',
`col_id`    int unsigned NOT NULL           COMMENT '所属学院',
PRIMARY KEY (`stu_id`),
CONSTRAINT `fk_student_col_id` FOREIGN KEY (`col_id`) REFERENCES `tb_college` (`col_id`)
);

-- 创建教师表
CREATE TABLE `tb_teacher`
(
`tea_id`    int unsigned NOT NULL                COMMENT '工号',
`tea_name`  varchar(20)  NOT NULL                COMMENT '姓名',
`tea_title` varchar(10)  NOT NULL DEFAULT '助教' COMMENT '职称',
`col_id`    int unsigned NOT NULL                COMMENT '所属学院',
PRIMARY KEY (`tea_id`),
CONSTRAINT `fk_teacher_col_id` FOREIGN KEY (`col_id`) REFERENCES `tb_college` (`col_id`)
);

-- 创建课程表
CREATE TABLE `tb_course`
(
`cou_id`     int unsigned NOT NULL COMMENT '编号',
`cou_name`   varchar(50)  NOT NULL COMMENT '名称',
`cou_credit` int          NOT NULL COMMENT '学分',
`tea_id`     int unsigned NOT NULL COMMENT '授课老师',
PRIMARY KEY (`cou_id`),
CONSTRAINT `fk_course_tea_id` FOREIGN KEY (`tea_id`) REFERENCES `tb_teacher` (`tea_id`)
);

-- 创建选课记录表
CREATE TABLE `tb_record`
(
`rec_id`   bigint unsigned AUTO_INCREMENT COMMENT '选课记录号',
`stu_id`   int unsigned    NOT NULL       COMMENT '学号',
`cou_id`   int unsigned    NOT NULL       COMMENT '课程编号',
`sel_date` date            NOT NULL       COMMENT '选课日期',
`score`    decimal(4,1)                   COMMENT '考试成绩',
PRIMARY KEY (`rec_id`),
CONSTRAINT `fk_record_stu_id` FOREIGN KEY (`stu_id`) REFERENCES `tb_student` (`stu_id`),
CONSTRAINT `fk_record_cou_id` FOREIGN KEY (`cou_id`) REFERENCES `tb_course` (`cou_id`),
CONSTRAINT `uk_record_stu_cou` UNIQUE (`stu_id`, `cou_id`)
);
```

- 上面SQL中的数据库名、表名、字段名都被反引号（`）包裹起来，反引号并不是必须的，但是却可以解决表名、字段名等跟SQL关键字（SQL中有特殊含义的单词）冲突的问题。
- 创建数据库时，我们通过 `default character set utfmb4` 指定了数据库默认使用的字符集为 `utf8mb4` (最大`4`字节的`utf-8`编码)，我们推荐使用该字符集，他也是MySQL 8.x 默认使用的字符集，因为它能够支持国际化编码，还可以存储 Emoji 字符。可以通过下面命令查看MySQL支持的字符集以及默认的排序规则。
 
```sql
show character set;
```

如果要设置MySQL服务启动时默认使用的字符集，可以修改MySQL的配置并添加以下内容。

```sql
[mysqld]
character-set-server=utf8
```

- 创建和删除数据库时，关键字`database`也可以替换为`schema`，二者作用相同。
- 关键字
  - 建表语句中的`not null`是非空约束，它限定了字段不能为空；
  - `default`用于字段指定默认值，称为默认值约束；
  - `primary key`是主键约束，它设定了能够唯一确定一条记录的列，也确保了每条记录都是独一无二的，因为主键不允许重复；
  - `foreign key`是外键约束，它维持了两张表的参照完整性，举个例子，由于学生表中为`col_id`字段添加了外键约束，限定其必须引用（`references`）学院表中的`col_id`，因此学生表中的学院编号必须来自于学院表中的学院编号，不能随意为该字段赋值。
  - 如果需要给主键约束、外键约束等起名字，可以使用`constriant`关键字并在后面跟上约束的名字。
- 建表语句中的`comment`关键字用来给列和表添加注释，增强代码的可读性和可维护性。
- 在创建表的时候，可以自行选择底层的存储引擎。MySQL支持多种存储引擎，可以通过`show engines`命令进行查看。MySQL 5.5以后的版本默认使用的存储引擎是InnoDB，它是我们推荐大家使用的存储引擎（因为更适合当下互联网应用对高并发、性能以及事物支持方面的需求），为了SQL语句的向下兼容性，我们可以在建表语句结束处右圆括号的后面通过`engine=innodb`来指定使用InnoDB存储引擎。

```sql
show engines\G;
```

> [!NOTE] 说明
> 上面的 \G 是为了换一种输出方式，在命令行客户端中，如果表的字段很多一行显示不完，就会导致输出的内容看起来非常不舒服，使用 \G 可以将记录的每个列以独占整行的的方式输出，这种输出方式在命令行客户端中看起来会舒服很多。

下面的表格对MySQL几种常用的数据引擎进行了简单的对比。

| 特性         | InnoDB       | MRG_MYISAM | MEMORY | MyISAM |
| ------------ | ------------ | ---------- | ------ | ------ |
| 存储限制     | 有           | 没有       | 有     | 有     |
| 事务         | 支持         |            |        |        |
| 锁机制       | 行锁         | 表锁       | 表锁   | 表锁   |
| B树索引      | 支持         | 支持       | 支持   | 支持   |
| 哈希索引     |              |            | 支持   |        |
| 全文检索     | 支持（5.6+） |            |        | 支持   |
| 集群索引     | 支持         |            |        |        |
| 数据缓存     | 支持         |            | 支持   |        |
| 索引缓存     | 支持         | 支持       | 支持   | 支持   |
| 数据可压缩   |              |            |        | 支持   |
| 内存使用     | 高           | 低         | 中     | 低     |
| 存储空间使用 | 高           | 低         |        | 低     |
| 批量插入性能 | 低           | 高         | 高     | 高     |
| 是否支持外键 | 支持         |            |        |        |

通过上面的比较我们可以了解到，InnoDB是唯一能够支持外键、事物以及行锁的存储引擎，所以我们之前说他更适合互联网应用，而且在将新版本的MySQL中，它是默认使用的存储引擎。

- 在定义表结构为每个字段选择数据类型时，如果不清楚哪个数据类型更合适，可以通过MySQL的帮助系统来了解每种数据类型的特性、数据的长度和精度等相关信息。

```sql
? data types
```

> [!NOTE] 说明
> 在 MySQLWorkbench 中，不能使用`?`获取帮助，要使用对应的命令`help`。

获取`varchar`类型的帮助：

```sql
? varchar
```

- 在数据类型的选择上，保存字符串数据通常都使用 VARCHAR 和 CHAR 两种类型，前者通常称为变长字符串，而后者通常称为定长字符串；对于 InnoDB 存储引擎，行存储格式没有区分固定长度和可变长度列，因此 VARCHAR 类型和 CHAR 类型没有本质区别，后者不一定比前者性能更好。
- 如果要保存的很大字符串，可以使用 TEXT 类型；如果要保存很大的字节串，可以使用 BLOB（二进制大对象）类型。在 MySQL 中，TEXT 和 BLOB又分别包括 TEXT、MEDIUMTEXT、LONGTEXT 和 BLOB、MEDIUMBLOB、LONGBLOB 三种不同的类型，它们主要的区别在于存储数据的最大大小不同。
- 保存浮点数可以用 FLOAT 或 DOUBLE 类型，FLOAT 已经不推荐使用了，而且在 MySQL 后续的版本中可能会被移除掉。
- 而保存定点数应该使用 DECIMAL 类型，它可以指定小数点前后有效数字的位数。
- 如果要保存时间日期，DATETIME 类型优于 TIMESTAMP 类型，因为前者能表示的时间日期范围更大，后者底层其实就是一个整数，记录了指定的日期时间和 1970-01-01 00:00:00 相差多少个毫秒，该类型在 2038-01-19 03:14:07 之后就会溢出。

对于自增字段 AUTO_INCREMENT，如果使用 MySQL 5.x 版本要注意自增字段的回溯问题，当然这个问题在 MySQL 8.x 中已经得到了很好的解决，当然，MySQL 8.x 还有很多其他的好处，不管是功能还是性能上都有很多的优化和调整，因此强烈推荐大家使用 MySQL 8.x 版本。对于高并发访问数据库的场景，AUTO_INCREMENT 不仅存在性能上的问题，还可能在多机结构上产生重复的 ID 值，在这种场景下，使用分布式 ID 生成算法（SnowFlake、TinyID等）才是最好的选择，有兴趣的读者可以自行研究。

### 删除表和修改表
