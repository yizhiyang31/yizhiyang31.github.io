---
title: 第 2 章 神经网络基础
excerpt: 神经元、感知机、激活函数与神经网络的前向传播。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 深度学习
  - PyTorch
  - 学习笔记
---

# 第 2 章 神经网络基础

神经元、感知机、激活函数与神经网络的前向传播。

<!-- more -->

<!-- PDF 第 3 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 2 章 神经网络基础**  

## 2.1 神经网络的构成

![第 3 页配图](./images/dl/dl_p3_img3.jpg)

在生物体中，神经元 是神经系统最基本的结构和功能单位。  
神经元从树突接收其它神经元细胞发出的电化学刺激脉冲，这些脉冲叠加后，一旦强度  
达到临界值，这个神经元就会产生动作电位，沿着轴突发送电信号。  
轴突将刺激传到末端的突触，电信号触发突触上面的电压敏感蛋白，把一个内含神经递  
质的小泡（突触小体）推到突触的膜上，从而释放出突触小体中的神经递质。这些化学物质  
会扩散到其它神经元的树突或轴突上。  

### 2.1.1 基本概念和结构

人工神经网络（Artificial Neural Network，ANN）简称 神经网络（NN），是一种模仿  
生物神经网络结构和功能的计算模型。大多数情况下人工神经网络能在外界信息的基础上改  
变内部结构，是一种自适应系统(adaptive system)，通俗地讲就是具备学习功能。  
<!-- PDF 第 4 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 4 页配图](./images/dl/dl_p4_img4.jpg)

人工神经网络中的神经元，一般可以对多个输入进行加权求和，再经过特定的“激活函  
数”转换后输出。  
![第 4 页配图](./images/dl/dl_p4_img5.jpg)

使用多个神经元就可以构建多层神经网络，最左边的一列神经元都表示输入，称为 输  
入层；最右边一列表示网络的输出，称为 输出层；输入层与输出层之间的层统称为 中间层  
（隐藏层）。  
相邻层的神经元相互连接（图中下一层每个神经元都与上一层所有神经元连接，称为 全  
连接），每个连接都会有一个 权重。  
<!-- PDF 第 5 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

神经元中的信息逐层传递（一般称为 前向传播 forward），上一层神经元的输出作为  
下一层神经元的输入。  

### 2.1.2 复习感知机

我们先复习一下在机器学习部分学习过的感知机。  
感知机（Perceptron）是二分类模型，接收多个信号，输出一个信号。感知机的信号只  
有 0、1 两种取值。  
下图是一个接收两个输入信号的感知机的例子：  
![第 5 页配图](./images/dl/dl_p5_img6.jpg)

![第 5 页公式](./images/dl/dl_p5_formula1.png)

总和超过某个界限值时才会输出 1，也称之为神经元被激活。  
（2.1）  
![第 5 页公式](./images/dl/dl_p5_formula2.png)

![第 5 页配图](./images/dl/dl_p5_img7.jpg)

<!-- PDF 第 6 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

感知机的多个输入信号都有各自的权重，这些权重发挥着控制各个信号的重要性的作用，  
权重越大，对应信号的重要性越高。偏置则可以用来控制神经元被激活的容易程度。  

### 2.1.3 引入激活函数

可以看出，式（2.1）中包含了两步处理操作：首先按照输入各自的权重及偏置，计算  
出一个加权总和；然后再根据这个总和与阈值的大小关系，决定输出 0 还是 1。  
如果定义一个函数：  
（2.2）  
![第 6 页公式](./images/dl/dl_p6_formula3.png)

（2.3）  
![第 6 页公式](./images/dl/dl_p6_formula4.png)

为了更明显地表示出两个处理步骤，可以进一步写成：  
（2.4）  
![第 6 页公式](./images/dl/dl_p6_formula5.png)

（2.5）  
![第 6 页公式](./images/dl/dl_p6_formula6.png)

这里，我们将输入信号和偏置的加权总和，记作 。  
![第 6 页配图](./images/dl/dl_p6_img8.jpg)

![第 6 页公式](./images/dl/dl_p6_formula7.png)

## 2.2 激活函数

<!-- PDF 第 7 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 2.2.1 激活函数的作用

激活函数是连接感知机和神经网络的桥梁，在神经网络中起着至关重要的作用。  
如果没有激活函数，整个神经网络就等效于单层线性变换，不论如何加深层数，总是存  
在与之等效的“无隐藏层的神经网络”。激活函数必须是非线性函数，也正是激活函数的存  
在为神经网络引入了非线性，使得神经网络能够学习和表示复杂的非线性关系。  

### 2.2.2 阶跃（Binary step）函数

![第 7 页公式](./images/dl/dl_p7_formula8.png)

![第 7 页公式](./images/dl/dl_p7_formula9.png)

![第 7 页配图](./images/dl/dl_p7_img9.jpg)

阶跃函数的导数恒为 0。  
阶跃函数可以用代码实现如下：  
```python
def step_function(x):
    if x > 0:
        return 1
    else:
        return 0
```

这里的 x 只能取一个数值（浮点数）。如果我们希望直接传入 Numpy 数组进行批量化  
的操作，可以改进如下：  
```python
def step_function(x):
    return np.array(x > 0, dtype=int)
```

<!-- PDF 第 8 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 2.2.3 Sigmoid 函数

![第 8 页公式](./images/dl/dl_p8_formula10.png)

![第 8 页配图](./images/dl/dl_p8_img10.jpg)

Sigmoid（也叫 Logistic 函数）是平滑的、可微的，能将任意输入映射到区间(0,1)。常  
用于二分类的输出层。但因其涉及指数运算，计算量相对较高。  
Sigmoid 的输入在[-6,6]之外时，其输出值变化很小，可能导致信息丢失。  
Sigmoid 的输出并非以 0 为中心，其输出值均＞0，导致后续层的输入始终为正，可能  
影响后续梯度更新方向。  
Sigmoid 的导数范围为(0,0.25)，梯度较小。当输入在[-6,6]之外时，导数接近 0，此时网  
络参数的更新将会极其缓慢。使用 Sigmoid 作为激活函数，可能出现梯度消失（在逐层反向  
传播时，梯度会呈指数级衰减）。  
Sigmoid 函数可以用代码实现如下：  
```python
def sigmoid(x):
    return 1 / (1 + np.exp(-x))
```

### 2.2.4 Tanh 函数

![第 8 页公式](./images/dl/dl_p8_formula11.png)

<!-- PDF 第 9 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 9 页配图](./images/dl/dl_p9_img11.jpg)

Tanh（双曲正切）将输入映射到区间(-1,1)。其关于原点中心对称。常用在隐藏层。  
输入在[-3,3]之外时，Tanh 的输出值变化很小，此时其导数接近 0。  
Tanh 的输出以 0 为中心，且其梯度相较于 Sigmoid 更大，收敛速度相对更快。但同样  
也存在梯度消失现象。  

### 2.2.5 ReLU 函数

![第 9 页公式](./images/dl/dl_p9_formula12.png)

![第 9 页配图](./images/dl/dl_p9_img12.jpg)

ReLU（Rectified Linear Unit，修正线性单元）会将小于 0 的输入转换为 0，大于等于 0  
的输入则保持不变。ReLU 定义简单，计算量小。常用于隐藏层。  
ReLU 作为激活函数不存在梯度消失。当输入小于 0 时，ReLU 的输出为 0，这意味着  
在神经网络中，ReLU 激活的节点只有部分是“活跃”的，这种稀疏性有助于减少计算量和  
提高模型的效率。  
<!-- PDF 第 10 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

当神经元的输入持续为负数时，ReLU 的输出始终为 0。这意味着神经元可能永远不会  
被激活，从而导致“神经元死亡”问题。这会影响模型的学习能力，特别是如果大量的神经  
元都变成了“死神经元”。为解决此问题，可使用 Leaky ReLU 来代替 ReLU 作为激活函数。  
![第 10 页公式](./images/dl/dl_p10_formula13.png)

ReLU 函数可以用代码实现如下：  
```python
def relu(x):
    return np.maximum(0, x)
```

### 2.2.6 Softmax 函数

![第 10 页公式](./images/dl/dl_p10_formula14.png)

Softmax 将一个任意的实数向量转换为一个概率分布，确保输出值的总和为 1,是二分类  
激活函数 Sigmoid 在多分类上的推广。Softmax 常用于多分类问题的输出层，用来表示类别  
的预测概率。  
Softmax 会放大输入中较大的值，使得最大输入值对应的输出概率较大，其他较小的值  
会被压缩。即在类别之间起到了一定的区分作用。  
![第 10 页公式](./images/dl/dl_p10_formula15.png)

![第 10 页公式](./images/dl/dl_p10_formula16.png)

Softmax 函数可以用代码实现如下：  
```python
def softmax(x):
    return np.exp(x) / np.sum(np.exp(x))
```

考虑到 x 较大时，指数函数的值会非常大，容易溢出，可以改进为：  
```python
def softmax(x):
    x = x - np.max(x) # 溢出对策
    return np.exp(x) / np.sum(np.exp(x))
```

考虑到 x 为二维数组（矩阵）的情况，可以进一步写为：  
<!-- PDF 第 11 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
def softmax(x):
    if x.ndim == 2:
        x = x.T
        x = x - np.max(x, axis=0)
        y = np.exp(x) / np.sum(np.exp(x), axis=0)
        return y.T
    x = x - np.max(x) # 溢出对策
    return np.exp(x) / np.sum(np.exp(x))
```

### 2.2.7 其他常见激活函数

1）Identity（恒等函数）  
，  
![第 11 页公式](./images/dl/dl_p11_formula17.png)

![第 11 页配图](./images/dl/dl_p11_img13.jpg)

2）Leaky ReLU（Leaky Rectified Linear Unit）  
，  
![第 11 页公式](./images/dl/dl_p11_formula18.png)

![第 11 页配图](./images/dl/dl_p11_img14.jpg)

<!-- PDF 第 12 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

3）PReLU（Parametric Rectified Linear Unit）  
，  
![第 12 页公式](./images/dl/dl_p12_formula19.png)

![第 12 页配图](./images/dl/dl_p12_img15.jpg)

4）RReLU（Randomized Leaky ReLU）  
，  
![第 12 页公式](./images/dl/dl_p12_formula20.png)

![第 12 页配图](./images/dl/dl_p12_img16.jpg)

5）ELU（Exponential Linear Unit）  
，  
![第 12 页公式](./images/dl/dl_p12_formula21.png)

<!-- PDF 第 13 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 13 页配图](./images/dl/dl_p13_img17.jpg)

6）Swish（也称 Sigmoid Linear Unit，SiLU）  
![第 13 页公式](./images/dl/dl_p13_formula22.png)

，  
![第 13 页配图](./images/dl/dl_p13_img18.jpg)

7）Softplus  
，  
![第 13 页公式](./images/dl/dl_p13_formula23.png)

![第 13 页配图](./images/dl/dl_p13_img19.jpg)

<!-- PDF 第 14 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 2.2.8 如何选择激活函数

1）隐藏层  
- 首选 ReLU，如果效果不好可尝试 Leaky ReLU 等。  
- Sigmoid 在隐藏层易导致梯度消失，应尽量避免。  
- Tanh 的输出均值为 0，对中心化数据更友好，但仍可能引发梯度消失，仅适用于  
浅层网络。  
2）输出层  
- 二分类选择 Sigmoid。  
- 多分类选择 Softmax。  
- 回归默认选择 Identity。  

## 2.3 神经网络的简单实现

深度神经网络由多个层（layer）组成，通常将其称之为 模型（Model）。整个模型接  
受原始 输入（特征），生成 输出（预测），并包含一些 参数。而在模型内部，每个单独  
的层都会接受一些输入（由前一层提供），生成输出（到下一层的输入），并包含一组参数；  
层层向下传递，就可以得到最终的输出值。  
神经网络中的参数，就是每一层的权重和偏置。  

### 2.3.1 三层神经网络

我们这里以一个三层神经网络为例，实现从输入到输出的处理计算，这个过程就是 前  
向传播（forward）。  
![第 14 页配图](./images/dl/dl_p14_img20.jpg)

<!-- PDF 第 15 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  

简单起见，我们的输入层（第 0 层）有 2 个神经元；第 1 个隐藏层（第 1 层）有 3 个神  
经元；第 2 个隐藏层（第 2 层）有 2 个神经元；输出层（第 3 层）有 2 个神经元。  

### 2.3.2 各层之间的信号传递

上面只是三层网络的示意图，实际上每层还应该有偏置，各输入信号加权总和还要经过  
激活函数的处理。接下来逐层进行分析，考察信号在各层之间传递的过程。  
1）输入层（第 0 层）→ 第 1 层  
![第 15 页配图](./images/dl/dl_p15_img21.jpg)

权重和神经元的上标（1）表示网络层号。而下标对于神经元来说，就是这一层内的“索  
引号”；对于权重来说则包含两个数字，分别代表前一层和后一层神经元的索引号。所以，  
![第 15 页公式](./images/dl/dl_p15_formula24.png)

所以，可以利用式（2.4）（2.5）得到：  
（2.6）  
![第 15 页公式](./images/dl/dl_p15_formula25.png)

（2.7）  
![第 15 页公式](./images/dl/dl_p15_formula26.png)

同样，对于第 1 层的第 2 个、第 3 个神经元，有：  
![第 15 页公式](./images/dl/dl_p15_formula27.png)

<!-- PDF 第 16 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 16 页公式](./images/dl/dl_p16_formula28.png)

我们可以直接写成矩阵乘法的形式：  
（2.8）  
![第 16 页公式](./images/dl/dl_p16_formula29.png)

其中，  
![第 16 页公式](./images/dl/dl_p16_formula30.png)

可以看到，由于有 2 个输入节点、3 个第 1 层节点，所以全连接层的权重 W 就应该是  
一个 2×3 的矩阵。这样，我们就可以很容易地利用 Numpy 中的矩阵乘法计算出输出信号值  
了。  
2）第 1 层 → 第 2 层  
第 1 层到第 2 层的处理类似，权重参数应该是一个 3×2 的矩阵。  
![第 16 页配图](./images/dl/dl_p16_img22.jpg)

3）第 2 层 → 输出层（第 3 层）  
第 2 层到输出层的处理也类似，权重参数为 2×2 的矩阵；不过输出层的激活函数一般  
与隐藏层是不同的，这里用 表示。  
![第 16 页公式](./images/dl/dl_p16_formula31.png)

<!-- PDF 第 17 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 17 页配图](./images/dl/dl_p17_img23.jpg)

### 2.3.3 代码实现

我们可以将神经网络的所有参数（每一层的权重 w 和偏置 b），保存在一个字典 network  
中；并定义函数：  
 init_network()：对参数进行初始化，每一个权重参数都是一个矩阵（二维），每一  
个偏置参数则是一个数组（一维）；  
 forward()：前向传播，将输入信号转换为输出信号的处理操作。  
这里的激活函数，隐藏层用 sigmoid，输出层用 identity（恒等函数）。  
具体代码如下：  
```python
import numpy as np
from common.functions import sigmoid, identity_function
def init_network():
    network = {}
    network['W1'] = np.array([[0.1, 0.3, 0.5], [0.2, 0.4, 0.6]])
    network['b1'] = np.array([0.1, 0.2, 0.3])
    network['W2'] = np.array([[0.1, 0.4], [0.2, 0.5], [0.3, 0.6]])
    network['b2'] = np.array([0.1, 0.2])
    network['W3'] = np.array([[0.1, 0.3], [0.2, 0.4]])
    network['b3'] = np.array([0.1, 0.2])
    return network
```

<!-- PDF 第 18 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
def forward(network, x):
    w1, w2, w3 = network['W1'], network['W2'], network['W3']
    b1, b2, b3 = network['b1'], network['b2'], network['b3']
    a1 = np.dot(x, w1) + b1
    z1 = sigmoid(a1)
    a2 = np.dot(z1, w2) + b2
    z2 = sigmoid(a2)
    a3 = np.dot(z2, w3) + b3
    y = identity_function(a3)
    return y
network = init_network()
x = np.array([1.0, 0.5])
y = forward(network, x)
print(y)
```

## 2.4 应用案例：手写数字识别

我 们 依 然 使 用 Digit Recognizer 数 据 集 来 进 行 手 写 数 字 识 别 ：  
https://www.kaggle.com/competitions/digit-recognizer。  
文件 train.csv 中包含手绘数字（从 0 到 9）的灰度图像，每张图像为 28×28 像素，共  
784 像素。每个像素有一个 0 到 255 的值表示该像素的亮度。  
文件第 1 列为标签，之后 784 列分别为 784 个像素的亮度值。  
我们的任务，就是要搭建一个神经网络，实现它的前向传播；也就是要根据输入的数据  
（28×28 = 784 数据点表示的图像），推断出它到底是哪个数字，这个过程也被称为“推理”。  
这里，我们构建的也是一个三层神经网络，输入层应该有 784 个神经元，输出层有 10  
个神经元（表示 0~9 的分类结果）；中间设置 2 个隐藏层，第一个隐藏层有 50 个神经元，  
第二个隐藏层有 100 个神经元。这里的参数是需要 学习 得到的；我们假设已经学习完毕，  
直接从保存好的文件 nn_sample 中进行读取即可。  
具体代码如下：  
<!-- PDF 第 19 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from common.functions import sigmoid, softmax
def get_data():
    # 加载数据集
    data = pd.read_csv("../data/train.csv")
    # 划分训练集和测试集
    X = data.drop("label", axis=1)
    y = data["label"]
    x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3)
    # 归一化
    preprocessor = MinMaxScaler()
    x_train = preprocessor.fit_transform(x_train)
    x_test = preprocessor.transform(x_test)
    return x_test, t_test
    def init_network():
        # 加载模型
        network = joblib.load("../data/nn_sample")
        return network
def predict(network, x):
    w1, w2, w3 = network['W1'], network['W2'], network['W3']
    b1, b2, b3 = network['b1'], network['b2'], network['b3']
    a1 = np.dot(x, w1) + b1
    z1 = sigmoid(a1)
    a2 = np.dot(z1, w2) + b2
    z2 = sigmoid(a2)
    a3 = np.dot(z2, w3) + b3
    y = softmax(a3)
```

<!-- PDF 第 20 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  

```python
    return y
x, t = get_data()
network = init_network()
batch_size = 100 # 批数量
accuracy_cnt = 0
for i in range(0, len(x), batch_size):
    x_batch = x[i:i+batch_size]
    y_batch = predict(network, x_batch)
    p = np.argmax(y_batch, axis=1)
    accuracy_cnt += np.sum(p == t[i:i+batch_size])
print("Accuracy:" + str(float(accuracy_cnt) / len(x)))
```
