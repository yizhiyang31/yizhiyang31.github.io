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

## 5.1 为什么需要远程登录 Linux

### 5.1.1 示意图

![远程登录 Linux 系统示意图](./images/linux_p31_remote-login-beautified.drawio.svg)

### 5.1.2 说明

公司开发时的典型情况如下：

1) Linux 服务器由开发小组共享。
2) 正式上线的项目运行在公网上。
3) 因此程序员需要远程登录到 CentOS，进行项目管理或开发。
4) 画出简单的网络拓扑示意图有助于理解（见上图）。
5) 常用的远程登录客户端有 Xshell 5、Xftp 5，本课程学习这两个工具，其它远程工具大同小异。

## 5.2 远程登录 Linux——Xshell 5

Xshell 是目前最好的远程登录 Linux 的软件，速度流畅并完美解决了中文乱码问题，是程序员首选的软件。

Xshell 是一个强大的安全终端模拟软件，支持 SSH1、SSH2 以及 `Microsoft Windows` 平台的 TELNET 协议，可以在 Windows 界面下访问远端不同系统下的服务器，达到远程控制终端的目的。

特别说明：要能通过 `Xshell 5` 远程访问 Linux 系统，前提是该 Linux 已启用 SSHD 服务，该服务监听 22 号端口。

## 5.3 安装 Xshell 5 并使用

### 5.3.1 安装过程

1) 从官网下载 Xshell 5 安装包，个人/学校使用可选择免费授权。
2) 双击安装程序，按向导提示操作：接受许可协议 → 选择安装目录 → 选择快捷方式位置 → 点击“安装”。
3) 安装完成后启动 Xshell 5，若提示授权，选择免费授权并填写姓名和邮箱即可。

### 5.3.2 Xshell 5 的关键配置

![Xshell5 关键配置](./images/linux_p32_xshell-config-beautified.drawio.svg)

新建会话（`文件` → `新建`），在“连接”页填写：

| 配置项 | 示例值 | 说明 |
| --- | --- | --- |
| 名称 | `192.168.184.128` | 会话名称，可自定义 |
| 协议 | `SSH` | 远程连接协议 |
| 主机 | `192.168.184.128` | 要连接的 Linux 的 IP 地址 |
| 端口号 | `22` | SSH 默认端口 |

点击“确定”后双击会话，输入用户名 `root` 和密码即可登录。

### 5.3.3 远程登录后的操作

登录成功后即可使用指令操作 Linux 系统，例如 `ls -l` 查看当前目录内容：

![Xshell5 远程登录成功界面](./images/linux_p33_img1.jpeg)

## 5.4 远程上传下载文件 Xftp 5

### 5.4.1 Xftp 5 软件介绍

Xftp 是一个基于 Windows 平台的功能强大的 SFTP、FTP 文件传输软件。使用 Xftp 后，Windows 用户能安全地在 `UNIX/Linux` 和 `Windows PC` 之间传输文件。

### 5.4.2 Xftp 5 的安装

安装过程与 Xshell 类似：从官网下载 Xftp 5 安装包，双击运行后按向导提示完成安装（接受许可协议 → 选择安装目录 → 安装），个人/学校使用同样选择免费授权。

### 5.4.3 Xftp 5 的配置和使用

![Xftp5 关键配置](./images/linux_p34_xftp-config-beautified.drawio.svg)

新建会话，在“常规”页填写：

| 配置项 | 示例值 | 说明 |
| --- | --- | --- |
| 名称 | `myftp5` | 会话名称，可自定义 |
| 主机 | `192.168.184.128` | 要连接的 Linux 的 IP 地址 |
| 协议 | `SFTP` | 安全文件传输协议 |
| 端口号 | `22` | 默认端口 |
| 方法 | `Password` | 密码认证 |
| 用户名 | `root` | 用于文件传输的用户名 |
| 密码 | 对应用户密码 | — |

连接成功后，左侧显示 Windows 本地文件，右侧显示 Linux 远程目录，通过拖拽即可完成上传和下载：

![Xftp5 连接成功界面](./images/linux_p35_xftp-connected-beautified.drawio.svg)

### 5.4.4 解决 Xftp 5 中文乱码问题

![Xftp5 中文乱码设置](./images/linux_p36_xftp-encoding-fix-beautified.drawio.svg)

说明：打开会话属性，切换到“选项”标签页，在“连接”区域勾选“使用 UTF-8 编码”，点击“确定”后刷新远程目录，即可解决中文乱码。
