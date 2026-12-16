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

1. Redis 是 NoSQL数据库， 不是传统的关系型数据库  
   官网: https://redis.io/ 和 http://www.redis.cn/

2. Redis: REmote DIctionary Server(远程字典服务器)，Redis性能非常高，单机能够达到15w qps，通常适合做缓存，也可以持久化。

3. 是完全开源免费的，高性能的(key/value)分布式内存数据库，基于内存运行并支持持久化的NoSQL数据库，是最热门的NoSql数据库之一，也称为数据结构服务器

### 19.1.1 Redis 的安装

下载后直接解压就有Redis的服务器端程序(redis-server.exe)和客户端程序(redis-cli.exe)，直接双击即可运行,并不需要安装。

文件：`Redis-x64-3.2.100.zip`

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

```text
127.0.0.1:6379> set key1 hello
OK
127.0.0.1:6379> get key1
"hello"
127.0.0.1:6379> get key1
"hello"
127.0.0.1:6379> select 1
OK
127.0.0.1:6379[1]> get key1
(nil)
127.0.0.1:6379[1]> select 0
OK
127.0.0.1:6379> get key1
"hello"
127.0.0.1:6379> dbsize
(integer) 1
127.0.0.1:6379> set key2 sgg
OK
127.0.0.1:6379> dbsize
(integer) 2
```

## 19.4 Redis 的Crud 操作

### 19.4.1 Redis 的五大数据类型:

Redis 的五大数据类型是: String(字符串) 、Hash (哈希)、List(列表)、Set(集合) 和zset(sorted set：有序集合)

### 19.4.2 String(字符串) -介绍

string 是redis 最基本的类型，一个key 对应一个value。  
string 类型是二进制安全的。除普通的字符串外，也可以存放图片等数据。  
redis 中字符串value 最大是512M  

- 举例,存放一个地址信息:  
address 北京天安门  
说明：  
key : address  
value: 北京天安门

```text
127.0.0.1:6379> set address beijing
OK
127.0.0.1:6379> get address
"beijing"
```

- String(字符串) -CRUD  
举例说明Redis 的String 字符串的CRUD 操作.  
set[如果存在就相当于修改，不存在就是添加]/get/del

```text
127.0.0.1:6379> del address
(integer) 1
127.0.0.1:6379> get address
(nil)
```

### 19.4.3 String(字符串)-使用细节和注意事项

- setex(set with expire)键秒值

```text
127.0.0.1:6379> setex mess01 10 hello,you
OK
127.0.0.1:6379> get mess01
"hello,you"
127.0.0.1:6379> get mess01
"hello,you"
127.0.0.1:6379> get mess01
"hello,you"
127.0.0.1:6379> get mess01
(nil)
```

说明：`setex mess01 10 hello,you` 表示设置 key=`mess01`，过期时间为 10 秒，值为 `hello,you`；过期后 `get` 返回 `(nil)`。

- mset[同时设置一个或多个key-value 对]  
- mget[同时获取多个key-val]

```text
127.0.0.1:6379> mset worker01 tom worker02 scott
OK
127.0.0.1:6379> get worker02
"scott"
127.0.0.1:6379> mget worker01 worker02
1) "tom"
2) "scott"
```

### 19.4.4 Hash (哈希，类似golang 里的Map)-介绍

- 基本的介绍  
Redis hash 是一个键值对集合。var user1 map[string]string  
Redis hash 是一个string 类型的field 和value 的映射表，hash 特别适合用于存储对象。

- 举例,存放一个User 信息:(user1)  
user1 name "smith"age 30 job "golang coder"  
说明：  
key : user1  
name 张三和age 30 就是两对field-value

```text
127.0.0.1:6379> hset user1 name "smith"
(integer) 1
127.0.0.1:6379> hset user1 age 30
(integer) 1
127.0.0.1:6379> hset user1 job "golang coder"
(integer) 1
127.0.0.1:6379> hget user1 name
"smith"
127.0.0.1:6379> hget user1 age
"30"
127.0.0.1:6379> hget user1 job
"golang coder"
```

### 19.4.5 Hash（哈希，类似golang 里的Map）-CRUD

举例说明Redis 的Hash 的CRUD 的基本操作.  
hset/hget/hgetall/hdel  
演示添加user 信息的案例(name,age )

```text
127.0.0.1:6379> hset user1 name "smith"
(integer) 1
127.0.0.1:6379> hset user1 age 30
(integer) 1
127.0.0.1:6379> hset user1 job "golang coder"
(integer) 1
127.0.0.1:6379> hget user1 name
"smith"
127.0.0.1:6379> hget user1 age
"30"
127.0.0.1:6379> hget user1 job
"golang coder"
127.0.0.1:6379> hgetall user1
1) "name"
2) "smith"
3) "age"
4) "30"
5) "job"
6) "golang coder"
```

### 19.4.6 Hash-使用细节和注意事项

- 在给user 设置name 和age 时，前面我们是一步一步设置,使用hmset 和hmget 可以一次性来设置多个filed 的值和返回多个field 的值。  
- hlen 统计一个hash 有几个元素.  
- hexists key field  
查看哈希表key 中，给定域field 是否存在

```text
127.0.0.1:6379> hmset user2 name jerry age 110 job "java coder"
OK
127.0.0.1:6379> hmget user2 name age job
1) "jerry"
2) "110"
3) "java coder"
127.0.0.1:6379> hlen user2
(integer) 3
127.0.0.1:6379> hexists user2 name
(integer) 1
127.0.0.1:6379> hexists user2 name2
(integer) 0
```

### 19.4.7 课堂练习
举例, 存放一个Student信息:  
stu1 name 张三 age 30 score 80 address 北京  

说明：  
通过相关指令，完成对Student 的crud操作

### 19.4.8 List（列表）-介绍

列表是简单的字符串列表，按照插入顺序排序。你可以添加一个元素到列  
表的头部（左边）或者尾部（右边）。  
List 本质是个链表, List 的元素是有序的，元素的值可以重复.  
举例,存放多个地址信息:  
city北京天津上海  
说明：  
key : city  
北京天津上海就是三个元素  
- 入门的案例

```text
127.0.0.1:6379> lpush city beijing shanghai tianjing
(integer) 3
127.0.0.1:6379> lrange city 0 -1
1) "tianjing"
2) "shanghai"
3) "beijing"
```

### 19.4.9 List（列表）-CRUD

举例说明Redis 的List 的CRUD 操作。  
lpush/rpush/lrange/lpop/rpop/del/  
- 说明:  
List 画图帮助学员理解(可以把l 想象成一根管道.)

![图 16](./images/ch19-016.jpg)

herosList 的演示

```text
127.0.0.1:6379> lpush herolist aaa bbb ccc
(integer) 3
127.0.0.1:6379> lrange herolist 0 -1
1) "ccc"
2) "bbb"
3) "aaa"
127.0.0.1:6379> rpush herolist ddd eee
(integer) 5
127.0.0.1:6379> lrange herolist 0 -1
1) "ccc"
2) "bbb"
3) "aaa"
4) "ddd"
5) "eee"
127.0.0.1:6379> lpop herolist
"ccc"
127.0.0.1:6379> lrange herolist 0 -1
1) "bbb"
2) "aaa"
3) "ddd"
4) "eee"
127.0.0.1:6379> rpop herolist
"eee"
127.0.0.1:6379> lrange herolist 0 -1
1) "bbb"
2) "aaa"
3) "ddd"
127.0.0.1:6379> del herolist
(integer) 1
127.0.0.1:6379> lrange herolist 0 -1
(empty list or set)
```

### 19.4.10 List-使用细节和注意事项

(1) lindex，按照索引下标获得元素(从左到右，编号从0开始.)  

(2) LLEN key  
返回列表 key 的长度,如果 key 不存在，则 key 被解释为一个空列表，返回 0  

(3) List的其它说明  
- List 数据，可以从左或者右 插入添加；  
- 如果值全移除，对应的键也就消失了。

### 19.4.11 Set(集合) - 介绍

- Redis 的Set 是string 类型的无序集合。  
- 底层是HashTable 数据结构, Set 也是存放很多字符串元素，字符串元素是无序的，而且元素的值不能重复  
- 举例,存放多个邮件列表信息:  
emailsgg@sohu.com tom@sohu.com  
说明：  
key : email  
tn@sohu.com tom@sohu.com就是二个元素  
redis>sadd emailxx xxx

```text
127.0.0.1:6379> sadd emails tom@sohu.com jack@qq.com
(integer) 2
127.0.0.1:6379> smembers emails
1) "tom@sohu.com"
2) "jack@qq.com"
127.0.0.1:6379> smembers emails
1) "tom@sohu.com"
2) "jack@qq.com"
127.0.0.1:6379> sadd emails kk@yy.com yy@sohu.com
(integer) 2
127.0.0.1:6379> smembers emails
1) "kk@yy.com"
2) "tom@sohu.com"
3) "jack@qq.com"
4) "yy@sohu.com"
127.0.0.1:6379> sadd emails tom@sohu.com
(integer) 0
```

说明：`smembers` 从集合中取出所有的元素；重复 `sadd` 已存在成员返回 `(integer) 0`。

### 19.4.12 Set(集合)- CRUD

- 举例说明Redis 的Set 的CRUD 操作.  
sadd  
smembers[取出所有值]  
sismember[判断值是否是成员]  
srem [删除指定值]  
- 演示添加多个电子邮件信息的案例

```text
127.0.0.1:6379> sadd emails tom@sohu.com
(integer) 0
127.0.0.1:6379> sismember emails tom@sohu.com
(integer) 1
127.0.0.1:6379> sismember emails tom~@sohu.com
(integer) 0
127.0.0.1:6379> srem emails tom@sohu.com
(integer) 1
127.0.0.1:6379> smembers emails
1) "yy@sohu.com"
2) "kk@yy.com"
3) "jack@qq.com"
```

### 19.4.13 Set 课堂练习

- 举例,存放一个商品信息:  
包括商品名、价格、生产日期。  
完成对应的crud 操作

## 19.5 Golang 操作Redis

### 19.5.1 安装第三方开源Redis 库

1) 使用第三方开源的redis 库: github.com/garyburd/redigo/redis  
2) 在使用Redis 前，先安装第三方Redis 库，在GOPATH 路径下执行安装指令:  
D:\goproject>go get github.com/garyburd/redigo/redis  
3) 安装成功后,可以看到如下包

![图 22](./images/ch19-022.jpg)

- 特别说明: 在安装Redis 库前，确保已经安装并配置了Git, 因为是从github 下载安装Redis 库的，  
需要使用到Git。如果没有安装配置过Git，请参考: 如何安装配置Git

### 19.5.2 Set/Get 接口

说明: 通过Golang 添加和获取key-value【比如name-tom~ 】

```go
package main

import (
	"fmt"

	"github.com/garyburd/redigo/redis" // 引入redis 包
)

func main() {
	// 通过go 向redis 写入数据和读取数据
	// 1. 链接到redis
	conn, err := redis.Dial("tcp", "127.0.0.1:6379")
	if err != nil {
		fmt.Println("redis.Dial err=", err)
		return
	}
	defer conn.Close() // 关闭..

	// 2. 通过go 向redis 写入数据string [key-val]
	_, err = conn.Do("Set", "name", "tomjerry 猫猫")
	if err != nil {
		fmt.Println("seterr=", err)
		return
	}

	// 3. 通过go 向redis 读取数据string [key-val]
	r, err := redis.String(conn.Do("Get", "name"))
	if err != nil {
		fmt.Println("seterr=", err)
		return
	}
	// 因为返回r 是interface{}
	// 因为name 对应的值是string ,因此我们需要转换
	// nameString := r.(string)
	fmt.Println("操作ok ", r)
}
```

### 19.5.3 操作Hash

说明: 通过Golang 对Redis 操作Hash 数据类型  对hash 数据结构，field-val 是一个一个放入和读取  
代码：

```go
package main

import (
	"fmt"

	"github.com/garyburd/redigo/redis" // 引入redis 包
)

func main() {
	// 通过go 向redis 写入数据和读取数据
	// 1. 链接到redis
	conn, err := redis.Dial("tcp", "127.0.0.1:6379")
	if err != nil {
		fmt.Println("redis.Dial err=", err)
		return
	}
	defer conn.Close() // 关闭..

	// 2. 通过go 向redis 写入数据string [key-val]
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

	// 3. 通过go 向redis 读取数据
	r1, err := redis.String(conn.Do("HGet", "user01", "name"))
	if err != nil {
		fmt.Println("hgeterr=", err)
		return
	}
	r2, err := redis.Int(conn.Do("HGet", "user01", "age"))
	if err != nil {
		fmt.Println("hgeterr=", err)
		return
	}
	// 因为返回r 是interface{}
	// 因为name 对应的值是string ,因此我们需要转换
	// nameString := r.(string)
	fmt.Printf("操作ok r1=%v r2=%v \n", r1, r2)
}
```

对hash 数据结构，field-val 是批量放入和读取

```go
package main

import (
	"fmt"

	"github.com/garyburd/redigo/redis" // 引入redis 包
)

func main() {
	// 通过go 向redis 写入数据和读取数据
	// 1. 链接到redis
	conn, err := redis.Dial("tcp", "127.0.0.1:6379")
	if err != nil {
		fmt.Println("redis.Dial err=", err)
		return
	}
	defer conn.Close() // 关闭..

	// 2. 通过go 向redis 写入数据string [key-val]
	_, err = conn.Do("HMSet", "user02", "name", "john", "age", 19)
	if err != nil {
		fmt.Println("HMSeterr=", err)
		return
	}

	// 3. 通过go 向redis 读取数据
	r, err := redis.Strings(conn.Do("HMGet", "user02", "name", "age"))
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

```go
_, err = c.Do("MSet", "name", "尚硅谷", "address", "北京昌平~")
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

```go
_, err = c.Do("lpush", "heroList", "no1:宋江", 30, "no2:卢俊义", 28)
r, err := redis.String(c.Do("rpop", "heroList"))
```

### 19.5.7 Redis 链接池

- 说明: 通过Golang 对Redis 操作，还可以通过Redis 链接池, 流程如下：  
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

// 定义一个全局的pool
var pool *redis.Pool

// 当启动程序时，就初始化连接池
func init() {
	pool = &redis.Pool{
		MaxIdle:     8,   // 最大空闲链接数
		MaxActive:   0,   // 表示和数据库的最大链接数，0 表示没有限制
		IdleTimeout: 100, // 最大空闲时间
		Dial: func() (redis.Conn, error) { // 初始化链接的代码，链接哪个ip 的redis
			return redis.Dial("tcp", "localhost:6379")
		},
	}
}

func main() {
	// 先从pool 取出一个链接
	conn := pool.Get()
	defer conn.Close()

	_, err := conn.Do("Set", "name", "汤姆猫~~")
	if err != nil {
		fmt.Println("conn.Do err=", err)
		return
	}

	// 取出
	r, err := redis.String(conn.Do("Get", "name"))
	if err != nil {
		fmt.Println("conn.Do err=", err)
		return
	}
	fmt.Println("r=", r)

	// 如果我们要从pool 取出链接，一定保证链接池是没有关闭
	// pool.Close()
	conn2 := pool.Get()
	_, err = conn2.Do("Set", "name2", "汤姆猫~~2")
	if err != nil {
		fmt.Println("conn.Do err~~~~=", err)
		return
	}

	// 取出
	r2, err := redis.String(conn2.Do("Get", "name2"))
	if err != nil {
		fmt.Println("conn.Do err=", err)
		return
	}
	fmt.Println("r=", r2)
	// fmt.Println("conn2=", conn2)
}
```
