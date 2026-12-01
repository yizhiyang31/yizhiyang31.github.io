---
title: 第 18 章 TCP 编程
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 18 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 18.1 看两个实际应用

•QQ,迅雷,百度网盘客户端.新浪网站,京东商城,淘宝..

![图 1](./images/ch18-001.jpg)

## 18.2 网络编程基本介绍

Golang 的主要设计目标之一就是面向大规模后端服务程序，网络通信这块是服务端程序必不可少  
也是至关重要的一部分。  
•网络编程有两种:  
1) TCP socket 编程，是网络编程的主流。之所以叫Tcp socket 编程，是因为底层是基于Tcp/ip 协  
议的. 比如: QQ 聊天[示意图]  
2) b/s 结构的http 编程，我们使用浏览器去访问服务器时，使用的就是http 协议，而http 底层依  
旧是用tcp socket 实现的。[示意图] 比如: 京东商城【这属于go web 开发范畴】

### 18.2.1 网线,网卡,无线网卡

计算机间要相互通讯,必须要求网线,网卡,或者是无线网卡.

![图 2](./images/ch18-002.jpg)

### 18.2.2 协议(tcp/ip)

TCP/IP（Transmission Control Protocol/Internet Protocol)的简写,中文译名为传输控制协议/因特网互  
联协议，又叫网络通讯协议，这个协议是Internet 最基本的协议、Internet 国际互联网络的基础，简单  
地说，就是由网络层的IP 协议和传输层的TCP 协议组成的。

![图 3](./images/ch18-003.jpg)

### 18.2.3 OSI 与Tcp/ip 参考模型(推荐tcp/ip 协议3 卷)

![图 4](./images/ch18-004.jpg)

![图 5](./images/ch18-005.jpg)

### 18.2.4 ip 地址

概述：每个internet 上的主机和路由器都有一个ip 地址，它包括网络号和主机号，ip 地址有ipv4(32  
位)或者ipv6(128 位). 可以通过ipconfig 来查看

![图 6](./images/ch18-006.jpg)

### 18.2.5 端口(port)-介绍

我们这里所指的端口不是指物理意义上的端口，而是特指TCP/IP 协议中的端口，是  
逻辑意义上的端口。  
如果把IP 地址比作一间房子，端口就是出入这间房子的门。真正的房子只有几个  
门，但是一个IP 地址的端口可以有65536（即：256×256）个之多！端口是通过端  
口号来标记的，端口号只有整数，范围是从0 到65535（256×256-1）

![图 7](./images/ch18-007.jpg)

### 18.2.6 端口(port)-分类

•0 号是保留端口.  
•1-1024 是固定端口(程序员不要使用)  
又叫有名端口,即被某些程序固定使用,一般程序员不使用.  
22: SSH 远程登录协议23: telnet 使用21: ftp 使用  
25: smtp 服务使用80: iis 使用7: echo 服务  
•1025-65535 是动态端口  
这些端口，程序员可以使用.

### 18.2.7 端口(port)-使用注意

1) 在计算机(尤其是做服务器)要尽可能的少开端口  
2) 一个端口只能被一个程序监听  
3) 如果使用netstat –an 可以查看本机有哪些端口在监听  
4) 可以使用netstat –anb 来查看监听端口的pid,在结合任务管理器关闭不安全的端口

## 18.3 tcp socket 编程的客户端和服务器端

为了授课方法，我们将tcp socket 编程，简称socket 编程.下图为Golang socket 编程中客户端和服  
务器的网络分布

![图 8](./images/ch18-008.jpg)

## 18.4 tcp socket 编程的快速入门

### 18.4.1 服务端的处理流程

1) 监听端口8888  
2) 接收客户端的tcp 链接，建立客户端和服务器端的链接.  
3) 创建goroutine，处理该链接的请求(通常客户端会通过链接发送请求包)

### 18.4.2 客户端的处理流程

1) 建立与服务端的链接  
2) 发送请求数据[终端]，接收服务器端返回的结果数据  
3) 关闭链接

### 18.4.3 简单的程序示意图

![图 9](./images/ch18-009.jpg)

### 18.4.4 代码的实现

•程序框架图示意图  
•服务器端功能:  
编写一个服务器端程序，在8888 端口监听  
可以和多个客户端创建链接  
链接成功后，客户端可以发送数据，服务器端接受数据，并显示在终端上.  
先使用telnet 来测试，然后编写客户端程序来测试  
•服务端的代码:

```go
package main
import (
"fmt"
```

"net" //做网络socket 开发时,net 包含有我们需要所有的方法和函数  
_"io"

```go
)
func process(conn net.Conn) {
//这里我们循环的接收客户端发送的数据
defer conn.Close() //关闭conn
for {
//创建一个新的切片
buf := make([]byte, 1024)
//conn.Read(buf)
//1. 等待客户端通过conn 发送信息
//2. 如果客户端没有wrtie[发送]，那么协程就阻塞在这里
fmt.Printf("服务器在等待客户端%s 发送信息\n", conn.RemoteAddr().String())
n , err := conn.Read(buf) //从conn 读取
if err != nil {
fmt.Printf("客户端退出err=%v", err)
return //!!!
}
//3. 显示客户端发送的内容到服务器的终端
fmt.Print(string(buf[:n]))
}
}
func main() {
fmt.Println("服务器开始监听....")
//net.Listen("tcp", "0.0.0.0:8888")
//1. tcp 表示使用网络协议是tcp
//2. 0.0.0.0:8888 表示在本地监听8888 端口
listen, err := net.Listen("tcp", "0.0.0.0:8888")
if err != nil {
fmt.Println("listen err=", err)
return
}
defer listen.Close() //延时关闭listen
//循环等待客户端来链接我
for {
//等待客户端链接
fmt.Println("等待客户端来链接....")
conn, err := listen.Accept()
if err != nil {
fmt.Println("Accept() err=", err)
} else {
fmt.Printf("Accept() suc con=%v 客户端ip=%v\n", conn, conn.RemoteAddr().String())
}
//这里准备其一个协程，为客户端服务
go process(conn)
}
//fmt.Printf("listen suc=%v\n", listen)
}
```

•客户端功能:  
1.编写一个客户端端程序，能链接到服务器端的8888 端口  
2.客户端可以发送单行数据，然后就退出  
3.能通过终端输入数据(输入一行发送一行), 并发送给服务器端[]  
4.在终端输入exit,表示退出程序.  
5.代码:

```go
package main
import (
"fmt"
"net"
"bufio"
"os"
)
func main() {
conn, err := net.Dial("tcp", "192.168.20.253:8888")
if err != nil {
fmt.Println("client dial err=", err)
return
}
//功能一：客户端可以发送单行数据，然后就退出
reader := bufio.NewReader(os.Stdin) //os.Stdin 代表标准输入[终端]
//从终端读取一行用户输入，并准备发送给服务器
line, err := reader.ReadString('\n')
if err != nil {
fmt.Println("readString err=", err)
}
//再将line 发送给服务器
n, err := conn.Write([]byte(line))
if err != nil {
fmt.Println("conn.Write err=", err)
}
fmt.Printf("客户端发送了%d 字节的数据，并退出", n)
}
```

![图 10](./images/ch18-010.jpg)

对client.go 做了改进：

![图 11](./images/ch18-011.jpg)

## 18.5 经典项目-海量用户即时通讯系统

### 18.5.1 项目开发流程

需求分析--> 设计阶段---> 编码实现--> 测试阶段-->实施

### 18.5.2 需求分析

1) 用户注册  
2) 用户登录  
3) 显示在线用户列表  
4) 群聊(广播)  
5) 点对点聊天  
6) 离线留言

### 18.5.3 界面设计

![图 12](./images/ch18-012.jpg)

### 18.5.4 项目开发前技术准备

项目要保存用户信息和消息数据，因此我们需要学习数据库(Redis 或者Mysql) , 这里我们选择  
Redis ，所以先给同学们讲解如何在Golang 中使用Redis.

![图 13](./images/ch18-013.jpg)

### 18.5.5 实现功能-显示客户端登录菜单

功能：能够正确的显示客户端的菜单。  
界面：

![图 14](./images/ch18-012.jpg)

![图 15](./images/ch18-015.jpg)

思路分析：这个非常简单，直接写.  
代码实现：  
client/main.go

![图 16](./images/ch18-016.jpg)

![图 17](./images/ch18-017.jpg)

![图 18](./images/ch18-018.jpg)

client/login.go

![图 19](./images/ch18-019.jpg)

### 18.5.6 实现功能-完成用户登录

•要求：先完成指定用户的验证，用户id=100, 密码pwd=123456 可以登录，其它用户不能登录  
•这里需要先说明一个Message 的组成(示意图)，并发送一个Message 的流程

![图 20](./images/ch18-020.jpg)

•1.完成客户端可以发送消息长度，服务器端可以正常收到该长度值  
分析思路  
(1) 先确定消息Message 的格式和结构  
(2) 然后根据上图的分析完成代码  
(3) 示意图

![图 21](./images/ch18-021.jpg)

代码实现：  
server/main.go

![图 22](./images/ch18-022.jpg)

![图 23](./images/ch18-023.jpg)

common/message/message.go

![图 24](./images/ch18-024.jpg)

client/main.go  
和前面的代码一样，没有修改  
client/login.go

![图 25](./images/ch18-025.jpg)

![图 26](./images/ch18-026.jpg)

![图 27](./images/ch18-027.jpg)

•2.完成客户端可以发送消息本身，服务器端可以正常接收到消息,并根据客户端发送的消息  
(LoginMes), 判断用户的合法性，并返回相应的LoginResMes  
思路分析：  
(1) 让客户端发送消息本身  
(2) 服务器端接受到消息，然后反序列化成对应的消息结构体.  
(3) 服务器端根据反序列化成对应的消息，判断是否登录用户是合法, 返回LoginResMes  
(4) 客户端解析返回的LoginResMes,显示对应界面  
(5) 这里我们需要做函数的封装  
代码实现：  
client/login.go 做了修改

![图 28](./images/ch18-028.jpg)

server/main.go 修改

![图 29](./images/ch18-029.jpg)

将读取包的任务封装到了一个函数中.readPkg()

![图 30](./images/ch18-030.jpg)

![图 31](./images/ch18-031.jpg)

•能够完成登录，并提示相应信息  
server/main.go 修改

![图 32](./images/ch18-032.jpg)

![图 33](./images/ch18-033.jpg)

![图 34](./images/ch18-034.jpg)

![图 35](./images/ch18-035.jpg)

client/utils.go 新增

![图 36](./images/ch18-036.jpg)

![图 37](./images/ch18-037.jpg)

![图 38](./images/ch18-038.jpg)

client/login.go 增加代码

![图 39](./images/ch18-039.jpg)

•程序结构的改进，前面的程序虽然完成了功能，但是没有结构，系统的可读性、扩展性和维护性  
都不好，因此需要对程序的结构进行改进。  
1) 先改进服务端, 先画出程序的框架图[思路]，再写代码.

![图 40](./images/ch18-040.jpg)

2) 步骤  
[1] . 先把分析出来的文件，创建好，然后放到相应的文件夹[包]

![图 41](./images/ch18-041.jpg)

[2] 现在根据各个文件，完成的任务不同，将main.go 的代码剥离到对应的文件中即可。  
[3] 先修改了utils/utils.go

![图 42](./images/ch18-042.jpg)

![图 43](./images/ch18-043.jpg)

![图 44](./images/ch18-044.jpg)

[4] 修改了process2/userProcess.go

![图 45](./images/ch18-045.jpg)

![图 46](./images/ch18-046.jpg)

![图 47](./images/ch18-047.jpg)

[5] 修改了main/processor.go

![图 48](./images/ch18-048.jpg)

![图 49](./images/ch18-049.jpg)

![图 50](./images/ch18-050.jpg)

[6] 修改main/main.go

![图 51](./images/ch18-051.jpg)

•修改客户端, 先画出程序的框架图[思路]，再写代码  
[1] 步骤1-画出示意图

![图 52](./images/ch18-052.jpg)

[2] 先把各个文件放到对应的文件夹[包]

![图 53](./images/ch18-053.jpg)

[3] 将server/utils.go 拷贝到client/utils/utils.go  
[4] 创建了server/process/userProcess.go

![图 54](./images/ch18-054.jpg)

说明：该文件就是在原来的login.go 做了一个改进，即封装到UserProcess 结构体  
[5] 创建了server/process/server.go

![图 55](./images/ch18-055.jpg)

![图 56](./images/ch18-056.jpg)

![图 57](./images/ch18-057.jpg)

[6] server/main/main.go 修改

![图 58](./images/ch18-058.jpg)

•在Redis 手动添加测试用户,并画图+说明注意. (后面通过程序注册用户)

![图 59](./images/ch18-059.jpg)

手动直接在redis 增加一个用户信息：

![图 60](./images/ch18-060.jpg)

•如输入的用户名密码在Redis 中存在则登录，否则退出系统，并给出相应的  
提示信息:  
1. 用户不存在,你也可以重新注册，再登录  
2. 你密码不正确。。  
代码实现：  
[1] 编写model/user.go

![图 61](./images/ch18-061.jpg)

[2] 编写model/error.go

![图 62](./images/ch18-062.jpg)

[3] 编写model/userDao.go

```go
package model
import (
"fmt"
"github.com/garyburd/redigo/redis"
"encoding/json"
)
//我们在服务器启动后，就初始化一个userDao 实例，
//把它做成全局的变量，在需要和redis 操作时，就直接使用即可
var (
```

MyUserDao *UserDao

```go
)
//定义一个UserDao 结构体体
//完成对User 结构体的各种操作.
type UserDao struct {
```

pool*redis.Pool

```go
}
//使用工厂模式，创建一个UserDao 实例
func NewUserDao(pool *redis.Pool) (userDao *UserDao) {
userDao = &UserDao{
```

pool: pool,

```go
}
return
}
//思考一下在UserDao 应该提供哪些方法给我们
//1. 根据用户id 返回一个User 实例+err
func (this *UserDao) getUserById(conn redis.Conn, id int) (user *User, err error) {
//通过给定id 去redis 查询这个用户
res, err := redis.String(conn.Do("HGet", "users", id))
if err != nil {
//错误!
if err == redis.ErrNil { //表示在users 哈希中，没有找到对应id
err = ERROR_USER_NOTEXISTS
}
return
}
user = &User{}
//这里我们需要把res 反序列化成User 实例
err = json.Unmarshal([]byte(res), user)
if err != nil {
fmt.Println("json.Unmarshal err=", err)
return
}
return
}
//完成登录的校验Login
//1. Login 完成对用户的验证
//2. 如果用户的id 和pwd 都正确，则返回一个user 实例
//3. 如果用户的id 或pwd 有错误，则返回对应的错误信息
func (this *UserDao) Login(userId int, userPwd string) (user *User, err error) {
//先从UserDao 的连接池中取出一根连接
conn := this.pool.Get()
defer conn.Close()
user, err = this.getUserById(conn, userId)
if err != nil {
return
}
//这时证明这个用户是获取到.
if user.UserPwd != userPwd {
err = ERROR_USER_PWD
return
}
return
}
```

[4] main/redis.go

![图 63](./images/ch18-063.jpg)

[5] main/main.go

![图 64](./images/ch18-064.jpg)

[6] 在process/userProcess.go 使用到redis 验证的功能

![图 65](./images/ch18-065.jpg)

### 18.5.7 实现功能-完成注册用户

1) 完成注册功能，将用户信息录入到Redis 中  
2) 思路分析，并完成代码  
3) 思路分析的示意图  
•实现功能-完成注册用户  
[1] common/message/user.go

![图 66](./images/ch18-066.jpg)

[2] common/message/message.go

![图 67](./images/ch18-067.jpg)

[3] client/process/userProcess.go

```go
func (this *UserProcess) Register(userId int,
userPwd string, userName string) (err error) {
//1. 链接到服务器
conn, err := net.Dial("tcp", "localhost:8889")
if err != nil {
fmt.Println("net.Dial err=", err)
return
}
//延时关闭
defer conn.Close()
//2. 准备通过conn 发送消息给服务
var mes message.Message
mes.Type = message.RegisterMesType
//3. 创建一个LoginMes 结构体
var registerMes message.RegisterMes
registerMes.User.UserId = userId
registerMes.User.UserPwd = userPwd
registerMes.User.UserName = userName
//4.将registerMes 序列化
data, err := json.Marshal(registerMes)
if err != nil {
fmt.Println("json.Marshal err=", err)
return
}
// 5. 把data 赋给mes.Data 字段
mes.Data = string(data)
// 6. 将mes 进行序列化化
data, err = json.Marshal(mes)
if err != nil {
fmt.Println("json.Marshal err=", err)
return
}
//创建一个Transfer 实例
tf := &utils.Transfer{
```

Conn : conn,

```go
}
//发送data 给服务器端
err = tf.WritePkg(data)
if err != nil {
fmt.Println("注册发送信息错误err=", err)
}
```

mes, err = tf.ReadPkg() // mes 就是RegisterResMes

```go
if err != nil {
fmt.Println("readPkg(conn) err=", err)
return
}
//将mes 的Data 部分反序列化成RegisterResMes
var registerResMes message.RegisterResMes
err = json.Unmarshal([]byte(mes.Data), &registerResMes)
if registerResMes.Code == 200 {
fmt.Println("注册成功, 你重新登录一把")
os.Exit(0)
} else{
fmt.Println(registerResMes.Error)
os.Exit(0)
}
return
}
```

[4] 在client/main/main.go 增加了代码

![图 68](./images/ch18-068.jpg)

[5] 在server/model/userDao.go 增加方法

![图 69](./images/ch18-069.jpg)

[6] 在server/process/userProcess.go 增加了方法，处理注册

```go
func (this *UserProcess) ServerProcessRegister(mes *message.Message) (err error) {
//1.先从mes 中取出mes.Data ，并直接反序列化成RegisterMes
var registerMes message.RegisterMes
err = json.Unmarshal([]byte(mes.Data), &registerMes)
if err != nil {
fmt.Println("json.Unmarshal fail err=", err)
return
}
//1 先声明一个resMes
var resMes message.Message
resMes.Type = message.RegisterResMesType
var registerResMes message.RegisterResMes
//我们需要到redis 数据库去完成注册.
//1.使用model.MyUserDao 到redis 去验证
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
//4. 将data 赋值给resMes
resMes.Data = string(data)
//5. 对resMes 进行序列化，准备发送
data, err = json.Marshal(resMes)
if err != nil {
fmt.Println("json.Marshal fail", err)
return
}
//6. 发送data, 我们将其封装到writePkg 函数
//因为使用分层模式(mvc), 我们先创建一个Transfer 实例，然后读取
tf := &utils.Transfer{
```

Conn : this.Conn,

```go
}
err = tf.WritePkg(data)
return
}
```

[7] server/main/processor.go 调用了

![图 70](./images/ch18-070.jpg)

### 18.5.8 实现功能-完成登录时能返回当前在线用户

•用户登录后，可以得到当前在线用户列表思路分析、示意图、代码实现  
思路分析：

![图 71](./images/ch18-071.jpg)

代码实现：  
[1] 编写了server/process/userMgr.go

![图 72](./images/ch18-072.jpg)

![图 73](./images/ch18-073.jpg)

[2] server/process/userProcess.go

![图 74](./images/ch18-074.jpg)

[3] common/message/message.go

![图 75](./images/ch18-075.jpg)

[4] client/process/userProcess.go

![图 76](./images/ch18-076.jpg)

•当一个新的用户上线后，其它已经登录的用户也能获取最新在线用户列表,思路分析、示意图、代  
码实现  
[1] server/process/userProcess.go

![图 77](./images/ch18-077.jpg)

![图 78](./images/ch18-078.jpg)

![图 79](./images/ch18-079.jpg)

[2] sever/proces/userProcess.go [的Login]

![图 80](./images/ch18-080.jpg)

[3] common/mesage/message.go

![图 81](./images/ch18-081.jpg)

[4] client/process/userMgr.go

![图 82](./images/ch18-082.jpg)

![图 83](./images/ch18-083.jpg)

[5] client/process/server.go

![图 84](./images/ch18-084.jpg)

[6] client/process/server.go

![图 85](./images/ch18-085.jpg)

![图 86](./images/ch18-086.jpg)

### 18.5.9 实现功能-完成登录用可以群聊

•步骤1：步骤1:当一个用户上线后，可以将群聊消息发给服务器，服务器可以接收到  
思路分析:

![图 87](./images/ch18-087.jpg)

代码实现：  
[1] common/message/messag.go

![图 88](./images/ch18-088.jpg)

[2] client/model/curUser.go

![图 89](./images/ch18-089.jpg)

[3] client/process/smsProcess.go 增加了发送群聊消息

![图 90](./images/ch18-090.jpg)

![图 91](./images/ch18-091.jpg)

![图 92](./images/ch18-092.jpg)

[4] 测试

![图 93](./images/ch18-093.jpg)

•步骤2:服务器可以将接收到的消息，群发给所有在线用户(发送者除外)  
思路分析：

![图 94](./images/ch18-094.jpg)

代码实现：  
[1] server/process/smsProcess.go

![图 95](./images/ch18-095.jpg)

![图 96](./images/ch18-096.jpg)

[2] server/main/processor.go

![图 97](./images/ch18-097.jpg)

[3] client/process/smsMgr.go

![图 98](./images/ch18-098.jpg)

[4] client/process/server.go

![图 99](./images/ch18-099.jpg)

### 18.5.10 聊天的项目的扩展功能要求

1. 实现私聊.[点对点聊天]  
2. 如果一个登录用户离线，就把这个人从在线列表去掉【】  
3. 实现离线留言，在群聊时，如果某个用户没有在线，当登录后，可以接受离线的消息  
4. 发送一个文件.
