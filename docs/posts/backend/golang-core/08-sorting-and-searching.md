---
title: 第 8 章 排序和查找
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 8 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 8.1 排序的基本介绍

![图 1](./images/ch08-001.jpg)

![图 2](./images/ch08-002.jpg)

## 8.2 冒泡排序的思路分析

![图 3](./images/ch08-003.jpg)

## 8.3 冒泡排序实现

![图 4](./images/ch08-004.jpg)

![图 5](./images/ch08-005.jpg)

## 8.4 课后练习

要求同学们能够，不看老师的代码，可以默写冒泡排序法(笔试题)

## 8.5 查找

•介绍：  
在Golang 中，我们常用的查找有两种:  
1) 顺序查找  
2) 二分查找(该数组是有序)  
•案例演示：  
1) 有一个数列：白眉鹰王、金毛狮王、紫衫龙王、青翼蝠王  
猜数游戏：从键盘中任意输入一个名称，判断数列中是否包含此名称【顺序查找】  
代码：

![图 6](./images/ch08-006.jpg)

![图 7](./images/ch08-007.jpg)

2) 请对一个有序数组进行二分查找{1,8, 10, 89, 1000, 1234} ，输入一个数看看该数组是否存  
在此数，并且求出下标，如果没有就提示"没有这个数"。【会使用到递归】  
二分查找的思路分析：

![图 8](./images/ch08-008.jpg)

二分查找的代码实现：

```go
package main
import (
"fmt"
)
//二分查找的函数
/*
```

二分查找的思路: 比如我们要查找的数是findVal  
1. arr 是一个有序数组，并且是从小到大排序  
2.先找到中间的下标middle = (leftIndex + rightIndex) / 2, 然后让中间下标的值和findVal 进行  
比较

## 2.1 如果arr[middle] > findVal ,就应该向leftIndex ---- (middle - 1)

## 2.2 如果arr[middle] < findVal ,就应该向middel+1---- rightIndex

## 2.3 如果arr[middle] == findVal ，就找到

## 2.4 上面的2.1 2.2 2.3 的逻辑会递归执行

3. 想一下，怎么样的情况下，就说明找不到[分析出退出递归的条件!!]

```go
ifleftIndex > rightIndex {
// 找不到..
return ..
}
*/
func BinaryFind(arr *[6]int, leftIndex int, rightIndex int, findVal int) {
//判断leftIndex 是否大于rightIndex
if leftIndex > rightIndex {
fmt.Println("找不到")
return
}
//先找到中间的下标
middle := (leftIndex + rightIndex) / 2
if (*arr)[middle] > findVal {
//说明我们要查找的数，应该在leftIndex --- middel-1
BinaryFind(arr, leftIndex, middle - 1, findVal)
} else if (*arr)[middle] < findVal {
//说明我们要查找的数，应该在middel+1 --- rightIndex
BinaryFind(arr, middle + 1, rightIndex, findVal)
} else {
//找到了
fmt.Printf("找到了，下标为%v \n", middle)
}
}
func main() {
arr := [6]int{1,8, 10, 89, 1000, 1234}
//测试一把
BinaryFind(&arr, 0, len(arr) - 1, -6)
}
```

## 8.6 二维数组的介绍

多维数组我们只介绍二维数组

## 8.7 二维数组的应用场景

比如我们开发一个五子棋游戏，棋盘就是需要二维数组来表示。如图

![图 9](./images/ch08-009.jpg)

## 8.8 二维数组快速入门

快速入门案例：  
•请用二维数组输出如下图形  
0 0 0 0 0 0  
0 0 1 0 0 0  
0 2 0 3 0 0  
0 0 0 0 0 0  
•代码演示

![图 10](./images/ch08-010.jpg)

![图 11](./images/ch08-011.jpg)

## 8.9 使用方式1: 先声明/定义,再赋值

•语法: var 数组名[大小][大小]类型  
•比如: var arr [2][3]int ，再赋值。  
•使用演示  
•二维数组在内存的存在形式(重点)

![图 12](./images/ch08-012.jpg)

![图 13](./images/ch08-013.jpg)

## 8.10 使用方式2: 直接初始化

•声明：var 数组名[大小][大小]类型= [大小][大小]类型{{初值..},{初值..}}  
•赋值(有默认值，比如int类型的就是0)  
•使用演示

![图 14](./images/ch08-014.jpg)

•说明：二维数组在声明/定义时也对应有四种写法[和一维数组类似]

```go
var 数组名[大小][大小]类型= [大小][大小]类型{{初值..},{初值..}}
var 数组名[大小][大小]类型= [...][大小]类型{{初值..},{初值..}}
var 数组名= [大小][大小]类型{{初值..},{初值..}}
var 数组名= [...][大小]类型{{初值..},{初值..}}
```

## 8.11 二维数组的遍历

•双层for 循环完成遍历  
•for-range 方式完成遍历  
案例演示：

![图 15](./images/ch08-015.jpg)

## 8.12 二维数组的应用案例

•要求如下：  
定义二维数组，用于保存三个班，每个班五名同学成绩，  
并求出每个班级平均分、以及所有班级平均分  
•代码

![图 16](./images/ch08-016.jpg)

![图 17](./images/ch08-017.jpg)
