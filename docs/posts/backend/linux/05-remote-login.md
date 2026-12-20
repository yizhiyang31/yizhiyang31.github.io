---
title: 第 5 章 实操篇远程登录 Linux 系统
excerpt: Linux 课程第 5 章：实操篇远程登录 Linux 系统。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 5 章 实操篇远程登录 Linux 系统

## 5.1 为什么需要远程登录Linux

### 5.1.1示意图

![远程登录 Linux 系统示意图](./images/linux_p31_remote-login-beautified.drawio.svg)

### 5.1.2说明

说明: 公司开发时候，具体的情况是这样的  
1) linux 服务器是开发小组共享的.  
2) 正式上线的项目是运行在公网的.  
3) 因此程序员需要远程登录到centos 进行项目管理或者开发.  
4) 画出简单的网络拓扑示意图(帮助理解)  
5) 远程登录客户端有Xshell5，Xftp5 , 我们学习使用Xshell5 和Xftp , 其它的远程工具大同  
小异.  
## 5.2 远程登录Linux-Xshell5

说明: Xshell 是目前最好的远程登录到Linux 操作的软件，流畅的速度并且完美解决了中文乱码  

<!-- PDF 第 32 页 -->

的问题，是目前程序员首选的软件。  
Xshell [1] 是一个强大的安全终端模拟软件，它支持SSH1, SSH2, 以及`Microsoft Windows` 平台  
的TELNET 协议。  
Xshell 可以在Windows 界面下用来访问远端不同系统下的服务器，从而比较好的达到远程控制终  
端的目的。  
特别说明：如果希望安装好`XShell 5` 就可以远程访问Linux 系统的话，需要有一个前提，就是  
Linux 启用了SSHD 服务，该服务会监听22 号端口。  
## 5.3 安装XShell5 并使用

### 5.3.1安装过程

看老师的视频演示即可。基本是下一步即可  
### 5.3.2XShell5 的关键配置

![Xshell5 关键配置](./images/linux_p32_xshell-config-beautified.drawio.svg)

### 5.3.3XShel5 远程登录到Linux 后，就可以使用指令来操作Linux 系统


<!-- PDF 第 33 页 -->

![第 33 页图片 1](./images/linux_p33_img1.jpeg)

## 5.4 远程上传下载文件Xftp5

### 5.4.1XFtp5 软件介绍

是一个基于 windows 平台的功能强大的SFTP、FTP 文件传输软件。使用了Xftp 以后，windows  
用户能安全地在`UNIX/Linux` 和`Windows PC` 之间传输文件。(示意图)。  
![第 33 页图片 2](./images/linux_p33_img2.jpeg)

### 5.4.2XFtp5 软件的安装

这个看老师的演示即可.  
### 5.4.3Xftp5 的配置和使用


<!-- PDF 第 34 页 -->

![Xftp5 关键配置](./images/linux_p34_xftp-config-beautified.drawio.svg)

连接到Linux 的界面如下,就说明已经成功的远程连接到Linux  

<!-- PDF 第 35 页 -->

![Xftp5 连接成功界面](./images/linux_p35_xftp-connected-beautified.drawio.svg)

### 5.4.4如何解决XFTP5 中文乱码的问题


<!-- PDF 第 36 页 -->

![Xftp5 中文乱码设置](./images/linux_p36_xftp-encoding-fix-beautified.drawio.svg)

说明：如上图配置后，还需要刷新一下，就可以解决中文乱码  
## 5.5 Xftp5 和XShell5 的使用

![第 36 页图片 2](./images/linux_p36_img2.jpeg)

10min  

<!-- PDF 第 37 页 -->
