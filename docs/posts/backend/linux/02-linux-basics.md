---
title: 第 2 章 基础篇 Linux 入门
excerpt: Linux 课程第 2 章：基础篇 Linux 入门。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 2 章 基础篇 Linux 入门

## 2.1 Linux 介绍

1. Linux 怎么读 【里纽克斯，利尼克斯，里纳克斯】  
2. Linux 是一款操作系统，免费，开源，安全，高效，稳定，处理高并发非常强悍，现在很多的企业级的项目都部署到`Linux/unix` 服务器运行。  
3. Linux 创始人-linux 林纳斯  
![第 16 页图片 1](./images/linux_p16_img1-beautified.png)
4. Linux 的吉祥物  
<div align="center">

![Linux 吉祥物 Tux](./images/linux_p16_tux-beautified.drawio.svg)

</div>

5. Linux 的主要的发行版  
![Linux 主要发行版关系图](./images/linux_p17_img1-beautified.png)
6. 目前主要的操作系统有windows, android ，车载系统,linux 等。  
![目前主要的操作系统](./images/linux_p17_img2-beautified.png)

## 2.2 unix 是怎么来的

20 世纪 70 年代，贝尔实验室的 Ken Thompson 和 Dennis Ritchie 开发出了 UNIX 操作系统。UNIX 凭借稳定、多用户、多任务等特性，对后来的操作系统产生了深远影响。

到了 80 年代，UNIX 逐渐被各大厂商商业化，衍生出许多收费的商业版本，例如 IBM 的 AIX、Sun 的 Solaris、HP 的 HP-UX 等。这些系统虽然强大，但价格昂贵、源码封闭，普通用户难以免费获取和修改。

![Linux 与 Unix 的关系](./images/linux_p18_img1-beautified.png)

## 2.3 Linux 是怎么来的

在 UNIX 商业化的背景下，Richard Stallman 于 1983 年发起了伟大的 GNU 计划，倡导自由软件运动，主张：

- 用户应能免费阅读和修改源代码；
- 软件公司靠提供服务与培训盈利。

GNU 计划陆续开发出了 Emacs 编辑器、GNU Shell、DBMS 数据库等大量自由软件，但始终缺少一个真正可用的操作系统内核。与此同时，Linus Torvalds 于 1991 年开发出了 Linux 内核，并以 GPL 协议开源。

最终，GNU 的这些应用软件与 Linux 内核相互结合，形成了完整的 GNU/Linux 系统，也就是我们今天常说的 Linux。其层次关系由内到外依次为：硬件（Hardware Kernel）→ Linux 内核 → GNU Shell → 编辑器、桌面、DBMS 等上层应用。

![GNU 与 Linux 的层次关系](./images/linux_p19_img1-beautified.png)

## 2.4 linux 和unix 关系一览图
![Unix 与 Linux 发行版关系图](./images/linux_p20_img1-beautified.png)

## 2.5 linux 和Windows 比较
| 比较 | Window | Linux |
| --- | --- | --- |
| 免费与收费 | 收费且很贵 | Linux 免费或少许费用。 |
| 软件与支持 | 数量和质量的优势，不过大部分为收费软件；由微软官方提供支持和服务； | 开源自由软件，用户可以修改定制和再发布，由于基本免费没有资金支持，部分软件质量和体验欠缺；有全球所有的 Linux 开发者和自由软件社区提供支持。 |
| 安全性 | 三天两头打补丁安装系统安全更新，还是会中病毒木马； | 要说 Linux 没有安全问题，那当然是不可能的，这一点仁者见仁智者见智，相对来说肯定比 Windows 平台要更加安全 |
| 使用习惯 | 普通用户基本都是纯图形界面下操作使用，依靠鼠标和键盘完成一切操作，用户上手容易入门简单； | 兼具图形界面操作和完全的命令行操作，可以只用键盘完成一切操作，新手入门较困难，需要一些学习和指导，一旦熟练之后效率极高。 |
| 可定制性 | 封闭的，系统可定制性很差； | 开源，可定制化非常强。 |
| 应用场景 | 桌面操作系统主要使用的是 window。 | 支撑百度，谷歌，淘宝等应用软件和服务的，是后台成千上万的 Linux 服务器主机。世界上大部分软件和服务都是运行在 Linux 之上的。 |