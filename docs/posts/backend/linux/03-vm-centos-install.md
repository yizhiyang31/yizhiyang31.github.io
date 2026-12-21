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

## 3.1 安装 VM 和 CentOS

学习 Linux 需要一个环境：先在 Windows 上通过虚拟机软件创建一台虚拟机，再在虚拟机中安装 CentOS 系统。

1) 先安装虚拟机软件 `VMware Workstation 12`（VM12）。
2) 再安装 Linux 系统（`CentOS 7`）。
3) 原理示意图：Windows 宿主机 → VMware 虚拟机 → CentOS 系统。

![Windows、VM 与 CentOS 的关系](./images/linux_p22_img1-beautified.png)

## 3.2 VM 软件和 CentOS 的安装软件

课程使用的安装资料包含以下两个文件：

| 文件 | 说明 |
| --- | --- |
| `VMware-workstation-full-12.1.0-3272444.exe` | VMware Workstation 12.1.0 完整安装包 |
| `ckey.txt` | 配套的授权密钥文件 |

CentOS 7 镜像可从以下地址下载（7.9.2009 为最终版本）：

- 阿里云镜像（推荐）：https://mirrors.aliyun.com/centos-vault/7.9.2009/isos/x86_64/
- 官方 CentOS Vault：https://vault.centos.org/7.9.2009/isos/x86_64/
- 清华镜像：https://mirrors.tuna.tsinghua.edu.cn/centos-vault/7.9.2009/isos/

常用镜像为 `CentOS-7-x86_64-DVD-2009.iso`（4.4 GB，含常用软件），下载后可用 `sha256sum -c sha256sum.txt` 校验镜像完整性。

![CentOS 镜像下载地址](./images/linux_p23_img1.jpeg)

## 3.3 VM 安装的步骤

1) 进入 BIOS（开机按 `F2` 或 `F10`）开启虚拟化设备支持（Intel VT-x / AMD-V），否则无法运行 64 位虚拟机。
2) 安装虚拟机软件（VM12）。课堂上老师先卸载已有版本再重新安装做演示，基本一路“下一步”即可。

## 3.4 CentOS 安装的步骤

1) 创建虚拟机（分配磁盘空间、内存等）。
2) 配置网络连接时，有三种形式需要注意：

![虚拟机网络连接三种形式](./images/linux_p23_img2-beautified.png)

| 模式 | 说明 |
| --- | --- |
| 桥接（Bridged） | Linux 可以和局域网内其它系统通信，但可能造成 IP 冲突。 |
| NAT（网络地址转换） | Linux 可以访问外网，且不会造成 IP 冲突，是最常用的上网方式。 |
| 仅主机（Host-only） | Linux 是一台独立的主机，只能与宿主机通信，不能访问外网。 |

3) 开始安装系统（CentOS 7），具体过程看老师的演示。

## 3.5 CentOS 的终端使用和联网

### 3.5.1 终端的使用

在 CentOS 桌面点击鼠标右键，选择“在终端中打开”即可进入命令行终端。

![CentOS 终端使用](./images/linux_p24_terminal-beautified.drawio.svg)

### 3.5.2 配置网络，连接外网

点击桌面右上角的网络图标（两个小电脑），启用对应网卡即可连接到网络并上网。CentOS 7 采用可预测网卡命名，如 `ens33`、`ens160`，不再使用 `eth0`；可在终端执行 `ip addr` 查看实际网卡名。

![CentOS 启用网络](./images/linux_p24_network-beautified.drawio.svg)

## 3.6 vmtools 安装

### 3.6.1 介绍

vmtools 是 VMware 提供的增强工具，安装后可以：

1) 在 Windows 和 CentOS 系统之间直接粘贴命令。
2) 设置 Windows 和 CentOS 的共享文件夹，实现双向文件传输。
3) 示意图：Windows ↔ 共享文件夹（`d:/myshare`）↔ CentOS。

![Windows 与 CentOS 共享文件夹](./images/linux_p25_img1-beautified.png)

## 3.7 vmtools 的安装和使用

### 3.7.1 安装 vmtools 的步骤

1. 启动并进入 CentOS 系统。
2. 点击 VMware 菜单 → `VM` → `Install VMware Tools`。
3. CentOS 桌面会出现一个 vmtools 安装包。
4. 右键解压，得到安装文件。
5. 进入解压后的目录：`/root/桌面/vmware-tools-distrib/`。
6. 执行安装脚本 `./vmware-install.pl`。
7. 全部使用默认设置即可（一路回车）。
8. 执行 `reboot` 重新启动系统即可生效。

### 3.7.2 使用 vmtools 设置 Windows 和 Linux 的共享文件夹

1) 菜单 → `VM` → `Settings`，按图示设置即可。
   - 注意：设置选项为 `Always enabled`（始终启用），这样才能读写。
2) 在 Windows 端指定共享目录，例如 `d:/share`（课程演示中使用 `c:/myDir`，并在其中新建 `hello.txt` 文件），两个系统即可读写该目录中的文件。
3) 在 CentOS 中进入 `/mnt/hgfs/`，即可看到设置的共享目录，打开后可以读写其中的 `hello.txt`。
