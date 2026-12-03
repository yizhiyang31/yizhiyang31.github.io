---
title: axios 从入门到源码分析
excerpt: 从 axios 的基本使用与常用语法出发，逐步深入到源码目录、实例关系、拦截器、数据转换、响应结构与取消请求机制。
author: yizhiyang
date: 2026-11-25
category:
  - 前端
tag:
  - Axios
  - JavaScript
  - ajax
  - 源码分析
  - 学习笔记
---

# axios 从入门到源码分析

## 1. 第1 章：axios 的理解和使用

### 1.1. axios 是什么?

1. `axios` 是一个基于 `promise` 的 `HTTP` 客户端, 本质上是对浏览器原生 `XMLHttpRequest` 和 `Node.js` `http` 模块的封装, 让我们可以用统一、简洁的方式发送异步请求  
2. 前端最流行的 `ajax` 请求库  
3. `react`/`vue` 官方都推荐使用 `axios` 发 `ajax` 请求  
4. 它是同构的 (`isomorphic`): 同一套 `API` 既能运行在浏览器端, 也能运行在 `Node` 端, 因此可用于服务端渲染 (`SSR`) 场景  
5. 文档: https://github.com/axios/axios  

一个简单的使用示例:

```js
axios.get('/user?ID=12345')
  .then(function (response) {
    // 请求成功, response 是响应对象, 真正的数据在 response.data 中
    console.log(response.data)
  })
  .catch(function (error) {
    // 请求失败
    console.log(error)
  })
```

### 1.2. axios 特点

1. 基于xhr + promise 的异步ajax 请求库  
2. 浏览器端/node 端都可以使用  
3. 支持请求／响应拦截器  
4. 支持请求取消  
5. 请求/响应数据转换  
6. 批量发送多个请求  

### 1.3. axios 常用语法

| 语法 | 说明 |
| --- | --- |
| `axios(config)` | 通用/最本质的发任意类型请求的方式 |
| `axios(url[, config])` | 可以只指定 `url` 发 `get` 请求 |
| `axios.request(config)` | 等同于 `axios(config)` |
| `axios.get(url[, config])` | 发 `get` 请求 |
| `axios.delete(url[, config])` | 发 `delete` 请求 |
| `axios.post(url[, data, config])` | 发 `post` 请求 |
| `axios.put(url[, data, config])` | 发 `put` 请求 |
| `axios.defaults.xxx` | 请求的默认全局配置 |
| `axios.interceptors.request.use()` | 添加请求拦截器 |
| `axios.interceptors.response.use()` | 添加响应拦截器 |
| `axios.create([config])` | 创建一个新的 `axios` (它没有下面的功能) |
| `axios.Cancel()` | 用于创建取消请求的错误对象 |
| `axios.CancelToken()` | 用于创建取消请求的 `token` 对象 |
| `axios.isCancel()` | 是否是一个取消请求的错误 |
| `axios.all(promises)` | 用于批量执行多个异步请求 |
| `axios.spread()` | 用来指定接收所有成功数据的回调函数的方法 |

![第 2 页图片](./images/axios_p2_2.png)

### 1.4. 难点语法的理解和使用

#### 1.4.1. axios.create(config)

1. **作用**: 根据指定配置创建一个新的 `axios` 实例, 也就是说每个新 `axios` 实例都有自己独立、互不干扰的配置  
2. **能力差异**: 新 `axios` 只是没有**取消请求**和**批量发请求**的方法 (`Cancel` / `CancelToken` / `all` / `spread`), 其它所有语法与默认的 `axios` 都是一致的  
3. **为什么要设计这个语法?**  
   - **需求**: 项目中有部分接口需要的配置与另一部分接口需要的配置不太一样, 如何处理?  
   - **解决**: 创建 2 个新 `axios` 实例, 每个都有自己特有的配置, 分别应用到不同要求的接口请求中  

示例:

```js
// 通用请求实例
const request = axios.create({
  baseURL: 'https://api.example.com',
  timeout: 10000
})

// 另一个需要不同配置的实例
const upload = axios.create({
  baseURL: 'https://upload.example.com',
  headers: { 'Content-Type': 'multipart/form-data' }
})

request.get('/users')      // 请求 api.example.com
upload.post('/file', data) // 请求 upload.example.com
```

#### 1.4.2. 拦截器函数 / ajax 请求 / 请求的回调函数的调用顺序

1. **说明**: 调用 `axios()` 并不是立即发送 `ajax` 请求, 而是需要经历一个较长的流程  
2. **流程**: 请求拦截器 2 => 请求拦截器 1 => 发 `ajax` 请求 => 响应拦截器 1 => 响应拦截器 2 => 请求的回调  
3. **注意**: 此流程是通过 `promise` 串连起来的, **请求拦截器传递的是 `config`, 响应拦截器传递的是 `response`**  

> **记忆要点**: 请求拦截器**后添加的先执行** (`unshift`), 响应拦截器**先添加的先执行** (`push`), 类似洋葱模型。

#### 1.4.3. 取消请求

1. 基本流程  
  配置cancelToken 对象  
  缓存用于取消请求的cancel 函数  
  在后面特定时机调用cancel 函数取消请求  
  在错误回调中判断如果error 是cancel, 做相应处理  
2. 实现功能  
  点击按钮, 取消某个正在请求中的请求  
  在请求一个接口前, 取消前面一个未完成的请求  

## 2. 第2 章：axios 源码分析

### 2.1. 源码目录结构

```text
├── /dist/                     # 项目输出目录
├── /lib/                      # 项目源码目录
│ ├── /adapters/               # 定义请求的适配器 xhr、http
│ │ ├── http.js                # 实现http 适配器(包装http 包)
│ │ └── xhr.js                 # 实现xhr 适配器(包装xhr 对象)
│ ├── /cancel/                 # 定义取消功能
│ ├── /core/                   # 一些核心功能
│ │ ├── Axios.js               # axios 的核心主类
│ │ ├── dispatchRequest.js     # 用来调用http 请求适配器方法发送请求的函数
│ │ ├── InterceptorManager.js  # 拦截器的管理器
│ │ └── settle.js              # 根据http 响应状态，改变Promise 的状态
│ ├── /helpers/                # 一些辅助方法
│ ├── axios.js                 # 对外暴露接口
│ ├── defaults.js              # axios 的默认配置
│ └── utils.js                 # 公用工具
├── package.json               # 项目信息
├── index.d.ts                 # 配置TypeScript 的声明文件
└── index.js                   # 入口文件
```

### 2.2. 源码分析

#### 2.2.1. axios 与Axios 的关系 ?

1. 从语法上来说: axios 不是Axios 的实例  
2. 从功能上来说: axios 是Axios 的实例  
3. axios 是Axios.prototype.request 函数bind()返回的函数  
4. axios 作为对象有Axios 原型对象上的所有方法, 有Axios 对象上所有属性  

#### 2.2.2. instance 与axios 的区别?

1. 相同:  
  (1) 都是一个能发任意请求的函数: request(config)  
  (2) 都有发特定请求的各种方法: get()/post()/put()/delete()  
  (3) 都有默认配置和拦截器的属性: defaults/interceptors  
2. 不同:  
  (1) 默认配置很可能不一样  
  (2) instance 没有axios 后面添加的一些方法: create()/CancelToken()/all()  

#### 2.2.3. axios 运行的整体流程?

![第 7 页图片](./images/axios_p7_2.png)

1. 整体流程:  

```text
request(config)  ==>  dispatchRequest(config)  ==>  xhrAdapter(config)
```

2. request(config):  
  将请求拦截器 / dispatchRequest() / 响应拦截器 通过promise 链串连起来,  
  返回promise  
3. dispatchRequest(config):  
  转换请求数据 ===> 调用xhrAdapter()发请求 ===> 请求返回后转换响应数  
  据. 返回promise  
4. xhrAdapter(config):  
  创建XHR 对象, 根据config 进行相应设置, 发送特定请求, 并接收响应数据,  
  返回promise  

#### 2.2.4. axios 的请求/响应拦截器是什么?

![第 8 页图片](./images/axios_p8_2.png)

1. 请求拦截器:  
  在真正发送请求前执行的回调函数  
  可以对请求进行检查或配置进行特定处理  
  成功的回调函数, 传递的默认是config(也必须是)  
  失败的回调函数, 传递的默认是error  
2. 响应拦截器  
  在请求得到响应后执行的回调函数  
  可以对响应数据进行特定处理  
  成功的回调函数, 传递的默认是response  
  失败的回调函数, 传递的默认是error  

#### 2.2.5. axios 的请求/响应数据转换器是什么?

1. 请求转换器: 对请求头和请求体数据进行特定处理的函数  

```javascript
if (utils.isObject(data)) {
   setContentTypeIfUnset(headers, 'application/json;charset=utf-8');
   return JSON.stringify(data);
}
```

2. 响应转换器: 将响应体json 字符串解析为js 对象或数组的函数  

```javascript
response.data = JSON.parse(response.data)
```

#### 2.2.6. response 的整体结构

```javascript
{
        data,
        status,
        statusText,
        headers,
        config,
        request
  }
```

#### 2.2.7. error 的整体结构

```javascript
{
       message,
       response,
       request,
 }
```

#### 2.2.8. 如何取消未完成的请求?

1. 当配置了cancelToken 对象时, 保存cancel 函数  
  (1) 创建一个用于将来中断请求的cancelPromise  
  (2) 并定义了一个用于取消请求的cancel 函数  
  (3) 将cancel 函数传递出来  
2. 调用cancel()取消请求  
  (1) 执行cacel 函数, 传入错误信息message  
  (2) 内部会让cancelPromise 变为成功, 且成功的值为一个Cancel 对象  
  (3) 在cancelPromise 的成功回调中中断请求, 并让发请求的proimse 失败,  
  失败的reason 为Cancel 对象
