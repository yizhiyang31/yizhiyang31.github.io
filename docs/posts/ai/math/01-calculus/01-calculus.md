---
title: 第 1 章 高等数学
redirectFrom: /posts/ai/01-calculus.html
excerpt: 导数、偏导、方向导数与梯度等高等数学基础。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 数学基础
  - 大模型
  - 学习笔记
---

# 第 1 章 高等数学

导数、偏导、方向导数与梯度等高等数学基础。

<!-- more -->

<!-- PDF 第 1 页 -->


尚硅谷大模型技术之数学基础  
（作者：尚硅谷研究院）  
版本：V1.2.1  
**第 1 章 高等数学**  

## 1.1 导数

### 1.1.1 导数的概念

导数（derivative）是微积分中的一个概念。函数在某一点的导数是指这个函数在这一点  
附近的变化率（即函数在这一点的切线斜率）。导数的本质是通过极限的概念对函数进行局  
部的线性逼近。  
![第 1 页配图](./images/math_p1_img1.jpg)

当函数 的自变量在一点 上产生一个增量 时，函数输出值的增量 与自变量增量  
![第 1 页公式](./images/math_p1_formula1.png)

的比值在 趋于 0 时的极限如果存在，即为 在 处的导数，记作 、 或 。  
![第 1 页公式](./images/math_p1_formula2.png)

<!-- PDF 第 2 页 -->


![第 2 页配图](./images/math_p2_img2.jpg)

例如在运动学中，物体的位移对于时间的导数就是物体的瞬时速度： 。  
![第 2 页公式](./images/math_p2_formula22.png)

### 1.1.2 基本函数的导数

| 说明 | 公式 | 例子 |
| --- | --- | --- |
| 常数的导数 | ![单元格公式](./images/math_p2_cell3.png) | ![单元格公式](./images/math_p2_cell4.png) |
| 幂函数的导数 | ![单元格公式](./images/math_p2_cell5.png) | ![单元格公式](./images/math_p2_cell6.png) |
| 指数函数的导数 | ![单元格公式](./images/math_p2_cell7.png) | ![单元格公式](./images/math_p2_cell8.png) |
|  | ![单元格公式](./images/math_p2_cell9.png) | ![单元格公式](./images/math_p2_cell10.png) |
| 对数函数的导数 | ![单元格公式](./images/math_p2_cell11.png) | ![单元格公式](./images/math_p2_cell12.png) |
|  | ![单元格公式](./images/math_p2_cell13.png) | ![单元格公式](./images/math_p2_cell14.png) |
| 三角函数的导数 | ![单元格公式](./images/math_p2_cell15.png) | — |
|  | ![单元格公式](./images/math_p2_cell16.png) | — |
|  | ![单元格公式](./images/math_p2_cell17.png) | — |
|  | ![单元格公式](./images/math_p2_cell18.png) | — |

![第 2 页公式](./images/math_p2_formula23.png)

| 说明 | 公式 |
| --- | --- |
| 两函数之和求导 | ![单元格公式](./images/math_p2_cell19.png) |
| 两函数之积求导 | ![单元格公式](./images/math_p2_cell20.png) |
| 两函数之商求导 | ![单元格公式](./images/math_p2_cell21.png) |

![第 2 页公式](./images/math_p2_formula24.png)

<!-- PDF 第 3 页 -->


| 复合函数的导数 | ![单元格公式](./images/math_p3_cell25.png) |
| --- | --- |

![第 3 页公式](./images/math_p3_formula26.png)

导数等于零的点称为函数的驻点（或极值可疑点），在这类点上函数可能会取得极大值  
或极小值。进一步判断则需要知道导数在附近的符号。  
例如， 在 处导数为 0，但并不会取得极大值或者极小值。  
![第 3 页公式](./images/math_p3_formula27.png)

![第 3 页配图](./images/math_p3_img4.jpg)

![第 3 页配图](./images/math_p3_img3.jpg)

### 1.1.5 二阶导数

1）二阶导数的概念  
在微积分中，函数的二阶导数是函数导数的导数。粗略来说，某个量的二阶导数描述该  
量变化率变化的快慢。例如物体位置对时间的二阶导数是物体的瞬时加速度，即该物体速度  
![第 3 页公式](./images/math_p3_formula28.png)

随时间的变化率： 。  
![第 3 页公式](./images/math_p3_formula29.png)

函数 的二阶导数通常记作 、 或 。  
<!-- PDF 第 4 页 -->


函数的二阶导数描述了函数图像的凹凸方向和程度。若二阶导数在某区间恒为正，则函  
数在该区间向上弯（也称下凸函数）。反之，若二阶导数在某区间恒为负，则函数在该区间  
向下弯（也称上凸函数）。  
![第 4 页配图](./images/math_p4_img5.jpg)

若函数的二阶导数在某点左右异号，则图像由向上弯转为向下弯，或反之。这种点称之  
为拐点。若二阶导数连续，则在该点处二阶导数为 0。但反之二阶导数为 0 的点不一定是拐  
点。如 ，在 处有 ，但 在实数系上无拐点。  
![第 4 页公式](./images/math_p4_formula30.png)

![第 4 页配图](./images/math_p4_img6.jpg)

二阶导数与凹凸性的关系有助于判断函数的驻点是否为极大值点或极小值点：  
- 若 ， ，则 在 取得极大值。  
![第 4 页公式](./images/math_p4_formula31.png)

### 1.2.1 偏导数

<!-- PDF 第 5 页 -->


如果函数 的自变量并非单个元素，而是多个元素，例如：  
![第 5 页公式](./images/math_p5_formula32.png)

![第 5 页配图](./images/math_p5_img7.jpg)

可将其中一个元素 看作常数，此时 可看作关于另一元素 的函数。  
![第 5 页公式](./images/math_p5_formula33.png)

![第 5 页公式](./images/math_p5_formula34.png)

更一般地来说，一个多元函数 在点 处对 的偏导数定义为：  
![第 5 页公式](./images/math_p5_formula35.png)

偏导数可以看作是多元函数 沿某个自变量轴方向的变化率。  
如果我们任意选取一个方向 l，那么在某个点 处，二元函数 沿着这个方向  
![第 5 页公式](./images/math_p5_formula36.png)

的变化率可以用极限定义为：  
![第 5 页公式](./images/math_p5_formula37.png)

<!-- PDF 第 6 页 -->


，  
![第 6 页公式](./images/math_p6_formula38.png)

![第 6 页配图](./images/math_p6_img8.jpg)

根据全微分公式，上式可以表示为：  
![第 6 页公式](./images/math_p6_formula39.png)

其中 、 表示点 处 f 对 x、y 的偏导数； 、 是方向 l  
![第 6 页公式](./images/math_p6_formula40.png)

多元函数 关于每个变量 都有偏导数 ，在点 处，这些偏  
![第 6 页公式](./images/math_p6_formula41.png)

![第 6 页公式](./images/math_p6_formula42.png)

<!-- PDF 第 7 页 -->


![第 7 页配图](./images/math_p7_img9.jpg)

梯度向量表示的方向，就是函数在这一点处，方向导数取最大值的方向。换句话说，梯  
度的方向，就是函数值变化最快的方向。
