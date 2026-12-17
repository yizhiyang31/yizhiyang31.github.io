---
title: 第 2 章 GOLANG 的概述
excerpt: 第 2 章：Go 概述、GoLand 安装配置与快速入门。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 2.1 什么是程序

程序：为了让计算机执行某些操作或解决某个问题而编写的一系列有序指令的集合。
- 可以用"老板与秘书"来类比理解：老板依次下达口述、信函、传真等指令，秘书则逐条执行——程序就是这样一组要被执行的有序指令。画个图理解：

![图 1](./images/ch02-001.png)

## 2.2 Go 语言的诞生小故事

### 2.2.1 Go 语言的核心开发团队-三个大牛

- **Ken Thompson（肯·汤普森）**：1983 年图灵奖（Turing Award）和 1998 年美国国家技术奖（National Medal of Technology）得主。他与 Dennis Ritchie 是 Unix 的原创者。Thompson 也发明了后来衍生出 C 语言的 B 程序语言，同时也是 C 语言的主要发明人。2000 年……
- **Rob Pike（罗布·派克）**：曾是贝尔实验室（Bell Labs）的 Unix 团队和 Plan 9 操作系统计划的成员。他与 Thompson 共事多年，并共创出广泛使用的 UTF-8 字元编码。
- **Robert Griesemer**：曾协助制作 Java 的 HotSpot 编译器和 Chrome 浏览器的 JavaScript 引擎 V8。

### 2.2.2 Google 创造Golang 的原因

1. 计算机硬件技术更新频繁，性能提高很快。目前主流的编程语言发展明显落后于硬件，不能合理利用多核多 CPU 的优势提升软件系统性能。
2. 软件系统复杂度越来越高，维护成本越来越高，目前缺乏一个足够简洁高效的编程语言。【现有的编程语言：1. 风格不统一 2. 计算能力不够 3. 处理大并发不够好】
3. 企业运行维护很多 C/C++ 的项目，C/C++ 程序运行速度虽然很快，但是编译速度确很慢，同时还存在内存泄漏的一系列的困扰需要解决。

### 2.2.3 Golang 的发展历程

- 2007 年，谷歌工程师Rob Pike, Ken Thompson 和Robert Griesemer 开始设计一门全新的语言，这是  
Go 语言的最初原型。  
- 2009 年11 月10 日，Google 将Go 语言以开放源代码的方式向全球发布。  
- 2015 年8 月19 日，Go 1.5 版发布，本次更新中移除了”最后残余的C 代码”  
- 2017 年2 月17 日，Go 语言Go 1.8 版发布。  
- 2017 年8 月24 日，Go 语言Go 1.9 版发布。1.9.2 版本  
- 2018 年2 月16 日，Go 语言Go 1.10 版发布。

## 2.3 Golang 的语言的特点

- 简介：Go 语言保证了既能到达静态编译语言的安全和性能，又达到了动态语言开发维护的高效率，使用一个表达式来形容Go 语言：`Go = C + Python` , 说明Go 语言既有C 静态语言程  序的运行速度，又能达到Python 动态语言的快速开发。  

1) 从C 语言中继承了很多理念，包括表达式语法，控制结构，基础数据类型，调用参数传值，指针等等，也保留了和C 语言一样的编译执行方式及弱化的指针举一个案例(体验)：

```go
//go 语言的指针的使用特点(体验)
func testPtr(num *int) {
	*num = 20
}
```

2) 引入包的概念，用于组织程序结构，Go 语言的一个文件都要归属于一个包，而不能单独存在。

```go
package main // 一个go文件需要在一个包

import "fmt"

func sayOk() {
	// 输出一句话
	fmt.Println("ok")
}
```
3) 垃圾回收机制，内存自动回收，不需开发人员管理  
4) 天然并发(重要特点)  
	(1) 从语言层面支持并发，实现简单  
	(2) `goroutine`，轻量级线程，可实现大并发处理，高效利用多核。  
	(3) 基于CPS 并发模型(Communicating Sequential Processes )实现  
5) 吸收了管道通信机制，形成Go 语言特有的管道`channel` 通过管道`channel` , 可以实现不同的`goroute`之间的相互通信。  
6) 函数可以返回多个值。举例：
```go
//写一个函数，实现同时返回和，差
// go 函数支持返回多个值
func getSumAndSub(n1 int, n2 int) (int, int) {
	sum := n1 + n2 //go 语句后面不要带分号.
	sub := n1 - n2
	return sum, sub
}
```

7) 新的创新：比如切片`slice`、延时执行`defer`

## 2.4 GoLand 的安装与配置

本课程统一使用 JetBrains 公司的 **GoLand** 作为 Go 开发 IDE。GoLand 专为 Go 语言打造，开箱即用，自带智能提示、调试、测试、重构等能力，不需要再单独安装一堆插件。

### 2.4.1 GoLand 简介

- GoLand 是 JetBrains 出品的跨平台 IDE，支持 Windows、macOS、Linux。
- 相比普通文本编辑器，GoLand 更适合做项目开发：代码补全、跳转定义、断点调试、运行配置都更完整。
- 官网下载地址：[https://www.jetbrains.com/go/download/](https://www.jetbrains.com/go/download/)
- 中文帮助文档：[安装 GoLand](https://www.jetbrains.com/zh-cn/help/go/installation-guide.html)

系统要求（简要）：

| 项目 | 建议 |
| --- | --- |
| CPU | x86_64 或 arm64，建议 4 核及以上 |
| 内存 | 8 GB 及以上（IDE 大约需要 3 GB） |
| 磁盘 | 约 10 GB 可用空间 |
| 系统 | Windows 10/11，或较新的 macOS / Linux |

### 2.4.2 下载 GoLand

1. 打开官网下载页：[https://www.jetbrains.com/go/download/](https://www.jetbrains.com/go/download/)
2. 选择自己的操作系统（Windows / macOS / Linux）
3. 推荐两种安装方式：
   - **独立安装包**：直接下载 `.exe`（Windows）、`.dmg`（macOS）或 `.tar.gz`（Linux）
   - **JetBrains Toolbox**：先装 Toolbox，再在 Toolbox 里一键安装 / 升级 GoLand（方便管理多个 JetBrains 产品）

说明：GoLand 是商业 IDE，可先用试用期体验；有 JetBrains 账号/许可证时可登录激活。

### 2.4.3 Windows 下安装 GoLand

前期学习以 Windows 为主，安装步骤如下：

1. 下载 Windows 安装程序（通常是 `.exe`；ARM64 机器请选对应安装包）
2. 双击运行安装程序，按向导下一步即可
3. 安装路径建议不要包含中文或空格，例如：`D:\Programs\GoLand`
4. 安装选项中可勾选：
   - 创建桌面快捷方式
   - 添加到 `PATH`（可选）
   - 关联相关文件类型（可选）
5. 安装完成后，从「开始菜单」或桌面快捷方式启动 GoLand
6. 首次启动可按提示导入设置、选择 UI 主题，并登录 JetBrains 账号（也可稍后处理）

macOS / Linux 安装要点：

- **macOS**：下载 `.dmg`，挂载后把 GoLand 拖到「应用程序」文件夹
- **Linux**：解压 `.tar.gz` 到目标目录（如 `/opt`），进入 `bin` 目录运行 `./goland.sh`；也可用 Toolbox 安装

### 2.4.4 在 GoLand 中配置 Go SDK

要编译、运行、调试 Go 程序，还需要 **Go SDK**（Software Development Kit，软件开发工具包）。  
GoLand 可以直接帮你下载 SDK，也可以使用本机已安装的 SDK。

**方式一：在 GoLand 内下载 SDK（推荐）**

1. 打开设置：`Ctrl + Alt + S`（macOS 一般为 `⌘ ,`）
2. 进入 `Go` → `GOROOT`
3. 点击 `Add SDK` → `Download...`
4. 选择需要的 Go 版本，指定安装目录（路径不要有中文/空格）
5. 点击确定，等待下载解压完成

**方式二：使用本机已有 SDK**

1. 同样进入 `Go` → `GOROOT`
2. 点击 `Add SDK` → `Local...`
3. 选择本机 Go 安装目录（该目录下应同时包含 `bin` 和 `src`）
4. 确认后，GoLand 会自动识别版本

相关概念：

| 配置项 | 说明 |
| --- | --- |
| `GOROOT` | Go SDK 的安装根目录 |
| `GOPATH` | Go 工作区；Windows 默认多为 `%USERPROFILE%\go`，类 Unix 默认多为 `$HOME/go` |
| `Path` / `PATH` | 若要在终端任意目录使用 `go` 命令，需把 `GOROOT\bin` 加入系统 PATH |

可在设置里继续配置 `Go` → `GOPATH`（支持全局 / 项目 / 模块范围）。多数情况下保持默认即可。

验证：打开 GoLand 自带终端，执行：

```bash
go version
```

能输出版本信息，说明 SDK 已可用。

### 2.4.5 用 GoLand 写一个最小示例

1. `File` → `New` → `Project...`，选择 Go 项目类型
2. 确认 `GOROOT` 已指向可用 SDK，点击创建
3. 在项目中新建 `hello.go`，写入：

```go
package main

import "fmt"

func main() {
	fmt.Println("hello,world!")
}
```

4. 右键文件，选择 `Run 'go build hello.go'`，或点击运行按钮
5. 也可在终端中执行：

```bash
go run hello.go
```

看到输出 `hello,world!` 即表示开发环境搭建完成。

### 2.4.6 小结

- 本课程开发工具统一为 **GoLand**
- 安装顺序：安装 GoLand → 配置 / 下载 Go SDK → 新建项目并运行
- 前期学习主要在 Windows 下完成；GoLand 与 Go 程序在 macOS、Linux 上同样可用
- 实际项目中常见做法是：本机用 GoLand 开发，再把程序部署到 Linux 服务器

## 2.5 Go 语言快速开发入门

安装好 GoLand 并配置好 Go SDK 后，就可以开始写第一个程序了。下面既可用 GoLand 运行，也可在终端用 `go build` / `go run` 验证。

### 2.5.1 需求

要求开发一个`hello.go` 程序，可以输出"hello,world”

### 2.5.2 开发的步骤

1) 开发这个程序/项目时，go 的目录结构怎么处理.

```
.
├── gocode/
├── goproject/
│   └── src/
│       └── go_code/
│           ├── project01/
│           │   ├── main/
│           │   └── package/
│           └── project02/
```

2) 代码如下：

```go
//要求开发一个hello.go 程序，可以输出"hello,world"

package main
import "fmt"
func main() {
	fmt.Println("hello,world!")
}
```

对上面代码的说明  

- go 文件的后缀是`.go`
- `package main`  表示该hello.go 文件所在的包是main, 在go 中，每个文件都必须归属于一个包。
- `import "fmt"`  表示：引入一个包，包名fmt, 引入该包后，就可以使用fmt 包的函数，比如：`fmt.Println`
- `func main() { ... } `:`func` 是一个关键字，表示一个函数。`main` 是函数名，是一个主函数，即我们程序的入口。
- `fmt.Println("hello")`:表示调用`fmt` 包的函数`Println` 输出“hello,world” 

3) 通过`go build` 命令对该 go 文件进行编译，生成`.exe` 文件.

```bash
D:\goproject\src\go_code\project01\main>go build hello.go

D:\goproject\src\go_code\project01\main>dir
 驱动器 D 中的卷是 新加卷
 卷的序列号是 D2BD-BC9F

 D:\goproject\src\go_code\project01\main 的目录

05/05  16:01    <DIR>          .
05/05  16:01    <DIR>          ..
05/05  16:01            1,940,480 hello.exe
05/05  15:53              146 hello.go
               2 个文件         1,940,626 字节
               2 个目录 23,630,262,272 可用字节

D:\goproject\src\go_code\project01\main>
```

4) 运行hello.exe 文件即可

```bash
D:\goproject\src\go_code\project01\main>hello.exe
hello,world!
```

5) 注意：通过`go run` 命令可以直接运行`hello.go` 程序[类似执行一个脚本文件的形式]

```bash
D:\goproject\src\go_code\project01\main>go run hello.go
hello,world!
```

### 2.5.3 linux 下如何开发Go 程序

说明：linux 下开发go 和windows 开发基本是一样的。只是在运行可执行的程序时，是以`./文件名`方式  
演示: 在linux 下开发Go 程序。

```go
package main

import "fmt"

func main() {
	fmt.Println("hello,go")
}
```

编译和运行hello.go

```
atguigu@ubuntu:~/goproject/src/go_code/project01/main$ go build hello.go
atguigu@ubuntu:~/goproject/src/go_code/project01/main$ ls
hello  hello.go
```

```
atguigu@ubuntu:~/goproject/src/go_code/project01/main$ ./hello
hello,go
atguigu@ubuntu:~/goproject/src/go_code/project01/main$
```

也可以直接使用`go run hello.go` 方式运行

```bash
atguigu@ubuntu:~/goproject/src/go_code/project01/main$ go run hello.go
hello,go
atguigu@ubuntu:~/goproject/src/go_code/project01/main$
```

### 2.5.4 Mac 下如何开发Go 程序

- 说明：在mac 下开发go 程序和windows 基本一样。  
- 演示一下：如何在mac 下开发一个hello.go 程序  
- 源代码的编写：hello.go

目录结构：

```
goproject
└── src
    └── go_code
        └── project01
            └── main
                └── hello.go
```

代码：hello.go

```go
package main
import "fmt"

func main() {
	fmt.Println("hello,atguigu")
}
```

- 编译再运行，直接`go run` 来运行

```
atguiguideMac:~ atguigu$ cd goproject/src/go_code/project01/main/
atguiguideMac:main atguigu$ ls
hello.go
atguiguideMac:main atguigu$
atguiguideMac:main atguigu$ go build hello.go
atguiguideMac:main atguigu$ ls
hello		hello.go
atguiguideMac:main atguigu$ ./hello
hello,atguigu
atguiguideMac:main atguigu$
```

- 直接`go run` 来运行

```
atguiguideMac:main atguigu$ go run hello.go
hello,atguigu
atguiguideMac:main atguigu$
```

### 2.5.5 go 语言的快速入门的课堂练习
要求 Windows 下开发一个 `hi.go` 程序，可以输出 `"hello,world!"`（5min）。

### 2.5.6 Golang 执行流程分析

- 如果是对源码编译后，再执行，Go 的执行流程如下图

![图 14](./images/ch02-014.jpg)

- 如果我们是对源码直接执行go run 源码，Go 的执行流程如下图

![图 15](./images/ch02-015.jpg)

- 两种执行流程的方式区别  
1) 如果我们先编译生成了可执行文件，那么我们可以将该可执行文件拷贝到没有go 开发环境的机器上，仍然可以运行  
2) 如果我们是直接`go run` go 源代码，那么如果要在另外一个机器上这么运行，也需要go 开发环境，否则无法执行。  
3) 在编译时，编译器会将程序运行依赖的库文件包含在可执行文件中，所以，可执行文件变大了很多。

### 2.5.7 编译和运行说明

1) 有了go 源文件，通过编译器将其编译成机器可以识别的二进制码文件。  
2) 在该源文件目录下，通过`go build` 对`hello.go` 文件进行编译。可以指定生成的可执行文件名，在  
windows 下必须是`.exe` 后缀。

```text
D:\goproject\src\go_code\project01\main>go build -o myhello.exe hello.go
```

3) 如果程序没有错误，没有任何提示，会在当前目录下会出现一个可执行文件(windows 下是.exe Linux 下是一个可执行文件)，该文件是二进制码文件，也是可以执行的程序。  
4) 如果程序有错误，编译时，会在错误的那行报错。有助于程序员调试错误.

```text
D:\goproject\src\go_code\project01\main>go build hello.go
# command-line-arguments
.\hello.go:7:2: undefined: fmt.Println1
```

5) 运行有两种形式

Linux 下运行生成的可执行文件：

```text
atguigu@ubuntu:~/gocode$
atguigu@ubuntu:~/gocode$ ./hello
hello,world!
atguigu@ubuntu:~/gocode$
```

Windows 下运行生成的可执行文件：

```text
D:\programfiles\gocode>hello.exe
hello,world!
D:\programfiles\gocode>
```

- 直接运行生成的可执行Go程序，比如hello.exe
- 通过运行工具`go run` 对源代码文件进行运行。

### 2.5.8 Go 程序开发的注意事项

1) Go 源文件以`go` 为扩展名。  
2) Go 应用程序的执行入口是`main()` 函数。这个是和其它编程语言（比如java/c）  
3) Go 语言严格区分大小写。  
4) Go 方法由一条条语句构成，每个语句后不需要分号(Go 语言会在每行后自动加分号)，这也体现出Golang 的简洁性。  
5) Go 编译器是一行行进行编译的，因此我们一行就写一条语句，不能把多条语句写在同一个，否则报错

```go
package main
import "fmt"
func main() {
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello")
	fmt.Println("hello") fmt.Println("hello") ❌
}
```

6) go 语言定义的变量或者import 的包如果没有使用到，代码不能编译通过。

```go
package main
import "fmt"
func main() {
	fmt.Println("hello")
	//❌定义一个变量,如果你没有使用这个变量，就会编译通不过
	var num = 10
}
```

7) 大括号都是成对出现的，缺一不可。

## 2.6 Go 语言的转义字符(escape char)

说明:常用的转义字符有如下:  
1) `\t`：表示一个制表符，通常使用它可以排版。

```go
import "fmt" //fmt包中提供格式化，输出，输入的函数.
func main() {
	// 演示转义字符的使用 \t
	fmt.Println("tom\tjack")
}
```

2) `\n`：换行符  
3) `\\`：一个 `\`  
4) `\"`：一个 `"`  
5) `\r`：一个回车 `fmt.Println("天龙八部雪山飞狐\r 张飞")`  
6) 案例截图

```go
package main

import "fmt" //fmt包中提供格式化，输出，输入的函数.
func main() {
	// 演示转义字符的使用 \t
	fmt.Println("tom\tjack")

	fmt.Println("hello\nworld")
	fmt.Println("C:\\Users\\Administrator\\Desktop\\Go语言核心编程课程\\资料")
	fmt.Println("tom说\"i love you\"")
	// \r 回车,从当前行的最前面开始输出，覆盖掉以前内容
	fmt.Println("天龙八部雪山飞狐\r张飞厉害")
}
```

- 课堂练习
要求：请使用一句输出语句，达到输入如下图型的效果：

```text
姓名    年龄    籍贯    住址
john    12      河北    北京
```

```go
package main

import "fmt" //fmt 包中提供格式化，输出，输入的函数.
func main() {
	// 要求：要求：请使用一句输出语句，达到输入如下图形的效果
	fmt.Println("姓名\t 年龄\t 籍贯\t 地址\njohn\t20\t 河北\t 北京")
}
```

## 2.7 Golang 开发常见问题和解决方法

### 2.7.1 文件名或者路径错误

```text
D:\programfiles\gocode>go build hello100.go
CreateFile hello100.go: The system cannot find the file specified.
```

```text
D:\programfiles\gocode>go run hello100.go
CreateFile hello100.go: The system cannot find the file specified.
```

```text
D:\programfiles\gocode>hello02.exe
'hello02.exe' 不是内部或外部命令，也不是可运行的程序
或批处理文件。
```

- 解决方法：源文件名不存在或者写错，或者当前路径错误

### 2.7.2 小结和提示

学习编程最容易犯的错是语法错误。Go 要求你必须按照语法规则编写代码。如果你的程序违反了  语法规则，例如：忘记了大括号、引号，或者拼错了单词，Go 编译器都会报语法错误，要求：尝试着去看懂编译器会报告的错误信息。

```text
D:\goproject\src\go_code\chapter02\escapechar\pkg>go build exec01.go
# command-line-arguments
.\exec01.go:6:2: undefined: fmt.Println

D:\goproject\src\go_code\chapter02\escapechar\pkg>
```

错误说明：

- `.\exec01.go:6:2` 表示错误发生在 `exec01.go` 的第 6 行、第 2 列；图中的红字 `6: 表错误的行` 也是在提示这个出错位置。
- `undefined: fmt.Println` 表示编译器无法识别 `fmt.Println`，通常是因为没有引入 `fmt` 包，或者 `import` 写法有误。
- 在文件开头加上 `import "fmt"` 后重新编译即可。

## 2.8 注释(comment)

### 2.8.1 介绍注释

- 用于注解说明解释程序的文字就是注释，注释提高了代码的阅读性；  
- 注释是一个程序员必须要具有的良好编程习惯。将自己的思想通过注释先整理出来，再用代码去体现。

### 2.8.2 在Golang 中注释有两种形式

1) 行注释  
- 基本语法
```text
// 注释内容  
```
- 举例

```go
// 这是一个main函数，是程序入口
func main() {
	// 演示转义字符的使用 \t
	fmt.Println("tom\tjack")

	// 如果希望一次性注释 ctrl + / 第一次表示注释，第二次表示取消注释

	// fmt.Println("hello\nworld")
	// fmt.Println("C:\\Users\\Administrator\\Desktop\\Go语言核心编程课程\\资料")
	// fmt.Println("tom说\"i love you\"")

	// \r 回车,从当前行的最前面开始输出，覆盖掉以前内容
	fmt.Println("天龙八部雪山飞狐\r张飞厉害")
}
```

2) 块注释(多行注释)  
- 基本语法
```text
/*  
注释内容
*/  
```
- 举例说明

```go
/*
fmt.Println("hello\nworld")
fmt.Println("C:\\Users\\Administrator\\Desktop\\Go语言核心编程课程\\资料")
fmt.Println("tom说\"i love you\"")
*/
```

- 使用细节  
1) 对于行注释和块注释，被注释的文字，不会被Go 编译器执行。  
2) 块注释里面不允许有块注释嵌套[注意一下]

## 2.9 规范的代码风格

### 2.9.1 正确的注释和注释风格：

### 2.9.2 正确的缩进和空白

1) 使用一次 `Tab` 操作，实现缩进,默认整体向右边移动，时候用 `Shift+Tab` 整体向左移  

2) 或者使用 `gofmt` 来进行格式化[演示]

```text
D:\goproject\src\go_code\chapter02\escapechar>gofmt main.go
package main

import "fmt" //fmt包中提供格式化，输出，输入的函数.

//这是一个main函数，是程序入口
func main() {
	//演示转义字符的使用 \t
	fmt.Println("tom\tjack")

	// 如果希望一次性注释 ctrl + / 第一次表示注释，第二次表示取消注释
	fmt.Println("hello\nworld")
	fmt.Println("C:\\Users\\Administrator\\Desktop\\Go语言核心编程课程\\资料")
	fmt.Println("tom说\"i love you\"")

	// \r 回车,从当前行的最前面开始输出，覆盖掉以前内容
	fmt.Println("天龙八部雪山飞狐\r张飞厉害")
}
```

加上 `-w` 参数将格式化后的内容写回文件：

```text
D:\goproject\src\go_code\chapter02\escapechar>gofmt -w main.go
```

说明：`gofmt -w main.go` 这条指令可以将格式化后的内容重新写入到文件。当程序重新启动打开该文件时，就会看到新的格式化后的文件。

3) 运算符两边习惯性各加一个空格。比如：2 + 4 * 5。

```go
var num = 2 + 4 * 5
```

4) Go 语言的代码风格.

```go
package main

import "fmt"

func main() {
	fmt.Println("hello,world!")
}
```

- 上面的写法是正确的.

```go
package main
import "fmt"
func main() ❌
{
fmt.Println("hello,world!")
}
```

- 上面的写法不是正确，Go 语言不允许这样编写。【Go 语言不允许这样写，是错误的！】  
- Go 设计者思想: 一个问题尽量只有一个解决方法  

5) 一行最长不超过80 个字符，超过的请使用换行展示，尽量保持格式优雅  
- 举例说明

```go
// \r 回车,从当前行的最前面开始输出，覆盖掉以前内容
fmt.Println("天龙八部雪山飞狐\r张飞厉害")

fmt.Println("helloworldhelloworldhelloworldhelloworld\n",
	"dhelloworlddhelloworlddhelloworlddhelloworlddhellowor\n",
	"Idhelloworlddhelloworlddhelloworlddhelloworlddhellowor\n",
	"dhelloworlddhelloworlddhelloworlddhelloworlddhelloworlddhel\n",
	"loworlddhelloworlddhelloworlddhelloworlddhelloworlddhellowor\n",
	"ldhelloworIdhelloworlddhelloworlddhelloworlddhelloworlddhelloworld")
```

## 2.10 Golang 官方编程指南

- 说明：Golang 官方网站 `https://golang.org`

![图 16](./images/ch02-016.jpg)

- 点击上图的 `tour` -> 选择简体中文就可以进入中文版的Go 编程指南。

![图 17](./images/ch02-017.png)

- Golang 官方标准库API 文档，`https://golang.org/pkg` 可以查看Golang 所有包下的函数和使用

![图 18](./images/ch02-018.png)

- 解释术语：`API`  

`api`：application program interface :应用程序编程接口。就是我们Go的各个包的各个函数。

## 2.11 Golang 标准库API 文档

1) `API`（Application Programming Interface，应用程序编程接口）是Golang 提供的基本编程接口。  
2) Go 语言提供了大量的标准库，因此google 公司也为这些标准库提供了相应的API 文档，用于告诉开发者如何使用这些标准库，以及标准库包含的方法。  
3) Golang 中文网在线标准库文档：`https://studygolang.com/pkgdoc`  
4) Golang 的包和源文件和函数的关系简图

![图 19](./images/ch02-019.jpg)

5) 有一个离线版的 `Golang_Manual_By_AstaXie_20120522.chm`

## 2.12 Dos 的常用指令(了解)

### 2.12.1 dos 的基本介绍

`DOS`：Disk Operating System 磁盘操作系统, 简单说一下windows 的目录结构

### 2.12.2 dos 的基本操作原理

```text
Dos 的基本操作原理

操作指令 md test200  →  Dos 操作系统（核心：解析指令 md）  →  Windows 的目录
```

### 2.12.3 目录操作指令

- 查看当前目录是什么

```text
D:\>dir

驱动器 D 中的卷是 新加卷
卷的序列号是 D2ND-BC9F

D:\ 的目录

11  10:51    <DIR>    10201_client_win32
05  10:46    <DIR>    360Downloads
```

- 切换到其他盘下：盘符号F 盘  
案例演示：

```text
D:\>cd /d f:
```

- 切换到当前盘的其他目录下(使用相对路径和绝对路径演示)  
案例演示：

```text
D:\>cd d:\test100

d:\test100>cd abc100                 # 相对路径
d:\test100\abc100>cd d:\test100

d:\test100>cd d:\test100\abc100      # 绝对路径
d:\test100\abc100>
```

- 切换到上一级：  
案例演示：

```text
d:\test100\abc100>cd ..
d:\test100>
```

- 切换到根目录：  
案例演示：

```text
d:\test100>cd \
d:\>
```

- 新建目录md （make directory）  
新建一个目录：

```text
d:\test200>md ok200
```

新建多个目录：

```text
d:\test200>md ok300 ok400
d:\test200>
```

- 删除目录  
删除空目录

```text
d:\test200>rd ok100
```

删除目录以及下面的子目录和文件，不带询问

```text
d:\test200>rd /q/s ok200
```

删除目录以及下面的子目录和文件，带询问

```text
d:\test200>rd /s ok300
ok300，是否确认(Y/N)? y
```

### 2.12.4 文件的操作

- 新建或追加内容到文件  
案例演示：

```text
d:\test200>echo hello > d:\test100\abc100\abc.txt
```

```text
d:\test100\abc100>echo atguigu > abc2.txt
```

- 复制或移动文件  
复制

```text
d:\test100\abc100>copy abc.txt d:\test200
已复制         1 个文件。
d:\test100\abc100>copy abc.txt d:\test200\ok.txt
已复制         1 个文件。
```

移动

```text
d:\test100\abc100>move abc.txt f:\
        1 个文件。
```

- 删除文件  
删除指定文件

```text
d:\test100\abc100>del abc2.txt

d:\test100\abc100>dir
```

删除所有文件

```text
d:\test100\abc100>del *.txt
```

### 2.12.5 其它指令

清屏（记忆口诀：苍老师）：

```text
d:\test100\abc100>cls
```

退出 DOS：

```text
d:\test100\abc100>exit
```

### 2.12.6 综合案例

切换到 E 盘下，新建一个目录 `atguigu100`（文件夹），切换到该目录，新建 `a`、`b`、`c` 三个目录，然后切换到 `a`，新建文件 `news.txt`，然后复制文件到 `b` 下，最后都删除。

## 2.13 课后练习题的评讲

1) 独立编写Hello,Golang!程序[评讲]
```go
package main
import "fmt"

func main() {
	fmt.Println("hello,Golang")
}
```

2) 将个人的基本信息（姓名、性别、籍贯、住址）打印到终端上输出。各条信息分别占一行

```go
package main
import "fmt"

func main() {
	fmt.Println("姓名\\t性别\\t籍贯\\t住址\\ntom\\t男\\t天津\\t北京")
}
```

3) 在终端打印出如下图所示的效果

![图 20](./images/ch02-020.jpg)

## 2.14 本章的知识回顾

**本课程使用什么开发工具？**

- 统一使用 JetBrains **GoLand**。安装 GoLand 后，在 IDE 中配置或下载 Go SDK 即可开始开发。

**Go 语言的 `SDK` 是什么?**

- SDK 就是软件开发工具包。做 Go 开发需要先准备好 Go SDK（可在 GoLand 的 `Go | GOROOT` 中下载或指定本地路径）。

**Golang 环境变量 / IDE 配置及其作用。**

- `GOROOT`: 指定 Go SDK 安装目录。
- `Path` / `PATH`: 把 SDK 的 `bin` 目录加入系统路径后，可在任意终端使用 `go` 命令。
- `GOPATH`: Go 工作区目录；现代 Go 模块模式下多数依赖会进模块缓存，仍建议了解其含义。

**Golang 程序的编写、编译、运行步骤是什么? 能否一步执行?**

- 编写：就是写源码
- 编译：`go build` 源码=》生成一个二进制的可执行文件
- 运行：
  1. 对可执行文件运行 `xx.exe`、`./可执行文件`
  2. `go run` 源码

**Golang 程序编写的规则。**

1. go 文件的后缀`.go`
2. go 程序区分大小写
3. go 的语句后，不需要带分号
4. go 定义的变量，或者 `import` 包，必须使用，如果没有使用就会报错
5. go 中，不要把多条语句放在同一行。否则报错
6. go 中的大括号成对出现，而且风格

```go
func main() {
    // 语句
}
```

**简述：在配置环境、编译、运行各个步骤中常见的错误**

- 对初学者而言，最容易错的地方拼写错误。比如文件名，路径错误。拼写错误
