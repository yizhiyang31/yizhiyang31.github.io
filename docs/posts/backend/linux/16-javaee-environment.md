---
title: 第 16 章 JavaEE 定制篇搭建 JavaEE 环境
excerpt: Linux 课程第 16 章：JavaEE 定制篇搭建 JavaEE 环境。
author: yizhiyang
date: 2026-12-12
category:
  - 后端
tag:
  - Linux
  - Shell
  - 学习笔记
---

# 第 16 章 JavaEE 定制篇搭建 JavaEE 环境

## 16.1 概述

### 16.1.1 示意图

![Windows 环境下开发 JavaEE 迁移至 Linux 环境示意图](./images/ch16-001.png)

在 Linux 下进行 JavaEE 开发，需要安装如下软件：

| 软件 | 安装包 |
| --- | --- |
| MySQL | `mysql-5.6.14.tar.gz` |
| JDK | `jdk-7u79-linux-x64.gz` |
| Eclipse | `eclipse-jee-mars-2-linux-gtk-x86_64.tar.gz` |
| Tomcat | `apache-tomcat-7.0.70.tar.gz` |

## 16.2 安装 JDK

### 16.2.1 安装步骤

1) 先将软件通过 Xftp 5 上传到 `/opt` 下。
2) 解压缩到 `/opt`。
3) 配置环境变量，编辑 `/etc/profile`：

```bash
vim /etc/profile
```

在文件末尾添加如下配置（`JAVA_HOME` 为 JDK 解压路径，`PATH` 加入 JDK 的 `bin` 目录，`export` 使变量成为环境变量生效）：

```bash
JAVA_HOME=/opt/jdk1.7.0_79
PATH=$JAVA_HOME/bin:$PATH
export JAVA_HOME PATH
```

4) 需要注销用户，环境变量才能生效：运行级别 3 下执行 `logout`，运行级别 5 下注销并重新登录。
5) 在任何目录下都可以使用 `java` 和 `javac` 命令：

```bash
[root@hadoop1 桌面]# java
用法：java [-options] class [args...]
           (执行类)
   或  java [-options] -jar jarfile [args...]
           (执行 jar 文件)
其中选项包括:
    -d32    使用 32 位数据模型 (如果可用)
    -d64    使用 64 位数据模型 (如果可用)
    -server 选择 "server" VM
```

### 16.2.2 测试是否安装成功

编写一个简单的 `Hello.java`，输出 `hello`：

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("hello");
    }
}
```

编译并运行：

```bash
[root@hadoop1 opt]# javac Hello.java
[root@hadoop1 opt]# java Hello
hello
[root@hadoop1 opt]#
```

## 16.3 安装 Tomcat

### 16.3.1 安装步骤

1) 解压缩到 `/opt`：

```bash
[root@hadoop1 opt]# tar -zxvf apache-tomcat-7.0.70.tar.gz
```

2) 进入 Tomcat 的 `bin` 目录并执行 `./startup.sh` 启动：

```bash
[root@hadoop1 bin]# ./startup.sh
Using CATALINA_BASE:   /opt/apache-tomcat-7.0.70
Using CATALINA_HOME:   /opt/apache-tomcat-7.0.70
Using CATALINA_TMPDIR: /opt/apache-tomcat-7.0.70/temp
Using JRE_HOME:        /opt/jdk1.7.0_79
Using CLASSPATH:       ...
```

解压后的目录包含 `bin`、`conf`、`lib`、`logs`、`temp`、`webapps`、`work` 等子目录，`bin` 下有 `startup.sh`、`shutdown.sh`、`catalina.sh`、`configtest.sh` 等脚本；此时在 Linux 本地浏览器中已可访问 Tomcat。

![Tomcat 解压目录及 bin 脚本列表](./images/ch16-008.png)

3) 开放 8080 端口，使外网也能访问 Tomcat，编辑 `/etc/sysconfig/iptables`：

```bash
vim /etc/sysconfig/iptables
```

在 `*filter` 规则中加入放行 8080 端口的规则：

```text
-A INPUT -m state --state NEW -m tcp -p tcp --dport 8080 -j ACCEPT
```

4) 重启防火墙并查看规则，确认 8080 端口已打开：

```bash
[root@hadoop1 bin]# service iptables restart
iptables：将链设置为政策 ACCEPT：filter        [确定]
iptables：清除防火墙规则：                     [确定]
iptables：正在卸载模块：                       [确定]
iptables：应用防火墙规则：                     [确定]
[root@hadoop1 bin]# service iptables status
表格：filter
Chain INPUT (policy ACCEPT)
num  target     prot opt source               destination
1    ACCEPT     all  --  0.0.0.0/0            0.0.0.0/0           state RELATED,ESTABLISHED
2    ACCEPT     icmp --  0.0.0.0/0            0.0.0.0/0
3    ACCEPT     all  --  0.0.0.0/0            0.0.0.0/0
4    ACCEPT     tcp  --  0.0.0.0/0            0.0.0.0/0           state NEW tcp dpt:8080
5    ACCEPT     tcp  --  0.0.0.0/0            0.0.0.0/0           state NEW tcp dpt:22
6    REJECT     all  --  0.0.0.0/0            0.0.0.0/0           reject-with icmp-host-prohibited
```

### 16.3.2 测试是否安装成功

在 Windows 或 Linux 浏览器中访问 `http://linuxip:8080`（如 `http://192.168.184.130:8080`），出现 Tomcat 欢迎页即表示安装成功。

![浏览器访问 Apache Tomcat/7.0.70 欢迎页](./images/ch16-012.png)

## 16.4 Eclipse 的安装

### 16.4.1 安装步骤

1) 解压缩到 `/opt`：

```bash
[root@hadoop1 opt]# tar -zxvf eclipse-jee-mars-2-linux-gtk-x86_64.tar.gz
```

2) 启动 Eclipse 并配置 JRE 和 Server，有两种启动方式：
   - 方式 1：创建一个快捷方式。
   - 方式 2：进入 Eclipse 解压后的目录，执行 `./eclipse`。

3) 编写 JSP 页面并测试，例如访问 `http://192.168.184.130:8080/demo/hello.jsp`，页面输出 `hello from Linux`。

![浏览器访问 demo/hello.jsp 输出 hello from Linux](./images/ch16-014.png)

## 16.5 MySQL 的安装和配置

### 16.5.1 安装的步骤和文档

> 说明：由于 MySQL 安装耗时较长，授课时可以考虑最先安装 MySQL。相关安装软件见课件。

注意：安装前先删除系统中已有的 MySQL 相关软件。

安装步骤请参考课件文档 `尚硅谷centos6.8下安装mysql.docx.zip`。

### 16.5.2 说明

请同学们按照文档一步一步完成安装。
