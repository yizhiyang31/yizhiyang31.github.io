---
title: 第 1 章 GOLANG 开山篇
excerpt: 完整转换自《尚硅谷 Go 语言核心编程》第 1 章，保留原文章节、文字、代码与配图。
author: yizhiyang
date: 2026-12-01
category:
  - 后端
tag:
  - Go
  - 学习笔记
---

## 1.1 Golang 的学习方向

- Go 语言通常简称 Golang，是 Google 开发并开源的一门静态类型、编译型编程语言。它语法简洁、原生支持并发，兼具开发效率与运行性能，常用于构建服务端、分布式系统和云原生应用。
- 官网：[The Go Programming Language](https://go.dev/)；国内镜像：[golang.google.cn](https://golang.google.cn/)。

![图 1](./images/ch01-001.jpg)

## 1.2 Golang 的应用领域

### 1.2.1 区块链的应用开发

区块链技术，<sup>[1]</sup> 简称 BT（Blockchain technology），也被称之为分布式账本技术，是一种互联网数据库技术，其特点是去中心化、公开透明，让每个人均可参与数据库记录。

### 1.2.2 后台的服务应用

美团后台流量支撑程序
- 支撑主站后台流量（排序，推荐，搜索等），提供负载均衡，cache，容错，按条件分流，统计运行指标（qps，latency）等功能。→Golang

仙侠道
- 产品网址：仙侠道官网 - 心动游戏  
- 应用范围：游戏服务端（通讯、逻辑、数据存储）

### 1.2.3 云计算/云服务后台应用

盛大云 CDN（内容分发网络）  
- 网址：盛大云计算  
- 应用范围：CDN 的调度系统、分发系统、监控系统、短域名服务，CDN 内部开放平台、运营报表系统以及其他一些小工具等

京东消息推送云服务/京东分布式文件系统  
- 网址：京东云  
- 应用范围：后台所有服务全部用 go 实现，golang 的计算能力强。

## 1.3 学习方法的介绍

我对学习 Go 编程方法的理解，希望我们能够达成共识：

1) 高效而愉快的学习  
2) 先建立一个整体框架，然后细节  
3) 在实际工作中，要培养用到什么，能够快速学习什么能力  
4) 先 know how，再 know why【工科】  
5) 软件编程是一门“做中学”的学科，不是会了再做，而是做了才会。  
6) 适当的囫囵吞枣  
7) 学习软件编程是在琢磨别人怎么做，而不是我认为应该怎么做过程

```go
for i := 0; i < 10; i++ {
    fmt.Println("hello,world")
}
```

## 1.4 讲课的方式的说明

1) 努力做到通俗易懂  
2) 注重Go 语言体系，同时也兼顾技术细节  
3) 在实际工作中，如何快速的掌握一个技术的分享，同时也是我们授课的思路(怎么讲解或者学习一个技术)。(很多学员反馈非常受用)

![图 6](./images/ch01-006.png)

## 1.5 相关框架与官方地址

本章正文没有直接使用第三方框架：1.3 的示例只调用了 Go 标准库 `fmt`（[官方文档](https://pkg.go.dev/fmt)）。下面按前文提到的应用领域，补充一些常用的 Go 框架和生态项目，方便对照学习。

| 对应场景 | 框架 / 项目 | 官方地址 | 简要说明 |
| --- | --- | --- | --- |
| 区块链 | go-ethereum（Geth） | [geth.ethereum.org](https://geth.ethereum.org/) | 以太坊协议的官方 Go 实现 |
| 区块链 | Hyperledger Fabric | [官方文档](https://hyperledger-fabric.readthedocs.io/) | 企业级许可区块链平台，链码可用 Go 编写 |
| 后台服务 / Web API | Gin | [gin-gonic.com](https://gin-gonic.com/) | 高性能 Go Web 框架 |
| 后台服务 / Web API | Echo | [echo.labstack.com](https://echo.labstack.com/) | 轻量、高性能的 Go Web 框架 |
| 后台服务 / Web API | GoFrame | [goframe.org](https://goframe.org/) | 工程完备、开箱即用的 Go 企业级开发框架，支持 Web 与微服务开发 |
| 微服务 / 分布式 | Kratos | [go-kratos.dev](https://go-kratos.dev/) | Go 微服务框架，同时支持 HTTP 与 gRPC |
| 微服务 / 分布式 | go-zero | [go-zero.dev](https://go-zero.dev/) | 带代码生成和内置容错能力的 Go 微服务框架 |
| 服务间通信 | gRPC-Go | [官方文档](https://grpc.io/docs/languages/go/) | gRPC 的 Go 语言实现与文档 |
| 数据存储 | GORM | [gorm.io](https://gorm.io/) | Go 生态常用的 ORM 库 |
| 消息推送 / 队列 | NSQ | [nsq.io](https://nsq.io/) | 实时分布式消息平台 |
| 云计算 / 云原生 | Kubernetes | [kubernetes.io](https://kubernetes.io/) | 生产级容器编排系统，使用 Go 开发 |
