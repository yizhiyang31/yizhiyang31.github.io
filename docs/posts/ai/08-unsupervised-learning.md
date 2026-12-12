---
title: 第 8 章 无监督学习
excerpt: 聚类、降维与主成分分析等无监督学习方法。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 机器学习
  - sklearn
  - 学习笔记
---

# 第 8 章 无监督学习

聚类、降维与主成分分析等无监督学习方法。

<!-- more -->

<!-- PDF 第 94 页 -->


**第 8 章 无监督学习**  

## 8.1 聚类

### 8.1.1 聚类简介

聚类（Clustering）旨在将数据集中的样本分成若干个簇，使得同一个簇内的对象彼此  
相似，不同簇间的对象差异较大。聚类是一种无监督学习算法，不需要预先标记数据的标签，  
完全依赖数据本身内在结构和特征来进行分组，最终簇所对应的概念语义需由使用者来把握  
和命名。  
聚类的核心是“物以类聚”，具体通过以下步骤实现：  
<!-- PDF 第 95 页 -->


- 定义相似性：选择一个度量标准（如欧氏距离，余弦相似度）来衡量对象之间的相  
似性或距离。  
- 分组：根据相似性将对象分配到不同的簇中。  
- 优化：通过迭代或直接计算，调整簇的划分，使簇内相似性最大化，簇间差异最大  
化。  
聚类应用场景：  
- 市场细分：将消费者按购买习惯分组。  
- 图像分割：将图像像素按颜色或纹理聚类。  
- 异常检测：识别不属于任何主要簇的异常点。  
- 生物信息：对基因表达数据进行分组。  

### 8.1.2 常见聚类算法

1）K 均值聚类  
（1）K 均值聚类介绍  
K 均值聚类（K-means）是基于样本集合划分的聚类方法，将样本集合划分为 个子集  
构成 个簇，将 个样本分到 个簇中，每个样本到其所属簇的中心的距离最小。每个样本只  
能属于一个簇，所以 K 均值聚类是硬聚类。  
![第 95 页配图](./images/ml/ml_p95_img70.jpg)

![第 95 页公式](./images/ml/ml_p95_formula175.png)

首先使用欧氏距离平方作为样本之间的距离：  
<!-- PDF 第 96 页 -->


![第 96 页公式](./images/ml/ml_p96_formula176.png)

![第 96 页公式](./images/ml/ml_p96_formula177.png)

![第 96 页公式](./images/ml/ml_p96_formula178.png)

个簇，所有可能的分法数目 ，这个数目是指数级的，现实  
![第 96 页公式](./images/ml/ml_p96_formula179.png)

（2）K 均值聚类工作流程  
 初始化，随机选择 个样本点作为初始簇中心。  
 对样本进行聚类，计算每个样本到各个簇中心的距离，将每个样本分到与其最近  
的簇，构成聚类结果。  
 计算聚类结果中每个簇中所有样本的均值，作为新的簇中心。  
 使用新的簇中心重复上述过程，直到收敛或符合停止条件（例如划分不再改变）。  
（3）K 均值聚类特点  
K 均值聚类的初始中心的选择会直接影响聚类结果，并且不适合非凸形状簇。  
K 均值聚类需要事先指定簇个数 ，而实际中最优的 值是不知道的，需要尝试使用不  
同的 值检验聚类结果质量，可以采用二分查找快速找到最优 值。聚类结果的质量可以用  
簇的平均直径来衡量，一般地，簇个数变小时平均直径会增加；簇个数变大超过某个值后平  
均直径会不变，而这个值正是最优的 值。  
2）层次聚类  
层次聚类（Hierarchical Clustering）假设簇之间存在层次结构，将样本聚到层次化的簇  
中。层次聚类有自下而上的聚合方法和自上而下的分裂方法。因为每个样本只属于一个簇，  
所以层次聚类属于硬聚类。  
<!-- PDF 第 97 页 -->


聚合聚类：开始将每个样本各自分到一个簇，之后将相距最近的两个簇合并，如此往复  
直至满足停止条件（例如达到预设的簇的个数、每个簇只包含一个样本、簇内样本相似性达  
到某个阈值等）。  
![第 97 页配图](./images/ml/ml_p97_img71.jpg)

分裂聚类：开始将整个数据集视作一个整体，之后根据某种距离或相似性度量，选择一  
个现有的簇将其分裂成两个簇，使分裂后子簇内相似性高，子簇间差异大，如此往复直至满  
足停止条件。  
3）密度聚类  
密度聚类（Density-Based Clustering）假设聚类结构能通过样本分布的紧密程度确定。  
通常情况下，密度聚类算法从样本密度的角度来考察样本之间的可连接性，并基于可连接样  
本不断扩展簇以获得最终聚类效果。  
DBSCAN 是一种著名的密度聚类算法，基于邻域参数来刻画样本分布的紧密程度。对  
![第 97 页公式](./images/ml/ml_p97_formula180.png)

- 密度直达：若 位于 的 -邻域中，且 是核心对象，则称 由 密度直达。  
![第 97 页公式](./images/ml/ml_p97_formula181.png)

- 密度相连：对 和 ，存在 使得 和 均由 密度可达，则称 与 密度相连。  
- 噪声点：不属于任何簇的点，既不是核心对象也不在核心对象邻域内。  
<!-- PDF 第 98 页 -->


![第 98 页配图](./images/ml/ml_p98_img72.jpg)

基于这些概念，DBSCAN 将簇定义为由密度可达关系导出的最大密度相连样本集合。  
DBSCAN 先根据邻域参数（ 、 ）找出所有核心对象，再以任一核心对象为出发点找  
出由其密度可达的样本生成一个簇，直到所有核心对象均被访问过为止。  
![第 98 页配图](./images/ml/ml_p98_img73.jpg)

密度聚类能识别任意形状的簇，可以自动识别并排除噪声点。但 、 的选择对密  
度聚类结果影响较大，且密度聚类难以适应密度变化较大的数据集。  

### 8.1.3 K-means API 使用

```
kmeans = KMeans(n_clusters=3)
# n_clusters: 指定 K 的值
kmeans.fit(X) # 训练
kmeans.predict(X) # 预测
kmeans.fit_predict(X) # 训练并预测
```

示例代码：  
```python
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
```

<!-- PDF 第 99 页 -->


```python
from sklearn.datasets import make_blobs
plt.rcParams["font.sans-serif"] = ["KaiTi"]
plt.rcParams["axes.unicode_minus"] = False
# 使用 make_blobs 生成 3 个簇，每个簇 100 个点
X, y_true = make_blobs(n_samples=300, centers=3, cluster_std=2)
fig, ax = plt.subplots(2, figsize=(8, 8))
ax[0].scatter(X[:, 0], X[:, 1], s=50, c="gray", label="原始数据")
ax[0].set_title("原始数据")
ax[0].legend()
# 使用 K-Means 聚类
kmeans = KMeans(n_clusters=3)
kmeans.fit(X)
y_kmeans = kmeans.predict(X) # 预测每个点的簇标签
centers = kmeans.cluster_centers_ # 获取簇中心
ax[1].scatter(X[:, 0], X[:, 1], s=50, c=y_kmeans)
ax[1].scatter(centers[:, 0], centers[:, 1], s=200, c="red", marker="o",label="簇中心")
ax[1].set_title("K-means 聚类结果 (K=3)")
ax[1].legend()
plt.show()
```

<!-- PDF 第 100 页 -->


![第 100 页配图](./images/ml/ml_p100_img74.jpg)

### 8.1.4 聚类模型评估（了解）

由于聚类任务没有预定义的标签（不像监督学习有真实类别可供比较），所以需要依赖  
聚类结果和原始数据来衡量模型的好坏，主要关注簇内的紧凑性和簇间的分离性。  
1）轮廓系数（Silhouette Coefficient）  
计算每个样本到同簇其他样本的平均距离（内聚度 ）和到最近其他簇样本的平均距离  
（分离度 ），综合评价聚类紧密度和分离度。  
![第 100 页公式](./images/ml/ml_p100_formula182.png)

2）簇内平方和（Within-Cluster Sum of Squares）  
衡量簇内数据点到簇中心的总距离平方和，常用于 K-means。  
<!-- PDF 第 101 页 -->


![第 101 页公式](./images/ml/ml_p101_formula183.png)

3）肘部法  
肘部法用于确定最佳簇数 ，在使用 K-means 时非常常见，它通过绘制簇数 和某个聚  
类质量指标（通常是簇内平方和）的关系曲线，找到一个拐点或“肘部”，即增加簇数带来  
的收益显著减少的点，这个点通常被认为是最佳的 值。  
![第 101 页配图](./images/ml/ml_p101_img75.jpg)

4）CH 指数（Calinski-Harabasz Index）  
簇间和簇内分散度的比值，也称方差比准则：  
![第 101 页公式](./images/ml/ml_p101_formula184.png)

<!-- PDF 第 102 页 -->


![第 102 页公式](./images/ml/ml_p102_formula185.png)

：簇内平方和。  
5）聚类评估 API 使用  
```python
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score, calinski_harabasz_score
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 使用 make_blobs 生成 3 个簇，每个簇 100 个点
X, y_true = make_blobs(n_samples=300, centers=3, cluster_std=5)
# 使用 K-Means 聚类
kmeans = KMeans(n_clusters=3)
kmeans.fit(X)
y_kmeans = kmeans.predict(X) # 预测每个点的簇标签
centers = kmeans.cluster_centers_ # 获取簇中心
plt.scatter(X[:, 0], X[:, 1], s=50, c=y_kmeans, cmap="viridis")
plt.scatter(centers[:, 0], centers[:, 1], s=200, c="red", marker="*",label="簇中心")
plt.legend()
print("簇内平方和：", kmeans.inertia_)
print("轮廓系数：", silhouette_score(X, y_kmeans))
print("CH 指数：", calinski_harabasz_score(X, y_kmeans))
plt.show()
```

## 8.2 降维（了解）

### 8.2.1 奇异值分解

1）奇异值分解简介  
奇异值分解（Singular Value Decomposition，SVD）是一种矩阵因子分解方法，用于将  
矩阵分解为更简单的形式，从而揭示数据的内在结构和特性。通过保留最大的几个奇异值及  
其对应的奇异向量，可以近似重构原始矩阵，减少数据维度，同时保留主要信息。主成分分  
析，潜在语义分析等都用到了奇异值分解。  
![第 102 页公式](./images/ml/ml_p102_formula186.png)

![第 102 页公式](./images/ml/ml_p102_formula187.png)

<!-- PDF 第 103 页 -->


![第 103 页公式](./images/ml/ml_p103_formula188.png)

![第 103 页配图](./images/ml/ml_p103_img76.jpg)

例：  
![第 103 页公式](./images/ml/ml_p103_formula189.png)

矩阵 的奇异值分解可以通过求对称矩阵 的特征值和特征向量得到。 的单位化  
特征向量构成正交矩阵 的列； 的特征值的平方根为奇异值 ，对其由大到小排列作为  
![第 103 页公式](./images/ml/ml_p103_formula190.png)

首先求 的特征值和特征向量：  
![第 103 页公式](./images/ml/ml_p103_formula191.png)

![第 103 页公式](./images/ml/ml_p103_formula192.png)

<!-- PDF 第 104 页 -->


将特征值带入方程求出对应的特征向量，并将特征向量单位化，得到单位特征向量构成  
正交矩阵 ：  
![第 104 页公式](./images/ml/ml_p104_formula193.png)

![第 104 页公式](./images/ml/ml_p104_formula194.png)

![第 104 页公式](./images/ml/ml_p104_formula195.png)

以求 的奇异值分解为例：  
![第 104 页公式](./images/ml/ml_p104_formula196.png)

![第 104 页公式](./images/ml/ml_p104_formula197.png)

<!-- PDF 第 105 页 -->


![第 105 页公式](./images/ml/ml_p105_formula198.png)

![第 105 页公式](./images/ml/ml_p105_formula199.png)

![第 105 页公式](./images/ml/ml_p105_formula200.png)

<!-- PDF 第 106 页 -->


![第 106 页公式](./images/ml/ml_p106_formula201.png)

### 8.2.2 主成分分析

1）主成分分析简介  
主成分分析（Principal Component Analysis，PCA）是一种常用的无监督学习方法，旨  
在找到数据中“最重要的方向”，即方差最大的方向，并用这些方向重新表达数据。  
在主成分分析过程中，首先将数据的每个特征规范化为平均值为 0 方差为 1，以消除不  
同特征之间量纲的差异，再使用正交变换把线性相关的原始数据转换为线性无关的新数据  
（主成分）。主成分彼此正交并且能够最大化地保留原始数据的方差信息。主成分分析主要  
用于降维和发现数据的基本结构。  
主成分分析可直观解释为对数据所在的原始坐标系进行旋转变换，将数据投影到新坐标  
系的坐标轴上，新坐标系的第一坐标轴、第二坐标轴等分别表示第一主成分、第二主成分等。  
数据在每一轴上的坐标值的平方表示相应变量的方差，并且这个坐标系是所有可能的新坐标  
系中，坐标轴上的方差的和最大的。  
![第 106 页配图](./images/ml/ml_p106_img77.jpg)

在数据总体上进行的主成分分析称为总体主成分分析，在有限样本上进行的主成分分析  
称为样本主成分分析。在实际问题中，通常需要在观测数据上进行主成分分析，也就是样本  
主成分分析。  
传统的主成分分析通过协方差矩阵或相关矩阵的特征值分解进行。  
<!-- PDF 第 107 页 -->


- 协方差矩阵描述变量之间的方差和协方差，适用于未标准化的数据；  
- 相关矩阵描述变量之间的标准化相关性，适用于标准化的数据。  
- 特征值分解的结果给出了主成分的方向（特征向量）和每个主成分的方差（特征  
值）。  
现在常用的方法是通过奇异值分解（SVD）进行主成分分析。  
2）奇异值分解实现主成分分析  
通过奇异值分解实现主成分分析可以避免计算协方差矩阵或相关矩阵，可以提高计算效  
率。  
计算过程如下：  
![第 107 页公式](./images/ml/ml_p107_formula202.png)

数学验证如下：  
给定的样本矩阵每行为一个样本，每列为一个特征，对其进行规范化使其每列均值为 0  
方差为 1，得到 。 的协方差矩阵为：  
![第 107 页公式](./images/ml/ml_p107_formula203.png)
