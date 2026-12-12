---
title: 第 5 章 逻辑回归
excerpt: 逻辑回归原理、Sigmoid 函数、损失优化与分类实践。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 机器学习
  - sklearn
  - 学习笔记
---

# 第 5 章 逻辑回归

逻辑回归原理、Sigmoid 函数、损失优化与分类实践。

<!-- more -->

<!-- PDF 第 61 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 5 章 逻辑回归**  

## 5.1 逻辑回归简介

### 5.1.1 什么是逻辑回归

逻辑回归（Logistic Regression）是一种用于解决分类问题的统计方法，尤其适用于二分  
类问题。尽管名称中有“回归”，但它主要用于分类任务。  
逻辑回归通过将线性回归的输出映射到[0,1]区间，来表示某个类别的概率。  
![第 61 页公式](./images/ml/ml_p61_formula96.png)

常用的映射函数是 sigmoid 函数： ，其导数 。  
![第 61 页配图](./images/ml/ml_p61_img41.jpg)

逻辑回归结果可表示为：  
![第 61 页公式](./images/ml/ml_p61_formula97.png)

类，反之输出为 0 类。  
<!-- PDF 第 62 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

线性回归输出结果 逻辑回归结果 预测结果  
与阈值 比较  
![第 62 页公式](./images/ml/ml_p62_formula98.png)

 信用评分：预测客户是否会违约（违约/不违约）。  
 欺诈检测：预测某笔交易是否是欺诈行为。  
 垃圾邮件检测：预测一封邮件是否是垃圾邮件（垃圾邮件/非垃圾邮件）。  
 广告点击预测：预测用户是否会点击某个广告（点击/不点击）。  
 图像分类：将图像分类为不同的类别（如猫、狗、鸟等）。  
 情感分析：将文本分类为正面、负面或中性情感。  
 产品质量分类：预测产品是否合格。  
 医学诊断：预测患者是否患有某种疾病（患病/未患病）。  
 蛋白质功能预测：基于蛋白质序列和结构特征预测其功能类别。  

### 5.1.3 逻辑回归损失函数

逻辑回归的损失函数通常使用对数损失（Log Loss），也称为二元交叉熵损失（Binary  
Cross-Entropy Loss），用于衡量模型输出的概率分布与真实标签之间的差距。逻辑回归的损  
失函数来源于最大似然估计（MLE）。  
![第 62 页公式](./images/ml/ml_p62_formula99.png)

![第 62 页公式](./images/ml/ml_p62_formula100.png)

整整整合合合  
<!-- PDF 第 63 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 63 页公式](./images/ml/ml_p63_formula101.png)

对于 个样本：  
![第 63 页公式](./images/ml/ml_p63_formula102.png)

对于 个样本：  
取对数似然：  
![第 63 页公式](./images/ml/ml_p63_formula103.png)

![第 63 页公式](./images/ml/ml_p63_formula104.png)

### 5.1.4 损失函数的梯度（了解）

![第 63 页公式](./images/ml/ml_p63_formula105.png)

![第 63 页公式](./images/ml/ml_p63_formula106.png)

![第 63 页公式](./images/ml/ml_p63_formula107.png)

<!-- PDF 第 64 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 64 页公式](./images/ml/ml_p64_formula108.png)

1）LogisticRegression 参数说明  
scikit-learn 中的 LogisticRegression 类用于实现逻辑回归。它支持二分类和多分类任务，  
并提供了多种优化算法和正则化选项。  
```
# solver: 优化算法
# lbfgs: 拟牛顿法（默认），仅支持 L2 正则化
# newton-cg: 牛顿法，仅支持 L2 正则化
# liblinear: 坐标下降法，适用于小数据集，支持 L1 和 L2 正则化
# sag: 随机平均梯度下降，适用于大规模数据集，仅支持 L2 正则化
# saga: 改进的随机梯度下降，适用于大规模数据，支持 L1、L2 和 ElasticNet 正则化
# penalty: 正则化类型，可选 l1、l2 和 elasticnet
# C: 正则化强度，C 越小，正则化强度越大
# class_weight: 类别权重，balanced 表示自动平衡类别权重，让模型在训练时更关注
少数类，从而减少类别不平衡带来的偏差
model = sklearn.linear_model.LogisticRegression(solver="lbfgs",
penalty="l2", C=1, class_weight="balanced")
```

2）案例：心脏病预测  
Heart Disease 数据集 https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset。  
- 年龄：连续值  
- 性别：0-女，1-男  
- 胸痛类型：0-典型心绞痛，1-非典型心绞痛，2-非心绞痛，3-无症状  
- 静息血压：连续值，单位 mmHg  
- 胆固醇：连续值，单位 mg/dl  
- 空腹血糖：1-大于 120mg/dl，0-小于等于 120mg/dl  
- 静息心电图结果：0-正常，1-ST-T 异常，2-可能左心室肥大  
- 最大心率：连续值  
- 运动性心绞痛：1-有，0-无  
- 运动后的 ST 下降：连续值  
- 峰值 ST 段的斜率：0-向上，1-水平，2-向下  
- 主血管数量：0 到 3  
<!-- PDF 第 65 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

- 地中海贫血：一种先天性贫血，0-正常，1-固定缺陷，2-可逆缺陷  
- 是否患有心脏病：标签，0-否，1-是  
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
# 加载数据集
heart_disease = pd.read_csv("data/heart_disease.csv")
heart_disease.dropna()
# 划分为训练集与测试集
X = heart_disease.drop("是否患有心脏病", axis=1) # 特征
y = heart_disease["是否患有心脏病"] # 标签
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
random_state=100)
# 特征工程
# 数值型特征
numerical_features = ["年龄", "静息血压", "胆固醇", "最大心率", "运动后的 ST
下降", "主血管数量"]
# 类别型特征
categorical_features = ["胸痛类型", "静息心电图结果", "峰值 ST 段的斜率", "地中海贫血"]
# 二元特征
binary_features = ["性别", "空腹血糖", "运动性心绞痛"]
# 创建列转换器
preprocessor = ColumnTransformer(
    transformers=[
        # 对数值型特征进行标准化
        ("num", StandardScaler(), numerical_features),
        # 对类别型特征进行独热编码，使用 drop="first"避免多重共线性
        ("cat", OneHotEncoder(drop="first"), categorical_features),
        # 二元特征不进行处理
        ("binary", "passthrough", binary_features),
    ]
)
# 执行特征转换
x_train = preprocessor.fit_transform(x_train) # 计算训练集的统计信息并进行转换
```

<!-- PDF 第 66 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```
x_test = preprocessor.transform(x_test) # 使用训练集计算的信息对测试集进行转换
# 模型训练
model = LogisticRegression()
model.fit(x_train, y_train)
# 模型评估，计算准确率
model.score(x_test, y_test)
```

## 5.2 多分类任务

逻辑回归通常用于二分类问题，但可以通过一对多（One-vs-Rest，OvR）以及 Softmax  
回归（Multinomial Logistic Regression，多项逻辑回归）来扩展到多分类任务。  

### 5.2.1 一对多（OVR）

1）实现方式  
若有 C 个类别，则训练 C 个二分类逻辑回归分类器。  
每个分类器将一个类别作为正例、所有其他类别作为反例。  
预测时，计算 C 个分类器的输出概率，选取概率最高的类别。  
对于类别 ：  
![第 66 页公式](./images/ml/ml_p66_formula109.png)

优点：简单易于实现，适用于类别数量较少的情况。  
缺点：每个类别训练 1 个分类器，当类别数量较多时，训练时间较长。  
3）API  
```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(multi_class="ovr")
# 或
from sklearn.multiclass import OneVsRestClassifier
model = OneVsRestClassifier(LogisticRegression())
```

<!-- PDF 第 67 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 5.2.2 Softmax 回归（多项逻辑回归）

1）实现方式  
直接扩展逻辑回归到多分类问题，使用 Softmax 函数将模型输出转化为概率分布。  
只需训练 1 个逻辑回归模型。  
预测时用 1 个模型计算所有类别的概率，选择最大值。  
若有 C 个类别，模型将输出 C 个分数。  
对于类别 ， 。  
![第 67 页公式](./images/ml/ml_p67_formula110.png)

损失函数  
![第 67 页公式](./images/ml/ml_p67_formula111.png)

优点：只训练 1 个模型，计算高效，分类一致性更好。  
缺点：计算 Softmax 需要对所有类别求指数，计算量较高。  
3）API  
```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(multi_class="multinomial")
# 对于多分类问题，LogisticRegression 会自动使用 multinomial，因此 multi_class参数可省略
model = LogisticRegression()
```

## 5.3 案例：手写数字识别

### 5.3.1 数据集说明

Digit Recognizer 数据集：https://www.kaggle.com/competitions/digit-recognizer。  
文件 train.csv 中包含手绘数字（从 0 到 9）的灰度图像，每张图像为 28×28 像素，共  
784 像素。每个像素有一个 0 到 255 的值表示该像素的亮度。  
文件第 1 列为标签，之后 784 列分别为 784 个像素的亮度值。  
![第 67 页公式](./images/ml/ml_p67_formula112.png)

<!-- PDF 第 68 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 68 页配图](./images/ml/ml_p68_img42.jpg)

### 5.3.2 逻辑回归实现手写数字识别

```python
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
# 加载数据集
digit = pd.read_csv("data/train.csv")
plt.imshow(digit.iloc[10, 1:].values.reshape(28, 28), cmap="gray")
plt.show()
```

![第 68 页配图](./images/ml/ml_p68_img43.jpg)

```
# 划分训练集和测试集
X = digit.drop("label", axis=1) # 特征
y = digit["label"] # 标签
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
random_state=100)
# 归一化
preprocessor = MinMaxScaler()
x_train = preprocessor.fit_transform(x_train)
x_test = preprocessor.transform(x_test)
# 模型训练
model = LogisticRegression(max_iter=500)
```

<!-- PDF 第 69 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  

```python
model.fit(x_train, y_train)
# 模型评估
model.score(x_test, y_test)
# 预测
plt.imshow(digit.iloc[123, 1:].values.reshape(28, 28), cmap="gray")
plt.show()
print(model.predict(digit.iloc[123, 1:].values.reshape(1, -1)))
```
