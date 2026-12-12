---
title: 第 13 章 实操篇网络配置
excerpt: Linux 课程第 13 章：实操篇网络配置。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 13 章 实操篇网络配置

## 13.1 Linux 网络配置原理图(含虚拟机)

目前我们的网络配置采用的是NAT。  
![第 107 页图片 1](./images/linux_p107_img1.jpeg)

## 13.2 查看网络IP 和网关

### 13.2.1 查看虚拟网络编辑器

![第 107 页图片 2](./images/linux_p107_img2.jpeg)

### 13.2.2 修改ip 地址(修改虚拟网络的ip)


<!-- PDF 第 108 页 -->

![第 108 页图片 1](./images/linux_p108_img1.jpeg)

### 13.2.3 查看网关

![第 108 页图片 2](./images/linux_p108_img2.jpeg)

### 13.2.4 查看windows 环境的中VMnet8 网络配置 (ipconfig 指令)

1) 使用ipconfig 查看  
2) 界面查看  

<!-- PDF 第 109 页 -->

![第 109 页图片 1](./images/linux_p109_img1.jpeg)

## 13.3 ping 测试主机之间网络连通

### 13.3.1 基本语法

`ping` 目的主机（功能描述：测试当前服务器是否可以连接目的主机）  
### 13.3.2 应用实例

测试当前服务器是否可以连接百度  
[`root@hadoop100` 桌面]# `ping www.baidu.com`  
## 13.4 linux 网络环境配置

### 13.4.1 第一种方法(自动获取)


<!-- PDF 第 110 页 -->

![第 110 页图片 1](./images/linux_p110_img1.jpeg)

缺点: linux 启动后会自动获取IP,缺点是每次自动获取的ip 地址可能不一样。这个不适用于做服  
务器，因为我们的服务器的ip 需要时固定的。  
### 13.4.2 第二种方法(指定固定的ip)

说明  
直接修改配置文件来指定 IP, 并可以连接到外网( 程序员推荐) ，编辑 `vi`  
```bash
/etc/sysconfig/network-scripts/ifcfg-eth0
```

要求：将ip 地址配置的静态的，ip 地址为192.168.184.130  

<!-- PDF 第 111 页 -->

![第 111 页图片 1](./images/linux_p111_img1.jpeg)

修改后，一定要重启服务  
```bash
1) service network restart
```

2) `reboot` 重启系统  
![第 111 页图片 2](./images/linux_p111_img2.jpeg)


<!-- PDF 第 112 页 -->
