---
title: 第 3 章 基础篇 VM 和 Linux 系统(CentOS)安装
excerpt: VM 与 CentOS 的安装、终端联网及 vmtools 的安装与使用。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - CentOS
  - VMware
  - 学习笔记
---

# 第 3 章 基础篇 VM 和 Linux 系统(CentOS)安装

## 3.1 安装vm 和Centos

学习Linux 需要一个环境，我们需要创建一个虚拟机，然后在虚拟机上安装一个Centos 系统来学  
习。  
1)先安装`virtual machine` ,vm12  
2)再安装Linux (`CentOS 6.8`)  
3)原理示意图，这里我们画图说明一下VM 和CentOS 的关系。  
![Windows、VM 与 CentOS 的关系](./images/linux_p22_img1-beautified.png)

## 3.2 vm 软件和CentOS 的安装软件

![第 22 页图片 2](./images/linux_p22_img2.jpeg)


<!-- PDF 第 23 页 -->

![第 23 页图片 1](./images/linux_p23_img1.jpeg)

## 3.3 VM 安装的步骤

1) 去BIOS 里修改设置开启虚拟化设备支持（f2, f10）  
2) 安装虚拟机软件（vm12）  
看老师的具体演示：因为老师的电脑上已经安装了VM12，因此我先卸载然后再安装。  
## 3.4 CentOS 安装的步骤

1) 创建虚拟机(空间)  
这里在配置网络连接时，有三种形式，需要大家伙注意：  
![虚拟机网络连接三种形式](./images/linux_p23_img2-beautified.png)

2) 开始安装系统(CentOS6.8)  
3) 看老师安装的演示过程。  
## 3.5 CentOS 的终端使用和联网

1) 终端的使用，点击鼠标右键，即可选择打开终端  

<!-- PDF 第 24 页 -->

![CentOS 终端使用](./images/linux_p24_terminal-beautified.drawio.svg)

2) 配置网络，可以上网。  
点击上面右侧的；两个计算机图片，选择启用eth0,即可成功连接到网络，就可以上网。  
![CentOS 启用网络](./images/linux_p24_network-beautified.drawio.svg)

## 3.6 vmtools 安装

### 3.6.1介绍

1)可以直接粘贴命令在windows 和centos 系统之间  
2)可以设置windows 和centos 的共享文件夹  
3)示意图  

<!-- PDF 第 25 页 -->

![Windows 与 CentOS 共享文件夹](./images/linux_p25_img1-beautified.png)

## 3.7 vmtools 的安装和使用

### 3.7.1安装vmtools 的步骤说明

1.进入centos  
2.点击vm 菜单的->`install vmware tools`  
3.centos 会出现一个vm 的安装包  
4.点击右键解压, 得到一个安装文件  
5.进入该vm 解压的目录，该文件在 /`root/`桌面/`vmware-tools-distrib/`下  
6.安装./vmware-install.pl  
7.全部使用默认设置即可  
8.需要`reboot` 重新启动即可生效  
### 3.7.2使用vmtools 来设置windows 和linux 的共享文件夹

1) 菜单->vm->setting, 如图设置即可  
注意:设置选项为`always enable` ,  
这样可以读写了  
2) windows 和centos 可共享`d:/share` 目录  
可以读写文件了  

<!-- PDF 第 26 页 -->

3)在centos 的/`mnt/hgfs/` 下  
### 3.7.3安装vmtools 的课堂练习

![第 26 页图片 1](./images/linux_p26_img1.jpeg)

5min  

<!-- PDF 第 27 页 -->
