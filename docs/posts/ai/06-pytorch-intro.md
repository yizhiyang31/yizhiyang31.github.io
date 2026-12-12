---
title: 第 6 章 PyTorch 简介
excerpt: PyTorch 环境、张量基础、自动求导与模型构建。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 深度学习
  - PyTorch
  - 学习笔记
---

# 第 6 章 PyTorch 简介

PyTorch 环境、张量基础、自动求导与模型构建。

<!-- more -->

<!-- PDF 第 58 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 6 章 PyTorch 简介**  

## 6.1 什么是 PyTorch

PyTorch 是一个开源的 Python 机器学习库，基于 Torch 库（一个有大量机器学习算法支  
持的科学计算框架，有着与 Numpy 类似的张量（Tensor）操作，采用的编程语言是 Lua），  
底层由 C++实现，应用于人工智能领域，如计算机视觉和自然语言处理。  
PyTorch 主要有两大特征：  
- 类似于 NumPy 的张量计算，能在 GPU 或 MPS 等硬件加速器上加速。  
- 基于带自动微分系统的深度神经网络。  
PyTorch 官网：https://pytorch.org/。  

## 6.2 PyTorch 安装

PyTorch 分为 CPU 和 GPU 版本。  
PyTorch 选择安装版本页面：https://pytorch.org/get-started/locally/。  
<!-- PDF 第 59 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 59 页配图](./images/dl/dl_p59_img55.jpg)

### 6.2.1 CPU 版本 PyTorch 安装

若 需 要 离 线 安 装 ， 可 以 考 虑 下 载 whl 包 然 后 自 行 安 装 。 下 载 whl 的 链 接 ：  
https://download.pytorch.org/whl/torch/。  
手 动 下 载 whl 时 ， 需 要 注 意 PyTorch 与 torchvision 之 间 版 本 对 应 关 系 。 可 以 到  
https://github.com/pytorch/vision 或 https://pytorch.org/get-started/previous-versions/查看。  
<!-- PDF 第 60 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 60 页配图](./images/dl/dl_p60_img56.jpg)

### 6.2.2 GPU 版本 PyTorch 安装

绝大多数情况下我们会安装 GPU 版本的 PyTorch。目前 PyTorch 不仅支持 NVIDIA 的  
GPU，还支持 AMD 的 ROCm 的 GPU。  
安装 GPU 版本的 PyTorch 步骤：  
- 根据 NVIDIA 驱动程序版本和要安装的 PyTorch 版本，确定安装哪个版本的 CUDA。  
- 根据安装好的 CUDA 版本，安装对应版本的 PyTorch。  
1）GPU 计算能力要求  
对于 N 卡，需要计算能力（compute capability）≥3.0。  
![第 60 页配图](./images/dl/dl_p60_img57.jpg)

可在 https://developer.nvidia.cn/cuda-gpus#compute 查看 GPU 计算能力。  
2）CUDA 版本选择  
CUDA（Compute Unified Device Architecture）是 NVIDIA 开发的并行计算平台和编程  
平台，允许开发者利用 NVIDIA GPU 的强大计算能力进行通用计算。CUDA 不仅用于图形  
渲染，还广泛应用于科学计算、深度学习、金融建模等领域。  
（1）根据 NVIDIA 驱动程序版本确定支持的最高 CUDA 版本  
<!-- PDF 第 61 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

打开 NVIDIA 控制面板→系统信息→组件，查看 NVCUDA64.DLL 的产品名称栏，可查  
看驱动程序支持的最高 CUDA 版本。  
![第 61 页配图](./images/dl/dl_p61_img58.jpg)

或在命令行中输入 nvidia-smi，在 CUDA Version 栏查看支持的最高 CUDA 版本。  
![第 61 页配图](./images/dl/dl_p61_img59.jpg)

（2）根据 PyTorch 版本选择 CUDA 版本  
需要安装特定版本的 CUDA 版本，才能使用特定版本的 PyTorch。在 PyTorch 下载页面  
可查看该版本 PyTorch 支持的 CUDA 版本。  
<!-- PDF 第 62 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 62 页配图](./images/dl/dl_p62_img60.jpg)

或在 https://download.pytorch.org/whl/torch/查看过往版本 PyTorch 支持的 CUDA 版本。  
例如：  
![第 62 页配图](./images/dl/dl_p62_img61.jpg)

此处的 cu126 表示支持 CUDA12.6 版本。  
3）CUDA 安装（可选）  
NVIDIA 官 网 通 常 只 展 示 最 新 的 CUDA 版 本 ， 过 往 CUDA 版 本 可 在  
https://developer.nvidia.com/cuda-toolkit-archive 下载。  
选择相应 CUDA 版本后，选择要安装的平台，Installer Type 安装方式选择 exe(local)本  
地安装。  
![第 62 页配图](./images/dl/dl_p62_img62.jpg)

双击.exe 文件进行安装，首先需要输入临时解压路径，临时解压路径在安装结束后会自  
动被删除，保持默认即可。点击 OK。  
<!-- PDF 第 63 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 63 页配图](./images/dl/dl_p63_img63.jpg)

若在系统检查环节提示“您正在安装老版本的驱动程序…”，说明安装包中包含的驱动  
程序版本比当前已安装的驱动程序的版本旧，可忽略。点击继续。  
![第 63 页配图](./images/dl/dl_p63_img64.jpg)

同意安装协议并继续。  
<!-- PDF 第 64 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 64 页配图](./images/dl/dl_p64_img65.jpg)

选择精简，会安装所有组件并覆盖现有驱动程序。点击下一步。  
![第 64 页配图](./images/dl/dl_p64_img66.jpg)

<!-- PDF 第 65 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

如果出现以下提示，表明缺少 Visual Studio，部分组件不能正常工作。不用在意，选择  
I understand…。点击 Next。  
![第 65 页配图](./images/dl/dl_p65_img67.jpg)

点击下一步。  
<!-- PDF 第 66 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 66 页配图](./images/dl/dl_p66_img68.jpg)

安装完成，点击关闭。  
![第 66 页配图](./images/dl/dl_p66_img69.jpg)

| pip3 |  | install |  | torch |  | torchvision |  | torchaudio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nvcc |  | -- | version |  |  |  |  |  |

<!-- PDF 第 67 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 67 页配图](./images/dl/dl_p67_img70.jpg)

4）PyTorch 安装  
新建一个虚拟环境来安装 PyTorch。  
| conda |  | create |  | -n |  | pytorch-2.6.0-gpu | python=3.12 |
| --- | --- | --- | --- | --- | --- | --- | --- |

名为 pytorch-2.6.0-gpu，Python 版本为 3.12 的虚拟环境。  
| conda |  | activate |  | pytorch-2.6.0-gpu |
| --- | --- | --- | --- | --- |

在官网 https://pytorch.org/get-started 选择要安装的版本，复制命令，在命令行中执行以  
安装 PyTorch。  
![第 67 页配图](./images/dl/dl_p67_img71.jpg)

| pip |  | config |  | set |
| --- | --- | --- | --- | --- |
| global.index-url |  | https://pypi.tuna.tsinghua.edu.cn/simple |  |  |

安装。  
编写代码时需在 IDE 中选择新创建的虚拟环境作为 Python 解释器。  

## 6.3 张量创建

<!-- PDF 第 68 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

Tensor（张量）是 PyTorch 的核心数据结构。张量在不同学科中有不同的意义，在深度  
学习中张量表示一个多维数组，是标量、向量、矩阵的拓展。如一个 RGB 图像的数组就是  
一个三维张量，第 1 维是图像的高，第 2 维是图像的宽，第 3 维是图像的颜色通道。  

### 6.3.1 基本张量创建

```python
1）torch.tensor(data)创建指定内容的张量
import torch
import numpy as np
# 创建标量张量
tensor1 = torch.tensor(10)
print(tensor1)
# 使用列表创建张量
tensor2 = torch.tensor([1, 2, 3])
print(tensor2)
# 使用 numpy 创建张量
tensor3 = torch.tensor(np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(tensor3)
2）torch.Tensor(size)创建指定形状的张量
import torch
# 创建指定形状的张量，默认类型为 float32
tensor1 = torch.Tensor(3, 2, 4)
print(tensor1)
print(tensor1.dtype)
# 也可以用来创建指定内容的张量
tensor2 = torch.Tensor([[1, 2, 3, 4], [5, 6, 7, 8]])
print(tensor2)
```

3）创建指定类型的张量  
可通过 torch.IntTensor()、torch.FloatTensor()等创建。  
或在 torch.tensor()中通过 dtype 参数指定类型。  
```python
import torch
# 创建 int32 类型的张量
tensor1 = torch.IntTensor(2, 3)
tensor2 = torch.tensor([1, 2, 3], dtype=torch.int32)
print(tensor1)
```

<!-- PDF 第 69 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
print(tensor2)
# 元素类型不匹配则会进行类型转换
tensor1 = torch.IntTensor([1.1, 2.2, 3.6])
tensor2 = torch.tensor([3.1, 2.2, 1.6], dtype=torch.int32)
print(tensor1)
print(tensor2)
# 创建 int64 类型的张量
tensor1 = torch.LongTensor([1, 2, 3])
tensor2 = torch.tensor([1, 2, 3], dtype=torch.int64)
print(tensor1, tensor1.dtype)
print(tensor2, tensor1.dtype)
# 创建 int16 类型的张量
tensor1 = torch.ShortTensor(2, 2)
tensor2 = torch.tensor([1, 2, 3], dtype=torch.int16)
print(tensor1, tensor1.dtype)
print(tensor2, tensor1.dtype)
# 创建 float32 类型的张量
tensor1 = torch.FloatTensor([9, 8, 7])
tensor2 = torch.tensor([1, 2, 3], dtype=torch.float32)
print(tensor1, tensor1.dtype)
print(tensor2, tensor1.dtype)
# 创建 float64 类型的张量
tensor1 = torch.DoubleTensor(2, 3, 1)
tensor2 = torch.tensor([1, 2, 3], dtype=torch.float64)
print(tensor1)
print(tensor2)
```

### 6.3.2 指定区间的张量创建

| conda | install | jupyter | noteboo | k |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| torch.arange( | start, |  | end, |  | step | ) |

```python
import torch
# torch.arange(start, end, step) 在区间[start,end)中创建步长为 step 的张量
tensor1 = torch.arange(10, 30, 2)
print(tensor1)
# torch.arange(end) 创建区间为[0,end)，步长为 1 的张量
tensor2 = torch.arange(6)
print(tensor2)
```

<!-- PDF 第 70 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
import torch
# torch.linspace(start, end, steps) 在区间按元素数量创建张量
tensor1 = torch.linspace(10, 30, 5)
print(tensor1)
```

| tor | ch.linspace( | start, |  | end, |  | steps | ) |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| torch | .logspace( | start, |  | end, |  | steps, |  | base | ) |

```python
import torch
# torch.logspace(start, end, steps, base) 在区间[start,end]之间生成 steps
个数，并以 base 为底，区间内的数为指数创建张量
tensor1 = torch.logspace(1, 3, 3, 2)
print(tensor1)
```

### 6.3.3 按数值填充张量

- torch.zeros(size)创建指定形状的全 0 张量  
- torch.ones(size)创建指定形状的全 1 张量  
| torch.full(size, |  | value) |
| --- | --- | --- |

- torch.empty(size)创建指定形状的未初始化的张量  
| torch.zeros_like( | input | ) |
| --- | --- | --- |

| torch.ones_like( | input | ) |
| --- | --- | --- |

| torch.full_like( | input | , |  | value) |
| --- | --- | --- | --- | --- |

张量  
| torch.empty_like( | input | ) |
| --- | --- | --- |

```python
import torch
# torch.zeros(size) 创建指定形状的全 0 张量
tensor1 = torch.zeros(2, 3)
print(tensor1)
# torch.ones_like(input) 创建与给定张量形状相同的全 1 张量
tensor2 = torch.ones_like(tensor1)
print(tensor2)
# torch.full(size,fill_value) 创建指定形状的按指定值填充的张量
tensor1 = torch.full((2, 3), 6)
print(tensor1)
```

<!-- PDF 第 71 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# torch.empty_like(input) 创建与给定张量形状相同的未初始化的张量
tensor2 = torch.empty_like(tensor3)
print(tensor2)
```

```python
import torch
# torch.eye(n) 创建 n*n 的单位矩阵
tensor1 = torch.eye(3)
print(tensor1)
# torch.eye(n, m) 按指定的行和列创建
tensor2 = torch.eye(3, 4)
print(tensor2)
```

### 6.3.4 随机张量创建

- torch.rand(size)创建在[0,1)上均匀分布的，指定形状的张量  
| torch.eye(n, |  | [m]) |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| torch.randint( | low, |  | high, |  | size | ) |

张量  
- torch.randn(size)创建标准正态分布的，指定形状的张量  
| torch | .normal(mean,std,size) |
| --- | --- |

- torch.rand_like(input)创建在[0,1)上均匀分布的，与给定张量形状相同的张量  
| torch.randint_like(input, |  | low, | high) |
| --- | --- | --- | --- |

定张量形状相同的张量  
- torch.randn_like(input)创建标准正态分布的，与给定张量形状相同的张量  
```python
import torch
# torch.rand(size) 创建在[0,1)上均匀分布的，指定形状的张量
tensor1 = torch.rand(2, 3)
print(tensor1)
# torch.rand_like(input) 创建在[0,1)上均匀分布的，与给定张量形状相同的张量
tensor2 = torch.randint_like(tensor1, 1, 10)
print(tensor2)
# torch.randn(size) 创建标准正态分布的，指定形状的张量
tensor1 = torch.randn(4, 2)
print(tensor1)
```

<!-- PDF 第 72 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# torch.normal(mean,std,size) 创建自定义正态分布的，指定形状的张量。mean 为均值，std 为标准差
tensor2 = torch.normal(5, 1, tensor1.shape)
print(tensor2)
```

- torch.randperm(n)生成从 0 到 n-1 的随机排列，类似洗牌  
```python
import torch
# torch.randperm(n) 生成从 0 到 n-1 的随机排列
tensor1 = torch.randperm(10)
print(tensor1)
```

- torch.random.initial_seed()查看随机数种子  
| torch.manual_seed( | seed | ) |
| --- | --- | --- |

```python
import torch
# 查看随机数种子
print(torch.random.initial_seed())
# 设置随机数种子
torch.manual_seed(42)
print(torch.random.initial_seed())
```

## 6.4 张量转换

### 6.4.1 张量元素类型转换

```python
import torch
tensor1 = torch.tensor([1, 2, 3])
print(tensor1, tensor1.dtype)
# 使用 type 方法修改张量的类型
tensor1 = tensor1.type(torch.float32)
print(tensor1, tensor1.dtype)
2）Tensor.double()等修改张量的类型
import torch
tensor1 = torch.tensor([1, 2, 3])
print(tensor1, tensor1.dtype)
# 使用 double 方法修改张量的类型
tensor1 = tensor1.double()
print(tensor1)
```

<!-- PDF 第 73 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 使用 long 方法修改张量的类型
tensor1 = tensor1.long()
print(tensor1, tensor1.dtype)
```

### 6.4.2 Tensor 与 ndarray 转换

```python
1）Tensor.numpy()将 Tensor 转换为 ndarray，共享内存。使用 copy()避免共享内存import torch
# 使用 numpy()方法将 Tensor 转换为 ndarray，共享内存
tensor1 = torch.rand(3, 2)
numpy_array = tensor1.numpy()
print(tensor1)
print(numpy_array)
print(type(tensor1), type(numpy_array))
print()
tensor1[:, 0] = 4
print(tensor1)
print(numpy_array)
print()
# 使用 copy()方法避免共享内存
numpy_array = tensor1.numpy().copy()
tensor1[:, 0] = -1
print(tensor1)
print(numpy_array)
```

| Tensor.type( | dtype | ) |
| --- | --- | --- |
| torch.from_numpy( | ndarray | ) |

共享内存  
```python
import torch
import numpy as np
# 使用 from_numpy()方法将 ndarray 转换为 Tensor，共享内存
numpy_array = np.random.randn(3)
tensor1 = torch.from_numpy(numpy_array)
print(numpy_array)
print(tensor1)
print()
numpy_array[0] = 100
print(numpy_array)
print(tensor1)
print()
# 使用 copy()方法避免共享内存
```

<!-- PDF 第 74 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
tensor1 = torch.from_numpy(numpy_array.copy())
numpy_array[0] = -1
print(numpy_array)
print(tensor1)
```

3）torch.tensor(ndarray)将 ndarray 转换为 Tensor，不共享内存  
```python
import torch
import numpy as np
# 使用 torch.tensor()将 ndarray 转换为 Tensor
numpy_array = np.random.randn(3)
tensor1 = torch.tensor(numpy_array)
print(numpy_array)
print(tensor1)
print()
numpy_array[0] = 100
print(numpy_array)
print(tensor1)
```

### 6.4.3 Tensor 与标量转换

若张量中只有 1 个元素，Tensor.item()可提取张量中元素为标量。  
```python
import torch
tensor1 = torch.tensor(1)
print(tensor1)
print(tensor1.item())
```

## 6.5 张量数值计算

### 6.5.1 基本运算

1）四则运算  
| + | 、 | - | 、 | * | 、 | / |
| --- | --- | --- | --- | --- | --- | --- |
| add() | 、 | sub() | 、 | mul() | 、 | div() |

```python
import torch
tensor1 = torch.randint(1, 9, (2, 3))
print(tensor1)
print(tensor1 + 10)
print()
```

<!-- PDF 第 75 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# add()，不修改原数据
print(tensor1.add(10))
print(tensor1)
print()
# add_()，修改原数据
print(tensor1.add_(10))
print(tensor1)
```

| add_() | 、 | sub_() | 、 | mul_() | 、 | div_() |
| --- | --- | --- | --- | --- | --- | --- |
| - | 、 | neg | () | 、 | neg_() |  |

```python
import torch
tensor1 = torch.tensor([1, 2, 3])
print(-tensor1)
print()
print(tensor1.neg())
print(tensor1)
print()
print(tensor1.neg_())
print(tensor1)
```

```python
import torch
tensor1 = torch.tensor([1, 2, 3])
print(tensor1**2)
print()
print(tensor1.pow(2))
print(tensor1)
print()
print(tensor1.pow_(2))
print(tensor1)
```

| ** | 、 | pow() | 、 | pow_() |
| --- | --- | --- | --- | --- |
| sqrt() | 、 | sqrt_() |  |  |

```python
import torch
tensor1 = torch.tensor([1.0, 2.0, 3.0])
print(tensor1.sqrt())
print(tensor1)
print()
```

<!-- PDF 第 76 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
print(tensor1.sqrt_())
print(tensor1)
```

```python
import torch
tensor1 = torch.tensor([1.0, 2.0, 3.0])
print(2.71828183**tensor1)
print()
print(tensor1.exp())
print(tensor1)
print()
print(tensor1.exp_())
print(tensor1)
```

| exp() | 、 | exp_() |  |
| --- | --- | --- | --- |
| log | () | 、 | log_() |

```python
import torch
tensor1 = torch.tensor([1.0, 2.0, 3.0])
print(tensor1.log())
print(tensor1)
print()
print(tensor1.log_())
print(tensor1)
```

### 6.5.2 哈达玛积（元素级乘法）

两个矩阵对应位置元素相乘称为哈达玛积（Hadamard product）。  
```python
import torch
tensor1 = torch.tensor([[1, 2], [3, 4]])
tensor2 = torch.tensor([[1, 2], [3, 4]])
print(tensor1 * tensor2)
print(tensor1.mul(tensor2))
```

### 6.5.3 矩阵乘法运算

| * | 、 | mul() |
| --- | --- | --- |
| mm | () |  |

个张量对应维度为 1，广播后进行运算。  
<!-- PDF 第 77 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
import torch
# 2 维矩阵的矩阵乘法
tensor1 = torch.tensor([[1, 2, 3], [4, 5, 6]])
tensor2 = torch.tensor([[1, 2], [3, 4], [5, 6]])
print(tensor1)
print(tensor2)
print(tensor1.mm(tensor2))
print(tensor1 @ tensor2)
print(tensor1.matmul(tensor2))
print()
# 3 维张量的矩阵乘法
tensor1 = torch.tensor([[[1, 2, 3], [4, 5, 6]], [[6, 5, 4], [3, 2, 1]]])
tensor2 = torch.tensor([[[1, 2], [3, 4], [5, 6]], [[6, 5], [4, 3], [2, 1]]])
print(tensor1)
print(tensor2)
print(tensor1 @ tensor2)
print(tensor1.matmul(tensor2))
```

### 6.5.4 节省内存

运行一些操作时可能导致为新的结果分配内存，例如 X=X@Y，发现 id(X)会指向另一个  
位置，这是因为 Python 首先计算 X@Y，为结果分配新的内存，再令 X 指向内存中的新位  
置。  
```python
import torch
X = torch.randint(1, 9, (3, 2, 4))
Y = torch.randint(1, 9, (3, 4, 1))
print(id(X))
X = X @ Y
print(id(X), end="\n\n")
```

| @ | 、 | matmul() |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X[:] |  | = |  | X |  | @ |  | Y |

```python
import torch
X = torch.randint(1, 9, (3, 2, 4))
Y = torch.randint(1, 9, (3, 4, 1))
print(id(X))
X[:] = X @ Y
print(id(X))
```

## 6.6 张量运算函数

<!-- PDF 第 78 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

常见运算函数：  
sum()求和  
| me | an() |
| --- | --- |
| ma | x()/min() |

| arg | max()/argmin() |
| --- | --- |

unique()去重  
sort()排序  
```python
import torch
tensor1 = torch.randint(1, 9, (3, 2, 4))
tensor1 = tensor1.float()
print(tensor1)
print()
# sum() 求和
print("求和")
print(tensor1.sum())
print("按第 0 个维度求和")
print(tensor1.sum(dim=0))
print()
# mean() 求均值)
print("求均值")
print(tensor1.mean())
print("按第 1 个维度求均值")
print(tensor1.mean(dim=1))
print()
# max() 求最大值
print("求最大值")
print(tensor1.max())
print("按第 2 个维度求最大值与索引")
print(tensor1.max(dim=2))
print()
# argmin() 求最小值索引
print("求最小值索引")
print(tensor1.argmin())
print()
```

<!-- PDF 第 79 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# std() 求标准差
print("求标准差")
print(tensor1.std())
print()
# unique() 去重
print("去重")
print(tensor1.unique())
print()
# sort() 排序
print("排序")
print(tensor1.sort())
```

## 6.7 张量索引操作

### 6.7.1 简单索引

```python
import torch
tensor1 = torch.randint(1, 9, (3, 5, 4))
print(tensor1)
print()
# 取 第 0 维第 0
print(tensor1[0])
print()
# 取 第 0 维所有，第 1 维第 1
print(tensor1[:, 1])
print()
# 取 第 0 维所有，第 1 维第 1，第 2 维第 3
print(tensor1[2, 1, 3])
```

### 6.7.2 范围索引

```python
import torch
tensor1 = torch.randint(1, 9, (3, 5, 4))
print(tensor1)
print()
# 取 第 0 维第 1 到最后
print(tensor1[1:])
```

<!-- PDF 第 80 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
print()
# 取 第 0 维最后，第 1 维 1 到 3(包含 3),第 2 维 0 到 2(包含 2)
print(tensor1[-1:, 1:4, 0:3])
print()
```

### 6.7.3 列表索引

```python
import torch
tensor1 = torch.randint(1, 9, (3, 5, 4))
print(tensor1)
print()
# 取 第 0 维第 0，第 1 维第 1 和 第 0 维第 1，第 1 维第 2
print(tensor1[[0, 1], [1, 2]])
print()
# 取 第 0 维第 0，第 1 维第 1、2 和 第 0 维第 1，第 1 维第 1、2
print(tensor1[[[0], [1]], [1, 2]])
```

### 6.7.4 布尔索引

```python
import torch
tensor1 = torch.randint(1, 9, (3, 5, 4))
print(tensor1)
print()
# 取 第 2 维第 0 大于 5 的，返回(dim0,dim1)形状的索引
print(tensor1[:, :, 0] > 5)
print(tensor1[tensor1[:, :, 0] > 5])
print()
# 取 第 1 维第 1 大于 5 的，返回(dim0,dim2)形状的索引
mask = tensor1[:, 1, :] > 5
print(mask)
tensor2 = tensor1.permute(0, 2, 1) # 转换维度为(dim0,dim2,dim1)
print(tensor2[mask])
tensor2 = tensor2[mask].permute(1, 0) # 转换维度为(dim1,?)
print(tensor2)
print()
# 取 第 1 维第 1，第 2 维第 2 大于 5 的，返回(dim0)形状的索引
print(tensor1[:, 1, 2] > 5)
print(tensor1[tensor1[:, 1, 2] > 5])
```

<!-- PDF 第 81 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

## 6.8 张量形状操作

### 6.8.1 交换维度

```python
1）transpose()交换两个维度
import torch
tensor1 = torch.randint(1, 9, (2, 3, 6))
print(tensor1)
print(tensor1.transpose(1, 2)) # 交换第 1 维和第 2 维
2）permute()重新排列多个维度
import torch
tensor1 = torch.randint(1, 9, (2, 3, 6))
print(tensor1)
print(tensor1.permute(2, 0, 1)) # (2, 3, 6)->(6, 2, 3)
```

### 6.8.2 调整形状

```python
1）reshape()调整张量的形状
import torch
tensor1 = torch.randint(1, 9, (3, 5, 4))
print(tensor1)
print(tensor1.reshape(6, 10))
print(tensor1.reshape(3, -1))
2）view()调整张量的形状，需要内存连续。共享内存
```

is_contiguous()判断是否内存连续  
| std | () |
| --- | --- |
| contiguous | () |

```python
import torch
tensor1 = torch.randint(1, 9, (3, 5, 4))
print(tensor1)
print(tensor1.is_contiguous()) # is_contiguous()判断是否内存连续
print(tensor1.view(-1, 10))
tensor1 = tensor1.T
print(tensor1.is_contiguous()) # is_contiguous()判断是否内存连续
print(tensor1.contiguous().view(-1)) # contiguous()强制内存连续
```

### 6.8.3 增加或删除维度

<!-- PDF 第 82 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
1）unsqueeze()在指定维度上增加 1 个维度
import torch
tensor1 = torch.tensor([1, 2, 3, 4, 5])
print(tensor1)
# 在 0 维上增加一个维度
print(tensor1.unsqueeze(dim=0))
# 在 1 维上增加一个维度
print(tensor1.unsqueeze(dim=1))
# 在-1 维上增加一个维度
print(tensor1.unsqueeze(dim=-1))
2）squeeze()删除大小为 1 的维度
import torch
tensor1 = torch.tensor([1, 2, 3, 4, 5])
print(tensor1.unsqueeze_(dim=0))
print(tensor1.squeeze())
```

## 6.9 张量拼接操作

```python
import torch
tensor1 = torch.randint(1, 9, (2, 2, 5))
tensor2 = torch.randint(1, 9, (2, 1, 5))
print(tensor1)
print(tensor2)
print(torch.cat([tensor1, tensor2], dim=1))
2）torch.stack()张量堆叠，按新维度堆叠。所有张量形状必须一致
import torch
torch.manual_seed(42)
tensor1 = torch.randint(1, 9, (3, 1, 5))
tensor2 = torch.randint(1, 9, (3, 1, 5))
print(tensor1)
print(tensor2)
tensor3 = torch.stack([tensor1, tensor2], dim=2)
print(tensor3)
print(tensor3.shape)
```

## 6.10 自动微分模块

<!-- PDF 第 83 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

训练神经网络时，框架会根据设计好的模型构建一个计算图（computational graph），  
来跟踪计算是哪些数据通过哪些操作组合起来产生输出，并通过反向传播算法来根据给定参  
数的损失函数的梯度调整参数（模型权重）。  
PyTorch 具有一个内置的微分引擎 torch.autograd 以支持计算图的梯度自动计算。  
考虑最简单的单层神经网络，具有输入 x、参数 w、偏置 b 以及损失函数：  
![第 83 页配图](./images/dl/dl_p83_img72.jpg)

```python
import torch
# 输入 x
x = torch.tensor(10.0)
# 目标值 y
y = torch.tensor(3.0)
# 初始化权重 w
w = torch.rand(1, 1, requires_grad=True)
# 初始化偏置 b
b = torch.rand(1, 1, requires_grad=True)
z = w * x + b
# 设置损失函数
loss = torch.nn.MSELoss()
loss_value = loss(z, y)
# 反向传播
loss_value.backward()
# 打印 w,b 的梯度
print("w 的梯度:\n", w.grad)
print("b 的梯度:\n", b.grad)
```

该计算图中 x、w、b 为叶子节点，即最基础的节点。叶子节点的数据并非由计算生成，  
因此是整个计算图的基石，叶子节点张量不可以执行 in-place 操作。而最终的 loss 为根节点。  
可通过 is_leaf 属性查看张量是否为叶子节点：  
```python
print(x.is_leaf) # True
print(w.is_leaf) # True
```

<!-- PDF 第 84 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
print(b.is_leaf) # True
print(z.is_leaf) # False
print(y.is_leaf) # True
print(loss_value.is_leaf) # False
```

自动微分的关键就是记录节点的数据与运算。数据记录在张量的 data 属性中，计算记  
录在张量的 grad_fn 属性中。  
计算图根据搭建方式可分为静态图和动态图，PyTorch 是动态图机制，在计算的过程中  
逐步搭建计算图，同时对每个 Tensor 都存储 grad_fn 供自动微分使用。  
若设置张量参数 requires_grad=True，则 PyTorch 会追踪所有基于该张量的操作，并在反  
向传播时计算其梯度。依赖于叶子节点的节点，requires_grad 默认为 True。当计算到根节点  
后，在根节点调用 backward()方法即可反向传播计算计算图中所有节点的梯度。  
非叶子节点的梯度在反向传播之后会被释放掉（除非设置参数 retain_grad=True）。而  
叶子节点的梯度在反向传播之后会保留（累积）。通常需要使用 optimizer.zero_grad()清零参  
数的梯度。  
有时我们希望将某些计算移动到计算图之外，可以使用 Tensor.detach()返回一个新的变  
量，该变量与原变量具有相同的值，但丢失计算图中如何计算原变量的信息。换句话说，梯  
度不会在该变量处继续向下传播。例如：  
```python
import torch
x = torch.ones(2, 2, requires_grad=True)
y = x * x
# 分离 y 来返回一个新变量 u
u = y.detach()
z = u * x
# 梯度不会向后流经 u 到 x
z.sum().backward()
# 反向传播函数计算 z=u*x 关于 x 的偏导数时将 u 作为常数处理，而不是 z=x*x*x 关于 x的偏导数
x.grad == u
# tensor([[True, True],
# [True, True]])
```

## 6.11 机器学习案例：线性回归

| torch. | cat | () |  |  |
| --- | --- | --- | --- | --- |
| pip |  | install |  | matplotlib==3.9 |

通过 PyTorch 训练一个模型一般分为以下 4 个步骤：  
准备数据 → 构建模型 → 定义损失函数与优化器 → 模型训练  
<!-- PDF 第 85 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

接下来，构建数据集并使用 PyTorch 实现线性回归：  
```python
import torch
import matplotlib.pyplot as plt
from torch import nn, optim # 模型、损失函数和优化器
from torch.utils.data import TensorDataset, DataLoader # 数据集和数据加载器
# 构建数据集
X = torch.randn(100, 1) # 输入
w = torch.tensor([2.5]) # 权重
b = torch.tensor([5.2]) # 偏置
noise = torch.randn(100, 1) * 0.1 # 噪声
y = w * X + b + noise # 目标
dataset = TensorDataset(X, y) # 构造数据集对象
dataloader = DataLoader(
    dataset, batch_size=10, shuffle=True
) # 构造数据加载器对象，batch_size 为每次训练的样本数，shuffle 为是否打乱数据
# 构造模型
model = nn.Linear(in_features=1, out_features=1) # 线性回归模型，1 个输入，1 个输出
# 损失函数和优化器
loss = nn.MSELoss() # 均方误差损失函数
optimizer = optim.SGD(model.parameters(), lr=1e-3) # 随机梯度下降，学习率0.001
# 模型训练
loss_list = []
for epoch in range(1000):
    total_loss = 0
    train_num = 0
    for x_train, y_train in dataloader:
        # 每次训练一个 batch 大小的数据
        y_pred = model(x_train) # 模型预测
        loss_value = loss(y_pred, y_train) # 计算损失
        total_loss += loss_value.item()
        train_num += len(y_train)
        optimizer.zero_grad() # 梯度清零
        loss_value.backward() # 反向传播
        optimizer.step() # 更新参数
    loss_list.append(total_loss / train_num)
```

<!-- PDF 第 86 页 -->

> 尚硅谷大模型技术之深度学习  
> ———————————————————————————  
> ——  

```python
print(model.weight, model.bias) # 打印权重和偏置
plt.plot(loss_list)
plt.xlabel("epoch")
plt.ylabel("loss")
plt.show()
```

![第 86 页配图](./images/dl/dl_p86_img73.jpg)
