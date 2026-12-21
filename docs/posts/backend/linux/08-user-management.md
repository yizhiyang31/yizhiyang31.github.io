---
title: 第 8 章 实操篇用户管理
excerpt: Linux 课程第 8 章：实操篇用户管理。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 8 章 实操篇用户管理

## 8.1 基本介绍

给大家画一个示意图，帮助大家理解用户管理的规则。  
![Linux 用户与用户组示意图](./images/linux_p43_user-groups-beautified.drawio.svg)

说明  
1) Linux 系统是一个多用户多任务的操作系统，任何一个要使用系统资源的用户，都必须首先向  
系统管理员申请一个账号，然后以这个账号的身份进入系统。  
2) Linux 的用户需要至少要属于一个组。  
## 8.2 添加用户

### 8.2.1基本语法

`useradd` [选项] 用户名  
### 8.2.2实际案例

添加一个用户xm.  
```bash
[root@hadoop1 ~]# useradd xm
```

特别说明：  
`cd` 表示`change directory`, 切换目录.  
### 8.2.3细节说明

1) 当创建用户成功后，会自动的创建和用户同名的家目录  
2) 也可以通过`useradd -d` 指定目录 新的用户名，给新创建的用户指定家目录  
```bash
[root@hadoop1 ~]# useradd -d /home/dog xq
```

## 8.3 给用户指定或者修改密码

基本语法  
`passwd` 用户名  
应用案例  
1) 给xiaoming 指定密码  

![第 45 页图片 1](./images/linux_p45_img1.jpeg)

## 8.4 删除用户

### 8.4.1基本语法

`userdel` 用户名  
### 8.4.2应用案例

1) 删除用户xm，但是要保留家目录  
```bash
[root@hadoop1 ~]# userdel xm
```

2) 删除用户xh 以及用户主目录  
```bash
[root@hadoop1 home]# userdel -r xq
```

### 8.4.3思考题

在删除用户时，我们一般不会将家目录删除。  
## 8.5 查询用户信息

### 8.5.1基本语法

id 用户名  

### 8.5.2应用实例

案例1：请查询root 信息  
![第 46 页图片 1](./images/linux_p46_img1.jpeg)

### 8.5.3细节说明

1) 当用户不存在时，返回”无此用户”  
## 8.6 切换用户

### 8.6.1介绍

在操作Linux 中，如果当前用户的权限不够，可以通过`su -` 指令，切换到高权限用户，比如root  
### 8.6.2基本语法

`su` – 切换用户名  
### 8.6.3应用实例

1) 创建一个用户zf, ，指定密码，然后切换到zf.  
![第 46 页图片 2](./images/linux_p46_img2.jpeg)

### 8.6.4细节说明

1) 从权限高的用户切换到权限低的用户，不需要输入密码，反之需要。  
2) 当需要返回到原来用户时，使用`exit` 指令  
## 8.7 用户组

### 8.7.1介绍

类似于角色，系统可以对有共性的多个用户进行统一的管理。  
### 8.7.2增加组

`groupadd` 组名  
### 8.7.3案例演示

```bash
[root@hadoop1 ~]# groupadd wudang
```

### 8.7.4删除组

指令(基本语法)  
`groupdel` 组名  
### 8.7.5案例演示

```bash
[root@hadoop1 ~]# groupdel wudang
```

## 8.8 增加用户时直接加上组

### 8.8.1指令(基本语法)

`useradd -g` 用户组用户名  
### 8.8.2案例演示

增加一个用户zwj, 直接将他指定到wudang  
步骤看演示：  
![第 48 页图片 1](./images/linux_p48_img1.jpeg)

## 8.9 修改用户的组

### 8.9.1指令(基本语法)

`usermod -g` 用户组用户名  
### 8.9.2案例演示

创建一个shaolin 组，让将zwj 用户修改到shaolin  
![第 48 页图片 2](./images/linux_p48_img2.jpeg)

## 8.10 /etc/passwd 文件

用户（user）的配置文件，记录用户的各种信息  
每行的含义：用户名:口令:用户标识号:组标识号:注释性描述:主目录:登录Shell  
![第 49 页图片 1](./images/linux_p49_img1.jpeg)

## 8.11 /etc/shadow 文件

口令的配置文件  
每行的含义：登录名:加密口令:最后一次修改时间:最小时间间隔:最大时间间隔:警告时间:不活动  
时间:失效时间:标志  
## 8.12 /etc/group 文件

组(group)的配置文件，记录Linux 包含的组的信息  
每行含义：组名:口令:组标识号:组内用户列表  
![第 49 页图片 2](./images/linux_p49_img2.jpeg)

