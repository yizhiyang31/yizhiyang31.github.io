---
title: 第 15 章 实操篇 RPM 和 YUM
excerpt: Linux 课程第 15 章：实操篇 RPM 和 YUM。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 15 章 实操篇 RPM 和 YUM

## 15.1 rpm 包的管理

### 15.1.1 介绍：

一种用于互联网下载包的打包及安装工具，它包含在某些Linux 分发版中。它生成具有.`RPM`  
扩展名的文件。`RPM` 是`RedHat Package Manager`（RedHat 软件包管理工具）的缩写，类似windows  
的setup.exe，这一文件格式名称虽然打上了RedHat 的标志，但理念是通用的。  
Linux 的分发版本都有采用（suse,redhat, centos 等等），可以算是公认的行业标准了。  
### 15.1.2 rpm 包的简单查询指令：

查询已安装的`rpm` 列表 `rpm` –qa|`grep xx`  
请查询看一下，当前的Linux 有没有安装`firefox .`  
![第 126 页图片 1](./images/linux_p126_img1.jpeg)

### 15.1.3 rpm 包名基本格式：

一个`rpm` 包名：firefox-45.0.1-1.el6.centos.x86_64.rpm  
名称:firefox  
版本号：45.0.1-1  

<!-- PDF 第 127 页 -->

适用操作系统: el6.centos.x86_64  
表示centos6.x 的64 位系统  
如果是i686、i386 表示32 位系统，noarch 表示通用。。  
### 15.1.4 rpm 包的其它查询指令：

`rpm -qa :`查询所安装的所有`rpm` 软件包  
`rpm -qa` | `more` [分页显示]  
```bash
rpm -qa | grep X [rpm -qa | grep firefox ]
```

![第 127 页图片 1](./images/linux_p127_img1.jpeg)

`rpm -q` 软件包名:查询软件包是否安装  
```bash
rpm -q firefox
```

`rpm -qi` 软件包名：查询软件包信息  

<!-- PDF 第 128 页 -->

![第 128 页图片 1](./images/linux_p128_img1.jpeg)

```bash
rpm -qi file
```

`rpm -ql` 软件包名:查询软件包中的文件  
```bash
rpm -ql firefox
```

![第 128 页图片 2](./images/linux_p128_img2.jpeg)

`rpm -qf` 文件全路径名查询文件所属的软件包  
```bash
rpm -qf /etc/passwd
rpm -qf /root/install.log
```

![第 128 页图片 3](./images/linux_p128_img3.jpeg)


<!-- PDF 第 129 页 -->

### 15.1.5 卸载rpm 包：

•基本语法  
`rpm -e RPM` 包的名称  
•应用案例  
1) 删除firefox 软件包  
![第 129 页图片 1](./images/linux_p129_img1.jpeg)

•细节问题  
1) 如果其它软件包依赖于您要卸载的软件包，卸载时则会产生错误信息。  
如： \$ `rpm -e foo`  
```bash
removing these packages would break dependencies:foo is needed by bar-1.0-1
```

2) 如果我们就是要删除foo 这个`rpm` 包，可以增加参数--nodeps ,就可以强制删除，但是一般  
不推荐这样做，因为依赖于该软件包的程序可能无法运行  
如：\$ `rpm -e --nodeps foo`  
带上--nodeps 就是强制删除。  
### 15.1.6 安装rpm 包：

•基本语法  
`rpm -ivh RPM` 包全路径名称  

<!-- PDF 第 130 页 -->

•参数说明  
`i=install` 安装  
`v=verbose` 提示  
`h=hash` 进度条  
•应用实例  
1) 演示安装firefox 浏览器  
步骤先找到firefox 的安装`rpm` 包,你需要挂载上我们安装centos 的iso 文件，然后到/`media/`下去  
找`rpm` 找。  
```bash
cp firefox-45.0.1-1.el6.centos.x86_64.rpm /opt/
```

![第 130 页图片 1](./images/linux_p130_img1.jpeg)

## 15.2 yum

### 15.2.1 介绍：

`Yum` 是一个Shell 前端软件包管理器。基于`RPM` 包管理，能够从指定的服务器自动下载`RPM` 包  
并且安装，可以自动处理依赖性关系，并且一次安装所有依赖的软件包。使用`yum` 的前提是可以联  
网。  

<!-- PDF 第 131 页 -->

![第 131 页图片 1](./images/linux_p131_img1.jpeg)

### 15.2.2 yum 的基本指令

•查询`yum` 服务器是否有需要安装的软件  
`yum list`|`grep xx` 软件列表  
•安装指定的`yum` 包  
`yum install xxx` 下载安装  
### 15.2.3 yum 应用实例：

案例：请使用`yum` 的方式来安装firefox  
1) 先查看一下`firefox rpm` 在`yum` 服务器有没有  
![第 131 页图片 2](./images/linux_p131_img2.jpeg)

2) 安装  
```bash
yum install firefox
```


<!-- PDF 第 132 页 -->

会安装最新版本的软件。  
成功！  
![第 132 页图片 1](./images/linux_p132_img1.jpeg)


<!-- PDF 第 133 页 -->
