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

`apt` 是 `Advanced Packaging Tool` 的简称，是一款安装包管理工具。在 Ubuntu 下，我们可以使用 `apt` 命令进行软件包的安装、删除、清理等，类似于 Windows 中的软件管理工具。

Ubuntu 软件管理的原理示意图：

![apt 软件管理网络原理图：Linux 系统（Ubuntu）的 apt 工具、apt 指令依据 /etc/apt/sources.list 中指定的官方软件仓库地址（美国），经网关与网络访问美国的 Ubuntu 软件仓库](./images/ch19-001.png)

## 19.2 Ubuntu 软件操作的相关命令

| 命令 | 说明 |
| --- | --- |
| `sudo apt-get update` | 更新源 |
| `sudo apt-get install package` | 安装包 |
| `sudo apt-get remove package` | 删除包 |
| `sudo apt-cache search package` | 搜索软件包 |
| `sudo apt-cache show package` | 获取包的相关信息，如说明、大小、版本等 |
| `sudo apt-get install package --reinstall` | 重新安装包 |
| `sudo apt-get -f install` | 修复安装 |
| `sudo apt-get remove package --purge` | 删除包，包括配置文件等 |
| `sudo apt-get build-dep package` | 安装相关的编译环境 |
| `sudo apt-get upgrade` | 更新已安装的包 |
| `sudo apt-get dist-upgrade` | 升级系统 |
| `sudo apt-cache depends package` | 了解使用该包依赖哪些包 |
| `sudo apt-cache rdepends package` | 查看该包被哪些包依赖 |
| `sudo apt-get source package` | 下载该包的源代码 |

## 19.3 更新 Ubuntu 软件下载地址

### 19.3.1 原理示意图

![更新软件源后的 apt 网络原理图：/etc/apt/sources.list 由美国官方软件仓库地址改为清华的 Ubuntu 软件镜像地址，经国内网络访问镜像仓库](./images/ch19-002.png)

### 19.3.2 寻找国内镜像源

https://mirrors.tuna.tsinghua.edu.cn/

所谓的镜像源：可以理解为提供下载软件的地方，比如 Android 手机上可以下载软件的安卓市场；iOS 手机上可以下载软件的 AppStore。

![清华大学开源软件镜像站首页及镜像列表（Apache、CentOS、Cygwin、Debian、EPEL 等）](./images/ch19-003.png)

![清华大学开源软件镜像站 Ubuntu 镜像使用帮助页面，列出各 Ubuntu 版本并用红框标出所选版本](./images/ch19-005.png)

### 19.3.3 备份 Ubuntu 默认的源地址

查看默认源地址 `/etc/apt/sources.list`（其中为美国官方软件仓库地址，需先备份一份再修改）：

```bash
atguigu@ubuntu:/etc/apt$ pwd
/etc/apt
atguigu@ubuntu:/etc/apt$ ls
apt.conf.d     sources.list     trusted.gpg
preferences.d  sources.list.d   trusted.gpg~
sources.bak    sources.list.save  trusted.gpg.d
atguigu@ubuntu:/etc/apt$ cat sources.list
# deb cdrom:[Ubuntu 16.04.2 LTS _Xenial Xerus_ - Release amd64 (20170215.2)]/ xenial main restricted
...
deb http://us.archive.ubuntu.com/ubuntu/ xenial main restricted
# deb-src http://us.archive.ubuntu.com/ubuntu/ xenial main restricted

## Major bug fix updates produced after the final release of the
## distribution.
deb http://us.archive.ubuntu.com/ubuntu/ xenial-updates main restricted
# deb-src http://us.archive.ubuntu.com/ubuntu/ xenial-updates main restricted

## N.B. software from this repository is ENTIRELY UNSUPPORTED by the ...
```

备份默认的源地址（在 `/etc/apt` 目录下执行，等同于 `sudo cp /etc/apt/sources.list /etc/apt/sources.list.backup`）：

```bash
atguigu@ubuntu:/etc/apt$ ls
apt.conf.d     sources.list     trusted.gpg
preferences.d  sources.list.d   trusted.gpg~
sources.bak    sources.list.save  trusted.gpg.d
atguigu@ubuntu:/etc/apt$ cp sources.list sources.list.backup
cp：无法创建普通文件'sources.list.backup'：权限不够
atguigu@ubuntu:/etc/apt$ sudo cp sources.list sources.list.backup
atguigu@ubuntu:/etc/apt$ ls
apt.conf.d     sources.list     sources.list.save  trusted.gpg.d
preferences.d  sources.list.backup  trusted.gpg
sources.bak    sources.list.d    trusted.gpg~
```

### 19.3.4 更新源服务器列表

切换到 root 用户后清空 `sources.list`，用 `vim sources.list` 将清华镜像地址拷贝到该文件，再执行 `sudo apt-get update` 更新 Ubuntu 的软件列表：

```bash
atguigu@ubuntu:/etc/apt$ echo '' > sources.list
bash: sources.list: 权限不够
atguigu@ubuntu:/etc/apt$ sudo echo '' > sources.list
bash: sources.list: 权限不够
atguigu@ubuntu:/etc/apt$ su root
密码：
root@ubuntu:/etc/apt# echo '' > sources.list
root@ubuntu:/etc/apt# vim sources.list
root@ubuntu:/etc/apt# exit
exit
atguigu@ubuntu:/etc/apt$ sudo apt-get update
获取:5 https://mirrors.tuna.tsinghua.edu.cn/ubuntu xenial/main amd64 Packages [...]
获取:6 https://mirrors.tuna.tsinghua.edu.cn/ubuntu xenial/main i386 Packages [...]
```

## 19.4 Ubuntu 软件安装、卸载的最佳实践

### 19.4.1 案例说明：使用 apt 完成安装和卸载 vim 软件，并查询 vim 软件的信息

卸载 `vim`：

```bash
atguigu@ubuntu:/etc/apt$ sudo apt-get remove vim
正在读取软件包列表... 完成
正在分析软件包的依赖关系树
正在读取状态信息... 完成
下列软件包是自动安装的并且现在不需要了：
  vim-runtime
使用 'sudo apt autoremove' 来卸载它(它们)。
下列软件包将被【卸载】：
  vim
升级了 0 个软件包，新安装了 0 个软件包，要卸载 1 个软件包，有 502 个 ...
解压缩后将会空出 2,458 kB 的空间。
您希望继续执行吗？ [Y/n] Y
(正在读取数据库 ... 系统当前共安装有 178840 个文件和目录。)
正在卸载 vim (2:7.4.1689-3ubuntu1.2) ...
update-alternatives: 使用 /usr/bin/vim.tiny 来在自动模式中提供 /usr/ ...
...
```

安装 `vim`：

```bash
... " vim-nox-py2
请尝试：sudo apt install <选定的软件包>
atguigu@ubuntu:/etc/apt$ sudo apt-get install vim
正在读取软件包列表... 完成
正在分析软件包的依赖关系树
正在读取状态信息... 完成
建议安装：
  ctags vim-doc vim-scripts
下列【新】软件包将被安装：
  vim
升级了 0 个软件包，新安装了 1 个软件包，要卸载 0 个软件包，有 ...
需要下载 1,036 kB 的归档。
解压缩后会消耗 ... 的额外空间。
```

查询 `vim` 软件包的信息：

```bash
...guigu@ubuntu:/etc/apt$ sudo apt-cache show vim
...ckage: vim
...chitecture: amd64
...rsion: 2:7.4.1689-3ubuntu1.2
...iority: optional
...ction: editors
```

## 19.5 使用 SSH 远程登录 Ubuntu

### 19.5.1 ssh 介绍

`SSH` 为 `Secure Shell` 的缩写，由 IETF 的网络工作小组（`Network Working Group`）所制定；`SSH` 为建立在应用层和传输层基础上的安全协议。

`SSH` 是目前较可靠，专为远程登录会话和其他网络服务提供安全性的协议。常用于远程登录，以及用户之间进行资料拷贝。几乎所有 UNIX 平台—包括 HP-UX、Linux、AIX、Solaris、`Digital UNIX`、Irix，以及其他平台，都可运行 `SSH`。

使用 `SSH` 服务，需要安装相应的服务器和客户端。客户端和服务器的关系：如果 A 机器想被 B 机器远程控制，那么 A 机器需要安装 `SSH` 服务器，B 机器需要安装 `SSH` 客户端。

和 CentOS 不一样，Ubuntu 默认没有安装 SSHD 服务，因此，我们不能进行远程登录。

### 19.5.2 原理示意图

![SSH 远程登录原理示意图：Windows 客户机通过 Secure Shell 客户端向 Linux 服务器发送远程登录请求，Linux 服务器上的 SSHD 服务响应并提供远程登录会话](./images/ch19-012.png)

## 19.6 使用 ssh 远程登录 Ubuntu

### 19.6.1 安装 SSH 和启用

```bash
sudo apt-get install openssh-server
```

执行上面指令后，在当前这台 Linux 上就安装了 `SSH` 服务端和客户端。

```bash
service sshd restart
```

执行上面的指令，就启动了 `sshd` 服务，会监听端口 22：

```text
Proto Recv-Q Send-Q Local Address           Foreign Address ...
PID/Program name
tcp        0      0 127.0.0.1:53            0.0.0.0:*
-
tcp        0      0 0.0.0.0:22              0.0.0.0:*
-
tcp        0      0 127.0.0.1:631           0.0.0.0:*
-
tcp6       0      0 :::22                   :::*
-
```

### 19.6.2 在 Windows 使用 XShell5/XFTP5 登录 Ubuntu

前面我们已经安装了 XShell5，直接使用即可。

注意：使用 atguigu 用户登录，需要的时候再 `su -` 切换成 root 用户。

![Xftp 5 文件传输界面：左侧为 Windows 本地文件目录，右侧为 Ubuntu 远程目录 /home/atguigu](./images/ch19-014.png)

### 19.6.3 从 Linux 系统客户机远程登录 Linux 系统服务机

首先，我们需要在 Linux 的系统客户机也要安装 `openssh-server`。

基本语法：

```bash
ssh 用户名@IP
```

例如：`ssh atguigu@192.168.188.131`。

使用 `ssh` 访问，如访问出现错误，可查看是否有该文件 `~/.ssh/known_ssh`，尝试删除该文件解决。

登出命令：`exit` 或者 `logout`。
