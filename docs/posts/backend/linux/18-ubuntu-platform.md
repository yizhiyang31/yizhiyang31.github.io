---
title: 第 18 章 Python 定制篇开发平台 Ubuntu
excerpt: Linux 课程第 18 章：Python 定制篇开发平台 Ubuntu。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 18 章 Python 定制篇开发平台 Ubuntu

## 18.1 Ubuntu 的介绍

Ubuntu（友帮拓、优般图、乌班图）是一个以桌面应用为主的开源`GNU/Linux` 操作系统，Ubuntu  
是基于`GNU/Linux`，支持x86、amd64（即x64）和ppc 架构，由全球化的专业开发团队（`Canonical Ltd`）  
打造的。  
专业的`Python` 开发者一般会选择Ubuntu 这款Linux 系统作为生产平台.  
温馨提示：  
Ubuntu 和Centos 都是基于`GNU/Linux` 内核的，因此基本使用和Centos 是几乎一样的，它们  
的各种指令可以通用，同学们在学习和使用Ubuntu 的过程中，会发现各种操作指令在前面学习CentOS  
都使用过。只是界面和预安装的软件有所差别。  
Ubuntu 下载地址：http://cn.ubuntu.com/download/  
![第 160 页图片 1](./images/linux_p160_img1.jpeg)

## 18.2 Ubuntu 的安装

### 18.2.1 安装的步骤

![第 160 页图片 2](./images/linux_p160_img2.jpeg)

尚硅谷`Python`安装Ubuntu.zip  
### 18.2.2 设置Ubuntu 支持中文

默认安装的ubuntu 中只有英文语言，因此是不能显示汉字的。要正确显示汉字，需要安装中文  
语言包。  
安装中文支持步骤：  

<!-- PDF 第 161 页 -->

1.单击左侧图标栏打开`System Settings`（系统设置）菜单，点击打开`Language Support`（语言支  
持）选项卡。  
2.点击`Install / Remove Languages`，在弹出的选项卡中下拉找到Chinese(Simplified)，即中文简体，  
在后面的选项框中打勾。然后点击`Apply Changes` 提交，系统会自动联网下载中文语言包。（保证  
ubuntu 是联网的）。  
3.这时“汉语（中国）”在最后一位因为当前第一位是”English”，所以默认显示都是英文。我  
们如果希望默认显示用中文，则应该将“汉语（中国）”设置为第一位。设置方法是拖动，鼠标单击  
“汉语（中国）”，当底色变化（表示选中了）后，按住鼠标左键不松手，向上拖动放置到第一位。  
4.设置后不会即刻生效，需要下一次登录时才会生效。  
![第 161 页图片 1](./images/linux_p161_img1.jpeg)

## 18.3 Ubuntu 的roo 用户


<!-- PDF 第 162 页 -->

### 18.3.1 介绍

安装ubuntu 成功后，都是普通用户权限，并没有最高root 权限，如果需要使用root 权限的时候，  
通常都会在命令前面加上`sudo` 。有的时候感觉很麻烦。  
我们一般使用`su` 命令来直接切换到root 用户的，但是如果没有给root 设置初始密码，就会抛出`su :`  
`Authentication failure` 这样的问题。所以，我们只要给root 用户设置一个初始密码就好了。  
### 18.3.2 给root 用户设置密码并使用

1) 输入`sudo passwd` 命令，输入一般用户密码并设定root 用户密码。  
2) 设定root 密码成功后，输入`su` 命令，并输入刚才设定的root 密码，就可以切换成root 了。  
提示符\$代表一般用户，提示符#代表root 用户。  
3) 输入`exit` 命令，退出root 并返回一般用户  
4) 以后就可以使用root 用户了  
![第 162 页图片 1](./images/linux_p162_img1.jpeg)

## 18.4 Ubuntu 下开发Python

### 18.4.1 说明

安装好Ubuntu 后，默认就已经安装好`Python` 的开发环境[Python2.7 和 Python3.5]。  

<!-- PDF 第 163 页 -->

![第 163 页图片 1](./images/linux_p163_img1.jpeg)

### 18.4.2 在Ubuntu 下开发一个Python 程序

1) `vim hello.py` [编写hello.py]  
提示：如果Ubuntu 没有`vim` 我们可以根据提示信息安装一个`vim`  
```bash
apt install vim
```

![第 163 页图片 2](./images/linux_p163_img2.jpeg)

2) `python3 hello.py` [运行hello.py]  
![第 163 页图片 3](./images/linux_p163_img3.jpeg)


<!-- PDF 第 164 页 -->
