---
title: 第 19 章 Python 定制篇 apt 软件管理和远程登录
excerpt: Linux 课程第 19 章：Python 定制篇 apt 软件管理和远程登录。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 19 章 Python 定制篇 apt 软件管理和远程登录

## 19.1 apt 介绍

`apt` 是`Advanced Packaging Tool` 的简称，是一款安装包管理工具。在Ubuntu 下，我们可以使用`apt`  
命令可用于软件包的安装、删除、清理等，类似于Windows 中的软件管理工具。  
unbuntu 软件管理的原理示意图：  
![第 164 页图片 1](./images/linux_p164_img1.jpeg)

## 19.2 Ubuntu 软件操作的相关命令

`sudo apt-get update` 更新源  
`sudo apt-get install package` 安装包  
`sudo apt-get remove package` 删除包  
`sudo apt-cache search package` 搜索软件包  
`sudo apt-cache show package` 获取包的相关信息，如说明、大小、版本等  
`sudo apt-get install package --reinstall` 重新安装包  

<!-- PDF 第 165 页 -->

`sudo apt-get -f install` 修复安装  
`sudo apt-get remove package --purge` 删除包，包括配置文件等  
`sudo apt-get build-dep package` 安装相关的编译环境  
`sudo apt-get upgrade` 更新已安装的包  
`sudo apt-get dist-upgrade` 升级系统  
`sudo apt-cache depends package` 了解使用该包依赖那些包  
`sudo apt-cache rdepends package` 查看该包被哪些包依赖  
`sudo apt-get source package` 下载该包的源代码  
## 19.3 更新Ubuntu 软件下载地址

### 19.3.1 原理示意图

![第 165 页图片 1](./images/linux_p165_img1.jpeg)

### 19.3.2 寻找国内镜像源


<!-- PDF 第 166 页 -->

https://mirrors.tuna.tsinghua.edu.cn/  
所谓的镜像源：可以理解为提供下载  
软件的地方，比如Android 手机上可以  
下载软件的安卓市场；iOS 手机上可  
以下载软件的AppStore  
![第 166 页图片 1](./images/linux_p166_img1.jpeg)

![第 166 页图片 2](./images/linux_p166_img2.jpeg)


<!-- PDF 第 167 页 -->

![第 167 页图片 1](./images/linux_p167_img1.jpeg)

### 19.3.3 备份Ubuntu 默认的源地址

```bash
sudo cp /etc/apt/sources.list /etc/apt/sources.list.backup
```

![第 167 页图片 2](./images/linux_p167_img2.jpeg)


<!-- PDF 第 168 页 -->

![第 168 页图片 1](./images/linux_p168_img1.jpeg)

### 19.3.4 更新源服务器列表

![第 168 页图片 2](./images/linux_p168_img2.jpeg)

## 19.4 Ubuntu 软件安装，卸载的最佳实践

### 19.4.1 案例说明：使用apt 完成安装和卸载vim 软件，并查询 vim 软件的信

### 息：

```bash
sudo apt-get remove vim
```


<!-- PDF 第 169 页 -->

![第 169 页图片 1](./images/linux_p169_img1.jpeg)

```bash
sudo apt-get install vim
```

![第 169 页图片 2](./images/linux_p169_img2.jpeg)

```bash
sudo apt-cache show vim
```

![第 169 页图片 3](./images/linux_p169_img3.jpeg)


<!-- PDF 第 170 页 -->

## 19.5 使用ssh 远程登录Ubuntu

### 19.5.1 ssh 介绍

`SSH` 为`Secure Shell` 的缩写，由IETF 的网络工作小组（`Network Working Group`）所制定；`SSH` 为  
建立在应用层和传输层基础上的安全协议。  
`SSH` 是目前较可靠，专为远程登录会话和其他网络服务提供安全性的协议。常用于远程登录，以  
及用户之间进行资料拷贝。几乎所有UNIX 平台—包括HP-UX、Linux、AIX、Solaris、`Digital UNIX`、  
Irix，以及其他平台，都可运行`SSH`。  
使用`SSH` 服务，需要安装相应的服务器和客户端。客户端和服务器的关系：如果，A 机器想被B  
机器远程控制，那么，A 机器需要安装`SSH` 服务器，B 机器需要安装`SSH` 客户端。  
和CentOS 不一样，Ubuntu 默认没有安装SSHD 服务，因此，我们不能进行远程登录。  
### 19.5.2 原理示意图：

![第 170 页图片 1](./images/linux_p170_img1.jpeg)


<!-- PDF 第 171 页 -->

## 19.6 使用ssh 远程登录Ubuntu

### 19.6.1 安装SSH 和启用

```bash
sudo apt-get install openssh-server
```

执行上面指令后，在当前这台Linux 上就安装了`SSH` 服务端和客户端。  
```bash
service sshd restart
```

执行上面的指令，就启动了sshd 服务。会监听端口22  
![第 171 页图片 1](./images/linux_p171_img1.jpeg)

### 19.6.2 在Windows 使用XShell5/XFTP5 登录Ubuntu

前面我们已经安装了XShell5，直接使用即可。  
注意：使用atguigu 用户登录，需要的时候再`su -` 切换成root 用户  

<!-- PDF 第 172 页 -->

![第 172 页图片 1](./images/linux_p172_img1.jpeg)

### 19.6.3 从linux 系统客户机远程登陆linux 系统服务机

首先，我们需要在linux 的系统客户机也要安装openssh-server  
•基本语法：  
`ssh` 用户名@IP  
例如：`ssh atguigu@192.168.188.131`  
使用`ssh` 访问，如访问出现错误。可查看是否有该文件～/.`ssh/known_ssh` 尝试删除该文件解决。  
•登出  
登出命令：`exit` 或者`logout`  

<!-- PDF 第 173 页 -->
