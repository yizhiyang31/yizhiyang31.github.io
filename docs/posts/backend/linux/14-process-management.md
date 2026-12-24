---
title: 第 14 章 实操篇进程管理
excerpt: Linux 课程第 14 章：实操篇进程管理。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 14 章 实操篇进程管理

## 14.1 进程的基本介绍

1) 在 Linux 中，每个运行中的程序实例都称为一个进程（Process），系统为其分配唯一的进程号（PID）。
2) 除初始化进程外，每个进程都由父进程创建（PPID），父进程可派生多个子进程（如 Web 服务器）。
3) 进程按运行方式分为前台与后台：前台进程占用当前终端并支持交互；后台进程脱离终端界面运行，常用于系统服务或长时间任务。
4) 系统服务通常以常驻后台进程（守护进程）形式运行，随系统关机而终止。

## 14.2 显示系统执行的进程

### 14.2.1 说明

查看进程常用 `ps` 指令，最常用组合为 `ps -aux`。

`ps` 显示的信息选项：

| 字段 | 说明 |
| --- | --- |
| PID | 进程 ID（识别号） |
| TTY | 所属终端 |
| TIME | 进程累计占用的 CPU 时间 |
| CMD | 启动进程的命令或进程名 |

- `ps -a`：显示当前终端下的所有进程
- `ps -u`：以用户维度展示进程信息
- `ps -x`：显示后台进程及其启动参数

![ps -aux 显示系统执行的进程](./images/ch14-002.png)

### 14.2.2 ps 指令详解

1) 常用组合：`ps -aux | grep xxx`（例如筛选 `sshd` 服务）
2) `ps -aux` 输出字段（BSD 风格）：

| 字段 | 说明 |
| --- | --- |
| USER | 进程所属用户 |
| PID | 进程号 |
| %CPU | 进程占用 CPU 的百分比 |
| %MEM | 进程占用物理内存的百分比 |
| VSZ | 虚拟内存占用（单位：KB） |
| RSS | 常驻物理内存占用（单位：KB） |
| TT | 终端名称（缩写） |
| `STAT` | 进程状态：`S` 睡眠、`s` 会话先导进程、`N` 低优先级、`R` 正在运行、`D` 短期等待、`Z` 僵死进程、`T` 被跟踪或已停止等 |
| STARTED | 进程启动时间 |
| TIME | 累计占用 CPU 的时间 |
| COMMAND | 启动进程的命令与参数，过长时会被截断 |

### 14.2.3 应用实例

要求：以全格式显示当前所有进程，便于查看各进程的父进程（PPID）。

![ps -ef 以全格式显示当前所有进程](./images/ch14-003.png)

- `ps -ef` 以全格式列出所有进程（`-e` 显示所有进程，`-f` 启用全格式输出）。
- 常用组合：`ps -ef | grep xxx`，用于按关键字筛选进程。

```bash
ps -ef | grep xxx
```

`ps -ef` 的输出字段（System V 风格）：

| 字段 | 说明 |
| --- | --- |
| UID | 用户 ID |
| PID | 进程 ID |
| PPID | 父进程 ID |
| C | CPU 调度优先级因子：数值越大表示越偏 CPU 密集型，优先级相应降低；数值越小表示越偏 `I/O` 密集型，优先级相应提高 |
| STIME | 进程启动的时间 |
| TTY | 完整的终端名称 |
| TIME | CPU 时间 |
| CMD | 启动进程所用的命令和参数 |

思考题：如何查询 `sshd` 进程的父进程号（PPID）？

```bash
[root@hadoop1 ~]# ps -ef | grep sshd
root      3908     1  0 18:08 ?     00:00:00 /usr/sbin/sshd
root      3910  3908  0 18:08 ?     00:00:01 sshd: root@pts/1
root      4003  3914  0 18:44 pts/1 00:00:00 grep sshd
[root@hadoop1 ~]#
```

## 14.3 终止进程 kill 和 killall

### 14.3.1 介绍

当进程需要提前终止，或持续占用大量系统资源时，可使用 `kill` 等命令将其结束。

### 14.3.2 基本语法

- `kill` [选项] <进程号>：按 PID 向进程发送终止信号
- `killall` <进程名称>：按名称终止进程，支持通配符；系统负载过高、需批量清理时尤为实用

### 14.3.3 常用选项

- `-9`（SIGKILL）：强制进程立即终止，不可被捕获或忽略。

### 14.3.4 最佳实践

案例 1：终止某个非法登录用户的会话。

![kill 终止非法登录用户会话](./images/ch14-005.png)

案例 2：终止远程登录服务 `sshd`，并在需要时重新启动。

![终止并重新启动 sshd 服务](./images/ch14-006.png)

案例 3：批量终止多个 `gedit` 编辑器进程（使用 `killall` 按名称终止）。

```bash
[root@hadoop1 桌面]# killall gedit
[root@hadoop1 桌面]#
```

案例 4：强制终止一个终端会话。

![kill -9 强制杀掉一个终端](./images/ch14-008.png)

## 14.4 查看进程树 pstree

### 14.4.1 基本语法

`pstree` [选项]（以树状结构直观展示进程的父子关系）

### 14.4.2 常用选项

- `-p`：显示各进程的 PID。
- `-u`：显示各进程所属用户。

### 14.4.3 应用实例

案例 1：以树状形式显示进程及其 PID。

```bash
[root@hadoop1 桌面]# pstree -p
init(1)─┬─ManagementAgent(1842)─┬─{ManagementAgen}(1859)
        │                       └─{ManagementAgen}(1860)
        ├─NetworkManager(2195)
        ├─VGAuthService(1730)
        ├─abrt(2621)
        ├─acpid(2274)
        ├─atd(2648)
        └─auditd(2094)───{auditd}(2095)
```

案例 2：以树状形式显示进程所属用户，执行 `pstree -u` 即可。

## 14.5 服务（Service）管理

### 14.5.1 介绍

服务（Service）本质上是常驻后台的进程，通常监听指定端口并等待其他程序请求（如 `mysql`、`sshd`、防火墙等），因此又称守护进程（Daemon），是 Linux 系统管理的重要知识点。

![服务与守护进程示意图](./images/ch14-010.png)

### 14.5.2 service 管理指令

`service` <服务名> [start | stop | restart | reload | status]

> 说明：CentOS 7 之后推荐使用 `systemctl` 管理服务，`service` 命令主要用于兼容旧版 SysV init 脚本。

### 14.5.3 使用案例

1) 查看当前防火墙状态，并演示关闭与重启操作。

![service iptables status 查看防火墙状态](./images/ch14-011.png)

![service iptables stop / restart 关闭与重启防火墙](./images/ch14-012.png)

### 14.5.4 细节讨论

1) 防火墙的启用或关闭立即生效，可通过 `telnet` 测试目标端口进行验证。

```text
C:\Users\Administrator>telnet 192.168.184.130 22
```

2) 该方式仅在当前运行周期内生效，重启后会恢复原有配置。若需永久设置服务的开机自启动状态，应使用 `chkconfig` 指令（见下文）。

### 14.5.5 查看服务名

- 方式 1：执行 `setup`，在「系统服务」列表中查看。

![setup 系统服务列表](./images/ch14-014.png)

- 方式 2：查看 `/etc/init.d/` 目录中的服务脚本名称。

![查看 /etc/init.d/ 中的服务脚本](./images/ch14-015.png)

### 14.5.6 服务的运行级别（runlevel）

查看或修改默认运行级别需编辑 `/etc/inittab`：`vi /etc/inittab`。

SysV init 定义了 7 种运行级别（runlevel），常用的是级别 3 与 5：

| 级别 | 说明 |
| --- | --- |
| 0 | 系统停机状态，默认运行级别不能设为 0，否则无法正常启动 |
| 1 | 单用户工作状态，具备 root 权限，用于系统维护，禁止远程登录 |
| 2 | 多用户状态（无 NFS），不支持网络 |
| 3 | 完全的多用户状态（有 NFS），登录后进入控制台命令行模式 |
| 4 | 系统未使用，保留 |
| 5 | X11 控制台，登录后进入图形 GUI 模式 |
| 6 | 系统正常关闭并重启，默认运行级别不能设为 6，否则无法正常启动 |

### 14.5.7 开机的流程说明

![Linux 开机流程](./images/ch14-016.png)

### 14.5.8 chkconfig 指令

- **介绍**

  `chkconfig` 用于管理各服务在不同运行级别下的开机自启动状态。

- **基本语法**

  1) `chkconfig --list | grep xxx`：列出服务在各运行级别的自启动状态。

  ```bash
  [root@hadoop1 桌面]# chkconfig --list
  NetworkManager  0:关闭  1:关闭  2:启用  3:启用  4:启用  5:启用  6:…
  abrt-ccpp       0:关闭  1:关闭  2:关闭  3:启用  4:关闭  5:启用  6:…
  abrtd           0:关闭  1:关闭  2:关闭  3:启用  4:关闭  5:启用  6:…
  acpid           0:关闭  1:关闭  2:启用  3:启用  4:启用  5:启用  6:…
  wpa_supplicant  0:关闭  1:关闭  2:关闭  3:关闭  4:关闭  5:关闭  6:关闭
  [root@hadoop1 桌面]# chkconfig --list | grep sshd
  sshd            0:关闭  1:关闭  2:启用  3:启用  4:启用  5:启用  6:关闭
  [root@hadoop1 桌面]#
  ```

  2) `chkconfig <服务名> --list`：查看指定服务的自启动配置。

  ```bash
  [root@hadoop1 桌面]# chkconfig iptables --list
  iptables        0:关闭  1:关闭  2:启用  3:启用  4:启用  5:启用  6:关闭
  [root@hadoop1 桌面]#
  ```

  3) `chkconfig --level 5 <服务名> on|off`：设置指定运行级别下服务的自启动状态。

  示例：关闭 `sshd` 在运行级别 5 下的自启动。

  ```bash
  [root@hadoop1 桌面]# chkconfig --level 5 sshd off
  [root@hadoop1 桌面]# chkconfig sshd --list
  sshd            0:关闭  1:关闭  2:启用  3:启用  4:启用  5:关闭  6:关闭
  [root@hadoop1 桌面]#
  ```

### 14.5.9 应用实例

1) 案例 1：列出所有服务在各运行级别的自启动状态。

```bash
bash> chkconfig --list
```

2) 案例 2：查看 `sshd` 服务的当前运行状态。

```bash
bash> service sshd status
```

3) 案例 3：关闭 `sshd` 在运行级别 5 下的开机自启动。

```bash
bash> chkconfig --level 5 sshd off
```

4) 案例 4：关闭运行级别 5 下的防火墙自启动。

```bash
bash> chkconfig --level 5 iptables off
```

5) 案例 5：在所有运行级别下关闭防火墙自启动。

```bash
bash> chkconfig iptables off
```

6) 案例 6：在所有运行级别下开启防火墙自启动。

```bash
bash> chkconfig iptables on
```

### 14.5.10 使用细节

1) 通过 `chkconfig` 修改自启动配置后，需重启系统（`reboot`）方可生效。

## 14.6 动态监控进程

### 14.6.1 介绍

`top` 与 `ps` 均用于查看运行中的进程；区别在于 `top` 以交互方式按固定间隔动态刷新进程状态与系统负载。

### 14.6.2 基本语法

`top` [选项]（交互式动态查看进程与系统资源占用）

### 14.6.3 选项说明

| 选项 | 功能 |
| --- | --- |
| -d 秒数 | 指定top命令每隔几秒更新，默认是3秒在top命令的交互模式当中可以执行的命令： |
| -i | 使top不显示任何闲置或者僵死进程。 |
| -p | 通过指定监控进程ID来仅仅监控某个进程的状态。 |

交互操作说明：

| 操作 | 功能 |
| --- | --- |
| P | 以CPU使用率排序，默认就是此项 |
| M | 以内存的使用率排序 |
| N | 以PID排序 |
| q | 退出top |

### 14.6.4 应用实例

案例 1：仅监视指定用户的进程。

1) 执行 `top` 并回车，进入动态监控界面。
2) 按 `u` 后输入用户名并回车，筛选该用户的进程。

![top 中按 u 筛选指定用户的进程](./images/ch14-023.png)

案例 2：在 `top` 中终止指定进程。

1) 执行 `top` 并回车，进入动态监控界面。
2) 按 `k` 后输入目标进程 PID 并回车，发送终止信号。

![top 中按 k 终止指定进程](./images/ch14-024.png)

案例 3：指定刷新间隔（设为每 10 秒更新一次，默认 3 秒）。

```bash
bash> top -d 10
```

### 14.6.5 查看系统网络情况 netstat（重要）

- **基本语法**

  `netstat` [选项]（查看网络连接、监听端口与关联进程）

```bash
netstat -anp
```

- **选项说明**

  | 选项 | 说明 |
  | --- | --- |
  | `-an` | 显示所有连接与监听端口，并以数字形式展示地址和端口 |
  | `-p` | 显示关联连接的进程 PID 与名称 |

- **应用案例**

  查看系统所有网络连接与监听端口：

  ![netstat -anp 查看所有网络连接与监听端口](./images/ch14-025.png)

  筛选与 `sshd` 服务相关的连接信息：

  ![netstat -anp | grep sshd 筛选 sshd 连接信息](./images/ch14-026.png)
