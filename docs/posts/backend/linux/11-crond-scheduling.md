---
title: 第 11 章 实操篇 crond 任务调度
excerpt: Linux 课程第 11 章：实操篇 crond 任务调度。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 11 章 实操篇 crond 任务调度

## 11.1原理示意图

![第 93 页图片 1](./images/linux_p93_img1.jpeg)

![第 93 页图片 2](./images/linux_p93_img2.jpeg)

`crontab` 进行定时任务的设置，。  
## 11.2 概述

任务调度：是指系统在某个时间执行的特定的命令或程序。  
任务调度分类：1.系统工作：有些重要的工作必须周而复始地执行。如病毒扫描等  

<!-- PDF 第 94 页 -->

2.个别用户工作：个别用户可能希望执行某些程序，比如对`mysql` 数据库的备份。  
## 11.3 基本语法

`crontab` [选项]  
### 11.3.1 常用选项

![第 94 页图片 1](./images/linux_p94_img1.jpeg)

## 11.4快速入门

### 11.4.1 任务的要求

设置任务调度文件：/`etc/crontab`  
设置个人任务调度。执行`crontab` –e 命令。  
接着输入任务到调度文件  
如：*/1 * * * * ls –`l /etc/` > /`tmp/to.txt`  
意思说每小时的每分钟执行ls –`l /etc/` > /`tmp/to.txt` 命令  
### 11.4.2 步骤如下

```bash
1) cron -e
2) */ 1 * * * * ls -l /etc >> /tmp/to.txt
```

3) 当保存退出后就程序。  
4) 在每一分钟都会自动的调用`ls -l /etc` >> /`tmp/to.txt`  
### 11.4.3 参数细节说明


<!-- PDF 第 95 页 -->

![第 95 页图片 1](./images/linux_p95_img1.jpeg)

![第 95 页图片 2](./images/linux_p95_img2.jpeg)

![第 95 页图片 3](./images/linux_p95_img3.jpeg)

## 11.5任务调度的几个应用实例


<!-- PDF 第 96 页 -->

### 11.5.1 案例1：每隔1 分钟，就将当前的日期信息，追加到 /tmp/mydate 文件

### 中

1) 先编写一个文件 /`home/mytask1.sh`  
```bash
date >> /tmp/mydate
```

2) 给mytask1.sh 一个可以执行权限  
```bash
chmod 744 /home/mytask1.sh
3) crontab -e
4) */1 * * * * /home/mytask1.sh
```

5) 成功  
### 11.5.2 案例2：每隔1 分钟，将当前日期和日历都追加到 /home/mycal 文件

### 中

1) 先编写一个文件 /`home/mytask2.sh`  
```bash
date >> /tmp/mycal
cal >> /tmp/mycal
```

2) 给mytask1.sh 一个可以执行权限  
```bash
chmod 744 /home/mytask2.sh
3) crontab -e
4) */1 * * * * /home/mytask2.sh
```

5) 成功  
### 11.5.3 案例3: 每天凌晨2:00 将mysql 数据库 testdb ，备份到文件中

### mydb.bak。

1) 先编写一个文件 /`home/mytask3.sh`  
```bash
/usr/local/mysql/bin/mysqldump -u root -proot testdb > /tmp/mydb.bak
```

2) 给mytask3.sh 一个可以执行权限  

<!-- PDF 第 97 页 -->

```bash
chmod 744 /home/mytask3.sh
3) crontab -e
4) 0 2 * * * /home/mytask3.sh
```

5) 成功  
## 11.6crond 相关指令:

1) conrtab –r：终止任务调度。  
2) `crontab` –l：列出当前有那些任务调度  
3) `service crond restart` [重启任务调度]  

<!-- PDF 第 98 页 -->
