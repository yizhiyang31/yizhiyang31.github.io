---
title: 第 2 章 机器学习基本理论
excerpt: 监督学习、无监督学习、损失函数、优化方法与评价指标。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 机器学习
  - sklearn
  - 学习笔记
---

# 第 2 章 机器学习基本理论

监督学习、无监督学习、损失函数、优化方法与评价指标。

<!-- more -->

<!-- PDF 第 5 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 2 章 机器学习基本理论**  
<!-- PDF 第 6 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

## 2.1 机器学习三要素

机器学习的方法一般主要由三部分构成：模型、策略和算法，可以认为：  
机器学习方法 = 模型 + 策略 + 算法  
 模型（model）：总结数据的内在规律，用数学语言描述的参数系统  
 策略（strategy）：选取最优模型的评价准则  
 算法（algorithm）：选取最优模型的具体方法  

## 2.2 机器学习方法分类

机器学习的方法种类繁多，并不存在一个统一的理论体系能够涵盖所有内容。从不同的  
角度，可以将机器学习的方法进行不同的分类：  
- 通常分类：按照有无监督，机器学习可以分为 有监督学习、无监督学习 和 半监  
督学习，除此之外还有 强化学习。  
- 按模型分类：根据模型性质，可以分为概率模型/非概率模型，线性/非线性模型等。  
- 按学习技巧分类：根据算法基于的技巧，可以分为贝叶斯学习、核方法等。  
![第 6 页配图](./images/ml/ml_p6_img5.jpg)

各种类型的机器学习方法可以用下图汇总展示：  
<!-- PDF 第 7 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 7 页配图](./images/ml/ml_p7_img6.jpg)

## 2.3 建模流程

我们可以以监督学习为例，考察一下机器学习的具体过程。  
<!-- PDF 第 8 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 8 页配图](./images/ml/ml_p8_img7.jpg)

可以看到，机器学习是由数据驱动的，核心是利用数据来“训练模型”；模型训练的结  
果需要用一定的方法来进行评估、优化，最终得到一个成熟的学习模型；最后就可以用这个  
模型来进行预测和解决问题了。  
总结监督学习建模的整体流程如下：  
<!-- PDF 第 9 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 9 页配图](./images/ml/ml_p9_img8.jpg)

## 2.4 特征工程

### 2.4.1 什么是特征工程

特征工程（Feature Engineering）是机器学习过程中非常重要的一步，指的是通过对原  
始数据的处理、转换和构造，生成新的特征或选择有效的特征，从而提高模型的性能。简单  
来说，特征工程是将原始数据转换为可以更好地表示问题的特征形式，帮助模型更好地理解  
和学习数据中的规律。优秀的特征工程可以显著提高模型的表现；反之，忽视特征工程可能  
导致模型性能欠佳。  
实际上，特征工程是一个迭代过程。特征工程取决于具体情境。它需要大量的数据分析  
和领域知识。其中的原因在于，特征的有效编码可由所用的模型类型、预测变量与输出之间  
的关系以及模型要解决的问题来确定。在此基础上，辅以不同类型的数据集（如文本与图像）  
则可能更适合不同的特征工程技术。因此，要具体说明如何在给定的机器学习算法中最好地  
实施特征工程可能并非易事。  

### 2.4.2 特征工程的内容

1）特征选择  
<!-- PDF 第 10 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

从原始特征中挑选出与目标变量关系最密切的特征，剔除冗余、无关或噪声特征。这样  
可以减少模型的复杂度、加速训练过程、并减少过拟合的风险。  
特征选择不会创建新特征，也不会改变数据结构。  
（1）过滤法（Filter Method）  
基于统计测试（如卡方检验、相关系数、信息增益等）来评估特征与目标变量之间的关  
系，选择最相关的特征。  
（2）包裹法（Wrapper Method）  
使用模型（如递归特征消除 RFE）来评估特征的重要性，并根据模型的表现进行特征  
选择。  
（3）嵌入法（Embedded Method）  
使用模型本身的特征选择机制（如决策树的特征重要性，L1 正则化的特征选择）来选  
择最重要的特征。  
2）特征转换  
对数据进行数学或统计处理，使其变得更加适合模型的输入要求。  
（1）归一化（Normalization）  
将特征缩放到特定的范围（通常是 0 到 1 之间）。适用于对尺度敏感的模型（如 KNN、  
SVM）。  
（2）标准化（Standardization）  
通过减去均值并除以标准差，使特征的分布具有均值 0，标准差 1。  
（3）对数变换  
对于有偏态的分布（如收入、价格等），对数变换可以将其转化为更接近正态分布的形  
式。  
（4）类别变量的编码  
独热编码（One-Hot Encoding）：将类别型变量转换为二进制列，常用于无序类别特征。  
标签编码（Label Encoding）：将类别型变量映射为整数，常用于有序类别特征。  
目标编码（Target Encoding）：将类别变量的每个类别替换为其对应目标变量的平均值  
或其他统计量。  
频率编码（Frequency Encoding）：将类别变量的每个类别替换为该类别在数据集中的  
出现频率。  
<!-- PDF 第 11 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

3）特征构造  
特征构造是基于现有的特征创造出新的、更有代表性的特征。通过组合、转换、或者聚  
合现有的特征，形成能够更好反映数据规律的特征。  
（1）交互特征  
将两个特征组合起来，形成新的特征。例如，两个特征的乘积、和或差等。  
例如，将年龄与收入结合创建新的特征，可能能更好地反映某些模式。  
（2）统计特征  
从原始特征中提取统计值，例如求某个时间窗口的平均值、最大值、最小值、标准差等。  
例如，在时间序列数据中，你可以从原始数据中提取每个小时、每日的平均值。  
（3）日期和时间特征  
从日期时间数据中提取如星期几、月份、年份、季度等特征。  
例如，将“2000-01-01”转换为“星期几”、“是否节假日”、“月初或月末”等特征。  
4）特征降维  
当数据集的特征数量非常大时，特征降维可以帮助减少计算复杂度并避免过拟合。通过  
降维方法，可以在保持数据本质的情况下减少特征的数量。  
（1）主成分分析（PCA）  
通过线性变换将原始特征映射到一个新的空间，使得新的特征（主成分）尽可能地保留  
数据的方差。  
（2）线性判别分析（LDA）  
一种监督学习的降维方法，通过最大化类间距离与类内距离的比率来降维。  
（3）t-SNE（t-Distributed Stochastic Neighbor Embedding，t 分布随机近邻嵌入）  
一种非线性的降维技术，特别适合可视化高维数据。  
（4）自编码器（Auto Encoder）  
一种神经网络模型，通过压缩编码器来实现数据的降维。  

### 2.4.3 常用方法

对于一个模型来说，有些特征可能很关键，而有些特征可能用处不大。  
例如：  
某个特征取值较接近，变化很小，可能与结果无关。  
某几个特征相关性较高，可能包含冗余信息。  
<!-- PDF 第 12 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

因此，特征选择 在特征工程中是最基本、也最常见的操作。  
另外，在训练模型时有时也会遇到维度灾难，即特征数量过多。我们希望能在确保不丢  
失重要特征的前提下减少维度的数量，来降低训练模型的难度。所以在特征工程中，也经常  
会用到 特征降维 方法。  
1）低方差过滤法  
对于特征的选择，可以直接基于方差来判断，这是最简单的。低方差的特征意味着该特  
征的所有样本值几乎相同，对预测影响极小，可以将其去掉。  
```python
from sklearn.feature_selection import VarianceThreshold
# 低方差过滤：删除方差低于 0.01 的特征
var_thresh = VarianceThreshold(threshold=0.01)
X_filtered = var_thresh.fit_transform(X)
```

2）相关系数法  
通过计算特征与目标变量或特征之间的相关性，筛选出高相关性特征（与目标相关）或  
剔除冗余特征（特征间高度相关）。  
（1）皮尔逊相关系数  
皮尔逊相关系数（Pearson Correlation）用于衡量两个变量的线性相关性，取值范围  
![第 12 页公式](./images/ml/ml_p12_formula1.png)

- 负相关：值接近-1，说明特征随目标变量增加而减少。  
- 无关：值接近 0，说明特征和目标变量无明显关系。  
例如，现有一数据集包括不同渠道广告投放金额与销售额。  
使用 pandas.DataFrame.corrwith(method="pearson")计算各个特征与标签间的皮尔逊相关  
系数。  
```python
import pandas as pd
advertising = pd.read_csv("data/advertising.csv")
advertising.drop(advertising.columns[0], axis=1, inplace=True)
advertising.dropna(inplace=True)
X = advertising.drop("Sales", axis=1)
y = advertising["Sales"]
```

<!-- PDF 第 13 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 计算皮尔逊相关系数
print(X.corrwith(y, method="pearson"))
# TV 0.782224
# Radio 0.576223
# Newspaper 0.228299
# dtype: float64
```

使用 pandas.DataFrame.corr(method="pearson")计算皮尔逊相关系数矩阵。  
```python
import seaborn as sns
import matplotlib.pyplot as plt
# 计算皮尔逊相关系数矩阵
corr_matrix = advertising.corr(method="pearson")
# 可视化热力图
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Feature Correlation Matrix")
plt.show()
```

![第 13 页配图](./images/ml/ml_p13_img9.jpg)

（2）斯皮尔曼相关系数  
斯皮尔曼相关系数（Spearman’s Rank Correlation Coefficient）的定义是等级变量之间的  
皮尔逊相关系数。用于衡量两个变量之间的单调关系，即当一个变量增加时，另一个变量是  
否总是增加或减少（不要求是线性关系）。适用于非线性关系或数据不符合正态分布的情况。  
![第 13 页公式](./images/ml/ml_p13_formula2.png)

- 是两个变量的等级之差  
<!-- PDF 第 14 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

- 是样本数  
斯皮尔曼相关系数的取值范围为 ：  
![第 14 页公式](./images/ml/ml_p14_formula3.png)

![第 14 页公式](./images/ml/ml_p14_formula4.png)

![第 14 页公式](./images/ml/ml_p14_formula5.png)

按数值由小到大排出 、 的等级，并计算等级差：  
```python
import pandas as pd
# 每周学习时长
X = [[5], [8], [10], [12], [15], [3], [7], [9], [14], [6]]
# 数学考试成绩
y = [55, 65, 70, 75, 85, 50, 60, 72, 80, 58]
# 计算斯皮尔曼相关系数
X = pd.DataFrame(X)
y = pd.Series(y)
print(X.corrwith(y, method="spearman"))
# 0.987879
```

<!-- PDF 第 15 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

3）主成分分析（PCA）  
主成分分析（Principal Component Analysis，PCA）是一种常用的降维技术，通过线性  
变换将高维数据投影到低维空间，同时保留数据的主要变化模式。  
![第 15 页配图](./images/ml/ml_p15_img10.jpg)

使用 sklearn.decomposition.PCA 进行主成分分析。参数 n_components 若为小数则表示保  
留多少比例的信息，为整数则表示保留多少个维度。  
```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
n_samples = 1000
# 第 1 个主成分方向
component1 = np.random.normal(0, 1, n_samples)
# 第 2 个主成分方向
component2 = np.random.normal(0, 0.2, n_samples)
# 第 3 个方向（噪声，方差较小）
noise = np.random.normal(0, 0.1, n_samples)
# 构造 3 维数据
X = np.vstack([component1 - component2, component1 + component2, component2+ noise]).T
# 标准化
scaler = StandardScaler()
X_standardized = scaler.fit_transform(X)
# 应用 PCA，将 3 维数据降维到 2 维
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_standardized)
```

<!-- PDF 第 16 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 可视化
# 转换前的 3 维数据可视化
fig = plt.figure(figsize=(12, 4))
ax1 = fig.add_subplot(121, projection="3d")
ax1.scatter(X[:, 0], X[:, 1], X[:, 2], c="g")
ax1.set_title("Before PCA (3D)")
ax1.set_xlabel("Feature 1")
ax1.set_ylabel("Feature 2")
ax1.set_zlabel("Feature 3")
# 转换后的 2 维数据可视化
ax2 = fig.add_subplot(122)
ax2.scatter(X_pca[:, 0], X_pca[:, 1], c="g")
ax2.set_title("After PCA (2D)")
ax2.set_xlabel("Principal Component 1")
ax2.set_ylabel("Principal Component 2")
plt.show()
```

## 2.5 模型评估和模型选择（重点）

### 2.5.1 损失函数

对于模型一次预测结果的好坏，需要有一个度量标准。  
对于监督学习而言，给定一个输入 X，选取的模型就相当于一个“决策函数”f，它可  
以输出一个预测结果 f(X)，而真实的结果（标签）记为 Y。f(X) 和 Y 之间可能会有偏差，我  
们就用一个损失函数（loss function）来度量预测偏差的程度，记作 L(Y,f(X))。  
 损失函数用来衡量模型预测误差的大小；损失函数值越小，模型就越好；  
 损失函数是 f(X)和 Y 的非负实值函数；  
常见的损失函数有：  
1）0-1 损失函数  
![第 16 页公式](./images/ml/ml_p16_formula6.png)

2）平方损失函数  
![第 16 页公式](./images/ml/ml_p16_formula7.png)

3）绝对损失函数  
![第 16 页公式](./images/ml/ml_p16_formula8.png)

<!-- PDF 第 17 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

4）对数似然损失函数  
![第 17 页公式](./images/ml/ml_p17_formula9.png)

### 2.5.2 经验误差

给定一个训练数据集，数据个数为 n：  
![第 17 页公式](./images/ml/ml_p17_formula10.png)

根据选取的损失函数，就可以计算出模型 f(X)在训练集上的平均误差，称为训练误差，  
也被称作 经验误差（empirical error） 或 经验风险（empirical risk）。  
![第 17 页公式](./images/ml/ml_p17_formula11.png)

一般情况下对模型评估的策略，就是考察经验误差；当经验风险最小时，就认为取到了  
最优的模型。这种策略被称为 经验风险最小化（empirical risk minimization，ERM）。  

### 2.5.3 欠拟合与过拟合

拟合（Fitting）是指机器学习模型在训练数据上学习到规律并生成预测结果的过程。理  
想情况下，模型能够准确地捕捉训练数据的模式，并且在未见过的新数据（测试数据）上也  
有良好的表现；即模型具有良好的 泛化能力。  
![第 17 页配图](./images/ml/ml_p17_img11.jpg)

欠拟合（Underfitting）：是指模型在训练数据上表现不佳，无法很好地捕捉数据中的规  
律。这样的模型不仅在训练集上表现不好，在测试集上也同样表现差。  
<!-- PDF 第 18 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 18 页配图](./images/ml/ml_p18_img12.jpg)

过拟合（Overfitting）：是指模型在训练数据上表现得很好，但在测试数据或新数据上  
表现较差的情况。过拟合的模型对训练数据中的噪声或细节过度敏感，把训练样本自身的一  
些特点当作了所有潜在样本都会具有的一般性质，从而失去了泛化能力。  
![第 18 页配图](./images/ml/ml_p18_img13.jpg)

产生欠拟合和过拟合的根本原因，是模型的复杂度过低或过高，从而导致测试误差（泛  
化误差）偏大。  
 欠拟合：模型在训练集和测试集上误差都比较大。模型过于简单，高偏差。  
 过拟合：模型在训练集上误差较小，但在测试集上误差较大。模型过于复杂，高  
方差。  
![第 18 页配图](./images/ml/ml_p18_img14.jpg)

1）产生原因与解决办法  
（1）欠拟合  
产生原因：  
<!-- PDF 第 19 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

 模型复杂度不足：模型过于简单，无法捕捉数据中的复杂关系。  
 特征不足：输入特征不充分，或者特征选择不恰当，导致模型无法充分学习数据  
的模式。  
 训练不充分：训练过程中迭代次数太少，模型没有足够的时间学习数据的规律。  
 过强的正则化：正则化项设置过大，强制模型过于简单，导致模型无法充分拟合  
数据。  
解决办法：  
- 增加模型复杂度：选择更复杂的模型。  
- 增加特征或改进特征工程：添加更多的特征或通过特征工程来创造更有信息量的  
特征。  
- 增加训练时间：增加训练的迭代次数，让模型有更多机会去学习。  
- 减少正则化强度：如果使用了正则化，尝试减小正则化的权重，以让模型更灵活。  
（2）过拟合  
产生原因：  
 模型复杂度过高：模型过于复杂，参数太多。  
 训练数据不足：数据集太小，模型能记住训练数据的细节，但无法泛化到新数据。  
 特征过多：特征太多，模型可能会“记住”数据中的噪声，而不是学到真正的规  
律。  
 训练过长：训练时间过长，导致模型学习到训练数据中的噪声，而非数据的真正  
规律。  
解决办法：  
- 减少模型复杂度：降低模型的参数数量、使用简化的模型或降维来减小模型复杂  
度。  
- 增加训练数据：收集更多数据，或通过数据增强来增加训练数据的多样性。  
- 使用正则化：引入 L1、L2 正则化，避免过度拟合训练数据。  
- 交叉验证：使用交叉验证技术评估模型在不同数据集上的表现，以减少过拟合的  
风险。  
- 早停：训练时，当模型的验证损失不再下降时，提前停止训练，避免过度拟合训  
练集。  
<!-- PDF 第 20 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

2）代码演示  
![第 20 页公式](./images/ml/ml_p20_formula12.png)

![第 20 页公式](./images/ml/ml_p20_formula13.png)

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
plt.rcParams["font.sans-serif"] = ["KaiTi"]
plt.rcParams["axes.unicode_minus"] = False
def polynomial(x, degree):
    """构成多项式，返回 [x^1,x^2,x^3,...,x^n]"""
    return np.hstack([x**i for i in range(1, degree + 1)])
# 生成随机数据
X = np.linspace(-3, 3, 300).reshape(-1, 1)
y = np.sin(X) + np.random.uniform(-0.5, 0.5, 300).reshape(-1, 1)
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
ax[0].plot(X, y, "yo")
ax[1].plot(X, y, "yo")
ax[2].plot(X, y, "yo")
# 划分训练集和测试集
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=42)
# 创建线性回归模型
model = LinearRegression()
# 欠拟合
x_train1 = x_train
x_test1 = x_test
model.fit(x_train1, y_train) # 模型训练
y_pred1 = model.predict(x_test1) # 预测
ax[0].plot(np.array([[-3], [3]]), model.predict(np.array([[-3], [3]])),"c") # 绘制曲线
ax[0].text(-3, 1, f"测试集均方误差：{mean_squared_error(y_test,
y_pred1):.4f}")
ax[0].text(-3, 1.3, f"训练集均方误差：{mean_squared_error(y_train,
model.predict(x_train1)):.4f}")
```

<!-- PDF 第 21 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 恰好拟合
x_train2 = polynomial(x_train, 5)
x_test2 = polynomial(x_test, 5)
model.fit(x_train2, y_train) # 模型训练
y_pred2 = model.predict(x_test2) # 预测
ax[1].plot(X, model.predict(polynomial(X, 5)), "k") # 绘制曲线
ax[1].text(-3, 1, f"测试集均方误差：{mean_squared_error(y_test,
y_pred2):.4f}")
ax[1].text(-3, 1.3, f"训练集均方误差：{mean_squared_error(y_train,
model.predict(x_train2)):.4f}")
# 过拟合
x_train3 = polynomial(x_train, 20)
x_test3 = polynomial(x_test, 20)
model.fit(x_train3, y_train) # 模型训练
y_pred3 = model.predict(x_test3) # 预测
ax[2].plot(X, model.predict(polynomial(X, 20)), "r") # 绘制曲线
ax[2].text(-3, 1, f"测试集均方误差：{mean_squared_error(y_test,
y_pred3):.4f}")
ax[2].text(-3, 1.3, f"训练集均方误差：{mean_squared_error(y_train,
model.predict(x_train3)):.4f}")
plt.show()
```

![第 21 页配图](./images/ml/ml_p21_img15.jpg)

当多项式次数较低时，模型过于简单，拟合效果较差。  
当多项式次数增加后，模型复杂度适中，拟合效果较好，训练误差和测试误差均较低。  
当多项式次数继续增加，模型变得过于复杂，过度学习了噪声，导致训练误差较低而测  
试误差较高。  

### 2.5.4 正则化

正则化（Regularization）是一种在训练机器学习模型时，在损失函数中添加额外项，来  
惩罚过大的参数，进而限制模型复杂度、避免过拟合，提高模型泛化能力的技术。  
![第 21 页公式](./images/ml/ml_p21_formula14.png)

<!-- PDF 第 22 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 22 页公式](./images/ml/ml_p22_formula15.png)

法通过训练学习得到，需要在模型训练开始之前手动设置，这种参数被称为“超参数”。  
两者相互平衡，在模型的拟合能力（偏差）和复杂度之间找到最佳折中。  
常见的正则化技术有 L1 正则化和 L2 正则化。  
1）L1 正则化（Lasso 回归）  
L1 正则化在损失函数中加入参数的绝对值之和：  
原  
![第 22 页公式](./images/ml/ml_p22_formula16.png)

征选择，即模型会自动“丢弃”一些不重要的特征。L1 正则化有助于创建稀疏模型（即许  
多参数为 0）。在解决回归问题时，使用 L1 正则化也被称为“Lasso 回归”。  
超参数控制着正则化的强度。较大的 值意味着强烈的正则化，会使模型更简单，  
可能导致欠拟合。而较小的 值则会使模型更复杂，可能导致过拟合。  
2）L2 正则化（Ridge 回归，岭回归）  
L2 正则化在损失函数中加入参数的平方之和：  
原  
![第 22 页公式](./images/ml/ml_p22_formula17.png)

缩为 0。它会使得模型尽量平滑，从而防止过拟合。  
在解决回归问题时，使用 L2 正则化也被称为“岭回归”。  
3）ElasticNet 正则化(弹性网络回归)  
ElasticNet 正则化结合了 L1 和 L2 正则化，通过调整两个正则化项的比例来取得平衡，  
从而同时具备稀疏性和稳定性的优点。  
<!-- PDF 第 23 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

原  
![第 23 页公式](./images/ml/ml_p23_formula18.png)

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Lasso, Ridge
from sklearn.metrics import mean_squared_error
plt.rcParams["font.sans-serif"] = ["KaiTi"]
plt.rcParams["axes.unicode_minus"] = False
def polynomial(x, degree):
    """构成多项式，返回 [x^1,x^2,x^3,...,x^n]"""
    return np.hstack([x**i for i in range(1, degree + 1)])
# 生成随机数据
X = np.linspace(-3, 3, 300).reshape(-1, 1)
y = np.sin(X) + np.random.uniform(-0.5, 0.5, X.size).reshape(-1, 1)
fig, ax = plt.subplots(2, 3, figsize=(15, 8))
ax[0, 0].plot(X, y, "yo")
ax[0, 1].plot(X, y, "yo")
ax[0, 2].plot(X, y, "yo")
# 划分训练集和测试集
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=42)
x_train1 = polynomial(x_train, 20)
x_test1 = polynomial(x_test, 20)
# 拟合
model = LinearRegression()
model.fit(x_train1, y_train) # 模型训练
y_pred3 = model.predict(x_test1) # 预测
ax[0, 0].plot(X, model.predict(polynomial(X, 20)), "r") # 绘制曲线
```

<!-- PDF 第 24 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
ax[0, 0].text(-3, 1, f"测试集均方误差：{mean_squared_error(y_test,
y_pred3):.4f}")
ax[1, 0].bar(np.arange(20), model.coef_.reshape(-1)) # 绘制所有系数
# L1 正则化-Lasso 回归
lasso = Lasso(alpha=0.01)
lasso.fit(x_train1, y_train) # 模型训练
y_pred3 = lasso.predict(x_test1) # 预测
ax[0, 1].plot(X, lasso.predict(polynomial(X, 20)), "r") # 绘制曲线
ax[0, 1].text(-3, 1, f"测试集均方误差：{mean_squared_error(y_test,
y_pred3):.4f}")
ax[0, 1].text(-3, 1.2, "Lasso 回归")
ax[1, 1].bar(np.arange(20), lasso.coef_) # 绘制所有系数
# L2 正则化-岭回归
ridge = Ridge(alpha=1)
ridge.fit(x_train1, y_train) # 模型训练
y_pred3 = ridge.predict(x_test1) # 预测
ax[0, 2].plot(X, ridge.predict(polynomial(X, 20)), "r") # 绘制曲线
ax[0, 2].text(-3, 1, f"测试集均方误差：{mean_squared_error(y_test,
y_pred3):.4f}")
ax[0, 2].text(-3, 1.2, "岭回归")
ax[1, 2].bar(np.arange(20), ridge.coef_) # 绘制所有系数
plt.show()
```

![第 24 页配图](./images/ml/ml_p24_img16.jpg)

### 2.5.5 交叉验证

交叉验证（Cross-Validation）是一种评估模型泛化能力的方法，通过将数据集划分为多  
个子集，反复进行训练和验证，以减少因单次数据划分带来的随机性误差。通过交叉验证能  
<!-- PDF 第 25 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

更可靠地估计模型在未知数据上的表现，亦能避免因单次数据划分不合理导致的模型过拟合  
或欠拟合。  
1）简单交叉验证（Hold-Out Validation）  
将数据划分为训练集和验证集（如 70%训练，30%验证）。结果受单次划分影响较大，  
可能高估或低估模型性能。  
2）k 折交叉验证（k-Fold Cross-Validation）  
将数据均匀分为 k 个子集（称为“折”），每次用 k−1 折训练，剩余 1 折验证，重复 k  
次后取平均性能。充分利用数据，结果更稳定。  
![第 25 页配图](./images/ml/ml_p25_img17.jpg)

3）留一交叉验证（Leave-One-Out，LOO）  
每次仅留一个样本作为验证集，其余全部用于训练，重复直到所有样本都被验证一次。  
适用于小数据集，计算成本极高。  

## 2.6 模型求解算法

正则化可以有效防止过拟合，增强模型的泛化能力。这时模型的评估策略，就是让结构  
化的经验风险最小，即增加了正则化项的损失函数最小，称为 结构风险最小化（Structural  
Risk Minimization，SRM）。  
![第 25 页公式](./images/ml/ml_p25_formula19.png)

<!-- PDF 第 26 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

这其实就是求解一个 最优化问题。代入训练集所有数据 ，要求最小值的目标函  
![第 26 页公式](./images/ml/ml_p26_formula20.png)

具体求解的算法，可以利用数学公式直接计算解析解，也可以使用迭代算法。  

### 2.6.1 解析法

如果模型损失函数的最小值可以通过数学公式进行严格推导，得到一个解析解，那么就  
直接得到了最优模型的全部参数。这种方法称作解析法。  
1）特点  
 适用条件：目标函数必须可导，且导数方程有解析解。  
 优点：直接且精确；计算高效；  
 缺点：适用条件较为苛刻；特征维度较大时，矩阵求逆计算复杂度极高。  
2）应用示例  
 线性回归问题：可以采用“最小二乘法”求得解析解。  
![第 26 页公式](./images/ml/ml_p26_formula21.png)

可以得到解析解如下：  
![第 26 页公式](./images/ml/ml_p26_formula22.png)

### 2.6.2 梯度下降法（重点）

梯度下降法（gradient descent）是一种常用的一阶优化方法，是求解无约束优化问题最  
简单、最经典的方法之一。梯度下降法是迭代算法，基本思路就是先选取一个适当的初始值  
![第 26 页公式](./images/ml/ml_p26_formula23.png)

<!-- PDF 第 27 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 27 页配图](./images/ml/ml_p27_img18.jpg)

 梯度方向：函数变化增长最快的方向（变量沿此方向变化时函数增长最快）  
 负梯度方向：函数变化减少最快的方向（变量沿此方向变化时函数减少最快）  
因为损失函数是系数的函数，那么如果系数沿着损失函数的负梯度方向变化，此时损失  
函数减少最快，能够以最快速度下降到极小值。  
![第 27 页公式](./images/ml/ml_p27_formula24.png)

1）特点  
 梯度下降不一定能够找到全局的最优解，有可能是一个局部最优解。  
 优点：适用性广；计算简单；  
 缺点：收敛速度慢；可能陷入局部最优。  
2）分类  
（1）批量梯度下降（Batch Gradient Descent，BGD）  
每次迭代使用全部训练数据计算梯度。  
 优点：稳定收敛。  
 缺点：计算开销大。  
（2）随机梯度下降（Stochastic Gradient Descent，SGD）  
每次迭代随机选取一个样本计算梯度。  
 优点：速度快，适合大规模数据。  
 缺点：梯度更新方向不稳定，优化过程震荡较大，可能难以收敛。  
（3）小批量梯度下降（Mini-batch Gradient Descent，MBGD）  
每次迭代使用一小批样本（如 32、64 个）计算梯度。  
<!-- PDF 第 28 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

平衡了 BGD 的稳定性和 SGD 的速度，是最常用的方法。  
3）梯度下降法计算步骤  
（1）初始化参数：随机选择初始参数  
（2）计算梯度：在当前参数下，计算损失函数的梯度  
（3）更新参数：沿负梯度方向调整参数  
（4）重复迭代：直到满足停止条件（如梯度接近零、达到最大迭代次数等）  
4）代码实现  
我们以一个单变量函数为例，介绍梯度下降法的代码实现。  
![第 28 页公式](./images/ml/ml_p28_formula25.png)

使用梯度下降法求解。  
- 初始值取 1  
- 学习率 取 0.1  
-  
![第 28 页公式](./images/ml/ml_p28_formula26.png)

![第 28 页配图](./images/ml/ml_p28_img19.jpg)

示例代码：  
```python
def J(x):
    """目标函数"""
    return (x**2 - 2) ** 2
```

<!-- PDF 第 29 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
def gradient(x):
    """梯度"""
    return 4 * x**3 - 8 * x
x = 1 # x 的初始值
alpha = 0.1 # 学习率
while (j := J(x)) > 1e-30: # 当目标函数的值小于 10 的-30 次幂时停止计算
    print(f"x={x}\tJ={j}")
    grad = gradient(x) # 求解梯度
    x = x - alpha * grad # 更新参数
```

5）应用示例  
 L1 正则化（Lasso 回归）  
梯度下降法求解的推导过程如下：  
![第 29 页公式](./images/ml/ml_p29_formula27.png)

，  
![第 29 页公式](./images/ml/ml_p29_formula28.png)

其中 ，  
![第 29 页公式](./images/ml/ml_p29_formula29.png)

，  
参数更新：  
![第 29 页公式](./images/ml/ml_p29_formula30.png)

可见 L1 正则化项的梯度是一个常数 ，当 很小时会直接变成 0，导致稀疏性。  
 L2 正则化（Ridge 回归，岭回归）  
梯度下降法求解的推导过程如下：  
![第 29 页公式](./images/ml/ml_p29_formula31.png)

<!-- PDF 第 30 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

梯度更新：  
![第 30 页公式](./images/ml/ml_p30_formula32.png)

![第 30 页公式](./images/ml/ml_p30_formula33.png)

可见 L2 正则化项的梯度是 ，相当于在每次更新时都对 进行缩小，但不会直接  
变为 0。  

### 2.6.3 牛顿法和拟牛顿法（了解）

牛顿法也是求解无约束最优化问题的常用方法，核心思想是利用目标函数的二阶导数信  
息，通过迭代逐渐逼近极值点。  
![第 30 页公式](./images/ml/ml_p30_formula34.png)

 缺点：计算复杂；可能发散。  
![第 30 页公式](./images/ml/ml_p30_formula35.png)

牛顿法和拟牛顿法一般用于解决中小规模的凸优化问题。  

## 2.7 模型评价指标（重点）

对学习的泛化性能进行评估，不仅需要有效可行的实验估计方法，还需要有衡量模型泛  
化能力的评价指标，也叫做性能度量（performance measure）。  

### 2.7.1 回归模型评价指标

模型的评价指标用于衡量模型在训练集或测试集上的性能，评估结果反映了模型预测的  
准确性和泛化能力。  
对于回归问题，最常用的性能度量是“均方误差” (Mean Squared Error，MSE)。  
1）平均绝对误差（MAE）  
![第 30 页公式](./images/ml/ml_p30_formula36.png)

2）均方误差（MSE）  
<!-- PDF 第 31 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 31 页公式](./images/ml/ml_p31_formula37.png)

3）均方根误差（RMSE）  
![第 31 页公式](./images/ml/ml_p31_formula38.png)

试图降低 RMSE，可能会导致模型对异常值也拟合度很高，容易过拟合。  
4）R²（决定系数）  
![第 31 页公式](./images/ml/ml_p31_formula39.png)

### 2.7.2 分类模型评价指标

对于分类问题，最常用的指标就是“准确率”（Accuracy），它定义为分类器对测试集  
正确分类的样本数与总样本数之比。此外还有一系列常用的评价指标。  
1）混淆矩阵  
混淆矩阵（Confusion Matrix）是用于评估分类模型性能的工具，展示了模型预测结果  
与实际标签的对比情况。  
对于二分类问题，混淆矩阵是一个 2×2 矩阵：  
![第 31 页配图](./images/ml/ml_p31_img20.jpg)

例如，有 10 个样本。6 个是猫，4 个是狗。假设以猫为正例，模型预测对了 5 个猫，2  
个狗。  
<!-- PDF 第 32 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 32 页配图](./images/ml/ml_p32_img21.jpg)

使用 sklearn.metrics.confusion_matrix 查看混淆矩阵：  
```python
import pandas as pd
import seaborn as sns
from sklearn.metrics import confusion_matrix
label = ["猫", "狗"] # 标签
y_true = ["猫", "猫", "猫", "猫", "猫", "猫", "狗", "狗", "狗", "狗"] # 真实值
y_pred1 = ["猫", "猫", "狗", "猫", "猫", "猫", "猫", "猫", "狗", "狗"] # 预测值
matrix1 = confusion_matrix(y_true, y_pred1, labels=label) # 混淆矩阵
print(pd.DataFrame(matrix1, columns=label, index=label))
sns.heatmap(matrix1, annot=True, fmt='d', cmap='Greens')
```

2）准确率（Accuracy）  
正确预测的比例。  
![第 32 页公式](./images/ml/ml_p32_formula40.png)

![第 32 页配图](./images/ml/ml_p32_img22.jpg)

上述案例中，准确率 。  
![第 32 页公式](./images/ml/ml_p32_formula41.png)

```
label = ["猫", "狗"] # 标签
y_true = ["猫", "猫", "猫", "猫", "猫", "猫", "狗", "狗", "狗", "狗"] # 真实值
y_pred1 = ["猫", "猫", "狗", "猫", "猫", "猫", "猫", "猫", "狗", "狗"] # 预测值
accuracy = accuracy_score(y_true, y_pred1)
```

<!-- PDF 第 33 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
print(accuracy)
```

3）精确率（Precision）  
预测为正例的样本中实际为正例的比例，也叫查准率。  
![第 33 页公式](./images/ml/ml_p33_formula42.png)

![第 33 页配图](./images/ml/ml_p33_img23.jpg)

上述案例中，精确率 。  
![第 33 页公式](./images/ml/ml_p33_formula43.png)

```python
label = ["猫", "狗"] # 标签
y_true = ["猫", "猫", "猫", "猫", "猫", "猫", "狗", "狗", "狗", "狗"] # 真实值
y_pred1 = ["猫", "猫", "狗", "猫", "猫", "猫", "猫", "猫", "狗", "狗"] # 预测值
precision = precision_score(y_true, y_pred1, pos_label="猫") # pos_label指定正例
print(precision)
```

4）召回率（Recall）  
实际为正类的样本中预测为正类的比例，也叫查全率。  
![第 33 页公式](./images/ml/ml_p33_formula44.png)

![第 33 页配图](./images/ml/ml_p33_img24.jpg)

上述案例中，召回率 。  
![第 33 页公式](./images/ml/ml_p33_formula45.png)

```
label = ["猫", "狗"] # 标签
```

<!-- PDF 第 34 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
y_true = ["猫", "猫", "猫", "猫", "猫", "猫", "狗", "狗", "狗", "狗"] # 真实值
y_pred1 = ["猫", "猫", "狗", "猫", "猫", "猫", "猫", "猫", "狗", "狗"] # 预测值
recall = recall_score(y_true, y_pred1, pos_label="猫") # pos_label 指定正例
print(recall)
```

5）F1 分数（F1 Score）  
精确率和召回率的调和平均。  
![第 34 页公式](./images/ml/ml_p34_formula46.png)

![第 34 页公式](./images/ml/ml_p34_formula48.png)

![第 34 页公式](./images/ml/ml_p34_formula47.png)

```python
            o
            f
label = ["猫", "狗"] # 标签
y_true = ["猫", "猫", "猫", "猫", "猫", "猫", "狗", "狗", "狗", "狗"] # 真实值
y_pred1 = ["猫", "猫", "狗", "猫", "猫", "猫", "猫", "猫", "狗", "狗"] # 预测值
f1 = f1_score(y_true, y_pred1, pos_label="猫") # pos_label 指定正例
print(f1)
```

在代码中，我们可通过 sklearn.metrics.classification_report 生成分类任务的评估报告，包  
括精确率、召回率、F1 分数等。  
```python
from sklearn.metrics import classification_report
report = classification_report(y_true, y_pred, labels=[],
target_names=None)
# y_true：真实标签
# y_pred：预测的标签
# labels：可选，指定需要计算的类别列表（默认计算所有出现过的类别）
# target_names：可选，类别名称（默认使用 labels 指定的类别号）
```

例如：  
```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
# 生成一个二分类数据集
X, y = make_classification(n_samples=1000, n_features=20, n_classes=2,
random_state=100)
```

<!-- PDF 第 35 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 划分训练集和测试集
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
random_state=100)
# 训练一个逻辑回归模型
model = LogisticRegression()
model.fit(x_train, y_train)
# 预测
y_pred = model.predict(x_test)
# 生成分类报告
report = classification_report(y_test, y_pred)
print(report)
```

6）ROC 曲线  
 真正例率（TPR）：实际为正例，被预测为正例的比例，即召回率。  
 假正例率（FPR）：实际为负例，被预测为正例的比例。  
 阈值（Threshold）：根据阈值将概率转换为类别标签。  
实际正例数  
![第 35 页公式](./images/ml/ml_p35_formula49.png)

实际负例数  
![第 35 页公式](./images/ml/ml_p35_formula50.png)

型性能的工具，以假正例率（FPR）为横轴，以真正例率（TPR）为纵轴，展示不同阈值下  
模型的表现。绘制 ROC 曲线时，从高到低调整阈值，计算每个阈值的 TPR 和 FPR 并绘制  
所有阈值的点，形成 ROC 曲线。  
<!-- PDF 第 36 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 36 页配图](./images/ml/ml_p36_img25.jpg)

7）案例：绘制 ROC 曲线  
假设一个二分类模型的真实标签和模型输出概率如下：  
样本 真实标签 模型输出概率 样本 真实标签 模型输出概率  
![第 36 页公式](./images/ml/ml_p36_formula51.png)

![第 36 页公式](./images/ml/ml_p36_formula52.png)

按按按模模模型型型输输输出出出概概概率率率排排排序序序  
阈值 ： ， ，点坐标  
![第 36 页公式](./images/ml/ml_p36_formula53.png)

<!-- PDF 第 37 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

根据坐标点绘制 ROC 曲线：  
![第 37 页配图](./images/ml/ml_p37_img26.jpg)

8）AUC 值  
AUC 值代表 ROC 曲线下的面积，用于量化模型性能。AUC 值越大，模型区分正负类  
的能力越强，模型性能越好。AUC 值=0.5 表示模型接近随机猜测，AUC 值=1 代表完美模  
型。  
可通过 sklearn.metrics.roc_auc_score 计算 AUC 值。  
```python
from sklearn.metrics import roc_auc_score
auc_score = roc_auc_score(y_true, y_score)
# y_true: 真实标签（0 或 1）
# y_score: 正例的概率值或置信度
```

例如：  
```python
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
# 生成一个二分类数据集
X, y = make_classification(n_samples=1000, n_features=20, n_classes=2,
random_state=100)
```

<!-- PDF 第 38 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  

```python
# 划分训练集和测试集
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
random_state=100)
# 训练一个逻辑回归模型
model = LogisticRegression()
model.fit(x_train, y_train)
# 预测概率值（取正类的概率）
y_pred_proba = model.predict_proba(x_test)[:, 1]
# 计算 AUC
auc_score = roc_auc_score(y_test, y_pred_proba)
print(auc_score)
```
