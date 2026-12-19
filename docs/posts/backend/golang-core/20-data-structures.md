---
title: 第 20 章 数据结构
excerpt: 第 20 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 20.1 数据结构(算法)的介绍

-数据结构的介绍  
1. 数据结构是一门研究算法的学科，只从有了编程语言也就有了数据结构.学好数据结构可以编写出更加漂亮,更加有效率的代码。  
2. 要学习好数据结构就要多多考虑如何将生活中遇到的问题,用程序去实现解决.  
3. 程序= 数据结构+ 算法

## 20.2 数据结构和算法的关系

- 算法是程序的灵魂，为什么有些网站能够在高并发，和海量吞吐情况下依然坚如磐石,大家可能会  
说: 网站使用了服务器群集技术、数据库读写分离和缓存技术(比如Redis 等),那如果我再深入的问  
一句，这些优化技术又是怎样被那些天才的技术高手设计出来的呢?  
- 大家请思考一个问题，是什么让不同的人写出的代码从功能看是一样的，但从效率上却有天壤之别,  
拿在公司工作的实际经历来说, 我是做服务器的，环境是UNIX，功能是要支持上千万人同时在线，  
并保证数据传输的稳定, 在服务器上线前，做内测，一切OK,可上线后，服务器就支撑不住了, 公  
司的CTO 对我的代码进行优化，再次上线，坚如磐石。那一瞬间,我认识到程序是有灵魂的，就是  
算法。如果你不想永远都是代码工人,那就花时间来研究下算法吧!  
- 本章着重讲解算法的基石-数据结构。

## 20.3 看几个实际编程中遇到的问题

```go
func main() {
	var str string = "go,go, hello,world!"
	str = strings.Replace(str, "go", "尚硅谷", -1)
	fmt.Println(str)
}
```
? 试写出用单链表表示的字符串类及字符串结点类的定义，并依次实现它的构造函数、以及计算串长度、串赋值、判断两串相等、求子串、两串连接、求子串在串中位置等 7 个成员函数。

![图 2](./images/ch20-001.png)

<!-- 原课件图 3 缺失：images/ch20-003.jpg -->

![图 4](./images/ch20-002.png)

![图 5](./images/ch20-003.png)

## 20.4 稀疏sparsearray 数组

### 20.4.1 先看一个实际的需求

- 编写的五子棋程序中，有存盘退出和续上盘的功能

![图 6](./images/ch20-004.png)

- 分析按照原始的方式来的二维数组的问题  
因为该二维数组的很多值是默认值0, 因此记录了很多没有意义的数据

### 20.4.2 基本介绍

当一个数组中大部分元素为０，或者为同一个值的数组时，可以使用稀疏数组来保存该数组。  
稀疏数组的处理方法是:  
1. 记录数组一共有几行几列，有多少个不同的值  
2. 思想：把具有不同值的元素的行列及值记录在一个小规模的数组中，从而缩小程序的规模

### 20.4.3 稀疏数组举例说明

![图 7](./images/ch20-005.png)

### 20.4.4 应用实例

1. 使用稀疏数组，来保留类似前面的二维数组(棋盘、地图等等)  
2. 把稀疏数组存盘，并且可以从新恢复原来的二维数组数  
3. 整体思路分析

![图 8](./images/ch20-006.png)

4. 代码实现

```go
package main

import (
	"fmt"
)

type ValNode struct {
	row int
	col int
	val int
}

func main() {
	// 1. 先创建一个原始数组
	var chessMap [11][11]int
	chessMap[1][2] = 1 // 黑子
	chessMap[2][3] = 2 // 蓝子

	// 2. 输出看看原始的数组
	for _, v := range chessMap {
		for _, v2 := range v {
			fmt.Printf("%d\t", v2)
		}
		fmt.Println()
	}

	// 3. 转成稀疏数组
	// 思路:
	// (1). 遍历 chessMap，如果发现有一个元素的值不为 0，创建一个 node 结构体
	// (2). 将其放入到对应的切片即可
	var sparseArr []ValNode

	// 标准的稀疏数组第一行记录二维数组的规模(行和列)以及默认值
	valNode := ValNode{
		row: 11,
		col: 11,
		val: 0,
	}
	sparseArr = append(sparseArr, valNode)

	for i, v := range chessMap {
		for j, v2 := range v {
			if v2 != 0 {
				valNode := ValNode{
					row: i,
					col: j,
					val: v2,
				}
				sparseArr = append(sparseArr, valNode)
			}
		}
	}

	// 输出稀疏数组
	fmt.Println("当前的稀疏数组是:::::")
	for i, valNode := range sparseArr {
		fmt.Printf("%d: %d %d %d\n", i, valNode.row, valNode.col, valNode.val)
	}

	// 将这个稀疏数组存盘 d:/chessmap.data
	// 如何恢复原始的数组:
	// 1. 打开这个 d:/chessmap.data => 恢复原始数组
	// 2. 这里使用稀疏数组恢复
	var chessMap2 [11][11]int
	for i, valNode := range sparseArr {
		if i != 0 { // 跳过第一行记录值
			chessMap2[valNode.row][valNode.col] = valNode.val
		}
	}

	// 看看 chessMap2 是不是恢复
	fmt.Println("恢复后的原始数据......")
	for _, v := range chessMap2 {
		for _, v2 := range v {
			fmt.Printf("%d\t", v2)
		}
		fmt.Println()
	}
}
```

- 对老师的稀疏数组的改进  
1. 将构建的稀疏数组，存盘chessmap.data  
2. 在恢复原始二维数组，要求从文件chessmap.data 读取。

## 20.5 队列(queue)

### 20.5.1 队列的应用场景

![图 9](./images/ch20-007.png)

### 20.5.2 队列介绍

- 队列是一个有序列表，可以用数组或是链表来实现。  
- 遵循先入先出的原则。即：先存入队列的数据，要先取出。后存入的要后取出  
- 示意图：(使用数组模拟队列示意图)

![图 10](./images/ch20-008.png)

### 20.5.3 数组模拟队列
- 队列本身是有序表，若使用数组的结构来存储队列的数据，则队列数组的声明如下，其中 `maxSize` 是该队列的最大容量。

- 因为队列的输出、输入是分别从前后端来处理，因此需要两个变量 `front` 及 `rear` 分别记录队列前后端的下标，`front` 会随着数据输出而改变，而 `rear` 则是随着数据输入而改变，如图所示：

![图 11](./images/ch20-009.png)

-先完成一个非环形的队列(数组来实现)

![图 12](./images/ch20-010.jpg)

思路分析：

![图 13](./images/ch20-011.png)

代码实现：

```go
package main

import (
	"errors"
	"fmt"
	"os"
)

// 使用一个结构体管理队列
type Queue struct {
	maxSize int
	array   [5]int // 数组=>模拟队列
	front   int    // 表示指向队列首
	rear    int    // 表示指向队列的尾部
}

// 添加数据到队列
func (this *Queue) AddQueue(val int) (err error) {
	// 先判断队列是否已满
	// 重要提示: rear 是队列尾部(含最后元素)
	if this.rear == this.maxSize-1 {
		return errors.New("queue full")
	}
	this.rear++ // rear 后移
	this.array[this.rear] = val
	return
}

// 从队列中取出数据
func (this *Queue) GetQueue() (val int, err error) {
	// 先判断队列是否为空
	if this.rear == this.front { // 队空
		return -1, errors.New("queue empty")
	}
	this.front++
	val = this.array[this.front]
	return val, err
}

// 显示队列, 找到队首，然后遍历到队尾
func (this *Queue) ShowQueue() {
	fmt.Println("队列当前的情况是:")
	// this.front 不包含队首的元素
	for i := this.front + 1; i <= this.rear; i++ {
		fmt.Printf("array[%d]=%d\t", i, this.array[i])
	}
	fmt.Println()
}

// 编写一个主函数测试
func main() {
	// 先创建一个队列
	queue := &Queue{
		maxSize: 5,
		front:   -1,
		rear:    -1,
	}
	var key string
	var val int
	for {
		fmt.Println("1. 输入add 表示添加数据到队列")
		fmt.Println("2. 输入get 表示从队列获取数据")
		fmt.Println("3. 输入show 表示显示队列")
		fmt.Println("4. 输入exit 表示退出")
		fmt.Scanln(&key)
		switch key {
		case "add":
			fmt.Println("输入你要入队列数")
			fmt.Scanln(&val)
			err := queue.AddQueue(val)
			if err != nil {
				fmt.Println(err.Error())
			} else {
				fmt.Println("加入队列ok")
			}
		case "get":
			val, err := queue.GetQueue()
			if err != nil {
				fmt.Println(err.Error())
			} else {
				fmt.Println("从队列中取出了一个数=", val)
			}
		case "show":
			queue.ShowQueue()
		case "exit":
			os.Exit(0)
		}
	}
}
```

对上面代码的小结和说明：  
1. 上面代码实现了基本队列结构，但是没有有效的利用数组空间  
2. 请思考，如何使用数组实现一个环形的队列

### 20.5.4 数组模拟环形队列

对前面的数组模拟队列的优化，充分利用数组。因此将数组看做是一个环形的。(通过取模的方式来实现即可)

**提醒：**
1. 尾索引的下一个为头索引时表示队列满，即将队列容量空出一个作为约定，这个在做判断队列满的时候需要注意 `(tail + 1) % maxSize == head` 满]
2. `tail == head` [空]
3. 测试示意图：

```go
func (q *CircleQueue) Push(val int) (err error) {
	if q.IsFull() {
		return errors.New("queue full")
	}
	q.arr[q.tail] = val
	q.tail = (q.tail + 1) % q.maxSize
}

func (q *CircleQueue) Pop() (val int, err error) {
	if q.IsEmpty() {
		return -1, errors.New("queue empty")
	}
	val = q.arr[q.head]
	q.head = (q.head + 1) % q.maxSize
	return
}

```

分析思路:  
1. 什么时候表示队列满(tail + 1) % maxSize = hed  
2. tail == head 表示空  
3. 初始化时，tail = 0 head = 0  
4. 怎么统计该队列有多少个元素(tail + maxSize - head ) % maxSize  
代码实现：

```go
package main

import (
	"errors"
	"fmt"
	"os"
)

// 使用一个结构体管理环形队列
type CircleQueue struct {
	maxSize int    // 4
	array   [5]int // 数组
	head    int    // 指向队列队首
	tail    int    // 指向队尾
}

// 入队列 Push / 出队列 Pop
func (this *CircleQueue) Push(val int) (err error) {
	if this.IsFull() {
		return errors.New("queue full")
	}
	// this.tail 在队列尾部，但是不包含最后的元素
	this.array[this.tail] = val // 把值给尾部
	this.tail = (this.tail + 1) % this.maxSize
	return
}

// 出队列
func (this *CircleQueue) Pop() (val int, err error) {
	if this.IsEmpty() {
		return 0, errors.New("queue empty")
	}
	// head 指向队首，并且含队首元素
	val = this.array[this.head]
	this.head = (this.head + 1) % this.maxSize
	return
}

// 显示队列
func (this *CircleQueue) ListQueue() {
	fmt.Println("环形队列情况如下：")
	size := this.Size()
	if size == 0 {
		fmt.Println("队列为空")
	}
	// 设计一个辅助变量，指向 head
	tempHead := this.head
	for i := 0; i < size; i++ {
		fmt.Printf("arr[%d]=%d\t", tempHead, this.array[tempHead])
		tempHead = (tempHead + 1) % this.maxSize
	}
	fmt.Println()
}

// 判断环形队列是否满
func (this *CircleQueue) IsFull() bool {
	return (this.tail+1)%this.maxSize == this.head
}

// 判断环形队列是否空
func (this *CircleQueue) IsEmpty() bool {
	return this.tail == this.head
}

// 取出环形队列有多少个元素
func (this *CircleQueue) Size() int {
	// 这是一个关键的算法
	return (this.tail + this.maxSize - this.head) % this.maxSize
}

func main() {
	// 初始化一个环形队列
	queue := &CircleQueue{
		maxSize: 5,
		head:    0,
		tail:    0,
	}
	var key string
	var val int
	for {
		fmt.Println("1. 输入add 表示添加数据到队列")
		fmt.Println("2. 输入get 表示从队列获取数据")
		fmt.Println("3. 输入show 表示显示队列")
		fmt.Println("4. 输入exit 表示退出")
		fmt.Scanln(&key)
		switch key {
		case "add":
			fmt.Println("输入你要入队列数")
			fmt.Scanln(&val)
			err := queue.Push(val)
			if err != nil {
				fmt.Println(err.Error())
			} else {
				fmt.Println("加入队列ok")
			}
		case "get":
			val, err := queue.Pop()
			if err != nil {
				fmt.Println(err.Error())
			} else {
				fmt.Println("从队列中取出了一个数=", val)
			}
		case "show":
			queue.ListQueue()
		case "exit":
			os.Exit(0)
		}
	}
}
```

## 20.6 链表

### 20.6.1 链表介绍

- 链表是有序的列表，但是它在内存中是存储如下

![图 15](./images/ch20-012.png)

### 20.6.2 单链表的介绍

- 单链表的示意图：

![图 16](./images/ch20-013.png)

- 说明：一般来说，为了比较好的对单链表进行增删改查的操作，我们都会给他设置一个头结点, 头  
结点的作用主要是用来标识链表头，本身这个结点不存放数据。

### 20.6.3 单链表的应用实例

- 案例的说明：  
使用带head 头的单向链表实现–水浒英雄排行榜管理  
完成对英雄人物的增删改查操作，注: 删除和修改,查找可以考虑学员独立完成  
- 第一种方法在添加英雄时，直接添加到链表的尾部  
- 代码实现：

```go
package main

import (
	"fmt"
)

// 定义一个 HeroNode
type HeroNode struct {
	no       int
	name     string
	nickname string
	next     *HeroNode // 指向下一个结点
}

// 第一种插入方法：在单链表的最后加入
func InsertHeroNode(head *HeroNode, newHeroNode *HeroNode) {
	// 1. 先找到该链表的最后一个结点
	// 2. 创建一个辅助结点
	temp := head
	for {
		if temp.next == nil { // 表示找到最后
			break
		}
		temp = temp.next // 让 temp 不断指向下一个结点
	}
	// 3. 将 newHeroNode 加入到链表的最后
	temp.next = newHeroNode
}

// 第二种插入方法：根据 no 的编号从小到大插入
func InsertHeroNode2(head *HeroNode, newHeroNode *HeroNode) {
	// 1. 找到适当的结点
	// 2. 创建一个辅助结点
	temp := head
	flag := true
	// 让插入结点的 no，和 temp 的下一个结点的 no 比较
	for {
		if temp.next == nil { // 说明到链表的最后
			break
		} else if temp.next.no > newHeroNode.no {
			// 说明 newHeroNode 就应该插入到 temp 后面
			break
		} else if temp.next.no == newHeroNode.no {
			// 说明链表中已经有这个 no，就不能插入
			flag = false
			break
		}
		temp = temp.next
	}
	if !flag {
		fmt.Println("对不起，已经存在no=", newHeroNode.no)
		return
	}
	newHeroNode.next = temp.next
	temp.next = newHeroNode
}

// 显示链表的所有结点信息
func ListHeroNode(head *HeroNode) {
	temp := head
	if temp.next == nil {
		fmt.Println("空空如也。。。。")
		return
	}
	for {
		fmt.Printf("[%d , %s , %s]==>", temp.next.no,
			temp.next.name, temp.next.nickname)
		temp = temp.next
		if temp.next == nil {
			break
		}
	}
}

func main() {
	// 1. 先创建一个头结点
	head := &HeroNode{}

	// 2. 创建新的 HeroNode
	hero1 := &HeroNode{
		no:       1,
		name:     "宋江",
		nickname: "及时雨",
	}
	hero2 := &HeroNode{
		no:       2,
		name:     "卢俊义",
		nickname: "玉麒麟",
	}
	hero3 := &HeroNode{
		no:       3,
		name:     "林冲",
		nickname: "豹子头",
	}
	hero4 := &HeroNode{
		no:       3,
		name:     "吴用",
		nickname: "智多星",
	}

	// 3. 加入
	InsertHeroNode2(head, hero3)
	InsertHeroNode2(head, hero1)
	InsertHeroNode2(head, hero2)
	InsertHeroNode2(head, hero4)

	// 4. 显示
	ListHeroNode(head)
}
```

- 删除结点：

```go
//删除一个结点
func DelHerNode(head *HeroNode, id int) {
	temp := head
	flag := false
	//找到要删除结点的no，和temp的下一个结点的no比较
	for {
		if temp.next == nil { //说明到链表的最后
			break
		} else if temp.next.no == id {
			//说明我们找到了.
			flag = true
			break
		}
		temp = temp.next
	}
	if flag { //找到, 删除

		temp.next = temp.next.next
	} else {
		fmt.Println("sorry, 要删除的id不存在")
	}
}
```

### 20.6.4 双向链表的应用实例

使用带 head 头的双向链表实现 - 水浒英雄排行榜管理
单向链表的缺点分析：

1. 单向链表，查找的方向只能是一个方向，而双向链表可以向前或者向后查找。
2. 单向链表不能自我删除，需要靠辅助节点，而双向链表，则可以自我删除，所以前面我们单链表删除时节点，总是找到 temp 的下一个节点来删除的（认真体会）。

- 示意图

![图 19](./images/ch20-014.png)

- 代码实现

```go
package main

import (
	"fmt"
)

// 定义一个 HeroNode
type HeroNode struct {
	no       int
	name     string
	nickname string
	pre      *HeroNode // 指向前一个结点
	next     *HeroNode // 指向下一个结点
}

// 第一种插入方法：在双向链表的最后加入
func InsertHeroNode(head *HeroNode, newHeroNode *HeroNode) {
	// 1. 先找到该链表的最后一个结点
	// 2. 创建一个辅助结点
	temp := head
	for {
		if temp.next == nil { // 表示找到最后
			break
		}
		temp = temp.next // 让 temp 不断指向下一个结点
	}
	// 3. 将 newHeroNode 加入到链表的最后
	temp.next = newHeroNode
	newHeroNode.pre = temp
}

// 第二种插入方法：根据 no 的编号从小到大插入
func InsertHeroNode2(head *HeroNode, newHeroNode *HeroNode) {
	// 1. 找到适当的结点
	// 2. 创建一个辅助结点
	temp := head
	flag := true
	// 让插入结点的 no，和 temp 的下一个结点的 no 比较
	for {
		if temp.next == nil { // 说明到链表的最后
			break
		} else if temp.next.no > newHeroNode.no {
			// 说明 newHeroNode 就应该插入到 temp 后面
			break
		} else if temp.next.no == newHeroNode.no {
			// 说明链表中已经有这个 no，就不能插入
			flag = false
			break
		}
		temp = temp.next
	}
	if !flag {
		fmt.Println("对不起，已经存在no=", newHeroNode.no)
		return
	}
	newHeroNode.next = temp.next
	newHeroNode.pre = temp
	if temp.next != nil {
		temp.next.pre = newHeroNode
	}
	temp.next = newHeroNode
}

// 双向链表删除一个结点
func DelHerNode(head *HeroNode, id int) {
	temp := head
	flag := false
	// 找到要删除结点的 no，和 temp 的下一个结点的 no 比较
	for {
		if temp.next == nil { // 说明到链表的最后
			break
		} else if temp.next.no == id {
			// 说明我们找到了
			flag = true
			break
		}
		temp = temp.next
	}
	if flag { // 找到，删除
		temp.next = temp.next.next
		if temp.next != nil {
			temp.next.pre = temp
		}
	} else {
		fmt.Println("sorry, 要删除的id 不存在")
	}
}

// 正向显示链表的所有结点信息
func ListHeroNode(head *HeroNode) {
	temp := head
	if temp.next == nil {
		fmt.Println("空空如也。。。。")
		return
	}
	for {
		fmt.Printf("[%d , %s , %s]==>", temp.next.no,
			temp.next.name, temp.next.nickname)
		temp = temp.next
		if temp.next == nil {
			break
		}
	}
}

// 逆向显示链表
func ListHeroNode2(head *HeroNode) {
	temp := head
	if temp.next == nil {
		fmt.Println("空空如也。。。。")
		return
	}
	// 让 temp 定位到双向链表的最后结点
	for {
		if temp.next == nil {
			break
		}
		temp = temp.next
	}
	// 逆序遍历这个链表
	for {
		fmt.Printf("[%d , %s , %s]==>", temp.no,
			temp.name, temp.nickname)
		temp = temp.pre
		if temp.pre == nil {
			break
		}
	}
}

func main() {
	// 1. 先创建一个头结点
	head := &HeroNode{}

	// 2. 创建新的 HeroNode
	hero1 := &HeroNode{
		no:       1,
		name:     "宋江",
		nickname: "及时雨",
	}
	hero2 := &HeroNode{
		no:       2,
		name:     "卢俊义",
		nickname: "玉麒麟",
	}
	hero3 := &HeroNode{
		no:       3,
		name:     "林冲",
		nickname: "豹子头",
	}

	InsertHeroNode(head, hero1)
	InsertHeroNode(head, hero2)
	InsertHeroNode(head, hero3)
	ListHeroNode(head)
	fmt.Println("逆序打印")
	ListHeroNode2(head)
}
```

### 20.6.5 单向环形链表的应用场景

![图 20](./images/ch20-015.png)

### 20.6.6 环形单向链表介绍

![图 21](./images/ch20-016.png)

### 20.6.7 环形的单向链表的案例

完成对单向环形链表的添加结点，删除结点和显示.

```go
package main

import (
	"fmt"
)

// 定义猫的结构体结点
type CatNode struct {
	no   int // 猫猫的编号
	name string
	next *CatNode
}

func InsertCatNode(head *CatNode, newCatNode *CatNode) {
	// 判断是不是添加第一只猫
	if head.next == nil {
		head.no = newCatNode.no
		head.name = newCatNode.name
		head.next = head // 构成一个环形
		fmt.Println(newCatNode, "加入到环形的链表")
		return
	}
	// 定义一个临时变量，找到环形的最后结点
	temp := head
	for {
		if temp.next == head {
			break
		}
		temp = temp.next
	}
	// 加入到链表中
	temp.next = newCatNode
	newCatNode.next = head
}

// 输出这个环形的链表
func ListCircleLink(head *CatNode) {
	fmt.Println("环形链表的情况如下：")
	temp := head
	if temp.next == nil {
		fmt.Println("空空如也的环形链表...")
		return
	}
	for {
		fmt.Printf("猫的信息为=[id=%d name=%s] ->\n", temp.no, temp.name)
		if temp.next == head {
			break
		}
		temp = temp.next
	}
}

// 删除一只猫
func DelCatNode(head *CatNode, id int) *CatNode {
	temp := head
	helper := head
	// 空链表
	if temp.next == nil {
		fmt.Println("这是一个空的环形链表，不能删除")
		return head
	}
	// 如果只有一个结点
	if temp.next == head {
		if temp.no == id {
			temp.next = nil
		}
		return head
	}
	// 将 helper 定位到链表最后
	for {
		if helper.next == head {
			break
		}
		helper = helper.next
	}
	// 如果有两个及以上结点
	flag := true
	for {
		if temp.next == head { // 比较到最后一个（最后一个还没比较）
			break
		}
		if temp.no == id {
			if temp == head { // 说明删除的是头结点
				head = head.next
			}
			helper.next = temp.next
			fmt.Printf("猫猫=%d\n", id)
			flag = false
			break
		}
		temp = temp.next     // 移动【比较】
		helper = helper.next // 移动【找到要删除的结点 helper】
	}
	// 这里还要再比较一次
	if flag { // 如果 flag 为真，则上面没有删除
		if temp.no == id {
			helper.next = temp.next
			fmt.Printf("猫猫=%d\n", id)
		} else {
			fmt.Printf("对不起，没有no=%d\n", id)
		}
	}
	return head
}

func main() {
	// 初始化一个环形链表的头结点
	head := &CatNode{}

	// 创建猫
	cat1 := &CatNode{
		no:   1,
		name: "tom",
	}
	cat2 := &CatNode{
		no:   2,
		name: "tom2",
	}
	cat3 := &CatNode{
		no:   3,
		name: "tom3",
	}

	InsertCatNode(head, cat1)
	InsertCatNode(head, cat2)
	InsertCatNode(head, cat3)
	ListCircleLink(head)

	head = DelCatNode(head, 30)
	fmt.Println()
	fmt.Println()
	fmt.Println()
	ListCircleLink(head)
}
```

作业:

### 20.6.8 环形单向链表的应用实例

- Josephu问题  
Josephu问题为：设编号为1，2，… n 的n 个人围坐一圈，约定编号为k（1<=k<=n）的人从1  
开始报数，数到m 的那个人出列，它的下一位又从1 开始报数，数到m 的那个人又出列，依次类推，  
直到所有人出列为止，由此产生一个出队编号的序列。  
- 提示  
用一个不带头结点的循环链表来处理Josephu 问题：先构成一个有n 个结点的单循环链表，然后  
由k 结点起从1 开始计数，计到m 时，对应结点从链表中删除，然后再从被删除结点的下一个结点又  
从1 开始计数，直到最后一个结点从链表中删除算法结束。  
- 示意图说明

![图 22](./images/ch20-017.png)

- 走代码：

```go
package main

import (
	"fmt"
)

// 小孩的结构体
type Boy struct {
	No   int  // 编号
	Next *Boy // 指向下一个小孩的指针[默认值是nil]
}

// 构成单向的环形链表
// num ：表示小孩的个数
// *Boy : 返回该环形链表的第一个小孩的指针
func AddBoy(num int) *Boy {
	first := &Boy{}  // 空结点
	curBoy := &Boy{} // 空结点
	if num < 1 {
		fmt.Println("num 的值不对")
		return first
	}
	// 循环构建这个环形链表
	for i := 1; i <= num; i++ {
		boy := &Boy{
			No: i,
		}
		// 构成循环链表需要一个辅助指针
		// 第一个小孩比较特殊
		if i == 1 {
			first = boy // 不要动
			curBoy = boy
			curBoy.Next = first
		} else {
			curBoy.Next = boy
			curBoy = boy
			curBoy.Next = first // 构造环形链表
		}
	}
	return first
}

// 显示单向的环形链表[遍历]
func ShowBoy(first *Boy) {
	if first.Next == nil {
		fmt.Println("链表为空，没有小孩...")
		return
	}
	// 创建一个指针帮助遍历（至少有一个小孩）
	curBoy := first
	for {
		fmt.Printf("小孩编号=%d ->", curBoy.No)
		if curBoy.Next == first {
			break
		}
		curBoy = curBoy.Next
	}
}

/*
设编号为1，2，… n 的n 个人围坐一圈，约定编号为k（1<=k<=n）
的人从1 开始报数，数到m 的那个人出列，它的下一位又从1 开始报数，
数到m 的那个人又出列，依次类推，直到所有人出列为止，由此产生一个出队编号的序列
*/

// 分析思路
// 1. 编写一个函数 PlayGame(first *Boy, startNo int, countNum int)
// 2. 使用算法，按照要求在环形链表中留下最后一个人
func PlayGame(first *Boy, startNo int, countNum int) {
	// 1. 空链表单独处理
	if first.Next == nil {
		fmt.Println("空的链表，没有小孩")
		return
	}
	// 2. 定义辅助指针，帮助删除小孩
	tail := first
	// 3. 让 tail 指向环形链表的最后一个小孩（删除时需要用到）
	for {
		if tail.Next == first {
			break
		}
		tail = tail.Next
	}
	// 4. 让 first 移动到 startNo（后面删除小孩以 first 为准）
	for i := 1; i <= startNo-1; i++ {
		first = first.Next
		tail = tail.Next
	}
	fmt.Println()
	// 5. 开始数 countNum，然后删除 first 指向的小孩
	for {
		// 数 countNum-1 次
		for i := 1; i <= countNum-1; i++ {
			first = first.Next
			tail = tail.Next
		}
		fmt.Printf("小孩编号为%d 出圈\n", first.No)
		// 删除 first 指向的小孩
		first = first.Next
		tail.Next = first
		// 如果 tail == first，圈子中只有一个小孩
		if tail == first {
			break
		}
	}
	fmt.Printf("小孩编号为%d 出圈\n", first.No)
}

func main() {
	first := AddBoy(500)
	ShowBoy(first)
	PlayGame(first, 20, 31)
}
```

## 20.7 排序

### 20.7.1 排序的介绍

排序是将一组数据，依指定的顺序进行排列的过程, 常见的排序：  
1. 冒泡排序  
2. 选择排序  
3. 插入排序  
4. 快速排序

### 20.7.2 冒泡排序

冒泡排序（Bubble Sorting）的基本思想是：通过对待排序序列从后向前（从下标较大的元素开始），依次比较相邻元素的排序码，若发现逆序则交换，使排序码较小的元素逐渐从后部移向前部（从下标较大的单元移向下标较小的单元），就象水底下的气泡一样逐渐向上冒。

因为排序的过程中，各元素不断接近自己的位置，如果一趟比较下来没有进行过交换，就说明序列有序，因此要在排序过程中设置一个标志 `flag` 判断元素是否进行过交换。从而减少不必要的比较。

冒泡排序，在讲解数组时，已经讲过了。

### 20.7.3 选择排序基本介绍

选择式排序也属于内部排序法，是从欲排序的数据中，按指定的规则选出某一元素，经过和其他  
元素重整，再依原则交换位置后达到排序的目的。

### 20.7.4 选择排序思想:

选择排序（select sorting）也是一种简单的排序方法。它的基本思想是：第一次从R[0]~R[n-1]中选  
取最小值，与R[0]交换，第二次从R[1]~R[n-1]中选取最小值，与R[1]交换，第三次从R[2]~R[n-1]中选  
取最小值，与R[2]交换，…，第i 次从R[i-1]~R[n-1]中选取最小值，与R[i-1]交换，…, 第n-1 次从  
R[n-2]~R[n-1]中选取最小值，与R[n-2]交换，总共通过n-1 次，得到一个按排序码从小到大排列的有序  
序列。

### 20.7.5 选择排序的示意图

![图 24](./images/ch20-018.png)

### 20.7.6 代码实现

```go
func SelectSort(arr *[6]int) {

	//标准的访问方式
	//(*arr)[1] = 600 等价于 arr[1] = 900
	//arr[1] = 900
	//1. 先完成将第一个最大值和 arr[0] => 先易后难

	//1 假设  arr[0] 最大值

	for j := 0; j < len(arr) - 1; j++ {

		max := arr[j]
		maxIndex := j
		//2. 遍历后面 1---[len(arr) -1] 比较
		for i := j + 1; i < len(arr); i++ {
			if max < arr[i] { //找到真正的最大值
				max = arr[i]
				maxIndex = i
			}
		}
		//交换
		if maxIndex != j {
			arr[j], arr[maxIndex] = arr[maxIndex], arr[j]
		}

		fmt.Printf("第%d次 %v\n  ", j+1 ,*arr)
```

![图 26](./images/ch20-019.jpg)

### 20.7.7 插入排序法介绍:

插入式排序属于内部排序法，是对于欲排序的元素以插入的方式找寻该元素的适当位置，以达到排序的目的。

### 20.7.8 插入排序法思想:

插入排序（Insertion Sorting）的基本思想是：把n 个待排序的元素看成为一个有序表和一个无序表，开始时有序表中只包含一个元素，无序表中包含有n-1 个元素，排序过程中每次从无序表中取出第一个元素，把它的排序码依次与有序表元素的排序码进行比较，将它插入到有序表中的适当位置，使之成  
为新的有序表。

### 20.7.9 插入排序的示意图

![图 27](./images/ch20-020.png)

### 20.7.10 插入排序法应用实例

![图 28](./images/ch20-021.png)

### 20.7.11 插入排序的代码实现

```go
func InsertSort(arr *[7]int) {

	//完成第一次，给第二个元素找到合适的位置并插入

	for i := 1; i < len(arr); i++ {

		insertVal := arr[i]
		insertIndex := i - 1 // 下标

		//从大到小
		for insertIndex >= 0 && arr[insertIndex] < insertVal {
			arr[insertIndex + 1] = arr[insertIndex] // 数据后移
			insertIndex--
		}
		//插入
		if insertIndex + 1 != i {
			arr[insertIndex + 1] = insertVal
		}
		fmt.Printf("第%d次插入后 %v\n",i, *arr)
	}
```

### 20.7.12 快速排序法介绍

快速排序（Quicksort）是对冒泡排序的一种改进。基本思想是：通过一趟排序将要排序的数据分割成独立的两部分，其中一部分的所有数据都比另外一部分的所有数据都要小，然后再按此方法对这两部分数据分别进行快速排序，整个排序过程可以递归进行，以此达到整个数据变成有序序列

### 20.7.13 快速排序法示意图

![图 30](./images/ch20-022.png)

### 20.7.14 快速排序法应用实例

要求：对 `[-9,78,0,23,-56,70]` 进行从小到大的排序，要求使用快速排序法。【测试 8w 和 800w】

说明【验证分析】

1. 如果取消左右递归，结果是 `-9 -567 0 23 78 70`
2. 如果取消右递归，结果是 `-567 -9 0 23 78 70`
3. 如果取消左递归，结果是 `-9 -567 0 23 78 70`

### 20.7.15 快速排序法的代码实现

```go
package main

import (
	"fmt"
)

// 快速排序
// 说明
// 1. left 表示数组左边的下标
// 2. right 表示数组右边的下标
// 3. array 表示要排序的数组
func QuickSort(left int, right int, array *[9]int) {
	l := left
	r := right
	// pivot 是中轴，支点
	pivot := array[(left+right)/2]
	temp := 0
	// for 循环的目标是将比 pivot 小的数放到左边
	// 比 pivot 大的数放到右边
	for l < r {
		// 从 pivot 的左边找到大于等于 pivot 的值
		for array[l] < pivot {
			l++
		}
		// 从 pivot 的右边找到小于等于 pivot 的值
		for array[r] > pivot {
			r--
		}
		// l >= r 表明本次分解任务完成
		if l >= r {
			break
		}
		// 交换
		temp = array[l]
		array[l] = array[r]
		array[r] = temp
		// 优化
		if array[l] == pivot {
			r--
		}
		if array[r] == pivot {
			l++
		}
	}
	// 如果 l == r，再移动下
	if l == r {
		l++
		r--
	}
	// 向左递归
	if left < r {
		QuickSort(left, r, array)
	}
	// 向右递归
	if right > l {
		QuickSort(l, right, array)
	}
}

func main() {
	arr := [9]int{-9, 78, 0, 23, -567, 70, 123, 90, -23}
	fmt.Println("初始", arr)
	// 调用快速排序
	QuickSort(0, len(arr)-1, &arr)
	fmt.Println("main..")
	fmt.Println(arr)
}
```

### 20.7.16 三种排序方法的速度的分析

## 20.8 栈

### 20.8.1 看一个实际需求
请输入一个表达式
计算式：`[7*2*2-5+1-5+3-3]` 点击计算
请问：计算机底层是如何运算得到结果的？注意不是简单的把算式列出运算，因为我们看这个算式 `7 * 2 * 2 - 5`，但是计算机怎么理解这个算式的（对计算机而言，它接收到的就是一个字符串），我们讨论的是这个问题。-> 栈

### 20.8.2 栈的介绍

有些程序员也把栈称为堆栈, 即栈和堆栈是同一个概念  
1. 栈的英文为(stack)  
2. 栈是一个先入后出(FILO-First In Last Out)的有序列表。  
3. 栈(stack)是限制线性表中元素的插入和删除只能在线性表的同一端进行的一种特殊线性表。允许插入和删除的一端，为变化的一端，称为栈顶(Top)，另一端为固定的一端，称为栈底(Bottom)。  
4. 根据堆栈的定义可知，最先放入栈中元素在栈底，最后放入的元素在栈顶，而删除元素刚好相  
反，最后放入的元素最先删除，最先放入的元素最后删除

### 20.8.3 栈的入栈和出栈的示意图

![图 33](./images/ch20-023.png)

### 20.8.4 栈的应用场景

1. 子程序的调用：在跳往子程序前，会先将下个指令的地址存到堆栈中，直到子程序执行完后再将地址取出，以回到原来的程序中。  
2. 处理递归调用：和子程序的调用类似，只是除了储存下一个指令的地址外，也将参数、区域变量等数据存入堆栈中。  
3. 表达式的转换与求值。  
4. 二叉树的遍历。  
5. 图形的深度优先(depth 一first)搜索法。

### 20.8.5 栈的案例

1. 用数组模拟栈的使用，由于堆栈是一种有序列表，当然可以使用数组的结构来储存栈的数据内容，下面我们就用数组模拟栈的出栈，入栈等操作。
2. 实现思路分析，并画出示意图

![图 34](./images/ch20-024.png)

3. 对同学们加深栈的理解非常有帮助
4. 课后练习，将老师写的程序改成可以通过终端来入栈、出栈和显示栈数据

-代码实现

```go
package main

import (
	"errors"
	"fmt"
)

// 使用数组来模拟一个栈的使用
type Stack struct {
	MaxTop int    // 表示我们栈最大可以存放数个数
	Top    int    // 表示栈顶，因为栈顶固定，因此我们直接使用Top
	arr    [5]int // 数组模拟栈
}

// 入栈
func (this *Stack) Push(val int) (err error) {

	//先判断栈是否满了
	if this.Top == this.MaxTop-1 {
		fmt.Println("stack full")
		return errors.New("stack full")
	}
	this.Top++
	//放入数据
	this.arr[this.Top] = val
	return
}
```

```go
//出栈
func (this *Stack) Pop() (val int, err error) {
	//判断栈是否空
	if this.Top == -1 {
		fmt.Println("stack empty!")
		return 0, errors.New("stack empty")
	}

	//先取值，再 this.Top--
	val = this.arr[this.Top]
	this.Top--
	return val, nil

}

// 遍历栈，注意需要从栈顶开始遍历
func (this *Stack) List() {
	//先判断栈是否为空
	if this.Top == -1 {
		fmt.Println("stack empty")
		return
	}
	fmt.Println("栈的情况如下： ")
	for i := this.Top; i >= 0; i-- {
		fmt.Printf("arr[%d]=%d\n", i, this.arr[i])
	}
}
```

### 20.8.6 栈实现综合计算器

- 分析了实现的思路

![图 37](./images/ch20-025.png)

- 代码实现

```go
package main

import (
	"errors"
	"fmt"
	"strconv"
)

// 使用数组来模拟一个栈的使用
type Stack struct {
	MaxTop int     // 表示栈最大可以存放数的个数
	Top    int     // 表示栈顶
	arr    [20]int // 数组模拟栈
}

// 入栈
func (this *Stack) Push(val int) (err error) {
	if this.Top == this.MaxTop-1 {
		fmt.Println("stack full")
		return errors.New("stack full")
	}
	this.Top++
	this.arr[this.Top] = val
	return
}

// 出栈
func (this *Stack) Pop() (val int, err error) {
	if this.Top == -1 {
		fmt.Println("stack empty!")
		return 0, errors.New("stack empty")
	}
	val = this.arr[this.Top]
	this.Top--
	return val, nil
}

// 遍历栈，注意需要从栈顶开始遍历
func (this *Stack) List() {
	if this.Top == -1 {
		fmt.Println("stack empty")
		return
	}
	fmt.Println("栈的情况如下：")
	for i := this.Top; i >= 0; i-- {
		fmt.Printf("arr[%d]=%d\n", i, this.arr[i])
	}
}

// 判断一个字符是不是运算符 [+, -, *, /]
func (this *Stack) IsOper(val int) bool {
	if val == 42 || val == 43 || val == 45 || val == 47 {
		return true
	}
	return false
}

// 运算方法
func (this *Stack) Cal(num1 int, num2 int, oper int) int {
	res := 0
	switch oper {
	case 42:
		res = num2 * num1
	case 43:
		res = num2 + num1
	case 45:
		res = num2 - num1
	case 47:
		res = num2 / num1
	default:
		fmt.Println("运算符错误.")
	}
	return res
}

// 返回某个运算符的优先级 [* / => 1, + - => 0]
func (this *Stack) Priority(oper int) int {
	res := 0
	if oper == 42 || oper == 47 {
		res = 1
	} else if oper == 43 || oper == 45 {
		res = 0
	}
	return res
}

func main() {
	// 数栈
	numStack := &Stack{
		MaxTop: 20,
		Top:    -1,
	}
	// 符号栈
	operStack := &Stack{
		MaxTop: 20,
		Top:    -1,
	}
	exp := "30+30*6-4-6"
	index := 0
	num1 := 0
	num2 := 0
	oper := 0
	result := 0
	keepNum := ""

	for {
		// 处理多位数
		ch := exp[index : index+1]
		temp := int([]byte(ch)[0]) // 字符对应的 ASCII 码
		if operStack.IsOper(temp) { // 说明是符号
			if operStack.Top == -1 { // 空栈，直接入栈
				operStack.Push(temp)
			} else {
				// 如果符号栈栈顶运算符优先级 >= 当前运算符，
				// 就从符号栈 pop，并从数栈 pop 两个数运算，
				// 结果再入数栈，当前符号再入符号栈
				if operStack.Priority(operStack.arr[operStack.Top]) >=
					operStack.Priority(temp) {
					num1, _ = numStack.Pop()
					num2, _ = numStack.Pop()
					oper, _ = operStack.Pop()
					result = operStack.Cal(num1, num2, oper)
					numStack.Push(result)
					operStack.Push(temp)
				} else {
					operStack.Push(temp)
				}
			}
		} else { // 说明是数
			keepNum += ch
			// 如果已经到表达式最后，直接将 keepNum 入栈
			if index == len(exp)-1 {
				val, _ := strconv.ParseInt(keepNum, 10, 64)
				numStack.Push(int(val))
			} else {
				// 向 index 后面测试看看是不是运算符
				if operStack.IsOper(int([]byte(exp[index+1 : index+2])[0])) {
					val, _ := strconv.ParseInt(keepNum, 10, 64)
					numStack.Push(int(val))
					keepNum = ""
				}
			}
		}
		// 判断 index 是否已经扫描到表达式最后
		if index+1 == len(exp) {
			break
		}
		index++
	}

	// 扫描完毕后，依次从符号栈取符号、从数栈取两个数运算，
	// 结果入数栈，直到符号栈为空
	for {
		if operStack.Top == -1 {
			break
		}
		num1, _ = numStack.Pop()
		num2, _ = numStack.Pop()
		oper, _ = operStack.Pop()
		result = operStack.Cal(num1, num2, oper)
		numStack.Push(result)
	}

	res, _ := numStack.Pop()
	fmt.Printf("表达式%s = %v\n", exp, res)
}
```

## 20.9 递归

### 20.9.1 递归的一个应用场景[迷宫问题]

![图 38](./images/ch20-026.png)

### 20.9.2 递归的概念

简单的说: 第归就是函数/方法自己调用自己,每次调用时传入不同的变量.第归有助于编程者解决复杂的问题,同时可以让代码变得简洁。

### 20.9.3 递归快速入门

我列举两个小案例,来帮助大家理解递归，递归在讲函数时已经讲过(当时讲的相对比较简单)，这里在给大家回顾一下递归调用机制  
1. 打印问题  
2. 阶乘问题  
3. 快速入门的示意图

![图 39：递归调用与函数栈](./images/ch20-027.png)

### 20.9.4 递归用于解决什么样的问题

1. 各种数学问题如: 8 皇后问题, 汉诺塔, 阶乘问题, 迷宫问题, 球和篮子的问题(google 编程大赛)  
2. 将用栈解决的问题-->第归代码比较简洁

### 20.9.5 递归需要遵守的重要原则

1. 执行一个函数时，就创建一个新的受保护的独立空间(新函数栈)  
2. 函数的局部变量是独立的，不会相互影响, 如果希望各个函数栈使用同一个数据，使用引用传递  
3. 递归必须向退出递归的条件逼近【程序员自己必须分析】，否则就是无限递归，死龟了:)  
4. 当一个函数执行完毕，或者遇到return，就会返回，遵守谁调用，就将结果返回给谁，同时当函数执行完毕或者返回时，该函数本身也会被系统销毁

### 20.9.6 举一个比较综合的案例,迷宫问题

![图 40](./images/ch20-028.png)

- 走代码：

```go
package main

import (
	"fmt"
)

// 编写一个函数，完成老鼠找路
// myMap *[8][7]int: 地图，保证是同一个地图，使用引用
// i, j 表示对地图的哪个点进行测试
func SetWay(myMap *[8][7]int, i int, j int) bool {
	// 分析出什么情况下就找到出路
	// myMap[6][5] == 2
	if myMap[6][5] == 2 {
		return true
	}
	// 说明要继续找
	if myMap[i][j] == 0 { // 如果这个点是可以探测
		// 假设这个点是可以通，但是需要探测上下左右
		// 策略：下右上左
		myMap[i][j] = 2
		if SetWay(myMap, i+1, j) { // 下
			return true
		} else if SetWay(myMap, i, j+1) { // 右
			return true
		} else if SetWay(myMap, i-1, j) { // 上
			return true
		} else if SetWay(myMap, i, j-1) { // 左
			return true
		}
		// 死路
		myMap[i][j] = 3
		return false
	}
	// 说明这个点不能探测，为1，是墙
	return false
}

func main() {
	// 先创建一个二维数组，模拟迷宫
	// 规则
	// 1. 如果元素的值为1，就是墙
	// 2. 如果元素的值为0，是没有走过的点
	// 3. 如果元素的值为2，是一个通路
	// 4. 如果元素的值为3，是走过的点，但是走不通
	var myMap [8][7]int

	// 先把地图的最上和最下设置为1
	for i := 0; i < 7; i++ {
		myMap[0][i] = 1
		myMap[7][i] = 1
	}
	// 先把地图的最左和最右设置为1
	for i := 0; i < 8; i++ {
		myMap[i][0] = 1
		myMap[i][6] = 1
	}
	myMap[3][1] = 1
	myMap[3][2] = 1
	myMap[1][2] = 1
	myMap[2][2] = 1

	// 输出地图
	for i := 0; i < 8; i++ {
		for j := 0; j < 7; j++ {
			fmt.Print(myMap[i][j], " ")
		}
		fmt.Println()
	}

	// 使用测试
	SetWay(&myMap, 1, 1)
	fmt.Println("探测完毕....")

	// 输出地图
	for i := 0; i < 8; i++ {
		for j := 0; j < 7; j++ {
			fmt.Print(myMap[i][j], " ")
		}
		fmt.Println()
	}
}
```

- 课后思考题：  
思考: 如何求出最短路径?

## 20.10 哈希表(散列)

### 20.10.1 实际的需求

google 公司的一个上机题:  
有一个公司,当有新的员工来报道时,要求将该员工的信息加入(id,性别,年龄,住址..),当输入该员工的id 时,要求查找到该员工的所有信息.  
要求: 不使用数据库,尽量节省内存,速度越快越好=>哈希表(散列)

### 20.10.2 哈希表的基本介绍

散列表（Hash table，也叫哈希表），是根据关键码值(Key value)而直接进行访问的数据结构。也就是说，它通过把关键码值映射到表中一个位置来访问记录，以加快查找的速度。这个映射函数叫做散列函数，存放记录的数组叫做散列表。

![图 41](./images/ch20-029.png)

### 20.10.3 使用hashtable 来实现一个雇员的管理系统[增删改查]

- 应用实例google 公司的一个上机题:  
有一个公司,当有新的员工来报道时,要求将该员工的信息加入(id,性别,年龄,住址..),当输入该员工的id 时,要求查找到该员工的所有信息.  

- 要求:  
1. 不使用数据库,尽量节省内存,速度越快越好=>哈希表(散列)  
2. 添加时，保证按照雇员的id 从低到高插入  

- 思路分析  
1. 使用链表来实现哈希表, 该链表不带表头[即: 链表的第一个结点就存放雇员信息]  
2. 思路分析并画出示意图

![图 42](./images/ch20-030.png)

3. 代码实现[增删改查(显示所有员工，按id 查询)]

```go
package main

import (
	"fmt"
)

// 定义 emp
type Emp struct {
	Id   int
	Name string
	Next *Emp
}

// 定义 EmpLink
// EmpLink 不带表头，即第一个结点就存放雇员
type EmpLink struct {
	Head *Emp
}

// 添加员工，保证添加时编号从小到大
func (this *EmpLink) Insert(emp *Emp) {
	cur := this.Head   // 辅助指针
	var pre *Emp = nil // 辅助指针，在 cur 前面
	// 如果当前 EmpLink 是空链表
	if cur == nil {
		this.Head = emp
		return
	}
	// 不是空链表，给 emp 找到对应位置并插入
	// 思路：让 cur 和 emp 比较，让 pre 保持在 cur 前面
	for {
		if cur != nil {
			if cur.Id > emp.Id {
				// 找到位置
				break
			}
			pre = cur // 保证同步
			cur = cur.Next
		} else {
			break
		}
	}
	// 退出时，看下是否将 emp 添加到链表最后或中间
	if pre == nil {
		// 插入到表头
		this.Head = emp
		emp.Next = cur
		return
	}
	pre.Next = emp
	emp.Next = cur
}

// 显示链表的信息
func (this *EmpLink) ShowLink(no int) {
	if this.Head == nil {
		fmt.Printf("链表%d 为空\n", no)
		return
	}
	cur := this.Head // 辅助指针
	for {
		if cur != nil {
			fmt.Printf("链表%d 雇员id=%d 名字=%s ->", no, cur.Id, cur.Name)
			cur = cur.Next
		} else {
			break
		}
	}
	fmt.Println() // 换行处理
}

// 定义 hashtable，含有一个链表数组
type HashTable struct {
	LinkArr [7]EmpLink
}

// 给 HashTable 编写 Insert 雇员的方法
func (this *HashTable) Insert(emp *Emp) {
	// 使用散列函数，确定将该雇员添加到哪个链表
	linkNo := this.HashFun(emp.Id)
	// 使用对应的链表添加
	this.LinkArr[linkNo].Insert(emp)
}

// 显示 hashtable 的所有雇员
func (this *HashTable) ShowAll() {
	for i := 0; i < len(this.LinkArr); i++ {
		this.LinkArr[i].ShowLink(i)
	}
}

// 编写一个散列方法
func (this *HashTable) HashFun(id int) int {
	return id % 7 // 得到一个值，就是对应的链表下标
}

func main() {
	key := ""
	id := 0
	name := ""
	var hashtable HashTable
	for {
		fmt.Println("===============雇员系统菜单============")
		fmt.Println("input 表示添加雇员")
		fmt.Println("show表示显示雇员")
		fmt.Println("find表示查找雇员")
		fmt.Println("exit表示退出系统")
		fmt.Println("请输入你的选择")
		fmt.Scanln(&key)
		switch key {
		case "input":
			fmt.Println("输入雇员id")
			fmt.Scanln(&id)
			fmt.Println("输入雇员name")
			fmt.Scanln(&name)
			emp := &Emp{
				Id:   id,
				Name: name,
			}
			hashtable.Insert(emp)
		case "show":
			hashtable.ShowAll()
		case "exit":
			return
		default:
			fmt.Println("输入错误")
		}
	}
}
```
