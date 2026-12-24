---
title: 第 17 章 大数据定制篇 Shell 编程
excerpt: Linux 课程第 17 章：大数据定制篇 Shell 编程。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 17 章 大数据定制篇 Shell 编程

## 17.1 为什么要学习 Shell 编程

1) Linux 运维工程师在进行服务器集群管理时，需要编写 Shell 程序来进行服务器管理。
2) 对于 JavaEE 和 Python 程序员来说，工作的需要，会要求编写一些 Shell 脚本进行程序或服务器的维护，比如编写一个定时备份数据库的脚本。
3) 对于大数据程序员来说，需要编写 Shell 程序来管理集群。

## 17.2 Shell 是什么

![Shell 与内核、硬件、外层应用程序的关系示意图](./images/ch17-001.png)

Shell 是一个命令行解释器，它为用户提供了一个向 Linux 内核发送请求以便运行程序的界面系统级程序，用户可以用 Shell 来启动、挂起、停止甚至是编写一些程序。

## 17.3 Shell 编程快速入门：Shell 脚本的执行方式

### 17.3.1 脚本格式要求

1) 脚本以 `#!/bin/bash` 开头。
2) 脚本需要有可执行权限。

### 17.3.2 编写第一个 Shell 脚本

需求说明：创建一个 Shell 脚本，输出 `hello world`。

```bash
#!/bin/bash
echo "hello,world!"
```

### 17.3.3 脚本的常用执行方式

**方式 1（输入脚本的绝对路径或相对路径）**

1) 首先要赋予 `helloworld.sh` 脚本 `+x` 权限；
2) 执行脚本。

```bash
[root@hadoop1 shell]# chmod 744 helloworld.sh
[root@hadoop1 shell]# ./helloworld.sh
hello,world!
[root@hadoop1 shell]#
```

**方式 2（`sh + 脚本`，不推荐）**

不用赋予脚本 `+x` 权限，直接执行即可。

```bash
[root@hadoop1 shell]# sh /root/shell/helloworld.sh
hello,world!
[root@hadoop1 shell]#
```

## 17.4 Shell 的变量

### 17.4.1 Shell 变量的介绍

1) Linux Shell 中的变量分为系统变量和用户自定义变量。
2) 系统变量：`$HOME`、`$PWD`、`$SHELL`、`$USER` 等，例如 `echo $HOME`。

```bash
[root@hadoop1 shell]# echo "PATH=$PATH"
[root@hadoop1 shell]# echo "user=$USER"
```

3) 显示当前 Shell 中所有变量：`set`。

### 17.4.2 Shell 变量的定义

基本语法：

1) 定义变量：`变量=值`
2) 撤销变量：`unset 变量`
3) 声明静态变量：`readonly 变量`（注意：不能 `unset`）

快速入门：

案例 1：定义变量 A；案例 2：撤销变量 A。

```bash
[root@hadoop1 shell]# A=100
[root@hadoop1 shell]# echo $A
100
[root@hadoop1 shell]# unset A
[root@hadoop1 shell]# echo $A

[root@hadoop1 shell]#
```

案例 3：声明静态变量 `B=2`，不能 `unset`。

```bash
[root@hadoop1 shell]# readonly B=2
[root@hadoop1 shell]# echo $B
2
[root@hadoop1 shell]# unset B
```

案例 4：可把变量提升为全局环境变量，供其他 Shell 程序使用（见 17.5 节）。

### 17.4.3 定义变量的规则

1) 变量名称可以由字母、数字和下划线组成，但是不能以数字开头。
2) 等号两侧不能有空格。
3) 变量名称一般习惯为大写。

### 17.4.4 将命令的返回值赋给变量（重点）

1) `A=\`ls -la\``：使用反引号，运行里面的命令，并把结果返回给变量 A。
2) `A=$(ls -la)`：等价于反引号。

```bash
RESULT=`ls -l /home`
echo $RESULT
MY_DATE=$(date)
echo "date=$MY_DATE"
```

## 17.5 设置环境变量

### 17.5.1 基本语法

1) `export 变量名=变量值`：将 Shell 变量输出为环境变量。
2) `source 配置文件`：让修改后的配置信息立即生效。
3) `echo $变量名`：查询环境变量的值。

![环境变量生效机制示意图：/etc/profile 中的 TOMCAT_HOME 供 myshell.sh 使用，需 source /etc/profile 或重启用户](./images/ch17-009.png)

### 17.5.2 快速入门

1) 在 `/etc/profile` 文件中定义 `TOMCAT_HOME` 环境变量：

```bash
#定义自己的环境变量
TOMCAT_HOME=/opt/tomcat
export TOMCAT_HOME
```

2) 查看环境变量 `TOMCAT_HOME` 的值：

```bash
echo $TOMCAT_HOME
```

3) 在另外一个 Shell 程序中使用 `TOMCAT_HOME`：

```bash
#!/bin/bash
#使用我们自定义的环境变量
echo "tomcat_home=$TOMCAT_HOME"
```

注意：在输出 `TOMCAT_HOME` 环境变量前，需要让其生效：

```bash
source /etc/profile
```

## 17.6 位置参数变量

### 17.6.1 介绍

当我们执行一个 Shell 脚本时，如果希望获取到命令行的参数信息，就可以使用位置参数变量。比如 `./myshell.sh 100 200`，可以在 `myshell.sh` 脚本中获取到参数信息。

### 17.6.2 基本语法

| 变量 | 功能描述 |
| --- | --- |
| `$n` | n 为数字，`$0` 代表命令本身，`$1`-`$9` 代表第 1 到第 9 个参数，10 以上的参数需用大括号包含，如 `${10}` |
| `$*` | 代表命令行中所有的参数，把所有的参数看成一个整体 |
| `$@` | 也代表命令行中所有的参数，不过把每个参数区分对待 |
| `$#` | 代表命令行中所有参数的个数 |

### 17.6.3 位置参数变量应用实例

案例：编写一个 Shell 脚本 `positionPara.sh`，在脚本中获取命令行的各个参数信息。

```bash
#!/bin/bash
#获取到各个参数
echo "$0 $1 $2"
echo "$*"
echo "$@"
echo "参数个数=$#"
```

执行结果：

```bash
[root@hadoop1 shell]# ./positionPara.sh 30 60
30 60
30 60
参数个数=2
[root@hadoop1 shell]#
```

## 17.7 预定义变量

### 17.7.1 基本介绍

就是 Shell 设计者事先已经定义好的变量，可以直接在 Shell 脚本中使用。

### 17.7.2 基本语法

| 变量 | 功能描述 |
| --- | --- |
| `$$` | 当前进程的进程号（PID） |
| `$!` | 后台运行的最后一个进程的进程号（PID） |
| `$?` | 最后一次执行的命令的返回状态：值为 0 证明上一个命令正确执行；为非 0（具体数值由命令决定）则证明上一个命令执行不正确 |

### 17.7.3 应用实例

在一个 Shell 脚本中简单使用一下预定义变量：

```bash
#!/bin/bash
echo "当前的进程号=$$"
#后台的方式运行 myShell.sh
./myShell.sh &
echo "最后的进程的号=$!"
echo "执行的值=$?"
```

## 17.8 运算符

### 17.8.1 基本介绍

学习如何在 Shell 中进行各种运算操作。

### 17.8.2 基本语法

1) `"$((运算式))"` 或 `"$[运算式]"`
2) `expr m + n`（注意 `expr` 运算符间要有空格）
3) `expr m - n`
4) `expr \*`, `/`, `%`：乘、除、取余

### 17.8.3 应用实例

案例 1：计算 `(2+3)*4` 的值。

1) `$((运算式))`：

```bash
RESULT1=$(((2+3)*4))
echo "result1=$RESULT1"
```

2) `$[运算式]`（推荐）：

```bash
RESULT2=$[(2+3)*4]
echo "result2=$RESULT2"
```

3) `expr`：

```bash
TEMP=`expr 2 + 3`
RESULT3=`expr $TEMP \* 4`
echo "result3=$RESULT3"
```

案例 2：求出命令行的两个参数（整数）的和。

```bash
#求出两个参数的和
SUM=$[$1+$2]
echo "SUM=$SUM"
```

## 17.9 条件判断

### 17.9.1 基本语法

`[ condition ]`（注意 condition 前后要有空格）；非空返回 true，可使用 `$?` 验证（0 为 true，>1 为 false）。

### 17.9.2 应用实例

```bash
[ atguigu ]   # 返回 true
[]            # 返回 false
[ condition ] && echo OK || echo notok   # 条件满足，执行后面的语句
```

### 17.9.3 常用判断条件

1) 两个整数的比较（以及字符串比较）：

| 操作符 | 说明 |
| --- | --- |
| `=` | 字符串比较 |
| `-lt` | 小于 |
| `-le` | 小于等于 |
| `-eq` | 等于 |
| `-gt` | 大于 |
| `-ge` | 大于等于 |
| `-ne` | 不等于 |

2) 按照文件权限进行判断：

| 操作符 | 说明 |
| --- | --- |
| `-r` | 有读的权限，如 `[ -r 文件 ]` |
| `-w` | 有写的权限 |
| `-x` | 有执行的权限 |

3) 按照文件类型进行判断：

| 操作符 | 说明 |
| --- | --- |
| `-f` | 文件存在并且是一个常规的文件 |
| `-e` | 文件存在 |
| `-d` | 文件存在并是一个目录 |

### 17.9.4 应用实例

案例 1："ok" 是否等于 "ok"（截图中的判断为 `[ "ok100" = "ok" ]`）：

```bash
if [ "ok100" = "ok" ]
then
    echo "equal"
fi
```

案例 2：23 是否大于等于 22（截图中的判断为 `[ 23 -gt 22 ]`）：

```bash
if [ 23 -gt 22 ]
then
    echo "大于"
fi
```

案例 3：`/root/shell/aa.txt` 文件是否存在：

```bash
if [ -e /root/shell/aa.txt ]
then
    echo "存在"
fi
```

## 17.10 流程控制

### 17.10.1 if 判断

基本语法：

```bash
if [ 条件判断式 ]; then
    程序
fi
```

或者：

```bash
if [ 条件判断式 ]
then
    程序
elif [ 条件判断式 ]
then
    程序
fi
```

注意事项：1) `[ 条件判断式 ]` 中括号和条件判断式之间必须有空格；2) 推荐使用第二种方式。

应用实例：如果输入的参数大于等于 60，则输出「及格了」，如果小于 60，则输出「不及格」。

```bash
#!/bin/bash
#案例：如果输入的参数，大于等于60，则输出"及格了"，如果小于60，则输出"不及格"
if [ $1 -ge 60 ]
then
    echo "及格了"
elif [ $1 -lt 60 ]
then
    echo "不及格"
fi
```

### 17.10.2 case 语句

基本语法：

```bash
case $变量名 in
"值1")
    如果变量的值等于值1，则执行程序1
    ;;
"值2")
    如果变量的值等于值2，则执行程序2
    ;;
...省略其他分支...
*)
    如果变量的值都不是以上的值，则执行此程序
    ;;
esac
```

应用实例：当命令行参数是 1 时输出「周一」，是 2 时输出「周二」，其他情况输出「other」。

```bash
#!/bin/bash
#案例1：当命令行参数是1时，输出"周一"，是2时，就输出"周二"，其它情况输出"other"
case $1 in
"1")
    echo "周一"
    ;;
"2")
    echo "周二"
    ;;
*)
    echo "other"
    ;;
esac
```

### 17.10.3 for 循环

基本语法 1：

```bash
for 变量 in 值1 值2 值3...
do
    程序
done
```

应用实例：打印命令行输入的参数（会使用到 `$*`、`$@`）。

```bash
#!/bin/bash
#案例1：打印命令行输入的参数【会使用到$* $@】
#使用$*
for i in "$*"
do
    echo "the num is $i"
done
echo "======================================"
#使用$@
for j in "$@"
do
    echo "the num is $j"
done
```

基本语法 2：

```bash
for (( 初始值; 循环控制条件; 变量变化 ))
do
    程序
done
```

应用实例：从 1 加到 100 的值输出显示。

```bash
#!/bin/bash
#案例1：从1加到100的值输出显示
#定义一个变量SUM
SUM=0
for ((i=1; i<=100; i++))
do
    SUM=$[$SUM+$i]
done
echo "sum=$SUM"
```

### 17.10.4 while 循环

基本语法：

```bash
while [ 条件判断式 ]
do
    程序
done
```

应用实例：从命令行输入一个数 n，统计从 `1+..+n` 的值是多少。

```bash
#!/bin/bash
#案例1：从命令行输入一个数n，统计从1+..+n的值是多少？
SUM=0
i=0
while [ $i -le $1 ]
do
    SUM=$[$SUM+$i]
    i=$[$i+1]
done
echo "sum=$SUM"
```

## 17.11 read 读取控制台输入

### 17.11.1 基本语法

`read(选项)(参数)`

选项：

- `-p`：指定读取值时的提示符；
- `-t`：指定读取值时等待的时间（秒），如果没有在指定的时间内输入，就不再等待了。

参数：

- 变量：指定读取值的变量名。

### 17.11.2 应用实例

案例 1：读取控制台输入一个 num 值；案例 2：读取控制台输入一个 num 值，在 10 秒内输入。

```bash
#!/bin/bash
#案例1：读取控制台输入一个num值
read -p "请输入一个数num1=" NUM1
echo "你输入的值是num1=$NUM1"

#案例2：读取控制台输入一个num值，在10秒内输入
read -t 10 -p "请输入一个数num2=" NUM2
echo "你输入的值是num2=$NUM2"
```

## 17.12 函数

### 17.12.1 函数介绍

Shell 编程和其他编程语言一样，有系统函数，也可以自定义函数。系统函数中，这里介绍两个。

### 17.12.2 系统函数

**basename 基本语法**

功能：返回完整路径最后 `/` 的部分，常用于获取文件名。

```bash
basename [pathname] [suffix]
basename [string] [suffix]
```

功能描述：`basename` 命令会删掉所有的前缀包括最后一个 `/` 字符，然后将字符串显示出来。选项 `suffix` 为后缀，如果指定了 `suffix`，`basename` 会将 `pathname` 或 `string` 中的 `suffix` 去掉。

**dirname 基本语法**

功能：返回完整路径最后 `/` 的前面的部分，常用于返回路径部分。

```bash
dirname 文件绝对路径
```

功能描述：从给定的包含绝对路径的文件名中去除文件名（非目录的部分），然后返回剩下的路径（目录的部分）。

### 17.12.3 应用实例

案例 1：返回 `/home/aaa/test.txt` 的 `test.txt` 部分：

```bash
[root@hadoop1 shell]# basename /home/aaa/test.txt
test.txt
[root@hadoop1 shell]# basename /home/aaa/test.txt .txt
test
[root@hadoop1 shell]#
```

案例 2：返回 `/home/aaa/test.txt` 的 `/home/aaa` 部分：

```bash
[root@hadoop1 shell]# dirname /home/aaa/test.txt
/home/aaa
[root@hadoop1 shell]# dirname /home/aaa/ccc/jj/ooo/test.txt
/home/aaa/ccc/jj/ooo
[root@hadoop1 shell]#
```

### 17.12.4 自定义函数

基本语法：

```bash
[ function ] funname[()]
{
    Action;
    [return int;]
}
```

调用直接写函数名：`funname [值]`。

应用实例：计算输入两个参数的和（`read`），`getSum`：

```bash
#!/bin/bash
#案例1：计算输入两个参数的和（read），getSum
function getSum() {
    SUM=$[$n1+$n2]
    echo "和是=$SUM"
}
read -p "请输入第一个数n1" n1
read -p "请输入第二个数n2" n2
#调用getSum
getSum $n1 $n2
```

## 17.13 Shell 编程综合案例

需求分析：

1) 每天凌晨 2:10 备份数据库 `atguiguDB` 到 `/data/backup/db`。
2) 备份开始和备份结束能够给出相应的提示信息。
3) 备份后的文件要求以备份时间为文件名，并打包成 `.tar.gz` 的形式，比如 `2018-03-12_230201.tar.gz`。
4) 在备份的同时，检查是否有 10 天前备份的数据库文件，如果有就将其删除。

思路分析：

![定时备份思路示意图：crond 定时调用 /usr/sbin/mysql_db_backup.sh，将 atguiguDB 备份到 /data/backup/db](./images/ch17-031.jpeg)

代码实现（`/usr/sbin/mysql_db_backup.sh`，脚本前部定义备份目录 `BACKUP` 与备份时间 `DATETIME`）：

```bash
echo "=======开始备份======="
echo "======备份的路径是 $BACKUP/$DATETIME.tar.gz"

#主机
HOST=localhost
#用户名
DB_USER=root
#密码
DB_PWD=root
#备份数据库名
DATABASE=atguiguDB
#创建备份的路径
#如果备份的路径文件夹存在，就使用，否则就创建
[ ! -d "$BACKUP/$DATETIME" ] && mkdir -p "$BACKUP/$DATETIME"
#执行mysql的备份数据库的指令
mysqldump -u${DB_USER} -p${DB_PWD} --host=$HOST $DATABASE | gzip > $BACKUP/$DATETIME/$DATETIME.sql.gz
#打包备份文件
cd $BACKUP
tar -zcvf $DATETIME.tar.gz $DATETIME
#删除临时目录
rm -rf $BACKUP/$DATETIME

#删除10天前的备份文件
find $BACKUP -mtime +10 -name "*.tar.gz" -exec rm -rf {} \;
echo "======备份文件成功========"
```

在 crontab 中配置定时任务（脚本位置 `/usr/sbin/mysql_db_backup.sh`）：

```bash
10 2 * * * /usr/sbin/mysql_db_backup.sh
```
