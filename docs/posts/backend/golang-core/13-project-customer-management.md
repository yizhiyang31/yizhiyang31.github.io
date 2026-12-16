---
title: 第 13 章 项目2-客户信息关系系统
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 13 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 13.1 项目需求分析

1) 模拟实现基于文本界面的《客户信息管理软件》。  
2) 该软件能够实现对客户对象的插入、修改和删除（用切片实现），并能够打印客户明细表

## 13.2 项目的界面设计

- 主菜单界面

```text
-----------------客户信息管理软件-----------------

                 1 添 加 客 户
                 2 修 改 客 户
                 3 删 除 客 户
                 4 客 户 列 表
                 5 退      出

                 请选择(1-5)：_
```

- 添加客户界面

```text
......
请选择(1-5)：1

---------------------添加客户---------------------
姓名：张三
性别：男
年龄：30
电话：010-56253825
邮箱：zhang@abc.com
---------------------添加完成---------------------
```

- 修改客户界面

```text
... ...
请选择(1-5)：2
---------------------修改客户---------------------
请选择待修改客户编号(-1退出)：1
姓名(张三)：<直接回车表示不修改>
性别(男)：
年龄(30)：
电话(010-56253825)：
邮箱(zhang@abc.com)：zsan@abc.com
---------------------修改完成---------------------
```

- 删除客户界面

```text
... ...
请选择(1-5)：3
-----------------删除客户-----------------
请选择待删除客户编号(-1退出)：1
确认是否删除(Y/N)：y
-----------------删除完成-----------------
```

- 客户列表界面

```text
请选择(1-5)：4

---------------------------客户列表---------------------------
编号	姓名	性别	年龄	电话		邮箱
1	张三	男	30	010-56253825	abc@email.com
2	李四	女	23	010-56253825	lisi@ibm.com
3	王芳	女	26	010-56253825	wang@163.com
-------------------------客户列表完成-------------------------
```

## 13.3 客户关系管理系统的程序框架图

![图 6](./images/ch13-006.jpg)

## 13.4 项目功能实现-显示主菜单和完成退出软件功能

- 功能的说明  
当用户运行程序时，可以看到主菜单，当输入5 时，可以退出该软件.  
- 思路分析  
编写customerView.go ,另外可以把customer.go 和customerService.go 写上.  
- 代码实现  
customerManage/model/customer.go

```go
package model

// 声明一个Customer 结构体，表示一个客户信息
type Customer struct {
	Id     int
	Name   string
	Gender string
	Age    int
	Phone  string
	Email  string
}

// 使用工厂模式，返回一个Customer 的实例
func NewCustomer(id int, name string, gender string,
	age int, phone string, email string) Customer {
	return Customer{
		Id:     id,
		Name:   name,
		Gender: gender,
		Age:    age,
		Phone:  phone,
		Email:  email,
	}
}
```

customerManage/service/customerService.go

```go
package service

import (
	"go_code/customerManage/model"
)

// 该CustomerService，完成对Customer 的操作,包括
// 增删改查
type CustomerService struct {
	customers []model.Customer
	// 声明一个字段，表示当前切片含有多少个客户
	// 该字段后面，还可以作为新客户的id+1
	customerNum int
}
```

customerManage/view/customerView.go

```go
package main

import (
	"fmt"
)

type customerView struct {
	// 定义必要字段
	key  string // 接收用户输入...
	loop bool   // 表示是否循环的显示主菜单
}

// 显示主菜单
func (this *customerView) mainMenu() {
	for {
		fmt.Println("-----------------客户信息管理软件-----------------")
		fmt.Println("                 1 添加客户")
		fmt.Println("                 2 修改客户")
		fmt.Println("                 3 删除客户")
		fmt.Println("                 4 客户列表")
		fmt.Println("                 5 退    出")
		fmt.Print("请选择(1-5)：")
		fmt.Scanln(&this.key)
		switch this.key {
		case "1":
			fmt.Println("添加客户")
		case "2":
			fmt.Println("修改客户")
		case "3":
			fmt.Println("删除客户")
		case "4":
			fmt.Println("客户列表")
		case "5":
			this.loop = false
		default:
			fmt.Println("你的输入有误，请重新输入...")
		}
		if !this.loop {
			break
		}
	}
	fmt.Println("你退出了客户关系管理系统...")
}

func main() {
	// 在main 函数中，创建一个customerView,并运行显示主菜单..
	customerView := customerView{
		key:  "",
		loop: true,
	}
	// 显示主菜单..
	customerView.mainMenu()
}
```

## 13.5 项目功能实现-完成显示客户列表的功能

- 功能说明

```text
---------------------------客户列表---------------------------
编号	姓名	性别	年龄	电话		邮箱
1	张三	男	30	010-56253825	abc@email.com
2	李四	女	23	010-56253825	lisi@ibm.com
3	王芳	女	26	010-56253825	wang@163.com
-------------------------客户列表完成-------------------------
```

- 思路分析

![图 8](./images/ch13-008.jpg)

- 代码实现  
customerManage/model/customer.go

```go
// 返回用户的信息,格式化的字符串
func (this Customer) GetInfo() string {
	info := fmt.Sprintf("%v\t%v\t%v\t%v\t%v\t%v\t", this.Id,
		this.Name, this.Gender, this.Age, this.Phone, this.Email)
	return info
}
```

customerManage/service/customerService.go[增加了两个方法]

```go
// 编写一个方法，可以返回 *CustomerService
func NewCustomerService() *CustomerService {
	// 为了能够看到有客户在切片中，我们初始化一个客户
	customerService := &CustomerService{}
	customerService.customerNum = 1
	customer := model.NewCustomer(1, "张三", "男", 20, "112", "zs@sohu.com")
	customerService.customers = append(customerService.customers, customer)
	return customerService
}

// 返回客户切片
func (this *CustomerService) List() []model.Customer {
	return this.customers
}
```

customerManage/view/customerView.go

```go
package main

import (
	"fmt"
	"go_code/customerManage/service"
)

type customerView struct {
	// 定义必要字段
	key  string // 接收用户输入...
	loop bool   // 表示是否循环的显示主菜单
	// 增加一个字段customerService
	customerService *service.CustomerService
}

// 显示所有的客户信息
func (this *customerView) list() {
	// 首先，获取到当前所有的客户信息(在切片中)
	customers := this.customerService.List()
	// 显示
	fmt.Println("---------------------------客户列表---------------------------")
	fmt.Println("编号\t姓名\t性别\t年龄\t电话\t邮箱")
	for i := 0; i < len(customers); i++ {
		// fmt.Println(customers[i].Id,"\t", customers[i].Name...)
		fmt.Println(customers[i].GetInfo())
	}
	fmt.Printf("\n-------------------------客户列表完成-------------------------\n\n")
}

// 显示主菜单
func (this *customerView) mainMenu() {
	for {
		fmt.Println("-----------------客户信息管理软件-----------------")
		fmt.Println("                 1 添加客户")
		fmt.Println("                 2 修改客户")
		fmt.Println("                 3 删除客户")
		fmt.Println("                 4 客户列表")
		fmt.Println("                 5 退    出")
		fmt.Print("请选择(1-5)：")
		fmt.Scanln(&this.key)
		switch this.key {
		case "1":
			fmt.Println("添加客户")
		case "2":
			fmt.Println("修改客户")
		case "3":
			fmt.Println("删除客户")
		case "4":
			this.list()
		case "5":
			this.loop = false
		default:
			fmt.Println("你的输入有误，请重新输入...")
		}
		if !this.loop {
			break
		}
	}
	fmt.Println("你退出了客户关系管理系统...")
}

func main() {
	// 在main 函数中，创建一个customerView,并运行显示主菜单..
	customerView := customerView{
		key:  "",
		loop: true,
	}
	// 这里完成对customerView 结构体的customerService 字段的初始化
	customerView.customerService = service.NewCustomerService()
	// 显示主菜单..
	customerView.mainMenu()
}
```

## 13.6 项目功能实现-添加客户的功能

- 功能说明

```text
---------------------------添加客户---------------------------
姓名：张三
性别：男
年龄：30
电话：010-56253825
邮箱：zhang@abc.com
---------------------------添加完成---------------------------
```

- 思路分析

![图 12](./images/ch13-012.jpg)

- 代码实现  
customerManage/model/customer.go

```go
// 第二种创建Customer实例方法，不带id
func NewCustomer2(name string, gender string,
	age int, phone string, email string) Customer {
	return Customer{
		Name:   name,
		Gender: gender,
		Age:    age,
		Phone:  phone,
		Email:  email,
	}
}
```

customerManage/service/customerService.go

```go
// 添加客户到customers切片
// !!!
func (this *CustomerService) Add(customer model.Customer) bool {
	// 我们确定一个分配id的规则,就是添加的顺序
	this.customerNum++
	customer.Id = this.customerNum
	this.customers = append(this.customers, customer)
	return true
}
```

customerManage/view/customerView.go

```go
// 得到用户的输入，信息构建新的客户，并完成添加
func (this *customerView) add() {
	fmt.Println("---------------------添加客户---------------------")
	fmt.Println("姓名:")
	name := ""
	fmt.Scanln(&name)
	fmt.Println("性别:")
	gender := ""
	fmt.Scanln(&gender)
	fmt.Println("年龄:")
	age := 0
	fmt.Scanln(&age)
	fmt.Println("电话:")
	phone := ""
	fmt.Scanln(&phone)
	fmt.Println("电邮:")
	email := ""
	fmt.Scanln(&email)
	// 构建一个新的Customer 实例
	// 注意: id 号，没有让用户输入，id 是唯一的，需要系统分配
	customer := model.NewCustomer2(name, gender, age, phone, email)
	// 调用
	if this.customerService.Add(customer) {
		fmt.Println("---------------------添加完成---------------------")
	} else {
		fmt.Println("---------------------添加失败---------------------")
	}
}
```

在 `mainMenu` 的 `case "1"` 处调用 `add` 方法：

```go
		switch this.key {
		case "1":
			this.add() // 调用add方法
		case "2":
			fmt.Println("修改客户")
		// ...
```

## 13.7 项目功能实现-完成删除客户的功能

- 功能说明

```text
-----------------删除客户-----------------
请选择待删除客户编号(-1退出)：1
确认是否删除(Y/N)：y
-----------------删除完成-----------------
```

- 思路分析

![图 17](./images/ch13-017.jpg)

- 代码实现  
customerManage/model/customer.go [没有变化]  
customerManage/service/customerService.go

```go
func (this *CustomerService) Delete(id int) bool {
	index := this.FindById(id)
	//如果index == -1, 说明没有这个客户
	if index == -1 {
		return false
	}
	//如何从切片中删除一个元素
	this.customers = append(this.customers[:index], this.customers[index+1:]...)
	return true
}

//根据id查找客户在切片中对应下标,如果没有该客户, 返回-1
func (this *CustomerService) FindById(id int) int {
	index := -1
	//遍历this.customers 切片
	for i := 0; i < len(this.customers); i++ {
		if this.customers[i].Id == id {
			//找到
			index = i
		}
	}
	return index
}
```

customerManage/view/customerView.go

```go
// 得到用户的输入id，删除该id对应的客户
func (this *customerView) delete() {
	fmt.Println("---------------------删除客户---------------------")
	fmt.Print("请选择待删除客户编号(-1退出): ")
	id := -1
	fmt.Scanln(&id)
	if id == -1 {
		return // 放弃删除操作
	}
	fmt.Println("确认是否删除(Y/N): ")
	// 这里同学们可以加入一个循环判断，直到用户输入 y 或者 n,才退出..
	choice := ""
	fmt.Scanln(&choice)
	if choice == "y" || choice == "Y" {
		// 调用customerService 的 Delete方法
		if this.customerService.Delete(id) {
			fmt.Println("---------------------删除完成---------------------")
		} else {
			fmt.Println("---------------------删除失败，输入的id号不存在----")
		}
	}
}
```

## 13.8 项目功能实现-完善退出确认功能（课后作业）

- 功能说明：  
要求用户在退出时提示" 确认是否退出(Y/N)："，用户必须输入y/n, 否则循环提示。  
- 思路分析：  
需要编写customerView.go  
- 代码实现：

```go
//退出软件
func (this *customerView) exit() {

	fmt.Println("确认是否退出(Y/N)： ")
	for {
		fmt.Scanln(&this.key)
		if this.key == "Y" || this.key == "y" || this.key == "N" || this.key == "n" {
			break
		}

		fmt.Println("你的输入有误，确认是否退出(Y/N)： ")
	}

	if this.key == "Y" || this.key == "y" {
		this.loop = false
	}
}
```

## 13.9 客户关系管理系统-课后练习

- 功能说明

```text
---------------------修改客户---------------------
请选择待修改客户编号(-1退出)：1
姓名(张三)：<直接回车表示不修改>
性别(男)：
年龄(30)：
电话(010-56253825)：
邮箱(zhang@abc.com)：zsan@abc.com
---------------------修改完成---------------------
```

- 思路分析：  
需要编写 CustomerView.go 和 CustomerService.go  
- 代码实现：
