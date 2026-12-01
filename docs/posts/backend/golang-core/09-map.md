---
title: 第 9 章 MAP
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 9 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 9.1 map 的基本介绍

map 是key-value 数据结构，又称为字段或者关联数组。类似其它编程语言的集合，  
在编程中是经常使用到

## 9.2 map 的声明

### 9.2.1 基本语法

var map 变量名map[keytype]valuetype  
•key 可以是什么类型  
golang 中的map，的key 可以是很多种类型，比如bool, 数字，string, 指针, channel , 还可以是只  
包含前面几个类型的接口, 结构体, 数组  
通常key 为int 、string  
注意: slice，map 还有function 不可以，因为这几个没法用== 来判断  
•valuetype 可以是什么类型  
valuetype 的类型和key 基本一样，这里我就不再赘述了  
通常为: 数字(整数,浮点数),string,map,struct

### 9.2.2 map 声明的举例

•map 声明的举例：

```go
var a map[string]string
var a map[string]int
var a map[int]string
var a map[string]map[string]string
```

注意：声明是不会分配内存的，初始化需要make ，分配内存后才能赋值和使用。  
案例演示：

![图 1](./images/ch09-001.jpg)

•对上面代码的说明  
1) map 在使用前一定要make  
2) map 的key 是不能重复，如果重复了，则以最后这个key-value 为准  
3) map 的value 是可以相同的.  
4) map 的key-value 是无序  
5) make 内置函数数目

![图 2](./images/ch09-002.jpg)

## 9.3 map 的使用

•方式1

![图 3](./images/ch09-003.jpg)

•方式2

![图 4](./images/ch09-004.jpg)

•方式3

![图 5](./images/ch09-005.jpg)

•map 使用的课堂案例  
课堂练习：演示一个key-value 的value 是map 的案例  
比如：我们要存放3 个学生信息, 每个学生有name 和sex 信息  
思路:map[string]map[string]string  
代码：

![图 6](./images/ch09-006.jpg)

## 9.4 map 的增删改查操作

•map 增加和更新：  
map["key"] = value //如果key 还没有，就是增加，如果key 存在就是修改。

![图 7](./images/ch09-007.jpg)

•map 删除：  
说明：  
delete(map，"key") ，delete 是一个内置函数，如果key 存在，就删除该key-value,如果key 不存在，  
不操作，但是也不会报错

![图 8](./images/ch09-008.jpg)

案例演示：

![图 9](./images/ch09-009.jpg)

•细节说明  
如果我们要删除map 的所有key ,没有一个专门的方法一次删除，可以遍历一下key, 逐个删除

或者map = make(...)，make 一个新的，让原来的成为垃圾，被gc 回收

![图 10](./images/ch09-010.jpg)

•map 查找：  
案例演示：

![图 11](./images/ch09-011.jpg)

对上面代码的说明:  
说明：如果heroes 这个map 中存在"no1" ，那么findRes 就会返回true,否则返回false

## 9.5 map 遍历：

案例演示相对复杂的map 遍历：该map 的value 又是一个map  
说明：map 的遍历使用for-range 的结构遍历  
•案例演示：

![图 12](./images/ch09-012.jpg)

![图 13](./images/ch09-013.jpg)

•map 的长度：

![图 14](./images/ch09-014.jpg)

## 9.6 map 切片

### 9.6.1 基本介绍

切片的数据类型如果是map，则我们称为slice of map，map 切片，这样使用则map 个数就可以动  
态变化了。

### 9.6.2 案例演示

要求：使用一个map 来记录monster 的信息name 和age, 也就是说一个monster 对应一个map,并  
且妖怪的个数可以动态的增加=>map 切片  
代码:

![图 15](./images/ch09-015.jpg)

![图 16](./images/ch09-016.jpg)

## 9.7 map 排序

### 9.7.1 基本介绍

1) golang 中没有一个专门的方法针对map 的key 进行排序  
2) golang 中的map 默认是无序的，注意也不是按照添加的顺序存放的，你每次遍历，得到的输出  
可能不一样. 【案例演示1】  
3) golang 中map 的排序，是先将key 进行排序，然后根据key 值遍历输出即可

### 9.7.2 案例演示

![图 17](./images/ch09-017.jpg)

![图 18](./images/ch09-018.jpg)

## 9.8 map 使用细节

1) map 是引用类型，遵守引用类型传递的机制，在一个函数接收map，修改后，会直接修改原来  
的map 【案例演示】

![图 19](./images/ch09-019.jpg)

2) map 的容量达到后，再想map 增加元素，会自动扩容，并不会发生panic，也就是说map 能动  
态的增长键值对(key-value)  
3) map 的value 也经常使用struct 类型，更适合管理复杂的数据(比前面value 是一个map 更好)，  
比如value 为Student 结构体【案例演示，因为还没有学结构体，体验一下即可】

![图 20](./images/ch09-020.jpg)

## 9.9 map 的课堂练习题

•课堂练习:  
1) 使用map[string]map[string]sting 的map 类型  
2) key: 表示用户名，是唯一的，不可以重复  
3) 如果某个用户名存在，就将其密码修改"888888"，如果不存在就增加这个用户信息,（包括昵称  
nickname 和密码pwd）。  
4) 编写一个函数modifyUser(users map[string]map[string]sting, name string) 完成上述功能  
•代码实现

```go
package main
import (
"fmt"
)
/*
```

1)使用map[string]map[string]sting 的map 类型  
2)key: 表示用户名，是唯一的，不可以重复  
3)如果某个用户名存在，就将其密码修改"888888"，如果不存在就增加这个用户信息,  
（包括昵称nickname 和密码pwd）。  
4)编写一个函数modifyUser(users map[string]map[string]sting, name string) 完成上述功能

```go
*/
func modifyUser(users map[string]map[string]string, name string) {
//判断users 中是否有name
//v , ok := users[name]
if users[name] != nil {
//有这个用户
users[name]["pwd"] = "888888"
} else {
//没有这个用户
users[name] = make(map[string]string, 2)
users[name]["pwd"] = "888888"
```

users[name]["nickname"] = "昵称~" + name //示意

```go
}
}
func main() {
users := make(map[string]map[string]string, 10)
users["smith"] = make(map[string]string, 2)
users["smith"]["pwd"] = "999999"
```

users["smith"]["nickname"] = "小花猫"

```go
modifyUser(users, "tom")
modifyUser(users, "mary")
modifyUser(users, "smith")
fmt.Println(users)
}
```
