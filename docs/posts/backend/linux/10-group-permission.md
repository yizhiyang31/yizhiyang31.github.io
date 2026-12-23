---
title: 第 10 章 实操篇组管理和权限管理
excerpt: Linux 课程第 10 章：实操篇组管理和权限管理。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 10 章 实操篇组管理和权限管理

## 10.1Linux 组基本介绍

在linux 中的每个用户必须属于一个组，不能独立于组外。在linux 中每个文件  
有所有者、所在组、其它组的概念。  
1) 所有者  
2) 所在组  
3) 其它组  
4) 改变用户所在的组  
![第 80 页图片 1](./images/linux_p80_img1.jpeg)

## 10.2文件/目录所有者

一般为文件的创建者,谁创建了该文件，就自然的成为该文件的所有者。  
### 10.2.1 查看文件的所有者

1) 指令：`ls -ahl`  
2) 应用实例：创建一个组police,再创建一个用户tom,将tom 放在police 组,然后使用tom 来创  
建一个文件ok.txt，看看情况如何  

![第 81 页图片 1](./images/linux_p81_img1.jpeg)

![第 81 页图片 2](./images/linux_p81_img2.jpeg)

### 10.2.2 修改文件所有者

•指令：`chown` 用户名文件名  
•应用案例  
要求：使用root 创建一个文件apple.txt ，然后将其所有者修改成tom  

![第 82 页图片 1](./images/linux_p82_img1.jpeg)

## 10.3组的创建

### 10.3.1 基本指令

`groupadd` 组名  
### 10.3.2 应用实例:

创建一个组, ,monster  
创建一个用户fox ，并放入到 monster 组中  
```bash
[root@chadoop01 home]# groupadd monster
[root@chadoop01 home]# useradd -g monster fox
[root@chadoop01 home]# id fox
uid=505(fox) gid=506(monster) 组=506(monster)
[root@chadoop01 home]#
```

## 10.4文件/目录所在组

当某个用户创建了一个文件后，默认这个文件的所在组就是该用户所在的组。  
### 10.4.1 查看文件/目录所在组

•基本指令  

```bash
ls –ahl
```

•应用实例  
### 10.4.2 修改文件所在的组

•基本指令  
`chgrp` 组名文件名  
•应用实例  
使用root 用户创建文件orange.txt ,看看当前这个文件属于哪个组，然后将这个文件所在组，修改  
到police 组。  
![第 83 页图片 1](./images/linux_p83_img1.jpeg)

## 10.5其它组

除文件的所有者和所在组的用户外，系统的其它用户都是文件的其它组.  
## 10.6改变用户所在组

在添加用户时，可以指定将该用户添加到哪个组中，同样的用root 的管理权限可以改变某个用户  
所在的组。  
### 10.6.1 改变用户所在组

1) `usermod` –g 组名 用户名  
2) `usermod` –d 目录名 用户名 改变该用户登陆的初始目录。  
### 10.6.2 应用实例

创建一个土匪组（bandit）将tom 这个用户从原来所在的police 组，修改到bandit(土匪) 组  
![第 84 页图片 1](./images/linux_p84_img1.jpeg)

## 10.7权限的基本介绍

`ls -l` 中显示的内容如下：  
```bash
-rwxrw-r-- 1 root root 1213 Feb 2 09:39 abc
```

0-9 位说明  
1)第0 位确定文件类型(d, - , l , c , b)  
2)第1-3 位确定所有者（该文件的所有者）拥有该文件的权限。---User  
3)第4-6 位确定所属组（同用户组的）拥有该文件的权限，---Group  
4)第7-9 位确定其他用户拥有该文件的权限---Other  

![第 85 页图片 1](./images/linux_p85_img1.jpeg)

## 10.8rwx 权限详解

### 10.8.1 rwx 作用到文件

1) [ r ]代表可读(read): 可以读取,查看  
2) [ w ]代表可写(write): 可以修改,但是不代表可以删除该文件,删除一个文件的前提条件是对该  
文件所在的目录有写权限，才能删除该文件.  
3) [ x ]代表可执行(execute):可以被执行  
### 10.8.2 rwx 作用到目录

1) [ r ]代表可读(read): 可以读取，ls 查看目录内容  
2) [ w ]代表可写(write): 可以修改,目录内创建+删除+重命名目录  
3) [ x ]代表可执行(execute):可以进入该目录  
## 10.9文件及目录权限实际案例

`ls -l` 中显示的内容如下：(记住)  
```bash
-rwxrw-r-- 1 root root 1213 Feb 2 09:39 abc
```

10 个字符确定不同用户能对文件干什么  
第一个字符代表文件类型：文件(-),目录(d),链接(l)  
其余字符每3 个一组(rwx) 读(r) 写(w) 执行(x)  
第一组`rwx :` 文件拥有者的权限是读、写和执行  
第二组`rw- :` 与文件拥有者同一组的用户的权限是读、写但不能执行  
第三组`r-- :` 不与文件拥有者同组的其他用户的权限是读不能写和执行  
可用数字表示为: `r=4`,`w=2`,`x=1` 因此`rwx=4+2+1=7`  
1 文件：硬连接数或 目录：子目录数  
root 用户  
root 组  
1213 文件大小(字节)，如果是文件夹，显示4096 字节  
`Feb 2 09:39` 最后修改日期  
abc 文件名  
## 10.10 修改权限-chmod

### 10.10.1 基本说明：

通过`chmod` 指令，可以修改文件或者目录的权限  
### 10.10.2 第一种方式：+ 、-、= 变更权限

`u:`所有者 `g:`所有组 `o:`其他人 `a:`所有人(u、g、o 的总和)  
1) `chmod u=rwx`,`g=rx`,`o=x` 文件目录名  
2) `chmod o+w` 文件目录名  
3) `chmod a-x` 文件目录名  
• 案例演示  
1) 给abc 文件的所有者读写执行的权限，给所在组读执行权限，给其它组读执行权限。  

![第 87 页图片 1](./images/linux_p87_img1.jpeg)

2) 给abc 文件的所有者除去执行的权限，增加组写的权限  
![第 87 页图片 2](./images/linux_p87_img2.jpeg)

3) 给abc 文件的所有用户添加读的权限  
![第 87 页图片 3](./images/linux_p87_img3.jpeg)

### 10.10.3 第二种方式：通过数字变更权限

规则：`r=4 w=2 x=1` ,`rwx=4+2+1=7`  
`chmod u=rwx`,`g=rx`,`o=x` 文件目录名  
相当于`chmod 751` 文件目录名  
• 案例演示  

要求：将/`home/abc.txt` 文件的权限修改成 rwxr-xr-x, 使用给数字的方式实现：  
```bash
rwx = 4+2+1 = 7
r-x = 4+1=5
r-x = 4+1 =5
```

指令：`chmod 755 /home/abc.txt`  
## 10.11 修改文件所有者-chown

### 10.11.1 基本介绍

`chown newowner file` 改变文件的所有者  
`chown newowner:newgroup file` 改变用户的所有者和所有组  
-R 如果是目录则使其下所有子文件或目录递归生效  
### 10.11.2 案例演示：

1) 请将/`home/abc .txt` 文件的所有者修改成tom  
```bash
[tom@hadoop01 ~]$ chown tom abc.txt
[tom@hadoop01 ~]$ ls -l
总用量 8
-rw-rw-r-x. 1 tom police 0 3月   18 20:41 abc
-rw-r--r--. 1 tom police 8 3月   18 20:32 ok2.txt
-rw-r--r--. 1 tom police 9 3月   18 20:33 ok.txt
[tom@hadoop01 ~]$
```

2) 请将/`home/kkk` 目录下所有的文件和目录的所有者都修改成tom  
首选我们应该使用root 操作。  
![第 88 页图片 2](./images/linux_p88_img2.jpeg)

## 10.12 修改文件所在组-chgrp

### 10.12.1 基本介绍

`chgrp newgroup file` 改变文件的所有组  
### 10.12.2 案例演示：

1) 请将/`home/abc .txt` 文件的所在组修改成bandit (土匪)  
```bash
chgrp bandit /home/abc.txt
```

2) 请将/`home/kkk` 目录下所有的文件和目录的所在组都修改成bandit(土匪)  
```bash
chgrp -R bandit /home/kkk
```

```bash
[root@hadoop01 home]# chgrp -R bandit kkk/
[root@hadoop01 home]# cd kkk/
[root@hadoop01 kkk]# ls -l
总用量 0
-rw-r--r--. 1 tom bandit 0 3月  18 20:55 a.txt
-rw-r--r--. 1 tom bandit 0 3月  18 20:55 b.txt
[root@hadoop01 kkk]#
```

## 10.13 最佳实践-警察和土匪游戏

```bash
police ，bandit
```

jack, `jerry:` 警察  
xh, `xq:` 土匪  
(1) 创建组  
```bash
bash> groupadd police
bash> groupadd bandit
```

(2) 创建用户  

```bash
[root@hadoop01 kkk]#
[root@hadoop01 kkk]#
[root@hadoop01 kkk]# useradd -g police jack
[root@hadoop01 kkk]# useradd -g police jerry
[root@hadoop01 kkk]# useradd -g bandit xh
[root@hadoop01 kkk]# useradd -g bandit xq
[root@hadoop01 kkk]#
[root@hadoop01 kkk]#
```

```bash
[root@hadoop01 kkk]#
[root@hadoop01 kkk]# passwd jack
更改用户 jack 的密码 。
新的 密码：
无效的密码： WAY 过短
```

(3) jack 创建一个文件，自己可以读写，本组人可以读，其它组没人任何权限  
```bash
[jack@hadoop01 ~]$ chmod 640 jack01.txt
[jack@hadoop01 ~]$ ls -l
总用量 4
-rw-r----- 1 jack police 6 3月  18 21:20 jack01.txt
[jack@hadoop01 ~]$
```

(4) jack 修改该文件，让其它组人可以读, 本组人可以读写  
![第 90 页图片 4](./images/linux_p90_img4.jpeg)

(5) xh 投靠警察，看看是否可以读写.  
先用root 修改xh 的组：  
```bash
[root@hadoop01 kkk]#
[root@hadoop01 kkk]#
[root@hadoop01 kkk]# usermod -g police xh
[root@hadoop01 kkk]#
```

使用jack 给他的家目录/`home/jack` 的所在组一个rx 的权限  

```bash
rwx-------. 5 zwj  wudang 4096 3月  18 16:3…
[jack@hadoop01 home]$ chmod g=rx jack/
[jack@hadoop01 home]$ ls -l
总用量 92
```

xh 需要重新注销在到jack 目录就可以操作 jack 的文件  
![第 91 页图片 2](./images/linux_p91_img2.jpeg)

## 10.14 课后练习

练习文件权限管理[课堂练习]  
建立两个组（神仙,妖怪）  
建立四个用户(唐僧,悟空，八戒，沙僧)  
设置密码  
把悟空，八戒放入妖怪 唐僧沙僧在神仙  
用悟空建立一个文件（monkey.java 该文件要输出`i am monkey`）  
给八戒一个可以`r w` 的权限  
八戒修改monkey.java 加入一句话( `i am pig`)  
唐僧沙僧对该文件没有权限  
把沙僧放入妖怪组  
让沙僧 修改该文件monkey, 加入一句话("我是沙僧，我是妖怪!");  
## 10.15 课后练习题2

1 用root 登录，建立用户mycentos,自己设定密码  
2.用mycentos 登录，在主目录下建立目录`test/t11/t1`  
3.在t1 中建立一个文本文件aa,用`vi` 编辑其内容为ls –al  

4.改变aa 的权限为可执行文件[可以将当前日期追加到一个文件],运行该文件./aa  
5.删除新建立的目录`test/t11/t1`  
6.删除用户mycentos 及其主目录中的内容  
7.将linux 设置成进入到图形界面的  
8. 重新启动linux 或关机  

