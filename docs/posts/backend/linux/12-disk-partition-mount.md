---
title: 第 12 章 实操篇 Linux 磁盘分区、挂载
excerpt: Linux 课程第 12 章：实操篇 Linux 磁盘分区、挂载。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 12 章 实操篇 Linux 磁盘分区、挂载

## 12.1 分区基础知识

### 12.1.1 分区的方式

1) MBR 分区：

   - 最多支持四个主分区。
   - 系统只能安装在主分区。
   - 扩展分区要占一个主分区。
   - MBR 最大只支持 2TB，但拥有最好的兼容性。

2) GPT 分区：

   - 支持的主分区数量远多于 MBR（实际受操作系统限制，如 Windows 下最多 128 个分区）。
   - 最大支持 18EB 的大容量（`1EB=1024PB`，`1PB=1024TB`）。
   - Windows 7 64 位以后支持 GPT。

### 12.1.2 Windows 下的磁盘分区

![Windows 下的磁盘分区（MBR）](./images/ch12-001.png)

## 12.2 Linux 分区

### 12.2.1 原理介绍

1) 对 Linux 而言，无论划分多少个分区、分别分配给哪个目录，最终都统一归入唯一的根目录与单一文件树；每个分区只是整个文件系统的组成部分。
2) Linux 通过「挂载」机制将分区与目录关联：把某个分区挂载到指定目录后，访问该目录即等同于访问该分区的存储空间。
3) 示意图：

![Linux 分区与挂载原理示意图](./images/ch12-002.png)

### 12.2.2 硬盘说明

1) Linux 硬盘主要分为 IDE 与 SCSI 两类，目前以 SCSI（含 SATA/SAS 等）设备为主。
2) IDE 硬盘的设备名为 `hdx~`：`hd` 表示设备类型（IDE 硬盘），`x` 为盘号（`a` 主盘、`b` 从盘、`c` 辅助主盘、`d` 辅助从盘），`~` 为分区号（1～4 为主分区或扩展分区，5 起为逻辑分区）。例如 `hda3` 表示第一块 IDE 硬盘的第 3 个主分区或扩展分区，`hdb2` 表示第二块 IDE 硬盘的第 2 个主分区或扩展分区。
3) SCSI 硬盘标识为 `sdx~`，以 `sd` 表示设备类型，盘号与分区号的规则与 IDE 硬盘一致。

### 12.2.3 使用 lsblk 指令查看当前系统的分区情况

![lsblk -f 查看系统分区与挂载情况](./images/ch12-003.png)

![lsblk 查看分区大小与挂载点](./images/ch12-004.png)

## 12.3 挂载的经典案例

需求：为 Linux 系统新增一块硬盘，并将其挂载到 `/home/newdisk`。

![新增 2G 硬盘挂载到 /home/newdisk 示意图](./images/ch12-005.png)

### 12.3.1 如何增加一块硬盘

1) 虚拟机添加硬盘。
2) 分区：`fdisk /dev/sdb`。
3) 格式化：`mkfs -t ext4 /dev/sdb1`。
4) 挂载：先创建 `/home/newdisk`，再执行 `mount /dev/sdb1 /home/newdisk`。
5) 设置自动挂载（永久挂载，重启系统后仍然挂载到 `/home/newdisk`），编辑 `/etc/fstab` 并添加如下配置：

```bash

vim /etc/fstab
/dev/sdb1 /home/newdisk ext4 defaults 0 0
```

## 12.4 具体的操作步骤整理

### 12.4.1 虚拟机增加硬盘：步骤 1

在【虚拟机】菜单中选择【设置】，在设备列表中添加硬盘，按向导提示完成，仅需按需调整磁盘大小；完成后重启系统以识别新硬盘。

![虚拟机添加硬盘步骤](./images/ch12-006.png)

### 12.4.2 虚拟机增加硬盘：步骤 2

执行 `fdisk /dev/sdb` 对 `/dev/sdb` 进行分区。

交互指令说明：

| 指令 | 作用 |
| --- | --- |
| `m` | 显示命令列表 |
| `p` | 显示磁盘分区（同 `fdisk -l`） |
| `n` | 新增分区 |
| `d` | 删除分区 |
| `w` | 写入分区表并退出 |
| `q` | 不保存退出 |

说明：输入 `n` 新增分区，选择 `p` 创建主分区，两次回车默认分配剩余全部空间；最后输入 `w` 保存分区表并退出，若放弃修改则输入 `q`。

![fdisk /dev/sdb 新增分区交互](./images/ch12-007.png)

### 12.4.3 虚拟机增加硬盘：步骤 3

格式化分区：`mkfs -t ext4 /dev/sdb1`，其中 `ext4` 为目标文件系统类型。

### 12.4.4 虚拟机增加硬盘：步骤 4

挂载：将分区与目录关联，使分区空间可通过该目录访问。

- **基本语法**

  - `mount` 设备名称 挂载目录
  - `umount` 设备名称或挂载目录

- **示例**

  - `mount /dev/sdb1 /newdisk`
  - `umount /dev/sdb1` 或 `umount /newdisk`

### 12.4.5 虚拟机增加硬盘：步骤 5

永久挂载：在 `/etc/fstab` 中写入挂载配置，实现开机自动挂载；添加完成后执行 `mount -a` 可立即生效。

![/etc/fstab 永久挂载配置](./images/ch12-008.png)

## 12.5 磁盘情况查询

### 12.5.1 查询系统整体磁盘使用情况

- **基本语法**

```bash

df -h
```

- **应用实例**

  查看系统整体磁盘使用情况，并对比卸载 `/home/newdisk` 前后的变化：

```bash

[root@hadoop1 home]# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda3        18G  3.3G   14G  20% /
tmpfs           996M  224K  996M   1% /dev/shm
/dev/sda1       190M   39M  142M  22% /boot
/dev/sdb1       2.0G  3.0M  1.9G   1% /home/newdisk
[root@hadoop1 home]# umount /home/newdisk
[root@hadoop1 home]# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda3        18G  3.3G   14G  20% /
tmpfs           996M  224K  996M   1% /dev/shm
/dev/sda1       190M   39M  142M  22% /boot
[root@hadoop1 home]#
```

### 12.5.2 查询指定目录的磁盘占用情况

- **基本语法**

  `du -h /目录`（查询指定目录的磁盘占用情况，默认为当前目录）

- **常用选项**

  | 选项 | 说明 |
  | --- | --- |
  | `-s` | 汇总指定目录的占用大小 |
  | `-h` | 以易读的计量单位显示 |
  | `-a` | 包含文件 |
  | `--max-depth=1` | 限制子目录递归深度 |
  | `-c` | 列出明细的同时增加汇总值 |

- **应用实例**

  查询 `/opt` 目录的磁盘占用情况，深度为 1：

```bash

[root@hadoop1 home]# du -ach --max-depth=1 /opt
172K    /opt/home
4.0K    /opt/rh
214M    /opt/vmware-tools-distrib
152K    /opt/tmp
69M     /opt/VMwareTools-10.0.5-3228253.tar.gz
28M     /opt/金庸-射雕英雄传txt精校版.txt
311M    /opt
311M    总用量
[root@hadoop1 home]#
```

## 12.6 磁盘情况 - 工作实用指令

1) 统计 `/home` 目录下的文件数量：

```bash

[root@hadoop1 home]# ls -l /home | grep "^-" | wc -l
12
[root@hadoop1 home]#
```

2) 统计 `/home` 目录下的子目录数量：

```bash

[root@hadoop1 home]# ls -l /home | grep "^d" | wc -l
14
[root@hadoop1 home]#
```

3) 递归统计 `/home` 及其子目录中的文件数量：

```bash

[root@hadoop1 home]# ls -lR /home | grep "^-" | wc -l
25
[root@hadoop1 home]#
```

4) 递归统计 `/home` 及其子目录中的子目录数量：

```bash

[root@hadoop1 home]# ls -lR /home | grep "^d" | wc -l
16
[root@hadoop1 home]#
```

5) 以树状结构展示目录：

```bash

[root@hadoop1 home]# yum install tree
[root@hadoop1 home]# tree
.
├── a1.txt
├── a2.txt
├── animal
│   └── tiger
├── a.tar.gz
├── fox
├── hello
```

