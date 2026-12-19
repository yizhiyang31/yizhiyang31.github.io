---
title: 第 17 章 反射
excerpt: 第 17 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 17.1 先看一个问题，反射的使用场景

```go
package main

import (
	"encoding/json"
	"fmt"
)

type Monster struct {
	Name string  `json:"monsterName"`
	Age  int     `json:"monsterAge"`
	Sal  float64 `json:"monsterSal"`
	Sex  string  `json:"monsterSex"`
}

func main() {
	m := Monster{
		Name: "玉兔精",
		Age:  20,
		Sal:  888.99,
		Sex:  "female",
	}
	data, _ := json.Marshal(m)
	fmt.Println("json result:", string(data))
}
```

输出结果：  
```json
json result: {"monsterName":"玉兔精","monsterAge":20,"monsterSal":888.99,"monsterSex":"female"}
```

思考问题：  
为什么序列化后，key-val 的key值是 结构体 Tag的值，而不是字段的名称，比如：不是Name 而是："monsterName":"玉兔精"

引出反射：  
(note: 学习reflect后，回头来解决)

## 17.2 使用反射机制，编写函数的适配器, 桥连接

要求如下：

1. 定义两个匿名函数

```go
test1 := func(v1 int, v2 int) {
	t.Log(v1, v2)
}

test2 := func(v1 int, v2 int, s string) {
	t.Log(v1, v2, s)
}
```

2. 定义一个适配器函数用作统一处理接口，其大致结构如下：

```go
bridge := func(call interface{}, args ...interface{}) {
	// 内容
}

// 实现调用test1对应的函数
bridge(test1, 1, 2)

// 实现调用test2对应的函数
bridge(test2, 1, 2, "test2")
```

3. 要求使用反射机制完成 (note: 学习reflect后，回头来解决)

## 17.3 反射的基本介绍

### 17.3.1 基本介绍

1. 反射可以在运行时动态获取变量的各种信息, 比如变量的类型(type)，类别(kind)  
2. 如果是结构体变量，还可以获取到结构体本身的信息(包括结构体的字段、方法)  
3. 通过反射，可以修改变量的值，可以调用关联的方法。  
4. 使用反射，需要import (“reflect”)  
5. 示意图

<p align="center" style="margin:4px 0;"><img src="./images/ch17-001.png" alt="图 3" style="display:block;width:100%;margin:0 auto;" /></p>

### 17.3.2 反射的应用场景

反射常见应用场景有以下两种  
1. 不知道接口调用哪个函数，根据传入参数在运行时确定调用的具体接口，这种需要对函数或方法反射。例如以下这种桥接模式，比如我前面提出问题。

```go
func bridge(funcPtr interface{}, args ...interface{})
```

第一个参数funcPtr以接口的形式传入函数指针，函数参数args以可变参数的形式传入，bridge函数中可以用反射来动态执行funcPtr函数

2. 对结构体序列化时，如果结构体有指定Tag，也会使用到反射生成对应的字符串。

```go
package main

import (
	"encoding/json"
	"fmt"
)

type Monster struct {
	Name string  `json:"monsterName"`
	Age  int     `json:"monsterAge"`
	Sal  float64 `json:"monsterSal"`
	Sex  string  `json:"monsterSex"`
}

func main() {
	m := Monster{
		Name: "玉兔精",
		Age:  20,
		Sal:  888.99,
		Sex:  "female",
	}
	data, _ := json.Marshal(m)
	fmt.Println("json result:", string(data))
}
```

### 17.3.3 反射重要的函数和概念

1. `reflect.TypeOf(变量名)`, 获取变量的类型，返回reflect.Type类型  
2. `reflect.ValueOf(变量名)`, 获取变量的值，返回reflect.Value类型。reflect.Value是一个结构体类型。【看文档】，通过reflect.Value, 可以获取到关于该变量的很多信息。

![图 6](./images/ch17-002.png)

3. 变量、interface{} 和reflect.Value 是可以相互转换的，这点在实际开发中，会经常使用到。画出示意图

<p align="center" style="margin:4px 0;"><img src="./images/ch17-003.png" alt="图 7" style="display:block;width:100%;margin:0 auto;" /></p>

![图 8](./images/ch17-004.png)

## 17.4 反射的快速入门

### 17.4.1 快速入门说明

- 请编写一个案例，演示对(基本数据类型、interface{}、reflect.Value)进行反射的基本操作  
代码演示，见下面的表格：  
- 请编写一个案例，演示对(结构体类型、interface{}、reflect.Value)进行反射的基本操作  
代码演示：

```go
package main

import (
	"fmt"
	"reflect"
)

// 专门演示反射
func reflectTest01(b interface{}) {
	// 通过反射获取的传入的变量的type , kind, 值
	// 1. 先获取到reflect.Type
	rTyp := reflect.TypeOf(b)
	fmt.Println("rType=", rTyp)
	// 2. 获取到reflect.Value
	rVal := reflect.ValueOf(b)
	n2 := 2 + rVal.Int()
	fmt.Println("n2=", n2)
	fmt.Printf("rVal=%v rVal type=%T\n", rVal, rVal)
	// 下面我们将rVal 转成interface{}
	iV := rVal.Interface()
	// 将interface{} 通过断言转成需要的类型
	num2 := iV.(int)
	fmt.Println("num2=", num2)
}

// 专门演示反射[对结构体的反射]
func reflectTest02(b interface{}) {
	// 通过反射获取的传入的变量的type , kind, 值
	// 1. 先获取到reflect.Type
	rTyp := reflect.TypeOf(b)
	fmt.Println("rType=", rTyp)
	// 2. 获取到reflect.Value
	rVal := reflect.ValueOf(b)
	// 下面我们将rVal 转成interface{}
	iV := rVal.Interface()
	fmt.Printf("iv=%v iv type=%T \n", iV, iV)
	// 将interface{} 通过断言转成需要的类型
	// 这里，我们就简单使用了一带检测的类型断言.
	// 同学们可以使用swtich 的断言形式来做的更加的灵活
	stu, ok := iV.(Student)
	if ok {
		fmt.Printf("stu.Name=%v\n", stu.Name)
	}
}

type Student struct {
	Name string
	Age  int
}

type Monster struct {
	Name string
	Age  int
}

func main() {
	// 请编写一个案例，
	// 演示对(基本数据类型、interface{}、reflect.Value)进行反射的基本操作
	// 1. 先定义一个int
	// var num int = 100
	// reflectTest01(num)
	// 2. 定义一个Student 的实例
	stu := Student{
		Name: "tom",
		Age:  20,
	}
	reflectTest02(stu)
}
```

## 17.5 反射的注意事项和细节

1. reflect.Value.Kind，获取变量的类别，返回的是一个常量

<p align="center" style="margin:4px 0;"><img src="./images/ch17-005.png" alt="图 9" style="display:block;width:100%;margin:0 auto;" /></p>

2. Type 和Kind 的区别  
Type 是类型, Kind 是类别，Type 和Kind 可能是相同的，也可能是不同的.  
比如:var num int = 10num 的Type 是int , Kind 也是int  
比如:var stu Studentstu 的Type 是pkg1.Student , Kind 是struct

3. 通过反射可以运行变量在 `interface{}` 和 `reflect.Value` 之间相互转换，这点在前面画过示意图并在快速入门案例中讲解过，这里我们看下是如何在代码中体现的.

变量 <-------> interface{} <-------> reflect.Value

```go
// 将 reflect.Value 转成 interface{}
iv := v.Interface()
// 下面的 printf 不能使用 iv.Name
fmt.Printf("iv=%v iv=%T \n", iv, iv)
// 将 iv 转成 Student, 使用了类型断言
stu, ok := iv.(Student)
if ok {
	fmt.Printf("%v %T stu.Name=%v\n", stu, stu, stu.Name)
}
```

4. 使用反射的方式来获取变量的值(并返回对应的类型)，要求数据类型匹配，比如x是int, 那么就应该使用 `reflect.Value(x).Int()`, 而不能使用其它的，否则报panic

```go
func (Value) Int
func (v Value) Int() int64
```

返回v持有的有符号整数（表示为int64），如果v的Kind不是Int、Int8、Int16、Int32、Int64会panic

```go
func testInt(b interface{}) {
	val := reflect.ValueOf(b)
	fmt.Printf("v=%v\n", val.Int())
	fmt.Printf("v=%v\n", val.Float()) // 这里会报错/panic
}
```

5. 通过反射的来修改变量, 注意当使用SetXxx 方法来设置需要通过对应的指针类型来完成, 这样才能改变传入的变量的值, 同时需要使用到reflect.Value.Elem()方

```go
func testInt(b interface{}) {
	val := reflect.ValueOf(b)
	fmt.Printf("val type=%T\n", val)
	val.Elem().SetInt(110)
	fmt.Printf("val=%v\n", val)
}
func main() {
	var num int = 20
	testInt(&num)
	fmt.Println("num=", num)
}
```

6. reflect.Value.Elem() 应该如何理解？

<p align="center" style="margin:4px 0;"><img src="./images/ch17-006.png" alt="图 12" style="display:block;width:100%;margin:0 auto;" /></p>

## 17.6 反射课堂练习

1. 给你一个变量var v float64 = 1.2 , 请使用反射来得到它的reflect.Value, 然后获取对应的Type,  
Kind 和值，并将reflect.Value 转换成interface{}, 再将interface{} 转换成float64. [不说：]  
2. 看段代码，判断是否正确，为什么

```go
package main

import (
	"fmt"
	"reflect"
)

func main() {
	var str string = "tom"     //ok
	fs := reflect.ValueOf(str) //ok fs -> string
	fs.SetString("jack")       //error
	fmt.Printf("%v\n", str)
}
```

修改如下：

```go
package main

import (
	"fmt"
	"reflect"
)

func main() {
	var str string = "tom"      // ok
	fs := reflect.ValueOf(&str) // ok fs -> string
	fs.Elem().SetString("jack") // ok
	fmt.Printf("%v\n", str)     // jack
}
```


## 17.7 反射最佳实践

1. 使用反射来遍历结构体的字段，调用结构体的方法，并获取结构体标签的值

```go
package main

import (
	"fmt"
	"reflect"
)

// 定义了一个Monster 结构体
type Monster struct {
	Name  string  `json:"name"`
	Age   int     `json:"monster_age"`
	Score float32 `json:"成绩"`
	Sex   string
}

// 方法，返回两个数的和
func (s Monster) GetSum(n1, n2 int) int {
	return n1 + n2
}

// 方法，接收四个值，给s 赋值
func (s Monster) Set(name string, age int, score float32, sex string) {
	s.Name = name
	s.Age = age
	s.Score = score
	s.Sex = sex
}

// 方法，显示s 的值
func (s Monster) Print() {
	fmt.Println("---start~----")
	fmt.Println(s)
	fmt.Println("---end~----")
}

func TestStruct(a interface{}) {
	// 获取reflect.Type 类型
	typ := reflect.TypeOf(a)
	// 获取reflect.Value 类型
	val := reflect.ValueOf(a)
	// 获取到a 对应的类别
	kd := val.Kind()
	// 如果传入的不是struct，就退出
	if kd != reflect.Struct {
		fmt.Println("expect struct")
		return
	}
	// 获取到该结构体有几个字段
	num := val.NumField()
	fmt.Printf("struct has %d fields\n", num) // 4
	// 变量结构体的所有字段
	for i := 0; i < num; i++ {
		fmt.Printf("Field %d: 值为=%v\n", i, val.Field(i))
		// 获取到struct 标签, 注意需要通过reflect.Type 来获取tag 标签的值
		tagVal := typ.Field(i).Tag.Get("json")
		// 如果该字段于tag 标签就显示，否则就不显示
		if tagVal != "" {
			fmt.Printf("Field %d: tag 为=%v\n", i, tagVal)
		}
	}
	// 获取到该结构体有多少个方法
	numOfMethod := val.NumMethod()
	fmt.Printf("struct has %d methods\n", numOfMethod)
	// var params []reflect.Value
	// 方法的排序默认是按照函数名的排序（ASCII 码）
	val.Method(1).Call(nil) // 获取到第二个方法。调用它
	// 调用结构体的第1 个方法Method(0)
	var params []reflect.Value // 声明了[]reflect.Value
	params = append(params, reflect.ValueOf(10))
	params = append(params, reflect.ValueOf(40))
	res := val.Method(0).Call(params)  // 传入的参数是[]reflect.Value, 返回[]reflect.Value
	fmt.Println("res=", res[0].Int()) // 返回结果, 返回的结果是[]reflect.Value*/
}

func main() {
	// 创建了一个Monster 实例
	var a Monster = Monster{
		Name:  "黄鼠狼精",
		Age:   400,
		Score: 30.8,
	}
	// 将Monster 实例传递给TestStruct 函数
	TestStruct(a)
}
```

2. 使用反射的方式来获取结构体的tag 标签, 遍历字段的值，修改字段值，调用结构体方法(要求：通过传递地址的方式完成, 在前面案例上修改即可)  
3. 定义了两个函数test1 和test2，定义一个适配器函数用作统一处理接口【了解】  
4. 使用反射操作任意结构体类型：【了解】  
5. 使用反射创建并操作结构体

## 17.8 课后作业
要求：  
1. 编写一个 Cal 结构体，有两个字段 Num1, 和 Num2。  
2. 方法 GetSub(name string)  
3. 使用反射遍历 Cal 结构体所有的字段信息.  
4. 使用反射机制完成对 GetSub 的调用，输出形式为 "tom 完成了减法运行，8 - 3 = 5"
