---
title: 第 16 章 JavaEE 定制篇搭建 JavaEE 环境
excerpt: Linux 课程第 16 章：JavaEE 定制篇搭建 JavaEE 环境。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 16 章 JavaEE 定制篇搭建 JavaEE 环境

## 16.1 概述

### 16.1.1 示意图：

![第 133 页图片 1](./images/linux_p133_img1.jpeg)

如果需要在Linux 下进行JavaEE 的开发，我们需要安装如下软件  
![第 133 页图片 2](./images/linux_p133_img2.jpeg)

## 16.2 安装JDK

### 16.2.1 看老师演示，一会整理笔记：

### 16.2.2 安装步骤

0) 先将软件通过xftp5 上传到/opt 下  
1) 解压缩到/opt  

<!-- PDF 第 134 页 -->

2) 配置环境变量的配置文件`vim /etc/profile`  
![第 134 页图片 1](./images/linux_p134_img1.jpeg)

```bash
JAVA_HOME=/opt/jdk1.7.0_79
PATH=/opt/jdk1.7.0_79/bin:$PATH
export JAVA_HOME PATH
```

3) 需要注销用户，环境变量才能生效。  
如果是在3 运行级别，`logout`  
如果是在5 运行级别，  
4) 在任何目录下就可以使用`java` 和`javac`  
![第 134 页图片 2](./images/linux_p134_img2.jpeg)

### 16.2.3 测试是否安装成功

编写一个简单的Hello.java 输出"hello,world!"  
![第 134 页图片 3](./images/linux_p134_img3.jpeg)


<!-- PDF 第 135 页 -->

![第 135 页图片 1](./images/linux_p135_img1.jpeg)

## 16.3 安装tomcat

### 16.3.1 步骤 :

1) 解压缩到/opt  
![第 135 页图片 2](./images/linux_p135_img2.jpeg)

2) 启动`tomcat ./startup.sh`  
先进入到tomcat 的bin 目录  
![第 135 页图片 3](./images/linux_p135_img3.jpeg)

![第 135 页图片 4](./images/linux_p135_img4.jpeg)


<!-- PDF 第 136 页 -->

使用Linux 本地的浏览是可以访问到tomcat  
3) 开放端口8080 ,这样外网才能访问到tomcat  
```bash
vim /etc/sysconfig/iptables
```

![第 136 页图片 1](./images/linux_p136_img1.jpeg)

重启防火墙  
![第 136 页图片 2](./images/linux_p136_img2.jpeg)

### 16.3.2 测试是否安装成功：

在windows、Linux 下访问 http://linuxip:8080  

<!-- PDF 第 137 页 -->

![第 137 页图片 1](./images/linux_p137_img1.jpeg)

## 16.4 Eclipse 的安装

### 16.4.1 步骤 :

1) 解压缩到/opt  
![第 137 页图片 2](./images/linux_p137_img2.jpeg)

2) 启动eclipse，配置jre 和server  
启动方法1: 创建一个快捷方式  
启动方式2: 进入到eclipse 解压后的文件夹，然后执行 ./eclipse 即可  
3) 编写jsp 页面,并测试成功!  
![第 137 页图片 3](./images/linux_p137_img3.jpeg)


<!-- PDF 第 138 页 -->

## 16.5 mysql 的安装和配置

### 16.5.1 安装的步骤和文档

[说明: 因为`mysql` 安装时间很长，所以在授课时，可以考虑最先安装`mysql`]  
相关的安装软件在课件  
注意: 先删除一下`Mysql` 相关的软件..  
![第 138 页图片 1](./images/linux_p138_img1.jpeg)

尚硅谷centos6.8下安装mysql.docx.zip  
### 16.5.2 说明

请同学们一定要按照老师的文档一步一步的安装成功。  

<!-- PDF 第 139 页 -->
