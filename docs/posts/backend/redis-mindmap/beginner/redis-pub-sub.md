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
> ![示意图](../images/45639147a29b3da8.png)<br>图片文字（OCR）：丁 了 到 channell 以 及 订 兑 个 颜 匾 的 三 个 害 户 client2 clientS 和 clientl 之 》 司 的 关 系 client2 channell subsefibe ubsefibe client5 ubsefibe clientl

#### 当有新消息通过PUBLISH命令发送给频道channel1时
> <br>
>
> ![示意图](../images/d7a13b2b6f57c5c8.png)<br>图片文字（OCR）：PUBLISH channell message channell message smessage client2 client5 clientl

### 小总结
> 发布/订阅其实是一个轻量的队列，只不过数据不会被持久化，一般用来处理实时性较高的异步消息
>
> ![示意图](../images/06e382518fd944a2.png)<br>图片文字（OCR）：消 息 发 布 者 题 消 息 订 阅 者 消 息 订 阅 者 消 息 订 阅 者

## 常用命令
> <br>
>
> ![示意图](../images/6befa7152a5ba05a.png)<br>图片文字（OCR）：号 2 3 4 5 6 命 及 俪 述 PSUBSCRIBE pattern lpattern 一 ] 订 兑 一 0 多 0 荇 台 的 频 匾 ： PLIBSUB subcommand [acgument [acgument 查 巷 订 兑 与 发 布 系 统 状 态 ： PLIBLISH channel message 0 发 送 到 唱 的 罰 PLINSUBSCRIBE [pattern [pattern 濯订所有焙违禅蕊的罰@ SUBSCRIBE channel [channel 一 ] 订阅名走的一0或多0颜@的佬0： UNSUBSCRIBE [channel lchannel 唱濯订焙违的罰@

### SUBSCRIBE channel [channel ...]

#### 订阅给定的一个或多个频道的信息

#### 推荐先执行订阅后再发布，订阅成功之前发布的消息是收不到的

#### 订阅的客户端每次可以收到一个 3 个参数的消息

- 消息的种类

- 始发频道的名称

- 实际的消息内容

- （无标题主题）　![主题图片](../images/cf09f73ea1eb24c2.png)

### PUBLISH channel message

#### 发布消息到指定的频道

### PSUBSCRIBE pattern [pattern ...]

#### 按照模式批量订阅，订阅一个或多个符合给定模式(支持*号?号之类的)的频道

### PUBSUB subcommand [argument [argument ...]]

#### 查看订阅与发布系统状态

#### PUBSUB CHANNELS

- 由活跃频道组成的列表

- （无标题主题）　![主题图片](../images/4e5f59c33378e6f1.png)

#### PUBSUB NUMSUB  [channel [channel ...]]

- 某个频道有几个订阅者

- （无标题主题）　![主题图片](../images/4284dabb1fdaf8ab.png)

#### PUBSUB NUMPAT

- 只统计使用PSUBSCRIBE命令执行的，返回客户端订阅的唯一模式的数量
  > <br>
  >
  > ![示意图](../images/4f4470c5cf580a86.png)<br>图片文字（OCR）：文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 0 〕 127 ． 0 ． 0 ． 七 6379 PUBSUB NUMPAT （ lnteger) 4 127 ． 0 ． 0 ． 1 ： 63 > 帮 文 件 （ F 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 127 ． 0 ． 0 ． 七 6379 > PSUBSCRIBE Reading messages. （ press 帮 助 （ H 〕 0 qul ） 1 ） 2 ） 3 ） 1 ） 3 ） 1 ） 2 ） 3 ） 1 ） 2 ） 3 ） 0 " psubscribe" （ lnteger) 1 " psubscribe" lnteger) 2 subscribe" （ lnt e r) 3 "psubs ibe" （ lnteger) 4

### UNSUBSCRIBE [channel [channel ...]]

#### 取消订阅

### PUNSUBSCRIBE [pattern [pattern ...]]

#### 退订所有给定模式的频道

## 案例演示

### 当堂演示

#### 开启3个客户端，演示客户端A、B订阅消息，客户端C发布消息
> ![示意图](../images/b25eefefe4e4da7c.png)<br>图片文字（OCR）：clientA 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 0 〕 127 ． 0 ． 0 ． 七 6379 > SUBSCRIBE c1 帮 助 （ H 〕 clientB 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 0 〕 帮 助 （ H 〕 127 ． 0 ． 0 ． 七 6379 > SUBSCRIBE c1 Reading messages. r 一 C tO qult) press clientC 文 件 （ F 〕 编 辑 罔 杏 127 ． 0 ． 0 ． 七 6379 > PUBLISH CI hello cl_message lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > 1 ） 2 ） 3 （ press Ctrl- C tO qult) " subscribe" lnte e r 1 " message" " CI" "hello cl_message" 1 ） 2 ） 3 〕 1 ） 2 ） 3 〕 0 " subscribe" " CI" （ lnteger) 1 " message" " CI" "hello cl_message"

#### 演示批量订阅和发布
> ![示意图](../images/a70f082abfcc9e95.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > e r 127 ． 0 ． 0 ． 七 6379 > e r 127 ． 0 ． 0 ． 七 6379 > PUBSUB NUMPAT lnte lnte 1 ） "CI" 27 ． 0 ． 0 ． 七 6379 > e r 127 ． 0 ． 0 ． 七 6379 > e r 127 ． 0 ． 0 ． 七 6379 > e r 127 ． 0 ． 0 ． 七 6379 > lnte lnte lnte 0 3 1 1 1 PUBSUB CHANNELS C222 a C PUBLISH a1 alchannel PUBLISH a1232323 a1C anne 232323![示意图](../images/4168945b57d93251.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 PSUBSCRIBE Reading messages. （ press 2 Ctr 一 C tO qult) 1 ） 2 ） 3 ） 1 ） 2 ） 3 ） 1 ） 3 1 ） 2 ） 3 ） 4 1 ） 2 ） 3 ） 4 1 ） 2 ） 3 ） 4 〕 " psubscribe" （ lnteger) 1 " psubscribe" （ lnteger) 2 " psubscribe" lnte e r 3 " pmessage" " C222 " " abcd" " pmessage" " a1" " alchannel" " pmessage" " a1232323 " " a1channe1232323"

#### 取消订阅
> ![示意图](../images/8306fb60d3334084.png)<br>图片文字（OCR）：27 ． 0 ． 0 ． 七 6379 > SUBSCRIBE c1 Rea （ press Ctr 一 C tO qult) 1ng messages. " subscribe" 1 ） 2 ） " CI" 3 ） （ lnteger) 1 1 ） "message" 2 ） "CI" 3 ） "hello cl_message" AC( 886 ． 74S ） 127 ． 0 ． 0 ． 1 ： 6379 > redis- cli 一 a ERR unknown command 127 ． 0 ． 0 ． 七 6379 > Unsubscribe 1 ） "unsubscribe" 2 ） "CI" 3 ） （ lnteger) 0 0 127 ． 0 ． 0 ． 七 6379 > 111111 ' redis- CIi CI with args beginning with: ' 11111r

### 小总结

#### Redis可以实现消息中间件MQ的功能，通过发布订阅实现消息的引导和分流。<br>仅代表我个人，不推荐使用该功能，专业的事情交给专业的中间件处理，redis就做好分布式缓存功能

#### Pub/Sub缺点

- 发布的消息在Redis系统中不能持久化，因此，必须先执行订阅，再等待消息发布。如果先发布了消息，那么该消息由于没有订阅者，消息将被直接丢弃

- 消息只管发送对于发布者而言消息是即发即失的，不管接收，也没有ACK机制，无法保证消息的消费成功。

- 以上的缺点导致Redis的Pub/Sub模式就像个小玩具，在生产环境中几乎无用武之地，为此<br>Redis5.0版本新增了Stream数据结构，不但支持多播，还支持数据持久化，相比Pub/Sub更加的强大

