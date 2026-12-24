---
title: 第 13 章 实操篇网络配置
excerpt: Linux 课程第 13 章：实操篇网络配置。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 13 章 实操篇网络配置

## 13.1 Linux 网络配置原理图（含虚拟机）

本课程实验环境采用 VMware NAT（Network Address Translation，网络地址转换）模式：虚拟机通过宿主机的 VMnet8 虚拟网卡共享宿主机网络访问外网，宿主机与虚拟机之间经由虚拟网关通信。该模式无需为虚拟机分配局域网独立 IP，便于在单机上搭建相对隔离且可访问外网的学习环境。

![VMware NAT 网络配置原理图](./images/ch13-001.png)

## 13.2 查看网络 IP 和网关

### 13.2.1 查看虚拟网络编辑器

在 VMware 中通过「编辑 → 虚拟网络编辑器」查看并管理虚拟网络（如 VMnet8）的子网与 NAT 参数。

![VMware 虚拟网络编辑器入口](./images/ch13-002.png)

### 13.2.2 修改 IP 地址（修改虚拟网络的 IP）

以管理员权限在虚拟网络编辑器中调整 NAT 模式对应的子网 IP 与子网掩码。修改后需保证宿主 VMnet8、虚拟网关与虚拟机地址处于同一网段，否则将导致通信失败。

![修改 VMnet8 子网 IP 地址](./images/ch13-003.png)

### 13.2.3 查看网关

在「NAT 设置」中可查看虚拟 NAT 网关地址，该地址应作为虚拟机网卡配置中的网关（`GATEWAY`）值。

![查看 NAT 网关地址](./images/ch13-004.png)

### 13.2.4 查看 Windows 环境中 VMnet8 的网络配置（`ipconfig` 指令）

1) 在 Windows 命令行执行 `ipconfig`，查看 VMnet8 适配器的 IP 地址与子网掩码
2) 通过「控制面板 → 网络和共享中心 → 更改适配器设置」查看图形界面配置

![Windows VMnet8 网络配置](./images/ch13-005.png)

## 13.3 ping 测试主机之间网络连通

### 13.3.1 基本语法

`ping` <目的主机>（基于 ICMP 回显请求与应答探测目标主机的可达性、往返时延及丢包率，用于验证网络连通性）

### 13.3.2 应用实例

案例：通过域名 `www.baidu.com` 验证当前虚拟机能否访问外部网络，同时检验 DNS 解析是否正常。

```bash
[root@hadoop100 桌面]# ping www.baidu.com
```

说明：收到连续回显应答表明链路与域名解析正常；若提示 `unknown host` 需检查 DNS 配置，若请求超时则需排查网关、防火墙或 NAT 设置。

## 13.4 Linux 网络环境配置

### 13.4.1 方法一：DHCP 自动获取

![通过图形界面配置 DHCP 自动获取 IP](./images/ch13-006.png)

说明：由 DHCP 服务器在系统启动时自动分配 IP、子网掩码、网关与 DNS 参数，配置简单，适用于客户端或临时环境。其局限在于地址随租约变化可能发生改变，无法保证重启后地址固定，因此不适用于需要稳定提供服务的服务器。

### 13.4.2 方法二：配置静态 IP

- **说明**

  通过编辑网卡配置文件静态指定 IP、网关与 DNS，使地址在重启后保持不变并可正常访问外网（服务器环境推荐）。使用 `vi` 编辑网卡配置文件：

  ```bash
  vi /etc/sysconfig/network-scripts/ifcfg-eth0
  ```

- **要求**

  将网卡配置为静态 IP `192.168.184.130`，并确保网关与 DNS 同 VMnet8 子网规划一致。

  ![编辑 ifcfg-eth0 配置静态 IP](./images/ch13-007.png)

- **生效方式**

  配置文件修改完成后，需重启网络服务或系统使新参数生效：

  1) 重启网络服务：

     ```bash
     service network restart
     ```

  2) 或执行 `reboot` 重启系统（两种方式任选其一）。

    `ifcfg-eth0` 文件各字段说明：

    ```ini
    DEVICE=eth0                #接口名（设备,网卡）
    HWADDR=00:0C:2x:6x:0x:xx  #MAC地址
    TYPE=Ethernet              #网络类型（通常是Ethernet）
    UUID=926a57ba-92c6-4231-bacb-f27e5e6a9f44 #随机id
    #系统启动的时候网络接口是否有效（yes/no）
    ONBOOT=yes
    # IP的配置方法[none|static|bootp|dhcp]（引导时不使用协议|静态分配IP|BOOTP协议|DHCP协议）
    BOOTPROTO=static
    #IP地址
    IPADDR=192.168.184.130
    #网关
    GATEWAY=192.168.184.2
    #域名解析器
    DNS1=192.168.184.2
    ```
