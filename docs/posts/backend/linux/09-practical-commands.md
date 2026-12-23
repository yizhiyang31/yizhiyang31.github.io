---
title: 第 9 章 实操篇实用指令
excerpt: Linux 课程第 9 章：实操篇实用指令。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 9 章 实操篇实用指令

## 9.1 指定运行级别

运行级别说明：  
0 ：关机  
1 ：单用户【找回丢失密码】  
2：多用户状态没有网络服务  
3：多用户状态有网络服务  
4：系统未使用保留给用户  
5：图形界面  
6：系统重启  
常用运行级别是3 和5 ，要修改默认的运行级别可改文件 /`etc/inittab` 的`id:5:initdefault:`这一行中的数字  
运行级别的示意图：  
![Linux 系统运行级别示意图](./images/linux_p50_img1-beautified.drawio.svg)

## 9.2 切换到指定运行级别的指令

### 9.2.1基本语法

```bash
init [012356]
```

![设置默认运行级别 · /etc/inittab](./images/linux_p51_initdefault-beautified.drawio.svg)
  

### 9.2.2应用实例

案例1：通过`init` 来切换不同的运行级别，比如动5->3 ，然后关机  
```bash
init 3
init 5
init 0
```

### 9.2.3面试题

如何找回root 密码，如果我们不小心，忘记root 密码，怎么找回。  
思路：进入到单用户模式，然后修改root 密码。因为进入单用户模式，root 不需要密码就可以登录。  

开机->在引导时输入回车键-> 看到一个界面输入`e -`> 看到一个新的界面，选中第二行（编辑  
内核）在输入e-> 在这行最后输入 1 ,再输入回车键->再次输入b ,这时就会进入到单用户模式。  
这时，我们就进入到单用户模式，使用`passwd` 指令来修改root 密码。  
### 9.2.4课堂练习:

1) 假设我们的root 密码忘记了，请问如何找回密码  
2) 请设置我们的运行级别，linux 运行后，直接进入到命令行界面，即进入到3 运行级别  
```bash
vim /etc/inittab
```

将 `id:5:initdefault:`这一行中的数字, 5 这个数字改成对应的运行级别即可。  
## 9.3 帮助指令

### 9.3.1介绍

当我们对某个指令不熟悉时，我们可以使用Linux 提供的帮助指令来了解这个指令的使用方法。  
### 9.3.2man 获得帮助信息

- 基本语法  
`man` [命令或配置文件]（功能描述：获得帮助信息）  
- 应用实例  
案例：查看ls 命令的帮助信息  
执行 `man ls` 后，终端会分页展示 ls 的手册页（NAME、SYNOPSIS、DESCRIPTION、OPTIONS、FILES 等章节），截图中的内容如下：  
```bash
[root@hadoop1 ~]# man ls
```

说明：`man` 用于查询命令或配置文件的在线手册，内容较长时按 `空格` 向下翻页、按 `q` 退出。

### 9.3.3help 指令

- 基本语法  

`help` 命令（功能描述：获得shell 内置命令的帮助信息）  
- 应用实例  
案例：查看`cd` 命令的帮助信息  
`help` 用于查看 shell 内置命令的帮助信息，执行 `help cd` 的输出如下（截图右侧与底部被裁切）：  
```bash
[root@hadoop1 ~]# help cd
cd: cd [-L|-P] [dir]
    Change the shell working directory.

    Change the current directory to DIR.  The def…
    HOME shell variable
```

说明：`help` 只能查询 shell 内置命令，`cd` 的用法、参数说明由 bash 直接内置输出。

### 9.3.4当一个指令不熟悉如何学习的建议

百度帮助更直, 虽然上面两个都可以来获取指令帮助，但是需要英语功底，如果英语不太好的，我还是推荐大家  
直接百度靠谱。`ifconfig`  
![第 53 页图片 2](./images/linux_p53_img2.jpeg)

## 9.4 文件目录类

### 9.4.1pwd 指令

- 基本语法  
`pwd` (功能描述：显示当前工作目录的绝对路径)  
- 应用实例  
案例：显示当前工作目录的绝对路径  
![第 54 页图片 1](./images/linux_p54_img1.jpeg)


### 9.4.2ls 指令

- 基本语法  
ls [选项] [目录或是文件]  
- 常用选项  
  - a ：显示当前目录所有的文件和目录，包括隐藏的。  
  - l ：以列表的方式显示信息  
- 应用实例  
案例:查看当前目录的所有内容信息  
![第 54 页图片 2](./images/linux_p54_img2.jpeg)

![第 55 页图片 1](./images/linux_p55_img1.jpeg)


### 9.4.3cd 指令

- 基本语法  
`cd` [参数] (功能描述：切换到指定目录)  
- 常用参数  
绝对路径和相对路径  
如何理解绝对路径和相对路径：  
![绝对路径与相对路径 · cd 指令](./images/linux_p55_img2-beautified.drawio.svg)

`cd` ~ 或者`cd` ：回到自己的家目录  
`cd ..` 回到当前目录的上一级目录  
- 应用实例  
案例1：使用绝对路径切换到root 目录  

```bash
cd /root
```

案例2: 使用相对路径到/root 目录  
这里我们需要知道该用户目录在哪个目录下，才能写出这个指令，假设在/`usr/lib`  
```bash
cd ../../root
```

案例3：表示回到当前目录的上一级目录  
```bash
cd ..
```

案例4：回到家目录  
```bash
cd
cd ~
```

### 9.4.4mkdir 指令

`mkdir` 指令用于创建目录(`make directory`)  
- 基本语法  
`mkdir` [选项] 要创建的目录  
- 常用选项  
-p ：创建多级目录  
- 应用实例  
案例1:创建一个目录/`home/dog`  
![第 56 页图片 1](./images/linux_p56_img1.jpeg)

案例2:创建多级目录/`home/animal/tiger`  

![第 57 页图片 1](./images/linux_p57_img1.jpeg)
  

### 9.4.5rmdir 指令

- 介绍  
`rmdir` 指令删除空目录  
- 基本语法  
`rmdir` [选项] 要删除的空目录  
- 应用实例  
案例1:删除一个目录/`home/dog`  
使用 `rmdir` 删除空目录，执行后无任何输出表示删除成功：  
```bash
[root@hadoop1 animal]# rmdir /home/dog
[root@hadoop1 animal]#
[root@hadoop1 animal]# cd /home/
[root@hadoop1 home]# ls
animal  hello  tiger  xf  xm  zwj
```

说明：`rmdir` 删除空目录后没有任何输出即表示成功，随后 `ls` 中已不再出现 `dog`。

- 使用细节  
`rmdir` 删除的是空目录，如果目录下有内容时无法删除的。  
提示：如果需要删除非空目录，需要使用 `rm -rf` 要删除的目录  
![第 57 页图片 3](./images/linux_p57_img3.jpeg)
  

### 9.4.6touch 指令

`touch` 指令创建空文件  
- 基本语法  
`touch` 文件名称  
- 应用实例  
案例1: 创建一个空文件hello.txt  
![第 58 页图片 1](./images/linux_p58_img1.jpeg)

![第 58 页图片 2](./images/linux_p58_img2.jpeg)
  

### 9.4.7cp 指令[重要]

`cp` 指令拷贝文件到指定目录  
- 基本语法  
`cp` [选项] `source dest`  
- 常用选项  
-r ：递归复制整个文件夹  
- 应用实例  
案例1: 将/`home/aaa.txt` 拷贝到 /`home/bbb` 目录下[拷贝单个文件]  

![第 59 页图片 1](./images/linux_p59_img1.jpeg)

案例2: 递归复制整个文件夹，举例  
将/`home/test` 整个目录拷贝到/`home/zwj` 目录  
![第 59 页图片 2](./images/linux_p59_img2.jpeg)

- 使用细节  
强制覆盖不提示的方法：\`cp`  
![第 59 页图片 3](./images/linux_p59_img3.jpeg)
  

技术小技巧：  
可以通过上下箭头的键，调出原来使用过的指令。  

### 9.4.8rm 指令

`rm` 指令移除【删除】文件或目录  
- 基本语法  
`rm` [选项] 要删除的文件或目录  
- 常用选项  
-r ：递归删除整个文件夹  
-f ：强制删除不提示  
- 应用实例  
案例1: 将/`home/aaa.txt` 删除  
![第 60 页图片 1](./images/linux_p60_img1.jpeg)

案例2: 递归删除整个文件夹/`home/bbb`  
![第 60 页图片 2](./images/linux_p60_img2.jpeg)


- 使用细节  
强制删除不提示的方法：带上-f 参数即可  
![第 60 页图片 3](./images/linux_p60_img3.jpeg)


### 9.4.9mv 指令

`mv` 移动文件与目录或重命名  
- 基本语法  
`mv oldNameFile newNameFile` (功能描述：重命名)  
`mv /temp/movefile /targetFolder` (功能描述：移动文件)  
- 应用实例  
案例1: 将/`home/aaa.txt` 文件重新命名为pig.txt  
![第 61 页图片 1](./images/linux_p61_img1.jpeg)

案例2:将/`home/pig.txt` 文件移动到/root 目录下  
![第 61 页图片 2](./images/linux_p61_img2.jpeg)


### 9.4.10 cat 指令

`cat` 查看文件内容，是以只读的方式打开。  
- 基本语法  
`cat` [选项] 要查看的文件  
- 常用选项  
-n ：显示行号  

- 应用实例  
案例1: /`etc/profile` 文件内容，并显示行号  
![第 62 页图片 1](./images/linux_p62_img1.jpeg)

- 使用细节  
`cat` 只能浏览文件，而不能修改文件，为了浏览方便，一般会带上 管道命令| `more`  
`cat` 文件名| `more` [分页浏览]  
### 9.4.11 more 指令

`more` 指令是一个基于`VI` 编辑器的文本过滤器，它以全屏幕的方式按页显示文本文件的内容。`more`  
指令中内置了若干快捷键，详见操作说明  
- 基本语法  
`more` 要查看的文件  
- 操作说明  
- 应用实例  
案例: 采用`more` 查看文件  
```bash
/etc/profile
```

使用 `more` 打开 `/etc/profile`，进入全屏分页浏览界面（底部显示阅读进度百分比，按 `q` 退出），截图中的内容如下（左侧被裁切）：  
```bash
...usr/bin/id ]; then
[root@hadoop1 ~]#
[root@hadoop1 ~]# more /etc/profile
```

说明：`more` 会把文件内容按页送入屏幕，便于查看长文件；用 `空格` 翻页、`q` 退出。

快捷键一栏  

| 操作 | 功能说明 |
| --- | --- |
| 空格键（space） | 代表向下翻一页 |
| Enter | 代表向下翻「一行」 |
| q | 代表立刻离开 more，不再显示该文件内容 |
| Ctrl+F | 向下滚动一屏 |
| Ctrl+B | 返回上一屏 |
| = | 输出当前行的行号 |
| :f | 输出文件名和当前行的行号 |

说明：以上为 `more` 内置的常用快捷键，按 `q` 随时退出分页浏览。

### 9.4.12 less 指令

`less` 指令用来分屏查看文件内容，它的功能与`more` 指令类似，但是比`more` 指令更加强大，支持各种显示终端。`less` 指令在显示文件内容时，并不是一次将整个文件加载之后才显示，而是根据显示需要加载内容，对于显示大型文件具有较高的效率。  
- 基本语法  
`less` 要查看的文件  
- 操作说明  
- 应用实例  
案例: 采用`less` 查看一个大文件文件/`opt/`金庸-射雕英雄传txt 精校版.txt  
![第 63 页图片 2](./images/linux_p63_img2.jpeg)


快捷键  

| 操作 | 功能说明 |
| --- | --- |
| 空格键 | 向下翻动一页 |
| [pagedown] | 向下翻动一页 |
| [pageup] | 向上翻动一页 |
| /字串 | 向下搜寻「字串」的功能；n: 向下查找；N: 向上查找 |
| ?字串 | 向上搜寻「字串」的功能；n: 向上查找；N: 向下查找 |
| q | 离开 less 这个程序 |

说明：以上为 `less` 的常用快捷键，其中 `/` 与 `?` 支持向下、向上查找关键字。

### 9.4.13 > 指令和 >> 指令

介绍  
\> 指令和>> 指令  
\> 输出重定向: 会将原来的文件的内容覆盖  
\>> 追加：不会覆盖原来文件的内容，而是追加到文件的尾部。  
- 基本语法  
1) `ls -l` >文件 （功能描述：列表的内容写入文件a.txt 中（覆盖写））  
![第 64 页图片 2](./images/linux_p64_img2.jpeg)

说明：`ls -l` > a.txt , 将`ls -l` 的显示的内容覆盖写入到a.txt 文件，如果该文件不存在，就创建该文  
件。  

2) `ls -al` >>文件 （功能描述：列表的内容追加到文件aa.txt 的末尾）  
![第 65 页图片 1](./images/linux_p65_img1.jpeg)

3) `cat` 文件1 > 文件2 （功能描述：将文件1 的内容覆盖到文件2）  
![第 65 页图片 2](./images/linux_p65_img2.jpeg)

4) `echo` "内容" >> 文件  
- 应用实例  
案例1: 将/home 目录下的文件列表写入到/`home/info.txt` 中  
![第 65 页图片 3](./images/linux_p65_img3.jpeg)

案例2: 将当前日历信息追加到 /`home/mycal` 文件中[提示`cal` ]  

```bash
[root@hadoop1 home]#
[root@hadoop1 home]# cal >> /home/mycal
```

说明：`>>` 为追加输出，把 `cal` 生成的日历信息追加到 `/home/mycal` 文件末尾，不会覆盖原有内容。

### 9.4.14 echo 指令

`echo` 输出内容到控制台。  
- 基本语法  
`echo` [选项] [输出内容]  
- 应用实例  
案例: 使用`echo` 指令输出环境变量,输出当前的环境路径。  
![第 66 页图片 2](./images/linux_p66_img2.jpeg)

案例: 使用`echo` 指令输出hello,world!  
### 9.4.15 head 指令

`head` 用于显示文件的开头部分内容，默认情况下`head` 指令显示文件的前10 行内容  
- 基本语法  
`head` 文件 (功能描述：查看文件头10 行内容)  
`head -n 5` 文件 (功能描述：查看文件头5 行内容，5 可以是任意行数)  
- 应用实例  
案例: 查看/`etc/profile` 的前面5 行代码  

![第 67 页图片 1](./images/linux_p67_img1.jpeg)

### 9.4.16 tail 指令

`tail` 用于输出文件中尾部的内容，默认情况下`tail` 指令显示文件的后10 行内容。  
- 基本语法  
1) `tail` 文件 （功能描述：查看文件后10 行内容）  
2) `tail -n 5` 文件 （功能描述：查看文件后5 行内容，5 可以是任意行数）  
3) `tail -f` 文件 （功能描述：实时追踪该文档的所有更新，工作经常使用）  
- 应用实例  
案例1: 查看/`etc/profile` 最后5 行的代码  
![第 67 页图片 2](./images/linux_p67_img2.jpeg)

案例2: 实时监控mydate.txt , 看看到文件有变化时，是否看到，实时的追加日期  

![第 68 页图片 1](./images/linux_p68_img1.jpeg)

### 9.4.17 ln 指令

软链接也叫符号链接，类似于windows 里的快捷方式，主要存放了链接其他文件的路径  
- 基本语法  
`ln -s` [原文件或目录] [软链接名] （功能描述：给原文件创建一个软链接）  
- 应用实例  
案例1: 在/home 目录下创建一个软连接linkToRoot，连接到/root 目录  
![第 68 页图片 2](./images/linux_p68_img2.jpeg)

案例2: 删除软连接linkToRoot  
![第 68 页图片 3](./images/linux_p68_img3.jpeg)

- 细节说明  
当我们使用`pwd` 指令查看目录时，仍然看到的是软链接所在目录。  
### 9.4.18 history 指令

查看已经执行过历史命令,也可以执行历史指令  
- 基本语法  
`history` （功能描述：查看已经执行过历史命令）  
- 应用实例  
案例1: 显示所有的历史命令  
```bash
179  ls -l
180  history
[root@hadoop1 home]# history
```

说明：`history` 会按编号列出当前用户执行过的历史命令，编号后可配合 `!编号` 直接再次执行。

案例2: 显示最近使用过的10 个指令。  
```bash
[root@hadoop1 home]# history 10
 172  ls
 173  cd ..
 174  ls
 175  ls -l
 176  rm -rf linkToRoot/
 177  rm -rf linkToRoot
 178  ls
 179  ls -l
 180  history
```

说明：`history 10` 只显示最近 10 条历史命令（`history 数字` 中的数字可任意指定）。

案例3：执行历史编号为5 的指令  

![第 70 页图片 1](./images/linux_p70_img1.jpeg)

## 9.5时间日期类

### 9.5.1 date 指令-显示当前日期

- 基本语法  
1) `date` （功能描述：显示当前时间）  
2) `date +%Y` （功能描述：显示当前年份）  
3) `date +%m` （功能描述：显示当前月份）  
4) `date +%d` （功能描述：显示当前是哪一天）  
5) `date` "+%`Y-%m-%d %H:%M:%S`"（功能描述：显示年月日时分秒）  
- 应用实例  
案例1: 显示当前时间信息  
```bash
[root@hadoop1 home]# date
2018年 11月 11日 星期日 11:14:12 CST
[root@hadoop1 home]#
```

说明：`date` 不带参数时输出当前的年月日、星期与时分秒。

案例2: 显示当前时间年月日  
```bash
[root@hadoop1 home]# date "+%Y-%m-%d"
2018-11-11
[root@hadoop1 home]# date "+%Y %m %d"
2018 11 11
[root@hadoop1 home]#
```

说明：`date` 配合 `+%Y-%m-%d` 等格式串可自定义输出格式，`%Y` 年、`%m` 月、`%d` 日。

案例3: 显示当前时间年月日时分秒  

![第 71 页图片 1](./images/linux_p71_img1.jpeg)

### 9.5.2date 指令-设置日期

- 基本语法  
`date -s` 字符串时间  
- 应用实例  
案例1: 设置系统当前时间，比如设置成2018-10-10 11:22:22  
![第 71 页图片 2](./images/linux_p71_img2.jpeg)

### 9.5.3cal 指令

查看日历指令  
- 基本语法  
`cal` [选项] （功能描述：不加选项，显示本月日历）  
- 应用实例  
案例1: 显示当前日历  

```bash
[root@hadoop1 ~]# cal
     十月 2018
日 一 二 三 四 五 六
    1  2  3  4  5  6
 7  8  9 10 11 12 13
14 15 16 17 18 19 20
21 22 23 24 25 26 27
28 29 30 31
```

说明：`cal` 不带选项时显示本月的日历，方框标出的 10 即当天（今日高亮）。

案例2: 显示2020 年日历  
![第 72 页图片 2](./images/linux_p72_img2.jpeg)

## 9.6搜索查找类

### 9.6.1find 指令

`find` 指令将从指定目录向下递归地遍历其各个子目录，将满足条件的文件或者目录显示在终端。  
- 基本语法  
`find` [搜索范围] [选项]  
- 选项说明  
```text
选项              功能
-name<查询方式>   按照指定的文件名查找模式查找文件
-user<用户名>     查找属于指定用户名所有文件
-size<文件大小>   按照指定的文件大小查找文件
```

说明：`find` 的常用选项——`-name` 按文件名查找、`-user` 按属主查找、`-size` 按文件大小查找。

- 应用实例  
案例1: 按文件名：根据名称查找/home 目录下的hello.txt 文件  

![第 73 页图片 1](./images/linux_p73_img1.jpeg)

案例2：按拥有者：查找/opt 目录下，用户名称为nobody 的文件  
![第 73 页图片 2](./images/linux_p73_img2.jpeg)

案例3：查找整个linux 系统下大于20m 的文件（+n 大于 -n 小于 n 等于）  
![第 73 页图片 3](./images/linux_p73_img3.jpeg)

![第 73 页图片 4](./images/linux_p73_img4.jpeg)

![第 73 页图片 5](./images/linux_p73_img5.jpeg)

```bash
1m = 1024k
```

![第 73 页图片 6](./images/linux_p73_img6.jpeg)

查询 / 目录下，所有.txt 的文件  

![第 74 页图片 1](./images/linux_p74_img1.jpeg)

### 9.6.2locate 指令

locaate 指令可以快速定位文件路径。locate 指令利用事先建立的系统中所有文件名称及路径的  
locate 数据库实现快速定位给定的文件。Locate 指令无需遍历整个文件系统，查询速度较快。为了保  
证查询结果的准确度，管理员必须定期更新locate 时刻。  
- 基本语法  
locate 搜索文件  
- 特别说明  
由于locate 指令基于数据库进行查询，所以第一次运行前，必须使用updatedb 指令创建locate 数  
据库。  
- 应用实例  
案例1: 请使用locate 指令快速定位hello.txt 文件所在目录  
![第 74 页图片 2](./images/linux_p74_img2.jpeg)

### 9.6.3 grep 指令和管道符号 |

`grep` 过滤查找，管道符，“|”，表示将前一个命令的处理结果输出传递给后面的命令处理。  
- 基本语法  
`grep` [选项] 查找内容源文件  
- 常用选项  
```text
选项   功能
-n     显示匹配行及行号。
-i     忽略字母大小写
```

说明：`grep` 的常用选项——`-n` 显示匹配行号（便于定位）、`-i` 忽略大小写。

- 应用实例  
案例1: 请在hello.txt 文件中，查找 "yes" 所在行，并且显示行号  
![第 75 页图片 2](./images/linux_p75_img2.jpeg)

## 9.7压缩和解压类

### 9.7.1gzip/gunzip 指令

`gzip` 用于压缩文件，gunzip 用于解压的  
- 基本语法  

`gzip` 文件 （功能描述：压缩文件，只能将文件压缩为*.gz 文件）  
gunzip 文件.gz （功能描述：解压缩文件命令）  
- 应用实例  
案例1: `gzip` 压缩，将/home 下的hello.txt 文件进行压缩  
![第 76 页图片 1](./images/linux_p76_img1.jpeg)

案例2: gunzip 压缩，将/home 下的hello.txt.gz 文件进行解压缩  
![第 76 页图片 2](./images/linux_p76_img2.jpeg)

细节说明  
当我们使用`gzip` 对文件进行压缩后，不会保留原来的文件。  
### 9.7.2 zip/unzip 指令

`zip` 用于压缩文件，`unzip` 用于解压的，这个在项目打包发布中很有用的  
- 基本语法  
`zip` [选项] XXX.zip 将要压缩的内容（功能描述：压缩文件和目录的命令）  
`unzip` [选项] XXX.zip （功能描述：解压缩文件）  
- `zip` 常用选项  
-r：递归压缩，即压缩目录  

- `unzip` 的常用选项  
-d<目录> ：指定解压后文件的存放目录  
- 应用实例  
案例1: 将/home 下的所有文件进行压缩成mypackage.zip  
![第 77 页图片 1](./images/linux_p77_img1.jpeg)

![第 77 页图片 2](./images/linux_p77_img2.jpeg)

案例2: 将mypackge.zip 解压到/`opt/tmp` 目录下  
![第 77 页图片 3](./images/linux_p77_img3.jpeg)

### 9.7.3 tar 指令

`tar` 指令是打包指令，最后打包后的文件是.tar.gz 的文件。  
- 基本语法  
`tar` [选项] XXX.tar.gz 打包的内容 (功能描述：打包目录，压缩后的文件格式.tar.gz)  
- 选项说明  

```text
选项   功能
-c     产生.tar打包文件
-v     显示详细信息
-f     指定压缩后的文件名
-z     打包同时压缩
-x     解包.tar文件
```

说明：`tar` 的常用选项——`-c` 打包、`-v` 显示详细信息、`-f` 指定归档文件名、`-z` 同时压缩（生成 .tar.gz）、`-x` 解包。

- 应用实例  
案例1: 压缩多个文件，将/`home/a1.txt` 和/`home/a2.txt` 压缩成 a.tar.gz  
![第 78 页图片 2](./images/linux_p78_img2.jpeg)

案例2: 将/home 的文件夹压缩成myhome.tar.gz  
![第 78 页图片 3](./images/linux_p78_img3.jpeg)

案例3: 将a.tar.gz 解压到当前目录  
![第 78 页图片 4](./images/linux_p78_img4.jpeg)

案例4: 将myhome.tar.gz 解压到/`opt/` 目录下  

![第 79 页图片 1](./images/linux_p79_img1.jpeg)

指定解压到的那个目录，事先要存在才能成功，否则会报错。  

