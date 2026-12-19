---
title: 第 16 章 GOROUTINE 和 CHANNEL
excerpt: 第 16 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 16.1 goroutine-看一个需求

- 需求：要求统计1-9000000000 的数字中，哪些是素数？  
- 分析思路：  
1. 传统的方法，就是使用一个循环，循环的判断各个数是不是素数。[很慢]  
2. 使用并发或者并行的方式，将统计素数的任务分配给多个goroutine 去完成，这时就会使用到goroutine.【速度提高4 倍】

## 16.2 goroutine-基本介绍

### 16.2.1 进程和线程介绍

1. 进程就是程序在操作系统中的一次执行过程，是系统进行资源分配和调度的基本单位  
2. 线程是进程的一个执行实例，是程序执行的最小单元，它是比进程更小的能独立运行的基本单位。  
3. 一个进程可以创建和销毁多个线程，同一个进程中的多个线程可以并发执行。  
4. 一个程序至少有一个进程，一个进程至少有一个线程

### 16.2.2 程序、进程和线程的关系示意图

![图 2](./images/ch16-001.jpg)

### 16.2.3 并发和并行

- 并发和并行  
1. 多线程程序在单核上运行，就是并发  
2. 多线程程序在多核上运行，就是并行  
3. 示意图:

![图 3](./images/ch16-002.jpg)

- 小结

并发：因为是在一个cpu上，比如有10个线程，每个线程执行10毫秒(进行轮询操作)，从人的角度看，好像这10个线程都在运行，但是从微观上看，在某一个时间点看，其实只有一个线程在执行，这就是并发。  
并行：因为是在多个cpu上(比如有10个cpu)，比如有10个线程，每个线程执行10毫秒(各自在不同cpu上执行)，从人的角度看，这10个线程都在运行，但是从微观上看，在某一个时间点看，也同时有10个线程在执行，这就是并行

### 16.2.4 Go 协程和Go 主线程

- Go 主线程(有程序员直接称为线程/也可以理解成进程): 一个Go 线程上，可以起多个协程，你可以这样理解，协程是轻量级的线程[编译器做优化]。  
- Go 协程的特点  
1. 有独立的栈空间  
2. 共享程序堆空间  
3. 调度由用户控制  
4. 协程是轻量级的线程  
- 一个示意图

![图 5](./images/ch16-003.jpg)

## 16.3 goroutine-快速入门

### 16.3.1 案例说明

- 请编写一个程序，完成如下功能:  
1. 在主线程(可以理解成进程)中，开启一个goroutine, 该协程每隔1 秒输出"hello,world"  
2. 在主线程中也每隔一秒输出"hello,golang", 输出10 次后，退出程序  
3. 要求主线程和goroutine 同时执行.  
4. 画出主线程和协程执行流程图  
- 代码实现

```go
//编写一个函数, 每隔1秒输出 "hello,world"
func test() {
	for i := 1; i <= 10; i++ {
		fmt.Println("tesst () hello,world " + strconv.Itoa(i))
		time.Sleep(time.Second)
	}
}

func main() {

	go test() // 开启了一个协程

	for i := 1; i <= 10; i++ {
		fmt.Println(" main() hello,golang" + strconv.Itoa(i))
		time.Sleep(time.Second)
	}
}
```

输出的效果说明，main 这个主线程和test 协程同时执行.

```text
D:\goproject\src\go_code\chapter16\goroutine
main() hello,golang1
tesst() hello,world 1
tesst() hello,world 2
main() hello,golang2
tesst() hello,world 3
tesst() hello,world 4
main() hello,golang4
tesst() hello,world 5
tesst() hello,golang5
tesst() hello,world 6
main() hello,golang6
tesst() hello,world 7
main() hello,golang7
tesst() hello,world 8
main() hello,golang8
```

- 主线程和协程执行流程图

![图 8](./images/ch16-004.jpg)

### 16.3.2 快速入门小结

1. 主线程是一个物理线程，直接作用在cpu 上的。是重量级的，非常耗费cpu 资源。  
2. 协程从主线程开启的，是轻量级的线程，是逻辑态。对资源消耗相对小。  
3. Golang 的协程机制是重要的特点，可以轻松的开启上万个协程。其它编程语言的并发机制是一般基于线程的，开启过多的线程，资源耗费大，这里就突显Golang 在并发上的优势了

## 16.4 goroutine 的调度模型

### 16.4.1 MPG 模式基本介绍

![图 9](./images/ch16-005.png)

### 16.4.2 MPG 模式运行的状态1

![图 10](./images/ch16-006.jpg)

### 16.4.3 MPG 模式运行的状态2

![图 11](./images/ch16-007.jpg)

## 16.5 设置Golang 运行的cpu 数

- 介绍：为了充分了利用多cpu 的优势，在Golang 程序中，设置运行的cpu 数目

```go
package main

import "fmt"
import "runtime"

func main() {
	// 获取当前系统cpu的数量
	num := runtime.NumCPU()
	// 我这里设置num-1的cpu运行go程序
	runtime.GOMAXPROCS(num)
	fmt.Println("num=", num)
}
```

1. go1.8后，默认让程序运行在多个核上,可以不用设置了  
2. go1.8前，还是设置一下，可以更高效率的利益cpu

## 16.6 channel(管道)-看个需求

需求：现在要计算1-200 的各个数的阶乘，并且把各个数的阶乘放入到map 中。最后显示出来。  
要求使用goroutine 完成  

- 分析思路：  
1. 使用goroutine 来完成，效率高，但是会出现并发/并行安全问题.  
2. 这里就提出了不同goroutine 如何通信的问题  

- 代码实现  
1. 使用goroutine 来完成(看看使用gorotine 并发完成会出现什么问题? 然后我们会去解决)  
2. 在运行某个程序时，如何知道是否存在资源竞争问题。方法很简单，在编译该程序时，增加一个参数-race 即可[示意图]  
3. 代码实现：

```go
package main

import (
	"fmt"
	"time"
)

// 需求：现在要计算1-200 的各个数的阶乘，并且把各个数的阶乘放入到map 中。
// 最后显示出来。要求使用goroutine 完成
// 思路
// 1. 编写一个函数，来计算各个数的阶乘，并放入到map 中.
// 2. 我们启动的协程多个，统计的将结果放入到map 中
// 3. map 应该做出一个全局的.
var (
	myMap = make(map[int]int, 10)
)

// test 函数就是计算n!, 让将这个结果放入到myMap
func test(n int) {
	res := 1
	for i := 1; i <= n; i++ {
		res *= i
	}
	// 这里我们将res 放入到myMap
	myMap[n] = res //concurrent map writes?
}
func main() {
	// 我们这里开启多个协程完成这个任务[200 个]
	for i := 1; i <= 200; i++ {
		go test(i)
	}
	// 休眠10 秒钟【第二个问题】
	time.Sleep(time.Second * 10)
	// 这里我们输出结果,变量这个结果
	for i, v := range myMap {
		fmt.Printf("map[%d]=%d\n", i, v)
	}
}
```

4. 示意图：

![图 13](./images/ch16-008.jpg)

### 16.6.1 不同goroutine 之间如何通讯

1. 全局变量的互斥锁  
2. 使用管道channel 来解决

### 16.6.2 使用全局变量加锁同步改进程序

- 因为没有对全局变量m 加锁，因此会出现资源争夺问题，代码会出现错误，提示concurrent map writes  
- 解决方案：加入互斥锁  
- 我们的数的阶乘很大，结果会越界,可以将求阶乘改成sum += uint64(i)  
- 代码改进

```go
var (
	myMap = make(map[int]int, 10)
	// 声明一个全局的互斥锁
	// lock 是一个全局的互斥锁，
	// sync 是包：synchornized 同步
	// Mutex : 是互斥
	lock sync.Mutex
)

// test 函数就是计算 n!，让将这个结果放入到 myMap
func test(n int) {

	res := 1
	for i := 1; i <= n; i++ {
		res *= i
	}

	// 这里我们将 res 放入到myMap
	// 加锁
	lock.Lock()
	myMap[n] = res // concurrent map writes?
	// 解锁
	lock.Unlock()
}

// 这里我们输出结果,变量这个结果
lock.Lock()
for i, v := range myMap {
	fmt.Printf("map[%d]=%d\n", i, v)
}
lock.Unlock()
```

### 16.6.3 为什么需要channel

1. 前面使用全局变量加锁同步来解决goroutine 的通讯，但不完美  
2. 主线程在等待所有goroutine 全部完成的时间很难确定，我们这里设置10 秒，仅仅是估算。  
3. 如果主线程休眠时间长了，会加长等待时间，如果等待时间短了，可能还有goroutine 处于工作  
状态，这时也会随主线程的退出而销毁  
4. 通过全局变量加锁同步来实现通讯，也并不利用多个协程对全局变量的读写操作。  
5. 上面种种分析都在呼唤一个新的通讯机制-channel

### 16.6.4 channel 的基本介绍

1. channle 本质就是一个数据结构-队列【示意图】  
2. 数据是先进先出【FIFO : first in first out】  
3. 线程安全，多goroutine 访问时，不需要加锁，就是说channel 本身就是线程安全的  
4. channel 有类型的，一个string 的channel 只能存放string 类型数据。  
5. 示意图：

![图 17](./images/ch16-009.jpg)

### 16.6.5 定义/声明channel

- var 变量名chan 数据类型  
- 举例：  
varintChanchanint (intChan 用于存放int 数据)  
varmapChan chan map[int]string (mapChan 用于存放map[int]string 类型)  
varperChanchanPerson  
varperChan2chan*Person  
...  
- 说明  
channel 是引用类型  
channel 必须初始化才能写入数据, 即make 后才能使用  
管道是有类型的，intChan 只能写入整数int

### 16.6.6 管道的初始化，写入数据到管道，从管道读取数据及基本的注意事项

```go
package main

import (
	"fmt"
)

func main() {
	// 演示一下管道的使用
	// 1. 创建一个可以存放3 个int 类型的管道
	var intChan chan int
	intChan = make(chan int, 3)
	// 2. 看看intChan 是什么
	fmt.Printf("intChan 的值=%v intChan 本身的地址=%p\n", intChan, &intChan)
	// 3. 向管道写入数据
	intChan <- 10
	num := 211
	intChan <- num
	intChan <- 50
	// intChan<- 98//注意点, 当我们给管写入数据时，不能超过其容量
	// 4. 看看管道的长度和cap(容量)
	fmt.Printf("channel len= %v cap=%v \n", len(intChan), cap(intChan)) // 3, 3
	// 5. 从管道中读取数据
	var num2 int
	num2 = <-intChan
	fmt.Println("num2=", num2)
	fmt.Printf("channel len= %v cap=%v \n", len(intChan), cap(intChan)) // 2, 3
	// 6. 在没有使用协程的情况下，如果我们的管道数据已经全部取出，再取就会报告deadlock
	num3 := <-intChan
	num4 := <-intChan
	num5 := <-intChan
	fmt.Println("num3=", num3, "num4=", num4, "num5=", num5)
}
```

### 16.6.7 channel 使用的注意事项

1. channel 中只能存放指定的数据类型  
2. channle 的数据放满后，就不能再放入了  
3. 如果从channel 取出数据后，可以继续放入  
4. 在没有使用协程的情况下，如果channel 数据取完了，再取，就会报dead lock

### 16.6.8 读写channel 案例演示

1. 创建一个intChan，最多可以存放3个int，演示存3数据到intChan，然后再取出这三个int

```go
func main() {

	var intChan chan int
	intChan = make(chan int, 3)
	intChan <- 10
	intChan <- 20
	intChan <- 10
	// 因为 intChan 的容量为3，再存放会报告deadlock
	// intChan <- 50
	num1 := <-intChan
	num2 := <-intChan
	num3 := <-intChan
	// 因为 intChan 这时已经没有数据了，再取就会报告deadlock
	// num4 := <- intChan
	fmt.Printf("num1=%v num2=%v num3=%v", num1, num2, num3)
}
```

2. 创建一个mapChan, 最多可以存放10个map[string]string的key-val, 演示写入和读取。

```go
func main() {

	var mapChan chan map[string]string
	mapChan = make(chan map[string]string, 10)

	m1 := make(map[string]string, 20)
	m1["city1"] = "北京"
	m1["city2"] = "天津"

	m2 := make(map[string]string, 20)
	m2["hero1"] = "宋江"
	m2["hero2"] = "武松"
	//...
	mapChan <- m1
	mapChan <- m2
}
```

3. 创建一个catChan, 最多可以存放10个Cat结构体变量，演示写入和读取的用法

```go
func main() {

	var catChan chan Cat
	catChan = make(chan Cat, 10)

	cat1 := Cat{Name: "tom", Age: 18}
	cat2 := Cat{Name: "tom~", Age: 180}
	catChan <- cat1
	catChan <- cat2

	// 取出
	cat11 := <-catChan
	cat22 := <-catChan

	fmt.Println(cat11, cat22)
}
```

4. 创建一个catChan2, 最多可以存放10个*Cat 变量, 演示写入和读取的用法

```go
func main() {

	var catChan chan *Cat
	catChan = make(chan *Cat, 10)

	cat1 := Cat{Name: "tom", Age: 18}
	cat2 := Cat{Name: "tom~", Age: 180}
	catChan <- &cat1
	catChan <- &cat2

	// 取出
	cat11 := <-catChan
	cat22 := <-catChan

	fmt.Println(cat11, cat22)
}
```

5. 创建一个allChan, 最多可以存放10个 任意数据类型变量, 演示写入和读取的用法

```go
func main() {

	var allChan chan interface{}
	allChan = make(chan interface{}, 10)

	cat1 := Cat{Name: "tom", Age: 18}
	cat2 := Cat{Name: "tom~", Age: 180}
	allChan <- cat1
	allChan <- cat2
	allChan <- 10
	allChan <- "jack"

	// 取出
	cat11 := <-allChan
	cat22 := <-allChan
	v1 := <-allChan
	v2 := <-allChan

	fmt.Println(cat11, cat22, v1, v2)
}
```

6. 看下面的代码，会输出什么？

```go
func main() {

	var allChan chan interface{}
	allChan = make(chan interface{}, 10)

	cat1 := Cat{Name: "tom", Age: 18}
	cat2 := Cat{Name: "tom~", Age: 180}
	allChan <- cat1
	allChan <- cat2
	allChan <- 10
	allChan <- "jack"
	// 取出
	cat11 := <-allChan
	fmt.Println(cat11.Name)
}
```

```go
newCat := <-allChan // 从管道中取出的是Cat是什么?

fmt.Printf("newCat=%T , newCat=%v\n", newCat, newCat)
// 下面的写法是错误的！编译不通过
// fmt.Printf("newCat.Name=%v", newCat.Name)
// 使用类型断言
a := newCat.(Cat)
fmt.Printf("newCat.Name=%v", a.Name)
```

## 16.7 管道的课后练习题
说明：请完成如下案例  
1. 创建一个 Person 结构体 [Name, Age, Address]  
2. 使用rand方法配合随机创建10个Person 实例，并放入到channel中.  
3. 遍历channel，将各个Person实例的信息显示在终端...

## 16.8 channel 的遍历和关闭

### 16.8.1 channel 的关闭

使用内置函数close 可以关闭channel, 当channel 关闭后，就不能再向channel 写数据了，但是仍然可以从该channel 读取数据  
案例演示：

```go
package main

import (
	"fmt"
)

func main() {

	intChan := make(chan int, 3)
	intChan <- 100
	intChan <- 200
	close(intChan) // close
	//这是不能够再写入数到channel
	//intChan<- 300
	fmt.Println("okook~")
	//当管道关闭后，读取数据是可以的
	n1 := <-intChan
	fmt.Println("n1=", n1)
}
```

### 16.8.2 channel 的遍历

channel 支持for--range 的方式进行遍历，请注意两个细节  
1. 在遍历时，如果channel 没有关闭，则回出现deadlock 的错误  
2. 在遍历时，如果channel 已经关闭，则会正常遍历数据，遍历完后，就会退出遍历。

### 16.8.3 channel 遍历和关闭的案例演示

看代码演示：

```go
// 遍历管道
intChan2 := make(chan int, 100)
for i := 0; i < 100; i++ {
	intChan2 <- i * 2 // 放入100个数据到管道
}

// 遍历管道不能使用普通的 for 循环
// for i := 0; i < len(intChan2); i++ {
// }

// 在遍历时，如果channel没有关闭，则会出现deadlock的错误
// 在遍历时，如果channel已经关闭，则会正常遍历数据，遍历完后，就会退出遍历
close(intChan2)
for v := range intChan2 {
	fmt.Println("v=", v)
}
```


### 16.8.4 应用实例1

请完成goroutine和channel协同工作的案例，具体要求：  
1. 开启一个writeData协程，向管道intChan中写入50个整数.  
2. 开启一个readData协程，从管道intChan中读取writeData写入的数据.  
3. 注意：writeData和readDate操作的是同一个管道  
4. 主线程需要等待writeData和readDate协程都完成工作才能退出【管道】

- 思路分析：

![图 29](./images/ch16-010.jpg)

- 代码的实现:

```go
package main

import (
	"fmt"
	_ "time"
)

// write Data
func writeData(intChan chan int) {
	for i := 1; i <= 50; i++ {
		// 放入数据
		intChan <- i
		fmt.Println("writeData ", i)
		// time.Sleep(time.Second)
	}
	close(intChan) // 关闭
}

// read data
func readData(intChan chan int, exitChan chan bool) {
	for {
		v, ok := <-intChan
		if !ok {
			break
		}
		// time.Sleep(time.Second)
		fmt.Printf("readData 读到数据=%v\n", v)
	}
	// readData 读取完数据后，即任务完成
	exitChan <- true
	close(exitChan)
}

func main() {
	// 创建两个管道
	intChan := make(chan int, 50)
	exitChan := make(chan bool, 1)
	go writeData(intChan)
	go readData(intChan, exitChan)
	// time.Sleep(time.Second * 10)
	for {
		_, ok := <-exitChan
		if !ok {
			break
		}
	}
}
```

### 16.8.5 应用实例2-阻塞

```go
func main() {
	intChan := make(chan int, 10) // 10->50 的话数据一下就放入了
	exitChan := make(chan bool, 1)
	go writeData(intChan)
	// go readData(intChan, exitChan)

	// 就是为了等待..readData 协程完成
	for _ = range exitChan {
		fmt.Println("ok...")
	}
}
```

如果，编译器(运行)，发现一个管道只有写，而没有读，则该管道，会阻塞。  
写管道和读管道的频率不一致，无所谓。

问题：如果注销掉 `go readData(intChan, exitChan)`，程序会怎么样？  
答：如果只是向管道写入数据，而没有读取，就会出现阻塞而 deadlock，原因是 intChan 容量是 10，而代码 writeData 会写入 50 个数据, 因此会阻塞在 writeData 的 `ch <- i`。

### 16.8.6 应用实例3

- 需求：  
要求统计1-200000 的数字中，哪些是素数？这个问题在本章开篇就提出了，现在我们有goroutine  
和channel 的知识后，就可以完成了[测试数据: 80000]  
- 分析思路：  
传统的方法，就是使用一个循环，循环的判断各个数是不是素数【ok】。  
使用并发/并行的方式，将统计素数的任务分配给多个(4 个)goroutine 去完成，完成任务时间短。  
- 画出分析思路

![图 31](./images/ch16-011.jpg)

- 代码实现

```go
package main

import (
	"fmt"
	"time"
)

// 向intChan 放入1-8000 个数
func putNum(intChan chan int) {
	for i := 1; i <= 8000; i++ {
		intChan <- i
	}
	// 关闭intChan
	close(intChan)
}

// 从intChan 取出数据，并判断是否为素数,如果是，就
// 放入到primeChan
func primeNum(intChan chan int, primeChan chan int, exitChan chan bool) {
	// 使用for 循环
	// var num int
	var flag bool //
	for {
		time.Sleep(time.Millisecond * 10)
		num, ok := <-intChan
		if !ok { // intChan 取不到..
			break
		}
		flag = true // 假设是素数
		// 判断num 是不是素数
		for i := 2; i < num; i++ {
			if num%i == 0 { // 说明该num 不是素数
				flag = false
				break
			}
		}
		if flag {
			// 将这个数就放入到primeChan
			primeChan <- num
		}
	}
	fmt.Println("有一个primeNum 协程因为取不到数据，退出")
	// 这里我们还不能关闭primeChan
	// 向exitChan 写入true
	exitChan <- true
}

func main() {
	intChan := make(chan int, 1000)
	primeChan := make(chan int, 2000) // 放入结果
	// 标识退出的管道
	exitChan := make(chan bool, 4) // 4 个
	// 开启一个协程，向intChan 放入1-8000 个数
	go putNum(intChan)
	// 开启4 个协程，从intChan 取出数据，并判断是否为素数,如果是，就
	// 放入到primeChan
	for i := 0; i < 4; i++ {
		go primeNum(intChan, primeChan, exitChan)
	}
	// 这里我们主线程，进行处理
	// 直接
	go func() {
		for i := 0; i < 4; i++ {
			<-exitChan
		}
		// 当我们从exitChan 取出了4 个结果，就可以放心的关闭prprimeChan
		close(primeChan)
	}()
	// 遍历我们的primeChan ,把结果取出
	for {
		res, ok := <-primeChan
		if !ok {
			break
		}
		// 将结果输出
		fmt.Printf("素数=%d\n", res)
	}
	fmt.Println("main 线程退出")
}
```

结论：使用go 协程后，执行的速度，比普通方法提高至少4 倍

## 16.9 channel 使用细节和注意事项

1. channel 可以声明为只读，或者只写性质【案例演示】

```go
package main

import (
	"fmt"
)

func main() {
	// 管道可以声明为只读或者只写

	// 1. 在默认情况下下，管道是双向
	// var chan1 chan int //可读可写

	// 2 声明为只写
	var chan2 chan<- int
	chan2 = make(chan int, 3)
	chan2 <- 20
	// num := <-chan2 //error

	fmt.Println("chan2=", chan2)

	// 3. 声明为只读
	var chan3 <-chan int
	num2 := <-chan3
	// chan3<- 30 //err
	fmt.Println("num2", num2)

}
```


2. channel 只读和只写的最佳实践案例

```go
func main() {
	var ch chan int
	ch = make(chan int, 10)
	exitChan := make(chan struct{}, 2)
	go send(ch, exitChan)
	go recv(ch, exitChan)

	var total = 0
	for _ = range exitChan {
		total++
		if total == 2 {
			break
		}
	}
	fmt.Println("结束....")
}

// ch chan<- int ,这样ch就只能写操作了
func send(ch chan<- int, exitChan chan struct{}) {
	for i := 0; i < 10; i++ {
		ch <- i
	}
	close(ch)
	var a struct{}
	exitChan <- a
}

// ch <-chan int ,这样ch就只能读操作了
func recv(ch <-chan int, exitChan chan struct{}) {
	for {
		v, ok := <-ch
		if !ok {
			break
		}
		fmt.Println(v)
	}
	var a struct{}
	exitChan <- a
}
```

3. 使用select 可以解决从管道取数据的阻塞问题

```go
package main

import (
	"fmt"
	"time"
)

func main() {
	// 使用select 可以解决从管道取数据的阻塞问题
	// 1.定义一个管道10 个数据int
	intChan := make(chan int, 10)
	for i := 0; i < 10; i++ {
		intChan <- i
	}
	// 2.定义一个管道5 个数据string
	stringChan := make(chan string, 5)
	for i := 0; i < 5; i++ {
		stringChan <- "hello" + fmt.Sprintf("%d", i)
	}
	// 传统的方法在遍历管道时，如果不关闭会阻塞而导致deadlock
	// 问题，在实际开发中，可能我们不好确定什么关闭该管道.
	// 可以使用select 方式可以解决
	// label:
	for {
		select {
		// 注意: 这里，如果intChan 一直没有关闭，不会一直阻塞而deadlock
		// ，会自动到下一个case 匹配
		case v := <-intChan:
			fmt.Printf("从intChan 读取的数据%d\n", v)
			time.Sleep(time.Second)
		case v := <-stringChan:
			fmt.Printf("从stringChan 读取的数据%s\n", v)
			time.Sleep(time.Second)
		default:
			fmt.Printf("都取不到了，不玩了, 程序员可以加入逻辑\n")
			time.Sleep(time.Second)
			return
			// break label
		}
	}
}
```

4. goroutine 中使用recover，解决协程中出现panic，导致程序崩溃问题
说明：如果我们起了一个协程，但是这个协程出现了 panic，如果我们没有捕获这个 panic，就会造成整个程序崩溃，这时我们可以在 goroutine 中使用 recover 来捕获 panic，进行处理，这样即使这个协程发生的问题，但是主流程仍然不受影响，可以继续执行。

```go
var map1 map[string]string
map1["nol"] = "tom"
```

代码实现：

```go
package main

import (
	"fmt"
	"time"
)

// 函数
func sayHello() {
	for i := 0; i < 10; i++ {
		time.Sleep(time.Second)
		fmt.Println("hello,world")
	}
}

// 函数
func test() {
	// 这里我们可以使用defer + recover
	defer func() {
		// 捕获test 抛出的panic
		if err := recover(); err != nil {
			fmt.Println("test() 发生错误", err)
		}
	}()
	// 定义了一个map
	var myMap map[int]string
	myMap[0] = "golang" // error
}

func main() {
	go sayHello()
	go test()
	for i := 0; i < 10; i++ {
		fmt.Println("main() ok=", i)
		time.Sleep(time.Second)
	}
}
```
