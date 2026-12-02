---
title: 第 19 章 REDIS 的使用
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 19 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 19.1 Redis 基本介绍

![图 1](./images/ch19-001.jpg)

### 19.1.1 Redis 的安装

![图 2](./images/ch19-002.jpg)

### 19.1.2 Redis 操作的基本原理图

![图 3](./images/ch19-003.jpg)

## 19.2 Redis 的安装和基本使用

### 19.2.1 Redis 的启动:

![图 4](./images/ch19-004.jpg)

## 19.3 Redis 的操作指令一览

![图 5](./images/ch19-005.jpg)

### 19.3.1 Redis 的基本使用:

说明: Redis 安装好后，默认有16 个数据库，初始默认使用0 号库, 编号是0...15  
1. 添加key-val[set]  
2. 查看当前redis 的所有key[keys *]  
3. 获取key 对应的值. [get key]  
4. 切换redis 数据库[select index]  
5. 如何查看当前数据库的key-val 数量[dbsize]  
6. 清空当前数据库的key-val 和清空所有数据库的key-val [flushdb flushall]

![图 6](./images/ch19-006.jpg)

## 19.4 Redis 的Crud 操作

### 19.4.1 Redis 的五大数据类型:

Redis 的五大数据类型是: String(字符串) 、Hash (哈希)、List(列表)、Set(集合)  
和zset(sorted set：有序集合)

### 19.4.2 String(字符串) -介绍

string 是redis 最基本的类型，一个key 对应一个value。  
string 类型是二进制安全的。除普通的字符串外，也可以存放图片等数据。  
redis 中字符串value 最大是512M  
•举例,存放一个地址信息:  
address 北京天安门  
说明：  
key : address  
value: 北京天安门

![图 7](./images/ch19-007.jpg)

•String(字符串) -CRUD  
举例说明Redis 的String 字符串的CRUD 操作.  
set[如果存在就相当于修改，不存在就是添加]/get/del

![图 8](./images/ch19-008.jpg)

### 19.4.3 String(字符串)-使用细节和注意事项

•setex(set with expire)键秒值

![图 9](./images/ch19-009.jpg)

•mset[同时设置一个或多个key-value 对]  
•mget[同时获取多个key-val]

![图 10](./images/ch19-010.jpg)

### 19.4.4 Hash (哈希，类似golang 里的Map)-介绍

•基本的介绍  
Redis hash 是一个键值对集合。var user1 map[string]string  
Redis hash 是一个string 类型的field 和value 的映射表，hash 特别适合用于存储对  
象。  
•举例,存放一个User 信息:(user1)  
user1 name "smith"age 30 job "golang coder"  
说明：  
key : user1  
name 张三和age 30 就是两对field-value

![图 11](./images/ch19-011.jpg)

### 19.4.5 Hash（哈希，类似golang 里的Map）-CRUD

举例说明Redis 的Hash 的CRUD 的基本操作.  
hset/hget/hgetall/hdel  
演示添加user 信息的案例(name,age )

![图 12](./images/ch19-012.jpg)

### 19.4.6 Hash-使用细节和注意事项

•在给user 设置name 和age 时，前面我们是一步一步设置,使用hmset 和hmget 可以一次性来设  
置多个filed 的值和返回多个field 的值。  
•hlen 统计一个hash 有几个元素.  
•hexists key field  
查看哈希表key 中，给定域field 是否存在

![图 13](./images/ch19-013.jpg)

### 19.4.7 课堂练习

![图 14](./images/ch19-014.jpg)

### 19.4.8 List（列表）-介绍

列表是简单的字符串列表，按照插入顺序排序。你可以添加一个元素到列  
表的头部（左边）或者尾部（右边）。  
List 本质是个链表, List 的元素是有序的，元素的值可以重复.  
举例,存放多个地址信息:  
city北京天津上海  
说明：  
key : city  
北京天津上海就是三个元素  
•入门的案例

![图 15](./images/ch19-015.jpg)

### 19.4.9 List（列表）-CRUD

举例说明Redis 的List 的CRUD 操作。  
lpush/rpush/lrange/lpop/rpop/del/  
•说明:  
List 画图帮助学员理解(可以把l 想象成一根管道.)

![图 16](./images/ch19-016.jpg)

herosList 的演示

![图 17](./images/ch19-017.jpg)

![图 18](./images/ch19-018.jpg)

### 19.4.10 List-使用细节和注意事项

![图 19](./images/ch19-019.jpg)

### 19.4.11 Set(集合) - 介绍

•Redis 的Set 是string 类型的无序集合。  
•底层是HashTable 数据结构, Set 也是存放很多字符串元素，字符串元素是无序  
的，而且元素的值不能重复  
•举例,存放多个邮件列表信息:  
emailsgg@sohu.com tom@sohu.com  
说明：  
key : email  
tn@sohu.com tom@sohu.com就是二个元素  
redis>sadd emailxx xxx

![图 20](./images/ch19-020.jpg)

### 19.4.12 Set(集合)- CRUD

•举例说明Redis 的Set 的CRUD 操作.  
sadd  
smembers[取出所有值]  
sismember[判断值是否是成员]  
srem [删除指定值]  
•演示添加多个电子邮件信息的案例

![图 21](./images/ch19-021.jpg)

### 19.4.13 Set 课堂练习

•举例,存放一个商品信息:  
包括商品名、价格、生产日期。  
完成对应的crud 操作

## 19.5 Golang 操作Redis

### 19.5.1 安装第三方开源Redis 库

1) 使用第三方开源的redis 库: github.com/garyburd/redigo/redis  
2) 在使用Redis 前，先安装第三方Redis 库，在GOPATH 路径下执行安装指令:  
D:\goproject>go get github.com/garyburd/redigo/redis  
3) 安装成功后,可以看到如下包

![图 22](./images/ch19-022.jpg)

•特别说明: 在安装Redis 库前，确保已经安装并配置了Git, 因为是从github 下载安装Redis 库的，  
需要使用到Git。如果没有安装配置过Git，请参考: 如何安装配置Git

### 19.5.2 Set/Get 接口

说明: 通过Golang 添加和获取key-value【比如name-tom~ 】

```go
package main
import (
"fmt"
```

"github.com/garyburd/redigo/redis" //引入redis 包

```go
)
func main() {
//通过go 向redis 写入数据和读取数据
//1. 链接到redis
conn, err := redis.Dial("tcp", "127.0.0.1:6379")
if err != nil {
fmt.Println("redis.Dial err=", err)
return
}
defer conn.Close() //关闭..
//2. 通过go 向redis 写入数据string [key-val]
```

_, err = conn.Do("Set", "name", "tomjerry 猫猫")

```go
if err != nil {
fmt.Println("seterr=", err)
return
}
//3. 通过go 向redis 读取数据string [key-val]
r, err := redis.String(conn.Do("Get", "name"))
if err != nil {
fmt.Println("seterr=", err)
return
}
//因为返回r 是interface{}
//因为name 对应的值是string ,因此我们需要转换
//nameString := r.(string)
fmt.Println("操作ok ", r)
}
```

### 19.5.3 操作Hash

说明: 通过Golang 对Redis 操作Hash 数据类型  
对hash 数据结构，field-val 是一个一个放入和读取  
代码：

```go
package main
import (
"fmt"
```

"github.com/garyburd/redigo/redis" //引入redis 包

```go
)
func main() {
//通过go 向redis 写入数据和读取数据
//1. 链接到redis
conn, err := redis.Dial("tcp", "127.0.0.1:6379")
if err != nil {
fmt.Println("redis.Dial err=", err)
return
}
defer conn.Close() //关闭..
//2. 通过go 向redis 写入数据string [key-val]
_, err = conn.Do("HSet", "user01", "name", "john")
if err != nil {
fmt.Println("hseterr=", err)
return
}
_, err = conn.Do("HSet", "user01", "age", 18)
if err != nil {
fmt.Println("hseterr=", err)
return
}
//3. 通过go 向redis 读取数据
r1, err := redis.String(conn.Do("HGet","user01", "name"))
if err != nil {
fmt.Println("hgeterr=", err)
return
}
r2, err := redis.Int(conn.Do("HGet","user01", "age"))
if err != nil {
fmt.Println("hgeterr=", err)
return
}
//因为返回r 是interface{}
//因为name 对应的值是string ,因此我们需要转换
//nameString := r.(string)
fmt.Printf("操作ok r1=%v r2=%v \n", r1, r2)
}
```

对hash 数据结构，field-val 是批量放入和读取

```go
package main
import (
"fmt"
```

"github.com/garyburd/redigo/redis" //引入redis 包

```go
)
func main() {
//通过go 向redis 写入数据和读取数据
//1. 链接到redis
conn, err := redis.Dial("tcp", "127.0.0.1:6379")
if err != nil {
fmt.Println("redis.Dial err=", err)
return
}
defer conn.Close() //关闭..
//2. 通过go 向redis 写入数据string [key-val]
_, err = conn.Do("HMSet", "user02", "name", "john", "age", 19)
if err != nil {
fmt.Println("HMSeterr=", err)
return
}
//3. 通过go 向redis 读取数据
r, err := redis.Strings(conn.Do("HMGet","user02", "name", "age"))
if err != nil {
fmt.Println("hgeterr=", err)
return
}
for i, v := range r {
fmt.Printf("r[%d]=%s\n", i, v)
}
}
```

### 19.5.4 批量Set/Get 数据

说明: 通过Golang 对Redis 操作，一次操作可以Set / Get 多个key-val 数据  
核心代码:  
_, err = c.Do("MSet", "name", "尚硅谷", "address", "北京昌平~")

```go
r, err := redis.Strings(c.Do("MGet", "name", "address"))
for _, v := range r {
	fmt.Println(v)
}
```

### 19.5.5 给数据设置有效时间

说明: 通过Golang 对Redis 操作，给key-value 设置有效时间  
核心代码:

```go
//给name 数据设置有效时间为10s
_, err = c.Do("expire", "name", 10)
```

### 19.5.6 操作List

说明: 通过Golang 对Redis 操作List 数据类型  
核心代码:  
_, err = c.Do("lpush", "heroList", "no1:宋江", 30, "no2:卢俊义", 28)

r, err := redis.String(c.Do("rpop", "heroList"))

### 19.5.7 Redis 链接池

•说明: 通过Golang 对Redis 操作，还可以通过Redis 链接池, 流程如下：  
1) 事先初始化一定数量的链接，放入到链接池  
2) 当Go 需要操作Redis 时，直接从Redis 链接池取出链接即可。  
3) 这样可以节省临时获取Redis 链接的时间，从而提高效率.  
4) 示意图

![图 23](./images/ch19-023.jpg)

5) 链接池使用的案例

```go
package main
import (
"fmt"
"github.com/garyburd/redigo/redis"
)
//定义一个全局的pool
var pool *redis.Pool
//当启动程序时，就初始化连接池
func init() {
pool = &redis.Pool{
```

MaxIdle: 8, //最大空闲链接数  
MaxActive: 0, // 表示和数据库的最大链接数，0 表示没有限制  
IdleTimeout: 100, // 最大空闲时间  
Dial: func() (redis.Conn, error) { // 初始化链接的代码，链接哪个ip 的redis

return redis.Dial("tcp", "localhost:6379")  
},

```go
}
}
func main() {
//先从pool 取出一个链接
conn := pool.Get()
defer conn.Close()
_, err := conn.Do("Set", "name", "汤姆猫~~")
if err != nil {
fmt.Println("conn.Do err=", err)
return
}
//取出
r, err := redis.String(conn.Do("Get", "name"))
if err != nil {
fmt.Println("conn.Do err=", err)
return
}
fmt.Println("r=", r)
//如果我们要从pool 取出链接，一定保证链接池是没有关闭
//pool.Close()
conn2 := pool.Get()
```

_, err = conn2.Do("Set", "name2", "汤姆猫~~2")

```go
if err != nil {
fmt.Println("conn.Do err~~~~=", err)
return
}
//取出
r2, err := redis.String(conn2.Do("Get", "name2"))
if err != nil {
fmt.Println("conn.Do err=", err)
return
}
fmt.Println("r=", r2)
//fmt.Println("conn2=", conn2)
}
```
