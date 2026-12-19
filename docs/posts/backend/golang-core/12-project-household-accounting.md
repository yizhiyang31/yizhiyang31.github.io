---
title: 第 12 章 项目1-家庭收支记账软件项目
excerpt: 第 12 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 12.1 项目开发流程说明

![图 1](./images/ch12-001.jpg)

## 12.2 项目需求说明

1. 模拟实现基于文本界面的《家庭记账软件》  
2. 该软件能够记录家庭的收入、支出，并能够打印收支明细表

## 12.3 项目的界面

主菜单与收支明细（初始）：

```text
-----------------家庭收支记账软件-----------------

                 1 收支明细
                 2 登记收入
                 3 登记支出
                 4 退    出

                 请选择(1-4)：1
-----------------当前收支明细记录-----------------
收支	账户金额	收支金额	说    明
```

登记收入：

```text
-----------------家庭收支记账软件-----------------

                 1 收支明细
                 2 登记收入
                 3 登记支出
                 4 退    出

                 请选择(1-4)：2
本次收入金额：1000
本次收入说明：有人发红包
```

登记收入后查看明细：

```text
-----------------家庭收支记账软件-----------------

                 1 收支明细
                 2 登记收入
                 3 登记支出
                 4 退    出

                 请选择(1-4)：1
-----------------当前收支明细记录-----------------
收支	账户金额	收支金额	说    明
收入	11000	1000	有人发红包
```

其它的界面，我们就直接参考项目效果图.txt

## 12.4 项目代码实现

### 12.4.1 实现基本功能(先使用面向过程,后面改成面向对象)

- 功能1:先完成可以显示主菜单，并且可以退出  

思路分析：  
更加给出的界面完成，主菜单的显示, 当用户输入4 时，就退出该程序  

走代码:

```go
package main

import (
	"fmt"
)

func main() {
	//声明一个变量，保存接收用户输入的选项
	key := ""
	//声明一个变量，控制是否退出for
	loop := true
	//显示这个主菜单
	for {
		fmt.Println("------------------家庭收支记账软件----------------")
		fmt.Println("                  1 收支明细")
		fmt.Println("                  2 登记收入")
		fmt.Println("                  3 登记支出")
		fmt.Println("                  4 退出软件")
		fmt.Print("请选择(1-4): ")
		fmt.Scanln(&key)

		switch key {
		case "1":
			fmt.Println("-----------------当前收支明细记录-----------------")
		case "2":
		case "3":
			fmt.Println("登记支出..")
		case "4":
			loop = false
		default:
			fmt.Println("请输入正确的选项..")
		}

		if !loop {
			break
		}
	}
	fmt.Println("你退出家庭记账软件的使用...")
}
```

- 功能2:完成可以显示明细和登记收入的功能  

思路分析：  
1. 因为需要显示明细，我们定义一个变量details string 来记录  
2. 还需要定义变量来记录余额(balance)、每次收支的金额(money), 每次收支的说明(note)  

走代码：

增加了必要的变量：

```go
	//定义账户的余额
	balance := 10000.0
	//每次收支的金额
	money := 0.0
	//每次收支的说明
	note := ""
	//收支的详情使用字符串来记录
	//当有收支时，只需要对details 进行拼接处理即可
	details := "收支\t账户金额\t收支金额\t说    明"
```

增加了登记收入的处理：

```go
		switch key {
		case "1":
			fmt.Println("-----------------当前收支明细记录-----------------")
			fmt.Println(details)
		case "2":
			fmt.Println("本次收入金额:")
			fmt.Scanln(&money)
			balance += money // 修改账户余额
			fmt.Println("本次收入说明:")
			fmt.Scanln(&note)
			//将这个收入情况，拼接到details变量
			//收入	11000		1000		有人发红包
			details += fmt.Sprintf("\n收入\t%v\t%v\t%v", balance, money, note)
		case "3":
			fmt.Println("登记支出..")
		case "4":
			loop = false
		default:
			fmt.Println("请输入正确的选项..")
		}
```

- 功能3:完成了登记支出的功能  
思路分析：  
登记支出的功能和登录收入的功能类似，做些修改即可  
走代码：

```go
		case "3":
			fmt.Println("本次支出金额:")
			fmt.Scanln(&money)
			//这里需要做一个必要的判断
			if money > balance {
				fmt.Println("余额的金额不足")
				break
			}
			balance -= money
			fmt.Println("本次支出说明:")
			fmt.Scanln(&note)
			details += fmt.Sprintf("\n支出\t%v\t%v\t%v", balance, money, note)
		case "4":
			loop = false
		default:
			fmt.Println("请输入正确的选项..")
```

### 12.4.2 项目代码实现改进

1. 用户输入4 退出时，给出提示"你确定要退出吗? y/n"，必须输入正确的y/n ，否则循环输入指  
令，直到输入y 或者n

```go
		case "4":
			fmt.Println("你确定要退出吗? y/n")
			choice := ""
			for {

				fmt.Scanln(&choice)
				if choice == "y" || choice == "n" {
					break
				}
				fmt.Println("你的输入有误，请重新输入 y/n")
			}

			if choice == "y" {
				loop = false
			}
```

2. 当没有任何收支明细时，提示"当前没有收支明细... 来一笔吧!"

增加变量，记录是否有收支行为：

```go
	//定义个变量, 记录是否有收支的行为
	flag := false
```

显示明细时根据 `flag` 判断：

```go
		case "1":
			fmt.Println("-----------------当前收支明细记录-----------------")
			if flag {
				fmt.Println(details)
			} else {
				fmt.Println("当前没有收支明细... 来一笔吧!")
			}
```

登记收入/支出成功后设置 `flag = true`。

3. 在支出时，判断余额是否够，并给出相应的提示

```go
case "3":
    fmt.Println("本次支出金额：")
    fmt.Scanln(&money)
    //这里需要做一个必要的判断
    if money > balance {
        fmt.Println("余额的金额不足")
        break
    }
    balance -= money
    fmt.Println("本次支出说明：")
    fmt.Scanln(&note)
    details += fmt.Sprintf("\n支出\t%v\t%v\t%v", balance, money, note)
    flag = true

```

4. 将面向过程的代码修改成面向对象的方法，编写myFamilyAccount.go ，并使用testMyFamilyAccount.go 去完成测试  
思路分析：  
	把记账软件的功能，封装到一个结构体中，然后调用该结构体的方法，来实现记账，显示明细。结  
	构体的名字FamilyAccount .  
	在通过在main 方法中，创建一个结构体FamilyAccount 实例，实现记账即可.  
代码实现:  
	代码不需要重写，只需要重写组织一下.  

familyaccount/main/main.go

```go
package main

import (
	"fmt"
	"go_code/familyaccount/utils"
)

func main() {
	fmt.Println("这个是面向对象的方式完成~~")
	utils.NewFamilyAccount().MainMenu() //思路非常清晰
}
```

familyaccount/utils/familyAccount.go

```go
package utils

import (
	"fmt"
)

type FamilyAccount struct {
	//声明必须的字段.
	//声明一个字段，保存接收用户输入的选项
	key string
	//声明一个字段，控制是否退出for
	loop bool
	//定义账户的余额
	balance float64
	//每次收支的金额
	money float64
	//每次收支的说明
	note string
	//定义个字段，记录是否有收支的行为
	flag bool
	//收支的详情使用字符串来记录
	//当有收支时，只需要对details 进行拼接处理即可
	details string
}

//编写一个工厂模式的构造方法，返回一个*FamilyAccount 实例
func NewFamilyAccount() *FamilyAccount {
	return &FamilyAccount{
		key:     "",
		loop:    true,
		balance: 10000.0,
		money:   0.0,
		note:    "",
		flag:    false,
		details: "收支\t账户金额\t收支金额\t说    明",
	}
}

//将显示明细写成一个方法
func (this *FamilyAccount) showDetails() {
	fmt.Println("-----------------当前收支明细记录-----------------")
	if this.flag {
		fmt.Println(this.details)
	} else {
		fmt.Println("当前没有收支明细... 来一笔吧!")
	}
}

//将登记收入写成一个方法，和*FamilyAccount 绑定
func (this *FamilyAccount) income() {
	fmt.Println("本次收入金额:")
	fmt.Scanln(&this.money)
	this.balance += this.money // 修改账户余额
	fmt.Println("本次收入说明:")
	fmt.Scanln(&this.note)
	//将这个收入情况，拼接到details 变量
	//收入	11000	1000	有人发红包
	this.details += fmt.Sprintf("\n收入\t%v\t%v\t%v", this.balance, this.money, this.note)
	this.flag = true
}

//将登记支出写成一个方法，和*FamilyAccount 绑定
func (this *FamilyAccount) pay() {
	fmt.Println("本次支出金额:")
	fmt.Scanln(&this.money)
	//这里需要做一个必要的判断
	if this.money > this.balance {
		fmt.Println("余额的金额不足")
		return
	}
	this.balance -= this.money
	fmt.Println("本次支出说明:")
	fmt.Scanln(&this.note)
	this.details += fmt.Sprintf("\n支出\t%v\t%v\t%v", this.balance, this.money, this.note)
	this.flag = true
}

//将退出系统写成一个方法,和*FamilyAccount 绑定
func (this *FamilyAccount) exit() {
	fmt.Println("你确定要退出吗? y/n")
	choice := ""
	for {
		fmt.Scanln(&choice)
		if choice == "y" || choice == "n" {
			break
		}
		fmt.Println("你的输入有误，请重新输入 y/n")
	}
	if choice == "y" {
		this.loop = false
	}
}

//给该结构体绑定相应的方法
//显示主菜单
func (this *FamilyAccount) MainMenu() {
	for {
		fmt.Println("\n-----------------家庭收支记账软件-----------------")
		fmt.Println("                  1 收支明细")
		fmt.Println("                  2 登记收入")
		fmt.Println("                  3 登记支出")
		fmt.Println("                  4 退出软件")
		fmt.Print("请选择(1-4)：")
		fmt.Scanln(&this.key)
		switch this.key {
		case "1":
			this.showDetails()
		case "2":
			this.income()
		case "3":
			this.pay()
		case "4":
			this.exit()
		default:
			fmt.Println("请输入正确的选项..")
		}
		if !this.loop {
			break
		}
	}
}
```

### 12.4.3 对项目的扩展功能的练习

1. 对上面的项目完成一个转账功能  
2. 在使用该软件前，有一个登录功能，只有输入正确的用户名和密码才能操作.
