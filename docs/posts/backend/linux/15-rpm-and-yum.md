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

### 15.1.1 介绍

RPM 是一种用于互联网下载包的打包及安装工具，包含在某些 Linux 分发版中，其生成的包文件以 `.rpm` 为扩展名。`RPM` 是 `RedHat Package Manager`（RedHat 软件包管理工具）的缩写，类似 Windows 的 `setup.exe`。虽然名称带有 RedHat 标志，但其设计理念是通用的，SUSE、RedHat、CentOS 等 Linux 分发版均有采用，可算是公认的行业标准。

### 15.1.2 rpm 包的简单查询指令

查询已安装的 rpm 列表：`rpm -qa | grep xx`。

案例：查询当前 Linux 是否安装了 `firefox`。

```bash
rpm -qa | grep firefox
```

![rpm -qa | grep firefox 查询已安装的 rpm 包](./images/ch15-001.png)

### 15.1.3 rpm 包名基本格式

以 `firefox-45.0.1-1.el6.centos.x86_64.rpm` 为例：

| 组成部分 | 示例 | 说明 |
| --- | --- | --- |
| 软件名 | `firefox` | 软件包名称 |
| 版本号 | `45.0.1-1` | 版本与发布次数 |
| 适用操作系统 | `el6.centos.x86_64` | 表示 CentOS 6.x 的 64 位系统 |

其中 `i686`、`i386` 表示 32 位系统，`noarch` 表示通用（不依赖 CPU 架构）。

### 15.1.4 rpm 包的其他查询指令

- `rpm -qa`：查询所安装的所有 rpm 软件包，可配合 `more` 分页显示，或通过 `grep` 按关键字筛选。

```bash
[root@hadoop1 桌面]# rpm -qa | grep jdk
[root@hadoop1 桌面]# rpm -qa | grep firefox
firefox-45.0.1-1.el6.centos.x86_64
[root@hadoop1 桌面]#
```

- `rpm -q <软件包名>`：查询软件包是否安装。

```bash
rpm -q firefox
```

- `rpm -qi <软件包名>`：查询已安装 rpm 包软件的信息（名称、版本、安装日期、大小、许可证等）。

```bash
[root@hadoop1 桌面]# rpm -qi firefox
Name        : firefox
Version     : 45.0.1
Release     : 1.el6.centos
Install Date: 2018年03月17日 星期六 21时17分02秒
Group       : Applications/Internet
Size        : 133048560
License     : MPLv1.1 or GPLv2+ or LGPLv2+
Signature   : RSA/SHA1, 2016年05月12日 星期四 18时50分20秒, Key ID 0946fca2c1
Source RPM  : firefox-45.0.1-1.el6.centos.src.rpm
Build Host  : worker1.bsy.centos.org
Relocations : (not relocatable)
Vendor      : CentOS
```

- `rpm -ql <软件包名>`：查询 rpm 包中的文件安装到了哪些位置。

```bash
[root@hadoop1 桌面]# rpm -ql firefox
/etc/firefox/pref
/usr/bin/firefox
/usr/lib64/firefox
/usr/lib64/firefox/LICENSE
/usr/lib64/firefox/application.ini
/usr/lib64/firefox/browser/blocklist.xml
/usr/lib64/firefox/browser/chrome
...
```

- `rpm -qf <文件全路径名>`：查询某个文件属于哪个 rpm 包，例如 `rpm -qf /root/install.log`。

```bash
[root@hadoop1 桌面]# rpm -qf /etc/passwd
setup-2.8.14-20.el6_4.1.noarch
[root@hadoop1 桌面]#
```

### 15.1.5 卸载 rpm 包

基本语法：

```bash
rpm -e <RPM 包名称>
```

应用案例：删除 `firefox` 软件包。

```bash
[root@hadoop1 桌面]# rpm -qf /etc/passwd
setup-2.8.14-20.el6_4.1.noarch
[root@hadoop1 桌面]# rpm -e firefox
[root@hadoop1 桌面]#
```

细节问题：

1) 如果其他软件包依赖于要卸载的软件包，卸载时会产生错误信息：

```bash
removing these packages would break dependencies:foo is needed by bar-1.0-1
```

2) 如果确实要删除 `foo` 这个 rpm 包，可增加 `--nodeps` 参数强制删除，但一般不推荐这样做，因为依赖该软件包的程序可能无法运行：

```bash
rpm -e --nodeps foo
```

### 15.1.6 安装 rpm 包

基本语法：

```bash
rpm -ivh <RPM 包全路径名称>
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `-i` | install，安装 |
| `-v` | verbose，显示详细信息 |
| `-h` | hash，显示进度条 |

应用实例：演示安装 `firefox` 浏览器。

先找到 `firefox` 的安装 rpm 包：需要挂载 CentOS 安装 ISO 文件，然后到 `/media/` 目录下查找 rpm 包。

```bash
cp firefox-45.0.1-1.el6.centos.x86_64.rpm /opt/
cd /opt/
rpm -ivh firefox-45.0.1-1.el6.centos.x86_64.rpm
```

![rpm -ivh 安装 firefox 软件包](./images/ch15-007.jpeg)

## 15.2 yum

### 15.2.1 介绍

`Yum` 是一个 Shell 前端软件包管理器，基于 `RPM` 包管理，能够从指定的服务器自动下载 `RPM` 包并安装，自动处理依赖性关系，一次安装所有依赖的软件包。使用 `yum` 的前提是可以联网。

![yum 工作原理：Linux 联网从 yum 服务器获取 RPM 包](./images/ch15-008.png)

### 15.2.2 yum 的基本指令

- `yum list | grep xx`：查询 yum 服务器是否有需要安装的软件。
- `yum install xxx`：下载并安装指定的 yum 包。

### 15.2.3 yum 应用实例

案例：使用 `yum` 的方式安装 `firefox`。

1) 先查看 `firefox` 的 rpm 包在 yum 服务器上是否存在：

```bash
[root@hadoop1 opt]# yum list | grep firefox
firefox.x86_64                    45.0.1-1.el6.centos
cda-CentOS-201605220104.x86_64/6.8
firefox.i686                      52.7.0-1.el6.centos
firefox.x86_64                    52.7.0-1.el6.centos
[root@hadoop1 opt]#
```

2) 安装（会安装最新版本）：

```bash
yum install firefox
```

安装完成，终端提示「完毕！」。

![yum install firefox 安装完成](./images/ch15-010.png)
