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

Ubuntu（友帮拓、优般图、乌班图）是一个以桌面应用为主的开源 `GNU/Linux` 操作系统，Ubuntu 是基于 `GNU/Linux`，支持 x86、amd64（即 x64）和 ppc 架构，由全球化的专业开发团队（`Canonical Ltd`）打造的。专业的 `Python` 开发者一般会选择 Ubuntu 这款 Linux 系统作为生产平台。

温馨提示：Ubuntu 和 CentOS 都是基于 `GNU/Linux` 内核的，因此基本使用和 CentOS 是几乎一样的，它们的各种指令可以通用，同学们在学习和使用 Ubuntu 的过程中，会发现各种操作指令在前面学习 CentOS 都使用过。只是界面和预安装的软件有所差别。

Ubuntu 下载地址：http://cn.ubuntu.com/download/

## 18.2 Ubuntu 的安装

### 18.2.1 安装的步骤

`尚硅谷Python安装Ubuntu.zip`

### 18.2.2 设置 Ubuntu 支持中文

默认安装的 Ubuntu 中只有英文语言，因此是不能显示汉字的。要正确显示汉字，需要安装中文语言包。

安装中文支持步骤：

1. 单击左侧图标栏打开 `System Settings`（系统设置）菜单，点击打开 `Language Support`（语言支持）选项卡。
2. 点击 `Install / Remove Languages`，在弹出的选项卡中下拉找到 Chinese(Simplified)，即中文简体，在后面的选项框中打勾。然后点击 `Apply Changes` 提交，系统会自动联网下载中文语言包（保证 Ubuntu 是联网的）。
3. 这时「汉语（中国）」在最后一位，因为当前第一位是「English」，所以默认显示都是英文。如果希望默认显示用中文，则应该将「汉语（中国）」设置为第一位。设置方法是拖动：鼠标单击「汉语（中国）」，当底色变化（表示选中了）后，按住鼠标左键不松手，向上拖动放置到第一位。
4. 设置后不会即刻生效，需要下一次登录时才会生效。

![Ubuntu 桌面右键菜单，包含「打开终端(E)」等选项](./images/ch18-003.jpeg)

## 18.3 Ubuntu 的 root 用户

### 18.3.1 介绍

安装 Ubuntu 成功后，都是普通用户权限，并没有最高 root 权限，如果需要使用 root 权限的时候，通常都会在命令前面加上 `sudo`。有的时候感觉很麻烦。

我们一般使用 `su` 命令来直接切换到 root 用户的，但是如果没有给 root 设置初始密码，就会抛出 `su : Authentication failure` 这样的问题。所以，我们只要给 root 用户设置一个初始密码就好了。

### 18.3.2 给 root 用户设置密码并使用

1) 输入 `sudo passwd` 命令，输入一般用户密码并设定 root 用户密码。
2) 设定 root 密码成功后，输入 `su` 命令，并输入刚才设定的 root 密码，就可以切换成 root 了。提示符 `$` 代表一般用户，提示符 `#` 代表 root 用户。
3) 输入 `exit` 命令，退出 root 并返回一般用户。
4) 以后就可以使用 root 用户了。

终端演示（`sudo passwd` 用于给 root 用户设置密码）：

```bash
atguigu@ubuntu:~$ su root
密码：
su：认证失败
atguigu@ubuntu:~$ sudo passwd
输入新的 UNIX 密码：
重新输入新的 UNIX 密码：
passwd：已成功更新密码
atguigu@ubuntu:~$ su root
密码：
root@ubuntu:/home/atguigu#
root@ubuntu:/home/atguigu#
```

## 18.4 Ubuntu 下开发 Python

### 18.4.1 说明

安装好 Ubuntu 后，默认就已经安装好 `Python` 的开发环境 `[Python 2.7 和 Python 3.5]`。

```bash
root@ubuntu:/home/atguigu# python
Python 2.7.12 (default, Nov 19 2016, 06:48:10)
[GCC 5.4.0 20160609] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>>
KeyboardInterrupt
>>>
root@ubuntu:/home/atguigu# python3
Python 3.5.2 (default, Nov 17 2016, 17:05:23)
[GCC 5.4.0 20160609] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
root@ubuntu:/home/atguigu#
root@ubuntu:/home/atguigu#
```

### 18.4.2 在 Ubuntu 下开发一个 Python 程序

1) 执行 `vim hello.py` 编写 `hello.py`，内容为：

```python
print("hello,world!")
```

提示：如果 Ubuntu 没有 `vim`，我们可以根据提示信息安装一个 `vim`：

```bash
apt install vim
```

2) 执行 `python3 hello.py` 运行 `hello.py`：

```bash
root@ubuntu:/home/atguigu# ls
examples.desktop  hello.py  下载  公共的  图片  文档  ...
root@ubuntu:/home/atguigu# python3 hello.py
hello,world!
root@ubuntu:/home/atguigu# python hello.py
hello,world!
root@ubuntu:/home/atguigu# vim hello.py
root@ubuntu:/home/atguigu#
```
