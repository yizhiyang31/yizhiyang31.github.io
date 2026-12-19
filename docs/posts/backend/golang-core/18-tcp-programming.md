---
title: 第 18 章 TCP 编程
excerpt: 第 18 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 18.1 看两个实际应用

- QQ,迅雷,百度网盘客户端.新浪网站,京东商城,淘宝..

<p align="center" style="margin:4px 0;"><img src="./images/ch18-001.png" alt="图 1" style="display:block;width:100%;margin:0 auto;" /></p>

## 18.2 网络编程基本介绍

Golang 的主要设计目标之一就是面向大规模后端服务程序，网络通信这块是服务端程序必不可少也是至关重要的一部分。  
- 网络编程有两种:  
1. TCP socket 编程，是网络编程的主流。之所以叫Tcp socket 编程，是因为底层是基于Tcp/ip 协议的. 比如: QQ 聊天[示意图]  
2. b/s 结构的http 编程，我们使用浏览器去访问服务器时，使用的就是http 协议，而http 底层依旧是用tcp socket 实现的。[示意图] 比如: 京东商城【这属于go web 开发范畴】

### 18.2.1 网线,网卡,无线网卡

计算机间要相互通讯,必须要求网线,网卡,或者是无线网卡.

![图 2](./images/ch18-002.png)

### 18.2.2 协议(tcp/ip)

TCP/IP（Transmission Control Protocol/Internet Protocol)的简写,中文译名为传输控制协议/因特网互联协议，又叫网络通讯协议，这个协议是Internet 最基本的协议、Internet 国际互联网络的基础，简单地说，就是由网络层的IP 协议和传输层的TCP 协议组成的。

<p align="center" style="margin:4px 0;"><img src="./images/ch18-003.png" alt="图 3" style="display:block;width:100%;margin:0 auto;" /></p>

### 18.2.3 OSI 与Tcp/ip 参考模型(推荐tcp/ip 协议3 卷)

![图 4](./images/ch18-004.png)

![图 5](./images/ch18-005.png)

### 18.2.4 ip 地址

概述：每个internet 上的主机和路由器都有一个ip 地址，它包括网络号和主机号，ip 地址有ipv4(32位)或者ipv6(128 位). 可以通过ipconfig 来查看

```text
C:\Users\Administrator>ipconfig

Windows IP 配置


无线局域网适配器 无线网络连接 2:

   媒体状态 . . . . . . . . . . . . : 媒体已断开
   连接特定的 DNS 后缀 . . . . . . . :

无线局域网适配器 无线网络连接:

   连接特定的 DNS 后缀 . . . . . . . :
   本地链接 IPv6 地址. . . . . . . . : fe80::3c46:ea3c:8703:de88%14
   IPv4 地址 . . . . . . . . . . . . : 192.168.1.7
   子网掩码  . . . . . . . . . . . . : 255.255.255.0
   默认网关. . . . . . . . . . . . . : fe80::1%14
                                       192.168.1.1
```

### 18.2.5 端口(port)-介绍

我们这里所指的端口不是指物理意义上的端口，而是特指TCP/IP 协议中的端口，是逻辑意义上的端口。  
如果把IP 地址比作一间房子，端口就是出入这间房子的门。真正的房子只有几个门，但是一个IP 地址的端口可以有65536（即：256×256）个之多！端口是通过端口号来标记的，端口号只有整数，范围是从0 到65535（256×256-1）

<p align="center" style="margin:4px 0;"><img src="./images/ch18-006.png" alt="图 7" style="display:block;width:100%;margin:0 auto;" /></p>

### 18.2.6 端口(port)-分类

- 0 号是保留端口.  
- 1-1024 是固定端口(程序员不要使用)  
	又叫有名端口,即被某些程序固定使用,一般程序员不使用.  
	22: SSH 远程登录协议23: telnet 使用21: ftp 使用  
	25: smtp 服务使用80: iis 使用7: echo 服务  
- 1025-65535 是动态端口  
	这些端口，程序员可以使用.

### 18.2.7 端口(port)-使用注意

1. 在计算机(尤其是做服务器)要尽可能的少开端口  
2. 一个端口只能被一个程序监听  
3. 如果使用netstat –an 可以查看本机有哪些端口在监听  
4. 可以使用netstat –anb 来查看监听端口的pid,在结合任务管理器关闭不安全的端口

## 18.3 tcp socket 编程的客户端和服务器端

为了授课方法，我们将tcp socket 编程，简称socket 编程.下图为Golang socket 编程中客户端和服务器的网络分布

<p align="center" style="margin:4px 0;"><img src="./images/ch18-007.png" alt="图 8" style="display:block;width:100%;margin:0 auto;" /></p>

## 18.4 tcp socket 编程的快速入门

### 18.4.1 服务端的处理流程

1. 监听端口8888  
2. 接收客户端的tcp 链接，建立客户端和服务器端的链接.  
3. 创建goroutine，处理该链接的请求(通常客户端会通过链接发送请求包)

### 18.4.2 客户端的处理流程

1. 建立与服务端的链接  
2. 发送请求数据[终端]，接收服务器端返回的结果数据  
3. 关闭链接

### 18.4.3 简单的程序示意图

![图 9](./images/ch18-008.png)

### 18.4.4 代码的实现

- 程序框架图示意图  
- 服务器端功能:  
	编写一个服务器端程序，在8888 端口监听可以和多个客户端创建链接 
	链接成功后，客户端可以发送数据，服务器端接受数据，并显示在终端上.  
	先使用telnet 来测试，然后编写客户端程序来测试  
- 服务端的代码:

```go
package main

import (
	"fmt"
	"net" // 做网络socket 开发时,net 包含有我们需要所有的方法和函数
	_ "io"
)

func process(conn net.Conn) {
	// 这里我们循环的接收客户端发送的数据
	defer conn.Close() // 关闭conn
	for {
		// 创建一个新的切片
		buf := make([]byte, 1024)
		// conn.Read(buf)
		// 1. 等待客户端通过conn 发送信息
		// 2. 如果客户端没有wrtie[发送]，那么协程就阻塞在这里
		fmt.Printf("服务器在等待客户端%s 发送信息\n", conn.RemoteAddr().String())
		n, err := conn.Read(buf) // 从conn 读取
		if err != nil {
			fmt.Printf("客户端退出err=%v", err)
			return // !!!
		}
		// 3. 显示客户端发送的内容到服务器的终端
		fmt.Print(string(buf[:n]))
	}
}

func main() {
	fmt.Println("服务器开始监听....")
	// net.Listen("tcp", "0.0.0.0:8888")
	// 1. tcp 表示使用网络协议是tcp
	// 2. 0.0.0.0:8888 表示在本地监听8888 端口
	listen, err := net.Listen("tcp", "0.0.0.0:8888")
	if err != nil {
		fmt.Println("listen err=", err)
		return
	}
	defer listen.Close() // 延时关闭listen
	// 循环等待客户端来链接我
	for {
		// 等待客户端链接
		fmt.Println("等待客户端来链接....")
		conn, err := listen.Accept()
		if err != nil {
			fmt.Println("Accept() err=", err)
		} else {
			fmt.Printf("Accept() suc con=%v 客户端ip=%v\n", conn, conn.RemoteAddr().String())
		}
		// 这里准备其一个协程，为客户端服务
		go process(conn)
	}
	// fmt.Printf("listen suc=%v\n", listen)
}
```

- 客户端功能:  
1. 编写一个客户端端程序，能链接到服务器端的8888 端口  
2. 客户端可以发送单行数据，然后就退出  
3. 能通过终端输入数据(输入一行发送一行), 并发送给服务器端[]  
4. 在终端输入exit,表示退出程序.  
5. 代码:

```go
package main

import (
	"bufio"
	"fmt"
	"net"
	"os"
)

func main() {
	conn, err := net.Dial("tcp", "192.168.20.253:8888")
	if err != nil {
		fmt.Println("client dial err=", err)
		return
	}
	// 功能一：客户端可以发送单行数据，然后就退出
	reader := bufio.NewReader(os.Stdin) //os.Stdin 代表标准输入[终端]
	// 从终端读取一行用户输入，并准备发送给服务器
	line, err := reader.ReadString('\n')
	if err != nil {
		fmt.Println("readString err=", err)
	}
	// 再将line 发送给服务器
	n, err := conn.Write([]byte(line))
	if err != nil {
		fmt.Println("conn.Write err=", err)
	}
	fmt.Printf("客户端发送了%d 字节的数据，并退出", n)
}
```

对client.go 做了改进：

```go
for {

	// 从终端读取一行用户输入，并准备发送给服务器
	line, err := reader.ReadString('\n')
	if err != nil {
		fmt.Println("readString err=", err)
	}

	// 如果用户输入的是 exit就退出
	line = strings.Trim(line, " \r\n")
	if line == "exit" {
		fmt.Println("客户端退出..")
		break
	}

	// 再将line 发送给 服务器
	_, err = conn.Write([]byte(line + "\n"))
	if err != nil {
		fmt.Println("conn.Write err=", err)
	}

}
```


## 18.5 经典项目-海量用户即时通讯系统

### 18.5.1 项目开发流程

需求分析--> 设计阶段---> 编码实现--> 测试阶段-->实施

### 18.5.2 需求分析

1. 用户注册  
2. 用户登录  
3. 显示在线用户列表  
4. 群聊(广播)  
5. 点对点聊天  
6. 离线留言

### 18.5.3 界面设计

```text
----------------欢迎登陆多人聊天系统:----------------
                1 登录聊天系统
                2 注册用户
                3 退出系统
请选择(1-3):
------------------------------------
1
登录...
请输入用户id:
100
请输入用户密码:
200
你输入的 userid=100 pwd=200
```

### 18.5.4 项目开发前技术准备

项目要保存用户信息和消息数据，因此我们需要学习数据库(Redis 或者Mysql) , 这里我们选择Redis ，所以先给同学们讲解如何在Golang 中使用Redis.

![图 13](./images/ch18-009.png)

### 18.5.5 实现功能-显示客户端登录菜单

功能：能够正确的显示客户端的菜单。  
界面：

```text
----------------欢迎登陆多人聊天系统:----------------
                1 登录聊天系统
                2 注册用户
                3 退出系统
请选择(1-3):
------------------------------------
1
登录...
请输入用户id:
100
请输入用户密码:
200
你输入的 userid=100 pwd=200
```

```text
1. 显示在线用户列表
2. 发送信息
3. 信息列表
4. 退出系统
```


思路分析：这个非常简单，直接写.  
代码实现：  
client/main.go

```go
package main

import (
	"fmt"
	"os"
)

// 定义两个变量，一个表示用户id，一个表示用户密码
var userId int
var userPwd string

func main() {

	// 接收用户的选择
	var key int
	// 判断是否还继续显示菜单
	var loop = true

	for loop {
		fmt.Println("----------------欢迎登陆多人聊天系统------------")
		fmt.Println("\t\t\t 1 登陆聊天室")
		fmt.Println("\t\t\t 2 注册用户")
		fmt.Println("\t\t\t 3 退出系统")
		fmt.Println("\t\t\t 请选择(1-3):")

		fmt.Scanf("%d\n", &key)
		switch key {
		case 1:
			fmt.Println("登陆聊天室")
			loop = false
		case 2:
			fmt.Println("注册用户")
			loop = false
		case 3:
			fmt.Println("退出系统")
			// loop = false
			os.Exit(0)
		default:
			fmt.Println("你的输入有误，请重新输入")
		}

	}

	// 更加用户的输入，显示新的提示信息
	if key == 1 {
		// 说明用户要登陆
		fmt.Println("请输入用户的id")
		fmt.Scanf("%d\n", &userId)
		fmt.Println("请输入用户的密码")
		fmt.Scanf("%s\n", &userPwd)
		// 先把登陆的函数，写到另外一个文件， 比如login.go
		err := login(userId, userPwd)
		if err != nil {
			fmt.Println("登陆失败")
		} else {
			fmt.Println("登陆成功")
		}

	} else if key == 2 {
		fmt.Println("进行用户注册的逻辑....")
	}
}
```

client/login.go

```go
package main

import (
	"fmt"
)

// 写一个函数，完成登录
func login(userId int, userPwd string) (err error) {

	//下一个就要开始定协议..
	fmt.Printf(" userId = %d userPwd=%s\n", userId, userPwd)

	return nil
}
```

### 18.5.6 实现功能-完成用户登录

- 要求：先完成指定用户的验证，用户id=100, 密码pwd=123456 可以登录，其它用户不能登录  
- 这里需要先说明一个Message 的组成(示意图)，并发送一个Message 的流程

<p align="center" style="margin:4px 0;"><img src="./images/ch18-010.png" alt="图 20" style="display:block;width:100%;margin:0 auto;" /></p>

- 1.完成客户端可以发送消息长度，服务器端可以正常收到该长度值  
分析思路  
(1) 先确定消息Message 的格式和结构  
(2) 然后根据上图的分析完成代码  
(3) 示意图

![图 21](./images/ch18-011.png)

代码实现：  
server/main.go

```go
package main

import (
	"fmt"
	"net"
)

// 处理和客户端的通讯
func process(conn net.Conn) {
	// 这里需要延时关闭conn
	defer conn.Close()

	// 循环的客户端发送的信息
	for {
		buf := make([]byte, 8096)
		fmt.Println("读取客户端发送的数据...")
		n, err := conn.Read(buf[:4])
		if n != 4 || err != nil {
			fmt.Println("conn.Read err=", err)
			return
		}
		fmt.Println("读到的buf=", buf[:4])
	}
}

func main() {
	// 提示信息
	fmt.Println("服务器在8889端口监听....")
	listen, err := net.Listen("tcp", "0.0.0.0:8889")
	defer listen.Close()
	if err != nil {
		fmt.Println("net.Listen err=", err)
		return
	}
	// 一旦监听成功，就等待客户端来链接服务器
	for {
		fmt.Println("等待客户端来链接服务器......")
		conn, err := listen.Accept()
		if err != nil {
			fmt.Println("listen.Accept err=", err)
		}

		// 一旦链接成功，则启动一个协程和客户端保持通讯。。
		go process(conn)
	}
}
```

common/message/message.go

```go
package message

const (
	LoginMesType    = "LoginMes"
	LoginResMesType = "LoginResMes"
)

type Message struct {
	Type string `json:"type"` //消息类型
	Data string `json:"data"` //消息的类型
}

//定义两个消息..后面需要再增加

type LoginMes struct {
	UserId   int    `json:"userId"`   //用户id
	UserPwd  string `json:"userPwd"`  //用户密码
	UserName string `json:"userName"` //用户名
}

type LoginResMes struct {
	Code  int    `json:"code"`  // 返回状态码 500 表示该用户未注册 200表示登录成功
	Error string `json:"error"` // 返回错误信息
}
```

client/main.go  
和前面的代码一样，没有修改  
client/login.go

```go
package main

import (
	"encoding/binary"
	"encoding/json"
	"fmt"
	"go_code/chatroom/common/message"
	"net"
)

// 写一个函数，完成登录
func login(userId int, userPwd string) (err error) {

	// 下一个就要开始定协议..
	// fmt.Printf(" userId = %d userPwd=%s\n", userId, userPwd)

	// return nil

	// 1. 链接到服务器
	conn, err := net.Dial("tcp", "localhost:8889")
	if err != nil {
		fmt.Println("net.Dial err=", err)
		return
	}
	// 延时关闭
	defer conn.Close()

	// 2. 准备通过conn发送消息给服务
	var mes message.Message
	mes.Type = message.LoginMesType
	// 3. 创建一个LoginMes 结构体
	var loginMes message.LoginMes
	loginMes.UserId = userId
	loginMes.UserPwd = userPwd

	// 4. 将loginMes 序列化
	data, err := json.Marshal(loginMes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}

	// 5. 把data赋给 mes.Data字段
	mes.Data = string(data)

	// 6. 将 mes进行序列化化
	data, err = json.Marshal(mes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}

	// 7. 到这个时候 data就是我们要发送的消息
	// 7.1 先把 data的长度发送给服务器
	// 先获取到 data的长度->转成一个表示长度的byte切片
	var pkgLen uint32
	pkgLen = uint32(len(data))
	var buf [4]byte
	binary.BigEndian.PutUint32(buf[0:4], pkgLen)
	// 发送长度
	n, err := conn.Write(buf[:4])
	if n != 4 || err != nil {
		fmt.Println("conn.Write(bytes) fail", err)
		return
	}

	fmt.Printf("客户端, 发送消息的长度=%d 内容=%s", len(data), string(data))
	return
}
```

- 2.完成客户端可以发送消息本身，服务器端可以正常接收到消息,并根据客户端发送的消息  
(LoginMes), 判断用户的合法性，并返回相应的LoginResMes  
思路分析：  
(1) 让客户端发送消息本身  
(2) 服务器端接受到消息，然后反序列化成对应的消息结构体.  
(3) 服务器端根据反序列化成对应的消息，判断是否登录用户是合法, 返回LoginResMes  
(4) 客户端解析返回的LoginResMes,显示对应界面  
(5) 这里我们需要做函数的封装  
代码实现：  
client/login.go 做了修改

```go
	// 发送消息本身
	_, err = conn.Write(data)
	if err != nil {
		fmt.Println("conn.Write(data) fail", err)
		return
	}

	// 休眠20
	time.Sleep(20 * time.Second)
	fmt.Println("休眠了20..")
	// 这里还需要处理服务器端返回的消息.
	return
}
```

server/main.go 修改

```go
func process(conn net.Conn) {
	// 这里需要延时关闭conn
	defer conn.Close()

	// 循环的客户端发送的信息
	for {
		// 这里我们将读取数据包，直接封装成一个函数readPkg()，返回Message, Err
		mes, err := readPkg(conn)
		if err != nil {
			if err == io.EOF {
				fmt.Println("客户端退出，服务器端也退出...")
				return
			} else {
				fmt.Println("readPkg err=", err)
				return
			}
		}

		fmt.Println("mes=", mes)
	}
}
```

将读取包的任务封装到了一个函数中.readPkg()

```go
func readPkg(conn net.Conn) (mes message.Message, err error) {

	buf := make([]byte, 8096)
	fmt.Println("读取客户端发送的数据...")
	// conn.Read 在conn没有被关闭的情况下，才会阻塞
	// 如果客户端关闭了 conn 则，就不会阻塞
	_, err = conn.Read(buf[:4])
	if err != nil {
		// err = errors.New("read pkg header error")
		return
	}
	// 根据buf[:4] 转成一个 uint32类型
	var pkgLen uint32
	pkgLen = binary.BigEndian.Uint32(buf[0:4])
	// 根据 pkgLen 读取消息内容
	n, err := conn.Read(buf[:pkgLen])
	if n != int(pkgLen) || err != nil {
		// err = errors.New("read pkg body error")
		return
	}
	// 把pkgLen 反序列化成 -> message.Message
	// 技术就是一层窗户纸 &mes! !
	err = json.Unmarshal(buf[:pkgLen], &mes)
	if err != nil {
		fmt.Println("json.Unmarsha err=", err)
		return
	}
	return
}
```

- 能够完成登录，并提示相应信息  
server/main.go 修改

```go
func process(conn net.Conn) {
	// 这里需要延时关闭conn
	defer conn.Close()

	// 循环的客户端发送的信息
	for {
		// 这里我们将读取数据包，直接封装成一个函数readPkg()，返回Message, Err
		mes, err := readPkg(conn)
		if err != nil {
			if err == io.EOF {
				fmt.Println("客户端退出，服务器端也退出..")
				return
			} else {
				fmt.Println("readPkg err=", err)
				return
			}
		}

		err = serverProcessMes(conn, &mes)
		if err != nil {
			return
		}
	}
}
```

```go
// 编写一个ServerProcessMes 函数
// 功能：根据客户端发送消息种类不同，决定调用哪个函数来处理
func serverProcessMes(conn net.Conn, mes *message.Message) (err error) {

	switch mes.Type {
	case message.LoginMesType:
		// 处理登录登录
		err = serverProcessLogin(conn, mes)
	case message.RegisterMesType:
		// 处理注册
	default:
		fmt.Println("消息类型不存在，无法处理...")
	}
	return
}
```

```go
// 编写一个函数serverProcessLogin函数，专门处理登录请求
func serverProcessLogin(conn net.Conn, mes *message.Message) (err error) {
	// 核心代码...
	// 1. 先从mes 中取出 mes.Data ，并直接反序列化成LoginMes
	var loginMes message.LoginMes
	err = json.Unmarshal([]byte(mes.Data), &loginMes)
	if err != nil {
		fmt.Println("json.Unmarshal fail err=", err)
		return
	}

	// 1先声明一个 resMes
	var resMes message.Message
	resMes.Type = message.LoginResMesType
	// 2在声明一个 LoginResMes，并完成赋值
	var loginResMes message.LoginResMes
	// 如果用户id= 100， 密码=123456，认为合法，否则不合法

	if loginMes.UserId == 100 && loginMes.UserPwd == "123456" {
		// 合法
		loginResMes.Code = 200
	} else {
		// 不合法
		loginResMes.Code = 500 // 500 状态码，表示该用户不存在
		loginResMes.Error = "该用户不存在，请注册再使用...."
	}

	// 3将 loginResMes 序列化
	data, err := json.Marshal(loginResMes)
	if err != nil {
		fmt.Println("json.Marshal fail", err)
		return
	}
```

client/utils.go 新增

```go
package main

import (
	"encoding/binary"
	"encoding/json"
	"fmt"
	"go_code/chatroom/common/message"
	"net"
)

func readPkg(conn net.Conn) (mes message.Message, err error) {

	buf := make([]byte, 8096)
	fmt.Println("读取客户端发送的数据~~~...")
	// conn.Read 在conn没有被关闭的情况下，才会阻塞
	// 如果客户端关闭了 conn 则，就不会阻塞
	_, err = conn.Read(buf[:4])
	if err != nil {
		// err = errors.New("read pkg header error")
		return
	}
	// 根据buf[:4] 转成一个 uint32类型
	var pkgLen uint32
	pkgLen = binary.BigEndian.Uint32(buf[0:4])
	// 根据 pkgLen 读取消息内容
	n, err := conn.Read(buf[:pkgLen])
	if n != int(pkgLen) || err != nil {
		// err = errors.New("read pkg body error")
		return
	}

	// 把pkgLen 反序列化成 -> message.Message
	// 技术就是一层窗户纸 &mes! !
	err = json.Unmarshal(buf[:pkgLen], &mes)
	if err != nil {
		fmt.Println("json.Unmarsha err=", err)
		return
	}
	return
}

func writePkg(conn net.Conn, data []byte) (err error) {

	// 先发送一个长度给对方
	var pkgLen uint32
	pkgLen = uint32(len(data))
	var buf [4]byte
	binary.BigEndian.PutUint32(buf[0:4], pkgLen)
	// 发送长度
	n, err := conn.Write(buf[:4])
	if n != 4 || err != nil {
		fmt.Println("conn.Write(bytes) fail", err)
		return
	}

	// 发送data本身
	n, err = conn.Write(data)
	if n != int(pkgLen) || err != nil {
		fmt.Println("conn.Write(bytes) fail", err)
		return
	}
	return
}
```

client/login.go 增加代码

```go
	// 休眠20
	// time.Sleep(20 * time.Second)
	// fmt.Println("休眠了20..")
	// 这里还需要处理服务器端返回的消息
	mes, err = readPkg(conn) // mes 就是

	if err != nil {
		fmt.Println("readPkg(conn) err=", err)
		return
	}

	// 将mes的Data部分反序列化成 LoginResMes
	var loginResMes message.LoginResMes
	err = json.Unmarshal([]byte(mes.Data), &loginResMes)
	if loginResMes.Code == 200 {
		fmt.Println("登录成功")
	} else if loginResMes.Code == 500 {
		fmt.Println(loginResMes.Error)
	}

	return
}
```

- 程序结构的改进，前面的程序虽然完成了功能，但是没有结构，系统的可读性、扩展性和维护性都不好，因此需要对程序的结构进行改进。  
1. 先改进服务端, 先画出程序的框架图[思路]，再写代码.

![图 40](./images/ch18-012.png)

2. 步骤  
[1] . 先把分析出来的文件，创建好，然后放到相应的文件夹[包]

```text
server
├── main
│   ├── main.go
│   └── processor.go
├── model
├── process
│   ├── smsProcess.go
│   └── userProcess.go
└── utils
    └── utils.go
```


[2] 现在根据各个文件，完成的任务不同，将main.go 的代码剥离到对应的文件中即可。  
[3] 先修改了utils/utils.go

```go
package utils

import (
	"encoding/binary"
	"encoding/json"
	"fmt"
	"go_code/chatroom/common/message"
	"net"
)

// 这里将这些方法关联到结构体中
type Transfer struct {
	// 分析它应该有哪些字段
	Conn net.Conn
	Buf  [8096]byte // 这时传输时，使用缓冲
}

func (this *Transfer) ReadPkg() (mes message.Message, err error) {

	// buf := make([]byte, 8096)
	fmt.Println("读取客户端发送的数据...")
	// conn.Read 在conn没有被关闭的情况下，才会阻塞
	// 如果客户端关闭了 conn 则，就不会阻塞
	_, err = this.Conn.Read(this.Buf[:4])
	if err != nil {
		// err = errors.New("read pkg header error")
		return
	}
	// 根据buf[:4] 转成一个 uint32类型
	var pkgLen uint32
	pkgLen = binary.BigEndian.Uint32(this.Buf[0:4])
	// 根据 pkgLen 读取消息内容
	n, err := this.Conn.Read(this.Buf[:pkgLen])
	if n != int(pkgLen) || err != nil {
		// err = errors.New("read pkg body error")
		return
	}
	// 把pkgLen 反序列化成 -> message.Message
	// 技术就是一层窗户纸 &mes! !
	err = json.Unmarshal(this.Buf[:pkgLen], &mes)
	if err != nil {
		fmt.Println("json.Unmarsha err=", err)
		return
	}
	return
}

func (this *Transfer) WritePkg(data []byte) (err error) {

	// 先发送一个长度给对方
	var pkgLen uint32
	pkgLen = uint32(len(data))
	// var buf [4]byte
	binary.BigEndian.PutUint32(this.Buf[0:4], pkgLen)
	// 发送长度
	n, err := this.Conn.Write(this.Buf[:4])
	if n != 4 || err != nil {
		fmt.Println("conn.Write(bytes) fail", err)
		return
	}

	// 发送data本身
	n, err = this.Conn.Write(data)
	if n != int(pkgLen) || err != nil {
		fmt.Println("conn.Write(bytes) fail", err)
		return
	}
	return
}
```

[4] 修改了process2/userProcess.go

```go
package process2

import (
	"encoding/json"
	"fmt"
	"go_code/chatroom/common/message"
	"go_code/chatroom/server/utils"
	"net"
)

type UserProcess struct {
	// 字段
	Conn net.Conn
	//
}

// 编写一个函数serverProcessLogin函数，专门处理登录请求
func (this *UserProcess) ServerProcessLogin(mes *message.Message) (err error) {
	// 核心代码...
	// 1. 先从mes 中取出 mes.Data ，并直接反序列化成LoginMes
	var loginMes message.LoginMes
	err = json.Unmarshal([]byte(mes.Data), &loginMes)
	if err != nil {
		fmt.Println("json.Unmarshal fail err=", err)
		return
	}
	// 1先声明一个 resMes
	var resMes message.Message
	resMes.Type = message.LoginResMesType
	// 2在声明一个 LoginResMes，并完成赋值
	var loginResMes message.LoginResMes
	// 如果用户id= 100， 密码=123456，认为合法，否则不合法

	if loginMes.UserId == 100 && loginMes.UserPwd == "123456" {
		// 合法
		loginResMes.Code = 200
	} else {
		// 不合法
		loginResMes.Code = 500 // 500 状态码，表示该用户不存在
		loginResMes.Error = "该用户不存在，请注册再使用..."
	}

	// 5. 对resMes 进行序列化，准备发送
	data, err := json.Marshal(resMes)
	if err != nil {
		fmt.Println("json.Marshal fail", err)
		return
	}
	// 6. 发送data, 我们将其封装到writePkg函数
	// 因为使用分层模式(mvc), 我们先创建一个Transfer 实例，然后读取
	tf := &utils.Transfer{
		Conn: this.Conn,
	}
	err = tf.WritePkg(data)
	return
}
```

[5] 修改了main/processor.go

```go
package main

import (
	"fmt"
	"go_code/chatroom/common/message"
	"go_code/chatroom/server/process"
	"go_code/chatroom/server/utils"
	"io"
	"net"
)

// 先创建一个Processor 的结构体
type Processor struct {
	Conn net.Conn
}

// 编写一个ServerProcessMes 函数
// 功能：根据客户端发送消息种类不同，决定调用哪个函数来处理
func (this *Processor) serverProcessMes(mes *message.Message) (err error) {

	switch mes.Type {
	case message.LoginMesType:
		// 处理登录登录
		// 创建一个UserProcess实例
		up := &process2.UserProcess{
			Conn: this.Conn,
		}
		err = up.ServerProcessLogin(mes)
	case message.RegisterMesType:
		// 处理注册
	default:
		fmt.Println("消息类型不存在，无法处理...")
	}
	return
}

func (this *Processor) process2() (err error) {

	// 循环的客户端发送的信息
	for {
		// 这里我们将读取数据包，直接封装成一个函数readPkg()，返回Message, Err
		// 创建一个Transfer 实例完成读包任务
		tf := &utils.Transfer{
			Conn: this.Conn,
		}
		mes, err := tf.ReadPkg()
		if err != nil {
			if err == io.EOF {
				fmt.Println("客户端退出，服务器端也退出...")
				return err
			} else {
				fmt.Println("readPkg err=", err)
				return err
			}
		}

		err = this.serverProcessMes(&mes)
		if err != nil {
			return err
		}
	}
}
```

[6] 修改main/main.go

```go
// 处理和客户端的通讯
func process(conn net.Conn) {
	// 这里需要延时关闭conn
	defer conn.Close()

	// 这里调用总控，创建一个
	processor := &Processor{
		Conn: conn,
	}
	err := processor.process2()
	if err != nil {
		fmt.Println("客户端和服务器通讯协程错误=err", err)
		return
	}
}
```

- 修改客户端, 先画出程序的框架图[思路]，再写代码  
[1] 步骤1-画出示意图

![图 52](./images/ch18-013.png)

[2] 先把各个文件放到对应的文件夹[包]

```text
chatroom
└── client
    ├── main
    │   └── main.go
    ├── model
    ├── process
    │   ├── server.go
    │   ├── smsProcess.go
    │   └── userProcess.go
    └── utils
        └── utils.go
```


[3] 将server/utils.go 拷贝到client/utils/utils.go  
[4] 创建了server/process/userProcess.go

```go
type UserProcess struct {
	// 暂时不需要字段..
}

// 给关联一个用户登录的方法
// 写一个函数，完成登录
func (this *UserProcess) Login(userId int, userPwd string) (err error) {

	// 下一个就要开始定协议..
}
```

说明：该文件就是在原来的login.go 做了一个改进，即封装到UserProcess 结构体  
[5] 创建了server/process/server.go

```go
package process

import (
	"fmt"
	"go_code/chatroom/client/utils"
	"net"
	"os"
)

// 显示登录成功后的界面..
func ShowMenu() {

	fmt.Println("---------恭喜xxx登录成功---------")
	fmt.Println("---------1. 显示在线用户列表---------")
	fmt.Println("---------2. 发送消息---------")
	fmt.Println("---------3. 信息列表---------")
	fmt.Println("---------4. 退出系统---------")
	fmt.Println("请选择(1-4):")
	var key int
	fmt.Scanf("%d\n", &key)
	switch key {
	case 1:
		fmt.Println("显示在线用户列表-")
	case 2:
		fmt.Println("发送消息")
	case 3:
		fmt.Println("信息列表")
	case 4:
		fmt.Println("你选择退出了系统....")
		os.Exit(0)
	default:
		fmt.Println("你输入的选项不正确...")
	}

}

// 和服务器保持通讯
func serverProcessMes(conn net.Conn) {
	// 创建一个transfer实例，不停的读取服务器发送的消息
	tf := &utils.Transfer{
		Conn: conn,
	}
	for {
		fmt.Println("客户端正在等待读取服务器发送的消息")
		mes, err := tf.ReadPkg()
		if err != nil {
			fmt.Println("tf.ReadPkg err=", err)
			return
		}
		// 如果读取到消息，又是下一步处理逻辑
		fmt.Printf("mes=%v\n", mes)
	}
}
```

[6] server/main/main.go 修改

```go
	fmt.Scanf("%d\n", &key)
	switch key {
	case 1:
		fmt.Println("登陆聊天室")
		fmt.Println("请输入用户的id")
		fmt.Scanf("%d\n", &userId)
		fmt.Println("请输入用户的密码")
		fmt.Scanf("%s\n", &userPwd)
		// 完成登录
		// 1. 创建一个UserProcess的实例
		up := &process.UserProcess{}
		up.Login(userId, userPwd)
	case 2:
		fmt.Println("注册用户")
		// loop = false
	case 3:
		fmt.Println("退出系统")
		// loop = false
		os.Exit(0)
	default:
		fmt.Println("你的输入有误，请重新输入")
	}

}
```


- 在Redis 手动添加测试用户,并画图+说明注意. (后面通过程序注册用户)

<p align="center" style="margin:4px 0;"><img src="./images/ch18-014.png" alt="图 59" style="display:block;width:100%;margin:0 auto;" /></p>

手动直接在redis 增加一个用户信息：

```text
127.0.0.1:6379> hget user 100
"123456","userName":"scott"
127.0.0.1:6379> hset user 100 "{"userId":100,"userPwd":"123456","userName":"scott"}"
(integer) 0
127.0.0.1:6379> hget user 100
"{"userId":100,"userPwd":"123456","userName":"scott"}"
127.0.0.1:6379>
```

- 如输入的用户名密码在Redis 中存在则登录，否则退出系统，并给出相应的  
提示信息:  
1. 用户不存在,你也可以重新注册，再登录  
2. 你密码不正确。。  
代码实现：  
[1] 编写model/user.go

```go
//定义一个用户的结构体

type User struct {
	//确定字段信息
	//为了序列化和反序列化成功，我们必须保证
	//用户信息的json字符串的key 和 结构体的字段对应的 tag 名字一致!!!
	UserId   int    `json:"userId"`
	UserPwd  string `json:"userPwd"`
	UserName string `json:"userName"`
}
```

[2] 编写model/error.go

```go
package model

import (
	"errors"
)

// 根据业务逻辑需要，自定义一些错误.
var (
	ERROR_USER_NOTEXISTS = errors.New("用户不存在...")
	ERROR_USER_EXISTS    = errors.New("用户已经存在...")
	ERROR_USER_PWD       = errors.New("密码不正确")
)
```

[3] 编写model/userDao.go

```go
package model

import (
	"encoding/json"
	"fmt"

	"github.com/garyburd/redigo/redis"
)

// 我们在服务器启动后，就初始化一个userDao 实例，
// 把它做成全局的变量，在需要和redis 操作时，就直接使用即可
var (
	MyUserDao *UserDao
)

// 定义一个UserDao 结构体
// 完成对User 结构体的各种操作.
type UserDao struct {
	pool *redis.Pool
}

// 使用工厂模式，创建一个UserDao 实例
func NewUserDao(pool *redis.Pool) (userDao *UserDao) {
	userDao = &UserDao{
		pool: pool,
	}
	return
}

// 思考一下在UserDao 应该提供哪些方法给我们
// 1. 根据用户id 返回一个User 实例+err
func (this *UserDao) getUserById(conn redis.Conn, id int) (user *User, err error) {
	// 通过给定id 去redis 查询这个用户
	res, err := redis.String(conn.Do("HGet", "users", id))
	if err != nil {
		// 错误!
		if err == redis.ErrNil { // 表示在users 哈希中，没有找到对应id
			err = ERROR_USER_NOTEXISTS
		}
		return
	}
	user = &User{}
	// 这里我们需要把res 反序列化成User 实例
	err = json.Unmarshal([]byte(res), user)
	if err != nil {
		fmt.Println("json.Unmarshal err=", err)
		return
	}
	return
}

// 完成登录的校验Login
// 1. Login 完成对用户的验证
// 2. 如果用户的id 和pwd 都正确，则返回一个user 实例
// 3. 如果用户的id 或pwd 有错误，则返回对应的错误信息
func (this *UserDao) Login(userId int, userPwd string) (user *User, err error) {
	// 先从UserDao 的连接池中取出一根连接
	conn := this.pool.Get()
	defer conn.Close()
	user, err = this.getUserById(conn, userId)
	if err != nil {
		return
	}
	// 这时证明这个用户是获取到.
	if user.UserPwd != userPwd {
		err = ERROR_USER_PWD
		return
	}
	return
}
```

[4] main/redis.go

```go
package main

import (
	"time"

	"github.com/garyburd/redigo/redis"
)

// 定义一个全局的pool
var pool *redis.Pool

func initPool(address string, maxIdle, maxActive int, idleTimeout time.Duration) {
	pool = &redis.Pool{
		MaxIdle:     maxIdle,     // 最大空闲链接数
		MaxActive:   maxActive,   // 和数据库的最大链接数， 0 表示没有限制
		IdleTimeout: idleTimeout, // 最大空闲时间
		Dial: func() (redis.Conn, error) { // 初始化链接的代码， 链接哪个ip的redis
			return redis.Dial("tcp", address)
		},
	}
}
```

[5] main/main.go

```go
// 这里我们编写一个函数，完成对UserDao的初始化任务
func initUserDao() {
	// 这里的pool 本身就是一个全局的变量
	// 这里需要注意一个初始化顺序问题
	// initPool, 在 initUserDao
	model.MyUserDao = model.NewUserDao(pool)
}

func main() {
	// 当服务器启动时，我们就去初始化我们的redis的连接池
	initPool("localhost:6379", 16, 0, 300*time.Second)
	initUserDao()
	// 提示信息
	fmt.Println("服务器[新的结构]在8889端口监听....")
	listen, err := net.Listen("tcp", "0.0.0.0:8889")
	// ...
}
```

[6] 在process/userProcess.go 使用到redis 验证的功能

```go
//我们需要到redis数据库去完成验证.
// 1.使用model.MyUserDao 到redis去验证
user, err := model.MyUserDao.Login(loginMes.UserId, loginMes.UserPwd)

if err != nil {

	if err == model.ERROR_USER_NOTEXISTS {
		loginResMes.Code = 500
		loginResMes.Error = err.Error()
	} else if err == model.ERROR_USER_PWD {
		loginResMes.Code = 403
		loginResMes.Error = err.Error()
	} else {
		loginResMes.Code = 505
		loginResMes.Error = "服务器内部错误..."
	}

} else {
	loginResMes.Code = 200
	fmt.Println(user, "登陆成功")
}
```

### 18.5.7 实现功能-完成注册用户

1. 完成注册功能，将用户信息录入到Redis 中  
2. 思路分析，并完成代码  
3. 思路分析的示意图  
- 实现功能-完成注册用户  
[1] common/message/user.go

```go
package message

//定义一个用户的结构体

type User struct {
	//确定字段信息
	//为了序列化和反序列化成功，我们必须保证
	//用户信息的json字符串的key 和 结构体的字段对应的 tag 名字一致!!!
	UserId   int    `json:"userId"`
	UserPwd  string `json:"userPwd"`
	UserName string `json:"userName"`
}
```

[2] common/message/message.go

```go
type RegisterMes struct {
	User User `json:"user"` //类型就是User结构体.
}

type RegisterResMes struct {
	Code  int    `json:"code"`  // 返回状态码 400 表示该用户已经占有 200表
	Error string `json:"error"` // 返回错误信息
}
```

[3] client/process/userProcess.go

```go
func (this *UserProcess) Register(userId int, userPwd string, userName string) (err error) {
	// 1. 链接到服务器
	conn, err := net.Dial("tcp", "localhost:8889")
	if err != nil {
		fmt.Println("net.Dial err=", err)
		return
	}
	// 延时关闭
	defer conn.Close()

	// 2. 准备通过conn 发送消息给服务
	var mes message.Message
	mes.Type = message.RegisterMesType

	// 3. 创建一个RegisterMes 结构体
	var registerMes message.RegisterMes
	registerMes.User.UserId = userId
	registerMes.User.UserPwd = userPwd
	registerMes.User.UserName = userName

	// 4.将registerMes 序列化
	data, err := json.Marshal(registerMes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}

	// 5. 把data 赋给mes.Data 字段
	mes.Data = string(data)

	// 6. 将mes 进行序列化
	data, err = json.Marshal(mes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}

	// 创建一个Transfer 实例
	tf := &utils.Transfer{
		Conn: conn,
	}

	// 发送data 给服务器端
	err = tf.WritePkg(data)
	if err != nil {
		fmt.Println("注册发送信息错误err=", err)
	}

	mes, err = tf.ReadPkg() // mes 就是RegisterResMes
	if err != nil {
		fmt.Println("readPkg(conn) err=", err)
		return
	}

	// 将mes 的Data 部分反序列化成RegisterResMes
	var registerResMes message.RegisterResMes
	err = json.Unmarshal([]byte(mes.Data), &registerResMes)
	if registerResMes.Code == 200 {
		fmt.Println("注册成功, 你重新登录一把")
		os.Exit(0)
	} else {
		fmt.Println(registerResMes.Error)
		os.Exit(0)
	}
	return
}
```

[4] 在client/main/main.go 增加了代码

```go
	fmt.Println("请输入用户名(nickname):")
	fmt.Scanf("%s\n", &userName)
	// 2. 调用UserProcess，完成注册的请求
	up := &UserProcess{}
	up.Register(userId, userPwd, userName)
case 3:
	fmt.Println("退出系统")
```

[5] 在server/model/userDao.go 增加方法

```go
func (this *UserDao) Register(user *message.User) (err error) {
	// 先从UserDao 的连接池中取出一根连接
	conn := this.pool.Get()
	defer conn.Close()

	_, err = this.getUserById(conn, user.UserId)
	if err == nil {
		err = ERROR_USER_EXISTS
		return
	}

	// 这时，说明id在redis还没有，则可以完成注册
	data, err := json.Marshal(user) // 序列化
	if err != nil {
		return
	}

	// 入库
	_, err = conn.Do("HSet", "users", user.UserId, string(data))
	if err != nil {
		fmt.Println("保存注册用户错误 err=", err)
		return
	}
	return
}
```

[6] 在server/process/userProcess.go 增加了方法，处理注册

```go
func (this *UserProcess) ServerProcessRegister(mes *message.Message) (err error) {
	// 1.先从mes 中取出mes.Data ，并直接反序列化成RegisterMes
	var registerMes message.RegisterMes
	err = json.Unmarshal([]byte(mes.Data), &registerMes)
	if err != nil {
		fmt.Println("json.Unmarshal fail err=", err)
		return
	}

	// 1 先声明一个resMes
	var resMes message.Message
	resMes.Type = message.RegisterResMesType
	var registerResMes message.RegisterResMes

	// 我们需要到redis 数据库去完成注册.
	// 1.使用model.MyUserDao 到redis 去验证
	err = model.MyUserDao.Register(&registerMes.User)
	if err != nil {
		if err == model.ERROR_USER_EXISTS {
			registerResMes.Code = 505
			registerResMes.Error = model.ERROR_USER_EXISTS.Error()
		} else {
			registerResMes.Code = 506
			registerResMes.Error = "注册发生未知错误..."
		}
	} else {
		registerResMes.Code = 200
	}

	data, err := json.Marshal(registerResMes)
	if err != nil {
		fmt.Println("json.Marshal fail", err)
		return
	}

	// 4. 将data 赋值给resMes
	resMes.Data = string(data)

	// 5. 对resMes 进行序列化，准备发送
	data, err = json.Marshal(resMes)
	if err != nil {
		fmt.Println("json.Marshal fail", err)
		return
	}

	// 6. 发送data, 我们将其封装到writePkg 函数
	// 因为使用分层模式(mvc), 我们先创建一个Transfer 实例，然后读取
	tf := &utils.Transfer{
		Conn: this.Conn,
	}
	err = tf.WritePkg(data)
	return
}
```

[7] server/main/processor.go 调用了

```go
//功能：根据客户端发送消息种类不同，决定调用哪个函数来处理
func (this *Processor) serverProcessMes(mes *message.Message) (err error) {
	switch mes.Type {
	case message.LoginMesType:
		//处理登录登录
		//创建一个UserProcess实例
		up := &process2.UserProcess{
			Conn : this.Conn,
		}
		err = up.ServerProcessLogin(mes)

	case message.RegisterMesType:
		//处理注册
		up := &process2.UserProcess{
			Conn : this.Conn,
		}
		err = up.ServerProcessRegister(mes) // type : data

	default :
		fmt.Println("消息类型不存在，无法处理...")
	}
	return
}

```

### 18.5.8 实现功能-完成登录时能返回当前在线用户

- 用户登录后，可以得到当前在线用户列表思路分析、示意图、代码实现  
思路分析：

![图 71](./images/ch18-015.png)

代码实现：  
[1] 编写了server/process/userMgr.go

```go
package process2

import (
	"fmt"
)

//因为UserMgr 实例在服务器端有且只有一个
//因为在很多的地方，都会使用到，因此，我们
//将其定义为全局变量
var (
	userMgr *UserMgr
)

type UserMgr struct {
	onlineUsers map[int]*UserProcess
}

//完成对UserMgr初始化工作
func init() {
	userMgr = &UserMgr{
		onlineUsers : make(map[int]*UserProcess, 1024),
	}
}

//完成对onlineUsers添加
func (this *UserMgr) AddOnlineUser(up *UserProcess) {
	this.onlineUsers[up.UserId] = up
}

//删除
func (this *UserMgr) DelOnlineUser(userId int) {
	delete(this.onlineUsers, userId)
```

```go
}

//返回当前所有在线的用户
func (this *UserMgr) GetAllOnlineUser() map[int]*UserProcess {
	return this.onlineUsers
}

//根据id返回对应的值
func (this *UserMgr) GetOnlineUserById(userId int) (up *UserProcess, err error) {

	//如何从map取出一个值，带检测方式
	up, ok := this.onlineUsers[userId]
	if !ok { //说明，你要查找的这个用户，当前不在线。
		err = fmt.Errorf("用户%d 不存在", userId)
		return
	}
	return
}
```

[2] server/process/userProcess.go

```go
} else {
	loginResMes.Code = 200
	//这里，因为用户登录成功，我们就把该登录成功的用放入到userMgr中
	//将登录成功的用户的userId 赋给 this
	this.UserId = loginMes.UserId
	userMgr.AddOnlineUser(this)
	//将当前在线用户的id 放入到loginResMes.UsersId
	//遍历 userMgr.onlineUsers
	for id, _ := range userMgr.onlineUsers {
		loginResMes.UsersId = append(loginResMes.UsersId, id)
	}
	fmt.Println(user, "登录成功")
}
```

[3] common/message/message.go

```go
type LoginResMes struct {
	Code    int    `json:"code"` // 返回状态码 500 表示该用户未注册 200表示登录成功
	UsersId []int  // 增加字段，保存用户id的切片
	Error   string `json:"error"` // 返回错误信息
}
```

[4] client/process/userProcess.go

```go
if loginResMes.Code == 200 {
	// fmt.Println("登录成功")
	// 可以显示当前在线用户列表,遍历loginResMes.UsersId
	fmt.Println("当前在线用户列表如下:")
	for _, v := range loginResMes.UsersId {
		// 如果我们要求不显示自己在线,下面我们增加一个代码
		if v == userId {
			continue
		}
		fmt.Println("用户id:\t", v)
	}
	fmt.Print("\n\n")
}
```

- 当一个新的用户上线后，其它已经登录的用户也能获取最新在线用户列表,思路分析、示意图、代码实现  
[1] server/process/userProcess.go

```go
// 这里我们编写通知所有在线的用户的方法
// userId 要通知其它的在线用户，我上线
func (this *UserProcess) NotifyOthersOnlineUser(userId int) {
	// 遍历 onlineUsers，然后一个一个地发送 NotifyUserStatusMes
	for id, up := range userMgr.onlineUsers {
		// 过滤到自己
		if id == userId {
			continue
		}
		// 开始通知【单独的写一个方法】
		up.NotifyMeOnline(userId)
	}
}

func (this *UserProcess) NotifyMeOnline(userId int) {
	// 组装我们的NotifyUserStatusMes
	var mes message.Message
	mes.Type = message.NotifyUserStatusMesType

	var notifyUserStatusMes message.NotifyUserStatusMes
	notifyUserStatusMes.UserId = userId
	notifyUserStatusMes.Status = message.UserOnline

	// 将notifyUserStatusMes序列化
	data, err := json.Marshal(notifyUserStatusMes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}
	// 将序列化后的notifyUserStatusMes赋值给 mes.Data
	mes.Data = string(data)

	// 对mes再次序列化，准备发送.
	data, err = json.Marshal(mes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}

	// 发送,创建我们Transfer实例，发送
	tf := &utils.Transfer{
		Conn: this.Conn,
	}

	err = tf.WritePkg(data)
	if err != nil {
		fmt.Println("NotifyMeOnline err=", err)
		return
	}
}
```

[2] sever/proces/userProcess.go [的Login]

```go
} else {
	loginResMes.Code = 200
	//这里，因为用户登录成功，我们就把该登录成功的用放入到userMgr中
	//将登录成功的用户的userId 赋给 this
	this.UserId = loginMes.UserId
	userMgr.AddOnlineUser(this)
	//通知其它的在线用户，我上线了
	this.NotifyOthersOnlineUser(loginMes.UserId)
	//将当前在线用户的id 放入到loginResMes.UsersId
	//遍历 userMgr.onlineUsers
```

[3] common/mesage/message.go

```go
//为了配合服务器端推送用户状态变化的消息
type NotifyUserStatusMes struct {
	UserId int `json:"userId"` //用户id
	Status int `json:"status"` //用户的状态
}
```

[4] client/process/userMgr.go

```go
package process

import (
	"fmt"
	"go_code/chatroom/common/message"
)

// 客户端需要维护的map
var onlineUsers map[int]*message.User = make(map[int]*message.User, 10)

// 在客户端显示当前在线的用户
func outputOnlineUser() {
	// 遍历一把 onlineUsers
	fmt.Println("当前在线用户列表:")
	for id, _ := range onlineUsers {
		// 如果不显示自己.
		fmt.Println("用户id:\t", id)
	}
}

// 编写一个方法，处理返回的NotifyUserStatusMes
func updateUserStatus(notifyUserStatusMes *message.NotifyUserStatusMes) {
	// 适当优化
	user, ok := onlineUsers[notifyUserStatusMes.UserId]
	if !ok { // 原来没有
		user = &message.User{
			UserId: notifyUserStatusMes.UserId,
		}
	}
	user.UserStatus = notifyUserStatusMes.Status
	onlineUsers[notifyUserStatusMes.UserId] = user

	outputOnlineUser()
}
```

[5] client/process/server.go

```go
for {
	fmt.Println("客户端正在等待读取服务器发送的消息")
	mes, err := tf.ReadPkg()
	if err != nil {
		fmt.Println("tf.ReadPkg err=", err)
		return
	}
	// 如果读取到消息，又是下一步处理逻辑
	switch mes.Type {
	case message.NotifyUserStatusMesType: // 有人上线了
		// 1. 取出.NotifyUserStatusMes
		var notifyUserStatusMes message.NotifyUserStatusMes
		json.Unmarshal([]byte(mes.Data), &notifyUserStatusMes)
		// 2. 把这个用户的信息，状态保存到客户map[int]User中
		updateUserStatus(&notifyUserStatusMes)
		// 处理
	default:
		fmt.Println("服务器端返回了未知的消息类型")
	}
	// fmt.Printf("mes=%v\n", mes)
}
```

[6] client/process/server.go

```go
func ShowMenu() {
	fmt.Println("-------恭喜xxx登录成功---------")
	fmt.Println("-------1. 显示在线用户列表-------")
	fmt.Println("-------2. 发送消息------------")
	fmt.Println("-------3. 信息列表------------")
	fmt.Println("-------4. 退出系统------------")
	fmt.Println("请选择(1-4):")
	var key int
	fmt.Scanf("%d\n", &key)
	switch key {
	case 1:
		// fmt.Println("显示在线用户列表-")
		outputOnlineUser()
	case 2:
		fmt.Println("发送消息")
	case 3:
		fmt.Println("信息列表")
	case 4:
		fmt.Println("你选择退出了系统....")
		os.Exit(0)
	default:
		fmt.Println("你输入的选项不正确...")
	}
}
```

登录成功后初始化客户端 onlineUsers：

```go
// fmt.Println("登录成功")
// 可以显示当前在线用户列表,遍历loginResMes.UsersId
fmt.Println("当前在线用户列表如下:")
for _, v := range loginResMes.UsersId {
	// 如果我们要求不显示自己在线,下面我们增加一个代码
	if v == userId {
		continue
	}
	fmt.Println("用户id:\t", v)
	// 完成 客户端的 onlineUsers 完成初始化
	user := &message.User{
		UserId:     v,
		UserStatus: message.UserOnline,
	}
	onlineUsers[v] = user
}
fmt.Print("\n\n")
```

### 18.5.9 实现功能-完成登录用可以群聊

- 步骤1：步骤1:当一个用户上线后，可以将群聊消息发给服务器，服务器可以接收到  
思路分析:

<p align="center" style="margin:4px 0;"><img src="./images/ch18-016.png" alt="图 87" style="display:block;width:100%;margin:0 auto;" /></p>

代码实现：  
[1] common/message/messag.go

```go
//增加一个SmsMes //发送的消息
type SmsMes struct {
	Content string `json:"content"` //内容
	User           //匿名结构体，继承
}
```

[2] client/model/curUser.go

```go
package model

import (
	"go_code/chatroom/common/message"
	"net"
)

// 因为在客户端，我们很多地方会使用到curUser,我们将其作为一个全局
type CurUser struct {
	Conn net.Conn
	message.User
}
```

[3] client/process/smsProcess.go 增加了发送群聊消息

```go
type SmsProcess struct {
}

// 发送群聊的消息
func (this *SmsProcess) SendGroupMes(content string) (err error) {
	// 1 创建一个mes
	var mes message.Message
	mes.Type = message.SmsMesType

	// 2 创建一个SmsMes 实例
	var smsMes message.SmsMes
	smsMes.Content = content           // 内容.
	smsMes.UserId = CurUser.UserId     //
	smsMes.UserStatus = CurUser.UserStatus //

	// 3.序列化 smsMes
	data, err := json.Marshal(smsMes)
	if err != nil {
		fmt.Println("SendGroupMes json.Marshal fail =", err.Error())
		return
	}

	mes.Data = string(data)

	// 4. 对mes再次序列化
	data, err = json.Marshal(mes)
	if err != nil {
		fmt.Println("SendGroupMes json.Marshal fail =", err.Error())
		return
	}

	// 5. 将mes发送给服务器。。
	tf := &utils.Transfer{
		Conn: CurUser.Conn,
	}
	// 6.发送
	err = tf.WritePkg(data)
	if err != nil {
		fmt.Println("SendGroupMes err=", err.Error())
		return
	}

	return
}
```

登录成功后初始化 CurUser：

```go
if loginResMes.Code == 200 {
	// 初始化CurUser
	CurUser.Conn = conn
	CurUser.UserId = userId
	CurUser.UserStatus = message.UserOnline

	// fmt.Println("登录成功")
	// 可以显示当前在线用户列表 遍历loginResMes.UsersId
	// ...
}
```

[4] 测试

```text
等待客户端来链接服务器....
读取客户端发送的数据...
mes = &LoginMes {"userId":100,"userPwd":"123456","userName":"3"}
&{100 123456 tom} 登录成功
读取客户端发送的数据...
mes = &SmsMes {"content":"hello,body!","userId":100,"userPwd":"","userName":"","userStatus":0}
消息类型不存在，无法处理...
读取客户端发送的数据...
```

- 步骤2:服务器可以将接收到的消息，群发给所有在线用户(发送者除外)  
思路分析：

![图 94](./images/ch18-017.png)

代码实现：  
[1] server/process/smsProcess.go

```go
package process2

import (
	"encoding/json"
	"fmt"
	"net"

	"go_code/chatroom/common/message"
	"go_code/chatroom/server/utils"
)

type SmsProcess struct {
	// ...[暂时不需字段]
}

// 写方法转发消息
func (this *SmsProcess) SendGroupMes(mes *message.Message) {
	// 遍历服务器端的onlineUsers map[int]*UserProcess，
	// 将消息转发取出.
	// 取出mes的内容 SmsMes
	var smsMes message.SmsMes
	err := json.Unmarshal([]byte(mes.Data), &smsMes)
	if err != nil {
		fmt.Println("json.Unmarshal err=", err)
		return
	}

	data, err := json.Marshal(mes)
	if err != nil {
		fmt.Println("json.Marshal err=", err)
		return
	}

	for id, up := range userMgr.onlineUsers {
		// 这里，还需要过滤到自己,即不要再发给自己
		if id == smsMes.UserId {
			continue
		}
		this.SendMesToEachOnlineUser(data, up.Conn)
	}
}

func (this *SmsProcess) SendMesToEachOnlineUser(data []byte, conn net.Conn) {
	// 创建一个Transfer 实例，发送data
	tf := &utils.Transfer{
		Conn: conn, //
	}

	err := tf.WritePkg(data)
	if err != nil {
		fmt.Println("转发消息失败 err=", err)
	}
}
```

[2] server/main/processor.go

```go
case message.RegisterMesType:
	// 处理注册
	up := &process2.UserProcess{
		Conn: this.Conn,
	}
	err = up.ServerProcessRegister(mes) // type : data
case message.SmsMesType:
	// 创建一个SmsProcess实例完成转发群聊消息.
	smsProcess := &process2.SmsProcess{}
	smsProcess.SendGroupMes(mes)
default:
	fmt.Println("消息类型不存在，无法处理...")
}
```

[3] client/process/smsMgr.go

```go
package process

import (
	"encoding/json"
	"fmt"
	"go_code/chatroom/common/message"
)

func outputGroupMes(mes *message.Message) { //这个地方mes一定SmsMes
	//显示即可
	//1. 反序列化mes.Data
	var smsMes message.SmsMes
	err := json.Unmarshal([]byte(mes.Data), &smsMes)
	if err != nil {
		fmt.Println("json.Unmarshal err=", err.Error())
		return
	}

	//显示信息
	info := fmt.Sprintf("用户id:\t%d 对大家说:\t%s",
		smsMes.UserId, smsMes.Content)
	fmt.Println(info)
	fmt.Println()
}
```

[4] client/process/server.go

```go
		// 2. 把这个用户的信息，状态保存到客户map[int]User中
		updateUserStatus(&notifyUserStatusMes)
		// 处理
	case message.SmsMesType: // 有人群发消息
		outputGroupMes(&mes)
	default:
		fmt.Println("服务器端返回了未知的消息类型")
	}
	// fmt.Printf("mes=%v\n", mes)
}
```

### 18.5.10 聊天的项目的扩展功能要求

1. 实现私聊.[点对点聊天]  
2. 如果一个登录用户离线，就把这个人从在线列表去掉【】  
3. 实现离线留言，在群聊时，如果某个用户没有在线，当登录后，可以接受离线的消息  
4. 发送一个文件.
