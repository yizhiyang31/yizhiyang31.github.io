---
title: 第 6 章 函数、包和错误处理
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 6 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 6.1 为什么需要函数

### 6.1.1 请大家完成这样一个需求:

输入两个数,再输入一个运算符(+,-,*,/)，得到结果.。

### 6.1.2 使用传统的方法解决

- **走代码**

```go
func main() {

	//请大家完成这样一个需求：
	//输入两个数,再输入一个运算符(+,-,*,/)，得到结果.。

	//分析思路....
	var n1 float64 = 1.2
	var n2 float64 = 2.3
	var operator byte = '-'
	var res float64
	switch operator {
	case '+':
		res = n1 + n2
	case '-':
		res = n1 - n2
	case '*':
		res = n1 * n2
	case '/':
		res = n1 / n2
	default:
		fmt.Println("操作符错误...")
	}
	fmt.Println("res=", res)
}
```

- **分析一下上面代码问题**  

1) 上面的写法是可以完成功能, 但是代码冗余  
2) 同时不利于代码维护  
3) 函数可以解决这个问题

## 6.2 函数的基本概念

- 为完成某一功能的程序指令(语句)的集合,称为函数。  
- 在Go 中,函数分为: 自定义函数、系统函数(查看Go 编程手册)

## 6.3 函数的基本语法

```go
func 函数名(形参列表)(返回值列表){
    执行语句...
    return 返回值列表
}
```

1. 形参列表：表示函数的输入
2. 函数中的语句：表示为了实现某一功能代码块
3. 函数可以有返回值，也可以没有

## 6.4 快速入门案例

使用函数解决前面的计算问题。  
```go
//将计算的功能，放到一个函数中，然后在需要使用，调用即可
func cal(n1 float64, n2 float64, operator byte) float64 {

	var res float64
	switch operator {
	case '+':
		res = n1 + n2
	case '-':
		res = n1 - n2
	case '*':
		res = n1 * n2
	case '/':
		res = n1 / n2
	default:
		fmt.Println("操作符错误...")
	}
	return res
}
```

```go
func main() {

	//请大家完成这样一个需求：
	//输入两个数,再输入一个运算符(+,-,*,/)，得到结果.。
	//分析思路....
	var n1 float64 = 1.2
	var n2 float64 = 2.3
	var operator byte = '+'
	result := cal(n1, n2, operator)
	fmt.Println("result=", result)
}
```

## 6.5 包的引出

1) 在实际的开发中，我们往往需要在不同的文件中，去调用其它文件的定义的函数，比如main.go 中，去使用utils.go 文件中的函数，如何实现？-》包  
2) 现在有两个程序员共同开发一个Go 项目,程序员xiaoming 希望定义函数Cal ,程序员xiaoqiang 也想定义函数也叫Cal。两个程序员为此还吵了起来,怎么办? -》包

## 6.6 包的原理图

包的本质实际上就是创建不同的文件夹，来存放程序文件。  
画图说明一下包的原理

```
src/
└── go_code/
    ├── oa/
    │   ├── db/
    │   ├── main/
    │   │   └── main.go
    │   └── utils/
```

```
main.go
├── 引入 utils.go 的 cal 函数
├── 引入 db.go 的 addData函数
│
└── func main(){
        //调用了 cal 函数 。。
        //调用 addData函数
    }
```

```
将 utils.go 放在 utils 包
utils.go // 专门用于定义常用函数，
          // 让其它文件来调用
func cal()......
func sayHello()...
```

```
将 db.go 放在 db包
db.go // 专门定义对数据库操作函数
addData() 函数
getConnect() 函数
func cal() ...
```

调用关系说明：

```
main.go ──引入──> utils 包 (utils.go)
   │                    │
   │                    └─ 提供 cal()、sayHello()
   │
   └──引入──> db 包 (db.go)
                    │
                    └─ 提供 addData()、getConnect()
```

即 main.go 通过 import 引入 utils 包和 db 包，然后分别以 `utils.cal()`、`db.addData()` 的形式调用它们提供的函数。

## 6.7 包的基本概念

说明：go 的每一个文件都是属于一个包的，也就是说go 是以包的形式来管理文件和项目目录结构的

## 6.8 包的三大作用

- 区分相同名字的函数、变量等标识符  
- 当程序文件很多时,可以很好的管理项目  
- 控制函数、变量等访问范围，即作用域

## 6.9 包的相关说明

- 打包基本语法
package 包名  

- 引入包的基本语法
import "包的路径"

## 6.10 包使用的快速入门

包快速入门-Go 相互调用函数，我们将func Cal 定义到文件utils.go , 将utils.go 放到一个包中，当其它文件需要使用到utils.go 的方法时，可以import 该包，就可以使用了. 【为演示：新建项目目录结构】  
代码演示：

```
chapter06/
└── fundemo01/
    ├── main/
    │   └── main.go
    └── utils/
        └── utils.go
```

utils.go 文件

```go
package utils
import (
	"fmt"
)

//将计算的功能，放到一个函数中，然后在需要使用，调用即可
//为了让其它包的文件使用Cal函数，需要将c大小写类似其它语言的public
func Cal(n1 float64, n2 float64, operator byte) float64 {

	var res float64
	switch operator {
		case '+':
			res = n1 + n2
		case '-':
			res = n1 - n2
		case '*':
			res = n1 * n2
		case '/':
			res = n1 / n2
		default:
			fmt.Println("操作符号错误...")
	}
	return res
}
```

main.go 文件

```go
package main
import (
	"fmt"
	"go_code/chapter06/fundemo01/utils" //导入包
)

func main() {
	//请大家完成这样一个需求:
	//输入两个数,再输入一个运算符(+,-,*,/), 得到结果..
	//分析思路....
	var n1 float64 = 1.2
	var n2 float64 = 2.3
	var operator byte = '+'
	result := utils.Cal(n1, n2, operator) //调用函数 包名.函数名()
	fmt.Println("result=", result)
}
```

## 6.11 包使用的注意事项和细节讨论

1) 在给一个文件打包时，该包对应一个文件夹，比如这里的utils 文件夹对应的包名就是utils, 文件的包名通常和文件所在的文件夹名一致，一般为小写字母。  
2) 当一个文件要使用其它包函数或变量时，需要先引入对应的包  
	- 引入方式1：import"包名"  
	- 引入方式2：

```go
import (
	"包名"
)
```

- package 指令在文件第一行，然后是import 指令。  
- 在import 包时，路径从$GOPATH 的src 下开始，不用带src , 编译器会自动从src 下开始引入

3) 为了让其它包的文件，可以访问到本包的函数，则该函数名的首字母需要大写，类似其它语言的public ,这样才能跨包访问。比如utils.go 的

```go
func Cal(n1 int, n2 int, operator string) { // Cal大写
	result := 0
	switch operator {
		case "+":
			result = n1 + n2
		case "-":
			// ...
	}
}
```

4) 在访问其它包函数，变量时，其语法是包名.函数名，比如这里的main.go 文件中

```go
utils.Cal(90, 80, "+")
utils.Cal(90, 80, "-")
```

5) 如果包名较长，Go 支持给包取别名，注意细节：取别名后，原来的包名就不能使用了

```go
package main

import (
	"fmt"
	util "go_code/chapter06/fundemo01/utils"
)
```
说明: 如果给包取了别名，则需要使用别名来访问该包的函数和变量。  

6) 在同一包下，不能有相同的函数名（也不能有相同的全局变量名），否则报重复定义  
7) 如果你要编译成一个可执行程序文件，就需要将这个包声明为main , 即package main .这个就是一个语法规范，如果你是写一个库，包名可以自定义

**目录结构**

```
PROJECT/
├── src/
│   ├── github.com/
│   └── go_code/
│       ├── day01/
│       └── project/
│           ├── main/
│           │   └── testmain.go
│           ├── pkg/
│           │   ├── test01.go
│           │   └── test02.go
│           ├── test/
│           │   └── mytest.go
│           └── utils/
│               ├── myutils.go
│               └── mytool2.go
└── bin/
```

说明：  
1) 演示一个案例，项目的目录如上图  
2) 编译的指令，在项目目录下，编译路径不需要带 src，编译器会自动带

```
D:\goproject>go build go_code/project/main
```

3) 编译时需编译 main 包所在的文件夹  
4) 项目的目录结构最好按照规范来组织  
5) 编译后生成一个有默认名的可执行文件，在 $GOPATH 目录下，可以指定名字和目录，比如：放在 bin 目录下

```
D:\goproject>go build -o bin/my.exe go_code/project/main
```

## 6.12 函数的调用机制

### 6.12.1 通俗易懂的方式的理解

拉登同志给特工小组下达命令：去炸美国白宫，特工小组返回结果。  
程序员调用方法：给方法必要的输入，方法返回结果。

```
程序员 ──调用方法──> 方法
程序员 <──返回结果── 方法
```

### 6.12.2 函数-调用过程

介绍：为了让大家更好的理解函数调用过程, 看两个案例，并画出示意图，这个很重要  
1) 传入一个数+1

```go
//一个函数 test
func test(n1 int) {

	n1 = n1 + 1
	fmt.Println("test() n1=", n1) //输出结果= ?
}

func main() {

	n1 := 10
	//调用test
	test(n1)
	fmt.Println("main() n1=", n1) //输出结果= ?
}
```

内存示意图（栈区与代码区）：

```
栈区（基本数据类型一般分配到栈区，编译器存在一个逃逸分析）
├── test 栈区
│   └── n1 = {11}
└── main 栈区
    └── n1 = {10}

堆区（引用数据类型一般分配到堆区，编译器存在一个逃逸分析）
（此案例中未使用到堆区）

代码区（代码存放到这）
```

对上图说明  
	(1) 在调用一个函数时，会给该函数分配一个新的空间，编译器会通过自身的处理让这个新的空间和其它的栈的空间区分开来  
	(2) 在每个函数对应的栈中，数据空间是独立的，不会混淆  
	(3) 当一个函数调用完毕(执行完毕)后，程序会销毁这个函数对应的栈空间。  

终端输出界面：

```
test() n1= 11
main() n1= 10
```

2) 计算两个数,并返回

```go
package main

import (
	"fmt"
)

// 一个函数 test
func test(n1 int) {

	n1 = n1 + 1
	fmt.Println("test() n1=", n1) //输出结果= ?
}

// 一个函数 getSum
func getSum(n1 int, n2 int) int {
	sum := n1 + n2
	fmt.Println("getSum sum = ", sum) // 30
	//当函数有return语句时，就是将结果返回给调用者
	//即谁调用我，就返回给谁
	return sum
}

func main() {

	n1 := 10
	//调用test
	test(n1)
	fmt.Println("main() n1=", n1) //输出结果= ?

	sum := getSum(10, 20)
	fmt.Println("main sum = ", sum) // 30
}
```

### 6.12.3 return 语句

- **基本语法和说明**

Go 函数支持返回多个值，这一点是其它编程语言没有的。[案例演示]

```go
func 函数名(形参列表) (返回值类型列表) {
	语句...
	return 返回值列表
}
```

1) 如果返回多个值时，在接收时，希望忽略某个返回值，则使用 _ 符号表示占位忽略  
2) 如果返回值只有一个，(返回值类型列表) 可以不写 ()

- **案例演示1** 
请编写要给函数，可以计算两个数的和和差，并返回结果。

```go
func main() {

	n1 := 10
	//调用test
	test(n1)
	fmt.Println("main() n1=", n1) //输出结果= ?

	sum := getSum(10, 20)
	fmt.Println("main sum = ", sum) // 30

	//调用getSumAndSub
	res1, res2 := getSumAndSub(1, 2) //res1 = 3 res2 = -1
	fmt.Printf("res1=%v res2=%v\n", res1, res2)
}
```

```go
//请编写要给函数，可以计算两个数的和与差，并返回结果
func getSumAndSub(n1 int, n2 int) (int, int) {
	sum := n1 + n2
	sub := n1 - n2
	return sum, sub
}
```

- **案例演示2**  
一个细节说明: 希望忽略某个返回值，则使用_ 符号表示占位忽略

```go
//希望忽略某个返回值，则使用 _ 符号表示占位忽略
_, res3 = getSumAndSub(3, 9)
fmt.Println("res3=", res3)
```

## 6.13 函数的递归调用

### 6.13.1 基本介绍

一个函数在函数体内又调用了本身，我们称为递归调用

### 6.13.2 递归调用快速入门

- 代码1

```go
package main

import (
	"fmt"
)

func test(n int) {
	if n > 2 {
		n--
		test(n)
	}
	fmt.Println("n=", n)
}

func main() {
	//看一段代码
	test(4) // ?通过分析来看下递归调用的特点
}
```

上面代码的分析图:

递归调用时，每次调用都会压入一个新的 test 栈，栈帧从下到上依次为：

```
main 栈
└── test(4)

test 栈（最上层，最先创建）
├── n = {4}
├── if n > 2 { }
└── fmt...

test 栈
├── n = {3}
├── if n > 2 {
│       n---  test(3)
└── fmt...

test 栈
├── n = {2}
├── if n > 2 { }
└── fmt...
```

说明：递归调用 `test(4)` 时，`n` 依次为 4 → 3 → 2，每层递归各自拥有独立的栈空间；当最内层 `test(2)` 满足 `n > 2` 不成立时不再递归，随后各层依次执行 `fmt.Println("n=", n)` 退出，输出为 `n= 2`、`n= 3`、`n= 4`。

- 代码2

```go
func test2(n int) {
	if n > 2 {
		n--
		test2(n)
	} else {
		fmt.Println("n=", n)
	}
}

func main() {

	//看一段代码
	//test(4) // ?通过分析来看下递归调用的特点
	test2(4) // ?通过分析来看下递归调用的特点
}
```

对上面代码分析的示意图：

递归调用时，各层栈帧与 `else` 分支的执行情况如下：

```
main 栈
└── test2(4)

test 栈
├── n = {3}
├── if n > 2 {
│       n---  test2(3)
└── else { fmt...... }        没有输出

test 栈
├── n = {3}
├── if n > 2 {
│       n---  test2(2)  }
└── else { fmt...... }        没有输出

test 栈
├── n = {2}
├── if n > 2 { }
└── else { fmt...... }        这个栈输出 2
```

说明：只有最内层 `test2(2)` 满足 `n > 2` 不成立，会进入 `else` 分支输出 `n= 2`；上面两层栈的 `else` 分支都没有输出。

### 6.13.3 递归调用的总结

函数递归需要遵守的重要原则:  
1) 执行一个函数时，就创建一个新的受保护的独立空间(新函数栈)  
2) 函数的局部变量是独立的，不会相互影响  
3) 递归必须向退出递归的条件逼近，否则就是无限递归，死龟了:)  
4) 当一个函数执行完毕，或者遇到return，就会返回，遵守谁调用，就将结果返回给谁，同时当  
函数执行完毕或者返回时，该函数本身也会被系统销毁

### 6.13.4 递归课堂练习题

- 题1：斐波那契数  
请使用递归的方式，求出斐波那契数1,1,2,3,5,8,13... 给你一个整数n，求出它的斐波那契数是多少？  

思路:  
1) 当n == 1 || n ==2 , 返回1  
2) 当n >= 2, 返回前面两个数的和f(n-1) + f(n-2)  

```go
/*
请使用递归的方式，求出斐波那契数1,1,2,3,5,8,13...
给你一个整数n，求出它的斐波那契数是多少？
*/
func fbn(n int) int {
	if n == 1 || n == 2 {
		return 1
	} else {
		return fbn(n-1) + fbn(n-2)
	}
}

func main() {
	res := fbn(3)
	//测试
	fmt.Println("res=", res)
	fmt.Println("res=", fbn(4)) // 3
	fmt.Println("res=", fbn(5)) // 5
	fmt.Println("res=", fbn(6)) // 8
}
```

- 题2：求函数值  
已知f(1)=3; f(n) = 2*f(n-1)+1; 请使用递归的思想编程，求出f(n)的值?  
思路:直接使用给出的表达式即可完成  

代码：

```go
package main

import (
	"fmt"
)

/*
题2：求函数值已知 f(1)=3; f(n) = 2*f(n-1)+1; 请使用递归的思想编程，求出 f(n)的值?
*/
func f(n int) int {
	if n == 1 {
		return 3
	} else {
		return 2*f(n-1) + 1
	}
}

func main() {

	//测试一下
	fmt.Println("f(1)=", f(1))
	fmt.Println("f(5)=", f(5))
}
```

- 练习题3  
题3：猴子吃桃子问题  
有一堆桃子，猴子第一天吃了其中的一半，并再多吃了一个！以后每天猴子都吃其中的一半，然后再多吃一个。当到第十天时，想再吃时（还没吃），发现只有1 个桃子了。问题：最初共多少个桃子？  

思路分析：  
1) 第10 天只有一个桃子  
2) 第9 天有几个桃子=(第10 天桃子数量+ 1) * 2  
3) 规律: 第n 天的桃子数据peach(n) = (peach(n+1) + 1) * 2  

```go
package main

import (
	"fmt"
)

//题3: 猴子吃桃子问题?有一堆桃子, 猴子第一天吃了其中的一半,
//并再多吃了一个! 以后每天猴子都吃其中的一半, 然后再多吃一个。
//当到第十天时, 想再吃时(还没吃), 发现只有1个桃子了。问题: 最初共多少个桃子?

//思路分析

/*
1)第10天只有一个桃子
2)第9天有几个桃子  =  (第10天桃子数量 + 1) * 2
3)规律: 第n天的桃子数据  peach(n) = (peach(n+1) + 1) * 2

*/
//n 范围是 1 -- 10 之间
func peach(n int) int {
	if n > 10 || n < 1 {
		fmt.Println("输入的天数不对")
		return 0 //返回0表示没有得到正确数量
	}
	if n == 10 {
		return 1
	} else {
		return (peach(n+1) + 1) * 2
	}
}

func main() {

	fmt.Println("第1天桃子数量是=", peach(1)) //1534
}
```

## 6.14 函数使用的注意事项和细节讨论

1) 函数的形参列表可以是多个，返回值列表也可以是多个。  
2) 形参列表和返回值列表的数据类型可以是值类型和引用类型。  
3) 函数的命名遵循标识符命名规范，首字母不能是数字，首字母大写该函数可以被本包文件和其它包文件使用，类似public , 首字母小写，只能被本包文件使用，其它包文件不能使用，类似privat  
4) 函数中的变量是局部的，函数外不生效【案例说明】

```go
//函数中的变量是局部的，函数外不生效
func test() {
	//n1 是 test函数的局部变量，只能在test函数中使用
	var n1 int = 10
}

func main() {
	// 这里不能使用n1,因为n1是test函数的局部变量
	//fmt.Println("n1=", n1)
}
```

5) 基本数据类型和数组默认都是值传递的，即进行值拷贝。在函数内修改，不会影响到原来的值。

```go
func test02(n1 int) {

	n1 = n1 + 10
	fmt.Println("test02() n1= ", n1)
}

func main() {
	num := 20
	test02(num)
	fmt.Println("main() num= ", num)
}
```

6) 如果希望函数内的变量能修改函数外的变量(指的是默认以值传递的方式的数据类型)，可以传入变量的地址&，函数内以指针的方式操作变量。从效果上看类似引用。

```go
// n1 就是 *int 类型
func test03(n1 *int) {

	*n1 = *n1 + 10
	fmt.Println("test03() n1= ", *n1) // 30
}

func main() {
	// num := 20
	// test02(num)
	// fmt.Println("main() num= ", num)

	num := 20
	test03(&num)
	fmt.Println("main() num= ", num) // 30
}
```

内存示意图：

```
内存
├── test03栈
│   ├── 0xc042004030
│   ├── n1 ---> [ 0xc042010098 ]
│   └── fm.....
│                │
│                ▼
└── main栈
    ├── 0xc042010098
    └── num  [ 30 ]
```

终端输出：

```
test03() n1= 30
main() num= 30
```

7) Go 函数不支持函数重载

```go
func test02(n1 int) {
	n1 = n1 + 10
	fmt.Println("test02() n1= ", n1)
}

func test02(n1 int, n2 int) {
}
```

说明：Golang 不支持传统的函数重载，会报函数重复定义。上面定义了两个同名 `test02` 函数（参数不同），第二个 `func test02(n1 int, n2 int)` 会导致编译错误。

8) 在Go 中，函数也是一种数据类型，可以赋值给一个变量，则该变量就是一个函数类型的变量了。通过该变量可以对函数调用

```go
//在Go中，函数也是一种数据类型，
//可以赋值给一个变量，则该变量就是一个函数类型的变量了。通过该变量可以对函数调用

func getSum(n1 int, n2 int) int {
	return n1 + n2
}
func main() {

	a := getSum
	fmt.Printf("a的类型%T, getSum类型是%T\n", a, getSum)

	res := a(10, 40) // 等价  res := getSum(10, 40)
	fmt.Println("res=", res)
}
```

9) 函数既然是一种数据类型，因此在Go 中，函数可以作为形参，并且调用

```go
//看案例
res2 := myFun(getSum, 50, 60)
fmt.Println("res2=", res2)

//函数既然是一种数据类型，因此在go中，函数可以作为形参，并且调用
func myFun(funvar func(int, int) int, num1 int, num2 int ) int {
	return funvar(num1, num2)
}
```

10) 为了简化数据类型定义，Go 支持自定义数据类型  
基本语法：type 自定义数据类型名数据类型//理解: 相当于一个别名  
案例：type myInt int// 这时myInt 就等价int 来使用了.  
案例：type mySumfunc (int, int) int// 这时mySum 就等价一个函数类型func (int, int) int  

举例说明自定义数据类型的使用:

```go
// 给int取了别名，在go中 myInt 和 int 虽然都是int类型，但是go认为myInt和int两个类型
type myInt int

var num1 myInt //
var num2 int
num1 = 40
num2 = int(num1) //各位，注意这里依然需要显示转换，go认为myInt和int两个类型
fmt.Println("num1=", num1, "num2=", num2)
```

说明：`myInt` 与 `int` 在 go 中被视为两个不同的类型，赋值时需要显式转换（`int(num1)`）。


```go
//再添加一个案例
//这时 myFun 就是 func(int, int) int类型
type myFunType func(int, int) int

//函数既然是一种数据类型，因此在Go中，函数可以作为形参，并且调用
func myFun2(funvar myFunType, num1 int, num2 int ) int {
	return funvar(num1, num2)
}

//看案例
res3 := myFun2(getSum, 500, 600)
fmt.Println("res3=", res3)
```

11) 支持对函数返回值命名

```go
//支持对函数返回值命名
func getSumAndSub(n1 int, n2 int) (sum int, sub int){
	sub = n1 - n2
	sum = n1 + n2
	return
}

//看案例
a1, b1 := getSumAndSub(1, 2)
fmt.Printf("a=%v b=%v\n", a1, b1)
```

12) 使用_ 标识符，忽略返回值

```go
func cal(n1 int, n2 int) (sum int, sub int) {
	sum = n1 + n2
	sub = n1 - n2
	return
}
func main() {
	res1, _ := cal(10, 20)
	fmt.Printf("res1=%d ", res1)
}
```

13) Go 支持可变参数

```go
//支持0到多个参数
func sum(args... int) sum int {
}

//支持1到多个参数
func sum(n1 int, args... int) sum int {
}
```

说明：  
(1) args 是 slice 切片，通过 args[index] 可以访问到各个值。  
(2) 案例演示：编写一个函数 sum , 可以求出 1到多个 int 的和

(3) 如果一个函数的形参列表中有可变参数，则可变参数需要放在形参列表最后。  
代码演示：

```go
//案例演示： 编写一个函数sum ,可以求出 1到多个int的和
//可以参数的使用
func sum(n1 int,args... int) int {
	sum := n1
	//遍历args
	for i := 0; i < len(args); i++ {
		sum += args[i]  //args[0] 表示取出args切片的第一个元素值，其它依次类推
	}
	return sum
}

//测试一下可变参数的使用
res4 := sum(10, 0, -1, 90, 10,100)
fmt.Println("res4=", res4)
```

## 6.15 函数的课堂练习

- 题1

```go
func sum(n1, n2 float32) float32 {
	fmt.Printf("n1 type = %T\n", n1)
	// n1 type = float32
	return n1 + n2
}

func main() {
	fmt.Println("sum=", sum(1, 2)) // sum = 3
	// 题1：代码有无错误，输出什么？
}
```

- 题2

```go
type mySum func (int, int) int

func sum(n1 int, n2 int) int {
	return n1 + n2
}

func sum2(n1, n2, n3 int) int {
	return n1 + n2
}

//使用type 自定义数据类型来简化定义
func myFunc(funcVar mySum, num1 int, num2 int) int {
	return funcVar(num1, num2)
}

func main() {
	a := sum
	b := sum2
	fmt.Println(myFunc(a, 1, 2))  //ok
	fmt.Println(myFunc(b, 1, 2))  //error
}
```

//题2：代码有无错误，为什么？  
`fmt.Println(myFunc(b, 1, 2))` 错误，原因是类型不匹配，因为不能把 `func sum2(n1, n2, n3 int) int` 赋给 `func (int, int) int`

- 题3:请编写一个函数swap(n1 *int, n2 *int) 可以交换n1 和n2 的值

```go
//请编写一个函数 swap(n1 *int, n2 *int) 可以交换 n1 和 n2 的值
func swap(n1 *int, n2 *int) {
	//定义一个临时变量
	t := *n1
	*n1 = *n2
	*n2 = t
}

func main() {

	a := 10
	b := 20
	swap(&a, &b) //传入的地址
	fmt.Printf("a=%v, b=%v", a, b)
}
```

## 6.16 init 函数

### 6.16.1 基本介绍

每一个源文件都可以包含一个init 函数，该函数会在main 函数执行前，被Go 运行框架调用，也  
就是说init 会在main 函数前被调用。

### 6.16.2 案例说明：

```go
package main

import (
	"fmt"
)

// init函数,通常可以在init函数中完成初始化工作
func init() {
	fmt.Println("init()...")
}

func main() {
	fmt.Println("main()...")
}
```

输出的结果是:

```
init()...
main()...
```

### 6.16.3 inti 函数的注意事项和细节

1) 如果一个文件同时包含全局变量定义，init 函数和main 函数，则执行的流程全局变量定义->init  
函数->main 函数

```go
package main

import (
	"fmt"
)

var age = test()

// 为了看到全局变量是先被初始化的，我们这里先写函数
func test() int {
	fmt.Println("test()") //1
	return 90
}

// init函数,通常可以在init函数中完成初始化工作
func init() {
	fmt.Println("init()...") //2
}

func main() {
	fmt.Println("main()...age=", age) //3
}
```

2) init 函数最主要的作用，就是完成一些初始化的工作，比如下面的案例

utils.go 文件：

```go
package utils
import "fmt"

//Age 和 Name 全局变量，我们需要在main.go 使用
//但是我们需要初始化Age 和 Name

//init 函数完成初始化工作
func init() {
	fmt.Println("utils 包的 init()...")
	Age = 100
	Name = "tom~"
}
```

说明：`init` 函数在 `main` 函数执行前被调用，因此可以利用它给包内的全局变量赋值完成初始化。

```go
package main

import (
	"fmt"
	//引入包
	"go_code/chapter06/funcinit/utils"
)

var age = test()

// 为了看到全局变量是先被初始化的，我们这里先写函数
func test() int {
	fmt.Println("test()") //1
	return 90
}

// init函数,通常可以在init函数中完成初始化工作
func init() {
	fmt.Println("init()...") //2
}

func main() {
	fmt.Println("main()...age=", age) //3
	fmt.Println("Age=", utils.Age, "Name=", utils.Name)
}
```

3) 细节说明: 面试题：案例如果main.go 和utils.go 都含有变量定义，init 函数时，执行的流程又是怎么样的呢？

```
main.go                          utils.go
┌──────────────────────┐        ┌──────────────────────┐
│ import(...)          │        │ 变量定义 【执行1】    │
│                      │◀──────▶│                      │
│ 变量定义 【执行3】    │        │ init函数 【执行2】    │
│                      │        │                      │
│ init函数 【执行4】    │        │                      │
│                      │        │                      │
│ main函数 【执行5】    │        │                      │
└──────────────────────┘        └──────────────────────┘
```

执行流程说明：  
1) utils.go 的变量定义 【执行1】  
2) utils.go 的 init函数 【执行2】  
3) main.go 的变量定义 【执行3】  
4) main.go 的 init函数 【执行4】  
5) main.go 的 main函数 【执行5】

即：被导入的包（utils.go）先完成变量定义和 init 函数，被导入方先执行；然后才是导入方（main.go）的变量定义、init 函数，最后才是 main 函数。

## 6.17 匿名函数

### 6.17.1 介绍

Go 支持匿名函数，匿名函数就是没有名字的函数，如果我们某个函数只是希望使用一次，可以考虑使用匿名函数，匿名函数也可以实现多次调用。

### 6.17.2 匿名函数使用方式1

在定义匿名函数时就直接调用，这种方式匿名函数只能调用一次。【案例演示】

```go
func main() {
	//在定义匿名函数时就直接调用，这种方式匿名函数只能调用一次

	//案例演示，求两个数的和，使用匿名函数的方式完成
	res1 := func(n1 int, n2 int) int {
		return n1 + n2
	}(10, 20)

	fmt.Println("res1=", res1)

}
```

### 6.17.3 匿名函数使用方式2

将匿名函数赋给一个变量(函数变量)，再通过该变量来调用匿名函数【案例演示】

```go
//将匿名函数func (n1 int, n2 int) int 赋给 a变量
// 则a 的数据类型就是函数类型，此时，我们可以通过a完成调用
a := func(n1 int, n2 int) int {
	return n1 - n2
}

res2 := a(10, 30)
fmt.Println("res2=", res2)
res3 := a(90, 30)
fmt.Println("res3=", res3)
```

### 6.17.4 全局匿名函数

如果将匿名函数赋给一个全局变量，那么这个匿名函数，就成为一个全局匿名函数，可以在程序  
有效。

```go
var (
	//fun1就是一个全局匿名函数
	Fun1 = func(n1 int, n2 int) int {
		return n1 * n2
	}
)
```

```go
//全局匿名函数的使用
res4 := Fun1(4, 9)
fmt.Println("res4=", res4)
```

## 6.18 闭包

### 6.18.1 介绍

基本介绍：闭包就是一个函数和与其相关的引用环境组合的一个整体(实体)

### 6.18.2 案例演示：

```go
//累加器
func AddUpper() func(int) int {
	var n int = 10
	return func(x int) int {
		n = n + x
		return n
	}
}

func main() {

	//使用前面的代码
	f := AddUpper()
	fmt.Println(f(1)) // 11
	fmt.Println(f(2)) // 13
	fmt.Println(f(3)) // 16

}
```

- 对上面代码的说明和总结  
1) AddUpper 是一个函数，返回的数据类型是fun (int) int  
2) 闭包的说明

```go
var n int = 10
return func(x int) int {
	n = n + x
	return n
}
```

返回的是一个匿名函数, 但是这个匿名函数引用到函数外的n ,因此这个匿名函数就和n 形成一  
个整体，构成闭包。  
3) 大家可以这样理解: 闭包是类, 函数是操作，n 是字段。函数和它使用到n 构成闭包。  
4) 当我们反复的调用f 函数时，因为n 是初始化一次，因此每调用一次就进行累计。  
5) 我们要搞清楚闭包的关键，就是要分析出返回的函数它使用(引用)到哪些变量，因为函数和它引  
用到的变量共同构成闭包。  
6) 对上面代码的一个修改，加深对闭包的理解

```go
//累加器
func AddUpper() func(int) int {
	var n int = 10
	var str = "hello"
	return func(x int) int {
		n = n + x
		str += string(36)        // => 36 = '$'
		fmt.Println("str=", str) // 1. str="hello$" 2. str="hello$$" 3. str="hello$$$"
		return n
	}
}

func main() {

	//使用前面的代码
	f := AddUpper()
	fmt.Println(f(1)) // 11
	fmt.Println(f(2)) // 13
	fmt.Println(f(3)) // 16

}
```

### 6.18.3 闭包的最佳实践

- 请编写一个程序，具体要求如下  
1) 编写一个函数makeSuffix(suffix string)可以接收一个文件后缀名(比如.jpg)，并返回一个闭包  
2) 调用闭包，可以传入一个文件名，如果该文件名没有指定的后缀(比如.jpg) ,则返回文件名.jpg , 如  
果已经有.jpg 后缀，则返回原文件名。  
3) 要求使用闭包的方式完成  
4) strings.HasSuffix , 该函数可以判断某个字符串是否有指定的后缀。  
代码：

```go
//
// 1)编写一个函数 makeSuffix(suffix string)  可以接收一个文件后缀名(比如.jpg)，并返回一个闭包
// 2)调用闭包，可以传入一个文件名，如果该文件名没有指定的后缀(比如.jpg) ,则返回 文件名.jpg，如
// 3)要求使用闭包的方式完成
// 4)strings.HasSuffix , 该函数可以判断某个字符串是否有指定的后缀。

func makeSuffix(suffix string) func(string) string {

	return func(name string) string {
		//如果 name 没有指定后缀，则加上，否则就返回原来的名字
		if !strings.HasSuffix(name, suffix) {
			return name + suffix
		}

		return name
	}
}
```

```go
//测试makeSuffix 的使用
// 返回一个闭包
f2 := makeSuffix(".jpg")
fmt.Println("文件名处理后=", f2("winter"))   // winter.jpg
fmt.Println("文件名处理后=", f2("bird.jpg")) // bird.jpg
```

- 上面代码的总结和说明:  
1) 返回的匿名函数和makeSuffix (suffix string) 的suffix 变量组合成一个闭包,因为返回的函数引用  
到suffix 这个变量  
2) 我们体会一下闭包的好处，如果使用传统的方法，也可以轻松实现这个功能，但是传统方法需要每  
次都传入后缀名，比如.jpg ,而闭包因为可以保留上次引用的某个值，所以我们传入一次就可以反复  
使用。大家可以仔细的体会一把！

## 6.19 函数的defer

### 6.19.1 为什么需要defer

在函数中，程序员经常需要创建资源(比如：数据库连接、文件句柄、锁等) ，为了在函数执行完  
毕后，及时的释放资源，Go 的设计者提供defer (延时机制)。

### 6.19.2 快速入门案例

```go
func sum(n1 int, n2 int) int {

	//当执行到defer时，暂时不执行，会将defer后面的语句压入到独立的栈(defer栈)
	//当函数执行完毕后，再从defer栈，按照先入后出的方式出栈，执行
	defer fmt.Println("ok1 n1=", n1) //defer 3. ok1 n1 = 10
	defer fmt.Println("ok2 n2=", n2) //defer 2. ok2 n2= 20
	//增加一句话
	n1++                         // n1 = 11
	n2++                         // n2 = 21
	res := n1 + n2               // res = 32
	fmt.Println("ok3 res=", res) // 1. ok3 res= 32
	return res

}

func main() {
	res := sum(10, 20)
	fmt.Println("res=", res) // 4. res= 32
}
```

执行后，输出的结果:

```
D:\goproject\src\go_code\chapter06\funcdefer>go run main.go
ok3 res= 32
ok2 n2= 20
ok1 n1= 10
res= 32
```

### 6.19.3 defer 的注意事项和细节

1) 当go 执行到一个defer 时，不会立即执行defer 后的语句，而是将defer 后的语句压入到一个栈  
中[我为了讲课方便，暂时称该栈为defer 栈], 然后继续执行函数下一个语句。  
2) 当函数执行完毕后，在从defer 栈中，依次从栈顶取出语句执行(注：遵守栈先入后出的机制)，  
所以同学们看到前面案例输出的顺序。  
3) 在defer 将语句放入到栈时，也会将相关的值拷贝同时入栈。请看一段代码：

```go
func sum(n1 int, n2 int) int {

	//当执行到defer时，暂时不执行，会将defer后面的语句压入到独立的栈(defer栈)
	//当函数执行完毕后，再从defer栈，按照先入后出的方式出栈，执行
	defer fmt.Println("ok1 n1=", n1) //defer 3. ok1 n1 = 10
	defer fmt.Println("ok2 n2=", n2) //defer 2. ok2 n2= 20
	//增加一句话
	n1++                         // n1 = 11
	n2++                         // n2 = 21
	res := n1 + n2               // res = 32
	fmt.Println("ok3 res=", res) // 1. ok3 res= 32
	return res

}

func main() {
	res := sum(10, 20)
	fmt.Println("res=", res) // 4. res= 32
}
```

上面代码输出的结果如下：

```
ok3 res= 32
ok2 n2= 20
ok1 n1= 10
res= 32
```

### 6.19.4 defer 的最佳实践

defer 最主要的价值是在，当函数执行完毕后，可以及时的释放函数创建的资源。看下模拟代码。。

```go
func test() {
	//关闭文件资源
	file = openFile(文件名)
	defer file.close()
	//其它代码
}

func test() {
	//释放数据库资源
	connect = openDatabase()
	defer connect.close()
	//其它代码
}
```

说明  
1) 在golang 编程中的通常做法是，创建资源后，比如(打开了文件，获取了数据库的链接，或者是  
锁资源)，可以执行defer file.Close() defer connect.Close()  
2) 在defer 后，可以继续使用创建资源.  
3) 当函数完毕后，系统会依次从defer 栈中，取出语句，关闭资源.  
4) 这种机制，非常简洁，程序员不用再为在什么时机关闭资源而烦心。

## 6.20 函数参数传递方式

### 6.20.1 基本介绍

我们在讲解函数注意事项和使用细节时，已经讲过值类型和引用类型了，这里我们再系统总结一  
下，因为这是重难点，值类型参数默认就是值传递，而引用类型参数默认就是引用传递。

### 6.20.2 两种传递方式

1) 值传递  
2) 引用传递  
其实，不管是值传递还是引用传递，传递给函数的都是变量的副本，不同的是，值传递的是值的  
拷贝，引用传递的是地址的拷贝，一般来说，地址拷贝效率高，因为数据量小，而值拷贝决定拷贝的  
数据大小，数据越大，效率越低。

### 6.20.3 值类型和引用类型

1) 值类型：基本数据类型int 系列, float 系列, bool, string 、数组和结构体struct  
2) 引用类型：指针、slice 切片、map、管道chan、interface 等都是引用类型

### 6.20.4 值传递和引用传递使用特点

1) 值传递特点：值类型（基本数据类型、数组、结构体）传递时复制一份副本，函数内修改不影响原值

```
调用函数前：
n1 = 10          n2 = 20

调用函数后（值传递，函数内修改的是副本）：
函数内 n1 = 20     函数内 n2 = 40
外部 n1 = 10       外部 n2 = 20     ← 值未改变
```

2) 引用传递特点：指针类型传递时复制的是地址，函数内通过指针修改会影响原值

```
调用函数前：
n1 = 10          n2 = 20

调用函数后（引用传递，通过地址修改）：
函数内 n1 = 20     函数内 n2 = 40
外部 n1 = 20       外部 n2 = 40     ← 值已改变
```

3) 如果希望函数内的变量能修改函数外的变量，可以传入变量的地址&，函数内以指针的方式操  
作变量。从效果上看类似引用。这个案例在前面详解函数使用注意事项的

```go
// n1 就是 *int 类型
func test03(n1 *int) {

	*n1 = *n1 + 10
	fmt.Println("test03() n1= ", *n1) // 30
}

func main() {
	// num := 20
	// test02(num)
	// fmt.Println("main() num= ", num)

	num := 20
	test03(&num)
	fmt.Println("main() num= ", num) // 30
}
```

内存示意图：

```
内存
├── test03栈
│   ├── 0xc042004030
│   ├── n1 ---> [ 0xc042010098 ]
│   └── fm.....
│                │
│                ▼
└── main栈
    ├── 0xc042010098
    └── num  [ 30 ]
```

终端输出：

```
test03() n1= 30
main() num= 30
```

## 6.21 变量作用域

1) 函数内部声明/定义的变量叫局部变量，作用域仅限于函数内部

```go
//函数
func test() {
	//age 和 Name的作用域就只在test函数内部
	age := 10
	Name := "tom~"
}

func main() {

}
```

说明：`age` 和 `Name` 在 `test` 函数内部声明，作用域仅限 `test` 函数内部，函数外部无法访问。

2) 函数外部声明/定义的变量叫全局变量，作用域在整个包都有效，如果其首字母为大写，则作用  
域在整个程序有效

```go
package main

import (
	"fmt"
)

// 函数外部声明/定义的变量叫全局变量，
// 作用域在整个包都有效，如果其首字母为大写，则作用域在整个程序有效
var age int = 50
var Name string = "jack~"

// 函数
func test() {
	//age 和 Name的作用域就只在test函数内部
	age := 10
	Name := "tom~"
	fmt.Println("age=", age)   // 10
	fmt.Println("Name=", Name) // tom~

}

func main() {

	fmt.Println("age=", age)   // 50
	fmt.Println("Name=", Name) // jack~
	test()
}
```

3) 如果变量是在一个代码块，比如for / if 中，那么这个变量的的作用域就在该代码块

```go
//如果变量是在一个代码块，比如 for / if 中，那么这个变量的的作用域就在该代码块
for i := 0; i <= 10; i++ {
	fmt.Println("i=", i)
}

var i int //局部变量
for i = 0; i <= 10; i++ {
	fmt.Println("i=", i)
}

fmt.Println("i=", i)
```

说明：`for i := 0; ...` 中的 `i` 是块级（局部）变量，作用域仅限于该 for 块内；而先用 `var i int` 声明的 `i` 是外层变量，for 块内对其赋值后，块外仍可访问。

### 6.21.1 变量作用域的课堂练习

```go
var name = "tom" //全局变量
func test01() {
	fmt.Println(name) // tom tom
}
func test02() { //编译器采用就近原则
	name := "jack"
	fmt.Println(name) // jack
}
func main() {
	fmt.Println(name) // tom
	test01()          //tom
	test02()          //jack
	test01()          //tom
}
```

输出的结果是: tom tom jack tom

思考：下面的代码输出什么内容？

```go
var Age int = 20 //ok
Name := "tom" // var Name string    Name = "tom"
func main() {
	fmt.Println("name", Name)
}
```

错误的原因，因为：  
`Name := "tom" 等价 var Name string`，而 `Name = "tom"` 赋值语句不能在函数体外，所以错

## 6.22 函数课堂练习(综合)

1) 函数可以没有返回值案例，编写一个函数,从终端输入一个整数打印出对应的金子塔  
分析思路：就是将原来写的打印金字塔的案例，使用函数的方式封装，在需要打印时，直接调用  
即可。

```go
//将打印金字塔的代码封装到函数中
func printPyramid(totalLevel int) {

	//i 表示层数
	for i := 1; i <= totalLevel; i++ {
		//在打印*前先打印空格
		for k := 1; k <= totalLevel-i; k++ {
			fmt.Print(" ")
		}

		//j 表示每层打印多少*
		for j := 1; j <= 2*i-1; j++ {
			fmt.Print("*")
		}
		fmt.Println()
	}
}

func main() {
	//调用printPyramid函数，就可以打印金字塔
	//从终端输入一个整数打印出对应的金字塔
	var n int
	fmt.Println("请输入打印金字塔的层数")
	fmt.Scanln(&n)
	printPyramid(n)
}
```

2) 编写一个函数,从终端输入一个整数(1—9),打印出对应的乘法表  
分析思路：就是将原来写的调用九九乘法表的案例，使用函数的方式封装，在需要打印时，直接调  
用即可  
代码：

```go
//编写一个函数调用九九乘法表

func printMulti(num int) {

	//打印出九九乘法表
	//i 表示层数
	for i := 1; i <= num; i++ {
		for j := 1; j <= i; j++ {
			fmt.Printf("%v * %v = %v \t", j, i, j*i)
		}
		fmt.Println()
	}
}

func main() {

	//从终端输入一个整数表示要打印的乘法表对应的数
	var num int
	fmt.Println("请输入九九乘法表的对应数")
	fmt.Scanln(&num)
	printMulti(num)
}
```

3) 编写函数,对给定的一个二维数组(3×3)转置，这个题讲数组的时候再完成

```
原数组        转置后
1 2 3        1 4 7
4 5 6   ──►  2 5 8
7 8 9        3 6 9
```

## 6.23 字符串常用的系统函数

说明：字符串在我们程序开发中，使用的是非常多的，常用的函数需要同学们掌握[带看手册或者  
官方编程指南]:  
1) 统计字符串的长度，按字节len(str)

```go
func main() {

	//统计字符串的长度，按字节 len(str)
	////golang的编码统一为utf-8 (ascii的字符(字母和数字) 占一个字节，汉字占用3个字节)
	str := "hello北"
	fmt.Println("str len=", len(str)) // 8
}
```

2) 字符串遍历，同时处理有中文的问题r := []rune(str)

```go
str2 := "hello北京"
// 字符串遍历，同时处理有中文的问题 r := []rune(str)
r := []rune(str2)
for i := 0; i < len(r); i++ {
	fmt.Printf("字符=%c\n", r[i])
}
```

3) 字符串转整数:n, err := strconv.Atoi("12")

```go
//字符串转整数： n, err := strconv.Atoi("12")
n, err := strconv.Atoi("hello")
if err != nil {
	fmt.Println("转换错误", err)
} else {
	fmt.Println("转成的结果是", n)
}
```

4) 整数转字符串str = strconv.Itoa(12345)

```go
//4)整数转字符串  str = strconv.Itoa(12345)
str = strconv.Itoa(12345)
fmt.Printf("str=%v, str=%T", str, str)
```

5) 字符串转[]byte:var bytes = []byte("hello go")

```go
//5)字符串 转 []byte:  var bytes = []byte("hello go")
var bytes = []byte("hello go")
fmt.Printf("bytes=%v\n", bytes)
```

6) []byte 转字符串: str = string([]byte{97, 98, 99})

```go
//6)[]byte 转 字符串: str = string([]byte{97, 98, 99})
str = string([]byte{97, 98, 99})
fmt.Printf("str=%v\n", str)
```

7) 10 进制转2, 8, 16 进制:str = strconv.FormatInt(123, 2) // 2-> 8 , 16

```go
//10)进制转 2，8，16进制： str = strconv.FormatInt(123, 2),返回对应的字符串
str = strconv.FormatInt(123, 2)
fmt.Printf("123对应的二进制是=%v\n", str)
str = strconv.FormatInt(123, 16)
fmt.Printf("123对应的16进制是=%v\n", str)
```

8) 查找子串是否在指定的字符串中: strings.Contains("seafood", "foo") //true

```go
//查找子串是否在指定的字符串中: strings.Contains("seafood", "foo") //tru
b := strings.Contains("seafood", "mary")
fmt.Printf("b=%v\n", b)
```

9) 统计一个字符串有几个指定的子串：strings.Count("ceheese", "e") //4

```go
//统计一个字符串有几个指定的子串： strings.Count("ceheese", "e") //4
num := strings.Count("ceheese", "e")
fmt.Printf("num=%v\n", num)
```

10) 不区分大小写的字符串比较(==是区分字母大小写的): fmt.Println(strings.EqualFold("abc",

"Abc")) // true

```go
//10)不区分大小写的字符串比较(==是区分字母大小写的): fmt.Println(strin
b = strings.EqualFold("abc", "Abc")
fmt.Printf("b=%v\n", b) //true

fmt.Println("结果", "abc" == "Abc") // false //区分字母大小写
```

11) 返回子串在字符串第一次出现的index 值，如果没有返回-1 : strings.Index("NLT_abc", "abc") // 4

```go
//11)返回子串在字符串第一次出现的index值，如果没有返回-1：
// strings.Index("NLT_abc", "abc") // 4
index := strings.Index("NLT_abcabcabc", "abc") // 4
fmt.Printf("index=%v\n", index)
```

12) 返回子串在字符串最后一次出现的index，如没有返回-1 : strings.LastIndex("go golang", "go")

```go
//12)返回子串在字符串最后一次出现的index，
// 如果没有返回-1： strings.LastIndex("go golang", "go")
index = strings.LastIndex("go golang", "go") //3
fmt.Printf("index=%v\n", index)
```

13) 将指定的子串替换成另外一个子串: strings.Replace("go go hello", "go", "go 语言", n) n 可以指  
定你希望替换几个，如果n=-1 表示全部替换

```go
//将指定的子串换成 另外一个字串: strings.Replace("go go hello", "go", "go语言", n)
//n可以指定你希望替换几个，如果n=-1表示全部替换

str2 = "go go hello"
str = strings.Replace(str2, "go", "北京", -1)
fmt.Printf("str=%v str2=%v\n", str, str2)
```

14) 按照指定的某个字符，为分割标识，将一个字符串拆分成字符串数组：

strings.Split("hello,wrold,ok", ",")

```go
//按照指定的某个字符，为分割标识，将一个字符串拆分成字符串数组:
// strings.Split("hello,wrold,ok", ",")
strArr := strings.Split("hello,wrold,ok", ",")
for i := 0; i < len(strArr); i++ {
	fmt.Printf("str[%v]=%v\n", i, strArr[i])
}
fmt.Printf("strArr=%v\n", strArr)
```

15) 将字符串的字母进行大小写的转换: strings.ToLower("Go") // go strings.ToUpper("Go") // GO

```go
//15)将字符串的字母进行大小写的转换:
//strings.ToLower("Go") // go strings.ToUpper("Go") // GO

str = "golang Hello"
str = strings.ToLower(str)
str = strings.ToUpper(str)
fmt.Printf("str=%v\n", str) //golang hello
```

16) 将字符串左右两边的空格去掉：strings.TrimSpace(" tn a lone gopher ntrn")

```go
//将字符串左右两边的空格去掉: strings.TrimSpace(" \t\n a lone gopher \n\t\r\n")
str = strings.TrimSpace(" \t\n a lone gopher \n\t\r\n")
fmt.Printf("str=%q\n", str)
```

17) 将字符串左右两边指定的字符去掉：strings.Trim("! hello! ", " !")// ["hello"] //将左右两边!  
和" "去掉

```go
//17)将字符串左右两边指定的字符去掉 :
// strings.Trim("! hello! ", " !")  // ["hello"] //将左右两边 ! 和 " "去掉
str = strings.Trim("! he!llo! ", " !")
fmt.Printf("str=%q\n", str)
```

18) 将字符串左边指定的字符去掉：strings.TrimLeft("! hello! ", " !")// ["hello"] //将左边! 和"  
"去掉  
19) 将字符串右边指定的字符去掉：strings.TrimRight("! hello! ", " !")// ["hello"] //将右边! 和"  
"去掉  
20) 判断字符串是否以指定的字符串开头: strings.HasPrefix("ftp://192.168.10.1", "ftp") // true

```go
//20)判断字符串是否以指定的字符串开头:
//strings.HasPrefix("ftp://192.168.10.1", "ftp") // true

b = strings.HasPrefix("ftp://192.168.10.1", "hsp") //true
fmt.Printf("b=%v\n", b)
```

21) 判断字符串是否以指定的字符串结束: strings.HasSuffix("NLT_abc.jpg", "abc") //false

## 6.24 时间和日期相关函数

### 6.24.1 基本的介绍

说明：在编程中，程序员会经常使用到日期相关的函数，比如：统计某段代码执行花费的时间等  
等。  
1) 时间和日期相关函数，需要导入time 包

```go
import "time"
```

time 包中常用的常量（文档：https://studygolang.com/pkgdoc -> time）：

```
const (
	Nanosecond  = 1
	Microsecond = 1000 * Nanosecond
	Millisecond = 1000 * Microsecond
	Second      = 1000 * Millisecond
	Minute      = 60 * Second
	Hour        = 60 * Minute
)
```

2) time.Time 类型，用于表示时间

```go
func main() {
	//看看日期和时间相关函数和方法使用
	//1. 获取当前时间
	now := time.Now()
	fmt.Printf("now=%v now type=%T", now, now)
}
```

输出的结果:

```
now=2020-12-16 15:57:23.531915 +0800 CST now type=time.Time
```

3) 如何获取到其它的日期信息

```go
package main

import (
	"fmt"
	"time"
)

func main() {
	//看看日期和时间相关函数和方法使用
	//1. 获取当前时间
	now := time.Now()
	fmt.Printf("now=%v now type=%T\n", now, now)

	//2.通过now可以获取到年月日，时分秒
	fmt.Printf("年=%v\n", now.Year())
	fmt.Printf("月=%v\n", now.Month())
	fmt.Printf("月=%v\n", int(now.Month()))
	fmt.Printf("日=%v\n", now.Day())
	fmt.Printf("时=%v\n", now.Hour())
	fmt.Printf("分=%v\n", now.Minute())
	fmt.Printf("秒=%v\n", now.Second())
}
```

4) 格式化日期时间  
方式1: 就是使用Printf 或者SPrintf

```go
//Printf 和 SPrintf 的区别
fmt.Printf("now=%v now type=%T\n", now, now)
nowMonth, nowDay, nowYear := now.Date()
nowHour, nowMinute, nowSecond := now.Clock()
fmt.Printf("now=%v nowMonth=%v nowDay=%v nowYear=%v nowHour=%v nowMinute=%v nowSecond=%v\n",
	now, nowMonth, nowDay, nowYear, nowHour, nowMinute, nowSecond)
```

说明：`Printf` 直接输出到控制台，`SPrintf` 会返回格式化后的字符串。

方式二: 使用time.Format() 方法完成:

```go
//格式化日期时间的第二种方式
fmt.Printf(now.Format("2006-01-02 15:04:05"))
fmt.Println()
fmt.Printf(now.Format("2006-01-02"))
fmt.Println()
fmt.Printf(now.Format("15:04:05"))
fmt.Println()
```

对上面代码的说明:  
"2006/01/02 15:04:05"这个字符串的各个数字是固定的，必须是这样写。  
"2006/01/02 15:04:05"这个字符串各个数字可以自由的组合，这样可以按程序需求来返回时间  
和日期  
5) 时间的常量

```go
const (
	NanosecondDuration = 1                  //纳秒
	Microsecond        = 1000 * Nanosecond  //微秒
	Millisecond        = 1000 * Microsecond //毫秒
	Second             = 1000 * Millisecond //秒
	Minute             = 60 * Second        //分钟
	Hour               = 60 * Minute        //小时
)
```

常量的作用:在程序中可用于获取指定时间单位的时间，比如想得到100 毫秒  
100 * time. Millisecond  
6) 结合Sleep 来使用一下时间常量

```go
//演示: 使用 time.Sleep
func main() {
	//让goroutine阻塞1秒
	time.Sleep(time.Second)
	fmt.Println("我休眠了一秒")
}
```

7) time 的Unix 和UnixNano 的方法

**func (Time) Unix**

```go
func (t Time) Unix() int64
```

Unix 标表示为 Unix 时间，即从时间点 January 1, 1970 UTC 到时间点所经过的时间（单位秒）。

**func (Time) UnixNano**

```go
func (t Time) UnixNano() int64
```

UnixNano 将表示为 Unix 时间，即从时间点 January 1, 1970 UTC 到时间点所经过的时间（单位纳秒）。如果纳秒为单位的时间超出了 int64 表示的范围， 结果是未定义的。注意这就意味着 UnixNano 方法的 结果是未定义的。

```go
//Unix和UnixNano的使用
fmt.Printf("unix时间戳=%v unixnano时间戳=%v\n", now.Unix(), now.UnixNano())
```

得到的结果是：

```
2018
unix时间戳=1527584269 unixnano时间戳=1527584269975756200
```

### 6.24.2 时间和日期的课堂练习

编写一段代码来统计函数test03 执行的时间

```go
package main

import (
	"fmt"
	"strconv"
	"time"
)

func test03() {

	str := ""
	for i := 0; i < 100000; i++ {
		str += "hello" + strconv.Itoa(i)
	}
}

func main() {
	//在执行test03前，先获取到当前的unix时间戳
	start := time.Now().Unix()
	test03()
	end := time.Now().Unix()
	fmt.Printf("执行test03()耗费时间为%v秒\n", end-start)
}
```

## 6.25 内置函数

### 6.25.1 说明：

Golang 设计者为了编程方便，提供了一些函数，这些函数可以直接使用，我们称为Go 的内置函  
数。文档：https://studygolang.com/pkgdoc -> builtin  
1) len：用来求长度，比如string、array、slice、map、channel  
2) new：用来分配内存，主要用来分配值类型，比如int、float32,struct...返回的是指针  
举例说明new 的使用：

```go
func main() {

	num1 := 100
	fmt.Printf("num1的类型%T , num1的值=%v , num1的地址%v\n", num1, num1, &num1)

	num2 := new(int) // *int
	//num2的类型%T => *int
	//num2的值 = 地址 0xc04204c098 （这个地址是系统分配）
	//num2的地址%v = 地址 0xc04206a020 （这个地址是系统分配）
	//num2指向的值 = 100
	*num2 = 100
	fmt.Printf("num2的类型%T , num2的值=%v , num2的地址%v\n num2这个指针，指向的值=%v",
		num2, num2, &num2, *num2)
}
```

上面代码对应的内存分析图：

```
内存图
├── num1 ──> 0xc04204c080
│            ┌─────────┐
│            │   100   │
│            └─────────┘
│            地址 0xc0420100e0
│
└── num2 ──> 0xc042004030
             ┌─────────┐
             │ 0xc0420100e0 │ ──> ┌─────────┐
             └─────────┘      │   100   │
                              └─────────┘
```

说明：`num1` 是普通整型变量，其值 `100` 直接存放在 `0xc04204c080` 指向的内存中；`num2` 是 `*int` 指针，它自身的值是地址 `0xc042004030`，该地址处存放的内容才是指向 `100` 的地址 `0xc0420100e0`（即二级指针）。

3) make：用来分配内存，主要用来分配引用类型，比如channel、map、slice。这个我们后面讲解。

## 6.26 错误处理

### 6.26.1 看一段代码，因此错误处理

```go
package main

import (
	"fmt"
)

func test() {
	num1 := 10
	num2 := 0
	res := num1 / num2
	fmt.Println("res=", res)
}

func main() {
	//测试
	test()
	fmt.Println("main()下面的代码...")
}
```

对上面代码的总结  
1) 在默认情况下，当发生错误后(panic) ,程序就会退出（崩溃.）  
2) 如果我们希望：当发生错误后，可以捕获到错误，并进行处理，保证程序可以继续执行。还可  
以在捕获到错误后，给管理员一个提示(邮件,短信。。。）  
3) 这里引出我们要将的错误处理机制

### 6.26.2 基本说明

1) Go 语言追求简洁优雅，所以，Go 语言不支持传统的try…catch…finally 这种处理。  
2) Go 中引入的处理方式为：defer, panic, recover  
3) 这几个异常的使用场景可以这么简单描述：Go 中可以抛出一个panic 的异常，然后在defer 中  
通过recover 捕获这个异常，然后正常处理

### 6.26.3 使用defer+recover 来处理错误

```go
package main

import (
	"fmt"
	"time"
)

func test() {
	//使用defer + recover 来捕获和处理异常
	defer func() {
		err := recover() // recover()内置函数，可以捕获到异常
		if err != nil {  // 说明捕获到错误
			fmt.Println("err=", err)
		}
	}()
	num1 := 10
	num2 := 0
	res := num1 / num2
	fmt.Println("res=", res)
}

func main() {

	//测试
	test()
	for {
		fmt.Println("main()下面的代码...")
		time.Sleep(time.Second)
	}

}
```

### 6.26.4 错误处理的好处

进行错误处理后，程序不会轻易挂掉，如果加入预警代码，就可以让程序更加的健壮。看一个  
案例演示：

```go
func test() {
	//使用defer + recover 来捕获和处理异常
	defer func() {
		err := recover() // recover()内置函数，可以捕获到异常
		if err != nil {  // 说明捕获到错误
			fmt.Println("err=", err)
			//这里就可以将错误信息发送给管理员...
			fmt.Println("发送邮件给admin@sohu.com~")
		}
	}()
	num1 := 10
	num2 := 0
	res := num1 / num2
	fmt.Println("res=", res)
}
```

### 6.26.5 自定义错误

### 6.26.6 自定义错误的介绍

Go 程序中，也支持自定义错误，使用errors.New 和panic 内置函数。  
1) errors.New("错误说明") , 会返回一个error 类型的值，表示一个错误  
2) panic 内置函数,接收一个interface{}类型的值（也就是任何值了）作为参数。可以接收error 类  
型的变量，输出错误信息，并退出程序.

### 6.26.7 案例说明

```go
//函数去读取以配置文件init.conf的信息
//如果文件名传入不正确，我们就返回一个自定义的错误
func readConf(name string) (err error) {
	if name == "config.ini" {
		//读取...
		return nil
	} else {
		//返回一个自定义错误
		return errors.New("读取文件错误...")
	}
}

func test02() {

	err := readConf("config2.ini")
	if err != nil {
		//如果读取文件发送错误，就输出这个错误，并终止程序
		panic(err)
	}

	fmt.Println("test02()继续执行....")
}
```

```go
func main() {

	//测试
	// test()
	// for {
	// 	fmt.Println("main()下面的代码...")
	// 	time.Sleep(time.Second)
	// }

	//测试自定义错误的使用
	test02()
	fmt.Println("main()下面的代码...")
}
```
