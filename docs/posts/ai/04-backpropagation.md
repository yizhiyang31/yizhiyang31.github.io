---
title: 第 4 章 反向传播算法
excerpt: 计算图、链式法则与各层反向传播的实现。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 深度学习
  - PyTorch
  - 学习笔记
---

# 第 4 章 反向传播算法

计算图、链式法则与各层反向传播的实现。

<!-- more -->

<!-- PDF 第 33 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 4 章 反向传播算法**  
反向传播（Backward Propagation 或 Back Propagation，BP 算法）指的是计算神经网络  
参数梯度的方法。简言之，该方法根据微积分中的链式法则，按相反的顺序从输出层到输入  
层遍历网络。该算法存储了计算某些参数梯度时所需的任何中间变量。  

## 4.1 计算图

计算图将计算过程用图表示出来。这里说的图是数据结构中的图，通过多个节点和边表  
示（连接节点的直线称为边）。  
<!-- PDF 第 34 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 34 页配图](./images/dl/dl_p34_img31.jpg)

如上就是 的计算图表示。  
![第 34 页公式](./images/dl/dl_p34_formula52.png)

终得到输出结果。这个过程，其实就是 前向传播（forward）。  
计算图的特点是可以通过传递“局部计算”获得最终结果。即只需根据与自己相关的信  
息输出接下来的结果。无论全局的计算有多么复杂，各个节点所要做的就是进行局部计算并  
传递计算结果，最终得出全局的复杂计算的结果。  
如果增加更多的计算环节，比如再乘以一个“零售加价系数”，计算图如下所示。  
![第 34 页配图](./images/dl/dl_p34_img32.jpg)

如果我们进一步考虑，当衣服的价格上涨（输入变化）时，会多大程度上影响最后要支  
付的金额（输出结果）？  
<!-- PDF 第 35 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

将输入的衣服价格记为 x，输出的支付金额记为 L，这其实就是要求导数值 。在计  
算图上，我们可以利用反向（从右到左）的传递来方便地计算导数。这个过程，就可以叫做  
反向传播（backward）。  
![第 35 页配图](./images/dl/dl_p35_img33.jpg)

## 4.2 链式法则

反向传播将局部导数向反方向传递，传递的原理基于链式法则。反向传播时将信号乘以  
节点的局部导数然后传递给下一个节点。  
![第 35 页配图](./images/dl/dl_p35_img34.jpg)

![第 35 页公式](./images/dl/dl_p35_formula53.png)

![第 35 页公式](./images/dl/dl_p35_formula54.png)

现用计算图表示：  
<!-- PDF 第 36 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 36 页配图](./images/dl/dl_p36_img35.jpg)

## 4.3 反向传播

利用计算图的反向传播，可以很容易地计算出输出关于输入的偏导数。  

### 4.3.1 加法节点的反向传播

对于 ， ， 。因此加法的反向传播会将上游传来的值原样向下游传  
![第 36 页公式](./images/dl/dl_p36_formula55.png)

![第 36 页配图](./images/dl/dl_p36_img36.jpg)

### 4.3.2 乘法节点的反向传播

对于 ， ， 。因此乘法的反向传播会将上游传来的值乘以输入的翻转  
![第 36 页公式](./images/dl/dl_p36_formula56.png)

![第 36 页配图](./images/dl/dl_p36_img37.jpg)

## 4.4 激活层的反向传播和实现

<!-- PDF 第 37 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

现在将计算图应用到神经网络中。神经网络中一步重要的计算操作就是激活函数，下面  
就来讨论各种激活函数的反向传播，基于这些我们就可以用代码实现激活层的完整功能了。  

### 4.4.1 ReLU 的反向传播

对于 ReLU 函数：  
![第 37 页公式](./images/dl/dl_p37_formula57.png)

其导数为：  
![第 37 页公式](./images/dl/dl_p37_formula58.png)

![第 37 页配图](./images/dl/dl_p37_img38.jpg)

ReLU 层可以在代码中实现为一个类 Relu：  
```python
class Relu:
    def __init__(self):
        self.mask = None
    def forward(self, x):
        self.mask = (x <= 0)
        out = x.copy()
        out[self.mask] = 0
        return out
    def backward(self, dout):
        dout[self.mask] = 0
        dx = dout
```

<!-- PDF 第 38 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```
        return dx
```

### 4.4.2 Sigmoid 的反向传播

对于 Sigmoid 函数：  
![第 38 页公式](./images/dl/dl_p38_formula59.png)

其导数为：  
![第 38 页公式](./images/dl/dl_p38_formula60.png)

利用计算图的反向传播，也可以得到相同的结果：  
![第 38 页配图](./images/dl/dl_p38_img39.jpg)

简化得：  
![第 38 页配图](./images/dl/dl_p38_img40.jpg)

Sigmoid 层可以在代码中实现为一个类 Sigmoid：  
```python
class Sigmoid:
    def __init__(self):
```

<!-- PDF 第 39 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        self.out = None
    def forward(self, x):
        out = sigmoid(x)
        self.out = out
        return out
    def backward(self, dout):
        dx = dout * (1.0 - self.out) * self.out
        return dx
```

## 4.5 Affine 的反向传播和实现

在全连接层（Fully Connected Layer，Dense Layer）中，每个输入节点与输出节点相连，  
通 过 权 重 矩 阵 和 偏 置 进 行 线 性 变 换 ， 这 种 操 作 在 几 何 领 域 称 为 仿 射 变 换 （ Affine  
transformation，几何中，仿射变换包括一次线性变换和一次平移，分别对应神经网络的加权  
求和运算与加偏置运算）。  
考虑 N 个数据一起进行正向传播的情况，写成矩阵计算形式：  
![第 39 页公式](./images/dl/dl_p39_formula61.png)

这里的 X 是形状为 N×m 的矩阵，m 就是 Affine 层输入神经元的个数；而 W 是形状为  
m×n 的权重矩阵，n 就是 Affine 层输出神经元的个数。  
根据矩阵求导的运算法则，可以得到损失函数 L 关于 X、W 的偏导数：  
![第 39 页公式](./images/dl/dl_p39_formula62.png)

![第 39 页公式](./images/dl/dl_p39_formula63.png)

用计算图的反向传播计算如下：  
<!-- PDF 第 40 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 40 页配图](./images/dl/dl_p40_img41.jpg)

这里令 ，需要注意矩阵的形状要满足矩阵乘法的要求。  
![第 40 页公式](./images/dl/dl_p40_formula64.png)

```python
class Affine:
    def __init__(self, W, b):
        self.W =W
        self.b = b
        self.x = None
        self.original_x_shape = None
        # 权重和偏置参数的导数
        self.dW = None
        self.db = None
    def forward(self, x):
        # 对应张量
        self.original_x_shape = x.shape
        x = x.reshape(x.shape[0], -1)
        self.x = x
        out = np.dot(self.x, self.W) + self.b
        return out
    def backward(self, dout):
        dx = np.dot(dout, self.W.T)
```

<!-- PDF 第 41 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        self.dW = np.dot(self.x.T, dout)
        self.db = np.sum(dout, axis=0)
        dx = dx.reshape(*self.original_x_shape)
        return dx
```

## 4.6 输出层的反向传播和实现

在输出层，我们一般使用 Softmax 作为激活函数。  
对于 Softmax 函数：  
![第 41 页公式](./images/dl/dl_p41_formula65.png)

其偏导数为：  
![第 41 页公式](./images/dl/dl_p41_formula66.png)

而对于输出层，一般会直接将结果代入损失函数的计算。对于我们之前介绍的分类问题，  
这里选择交叉熵误差（Cross Entropy Error）作为损失函数，就可以得到一个 Softmax-with-Loss  
层，它包含了 Softmax 和 Cross Entropy Loss 两部分。  
导数的计算会比较复杂，可以用计算图表示如下：  
![第 41 页配图](./images/dl/dl_p41_img42.jpg)

简化得：  
<!-- PDF 第 42 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 42 页配图](./images/dl/dl_p42_img43.jpg)

在代码中可以实现为一个类 SoftmaxWithLoss：  
```python
class SoftmaxWithLoss:
    def __init__(self):
        self.loss = None
        self.y = None # softmax 的输出
        self.t = None # 监督数据
    def forward(self, x, t):
        self.t = t
        self.y = softmax(x)
        self.loss = cross_entropy_error(self.y, self.t)
        return self.loss
    def backward(self, dout=1):
        batch_size = self.t.shape[0]
        if self.t.size == self.y.size: # 监督数据是one-hot-vector 的情况
           dx = (self.y - self.t) / batch_size
        else:
           dx = self.y.copy()
           dx[np.arange(batch_size), self.t] -= 1
           dx = dx / batch_size
        return dx
```

## 4.7 反向传播的综合代码实现

<!-- PDF 第 43 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

现在可以在之前手写数字识别案例的基础上，对 SGD 的计算过程进行优化。核心就是  
使用误差的反向传播法来计算梯度，而不是使用差分数值计算；这将大大提升学习的效率。  
对于二层网络 TwoLayerNet，隐藏层由一个 Affine 层和一个 ReLU 层组成，输出层则由  
一个 Affine 层和一个 Softmax-with-Loss 层组成。由于之前已经实现了各层的类，现在只要  
用“搭积木”的方式将它们拼接在一起就可以了。  
将 TwoLayerNet 类的代码实现改进如下：  
```python
import numpy as np
from common.layers import *
from common.gradient import numerical_gradient
from collections import OrderedDict
class TwoLayerNet:
    def __init__(self, input_size, hidden_size, output_size,
weight_init_std = 0.01):
        # 初始化权重
        self.params = {}
        self.params['W1'] = weight_init_std * np.random.randn(input_size,hidden_size)
        self.params['b1'] = np.zeros(hidden_size)
        self.params['W2'] = weight_init_std * np.random.randn(hidden_size,output_size)
        self.params['b2'] = np.zeros(output_size)
        # 生成层
        self.layers = OrderedDict()
        self.layers['Affine1'] = Affine(self.params['W1'],
self.params['b1'])
        self.layers['Relu1'] = Relu()
        self.layers['Affine2'] = Affine(self.params['W2'],
self.params['b2'])
        self.lastLayer = SoftmaxWithLoss()
    def predict(self, x):
```

<!-- PDF 第 44 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        for layer in self.layers.values():
           x = layer.forward(x)
        return x
    # x:输入数据, t:监督数据
    def loss(self, x, t):
        y = self.predict(x)
        return self.lastLayer.forward(y, t)
    def accuracy(self, x, t):
        y = self.predict(x)
        y = np.argmax(y, axis=1)
        if t.ndim != 1 : t = np.argmax(t, axis=1)
        accuracy = np.sum(y == t) / float(x.shape[0])
        return accuracy
    # x:输入数据, t:监督数据
    def numerical_gradient(self, x, t):
        loss_W = lambda W: self.loss(x, t)
        grads = {}
        grads['W1'] = numerical_gradient(loss_W, self.params['W1'])
        grads['b1'] = numerical_gradient(loss_W, self.params['b1'])
        grads['W2'] = numerical_gradient(loss_W, self.params['W2'])
        grads['b2'] = numerical_gradient(loss_W, self.params['b2'])
        return grads
    def gradient(self, x, t):
        # forward
        self.loss(x, t)
        # backward
        dout = 1
        dout = self.lastLayer.backward(dout)
```

<!-- PDF 第 45 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  

```
        layers = list(self.layers.values())
        layers.reverse()
        for layer in layers:
           dout = layer.backward(dout)
        # 设定
        grads = {}
        grads['W1'], grads['b1'] = self.layers['Affine1'].dW,
self.layers['Affine1'].db
        grads['W2'], grads['b2'] = self.layers['Affine2'].dW,
self.layers['Affine2'].db
        return grads
```

接下来的训练过程，跟之前是一样的，只需要调用新的梯度计算函数即可。
