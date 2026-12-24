---
title: 第 9 章 实操篇实用指令
excerpt: Linux 课程第 9 章：实操篇实用指令。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 9 章 实操篇实用指令

## 9.1 指定运行级别

传统 SysV init 运行级别（runlevel）说明：

| 级别 | 说明 |
| --- | --- |
| 0 | 关机 |
| 1 | 单用户模式（可用于重置 root 密码） |
| 2 | 多用户模式（无网络服务） |
| 3 | 多用户模式（启用网络服务，服务器常用） |
| 4 | 系统保留，未定义用途 |
| 5 | 图形界面模式 |
| 6 | 系统重启 |

生产环境通常使用级别 3（命令行）或级别 5（图形界面）。修改默认运行级别需编辑 `/etc/inittab` 中的 `id:5:initdefault:` 行，将其中的默认级别数字替换为目标值。

运行级别示意图如下：

![Linux 系统运行级别示意图](./images/ch09-001.png)

## 9.2 切换到指定运行级别的指令

### 9.2.1 基本语法

```bash
init [012356]
```

![设置默认运行级别 · /etc/inittab](./images/ch09-002.png)

### 9.2.2 应用实例

案例 1：使用 `init` 切换运行级别，例如由级别 5 切换至级别 3（命令行模式），随后执行关机操作。

```bash
init 3
init 5
init 0
```

### 9.2.3 面试题

面试题：忘记 root 密码后如何重置？

解决思路：引导进入单用户模式（运行级别 1），该模式下以 root 身份直接获得 shell 且无需口令认证，随后通过 `passwd` 重设 root 密码。

操作步骤：开机后在引导菜单按回车 -> 按 `e` 进入编辑界面 -> 选中第二行（内核启动项）再按 `e` -> 在行尾追加 `1` 并回车 -> 按 `b` 引导进入单用户模式。

进入单用户模式后，执行 `passwd` 为 root 设置新密码，重启后即可使用新口令登录。

### 9.2.4 课堂练习

1) 若忘记 root 密码，说明单用户模式下的重置流程。
2) 将系统默认运行级别设置为 3，使开机后直接进入多用户命令行界面。

```bash
vim /etc/inittab
```

将 `id:5:initdefault:` 中的 `5` 修改为目标运行级别（如 `3`）并保存即可生效。

## 9.3 帮助指令

### 9.3.1 介绍

Linux 提供内置的帮助机制，可在不查阅外部资料的情况下查询命令的语法、选项及用途。常用帮助指令包括 `man` 与 `help`，二者适用对象不同。

### 9.3.2 man 获得帮助信息

- **基本语法**

  `man` [命令或配置文件]（查询指定命令或配置文件的联机手册页）

- **应用实例**

  案例：查询 `ls` 命令的手册页。

  执行 `man ls` 后，终端以分页阅读器形式展示手册内容，通常包含 NAME、SYNOPSIS、DESCRIPTION、OPTIONS、FILES 等章节：

  ```bash
  [root@hadoop1 ~]# man ls
  ```

  说明：`man` 通过 man page 数据库检索帮助文档；手册较长时按 `空格` 向下翻页、`b` 向上翻页，按 `q` 退出。

### 9.3.3 help 指令

- **基本语法**

  `help` 命令（查看 shell 内置命令的帮助信息）

- **应用实例**

  案例：查询 shell 内置命令 `cd` 的帮助信息。

  `help` 仅适用于 bash 等 shell 的内置命令，执行 `help cd` 的输出如下（原截图右侧与底部有裁切）：

  ```bash
  [root@hadoop1 ~]# help cd
  cd: cd [-L|-P] [dir]
      Change the shell working directory.

      Change the current directory to DIR.  The def…
      HOME shell variable
  ```

  说明：外部命令（如 `ls`、`find`）应使用 `man` 或 `命令 --help` 查询；`cd` 属于 shell 内置命令，其说明由 bash 直接输出。

## 9.4 文件目录类

### 9.4.1 pwd 指令

- **基本语法**

  `pwd`（print working directory，输出当前工作目录的绝对路径）

- **应用实例**

  案例：查看当前工作目录的绝对路径。

  ```bash
  [root@hadoop1 ~]# pwd
  /root
  [root@hadoop1 ~]#
  ```

### 9.4.2 ls 指令

- **基本语法**

  `ls` [选项] [目录或文件]

- **常用选项**

  - `-a`（all）：列出目录下全部条目，包含以 `.` 开头的隐藏文件与目录。
  - `-l`（long）：以长格式输出权限、属主、属组、大小、修改时间及文件名等元数据。

- **应用实例**

  案例：以普通列表、长格式及包含隐藏文件的方式查看目录内容。

  ```bash
  [root@hadoop1 ~]# ls
  anaconda-ks.cfg  Hello.java  install.log.syslog  0k.java  模板  图片
  Desert.jpg       install.log  Koala.jpg           公共的  视频  文档
  [root@hadoop1 ~]# ls -l
  总用量 1696
  -rw-------. 1 root root   1247 3月 17 21:25 anaconda-ks.cfg
  -rw-r--r--. 1 root root 845941 3月 18 01:36 Desert.jpg
  -rw-r--r--. 1 root root    108 3月 18 02:43 Hello.java
  -rw-r--r--. 1 root root  41954 3月 17 21:25 install.log
  -rw-r--r--. 1 root root   9154 3月 17 21:20 install.log.syslog
  ```

  ```bash
  [root@hadoop1 ~]# ls -al
  总用量 1816
  dr-xr-x---. 27 root root 4096 3月 18 19:00 .
  dr-xr-xr-x. 23 root root 4096 3月 18 18:59 ..
  drwxr-xr-x. 2 root root 4096 3月 17 21:33 .abrt
  -rw-------. 1 root root 1247 3月 17 21:25 anacond…
  -rw-------. 1 root root 1005 3月 18 18:55 .bash_h…
  -rw-r--r--. 1 root root   18 5月 20 2009 .bash_l…
  -rw-r--r--. 1 root root  176 5月 20 2009 .bash_p…
  ```

### 9.4.3 cd 指令

- **基本语法**

  `cd` [目标路径]（change directory，切换当前工作目录）

- **常用参数**

  路径分为绝对路径与相对路径：绝对路径从根目录 `/` 开始，与当前工作目录无关；相对路径以当前目录为基准，可使用 `.` 与 `..` 表示当前目录及上级目录。示意图如下：

  ![绝对路径与相对路径 · cd 指令](./images/ch09-007.png)

  `cd ~` 或直接执行 `cd`：切换至当前用户的家目录（`~` 由 shell 展开为 `$HOME`）。

  `cd ..`：切换至当前目录的父目录。

- **应用实例**

  案例 1：使用绝对路径切换至 `/root` 目录。

  ```bash
  cd /root
  ```

  案例 2：使用相对路径切换至 `/root` 目录。需先明确当前所在目录与目标目录的相对层级；假设当前位于 `/usr/lib`，则向上两级到达根目录后再进入 `root`。

  ```bash
  cd ../../root
  ```

  案例 3：返回当前目录的父目录。

  ```bash
  cd ..
  ```

  案例 4：返回当前用户的家目录。

  ```bash
  cd
  cd ~
  ```

### 9.4.4 mkdir 指令

`mkdir`（make directory）用于创建空目录，默认要求其父目录已存在。

- **基本语法**

  `mkdir` [选项] 目录路径

- **常用选项**

  - `-p`（parents）：自动创建缺失的各级父目录，目标目录已存在时不报错。

- **应用实例**

  案例 1：在 `/home` 下创建单个目录 `dog`。

  ![mkdir 创建单个目录 · /home/dog](./images/ch09-008.png)

  案例 2：递归创建多级目录 `/home/animal/tiger`（`/home/animal` 可不存在）。

  ![mkdir -p 创建多级目录 · /home/animal/tiger](./images/ch09-009.png)

### 9.4.5 rmdir 指令

- **介绍**

  `rmdir`（remove directory）仅用于删除空目录，若目录非空则操作失败。

- **基本语法**

  `rmdir` 空目录路径

- **应用实例**

  案例 1：删除空目录 `/home/dog`。`rmdir` 成功时不产生标准输出，可通过 `ls` 验证结果：

  ```bash
  [root@hadoop1 animal]# rmdir /home/dog
  [root@hadoop1 animal]#
  [root@hadoop1 animal]# cd /home/
  [root@hadoop1 home]# ls
  animal  hello  tiger  xf  xm  zwj
  ```

  说明：执行 `rmdir` 无输出即表示删除成功；随后 `ls` 结果中已不再包含 `dog`。

- **使用细节**

  `rmdir` 只能移除空目录，若目录中包含文件或子目录，命令将拒绝删除并提示错误。

  提示：删除非空目录需使用 `rm -r`（递归删除），必要时配合 `-f` 跳过确认；该操作不可逆，请谨慎确认目标路径。

  ![rmdir 与 rm -rf 删除非空目录](./images/ch09-010.png)

### 9.4.6 touch 指令

`touch` 用于创建空文件；若目标文件已存在，则仅更新其访问时间与修改时间，不改变文件内容。

- **基本语法**

  `touch` 文件路径 [文件路径 ...]

- **应用实例**

  案例 1：创建空文件 `hello.txt`，并演示一次创建多个文件。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# touch hello.txt
  [root@hadoop1 home]# ls
  animal  hello  hello.txt  test  tiger  xf  xm
  [root@hadoop1 home]# ls -l
  ```

  ```bash
  drwx------. 4 zwj  wudang 4096 3月 18 20:43 z…
  [root@hadoop1 home]# touch ok1.txt ok2.txt
  [root@hadoop1 home]# ls
  animal  hello  hello.txt  ok1.txt  ok2.txt  te…
  [root@hadoop1 home]#
  ```

### 9.4.7 cp 指令 [重要]

`cp`（copy）用于将源文件或目录复制到目标位置；目标为已存在目录时，同名文件默认会被覆盖。

- **基本语法**

  `cp` [选项] <源路径> <目标路径>

- **常用选项**

  - `-r`（recursive）：递归复制目录及其全部子目录与文件。

- **应用实例**

  案例 1：将单个文件 `/home/aaa.txt` 复制到目录 `/home/bbb` 下。

  ![cp 拷贝单个文件 · aaa.txt 到 bbb](./images/ch09-013.png)

  案例 2：递归复制目录，将 `/home/test` 整体复制到 `/home/zwj` 下。

  ![cp -r 递归复制目录 · test 到 zwj](./images/ch09-014.png)

- **使用细节**

  绕过别名、强制覆盖而不提示：使用 `\cp`（反斜杠转义命令别名，直接调用原始 `cp`；复制目录时可配合 `-r`）。

  ![反斜杠 cp 强制覆盖不提示](./images/ch09-015.png)

技巧：在交互式 bash 中按 `↑` / `↓` 可浏览命令历史，快速复用此前执行过的指令。

### 9.4.8 rm 指令

`rm`（remove）用于删除文件或目录；删除操作直接作用于文件系统，不经过回收站，需谨慎使用。

- **基本语法**

  `rm` [选项] 目标文件或目录

- **常用选项**

  - `-r`：递归删除整个文件夹。
  - `-f`（force）：忽略不存在的文件并跳过交互确认。

- **应用实例**

  案例 1：删除文件 `/home/aaa.txt`（默认会提示确认）。

  ```bash
  aaa.txt  animal  bbb  hello  hello.txt  ok1.tx…
  [root@hadoop1 home]# rm aaa.txt
  rm: 是否删除普通空文件 "aaa.txt"？ y
  [root@hadoop1 home]# ls
  animal  bbb  hello  hello.txt  ok1.txt  ok2.txt
  [root@hadoop1 home]#
  ```

  案例 2：递归删除目录 `/home/bbb` 及其全部内容。

  ```bash
  animal  bbb  hello  hello.txt  ok1.txt  ok2…
  [root@hadoop1 home]# rm -rf bbb/
  [root@hadoop1 home]# ls
  animal  hello  hello.txt  ok1.txt  ok2.txt
  [root@hadoop1 home]#
  ```

- **使用细节**

  如需无提示强制删除，追加 `-f` 参数，例如 `rm -f 文件名` 或 `rm -rf 目录名`。

  ```bash
  animal  hello  hello.txt  ok1.txt  ok2.txt  tes…
  [root@hadoop1 home]# rm -f ok1.txt
  [root@hadoop1 home]# rm ok2.txt
  rm: 是否删除普通空文件 "ok2.txt"？ y
  [root@hadoop1 home]#
  ```

### 9.4.9 mv 指令

`mv`（move）用于移动文件或目录；当源与目标位于同一目录时等价于重命名，跨文件系统移动时则通过「复制 + 删除」实现。

- **基本语法**

  `mv <旧文件名> <新文件名>`（同目录下重命名）

  `mv <源路径> <目标目录>`（移动文件至目标目录）

- **应用实例**

  案例 1：将 `/home/aaa.txt` 重命名为 `pig.txt`。

  ```bash
  [root@hadoop1 home]# ls
  aaa.txt  animal  hello  hello.txt  test  tiger  xf  xm
  [root@hadoop1 home]# mv aaa.txt pig.txt
  [root@hadoop1 home]# ls
  animal  hello  hello.txt  pig.txt  test  tiger  xf  xm
  [root@hadoop1 home]#
  ```

  说明：`aaa.txt` 被重命名为 `pig.txt`。当源路径与目标路径处于同一目录时，`mv` 仅修改目录项名称。

  案例 2：将 `/home/pig.txt` 移动至 `/root` 目录。

  ```bash
  animal  hello  hello.txt  pig.txt  test  tiger  xf  xm  zwj
  [root@hadoop1 home]# mv pig.txt /root/
  [root@hadoop1 home]# cd /root/
  [root@hadoop1 ~]# ls
  anaconda-ks.cfg  Hello.java  install.log.syslog  0k.java  公共的  视频
  Desert.jpg       install.log  Koala.jpg           pig.txt  模板  图片
  [root@hadoop1 ~]#
  ```

  说明：文件已由 `/home` 迁移至 `/root`；切换到 `/root` 后执行 `ls` 可验证 `pig.txt` 已存在。

### 9.4.10 cat 指令

`cat`（concatenate）将文件内容连续输出至标准输出，仅用于读取，不支持就地编辑。

- **基本语法**

  `cat` [选项] 文件路径

- **常用选项**

  - `-n`（number）：为输出的每一行标注行号。

- **应用实例**

  案例 1：带行号查看 `/etc/profile`，并通过管道交由 `more` 分页显示。

  ```bash
  [root@hadoop1 ~]# cat -n /etc/profile | more
  ```

  说明：`-n` 为每行添加行号，管道符 `|` 将 `cat` 的标准输出传递给 `more` 进行分页浏览。

- **使用细节**

  `cat` 会一次性输出整个文件，查看长文件时通常配合分页器使用：`cat 文件名 | more`（也可使用 `less` 获得更灵活的控制）。

### 9.4.11 more 指令

`more` 是传统的全屏分页文本过滤器，按页输出文件内容并支持基础交互操作。由于需一次性加载待显示内容，处理超大文件时效率低于 `less`。

- **基本语法**

  `more` 文件路径

- **应用实例**

  案例：使用 `more` 分页查看 `/etc/profile`。

  ```bash
  /etc/profile
  ```

  执行后在终端进入全屏分页浏览界面，底部显示阅读进度百分比，按 `q` 退出；截图如下（左侧存在裁切）：

  ```bash
  ...usr/bin/id ]; then
  [root@hadoop1 ~]#
  [root@hadoop1 ~]# more /etc/profile
  ```

  说明：`more` 按屏输出内容，使用 `空格` 向下翻页、`q` 退出浏览。

- **快捷键**

  | 操作 | 功能说明 |
  | --- | --- |
  | 空格键（space） | 代表向下翻一页 |
  | Enter | 代表向下翻「一行」 |
  | q | 代表立刻离开 more，不再显示该文件内容 |
  | Ctrl+F | 向下滚动一屏 |
  | Ctrl+B | 返回上一屏 |
  | = | 输出当前行的行号 |
  | :f | 输出文件名和当前行的行号 |

  说明：以上为 `more` 的常用交互按键，按 `q` 可随时退出。

### 9.4.12 less 指令

`less` 是功能更强的分屏文本查看器，与 `more` 类似但支持双向翻页与关键字检索。它采用按需加载机制，仅读取当前屏幕所需内容，因此查看大文件时响应更快、资源占用更低。

- **基本语法**

  `less` 文件路径

- **应用实例**

  案例：使用 `less` 查看大文件 `/opt/金庸-射雕英雄传txt 精校版.txt`。

  ```bash
  ~]# cd /opt/
  opt]# ls
  ls-10.0.5-3228253.tar.gz  vmware-tools-distrib  金…
  opt]# less 金庸-射雕英雄传txt精校版.txt
  ```

- **快捷键**

  | 操作 | 功能说明 |
  | --- | --- |
  | 空格键 | 向下翻动一页 |
  | [pagedown] | 向下翻动一页 |
  | [pageup] | 向上翻动一页 |
  | /字串 | 向下搜寻「字串」的功能；n: 向下查找；N: 向上查找 |
  | ?字串 | 向上搜寻「字串」的功能；n: 向上查找；N: 向下查找 |
  | q | 离开 less 这个程序 |

  说明：`/` 与 `?` 分别支持向下、向上检索关键字，`n` / `N` 用于在同一方向上继续或反向定位匹配项。

### 9.4.13 > 指令和 >> 指令

标准输出重定向用于改变命令输出的流向：

- `>`（覆盖重定向）：将命令的标准输出写入目标文件；若文件已存在则清空原有内容，不存在则创建。
- `>>`（追加重定向）：将标准输出追加到目标文件末尾，保留原有内容；文件不存在时同样会创建。

- **基本语法**

  1) `ls -l` > 文件（将目录列表以覆盖方式写入指定文件，如 `a.txt`）

     ```bash
     [root@hadoop1 home]#
     [root@hadoop1 home]# ls -l > a.txt
     [root@hadoop1 home]#
     [root@hadoop1 home]# more a.txt
     总用量 28
     drwxr-xr-x. 3 root root 4096 3月 18 20:09 animal
     -rw-r--r--. 1 root root    0 3月 18 23:14 a.txt
     -rw-r--r--. 1 root root    0 3月 18 01:06 hello
     -rw-r--r--. 1 root root    0 3月 18 20:45 hello.txt
     -rw-r--r--. 1 root root  215 3月 18 23:07 mydate.txt
     drwxr-xr-x. 2 root root 4096 3月 18 20:39 test
     drwxr-xr-x. 2 root root 4096 3月 18 04:12 tiger
     drwx------. 4 xf   xf   4096 3月 18 04:45 xf
     drwx------. 4 500  500  4096 3月 18 04:08 xm
     drwx------. 5 zwj  wudang 4096 3月 18 20:53 zwj
     ```

     说明：`ls -l > a.txt` 会将长格式列表覆盖写入 `a.txt`；文件不存在时自动创建，已存在时原有内容被清空。

  2) `ls -al` >> 文件（将包含隐藏文件的目录列表追加到指定文件末尾，如 `aa.txt`）

     ```bash
     [root@hadoop1 home]#
     [root@hadoop1 home]# ls -l >> b.txt
     [root@hadoop1 home]# more b.txt
     总用量 32
     drwxr-xr-x. 3 root root 4096 3月 18 20:09 animal
     -rw-r--r--. 1 root root  534 3月 18 23:14 a.txt
     -rw-r--r--. 1 root root    0 3月 18 23:16 b.txt
     -rw-r--r--. 1 root root    0 3月 18 01:06 hello
     -rw-r--r--. 1 root root    0 3月 18 20:45 hello.txt
     -rw-r--r--. 1 root root  215 3月 18 23:07 mydate.txt
     ```

     说明：示例以 `>>` 将 `ls -l` 的输出追加到 `b.txt` 末尾，不覆盖已有行。

  3) `cat` 文件 1 > 文件 2（以文件 1 的内容覆盖写入文件 2，常用于复制或重建文件）

     ```bash
     [root@hadoop1 home]# cat /etc/profile > c.txt
     [root@hadoop1 home]#
     ```

  4) `echo` "内容" >> 文件（向文件末尾追加一行文本）

- **应用实例**

  案例 1：将 `/home` 的目录列表覆盖写入 `/home/info.txt`。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# ls -l /home/ > /home/info.txt
  [root@hadoop1 home]#
  [root@hadoop1 home]#
  [root@hadoop1 home]# more info.txt
  总用量 44
  drwxr-xr-x. 3 root root 4096 3月 18 20:09 animal
  -rw-r--r--. 1 root root  534 3月 18 23:14 a.txt
  -rw-r--r--. 1 root root 1172 3月 18 23:17 b.txt
  -rw-r--r--. 1 root root   18 3月 18 23:21 c.txt
  -rw-r--r--. 1 root root   18 3月 18 23:21 c.xt
  -rw-r--r--. 1 root root    0 3月 18 01:06 hello
  -rw-r--r--. 1 root root    0 3月 18 20:45 hello.txt
  ```

  案例 2：使用 `cal` 生成当前月历，并追加至 `/home/mycal`。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# cal >> /home/mycal
  ```

  说明：`>>` 为追加重定向，本次写入的日历信息附加在 `/home/mycal` 末尾，不影响文件中已有记录。

### 9.4.14 echo 指令

`echo` 将指定文本或变量展开后的值输出到标准输出（终端），常用于输出提示信息与写入文件内容。

- **基本语法**

  `echo` [选项] [字符串或变量]

- **应用实例**

  案例：输出环境变量 `$PATH`，查看当前命令搜索路径。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# echo $PATH
  /usr/lib64/qt-3.3/bin:/usr/local/sbin:/usr/local/bi…
  [root@hadoop1 home]#
  ```

  说明：`$PATH` 保存了 shell 查找可执行程序的目录列表，各目录以 `:` 分隔。

  案例：输出字符串 `hello,world!`。

### 9.4.15 head 指令

`head` 用于输出文件起始部分内容，默认显示前 10 行，常用于快速预览大文件头部。

- **基本语法**

  `head` 文件路径（默认输出前 10 行）

  `head -n 5` 文件路径（指定输出前 5 行，行数可按需调整）

- **应用实例**

  案例：查看 `/etc/profile` 的前 5 行，并对比默认输出。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# head -n 5 /etc/profile
  # /etc/profile

  # System wide environment and startup programs, for logi…
  # Functions and aliases go in /etc/bashrc

  [root@hadoop1 home]# head /etc/profile
  ```

### 9.4.16 tail 指令

`tail` 用于输出文件末尾内容，默认显示最后 10 行；配合 `-f` 可持续跟踪日志等文件的实时追加。

- **基本语法**

  1) `tail` 文件路径（默认输出最后 10 行）
  2) `tail -n 5` 文件路径（指定输出最后 5 行）
  3) `tail -f` 文件路径（follow 模式，持续监测并输出新增内容，常用于日志排查，按 `Ctrl+C` 结束）

- **应用实例**

  案例 1：查看 `/etc/profile` 的最后 5 行。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# tail -n 5 /etc/profile
      fi
  done

  unset i
  unset -f pathmunge
  ```

  案例 2：使用 `tail -f` 实时监控 `mydate.txt`，验证文件追加新内容时终端能否即时输出。

  ![tail -f 实时监控 mydate.txt](./images/ch09-030.png)

### 9.4.17 ln 指令

软链接（symbolic link，又称符号链接）是一种特殊文件，其数据内容为所指向目标文件的路径，作用类似 Windows 快捷方式；删除或移动原文件后，软链接将失效。

- **基本语法**

  `ln -s` <目标文件或目录> <软链接名>（为指定目标创建符号链接）

- **应用实例**

  案例 1：在 `/home` 下创建指向 `/root` 的软链接 `linkToRoot`。

  ![ln -s 创建软链接 linkToRoot](./images/ch09-031.png)

  案例 2：删除软链接 `linkToRoot`。

  ![rm -rf 删除软链接 linkToRoot](./images/ch09-032.png)

- **细节说明**

  说明：进入软链接目录后，`pwd` 显示的是逻辑路径（软链接所在路径）；如需查看实际物理路径，可使用 `pwd -P`。

### 9.4.18 history 指令

`history` 用于查看当前 shell 会话记录的命令历史，并可借助历史编号重复执行既有命令。

- **基本语法**

  `history`（列出当前会话的命令历史及编号）

- **应用实例**

  案例 1：列出当前会话全部历史命令。

  ```bash
  179  ls -l
  180  history
  [root@hadoop1 home]# history
  ```

  说明：每条历史命令均带有序号，可通过 `!<编号>` 快速重新执行，例如 `!178`。

  案例 2：仅显示最近执行的 10 条历史命令。

  ```bash
  [root@hadoop1 home]# history 10
   172  ls
   173  cd ..
   174  ls
   175  ls -l
   176  rm -rf linkToRoot/
   177  rm -rf linkToRoot
   178  ls
   179  ls -l
   180  history
  ```

  说明：`history N` 按指定的 `N` 截断输出，只显示最近 `N` 条记录。

  案例 3：按历史编号重新执行指定命令。

  ```bash
  181  history 10
  [root@hadoop1 home]# !178
  animal  a.txt  b.txt  c.txt  c.xt  hello  hell…
  [root@hadoop1 home]#
  ```

  说明：`!178` 触发执行历史列表中编号为 178 的命令（此处为 `ls`）。

## 9.5 时间日期类

### 9.5.1 date 指令 - 显示当前日期

- **基本语法**

  1) `date`（以默认格式输出当前日期与时间）
  2) `date +%Y`（仅输出四位年份）
  3) `date +%m`（仅输出月份，两位补零）
  4) `date +%d`（仅输出日期，两位补零）
  5) `date "+%Y-%m-%d %H:%M:%S"`（按自定义格式输出年月日时分秒）

- **应用实例**

  案例 1：以系统默认格式查看当前时间。

  ```bash
  [root@hadoop1 home]# date
  2018年 11月 11日 星期日 11:14:12 CST
  [root@hadoop1 home]#
  ```

  说明：不带格式参数时，`date` 输出本地时区下的完整日期、星期与时分秒（含时区标识）。

  案例 2：通过格式符自定义日期输出格式。

  ```bash
  [root@hadoop1 home]# date "+%Y-%m-%d"
  2018-11-11
  [root@hadoop1 home]# date "+%Y %m %d"
  2018 11 11
  [root@hadoop1 home]#
  ```

  说明：`+` 后为格式字符串，`%Y` 表示四位年份、`%m` 表示月份、`%d` 表示日期，可自由组合分隔符。

  案例 3：输出精确到秒的日期时间。

  ```bash
  [root@hadoop1 ~]# date "+%Y-%m-%d %H:%M:%S"
  2018-11-11 11:22:09
  [root@hadoop1 ~]#
  ```

### 9.5.2 date 指令 - 设置日期

- **基本语法**

  `date -s` "<日期时间>"（以指定时间设置系统时钟，通常需要 root 权限）

- **应用实例**

  案例 1：将系统时间设置为 `2018-10-10 11:22:22`，随后用 `date` 验证。

  ```bash
  [root@hadoop1 ~]# date -s "2018-10-10 11:22:22"
  2018年 10月 10日 星期三 11:22:22 CST
  [root@hadoop1 ~]# date
  2018年 10月 10日 星期三 11:22:28 CST
  [root@hadoop1 ~]#
  ```

### 9.5.3 cal 指令

`cal`（calendar）用于输出指定月份或年份的日历，默认显示当月。

- **基本语法**

  `cal` [年份 | 月份 年份]（不指定参数时显示当月日历，也可指定年份或具体月份）

- **应用实例**

  案例 1：显示当月日历。

  ```bash
  [root@hadoop1 ~]# cal
       十月 2018
  日 一 二 三 四 五 六
      1  2  3  4  5  6
   7  8  9 10 11 12 13
  14 15 16 17 18 19 20
  21 22 23 24 25 26 27
  28 29 30 31
  ```

  说明：不带参数时 `cal` 输出当月日历，截图中的高亮日期（10 日）为当天。

  案例 2：输出 2020 年全年日历。

  ![cal 2020 显示 2020 年日历](./images/ch09-036.png)

## 9.6 搜索查找类

### 9.6.1 find 指令

`find` 从指定起始目录递归遍历整个目录树，按给定条件匹配文件与目录并输出其路径；相比基于索引的 `locate`，结果实时准确，但全盘扫描耗时较长。

- **基本语法**

  `find` <起始目录> [匹配条件]

- **选项说明**

  | 选项 | 功能 |
  | --- | --- |
  | `-name <模式>` | 按文件名匹配，支持 `*`、? 等通配符 |
  | `-user <用户名>` | 按文件属主匹配 |
  | `-size <大小>` | 按文件大小匹配，`+n` 大于、`-n` 小于、`n` 等于 |

  说明：以上为最高频的三类匹配条件，可组合使用以实现多条件筛选。

- **应用实例**

  案例 1：按文件名在 `/home` 目录树中精确查找 `hello.txt`。

  ```bash
  [root@hadoop1 ~]# find /home -name hello.txt
  /home/hello.txt
  [root@hadoop1 ~]#
  ```

  说明：以 `/home` 为搜索起点，`-name` 指定按名称精确匹配 `hello.txt`。

  案例 2：按属主在 `/opt` 中查找属于用户 `nobody` 的文件。

  ```bash
  [root@hadoop1 ~]# find /opt -user nobody
  [root@hadoop1 ~]#
  ```

  案例 3：以根目录 `/` 为起点查找大于 20 MB 的文件（`+n` 表示大于、`-n` 表示小于、`n` 表示等于）。

  ```bash
  [root@hadoop1 ~]# find / -size +20M
  /boot/initramfs-2.6.32-642.el6.x86_64.img
  /var/cache/yum/x86_64/6/updates/5b9fee46107f23caad93a81…
  -rw-r--r--. 1 root root 20M 11月 11 2010 /usr/…
  [root@hadoop1 ~]# find / -size -20M
  -rw-r--r--. 1 root root 20M 11月 11 2010 /usr/share…
  [root@hadoop1 ~]# find / -size 20M
  find: “/proc/3340/task/3340/fd/5”: 没有那个文件或目…
  find: “/proc/3340/task/3340/fdinfo/5”: 没有那个文件…
  1m = 1024k
  [root@hadoop1 ~]# find / -size +20480K
  find: 无效的 -size 类型“K”
  [root@hadoop1 ~]# find / -size +20480k
  /boot/initramfs-2.6.32-642.el6.x86_64.img
  /var/cache/yum/x86_64/6/updates/5b9fee46107f23caad93a81…
  /var/cache/yum/x86_64/6/updates/f7462271d9ac780ce9d8…
  /var/cache/yum/x86_64/6/base/57de5f5b01f94e309bc9d20…
  ```

  补充：结合通配符查询根目录下所有 `.txt` 文件（建议加引号避免 shell 提前展开 `*`）：

  ```bash
  [root@hadoop1 ~]# find / -name *.txt
  ```

### 9.6.2 locate 指令

`locate` 基于系统预建的文件名索引数据库（mlocate/locate database）进行检索，无需遍历文件系统，因此查询速度远快于 `find`。由于数据库按计划更新，新创建或刚删除的文件可能暂时无法反映，管理员可手动执行 `updatedb` 同步索引。

- **基本语法**

  `locate` 文件名或匹配模式

- **特别说明**

  由于 `locate` 依赖本地索引数据库，首次使用前须执行 `updatedb` 生成数据库；数据库内容变更后亦需刷新以保证结果准确。

- **应用实例**

  案例 1：先更新索引数据库，再使用 `locate` 快速定位 `hello.txt`。

  ```bash
  [root@hadoop1 ~]# updatedb
  [root@hadoop1 ~]#
  [root@hadoop1 ~]# locate hello.txt
  /home/hello.txt
  [root@hadoop1 ~]#
  ```

  说明：`updatedb` 扫描文件系统并重建 locate 索引数据库，执行成功后即可查询。

### 9.6.3 grep 指令和管道符号 |

`grep` 基于正则表达式在文本中筛选匹配行；管道符 `|` 将上游命令的标准输出作为下游命令的标准输入，实现命令组合。

- **基本语法**

  `grep` [选项] <匹配模式> [文件路径]

- **常用选项**

  | 选项 | 功能 |
  | --- | --- |
  | `-n` | 在匹配行前输出其在文件中的行号 |
  | `-i` | 忽略字母大小写差异进行匹配 |

  说明：`-n` 便于快速定位匹配位置，`-i` 用于不区分大小写的检索；二者可组合为 `-ni`。

- **应用实例**

  案例 1：在 `hello.txt` 中检索包含 `yes` 的行并输出行号，对比区分大小写（`-n`）与忽略大小写（`-ni`）的差异。

  ![grep -n 与 -ni 区分/忽略大小写](./images/ch09-045.png)

## 9.7 压缩和解压类

### 9.7.1 gzip/gunzip 指令

`gzip` 使用 DEFLATE 算法压缩单个文件并生成 `.gz` 归档，`gunzip` 用于将其还原；二者均不保留原始未压缩文件。

- **基本语法**

  `gzip` 文件路径（压缩为 `<文件名>.gz`，默认删除源文件）

  `gunzip` <文件名>.gz（解压 `.gz` 文件并恢复原名）

- **应用实例**

  案例 1：压缩 `/home` 下的 `hello.txt`，生成 `hello.txt.gz`。

  ```bash
  [root@hadoop1 home]# ls
  a1.txt  a2.txt  animal  hello  hello.txt  info.tx…
  [root@hadoop1 home]# gzip hello.txt
  [root@hadoop1 home]# ls
  a1.txt  a2.txt  animal  hello  hello.txt.gz  info…
  [root@hadoop1 home]#
  ```

  案例 2：解压 `/home` 下的 `hello.txt.gz`，恢复为 `hello.txt`。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# gunzip hello.txt.gz
  [root@hadoop1 home]# ls
  a1.txt  a2.txt  animal  hello  hello.txt  info.txt  mycal  my…
  [root@hadoop1 home]#
  ```

- **细节说明**

  注意：`gzip` 默认以压缩结果替换原文件；如需保留源文件，可使用 `gzip -c 文件 > 文件.gz`。

### 9.7.2 zip/unzip 指令

`zip` 与 `unzip` 用于处理 `.zip` 格式归档，支持多文件与目录打包，跨平台兼容性好，常用于项目发布包与交付物分发。

- **基本语法**

  `zip` [选项] <归档名>.zip <待压缩内容>（创建 ZIP 归档）

  `unzip` [选项] <归档名>.zip（解压 ZIP 归档）

- **`zip` 常用选项**

  - `-r`（recursive）：递归处理目录及其全部子内容。

- **`unzip` 的常用选项**

  - `-d <目录>`：指定解压目标目录（目录需预先存在）。

- **应用实例**

  案例 1：递归压缩 `/home` 目录并生成 `mypackage.zip`。

  ```bash
  [root@hadoop1 home]# zip -r mypackage.zip /home/
  adding: home/ (stored 0%)
  adding: home/xf/ (stored 0%)
  adding: home/xf/.gnome2/ (stored 0%)
  adding: home/xf/.mozilla/ (stored 0%)
  ```

  案例 2：将 `mypackage.zip` 解压至指定目录 `/opt/tmp`。

  ```bash
  [root@hadoop1 home]# unzip -d /opt/tmp/ mypackage.zip
  Archive:  mypackage.zip
  creating: /opt/tmp/home/
  creating: /opt/tmp/home/xf/
  ```

### 9.7.3 tar 指令

`tar` 是归档工具，本身只负责将多个文件与目录打包为 `.tar`；配合 `-z` 调用 gzip 压缩后生成常见的 `.tar.gz` 归档，是 Linux 下软件分发的标准格式。

- **基本语法**

  `tar` [选项] <归档名>.tar.gz <打包内容>（创建并压缩归档）

- **选项说明**

  | 选项 | 功能 |
  | --- | --- |
  | `-c` | create，创建新的归档文件 |
  | `-v` | verbose，显示处理的文件列表 |
  | `-f` | file，指定归档文件名（通常置于选项末位） |
  | `-z` | gzip，归档同时经 gzip 压缩/解压 |
  | `-x` | extract，从归档中提取文件 |

  说明：打包常用组合 `-zcvf`，解包常用组合 `-zxvf`；解包到指定目录时可追加 `-C <目录>`。

- **应用实例**

  案例 1：将 `/home/a1.txt` 与 `/home/a2.txt` 打包并压缩为 `a.tar.gz`。

  ```bash
  [root@hadoop1 home]#
  [root@hadoop1 home]# ls
  a1.txt  a2.txt  animal  hello  hello.txt  info.txt  mycal  mydate.txt  mypackage.zip
  [root@hadoop1 home]# tar -zcvf a.tar.gz a1.txt a2.txt
  a1.txt
  a2.txt
  [root@hadoop1 home]# ls
  a1.txt  a2.txt  animal  a.tar.gz  hello  hello.txt  info.txt  mycal  mydate.txt
  [root@hadoop1 home]#
  ```

  说明：`-f` 后为生成的归档名 `a.tar.gz`，其后的 `a1.txt`、`a2.txt` 为纳入归档的源文件。

  案例 2：将 `/home` 目录整体打包压缩为 `myhome.tar.gz`。

  ```bash
  [root@hadoop1 home]# tar -zcvf myhome.tar.gz /home/
  ```

  案例 3：先删除 `a2.txt`，再从 `a.tar.gz` 解包以验证恢复效果。

  ```bash
  [root@hadoop1 home]# rm a2.txt
  [root@hadoop1 home]# ls
  animal  a.tar.gz  hello  hello.txt  info.txt  mycal  mydate…
  [root@hadoop1 home]# tar -zxvf a.tar.gz
  a1.txt
  a2.txt
  [root@hadoop1 home]# ls
  a1.txt  a2.txt  animal  a.tar.gz  hello  hello.txt  info.txt
  [root@hadoop1 home]#
  ```

  案例 4：通过 `-C` 选项将 `myhome.tar.gz` 解压至 `/opt/` 目录。

  ```bash
  [root@hadoop1 opt]# cd /home/
  [root@hadoop1 home]# ls
  .txt  a2.txt  animal  a.tar.gz  hello  hello.txt  info.txt  mycal
  [root@hadoop1 home]# tar -zxvf myhome.tar.gz -C /opt/
  ```

  注意：`-C` 指定的目标目录必须预先存在，否则 `tar` 会报错退出。
