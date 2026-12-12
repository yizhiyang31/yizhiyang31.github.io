---
title: 第 7 章 用 PyTorch 进行深度学习
excerpt: 用 PyTorch 实现数据集、模型、训练与评估的完整流程。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 深度学习
  - PyTorch
  - 学习笔记
---

# 第 7 章 用 PyTorch 进行深度学习

用 PyTorch 实现数据集、模型、训练与评估的完整流程。

<!-- more -->

<!-- PDF 第 86 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 7 章 用 PyTorch 进行深度学习**  

## 7.1 激活函数

PyTorch 中已经实现了神经网络中可能用到的各种激活函数，我们在代码中只要直接调  
用即可。  

### 7.1.1 Sigmoid 函数

![第 86 页公式](./images/dl/dl_p86_formula95.png)

<!-- PDF 第 87 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 87 页配图](./images/dl/dl_p8_img10.jpg)

Sigmoid 函数与其导数图像绘制代码：  
```python
import torch
import matplotlib.pyplot as plt
x = torch.linspace(-10, 10, 1000, requires_grad=True)
fig, ax = plt.subplots(1, 2)
fig.set_size_inches(12, 4)
ax[0].plot(x.data, torch.sigmoid(x).data, "purple")
ax[0].set_title("sigmoid(x)")
ax[0].spines["top"].set_visible(False)
ax[0].spines["right"].set_visible(False)
ax[0].spines["left"].set_position("zero")
ax[0].spines["bottom"].set_position("zero")
ax[0].axhline(0.5, color="gray", alpha=0.7, linewidth=1)
ax[0].axhline(1, color="gray", alpha=0.7, linewidth=1)
torch.sigmoid(x).sum().backward() # 反向传播计算梯度
ax[1].plot(x.data, x.grad, "purple")
ax[1].set_title("sigmoid'(x)")
ax[1].spines["top"].set_visible(False)
ax[1].spines["right"].set_visible(False)
ax[1].spines["left"].set_position("zero")
ax[1].spines["bottom"].set_position("zero")
ax[1].set_ylim(0, 0.3)
plt.show()
```

### 7.1.2 Tanh 函数

![第 87 页公式](./images/dl/dl_p87_formula96.png)

<!-- PDF 第 88 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 88 页公式](./images/dl/dl_p88_formula97.png)

![第 88 页配图](./images/dl/dl_p9_img11.jpg)

Tanh 函数与其导数图像绘制代码：  
```python
import torch
import matplotlib.pyplot as plt
x = torch.linspace(-5, 5, 1000, requires_grad=True)
fig, ax = plt.subplots(1, 2)
fig.set_size_inches(12, 4)
ax[0].plot(x.data, torch.tanh(x).data, "purple")
ax[0].set_title("tanh(x)")
ax[0].spines["top"].set_visible(False)
ax[0].spines["right"].set_visible(False)
ax[0].spines["left"].set_position("zero")
ax[0].spines["bottom"].set_position("zero")
ax[0].axhline(-1, color="gray", alpha=0.7, linewidth=1)
ax[0].axhline(1, color="gray", alpha=0.7, linewidth=1)
torch.tanh(x).sum().backward() # 反向传播计算梯度
ax[1].plot(x.data, x.grad, "purple")
ax[1].set_title("tanh'(x)")
ax[1].spines["top"].set_visible(False)
ax[1].spines["right"].set_visible(False)
ax[1].spines["left"].set_position("zero")
ax[1].spines["bottom"].set_position("zero")
plt.show()
```

### 7.1.3 ReLU 函数

<!-- PDF 第 89 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 89 页公式](./images/dl/dl_p89_formula98.png)

![第 89 页配图](./images/dl/dl_p9_img12.jpg)

ReLU 函数与其导数图像绘制代码：  
```python
import torch
import matplotlib.pyplot as plt
x = torch.linspace(-5, 5, 1000, requires_grad=True)
fig, ax = plt.subplots(1, 2)
fig.set_size_inches(12, 4)
ax[0].plot(x.data, torch.relu(x).data, "purple")
ax[0].set_title("relu(x)")
ax[0].spines["top"].set_visible(False)
ax[0].spines["right"].set_visible(False)
ax[0].spines["left"].set_position("zero")
ax[0].spines["bottom"].set_position("zero")
torch.relu(x).sum().backward() # 反向传播计算梯度
ax[1].plot(x.data, x.grad, "purple")
ax[1].set_title("relu'(x)")
ax[1].spines["top"].set_visible(False)
ax[1].spines["right"].set_visible(False)
ax[1].spines["left"].set_position("zero")
ax[1].spines["bottom"].set_position("zero")
plt.show()
```

### 7.1.4 Softmax 函数

<!-- PDF 第 90 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 90 页公式](./images/dl/dl_p90_formula99.png)

## 7.2 参数初始化和正则化

### 7.2.1 全连接层（nn.Linear）

在神经网络中，参数主要位于全连接层（仿射层 Affine）中。  
PyTorch 提供了 torch.nn 模块，专门用于神经网络的构建和训练。其中全连接层被实现  
为 Linear 类，内部有两个属性：权重 weight 和偏置 bias；这就是神经网络的主要参数。  
```python
import torch.nn as nn
linear = nn.Linear(5, 2)
```

上面代码定义了一个有 5 个输入神经元、2 个输出神经元的全连接层。  

### 7.2.2 常数初始化

所有权重参数初始化为一个常数。  
```python
import torch.nn as nn
linear = nn.Linear(5, 2)
# 全部参数初始化为 0
nn.init.zeros_(linear.weight)
print(linear.weight)
# 全部参数初始化为 1
nn.init.ones_(linear.weight)
print(linear.weight)
# 全部参数初始化为一个常数
nn.init.constant_(linear.weight, 10)
print(linear.weight)
```

注意：将权重初始值设为 0 将无法正确进行学习。严格地说，不能将权重初始值设成一  
样的值。因为这意味着反向传播时权重全部都会进行相同的更新，被更新为相同的值（对称  
的值）。这使得神经网络拥有许多不同的权重的意义丧失了。为了防止“权重均一化”（瓦  
解权重的对称结构），必须随机生成初始值。  
<!-- PDF 第 91 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 7.2.3 秩初始化

权重参数初始化为单位矩阵。  
```python
import torch.nn as nn
linear = nn.Linear(5, 2)
# 参数初始化为单位矩阵
nn.init.eye_(linear.weight)
print(linear.weight)
```

### 7.2.4 正态分布初始化

权重参数按指定均值与标准差正态分布初始化。  
```python
import torch.nn as nn
linear = nn.Linear(5, 2)
# 参数初始化为按指定均值与标准差正态分布
nn.init.normal_(linear.weight, mean=0.0, std=1.0)
print(linear.weight)
```

### 7.2.5 均匀分布初始化

权重参数在指定区间内均匀分布初始化。  
```python
import torch.nn as nn
linear = nn.Linear(5, 2)
# 参数初始化为在区间内均匀分布
nn.init.uniform_(linear.weight, a=0, b=10)
print(linear.weight)
```

### 7.2.6 Xavier 初始化（Glorot 初始化）

Xavier 初始化根据输入和输出的神经元数量调整权重的初始范围，确保每一层的输出方  
差与输入方差相近。适用于 Sigmoid 和 Tanh 等激活函数，能有效缓解梯度消失或爆炸问题。  
![第 91 页公式](./images/dl/dl_p91_formula100.png)

Xavier 正态分布初始化：均值为 0，标准差为 的正态分布。  
![第 91 页公式](./images/dl/dl_p91_formula101.png)

Xavier 均匀分布初始化：区间 内均匀分布。  
```python
import torch.nn as nn
```

<!-- PDF 第 92 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
linear = nn.Linear(5, 2)
# Xavier 正态分布初始化
nn.init.xavier_normal_(linear.weight)
print(linear.weight)
# Xavier 均匀分布初始化
nn.init.xavier_uniform_(linear.weight)
print(linear.weight)
```

### 7.2.7 He 初始化（Kaiming 初始化）

He 初始化根据输入的神经元数量调整权重的初始范围。主要适用于 ReLU 及其变体（如  
Leaky ReLU）激活函数。  
![第 92 页公式](./images/dl/dl_p92_formula102.png)

He 正态分布初始化：均值为 0，标准差为 的正态分布。  
![第 92 页公式](./images/dl/dl_p92_formula103.png)

He 均匀分布初始化：区间 内均匀分布。  
```python
import torch.nn as nn
linear = nn.Linear(5, 2)
# Kaiming 正态分布初始化
nn.init.kaiming_normal_(linear.weight)
print(linear.weight)
# Kaiming 均匀分布初始化
nn.init.kaiming_uniform_(linear.weight)
print(linear.weight)
```

### 7.2.8 Dropout 随机失活

Dropout（随机失活，暂退法）是一种在学习的过程中随机关闭神经元的方法。  
可以通过 torch.nn.Dropout(p)来使用 Dropout，并通过参数 p 来设置失活概率。  
```python
import torch
dropout = torch.nn.Dropout(p=0.5)
x = torch.randint(1, 10, (10,), dtype=torch.float32)
print("Dropout 前：", x)
print("Dropout 后：", dropout(x))
```

## 7.3 搭建神经网络

<!-- PDF 第 93 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 7.3.1 自定义模型

在神经网络框架中，由多个层组成的组件称之为 模块（Module）。  
在 PyTorch 中模型就是一个 Module，各网络层、模块也是 Module。Module 是所有神经  
网络的基类。  
在定义一个 Module 时，我们需要继承 torch.nn.Module 并主要实现两个方法：  
- __init__：定义网络各层的结构，并初始化参数。  
- forward：根据输入进行前向传播，并返回输出。计算其输出关于输入的梯度，可  
通过其反向传播函数进行访问（通常自动发生）。forward 方法是每次调用的具体实现。  
接下来使用 PyTorch 实现下图的神经网络：  
![第 93 页配图](./images/dl/dl_p93_img74.jpg)

第 1 个隐藏层：使用 Xavier 正态分布初始化权重，激活函数使用 Tanh。  
第 2 个隐藏层：使用 He 正态分布初始化权重，激活函数使用 ReLU。  
输出层：按默认方式初始化，激活函数使用 Softmax。  
```python
import torch
import torch.nn as nn
class Model(nn.Module):
    # 初始化
    def __init__(self):
        super(Model, self).__init__() # 调用父类初始化
        self.linear1 = nn.Linear(3, 4) # 第 1 个隐藏层，3 个输入，4 个输出
        nn.init.xavier_normal_(self.linear1.weight) # 初始化权重参数
```

<!-- PDF 第 94 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        self.linear2 = nn.Linear(4, 4) # 第 2 个隐藏层，4 个输入，4 个输出
        nn.init.kaiming_normal_(self.linear2.weight) # 初始化权重参数
        self.out = nn.Linear(4, 2) # 输出层，4 个输入，2 个输出，默认使用 He均匀分布初始化
    # 前向传播
    def forward(self, x):
        x = self.linear1(x) # 经过第 1 个隐藏层
        x = torch.tanh(x) # 激活函数
        x = self.linear2(x) # 经过第 2 个隐藏层
        x = torch.relu(x) # 激活函数
        x = self.out(x) # 经过输出层
        x = torch.softmax(x, dim=1) # 激活函数
        return x
model = Model()
output = model(torch.randn(10, 3))
print("输出：\n", output)
print()
# 使用 named_parameters()查看各层参数
print("模型参数：")
for name, param in model.named_parameters():
    print(name, param)
    print()
# 使用 state_dict()查看各层参数
print("模型参数：\n", model.state_dict())
```

### 7.3.2 查看模型结构和参数数量

可使用 torchsummary.summary 来查看模型结构与参数数量。需要先安装 torchsummary  
```python
from torchsummary import summary
# input_size:特征数，batch_size:样本数
summary(model, input_size=(3,), batch_size=10, device="cpu")
```

<!-- PDF 第 95 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 95 页配图](./images/dl/dl_p95_img75.jpg)

以第 1 个隐藏层为例：每个节点有 3 个权重与 1 个偏置，计 4 个参数，4 个节点共计 16  
个参数。  

### 7.3.3 使用 Sequential 构建模型

可以通过 torch.nn.Sequential 来构建模型，将各层按顺序传入。  
```python
# 构建模型
model = nn.Sequential(
    nn.Linear(3, 4),
    nn.Tanh(),
    nn.Linear(4, 4),
    nn.ReLU(),
    nn.Linear(4, 2),
    nn.Softmax(dim=1),
)
# 初始化参数
def init_weights(m):
    # 对 Linear 层进行初始化
    if type(m) == nn.Linear:
        nn.init.xavier_uniform_(m.weight)
        m.bias.data.fill_(0.01)
model.apply(init_weights) # apply 会遍历所有子模块并依次调用函数
output = model(torch.randn(10, 3))
print("输出：\n", output)
```

Sequential 类使模型构造变得简单，不必自定义类就可以组合新的架构。然而并不是所  
有的架构都是简单的顺序架构，当需要更强的灵活性时还是需要自定义模型。  
<!-- PDF 第 96 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

## 7.4 损失函数

### 7.4.1 分类任务损失函数

1）二分类任务损失函数  
二分类任务常用二元交叉熵损失函数（Binary Cross-Entropy Loss）。  
![第 96 页公式](./images/dl/dl_p96_formula104.png)

```python
import torch
import torch.nn as nn
# 真实值
target = torch.tensor([[1], [0], [0]], dtype=torch.float32)
# 预测值
input = torch.randn((3, 1))
prediction = torch.sigmoid(input)
# 实例化损失函数
loss = nn.BCELoss()
print(loss(prediction, target))
```

2）多分类任务损失函数  
多分类任务常用多类交叉熵损失函数（Categorical Cross-Entropy Loss）。它是对每个类  
别的预测概率与真实标签之间差异的加权平均。  
![第 96 页公式](./images/dl/dl_p96_formula105.png)

- C 是类别数  
- 为真实值（表示 是否为类别 c，通常为 0 或 1）  
![第 96 页公式](./images/dl/dl_p96_formula106.png)

<!-- PDF 第 97 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

注意：调用 torch.nn.CrossEntropyLoss 相当于调用了 torch.nn.LogSoftmax 之后再调用  
torch.nn.NLLLoss。即使用 CrossEntropyLoss 时上一层的输出不需要 Softmax 激活函数，因  
为该损失函数内会自动处理。  
```python
import torch
import torch.nn as nn
# 真实值为标签
target = torch.tensor([1, 0, 3, 2, 5, 4]) # 真实值
input = torch.randn((6, 8)) # 预测值
loss = nn.CrossEntropyLoss() # 实例化损失函数
print(loss(input, target))
# 真实值为概率
target = torch.randn(6, 8).softmax(dim=1) # 真实值
input = torch.randn((6, 8)) # 预测值
loss = nn.CrossEntropyLoss() # 实例化损失函数
print(loss(input, target))
```

### 7.4.2 回归任务损失函数

1）MAE  
平均绝对误差（Mean Absolute Error，MAE），也称 L1 Loss：  
![第 97 页公式](./images/dl/dl_p97_formula107.png)

![第 97 页配图](./images/dl/dl_p22_img24.jpg)

L1 Loss 对异常值鲁棒，但在 0 点处不可导。  
2）MSE  
均方误差（Mean Squared Error ，MSE），也称 L2 Loss：  
<!-- PDF 第 98 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 98 页公式](./images/dl/dl_p98_formula108.png)

![第 98 页配图](./images/dl/dl_p23_img25.jpg)

L2 Loss 对异常值敏感，遇到异常值时易发生梯度爆炸。  
3）Smooth L1  
平滑 L1：  
![第 98 页公式](./images/dl/dl_p98_formula109.png)

![第 98 页配图](./images/dl/dl_p23_img26.jpg)

![第 98 页公式](./images/dl/dl_p98_formula110.png)

示例代码：  
```python
import torch
from torch import nn, optim
```

<!-- PDF 第 99 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
class Model(nn.Module):
    # 初始化
    def __init__(self):
        # 调用父类初始化
        super(Model, self).__init__()
        # 全连接层
        self.linear1 = nn.Linear(5, 3)
        # 初始化权重
        self.linear1.weight.data = torch.tensor(
            [
            [0.1, 0.2, 0.3],
            [0.4, 0.5, 0.6],
            [0.7, 0.8, 0.9],
            [0.10, 1.1, 1.2],
            [1.3, 1.4, 1.5],
            ]
        ).T
        # 初始化偏置
        self.linear1.bias.data = torch.tensor([1.0, 2.0, 3.0])
    # 前向传播
    def forward(self, x):
        x = self.linear1(x)
        return x
# 实例化模型
model = Model()
# 输入值
X = torch.tensor([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], dtype=torch.float)
# 目标值
target = torch.tensor([[0, 0, 0], [0, 0, 0]], dtype=torch.float)
# 计算出输出值
output = model(X)
# 损失函数
loss = nn.MSELoss()
# 反向传播
loss(output, target).backward()
# 优化器
optimizer = optim.SGD(model.parameters(), lr=1)
# 更新参数
optimizer.step()
```

<!-- PDF 第 100 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 清空梯度
optimizer.zero_grad()
# 打印参数
for i in model.state_dict():
    print(i)
    print(model.state_dict()[i])
print()
```

## 7.5 参数更新方法

### 7.5.1 Momentum

Momentum（动量法）会保存历史梯度并给予一定的权重，使其也参与到参数更新中：  
![第 100 页公式](./images/dl/dl_p100_formula111.png)

- ：历史梯度的权重  
- ：当前梯度，即  
![第 100 页公式](./images/dl/dl_p100_formula112.png)

可以通过 torch.optim.SGD() 并设置 momentum 历史梯度权重参数来使用动量法。  
![第 100 页公式](./images/dl/dl_p100_formula113.png)

```python
import numpy as np
import matplotlib.pyplot as plt
def gradient_descent(X, optimizer, n_iters):
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    for epoch in range(n_iters):
        y = X**2 @ w
        y.backward() # 反向传播
        optimizer.step() # 更新参数
        optimizer.zero_grad() # 清空梯度
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
```

<!-- PDF 第 101 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
lr = 1e-2 # 学习率
n_iters = 500 # 迭代次数
# 普通梯度下降
X_clone = X.clone().detach().requires_grad_(True)
X_arr1 = gradient_descent(X_clone, torch.optim.SGD([X_clone], lr=lr),
n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], "r")
# 动量法
X_clone = X.clone().detach().requires_grad_(True)
X_arr2 = gradient_descent(X_clone, torch.optim.SGD([X_clone], lr=lr,
momentum=0.9), n_iters=n_iters)
plt.plot(X_arr2[:, 0], X_arr2[:, 1], "b")
# 绘制等高线图
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
plt.contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
plt.legend(["SGD", "Momentum"])
plt.show()
```

### 7.5.2 学习率衰减

1）等间隔衰减  
可以通过 torch.optim.lr_scheduler.StepLR(optimizer, step_size, gamma)来实现学习率的等  
间隔衰减。  
- optimizer：要实现学习率衰减的优化器  
- step_size：间隔  
- gamma：衰减的比例  
例如，使学习率每隔 20 epoch 衰减为之前的 0.7：  
<!-- PDF 第 102 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 102 页配图](./images/dl/dl_p50_img47.jpg)

```python
import torch
import numpy as np
import matplotlib.pyplot as plt
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
lr = 0.9 # 初始学习率
n_iters = 1000 # 迭代次数
optimizer = torch.optim.SGD([X], lr=lr)
scheduler_lr = torch.optim.lr_scheduler.StepLR(optimizer, step_size=20,
gamma=0.7) # 学习率衰减
X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
lr_list = [] # 记录学习率变化
for epoch in range(n_iters):
    y = X**2 @ w
    y.backward() # 反向传播
    optimizer.step() # 更新参数
    optimizer.zero_grad() # 清空梯度
    X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    lr_list.append(optimizer.param_groups[0]["lr"]) # 记录学习率变化
    scheduler_lr.step() # 学习率衰减
plt.rcParams["font.sans-serif"] = ["KaiTi"]
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
ax[0].contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
ax[0].plot(X_arr[:, 0], X_arr[:, 1], "r")
```

<!-- PDF 第 103 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
ax[0].set_title("梯度下降过程")
ax[1].plot(lr_list, "k")
ax[1].set_title("学习率衰减")
plt.show()
```

2）指定间隔衰减  
可以通过 torch.optim.lr_scheduler.MultiStepLR(optimizer, milestones, gamma)来实现学习  
率的指定间隔衰减。  
- optimizer：要实现学习率衰减的优化器  
- milestones：指定衰减的间隔  
- gamma：衰减的比例  
例如，使学习率在 epoch 达到[10,50,200]时衰减为之前的 0.7：  
![第 103 页配图](./images/dl/dl_p50_img48.jpg)

```python
import torch
import numpy as np
import matplotlib.pyplot as plt
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
lr = 0.9 # 初始学习率
n_iters = 400 # 迭代次数
optimizer = torch.optim.SGD([X], lr=lr)
scheduler_lr = torch.optim.lr_scheduler.MultiStepLR(optimizer,
milestones=[10, 50, 200], gamma=0.7) # 学习率衰减
X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
lr_list = [] # 记录学习率变化
for epoch in range(n_iters):
    y = X**2 @ w
    y.backward() # 反向传播
```

<!-- PDF 第 104 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    optimizer.step() # 更新参数
    optimizer.zero_grad() # 清空梯度
    X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    lr_list.append(optimizer.param_groups[0]["lr"]) # 记录学习率变化
    scheduler_lr.step() # 学习率衰减
plt.rcParams["font.sans-serif"] = ["KaiTi"]
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
ax[0].contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
ax[0].plot(X_arr[:, 0], X_arr[:, 1], "r")
ax[0].set_title("梯度下降过程")
ax[1].plot(lr_list, "k")
ax[1].set_title("学习率衰减")
plt.show()
```

3）指数衰减  
可以通过 torch.optim.lr_scheduler.ExponentialLR(optimizer, gamma)来实现学习率的指数  
衰减。  
- optimizer：要实现学习率衰减的优化器  
![第 104 页公式](./images/dl/dl_p104_formula114.png)

![第 104 页配图](./images/dl/dl_p51_img49.jpg)

```python
import torch
import numpy as np
import matplotlib.pyplot as plt
```

<!-- PDF 第 105 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
lr = 0.9 # 初始学习率
n_iters = 400 # 迭代次数
optimizer = torch.optim.SGD([X], lr=lr)
scheduler_lr = torch.optim.lr_scheduler.ExponentialLR(optimizer,
gamma=0.99) # 学习率衰减
X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
lr_list = [] # 记录学习率变化
for epoch in range(n_iters):
    y = X**2 @ w
    y.backward() # 反向传播
    optimizer.step() # 更新参数
    optimizer.zero_grad() # 清空梯度
    X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    lr_list.append(optimizer.param_groups[0]["lr"]) # 记录学习率变化
    scheduler_lr.step() # 学习率衰减
plt.rcParams["font.sans-serif"] = ["KaiTi"]
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
ax[0].contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
ax[0].plot(X_arr[:, 0], X_arr[:, 1], "r")
ax[0].set_title("梯度下降过程")
ax[1].plot(lr_list, "k")
ax[1].set_title("学习率衰减")
plt.show()
```

### 7.5.3 AdaGrad

AdaGrad（Adaptive Gradient，自适应梯度）会为每个参数适当地调整学习率，并且随  
着学习的进行，梯度会逐渐减小。  
![第 105 页公式](./images/dl/dl_p105_formula115.png)

- ：历史梯度的平方和  
<!-- PDF 第 106 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

可以通过 torch.optim.Adagrad()来使用 AdaGrad。  
![第 106 页公式](./images/dl/dl_p106_formula116.png)

```python
import numpy as np
import matplotlib.pyplot as plt
def adagrad(X, lr, n_iters):
    """AdaGrad 手动实现"""
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    H = torch.zeros_like(X) # 存放历史梯度信息
    for epoch in range(n_iters):
        grad = 2 * X * w.T # 当前梯度
        grad.squeeze_() # 降维
        H += grad**2 # 平方和
        X.data -= lr / (torch.sqrt(H) + 1e-8) * grad # 更新参数，这里 H 后
面加 1e-8 防止分母为 0
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
def gradient_descent(X, optimizer, n_iters):
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    for epoch in range(n_iters):
        y = X**2 @ w
        y.backward() # 反向传播
        optimizer.step() # 更新参数
        optimizer.zero_grad() # 清空梯度
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
lr = 0.9 # 学习率
n_iters = 500 # 迭代次数
# 普通梯度下降
X_clone = X.clone().detach().requires_grad_(True)
X_arr1 = gradient_descent(X_clone, torch.optim.SGD([X_clone], lr=lr),
n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], "r")
```

<!-- PDF 第 107 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# AdaGrad
X_clone = X.clone().detach().requires_grad_(True)
X_arr2 = gradient_descent(X_clone, torch.optim.Adagrad([X_clone], lr=lr),
n_iters=n_iters)
plt.plot(X_arr2[:, 0], X_arr2[:, 1], "b")
# AdaGrad 手动实现
X_clone = X.clone().detach().requires_grad_(True)
X_arr1 = adagrad(X_clone, lr=lr, n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], c="orange", linestyle="--",
linewidth=3)
# 绘制等高线图
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
plt.contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
plt.legend(["SGD", "AdaGrad", "Manual AdaGrad"])
plt.show()
```

### 7.5.4 RMSProp

RMSProp（Root Mean Square Propagation，均方根传播）是在 AdaGrad 基础上的改进，  
它并非将过去所有梯度一视同仁的相加，而是逐渐遗忘过去的梯度，采用指数移动加权平均，  
呈指数地减小过去梯度的尺度。  
![第 107 页公式](./images/dl/dl_p107_formula117.png)

- ：历史梯度平方和的指数移动加权平均  
- ：权重  
可以通过 torch.optim. RMSprop ()并设置 alpha 权重参数来使用 RMSprop。  
![第 107 页公式](./images/dl/dl_p107_formula118.png)

```python
import numpy as np
import matplotlib.pyplot as plt
def rmspropp(X, lr, alpha, n_iters):
    """rmspropp 手动实现"""
```

<!-- PDF 第 108 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    H = torch.zeros_like(X) # 存放历史梯度信息
    for epoch in range(n_iters):
        grad = 2 * X * w.T # 当前梯度
        grad.squeeze_() # 降维
        H = alpha * H + (1 - alpha) * grad**2 # 历史梯度平方和的指数加权平均
        X.data -= lr / (torch.sqrt(H) + 1e-8) * grad # 更新参数，这里 H 后
面加 1e-8 防止分母为 0
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
def gradient_descent(X, optimizer, n_iters):
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    for epoch in range(n_iters):
        y = X**2 @ w
        y.backward() # 反向传播
        optimizer.step() # 更新参数
        optimizer.zero_grad() # 清空梯度
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
lr = 1e-1 # 学习率
n_iters = 1000 # 迭代次数
# 普通梯度下降
X_clone = X.clone().detach().requires_grad_(True)
X_arr1 = gradient_descent(X_clone, torch.optim.SGD([X_clone], lr=lr),
n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], "r")
# RMSProp
X_clone = X.clone().detach().requires_grad_(True)
X_arr2 = gradient_descent(X_clone, torch.optim.RMSprop([X_clone], lr=lr,
alpha=0.99), n_iters=n_iters)
plt.plot(X_arr2[:, 0], X_arr2[:, 1], "b")
# RMSProp 手动实现
X_clone = X.clone().detach().requires_grad_(True)
```

<!-- PDF 第 109 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
X_arr1 = rmspropp(X_clone, lr=lr, alpha=0.99, n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], c="orange", linestyle="--",
linewidth=3)
# 绘制等高线图
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
plt.contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
plt.legend(["SGD", "RMSProp", "Manual RMSProp"])
plt.show()
```

### 7.5.5 Adam

Adam（Adaptive Moment Estimation，自适应矩估计）融合了 Momentum 和 AdaGrad 的  
方法。  
![第 109 页公式](./images/dl/dl_p109_formula119.png)

![第 109 页公式](./images/dl/dl_p109_formula120.png)

- ：学习率  
<!-- PDF 第 110 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 110 页配图](./images/dl/dl_p54_img52.jpg)

可以通过 torch.optim. Adam ()并设置 betas 权重参数元组，其中包含两个权重参数，来  
使用 Adam。  
```python
import torch
import numpy as np
import matplotlib.pyplot as plt
def adam(X, lr, betas, n_iters):
    """Adam 手动实现"""
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    V = torch.zeros_like(X) # 存放历史梯度信息
    H = torch.zeros_like(X) # 存放历史梯度信息
    for epoch in range(n_iters):
        grad = 2 * X * w.T # 当前梯度
        grad.squeeze_() # 降维
        V = betas[0] * V + (1 - betas[0]) * grad # 历史梯度的指数加权平均
        H = betas[1] * H + (1 - betas[1]) * grad**2 # 历史梯度平方和的指数加权平均
        V_hat = V / (1 - betas[0] ** (epoch + 1))
        H_hat = H / (1 - betas[1] ** (epoch + 1))
        X.data -= lr * V_hat / (torch.sqrt(H_hat) + 1e-8) # 更新参数，这
里 H 后面加 1e-8 防止分母为 0
```

<!-- PDF 第 111 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
def gradient_descent(X, optimizer, n_iters):
    X_arr = X.detach().numpy().copy() # 拷贝，用于记录优化过程
    for epoch in range(n_iters):
        y = X**2 @ w
        y.backward() # 反向传播
        optimizer.step() # 更新参数
        optimizer.zero_grad() # 清空梯度
        X_arr = np.vstack([X_arr, X.detach().numpy()]) # 记录优化过程
    return X_arr
# 从(-7, 2)出发
X = torch.tensor([-7, 2], dtype=torch.float32, requires_grad=True)
w = torch.tensor([[0.05], [1.0]], requires_grad=True)
lr = 1e-1 # 学习率
n_iters = 1000 # 迭代次数
# 普通梯度下降
X_clone = X.clone().detach().requires_grad_(True)
X_arr1 = gradient_descent(X_clone, torch.optim.SGD([X_clone], lr=lr),
n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], "r")
# Adam
X_clone = X.clone().detach().requires_grad_(True)
X_arr2 = gradient_descent(X_clone, torch.optim.Adam([X_clone], lr=lr,
betas=(0.9, 0.999)), n_iters=n_iters)
plt.plot(X_arr2[:, 0], X_arr2[:, 1], "b")
# Adam 手动实现
X_clone = X.clone().detach().requires_grad_(True)
X_arr1 = adam(X_clone, lr=lr, betas=(0.9, 0.999), n_iters=n_iters)
plt.plot(X_arr1[:, 0], X_arr1[:, 1], c="orange", linestyle="--",
linewidth=3, alpha=0.7)
# 绘制等高线图
x1_grid, x2_grid = np.meshgrid(np.linspace(-7, 7, 100), np.linspace(-2, 2,100))
y_grid = w.detach().numpy()[0, 0] * x1_grid**2 + w.detach().numpy()[1, 0]* x2_grid**2
```

<!-- PDF 第 112 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
plt.contour(x1_grid, x2_grid, y_grid, levels=30, colors="gray")
plt.legend(["SGD", "Adam", "Manual Adam"])
plt.show()
```

## 7.6 应用案例：房价预测

| pip |  | install |  | torchsummary |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| pip |  | install |  | pandas |  | scikit-learn |

使 用 House Prices 数 据 集 ：  
https://www.kaggle.com/c/house-prices-advanced-regression-techniques。  
![第 112 页配图](./images/dl/dl_p112_img76.jpg)

![第 112 页配图](./images/dl/dl_p112_img77.jpg)

### 7.6.1 导入所需的模块

```python
import torch
import pandas as pd
import torch.nn as nn
import matplotlib.pyplot as plt
```

<!-- PDF 第 113 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from torch.utils.data import TensorDataset, DataLoader
```

### 7.6.2 特征工程

对特征进行处理，数值型特征使用均值填充缺失值，再标准化；类别型特征使用字符串  
“NaN”填充缺失值，再独特编码。之后构造数据集：  
```python
def create_dataset():
    """构造数据集"""
    # 读取数据
    data = pd.read_csv("data/house_prices.csv")
    # 去除无关特征
    data.drop(["Id"], axis=1, inplace=True)
    # 划分特征和目标
    X = data.drop("SalePrice", axis=1)
    y = data["SalePrice"]
    # 筛选出数值型特征
    numerical_features = X.select_dtypes(exclude="object").columns
    # 筛选出类别型特征
    categorical_features = X.select_dtypes(include="object").columns
    # 划分训练集和测试集
    x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=42)
    # 特征预处理
    # 数值型特征先用平均值填充缺失值，再进行标准化
    numerical_transformer = Pipeline(
        steps=[
            ("fillna", SimpleImputer(strategy="mean")),
            ("std", StandardScaler()),
        ]
    )
    # 类别型特征先将缺失值替换为字符串"NaN"，再进行独热编码
    categorical_transformer = Pipeline(
        steps=[
            ("fillna", SimpleImputer(strategy="constant",
fill_value="NaN")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
```

<!-- PDF 第 114 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    # 组合特征预处理器
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, numerical_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )
    # 进行特征预处理
    x_train = pd.DataFrame(preprocessor.fit_transform(x_train).toarray(),
columns=preprocessor.get_feature_names_out())
    x_test = pd.DataFrame(preprocessor.transform(x_test).toarray(),
columns=preprocessor.get_feature_names_out())
    # 构建数据集
    train_dataset = TensorDataset(torch.tensor(x_train.values).float(),
torch.tensor(y_train.values).float())
    test_dataset = TensorDataset(torch.tensor(x_test.values).float(),
torch.tensor(y_test.values).float())
    # 返回训练集，测试集，特征数量
    return train_dataset, test_dataset, x_train.shape[1]
train_dataset, test_dataset, feature_num = create_dataset()
```

### 7.6.3 搭建模型

```
# 搭建模型
model = nn.Sequential(
    nn.Linear(feature_num, 128),
    nn.BatchNorm1d(128),
    nn.ReLU(),
    nn.Dropout(0.2),
    nn.Linear(128, 1),
)
```

### 7.6.4 损失函数

![第 114 页公式](./images/dl/dl_p114_formula121.png)

关于房价的预测我们更加关心相对误差 而非绝对误差 ，比如房价原本 20 万元  
差可能并不算大。因此这里我们使用对数来衡量误差：  
![第 114 页公式](./images/dl/dl_p114_formula122.png)

```python
def log_rmse(pred, target):
```

<!-- PDF 第 115 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    mse = nn.MSELoss()
    pred.squeeze_()
    pred = torch.clamp(pred, 1, float("inf")) # 限制输出在 1 到正无穷之间
    return torch.sqrt(mse(torch.log(pred), torch.log(target)))
```

### 7.6.5 模型训练

```python
# 模型训练
def train(model, train_dataset, test_dataset, lr, epoch_num, batch_size,device):
    def init_weight(layer):
        # 对线性层的权重进行初始化
        if type(layer) == nn.Linear:
            nn.init.xavier_normal_(layer.weight)
    model.apply(init_weight) # 初始化参数
    model = model.to(device) # 将模型加载到设备中
    optimizer = torch.optim.Adam(model.parameters(), lr=lr) # 优化器
    train_loss_list = [] # 记录训练损失
    test_loss_list = [] # 记录验证损失
    for epoch in range(epoch_num):
        # 训练过程
        model.train() # 将模型设置为训练模式
        train_loader = DataLoader(train_dataset, batch_size=batch_size,
shuffle=True)
        train_loss_accumulate = 0
        # 训练模型
        for batch_count, (X, y) in enumerate(train_loader):
            # 前向传播
            X, y = X.to(device), y.to(device)
            output = model(X)
            # 反向传播
            loss_value = log_rmse(output, y)
            optimizer.zero_grad()
            loss_value.backward()
            optimizer.step()
            # 累加损失
            train_loss_accumulate += loss_value.item()
            # 打印进度条
            print(f"\repoch:{epoch:0>3}[{'='*(int((batch_count+1) /
len(train_loader)* 50 )):<50}]", end="")
```

<!-- PDF 第 116 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  

```python
        this_train_loss = train_loss_accumulate / len(train_loader) # 计算平均损失
        train_loss_list.append(this_train_loss) # 记录训练损失
        # 验证过程
        model.eval() # 将模型设置为评估模式
        test_loader = DataLoader(dataset=test_dataset,
batch_size=batch_size, shuffle=True)
        test_loss_accumulate = 0
        with torch.no_grad(): # 关闭梯度计算
            for X, y in test_loader:
            # 前向传播
            X, y = X.to(device), y.to(device)
            output = model(X)
            # 累加损失
            test_loss_accumulate += loss_value.item()
        this_test_loss = test_loss_accumulate / len(test_loader) # 计算平均损失
        test_loss_list.append(this_test_loss) # 记录验证损失
        # 打印训练损失，验证损失
        print(f" train_loss:{this_train_loss:.6f},
test_loss:{this_test_loss:.6f}")
    return train_loss_list, test_loss_list
device = torch.device("cuda" if torch.cuda.is_available() else "cpu") # 如
果 cude 可用则使用 cuda，否则使用 cpu
train_loss_list, test_loss_list = train(model, train_dataset, test_dataset,
0.1, 200, 64, device)
plt.plot(train_loss_list, "r-", label="train_loss", linewidth=3) # 绘制训练损失
plt.plot(test_loss_list, "k--", label="test_loss", linewidth=2) # 绘制验证损失
plt.legend()
plt.show()
```
