---
title: 第 4 章 线性回归
excerpt: 线性回归模型、损失函数、梯度下降与正则化。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - 机器学习
  - sklearn
  - 学习笔记
---

# 第 4 章 线性回归

线性回归模型、损失函数、梯度下降与正则化。

<!-- more -->

<!-- PDF 第 48 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 4 章 线性回归**  

## 4.1 线性回归简介

<!-- PDF 第 49 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 4.1.1 什么是线性回归

线性回归（Linear Regression）是一种用于建模两个或多个变量之间线性关系的统计方  
法。它通过拟合一条直线（或超平面）来描述自变量（输入特征）与因变量（输出目标）之  
间的关联，并可用于预测或分析变量间的影响关系。  
![第 49 页公式](./images/ml/ml_p49_formula65.png)

1）一元线性回归  
![第 49 页公式](./images/ml/ml_p49_formula66.png)

![第 49 页配图](./images/ml/ml_p49_img36.jpg)

2）多元线性回归  
![第 49 页公式](./images/ml/ml_p49_formula67.png)

<!-- PDF 第 50 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 50 页配图](./images/ml/ml_p50_img37.jpg)

### 4.1.2 线性回归应用场景

 GDP 预测：用历史数据（如投资、消费、出口）建立回归模型，预测 GDP 增长趋  
势。  
 广告效果评估：量化不同渠道广告投入对销售额的影响，优化预算分配。  
 药物剂量研究：分析药物剂量与患者生理指标（如血压、血糖）之间的关系。  
 产品质量控制：通过生产参数（温度、压力、原料配比）预测产品性能（如强度、  
耐久）。  
 政策效果评估：分析最低工资政策对就业率的影响，或环保法规对污染排放的抑  
制作用。  
 气候变化建模：用工业排放量、森林覆盖率等变量预测全球气温变化趋势。  

### 4.1.3 API 使用

例如，某中学教师想研究学生每周学习时间（小时）与数学考试成绩（0-100 分）之间  
的关系，并预测学生成绩。  
```python
from sklearn.linear_model import LinearRegression
# 自变量，每周学习时长
X = [[5], [8], [10], [12], [15], [3], [7], [9], [14], [6]]
# 因变量，数学考试成绩
y = [55, 65, 70, 75, 85, 50, 60, 72, 80, 58]
# 实例化线性回归模型
model = LinearRegression()
```

<!-- PDF 第 51 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# 模型训练
model.fit(X, y)
# 系数，每周每学习 1 小时，成绩会增加多少分
print(model.coef_)
# 截距
print(model.intercept_)
# 预测,每周学习 11 小时，成绩可能是多少分
print(model.predict([[11]]))
```

![第 51 页配图](./images/ml/ml_p51_img38.jpg)

## 4.2 线性回归求解

### 4.2.1 损失函数

模型的预测值与真实值之间存在误差。  
<!-- PDF 第 52 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 52 页配图](./images/ml/ml_p52_img39.jpg)

损失函数用于衡量模型预测值与真实值之间的误差，并通过最小化损失函数来优化模型  
参数。当损失函数最小时，得到的自变量系数就是最优解。  
1）均方误差（MSE）  
![第 52 页公式](./images/ml/ml_p52_formula68.png)

- ：第 i 个样本的真实值。  
- ：第 i 个样本的预测值。  
![第 52 页公式](./images/ml/ml_p52_formula69.png)

小化来进行模型求解的方法称为“最小二乘法”。在线性回归中，最小二乘法就是试图找到  
一条直线（或超平面），使所有样本到直线（或超平面）上的欧氏距离之和最小。  
（1）均方误差的特点  
- 均方误差对大误差比较敏感，因为平方项会放大较大的误差（如误差 2→  
4，误差 10→100）。  
- 均方误差是凸函数，存在全局的唯一最小值，平方项又使损失函数处处可  
导，便于求解最优参数。  
![第 52 页公式](./images/ml/ml_p52_formula70.png)

<!-- PDF 第 53 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  

- 若误差服从正态分布，则均方误差对应极大似然估计，是最优的损失函数。  
（2）误差服从正态分布时，均方误差与极大似然估计的关系  
![第 53 页公式](./images/ml/ml_p53_formula71.png)

![第 53 页公式](./images/ml/ml_p53_formula72.png)

![第 53 页公式](./images/ml/ml_p53_formula73.png)

![第 53 页公式](./images/ml/ml_p53_formula74.png)

为使似然函数最大，需求解 的最小值，发现  
![第 53 页公式](./images/ml/ml_p53_formula75.png)

2）平均绝对误差（MAE）  
![第 53 页公式](./images/ml/ml_p53_formula76.png)

值（如金融风险预测）的场景。  

### 4.2.2 一元线性回归解析解

对于一元线性回归，有  
![第 53 页公式](./images/ml/ml_p53_formula77.png)

<!-- PDF 第 54 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 54 页公式](./images/ml/ml_p54_formula78.png)

![第 54 页公式](./images/ml/ml_p54_formula79.png)

![第 54 页公式](./images/ml/ml_p54_formula80.png)

![第 54 页公式](./images/ml/ml_p54_formula81.png)

![第 54 页公式](./images/ml/ml_p54_formula82.png)

![第 54 页公式](./images/ml/ml_p54_formula83.png)

<!-- PDF 第 55 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 55 页公式](./images/ml/ml_p55_formula84.png)

![第 55 页公式](./images/ml/ml_p55_formula85.png)

```
# 自变量，每周学习时长
X = [[5], [8], [10], [12], [15], [3], [7], [9], [14], [6]]
# 因变量，数学考试成绩
y = [55, 65, 70, 75, 85, 50, 60, 72, 80, 58]
```

![第 55 页公式](./images/ml/ml_p55_formula86.png)

1）正规方程法介绍  
正规方程法（Normal Equation）是一种用于求解线性回归的解析解的方法。它基于最小  
二乘法，通过求解矩阵方程来直接获得参数值。  
将损失函数转换为矩阵形式：  
<!-- PDF 第 56 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 56 页公式](./images/ml/ml_p56_formula87.png)

![第 56 页公式](./images/ml/ml_p56_formula88.png)

![第 56 页公式](./images/ml/ml_p56_formula89.png)

著增加，此时梯度下降法更为适用。  
2）API 使用  
<!-- PDF 第 57 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
# fit_intercept: 是否计算偏置
model = sklearn.linear_model.LinearRegression(fit_intercept=True)
model.fit([[0, 3], [1, 2], [2, 1]], [0, 1, 2])
# coef_: 系数
print(model.coef_)
# intercept_: 偏置
print(model.intercept_)
```

### 4.2.4 梯度下降法

1）更新公式  
梯度下降法（Gradient Descent）是一种用于最小化目标函数的迭代优化算法。核心是沿  
着目标函数（如损失函数）的负梯度方向逐步调整参数，从而逼近函数的最小值。梯度方向  
指示了函数增长最快的方向，因此负梯度方向是函数下降最快的方向。  
假设目标函数为 ，其中 是模型参数。梯度下降的更新公式为：  
![第 57 页公式](./images/ml/ml_p57_formula90.png)

：目标函数在 处的梯度（偏导数组成的向量）  
![第 57 页公式](./images/ml/ml_p57_formula91.png)

以前述学生每周学习时间（小时）与数学考试成绩（0-100 分）之间的关系为例。  
![第 57 页公式](./images/ml/ml_p57_formula92.png)

![第 57 页公式](./images/ml/ml_p57_formula93.png)

<!-- PDF 第 58 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 58 页公式](./images/ml/ml_p58_formula94.png)

-  
， ， ，  
![第 58 页公式](./images/ml/ml_p58_formula95.png)

![第 58 页配图](./images/ml/ml_p58_img40.jpg)

示例代码：  
```python
import numpy as np
def J(beta):
    """目标函数"""
    return np.sum((X @ beta - y) ** 2, axis=0).reshape(-1, 1) / n
def gradient(beta):
    """梯度"""
    return X.T @ (X @ beta - y) / n * 2
X = np.array([[5], [8], [10], [12], [15], [3], [7], [9], [14], [6]]) # 自变量，每周学习时长
y = np.array([[55], [65], [70], [75], [85], [50], [60], [72], [80], [58]]) #因变量，数学考试成绩
beta = np.array([[1], [1]]) # 初始化参数
n = X.shape[0] # 样本数
```

<!-- PDF 第 59 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
X = np.hstack([np.ones((n, 1)), X]) # X 添加一列 1，与偏置项相乘
alpha = 1e-2 # 学习率
epoch = 0 # 迭代次数
while (j := J(beta)) > 1e-10 and (epoch := epoch + 1) <= 10000:
    grad = gradient(beta) # 求解梯度
    if epoch % 1000 == 0:
        print(f"beta={beta.reshape(-1)}\tJ={j.reshape(-1)}")
    beta = beta - alpha * grad # 更新参数
```

3）学习率的选择  
 学习率过大：可能导致跳过最优解，甚至发散。  
 学习率过小：收敛速度慢，易陷入局部极小。  
 自适应学习率：高级优化器（如 Adam、Adagrad）动态调整学习率以提升性能。  
4）梯度下降法常见问题  
（1）特征缩放  
通常需要提前对特征进行缩放（如标准化或归一化），以加快收敛速度。  
（2）局部极小值、鞍点问题  
可能陷入局部极小值（非全局最优解），或遇到鞍点（梯度为零但非极值点）。  
解决方案：使用动量（Momentum）、自适应优化器（如 Adam）或二阶方法（如牛顿  
法）。  
5）API 使用  
```python
model = sklearn.linear_model.SGDRegressor(
    loss="squared_error", # 损失函数，默认为均方误差
    fit_intercept=True, # 是否计算偏置
    learning_rate="constant", # 学习率策略
    eta0=0.1, # 初始学习率
    max_iter=1000, # 最大迭代次数
    tol=1e-8, # 损失值变化量小于 tol 时停止迭代
)
model.fit([[0, 3], [1, 2], [2, 1]], [0, 1, 2])
# coef_: 系数
print(model.coef_)
# intercept_: 偏置
print(model.intercept_)
```

## 4.3 案例：广告投放效果预测

### 4.3.1 数据集说明

<!-- PDF 第 60 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

Advertising 数据集：https://www.kaggle.com/datasets/tawfikelmetwally/advertising-dataset。  
- ID：序号  
- TV：电视广告投放金额，单位千元  
- Radio：广播广告投放金额，单位千元  
- Newspaper：报纸广告投放金额，单位千元  
- Sales：销售额，单位百万元  

### 4.3.2 使用线性回归预测广告投放效果

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler # 标准化
from sklearn.model_selection import train_test_split # 划分数据集
from sklearn.linear_model import LinearRegression, SGDRegressor # 线性回
归-正规方程，线性回归-随机梯度下降
from sklearn.metrics import mean_squared_error # 均方误差
# 加载数据集
advertising = pd.read_csv("data/advertising.csv")
advertising.drop(advertising.columns[0], axis=1, inplace=True)
advertising.dropna(inplace=True)
advertising.info()
print(advertising.head())
# 划分训练集与测试集
X = advertising.drop("Sales", axis=1)
y = advertising["Sales"]
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.3,
random_state=0)
# 标准化
preprocessor = StandardScaler()
x_train = preprocessor.fit_transform(x_train) # 计算训练集的均值和标准差，并标准化训练集
x_test = preprocessor.transform(x_test) # 使用训练集的均值和标准差对测试集标准化
# 使用正规方程法拟合线性回归模型
normal_equation = LinearRegression()
normal_equation.fit(x_train, y_train)
print("正规方程法解得模型系数:", normal_equation.coef_)
print("正规方程法解得模型偏置:", normal_equation.intercept_)
```

<!-- PDF 第 61 页 -->

> 尚硅谷大模型技术之机器学习  
> ———————————————————————————  
> ——  

```python
# 使用随机梯度下降法拟合线性回归模型
gradient_descent = SGDRegressor()
gradient_descent.fit(x_train, y_train)
print("随机梯度下降法解得模型系数:", gradient_descent.coef_)
print("随机梯度下降法解得模型偏置:", gradient_descent.intercept_)
# 使用均方误差评估模型
print("正规方程法均方误差:", mean_squared_error(y_test,
normal_equation.predict(x_test)))
print("随机梯度下降法均方误差:", mean_squared_error(y_test,
gradient_descent.predict(x_test)))
```
