---
title: 第 8 章 卷积神经网络
excerpt: 卷积层、池化层与经典卷积网络结构。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 深度学习
  - PyTorch
  - 学习笔记
---

# 第 8 章 卷积神经网络

卷积层、池化层与经典卷积网络结构。

<!-- more -->

<!-- PDF 第 116 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 8 章 卷积神经网络**  

## 8.1 CNN 概述

<!-- PDF 第 117 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

卷积神经网络（Convolutional Neural Network，CNN）常被用于图像识别、语音识别等  
各种场合。它在计算机视觉领域表现尤为出色，广泛应用于图像分类、目标检测、图像分割  
等任务。  
卷积神经网络的灵感来自于动物视觉皮层组织的神经连接方式，单个神经元只对有限区  
域内的刺激作出反应，不同神经元的感知区域相互重叠从而覆盖整个视野。  
CNN 中新出现了卷积层（Convolution 层）和池化层（Pooling 层），下图是一个 CNN  
的结构：  
![第 117 页配图](./images/dl/dl_p117_img78.jpg)

 卷积层用于提取输入数据的局部特征。  
 池化层用于降维，增强鲁棒性并防止过拟合。  
 全连接层用于整合特征并输出结果。  

## 8.2 卷积层

在全连接层中，相邻层的神经元全部连接在一起，输出的数量可以任意决定，但是却忽  
视了数据的形状。比如，输入数据为图像时，图像通常是长、宽、通道方向上的 3 维数据，  
但是向全连接层输入时却需要将其拉平为 1 维数据，这种情况下 3 维形状的数据中的空间信  
息可能被全连接层忽视掉。  
![第 117 页配图](./images/dl/dl_p117_img79.jpg)

而卷积层可以保持数据形状不变，即接收 3 维形状的输入数据后同样以 3 维形状将数据  
输出至下一层。在 CNN 中，卷积层的输入输出数据也称为特征图（feature map）。  
<!-- PDF 第 118 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 8.2.1 卷积运算

卷积层对数据进行卷积运算，卷积运算相当于图像处理中的滤波器运算。  
![第 118 页配图](./images/dl/dl_p118_img80.jpg)

对于输入数据，卷积运算以一定间隔滑动卷积核的窗口并应用。将各个位置上卷积核的  
元素和输入的对应元素相乘，然后再求和（也称为乘积累加运算、矩阵的内积）。  
![第 118 页配图](./images/dl/dl_p118_img81.jpg)

CNN 中，卷积核的参数对应之前的权重。并且 CNN 中也存在偏置。  
![第 118 页配图](./images/dl/dl_p118_img82.jpg)

### 8.2.2 填充

<!-- PDF 第 119 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

在进行卷积层的处理之前，有时要向输入数据的周围填入固定的数据（比如 0），这称  
为填充（padding）。例如，对形状为 4×4 的数据进行幅度为 1 的填充，即用幅度为 1、值  
为 0 的数据填充周围：  
![第 119 页配图](./images/dl/dl_p119_img83.jpg)

可以看到，4×4 的数据进行幅度为 1 的填充后形状变为 6×6，再经过卷积后数据的形  
状为 4×4。使用填充主要目的是为了调整输出数据的形状大小，避免多次卷积后数据形状  
大小过小导致无法继续进行卷积运算。运用填充可以令数据形状在经过卷积运算后保持不变。  

### 8.2.3 步幅

应用卷积核的位置间隔称之为步幅（stride）。  
之前的例子中步幅都为 1，下面我们进行步幅为 3 的卷积运算：  
![第 119 页配图](./images/dl/dl_p119_img84.jpg)

<!-- PDF 第 120 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 120 页配图](./images/dl/dl_p120_img85.jpg)

可以看到填充和步幅都会影响输出数据的形状大小。增大填充，输出数据形状大小会变  
大；增大步幅，输出数据形状大小会变小。让我们分析一下给定填充和步幅如何计算输出数  
据的形状大小。  
假设输入数据形状为 ，卷积核大小为 ，填充为 ，步幅为 ，输出数据  
![第 120 页公式](./images/dl/dl_p120_formula123.png)

盖完整卷积核的输入部分。  

### 8.2.4 3 维数据的卷积运算

图像是 3 维数据，除了长、宽外还需要处理通道方向。在 3 维数据的卷积运算中，输入  
数据的通道数和卷积核的通道数须设为相同的值。当有多个通道时，会按通道进行输入数据  
和卷积核的卷积运算，并将结果相加得到输出数据。  
<!-- PDF 第 121 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 121 页配图](./images/dl/dl_p121_img86.jpg)

使用 1 个形状为 的卷积核，对形状为 的输入数据进行卷积运算，输  
![第 121 页公式](./images/dl/dl_p121_formula124.png)

![第 121 页配图](./images/dl/dl_p121_img87.jpg)

若想在通道方向获得多个卷积运算的输出，需要使用多个卷积核。  
![第 121 页配图](./images/dl/dl_p121_img88.jpg)

<!-- PDF 第 122 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 122 页公式](./images/dl/dl_p122_formula125.png)

![第 122 页配图](./images/dl/dl_p122_img89.jpg)

若考虑偏置，则：  
![第 122 页配图](./images/dl/dl_p122_img90.jpg)

### 8.2.5 API 使用

```python
torch.nn.Conv2d(in_channels, out_channels, kernel_size, stride, padding)
# in_channels:输入通道数
# out_channels:输出通道数
# kernel_size:卷积核大小
# stride:步幅
# padding:填充幅度
```

例：  
```python
import torch
import matplotlib.pyplot as plt
# 读取图片
img = plt.imread("data/duck.jpg")
print("图片数据形状：", img.shape)
# 将图片数据转换为张量并改变形状
input = torch.tensor(img).permute(2, 0, 1).float()
print("输入特征图形状：", input.shape)
```

<!-- PDF 第 123 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 初始化卷积核
conv = torch.nn.Conv2d(in_channels=3, out_channels=3, kernel_size=9,
stride=3, padding=0, bias=False)
# 对输入特征图进行卷积操作
output = conv(input)
print("输出特征图形状：", output.shape)
# 将输出特征图转换为图片
output = torch.clamp(output.int(), 0, 255) # 限制输出在 0 到 255 之间
output = output.permute(1, 2, 0).detach().numpy()
fig, ax = plt.subplots(1, 2, figsize=(10, 5))
ax[0].imshow(img)
ax[1].imshow(output)
plt.axis("off")
plt.show()
```

## 8.3 池化层

池化层缩小长、宽方向上的空间来进行降维，能够缩减模型的大小并提高计算速度。例  
如，对数据进行步幅为 2 的 2×2 的 Max 池化：  
![第 123 页配图](./images/dl/dl_p123_img91.jpg)

![第 123 页配图](./images/dl/dl_p123_img92.jpg)

<!-- PDF 第 124 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

除了 Max 池化（计算窗口内的最大值），还有 Average 池化（平均池化，计算窗口内  
的平均值）等。一般会将池化的大小窗口和步幅设置为相同的值，比如 2×2 的窗口大小，  
步幅会设置为 2。池化同样也可以设置填充。  
和卷积层不同，池化层没有要学习的参数，并且池化运算按通道独立进行，经过池化运  
算后数据的通道数不会发生变化。  
![第 124 页配图](./images/dl/dl_p124_img93.jpg)

池化的另一个特点是对微小偏差具有鲁棒性，数据发生微小偏差时，池化可能会返回相  
同的结果。例如，数据在宽度方向上偏离 1 个元素，返回的结果不变。  
![第 124 页配图](./images/dl/dl_p124_img94.jpg)

<!-- PDF 第 125 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

API 使用：  
```python
# 最大池化
torch.nn.MaxPool2d(kernel_size, stride, padding)
# 平均池化
torch.nn.AvgPool2d(kernel_size, stride, padding)
```

例：  
```python
import torch
import matplotlib.pyplot as plt
# 读取图片
img = plt.imread("data/duck.jpg")
print("图片数据形状：", img.shape)
# 将图片数据转换为张量并改变形状
input = torch.tensor(img).permute(2, 0, 1).float()
print("输入特征图形状：", input.shape)
# 初始化卷积核
conv = torch.nn.Conv2d(in_channels=3, out_channels=3, kernel_size=9,
stride=3, padding=0, bias=False)
# 对输入特征图进行卷积操作
output1 = conv(input)
print("卷积后输出特征图形状：", output1.shape)
# 初始化池化层
pool = torch.nn.MaxPool2d(kernel_size=6, stride=6, padding=1)
# 进行池化操作
output2 = pool(output1)
print("池化后输出特征图形状：", output2.shape)
# 将输出特征图转换为图片
output1 = torch.clamp(output1.int(), 0, 255) # 限制输出在 0 到 255 之间
output1 = output1.permute(1, 2, 0).detach().numpy()
output2 = torch.clamp(output2.int(), 0, 255) # 限制输出在 0 到 255 之间
output2 = output2.permute(1, 2, 0).detach().numpy()
fig, ax = plt.subplots(1, 3, figsize=(15, 5))
ax[0].imshow(img)
ax[1].imshow(output1)
ax[2].imshow(output2)
plt.axis("off")
```

<!-- PDF 第 126 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
plt.show()
```

## 8.4 深度卷积神经网络

将神经网络的层数加深，可以更有效地提取层次信息，还可以减少参数数量，从而让学  
习更加高效。  
基于 CNN 构建深度神经网络，可以提取出更多的图片信息，大幅提高图像识别精度。  
在人工智能的发展历程中，正是深度卷积神经网络，掀起了最近一轮深度学习的热潮。  
 AlexNet  
2012 年由 Alex Krizhevsky、Ilya Sutskever 与 Geoffrey Hinton 合作提出，是一个基于  
CNN 构建的神经网络模型，主要架构包含 8 层（5 个卷积层+3 个全连接层），激活函数使  
用 ReLU，最后经全连接层输出结果，并且使用了 Dropout。  
![第 126 页配图](./images/dl/dl_p126_img95.jpg)

AlexNet 在当年的 ImageNet 图像分类挑战赛中大幅刷新性能纪录，引发广泛关注；这  
被认为是深度学习兴起的标志。  
 VGG  
2014 年由牛津大学 Visual Geometry Group（视觉几何组）提出。VGG 网络由多个卷积  
-池化层堆叠构成，将有权重的层（卷积层或全连接层）叠加至 16 或 19 层，也被称为  
<!-- PDF 第 127 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

VGG-16 和 VGG-19。  
![第 127 页配图](./images/dl/dl_p127_img96.jpg)

VGG 结构简单，应用性强，因此得到了大量技术人员的青睐。  
 GoogleNet  
2014 年由 Google 团队提出的深度卷积神经网络架构。  
![第 127 页配图](./images/dl/dl_p127_img97.jpg)

<!-- PDF 第 128 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

整体上看，GoogleNet 有更加复杂的网络结构，不过它的底层依然和 CNN 相同。它的  
特点是，引入了“Inception 结构”，使得网络不仅纵向上有深度，在横向上也有深度。  
![第 128 页配图](./images/dl/dl_p128_img98.jpg)

横向上使用多个大小不同的滤波器、最后再合并；有利于 减少参数数量、解决梯度消  
失问题。  
 ResNet  
2015 年由微软团队（何恺明等人）提出，比之前的网络具有更深的结构。  
为了解决深度网络的梯度消失问题，ResNet 以 VGG 为基础，引入了“快捷结构”。  
![第 128 页公式](./images/dl/dl_p128_formula126.png)

差网络”（Residual Network，ResNet）。  
![第 128 页配图](./images/dl/dl_p128_img99.jpg)

<!-- PDF 第 129 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

ResNet 有效地解决了深度网络中的梯度消失和梯度爆炸问题，在加深层的同时，提高  
了网络性能。  

## 8.5 案例：服装分类

使 用 Fashion MNIST 数 据 集 ：  
https://www.kaggle.com/datasets/zalando-research/fashionmnist。  
![第 129 页配图](./images/dl/dl_p129_img100.jpg)

数据集中每个样本都是 28×28 的灰度图像，与来自 10 个类别的标签相关联。标签对应  
如下：  
- 0：T 恤/上衣  
- 1：裤子  
- 2：套头衫  
- 3：连衣裙  
- 4：外套  
- 5：凉鞋  
- 6：衬衫  
- 7：运动鞋  
- 8：包  
- 9：靴子  

### 8.5.1 加载数据

数据在 csv 文件中，每行数据为 1 个样本，第 1 列为标签，2 到 785 列为 784 个像素。  
我们需要将其转换为 28×28 的形状：  
```python
import torch
import pandas as pd
import torch.nn as nn
import matplotlib.pyplot as plt
from torch.utils.data import TensorDataset, DataLoader
```

<!-- PDF 第 130 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 读取数据
fashion_mnist_train = pd.read_csv("data/fashion-mnist_train.csv")
fashion_mnist_test = pd.read_csv("data/fashion-mnist_test.csv")
# 将数据转换为张量，原数据形状为 n×1×784，转换为 n×1×28×28 的张量
X_train = torch.tensor(fashion_mnist_train.iloc[:, 1:].values,
dtype=torch.float32).reshape(-1, 1, 28, 28)
y_train = torch.tensor(fashion_mnist_train.iloc[:, 0].values,
dtype=torch.int64)
X_test = torch.tensor(fashion_mnist_test.iloc[:, 1:].values,
dtype=torch.float32).reshape(-1, 1, 28, 28)
y_test = torch.tensor(fashion_mnist_test.iloc[:, 0].values,
dtype=torch.int64)
plt.imshow(X_train[12345, 0, :, :], cmap="gray")
plt.show()
# 构建数据集
train_dataset = TensorDataset(X_train, y_train)
test_dataset = TensorDataset(X_test, y_test)
```

### 8.5.2 搭建模型

搭建如下结构的模型：  
<!-- PDF 第 131 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 131 页配图](./images/dl/dl_p131_img101.jpg)

```
# 搭建模型
model = nn.Sequential(
    nn.Conv2d(1, 6, kernel_size=5, padding=2),
    nn.Sigmoid(),
    nn.AvgPool2d(kernel_size=2, stride=2),
    nn.Conv2d(6, 16, kernel_size=5),
    nn.Sigmoid(),
    nn.AvgPool2d(kernel_size=2, stride=2),
    nn.Flatten(), # 拉平
    nn.Linear(400, 120),
    nn.Sigmoid(),
    nn.Linear(120, 84),
    nn.Sigmoid(),
    nn.Linear(84, 10),
)
```

给模型一个输入，测试各层输出值形状是否符合预期：  
```
# 查看各层输出数据的形状
```

<!-- PDF 第 132 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
X = torch.rand(size=(1, 1, 28, 28), dtype=torch.float32)
for layer in model:
    X = layer(X)
    print(f"{layer.__class__.__name__:<12}output shape: {X.shape}")
```

### 8.5.3 模型训练

先初始化线性层和卷积层的权重参数。使用交叉熵损失函数和 SGD 优化方法。每个  
epoch 中在训练集上训练模型，并在验证集上验证模型的准确率。  
```python
# 模型训练
def train(model, train_dataset, test_dataset, lr, epoch_num, batch_size,device):
    def init_weights(layer):
        # 对线性层和卷积层使用 Xavier 均匀分布初始化参数
        if type(layer) == nn.Linear or type(layer) == nn.Conv2d:
            nn.init.xavier_uniform_(layer.weight)
    model.apply(init_weights) # 初始化参数
    model.to(device) # 将模型加载到设备
    loss = nn.CrossEntropyLoss() # 损失函数
    optimizer = torch.optim.SGD(model.parameters(), lr=lr) # 优化器
    for epoch in range(epoch_num):
        # 训练过程
        model.train() # 将模型设置为训练模式
        train_loader = DataLoader(dataset=train_dataset,
batch_size=batch_size, shuffle=True)
        loss_accumulate = 0
        train_correct_accumulate = 0
        for batch_count, (X, y) in enumerate(train_loader):
            # 前向传播
            X, y = X.to(device), y.to(device)
            output = model(X)
            # 反向传播
            loss_value = loss(output, y)
            optimizer.zero_grad()
            loss_value.backward()
            optimizer.step()
            # 累加损失
            loss_accumulate += loss_value.item()
            # 累加正确输出的数量
            _, pred = output.max(1)
            train_correct_accumulate += pred.eq(y).sum()
```

<!-- PDF 第 133 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  

```python
            # 打印进度条
            print(f"\repoch:{epoch:0>2}[{'='*(int((batch_count+1) /
len(train_loader) * 50)):<50}]", end="")
        this_loss = loss_accumulate / len(train_loader) # 计算平均损失
        this_train_correct = train_correct_accumulate /
len(train_dataset) # 计算训练准确率
        # 验证过程
        model.eval() # 将模型设置为评估模式
        test_loader = DataLoader(dataset=test_dataset,
batch_size=batch_size, shuffle=True)
        test_correct_accumulate = 0
        with torch.no_grad(): # 关闭梯度计算
            for X, y in test_loader:
            # 前向传播
            X, y = X.to(device), y.to(device)
            output = model(X)
            # 累加正确输出的数量
            _, pred = output.max(1)
            test_correct_accumulate += pred.eq(y).sum()
        this_test_correct = test_correct_accumulate / len(test_dataset) #计算验证准确率
        # 打印损失，训练准确率，验证准确率
        print(f" loss:{this_loss:.6f}, train_acc:{this_train_correct:.6f},
test_acc:{this_test_correct:.6f}")
device = torch.device("cuda" if torch.cuda.is_available() else "cpu") # 如
果 cude 可用则使用 cuda，否则使用 cpu
train(model, train_dataset, test_dataset, lr=0.9, epoch_num=20,
batch_size=256, device=device)
```
