# Redis管道

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis管道

> [返回总目录](../README.md) · [返回分支](README.md)


## 面试题

### 如何优化频繁命令往返造成的性能瓶颈？

### 问题由来
> | Redis是一种基于客户端-服务端模型以及请求/响应协议的TCP服务。一个请求会遵循以下步骤：1 客户端向服务端发送命令分四步(发送命令→命令排队→命令执行→返回结果)，并监听Socket返回，通常以阻塞模式等待服务端响应。2 服务端处理命令，并将结果返回给客户端。**上述两步称为：Round Trip Time(简称RTT,数据包往返于两端的时间)，问题笔记最下方** |
> | --- |
>
> ![示意图](../images/800216ecbea35641.png)<br>图片文字（OCR）：Redis 客 户 端 与 服 务 端 的 交 互 模 型 Client cmd cmd cmd Red is Server exec exec exec
>
> | 如果同时需要执行大量的命令，那么就要等待上一条命令应答后再执行，这中间不仅仅多了RTT（Round Time Trip），而且还频繁调用系统IO，发送网络请求，同时需要redis调用多次read()和write()系统方法，系统方法会将数据从用户态转移到内核态，这样就会对进程上下文有比较大的影响了，性能不太好，o(╥﹏╥)o |
> | --- |

## 是什么

### 解决思路
> | 管道(pipeline)可以一次性发送多条命令给服务端，服务端依次处理完完毕后，通过一条响应一次性将结果返回，通过减少客户端与redis的通信次数来实现降低往返延时时间。pipeline实现的原理是队列，先进先出特性就保证数据的顺序性。 |
> | --- |
>
> ![示意图](../images/fb96dd6f5a14b6fa.png)<br>图片文字（OCR）：Redis pipeline 的 交 互 模 型 Client c 忉 cmd cmd Client Buffer 1 1 Redis Server 刁 “ ， ， send 硭 / t, resu/t,

#### 引出管道这个概念

### 官网

#### https://redis.io/docs/manual/pipelining/

### 定义

#### Pipeline是为了解决RTT往返回时，仅仅是将命令打包一次性发送，<br>对整个Redis的执行不造成其它任何影响

### 一句话

#### 批处理命令变种优化措施，类似Redis的原生批命令(mget和mset)

## 案例演示

### 当堂演示
> ![示意图](../images/23331297e5d85935.png)<br>图片文字（OCR）：[ rootazyy myredis] # ls 一 I cmd. txt rw- r- 一 r- 一 1 root root 87 11 月 18 root@zz m redis # rootazyy my re IS] # cat cm 生 txt et k100 v100 et k200 v200 set k300 name haha set k300 age 20 set k300 ender mal [ r00 azyy my re IS]# ca cm 生 × Wa rnln US1n a asswor WI ata trans e r re 生 Wa1t1ng 0 r Last reply received from se rve r. 0 ， lies: 5 [ r00 azyy my re IS]# re IS- C 1 一 a 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 11 ： 34 cmd. txt redis- cli 一 a 111111 一 u 0 10n on t e ast rep y. 111111 _ PIPe e command interface may not be safe. Wa rnlng: " v100 " " haha" Using a password with get k100 hget k300 name 0 一 u' option on the command line interface may not be safe.

## 小总结

### Pipeline与原生批量命令对比

#### 原生批量命令是原子性(例如:mset, mget)，pipeline是非原子性

#### 原生批量命令一次只能执行一种命令，pipeline支持批量执行不同命令

#### 原生批命令是服务端实现，而pipeline需要服务端与客户端共同完成

### Pipeline与事务对比

#### 事务具有原子性，管道不具有原子性

#### 管道一次性将多条命令发送到服务器，事务是一条一条的发，事务只有在接收到exec命令后才会执行，管道不会

#### 执行事务时会阻塞其他命令的执行，而执行管道中的命令时不会

### 使用Pipeline注意事项

#### pipeline缓冲的指令只是会依次执行，不保证原子性，如果执行中指令发生异常，将会继续执行后续的指令

#### 使用pipeline组装的命令个数不能太多，不然数据量过大客户端阻塞的时间可能过久，同时服务端此时也被迫回复一个队列答复，占用很多内存

