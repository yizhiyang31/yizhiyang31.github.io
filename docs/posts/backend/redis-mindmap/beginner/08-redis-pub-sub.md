# Redis发布订阅

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis发布订阅

> [返回总目录](../README.md) · [返回分支](README.md)


## 学习定位

### 了解即可

## 是什么

### 定义

#### 是一种消息通信模式：发送者(PUBLISH)发送消息，订阅者(SUBSCRIBE)接收消息，可以实现进程间的消息传递

### 官网

#### https://redis.io/docs/manual/pubsub/

### 一句话

#### Redis可以实现消息中间件MQ的功能，通过发布订阅实现消息的引导和分流。<br>仅代表我个人，不推荐使用该功能，专业的事情交给专业的中间件处理，redis就做好分布式缓存功能

## 能干嘛

### Redis客户端可以订阅任意数量的频道，<br>类似我们微信关注多个公众号
![示意图](./images/ch08-001.png)

#### 当有新消息通过PUBLISH命令发送给频道channel1时
<br>

![示意图](./images/ch08-002.png)

### 小总结
发布/订阅其实是一个轻量的队列，只不过数据不会被持久化，一般用来处理实时性较高的异步消息

![示意图](./images/ch08-003.png)

## 常用命令
<br>

![示意图](./images/ch08-004.png)

### SUBSCRIBE channel [channel ...]

#### 订阅给定的一个或多个频道的信息

#### 推荐先执行订阅后再发布，订阅成功之前发布的消息是收不到的

#### 订阅的客户端每次可以收到一个 3 个参数的消息

- 消息的种类

- 始发频道的名称

- 实际的消息内容

- （无标题主题）　![主题图片](./images/ch08-005.png)

### PUBLISH channel message

#### 发布消息到指定的频道

### PSUBSCRIBE pattern [pattern ...]

#### 按照模式批量订阅，订阅一个或多个符合给定模式(支持*号?号之类的)的频道

### PUBSUB subcommand [argument [argument ...]]

#### 查看订阅与发布系统状态

#### PUBSUB CHANNELS

- 由活跃频道组成的列表

- （无标题主题）　![主题图片](./images/ch08-006.png)

#### PUBSUB NUMSUB  [channel [channel ...]]

- 某个频道有几个订阅者

- （无标题主题）　![主题图片](./images/ch08-007.png)

#### PUBSUB NUMPAT

- 只统计使用PSUBSCRIBE命令执行的，返回客户端订阅的唯一模式的数量
  <br>
  
  ![示意图](./images/ch08-008.png)

### UNSUBSCRIBE [channel [channel ...]]

#### 取消订阅

### PUNSUBSCRIBE [pattern [pattern ...]]

#### 退订所有给定模式的频道

## 案例演示

### 当堂演示

#### 开启3个客户端，演示客户端A、B订阅消息，客户端C发布消息
![示意图](./images/ch08-009.png)

#### 演示批量订阅和发布
![示意图](./images/ch08-010.png)
![示意图](./images/ch08-011.png)

#### 取消订阅
![示意图](./images/ch08-012.png)

### 小总结

#### Redis可以实现消息中间件MQ的功能，通过发布订阅实现消息的引导和分流。<br>仅代表我个人，不推荐使用该功能，专业的事情交给专业的中间件处理，redis就做好分布式缓存功能

#### Pub/Sub缺点

- 发布的消息在Redis系统中不能持久化，因此，必须先执行订阅，再等待消息发布。如果先发布了消息，那么该消息由于没有订阅者，消息将被直接丢弃

- 消息只管发送对于发布者而言消息是即发即失的，不管接收，也没有ACK机制，无法保证消息的消费成功。

- 以上的缺点导致Redis的Pub/Sub模式就像个小玩具，在生产环境中几乎无用武之地，为此<br>Redis5.0版本新增了Stream数据结构，不但支持多播，还支持数据持久化，相比Pub/Sub更加的强大

