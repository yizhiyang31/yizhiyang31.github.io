---
title: 第 6 章 感知机
excerpt: 感知机模型、学习策略与逻辑电路实现。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 机器学习
  - sklearn
  - 学习笔记
---

# 第 6 章 感知机

感知机模型、学习策略与逻辑电路实现。

<!-- more -->

<!-- PDF 第 69 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 6 章 感知机**  

## 6.1 感知机的概念

感知机（Perceptron）是二分类模型，接收多个信号，输出一个信号。感知机的信号只  
有 0、1 两种取值。下图是一个接收两个输入信号的感知机的例子：  
![第 69 页配图](./images/ml/ml_p69_img44.jpg)

![第 69 页公式](./images/ml/ml_p69_formula113.png)

和超过某个界限值时才会输出 1，也称之为神经元被激活。这里将界限值称之为阈值 。  
![第 69 页公式](./images/ml/ml_p69_formula114.png)

![第 69 页公式](./images/ml/ml_p69_formula116.png)

![第 69 页公式](./images/ml/ml_p69_formula117.png)

![第 69 页公式](./images/ml/ml_p69_formula115.png)

感知机的多个输入信号都有各自的  
权  
些  
挥  
着控制各个信号的重要性的作用，  
权重越大，对应信号的重要性越高。  

## 6.2 简单逻辑电路

### 6.2.1 与门

<!-- PDF 第 70 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

尝试使用感知机解决简单的问题，如实现逻辑电路中的与门（AND gate）。与门是具  
有两个输入和一个输出的门电路，仅在两个输入均为 1 时输出 1，其他时候输出 0。这种输  
入信号和输出信号对应表称为真值表。  
![第 70 页配图](./images/ml/ml_p70_img45.jpg)

![第 70 页公式](./images/ml/ml_p70_formula118.png)

![第 70 页配图](./images/ml/ml_p70_img46.jpg)

![第 70 页公式](./images/ml/ml_p70_formula119.png)

### 6.2.3 或门

再来看一下或门（OR gate）。或门只要有一个输入信号为 1，输出就为 1。  
![第 70 页配图](./images/ml/ml_p70_img47.jpg)

<!-- PDF 第 71 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

。  
![第 71 页公式](./images/ml/ml_p71_formula120.png)

### 6.3.1 简单实现

![第 71 页公式](./images/ml/ml_p71_formula121.png)

```python
def AND(x1, x2):
    w1, w2, theta = 0.5, 0.5, 0.7
    res = x1 * w1 + x2 * w2
    if res <= theta:
        return 0
    elif res > theta:
        return 1
print(AND(0, 0)) # 0
print(AND(1, 0)) # 0
print(AND(0, 1)) # 0
print(AND(1, 1)) # 1
```

可以以同样的方式实现与非门和或门，不过在此之前先做一些修改。  

### 6.3.2 导入权重和偏置

![第 71 页公式](./images/ml/ml_p71_formula122.png)

![第 71 页公式](./images/ml/ml_p71_formula123.png)

与门：  
```python
import numpy as np
def AND(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.7
    tmp = np.sum(w * x) + b
    if tmp <= 0:
```

<!-- PDF 第 72 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        return 0
    else:
        return 1
print(AND(0, 0)) # 0
print(AND(1, 0)) # 0
print(AND(0, 1)) # 0
print(AND(1, 1)) # 1
```

![第 72 页公式](./images/ml/ml_p72_formula124.png)

接下来实现与非门和或门：  
```python
import numpy as np
def NAND(x1, x2):
    x = np.array([x1, x2])
    w = np.array([-0.5, -0.5])
    b = 0.7
    tmp = np.sum(w * x) + b
    if tmp <= 0:
        return 0
    else:
        return 1
print(NAND(0, 0)) # 1
print(NAND(1, 0)) # 1
print(NAND(0, 1)) # 1
print(NAND(1, 1)) # 0
def OR(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.2
    tmp = np.sum(w * x) + b
    if tmp <= 0:
        return 0
    else:
        return 1
```

<!-- PDF 第 73 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
print(OR(0, 0)) # 0
print(OR(1, 0)) # 1
print(OR(0, 1)) # 1
print(OR(1, 1)) # 1
```

与门、与非门、或门是具有相同构造的感知机，区别仅在于权重参数的值。因此在与非  
门和或门的实现中，仅设置权重和偏置的值这一点和与门的实现不同。  

## 6.4 感知机的局限

![第 73 页公式](./images/ml/ml_p73_formula125.png)

![第 73 页配图](./images/ml/ml_p73_img48.jpg)

之前的感知机是无法实现这个异或门的，具体原因让我们来分析一下。  
感知机表示或门的式子如下：  
![第 73 页公式](./images/ml/ml_p73_formula126.png)

![第 73 页配图](./images/ml/ml_p73_img49.jpg)

<!-- PDF 第 74 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

如果要实现异或门，是无法使用一条直线将 0 和 1 分开的：  
![第 74 页配图](./images/ml/ml_p74_img50.jpg)

但如果将直线这个限制条件去掉就可以了：  
![第 74 页配图](./images/ml/ml_p74_img51.jpg)

感知机的局限性就在于它只能表示由一条直线划分的空间，而上图中的曲线无法用感知  
机表示。由曲线划分的空间称为非线性空间，由直线划分的空间称为线性空间。  

## 6.5 多层感知机

我们先来考虑一下如何使用与门、与非门和或门来组合出异或门。  
与门、与非门、或门用下图的符号表示：  
<!-- PDF 第 75 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 75 页配图](./images/ml/ml_p75_img52.jpg)

将其组合构成异或门：  
![第 75 页配图](./images/ml/ml_p75_img53.jpg)

![第 75 页配图](./images/ml/ml_p75_img54.jpg)

使用之前实现的与门、与非门和或门代码来实现异或门：  
```python
import numpy as np
def AND(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.7
    tmp = np.sum(w * x) + b
    if tmp <= 0:
        return 0
    else:
        return 1
```

<!-- PDF 第 76 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
def NAND(x1, x2):
    x = np.array([x1, x2])
    w = np.array([-0.5, -0.5])
    b = 0.7
    tmp = np.sum(w * x) + b
    if tmp <= 0:
        return 0
    else:
        return 1
def OR(x1, x2):
    x = np.array([x1, x2])
    w = np.array([0.5, 0.5])
    b = -0.2
    tmp = np.sum(w * x) + b
    if tmp <= 0:
        return 0
    else:
        return 1
def XOR(x1, x2):
    s1 = NAND(x1, x2)
    s2 = OR(x1, x2)
    y = AND(s1, s2)
    return y
print(XOR(0, 0)) # 0
print(XOR(1, 0)) # 1
print(XOR(0, 1)) # 1
print(XOR(1, 1)) # 0
```

试着使用感知机的表示方法来表示这个异或门：  
![第 76 页配图](./images/ml/ml_p76_img55.jpg)

<!-- PDF 第 77 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  

如图所示，这是一种多层感知机结构。  
第 0 层的两个神经元接收输入信号，并将信号发送给第 1 层的神经元。第 1 层的神经元  
将信号发送给第 2 层的神经元。第 2 层的神经元输出结果。  
通过叠加层，感知机能进行更加灵活的表示。  
感知机是一种非常简单的算法，也是后续学习神经网络的基础。
