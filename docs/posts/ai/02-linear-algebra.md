---
title: 第 2 章 线性代数
excerpt: 标量与向量、矩阵与张量以及矩阵求导。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 数学基础
  - 大模型
  - 学习笔记
---

# 第 2 章 线性代数

标量与向量、矩阵与张量以及矩阵求导。

<!-- more -->

<!-- PDF 第 7 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 2 章 线性代数**  

## 2.1 标量与向量

### 2.1.1 标量与向量的概念

1）标量（scalar）  
标量是一个单独的数，只有大小。  
2）向量（vector）  
向量由标量组成，有大小有方向。  
行向量：  
![第 7 页公式](./images/math_p7_formula43.png)

![第 7 页公式](./images/math_p7_formula44.png)

列向量：  
1）向量转置：列向量转置结果为行向量  
<!-- PDF 第 8 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 8 页公式](./images/math_p8_formula45.png)

![第 8 页公式](./images/math_p8_formula46.png)

![第 8 页公式](./images/math_p8_formula47.png)

![第 8 页公式](./images/math_p8_formula48.png)

![第 8 页公式](./images/math_p8_formula49.png)

范数（norm）是具有“长度”概念的函数。  
1）L 范数（也称 0 范数）  
0  
非零元素的个数  
![第 8 页公式](./images/math_p8_formula50.png)

![第 8 页公式](./images/math_p8_formula51.png)

1  
![第 8 页公式](./images/math_p8_formula52.png)

![第 8 页公式](./images/math_p8_formula53.png)

2  
<!-- PDF 第 9 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 9 页公式](./images/math_p9_formula54.png)

![第 9 页公式](./images/math_p9_formula55.png)

p  
![第 9 页公式](./images/math_p9_formula56.png)

## 2.2 矩阵与张量

### 2.2.1 矩阵的概念

一个 的矩阵（matrix）是一个有 m 行 n 列元素的矩形阵列。用 表示所有  
![第 9 页公式](./images/math_p9_formula57.png)

![第 9 页公式](./images/math_p9_formula58.png)

![第 9 页公式](./images/math_p9_formula59.png)

![第 9 页公式](./images/math_p9_formula60.png)

![第 9 页公式](./images/math_p9_formula61.png)

1）矩阵乘法运算  
两个矩阵的乘法仅当矩阵 的列数和矩阵 的行数相等时才能定义。如 ，  
![第 9 页公式](./images/math_p9_formula62.png)

<!-- PDF 第 10 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 10 页公式](./images/math_p10_formula63.png)

![第 10 页公式](./images/math_p10_formula64.png)

或  
![第 10 页公式](./images/math_p10_formula65.png)

![第 10 页公式](./images/math_p10_formula66.png)

矩阵乘法满足结合律、左分配律和右分配律。不满足交换律即 。  
![第 10 页公式](./images/math_p10_formula67.png)

1）矩阵转置运算  
矩阵 的转置是一个 的矩阵，记为 。其中的第 个行向量是原矩阵的第  
![第 10 页公式](./images/math_p10_formula68.png)

![第 10 页公式](./images/math_p10_formula69.png)

![第 10 页公式](./images/math_p10_formula70.png)

2）矩阵转置的性质  
![第 10 页公式](./images/math_p10_formula71.png)

<!-- PDF 第 11 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 2.2.4 矩阵的逆

对于方阵 ，如果存在另一个方阵 ，使得 成立，此时 也同样成立。  
![第 11 页公式](./images/math_p11_formula72.png)

1）矩阵的向量化  
矩阵 的向量化 将矩阵 的元素按列排列成一个 的向量。  
![第 11 页公式](./images/math_p11_formula73.png)

![第 11 页公式](./images/math_p11_formula74.png)

例如： 。  
矩阵 和矩阵 的内积记作 ，它是两个矩阵对应元素乘积之和，是  
![第 11 页公式](./images/math_p11_formula75.png)

![第 11 页公式](./images/math_p11_formula76.png)

矩阵 和矩阵 的 Hadamard 积记作 ，它是两个矩阵对应元素的乘积，  
![第 11 页公式](./images/math_p11_formula77.png)

矩阵 和矩阵 的 Kronecker 积记作 ，它是矩阵 中每个元素与矩阵  
![第 11 页公式](./images/math_p11_formula78.png)

<!-- PDF 第 12 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

Kronecker 积也称为直积或张量积。  

### 2.2.6 张量

张量（tensor）可视为多维数组，是标量，1 维向量和 2 维矩阵的 n 维推广。  
例如：3 维张量  
![第 12 页公式](./images/math_p12_formula79.png)

矩阵求导的本质就是函数对变元的每个元素逐个求导，只是写成了向量、矩阵的形式。  
为方便理解，这里对变元（自变量）和函数作统一的符号规定：  
为实向量变元。  
![第 12 页公式](./images/math_p12_formula80.png)

### 2.3.1 典型计算场景

（1）标量 对向量 求导  
数学上，一般定义向量为列向量形式。由于 ，所以  
![第 12 页公式](./images/math_p12_formula81.png)

![第 12 页公式](./images/math_p12_formula82.png)

函数 ，令 ，则  
![第 12 页公式](./images/math_p12_formula83.png)

（2）标量 对矩阵 求导  
<!-- PDF 第 13 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

变元 是一个 的矩阵，可以看成是 m 个行向量的组合，每个向量维度为 n。  
![第 13 页公式](./images/math_p13_formula84.png)

![第 13 页公式](./images/math_p13_formula85.png)

对于向量函数 f，可以写为：  
![第 13 页公式](./images/math_p13_formula86.png)

x 求导即可：  
![第 13 页公式](./images/math_p13_formula87.png)

![第 13 页公式](./images/math_p13_formula88.png)

函数 ，则  
（4）向量 对向量 求导（了解）  
类似（3）中的分析，向量函数 f 可以写为：  
![第 13 页公式](./images/math_p13_formula89.png)

接下来只要应用（1）中的结论，将 f 中的每个标量函数对 x 求导即可：  
![第 13 页公式](./images/math_p13_formula90.png)

<!-- PDF 第 14 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 14 页公式](./images/math_p14_formula91.png)

### 2.3.2 常用求导结果

![第 14 页公式](./images/math_p14_formula92.png)

### 2.3.3 梯度矩阵

对于实向量变元 ，实标量函数 的梯度向量，为 的列向量（与 形状相同）：  
![第 14 页公式](./images/math_p14_formula93.png)

![第 14 页公式](./images/math_p14_formula94.png)

<!-- PDF 第 15 页 -->

> 尚硅谷大模型技术之数学基础  
> ———————————————————————————  
> ——
