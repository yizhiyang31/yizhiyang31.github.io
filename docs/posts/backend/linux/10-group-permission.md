---
title: 第 10 章 实操篇组管理和权限管理
excerpt: Linux 课程第 10 章：实操篇组管理和权限管理。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 10 章 实操篇组管理和权限管理

## 10.1 Linux 组基本介绍

Linux 是多用户多任务操作系统，每个账户必须归属至少一个用户组（Group），不能独立于组存在。文件系统基于 UGO（User / Group / Other）模型描述权限主体，每个文件或目录都关联所有者、所属组，并面向其余用户定义访问权限：

1) 所有者（User，u）：文件的创建者或经 `chown` 指定的账户
2) 所在组（Group，g）：文件归属的用户组，组内成员共享该组权限
3) 其它用户（Other，o）：既非所有者、也不属于文件所属组的账户
4) 变更用户所属组：通过 `usermod` 调整主组或附加组

![Linux 用户与组关系及家目录概念](./images/ch10-001.png)

## 10.2 文件/目录所有者

文件所有者（Owner）通常为创建该文件的账户，其 UID 记录在文件元数据中；也可由 `root` 或具备相应权限的账户通过 `chown` 变更。

### 10.2.1 查看文件的所有者

1) 查看指令：`ls -ahl`（以长格式输出并包含隐藏文件，第三、四列分别为所有者与所属组）
2) 应用实例：创建用户组 `police` 与用户 `tom` 并将其主组设为 `police`，随后以 `tom` 身份创建文件 `ok.txt`，观察其所有者与所属组。

```bash

[root@hadoop1 home]# groupadd police
[root@hadoop1 home]# useradd -g police tom
[root@hadoop1 home]# passwd tom
更改用户 tom 的密码 。
新的 密码：
无效的密码： WAY 过短
无效的密码： 过于简单
重新输入新的 密码：
passwd： 所有的身份验证令牌已经成功更新。
[root@hadoop1 home]#

```

```bash

[tom@hadoop1 ~]$ pwd
/home/tom
[tom@hadoop1 ~]$ touch ok.txt
[tom@hadoop1 ~]$ ls -ahl
总用量 28K
drwx------. 4 tom  police 4.0K 3月  18 18:51 .
drwxr-xr-x. 9 root root  4.0K 3月  18 18:50 ..
-rw-r--r--. 1 tom  police   18 5月  11 2016 .bash_logout
-rw-r--r--. 1 tom  police  176 5月  11 2016 .bash_profile
-rw-r--r--. 1 tom  police  124 5月  11 2016 .bashrc
drwxr-xr-x. 2 tom  police 4.0K 11月 12 2010 .gnome2
drwxr-xr-x. 4 tom  police 4.0K 3月  17 21:07 .mozilla
-rw-r--r--. 1 tom  police    0 3月  18 18:51 ok.txt
[tom@hadoop1 ~]$

```

说明：`ls -ahl` 输出中 `ok.txt` 的属主列为 `tom`、属组列为 `police`，表明新建文件默认继承创建者的 UID 与主组 GID。

### 10.2.2 修改文件所有者

- **基本指令**

  `chown` <新所有者> <文件路径>

- **应用案例**

  要求：由 `root` 创建文件 `apple.txt`，再使用 `chown` 将其所有者变更为 `tom` 并验证结果。

```bash

chown: 无效的用户: "apple.txt"
[root@hadoop1 home]# chown tom apple.txt
[root@hadoop1 home]# ls -l
总用量 56
-rw-r--r--. 1 root root    0 3月 18 17:45 a1.txt
-rw-r--r--. 1 root root    0 3月 18 17:45 a2.txt
drwxr-xr-x. 3 root root 4096 3月 18 2018 animal
-rw-r--r--. 1 tom  root    0 3月 18 18:57 apple.txt
-rw-r--r--. 1 root root  121 3月 18 18:10 a.tar.gz
-rw-r--r--. 1 root root    0 3月 18 01:06 hello
-rw-r--r--. 1 root root   54 3月 18 17:24 hello.txt
-rw-r--r--. 1 root root  744 3月 18 2018 info.txt

```

## 10.3 组的创建

### 10.3.1 基本指令

`groupadd` <组名>（在 `/etc/group` 与 `/etc/gshadow` 中注册新用户组）

### 10.3.2 应用实例

创建用户组 `monster`，随后创建用户 `fox` 并通过 `-g` 指定其主组为 `monster`，最后用 `id` 验证 UID/GID 归属。

```bash

[root@chadoop01 home]# groupadd monster
[root@chadoop01 home]# useradd -g monster fox
[root@chadoop01 home]# id fox
uid=505(fox) gid=506(monster) 组=506(monster)
[root@chadoop01 home]#

```

## 10.4 文件/目录所在组

新建文件默认继承创建者的主组（Primary Group）作为所属组，除非通过 `newgrp`、目录 setgid 位或 `chgrp` 等方式显式修改。

### 10.4.1 查看文件/目录所在组

- **基本指令**

```bash

ls –ahl

```

### 10.4.2 修改文件所在的组

- **基本指令**

  `chgrp` <组名> <文件路径>

- **应用实例**

  以 `root` 身份创建文件 `orange.txt`，先查看其默认所属组，再使用 `chgrp` 将所属组调整为 `police`。

![chgrp 修改文件所在组 · orange.txt 到 police](./images/ch10-005.png)

## 10.5 其它组

其它用户（Other）指既不是文件所有者、也不属于文件所属组的所有系统账户，其权限由权限位的第三组（如 `r--`）决定。

## 10.6 改变用户所在组

创建用户时可通过 `useradd -g` 指定主组、`useradd -G` 指定附属组；对于已有账户，由 `root` 使用 `usermod` 调整其组归属，变更主组后需重新登录方可生效。

### 10.6.1 改变用户所在组

1) `usermod -g <组名> <用户名>`：修改用户的主组（对应 `/etc/passwd` 中的 GID）
2) `usermod -d <目录名> <用户名>`：修改用户登录时的初始工作目录（家目录）

### 10.6.2 应用实例

创建用户组 `bandit`，使用 `usermod -g` 将用户 `tom` 的主组由 `police` 变更为 `bandit`，并通过 `id` 校验。

```bash

[root@hadoop1 home]# id tom
uid=504(tom) gid=505(police) 组=505(police)
[root@hadoop1 home]# groupadd bandit
[root@hadoop1 home]# chmod -g bandit tom
chmod: 无法访问"bandit": 没有那个文件或目录
chmod: 无法访问"tom": 没有那个文件或目录
[root@hadoop1 home]# usermod -g bandit tom
[root@hadoop1 home]# id tom
uid=504(tom) gid=507(bandit) 组=507(bandit)

```

说明：`id tom` 的输出显示 `gid` 与组信息均已变为 `bandit`，即主组变更成功（示例中先误用 `chmod`，随后以正确的 `usermod` 完成）。

## 10.7 权限的基本介绍

`ls -l` 输出的权限与元数据示例如下：

```bash

-rwxrw-r-- 1 root root 1213 Feb 2 09:39 abc

```

前 10 个字符（索引 0～9）的含义如下：

| 位 | 说明 |
| --- | --- |
| 第 0 位 | 文件类型：`d` 目录、`-` 普通文件、`l` 符号链接、`c` 字符设备、`b` 块设备 |
| 第 1-3 位 | 所有者（User / u）权限，依次为读、写、执行 |
| 第 4-6 位 | 所属组（Group / g）权限，依次为读、写、执行 |
| 第 7-9 位 | 其它用户（Other / o）权限，依次为读、写、执行 |

![ls -l 输出字段详解](./images/ch10-007.png)

## 10.8 rwx 权限详解

### 10.8.1 rwx 作用到文件

| 权限 | 说明 |
| --- | --- |
| `r`（read，4） | 可读取文件内容（如 `cat`、`head`） |
| `w`（write，2） | 可修改文件内容；删除文件不由文件自身的写权限决定，而取决于其所在目录的写权限 |
| `x`（execute，1） | 可作为命令或脚本执行 |

### 10.8.2 rwx 作用到目录

| 权限 | 说明 |
| --- | --- |
| `r`（read，4） | 可使用 `ls` 列出目录内的条目名称 |
| `w`（write，2） | 可在目录内创建、删除、重命名条目（需同时具备 `x` 权限） |
| `x`（execute，1） | 可进入该目录（`cd`）并访问其中条目的元数据 |

## 10.9 文件及目录权限实际案例

`ls -l` 的完整输出示例（重点掌握各字段含义）：

```bash

-rwxrw-r-- 1 root root 1213 Feb 2 09:39 abc

```

首 10 个字符按「1 位文件类型 + 3 组 rwx」定义不同主体的访问权限：

- 第 1 个字符表示文件类型：普通文件 `-`、目录 `d`、符号链接 `l`。
- 其余 9 个字符每 3 位为一组，依次对应读（`r`）、写（`w`）、执行（`x`），无对应权限以 `-` 占位。
  - 第一组 `rwx`（u）：所有者具备读、写、执行权限。
  - 第二组 `rw-`（g）：所属组成员具备读、写权限，无执行权限。
  - 第三组 `r--`（o）：其它用户仅具备读权限，无写、执行权限。
- 八进制权限表示法：`r=4`、`w=2`、`x=1`，将每组权限位求和即可，如 `rwx=4+2+1=7`、`r-x=5`、`r--=4`。

各字段含义如下：

| 字段 | 示例 | 说明 |
| --- | --- | --- |
| 权限位 | `-rwxrw-r--` | 文件类型与三类用户的权限 |
| 链接数 | `1` | 普通文件表示硬链接数；目录表示其直接子目录数（含 `.` 与 `..`） |
| 所有者 | `root` | 文件属主的用户名（UID） |
| 所属组 | `root` | 文件所属组的组名（GID） |
| 文件大小 | `1213` | 以字节为单位；目录通常显示其元数据块大小（如 `4096`） |
| 最后修改时间 | `Feb 2 09:39` | 文件内容最后一次变更的时间戳（mtime） |
| 文件名 | `abc` | 文件或目录名称 |

## 10.10 修改权限-chmod

### 10.10.1 基本说明

`chmod`（change mode）用于修改文件或目录的访问权限，支持符号模式与八进制数字模式两种写法，仅 `root` 或文件所有者可修改权限。

### 10.10.2 符号模式：`+`、`-`、`=` 变更权限

主体标识：`u`（user，所有者）、`g`（group，所属组）、`o`（other，其它用户）、`a`（all，即 `u+g+o`）。`+` 增加权限、`-` 移除权限、`=` 精确设定权限。

1) `chmod u=rwx,g=rx,o=x` <文件或目录>：分别设定三类主体的权限
2) `chmod o+w` <文件或目录>：为其它用户追加写权限
3) `chmod a-x` <文件或目录>：移除所有主体的执行权限

- **案例演示**

  1) 将 `abc` 设置为所有者 `rwx`、所属组 `r-x`、其它用户 `r-x`。

  ![chmod u=rwx,g=rx,o=rx 修改 abc 权限](./images/ch10-008.png)

  2) 移除 `abc` 所有者的执行权限，并为所属组追加写权限。

  ![chmod u-x,g+w 修改 abc 权限](./images/ch10-009.png)

  3) 为 `abc` 的所有主体追加读权限。

  ![chmod a+r 为 abc 所有用户添加读权限](./images/ch10-010.png)

### 10.10.3 数字模式：通过八进制值变更权限

规则：按 `r=4`、`w=2`、`x=1` 对每组权限求和，得到三位八进制数，依次对应 `u`、`g`、`o`，如 `rwx=4+2+1=7`。

符号模式 `chmod u=rwx,g=rx,o=x` 与数字模式 `chmod 751` 等价。

- **案例演示**

  要求：使用数字模式将 `/home/abc.txt` 的权限设为 `rwxr-xr-x`（即 `755`）：

```bash

rwx = 4+2+1 = 7
r-x = 4+1=5
r-x = 4+1 =5

```

执行指令：`chmod 755 /home/abc.txt`。

## 10.11 修改文件所有者-chown

### 10.11.1 基本介绍

- `chown <新所有者> <文件>`：仅变更文件的属主。
- `chown <新所有者>:<新所属组> <文件>`：同时变更属主与属组；省略所有者时可用 `:<组名>` 仅修改属组。
- `-R`（recursive）：递归作用于目录及其全部子目录与文件。

### 10.11.2 案例演示

1) 将 `/home/abc.txt` 的所有者变更为 `tom` 并查看结果。

```bash

[tom@hadoop01 ~]$ chown tom abc.txt
[tom@hadoop01 ~]$ ls -l
总用量 8
-rw-rw-r-x. 1 tom police 0 3月   18 20:41 abc
-rw-r--r--. 1 tom police 8 3月   18 20:32 ok2.txt
-rw-r--r--. 1 tom police 9 3月   18 20:33 ok.txt
[tom@hadoop01 ~]$

```

2) 递归将 `/home/kkk` 目录及其中所有条目的所有者变更为 `tom`；该操作建议以 `root` 执行。

```bash

[root@hadoop1 home]# chown -R tom kkk/
[root@hadoop1 home]# cd kkk/
[root@hadoop1 kkk]# ls -l
总用量 0
-rw-r--r--. 1 tom root 0 3月  18 20:55 a.txt
-rw-r--r--. 1 tom root 0 3月  18 20:55 b.txt
[root@hadoop1 kkk]#

```

说明：`chown -R` 递归修改了 `kkk` 目录及其子目录、文件的属主；`ls -l` 结果显示属主列已为 `tom`，属组仍保持原有的 `root`。

## 10.12 修改文件所在组-chgrp

### 10.12.1 基本介绍

`chgrp <新所属组> <文件>`：变更文件或目录的所属组；`chgrp -R` 可递归处理目录树，通常需 `root` 或同时具备新旧组权限的用户执行。

### 10.12.2 案例演示

1) 将 `/home/abc.txt` 的所属组变更为 `bandit`。

```bash

chgrp bandit /home/abc.txt

```

2) 递归将 `/home/kkk` 目录及其全部内容的所属组变更为 `bandit`。

```bash

chgrp -R bandit /home/kkk

```

```bash

[root@hadoop01 home]# chgrp -R bandit kkk/
[root@hadoop01 home]# cd kkk/
[root@hadoop01 kkk]# ls -l
总用量 0
-rw-r--r--. 1 tom bandit 0 3月  18 20:55 a.txt
-rw-r--r--. 1 tom bandit 0 3月  18 20:55 b.txt
[root@hadoop01 kkk]#

```

## 10.13 最佳实践-警察和土匪游戏

```bash

police ，bandit

```

警察组（`police`）：`jack`、`jerry`

土匪组（`bandit`）：`xh`、`xq`

(1) 创建用户组

```bash

bash> groupadd police
bash> groupadd bandit

```

(2) 创建用户并设置密码

```bash

[root@hadoop01 kkk]#
[root@hadoop01 kkk]#
[root@hadoop01 kkk]# useradd -g police jack
[root@hadoop01 kkk]# useradd -g police jerry
[root@hadoop01 kkk]# useradd -g bandit xh
[root@hadoop01 kkk]# useradd -g bandit xq
[root@hadoop01 kkk]#
[root@hadoop01 kkk]#

```

```bash

[root@hadoop01 kkk]#
[root@hadoop01 kkk]# passwd jack
更改用户 jack 的密码 。
新的 密码：
无效的密码： WAY 过短

```

(3) `jack` 创建文件 `jack01.txt`，要求所有者可读写、同组用户可读、其它用户无任何权限（`640`）。

```bash

[jack@hadoop01 ~]$ chmod 640 jack01.txt
[jack@hadoop01 ~]$ ls -l
总用量 4
-rw-r----- 1 jack police 6 3月  18 21:20 jack01.txt
[jack@hadoop01 ~]$

```

(4) `jack` 调整权限：所属组可读写、其它用户可读（`664`）。

```bash

[jack@hadoop1 ~]$
[jack@hadoop1 ~]$ chmod o=r,g=rw jack01.txt
[jack@hadoop1 ~]$ ls -l
总用量 4
-rw-rw-r--. 1 jack police 6 3月  18 21:20 jack01.txt
[jack@hadoop1 ~]$

```

说明：`chmod o=r,g=rw` 为其它用户授予读权限，为同组成员授予读写权限，所有者原有权限保持不变。

(5) `xh` 加入警察组后，验证其是否能够读写 `jack` 的文件。

首先由 `root` 将 `xh` 的主组变更为 `police`：

```bash

[root@hadoop01 kkk]#
[root@hadoop01 kkk]#
[root@hadoop01 kkk]# usermod -g police xh
[root@hadoop01 kkk]#

```

再由 `jack` 为家目录 `/home/jack` 的所属组授予读与进入权限（`g=rx`）：

```bash

rwx-------. 5 zwj  wudang 4096 3月  18 16:3…
[jack@hadoop01 home]$ chmod g=rx jack/
[jack@hadoop01 home]$ ls -l
总用量 92

```

主组变更后 `xh` 需重新登录以刷新组身份，随后即可进入 `/home/jack` 操作目标文件：

```bash

[xh@hadoop1 jack]$ ls -l
总用量 4
-rw-rw-r--. 1 jack police 6 3月  18 21:20 jack01.txt
[xh@hadoop1 jack]$ vim jack01.txt
[xh@hadoop1 jack]$

```

说明：此时 `xh` 已属于 `police` 组，兼具目录的 `rx` 权限与文件的 `rw` 权限，因此可读取并编辑 `jack01.txt`。

## 10.14 课后练习

课堂练习：文件与用户组权限管理

- 创建两个用户组：`神仙`、`妖怪`。
- 创建四个用户：`唐僧`、`悟空`、`八戒`、`沙僧`。
- 为各用户设置登录密码。
- 将 `悟空`、`八戒` 归入 `妖怪` 组，`唐僧`、`沙僧` 归入 `神仙` 组。
- 以 `悟空` 身份创建文件 `monkey.java`，内容包含输出 `i am monkey` 的代码。
- 为 `八戒` 授予对 `monkey.java` 的读写（`rw`）权限。
- 由 `八戒` 编辑 `monkey.java`，追加内容 `i am pig`。
- 确认 `唐僧` 与 `沙僧` 对该文件无任何访问权限。
- 将 `沙僧` 加入 `妖怪` 组。
- 由 `沙僧` 修改 `monkey.java`，追加内容「我是沙僧，我是妖怪!」。

## 10.15 课后练习题2

1. 以 `root` 登录，创建用户 `mycentos` 并设置密码。
2. 以 `mycentos` 登录，在其家目录中递归创建 `test/t11/t1`。
3. 在 `t1` 中创建文本文件 `aa`，使用 `vi` 写入命令 `ls –al`。
4. 为 `aa` 添加可执行权限（使其能将当前日期追加到指定文件），并通过 `./aa` 执行。
5. 删除新建的目录树 `test/t11/t1`。
6. 删除用户 `mycentos` 及其家目录（可用 `userdel -r`）。
7. 将系统默认运行级别设置为图形界面（级别 5）。
8. 重启或关闭 Linux 系统。
