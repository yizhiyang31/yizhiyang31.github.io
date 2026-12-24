# Redis入门概述

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis入门概述

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### Redis:REmote Dictionary Server(远程字典服务器)

### 官网解释
> | Remote Dictionary Server(远程字典服务)是完全开源的，使用ANSIC语言编写遵守BSD协议，是一个高性能的Key-Value数据库提供了丰富的数据结构，例如String、Hash、List、Set、SortedSet等等。数据是存在内存中的，同时Redis支持事务、持久化、LUA脚本、发布/订阅、缓存淘汰、流技术等多种功能特性提供了主从模式、Redis Sentinel和Redis Cluster集群架构方案 |
> | --- |
>
> ![示意图](./images/ch02-001.png)

### 拜拜神

#### Redis之父安特雷兹
> ![示意图](./images/ch02-002.png)
>
> Redis之父Salvatore Sanfilippo，一名意大利程序员，大家更习惯称呼他Antirez
>
> ![示意图](./images/ch02-003.png)

- Github

  - https://github.com/antirez
    > ![示意图](./images/ch02-004.png)

- 个人博客

  - http://antirez.com/latest/0

## 能干嘛

### 主流功能与应用

#### 分布式缓存，挡在mysql数据库之前的带刀护卫
> ![示意图](./images/ch02-005.png)
>
> <br>
>
> | 与传统数据库关系(mysql)Redis是key-value数据库(NoSQL一种)，mysql是关系数据库Redis数据操作主要在内存，而mysql主要存储在磁盘Redis在某一些场景使用中要明显优于mysql，比如计数器、排行榜等方面Redis通常用于一些特定场景，需要与Mysql一起配合使用两者并不是相互替换和竞争关系，而是共用和配合使用 |
> | --- |

#### 内存存储和持久化(RDB+AOF)<br>redis支持异步将内存中的数据写到硬盘上，同时不影响继续服务

#### 高可用架构搭配

- 单机

- 主从

- 哨兵

- 集群

#### 缓存穿透、击穿、雪崩

#### 分布式锁

#### 队列
> Reids提供list和set操作，这使得Redis能作为一个很好的消息队列平台来使用。
>
> 我们常通过Reids的队列功能做购买限制。比如到节假日或者推广期间，进行一些活动，
>
> 对用户购买行为进行限制，限制今天只能购买几次商品或者一段时间内只能购买一次。也比较适合适用。

#### 排行版+点赞
> 在互联网应用中，有各种各样的排行榜，如电商网站的月度销量排行榜、社交APP的礼物排行榜、小程序的投票排行榜等等。Redis提供的zset数据类型能够快速实现这些复杂的排行榜。
>
> <br>
>
> 比如小说网站对小说进行排名，根据排名，将排名靠前的小说推荐给用户

#### 。。。。。。

### 一图，总体功能概述
> ![示意图](./images/ch02-006.png)

### 优势

#### 性能极高 – Redis能读的速度是110000次/秒,写的速度是81000次/秒

#### Redis数据类型丰富，不仅仅支持简单的key-value类型的数据，<br>同时还提供list，set，zset，hash等数据结构的存储
> ![示意图](./images/ch02-007.png)

#### Redis支持数据的持久化，可以将内存中的数据保持在磁盘中，<br>重启的时候可以再次加载进行使用

#### Redis支持数据的备份，即master-slave模式的数据备份

### 小总结
> ![示意图](./images/ch02-008.png)

## 去哪下

### 官网地址

#### 英文

- https://redis.io/
  > ![示意图](./images/ch02-009.png)

#### 中文

- http://www.redis.cn/
  > ![示意图](./images/ch02-010.png)

- https://www.redis.com.cn/documentation.html

### 下载安装包

#### https://redis.io/download/
> <br>
>
> ![示意图](./images/ch02-011.png)

#### 本次Redis7

- redis-7.0.0.tar.gz

#### Redis6
> ![示意图](./images/ch02-012.png)

### 其它文档资料

#### Redis源码地址

- https://github.com/redis/redis
  > ![示意图](./images/ch02-013.png)

- 中国大陆打开慢 多刷几次或梯子试试

#### Redis在线测试

- https://try.redis.io/

#### Redis命令参考

- http://doc.redisfans.com/
  > <br>
  >
  > ![示意图](./images/ch02-014.png)

## 怎么玩

### 官网
> <br>
>
> <br>
>
> ![示意图](./images/ch02-015.png)

### 多种数据类型基本操作和配置

### 持久化和复制，RDB/AOF

### 事务的控制

### 复制，集群等

### ......

## Redis迭代演化和Redis7新特性浅谈

### 时间推移，版本升级

#### VCR
> ![示意图](./images/ch02-016.png)

- https://www.bilibili.com/video/BV1oW411u75R?p=1

#### Redis之父安特雷兹的发言

- http://antirez.com/news/132

### Redis版本迭代推演介绍

#### 几个里程碑式的重要版本
> 有几个里程碑式的重要版本，最下方笔记
>
> ![示意图](./images/ch02-017.png)
>
> | 5.0版本是直接升级到6.0版本，对于这个激进的升级，Redis之父antirez表现得很有信心和兴奋，所以第一时间发文来阐述6.0的一些重大功能"Redis 6.0.0 GA is out!": |
> | --- |
>
> 随后Redis再接再厉，直接王炸Redis7.0---2023年爆款
>
> | 2022年4月27日Redis正式发布了7.0更新<br>（其实早在2022年1月31日，Redis已经预发布了7.0rc-1，经过社区的考验后，确认没重大Bug才会正式发布） |
> | --- |

#### 命名规则
> Redis从发布至今，已经有十余年的时光了，一直遵循着自己的命名规则：
>
> 版本号第二位如果是奇数，则为非稳定版本 如2.7、2.9、3.1
>
> 版本号第二位如果是偶数，则为稳定版本 如2.6、2.8、3.0、3.2
>
> 当前奇数版本就是下一个稳定版本的开发版本，如2.9版本是3.0版本的开发版本
>
> 我们可以通过redis.io官网来下载自己感兴趣的版本进行源码阅读：
>
> 历史发布版本的源码：https://download.redis.io/releases/
>
> ![示意图](./images/ch02-018.png)

### Redis7.0新特性概述

#### https://github.com/redis/redis/releases
> <br>
>
> ![示意图](./images/ch02-019.png)

- 新特性
  > ![示意图](./images/ch02-020.png)

#### 部分新特性总览
> 2022 年 4 月正式发布的 Redis 7.0 是目前 Redis 历史版本中变化最大的版本。
>
> 首先，它有超过 50 个以上新增命令；其次，它有大量核心特性的新增和改进。
>
> ![示意图](./images/ch02-021.png)

- Redis Functions
  > ![示意图](./images/ch02-022.png)

- Client-eviction
  > ![示意图](./images/ch02-023.png)

- Multi-part AOF
  > ![示意图](./images/ch02-024.png)

- ACL V2
  > ![示意图](./images/ch02-025.png)

- 新增命令
  > ![示意图](./images/ch02-026.png)

- listpack替代ziplist
  > listpack 是用来替代 ziplist 的新数据结构，在 7.0 版本已经没有 ziplist 的配置了（6.0版本仅部分数据类型作为过渡阶段在使用）
  >
  > <br>
  >
  > ![示意图](./images/ch02-027.png)

- 底层性能提升(和编码关系不大)
  > ![示意图](./images/ch02-028.png)
  >
  > ![示意图](./images/ch02-029.png)

- 。。。。。。

### 本次将对Redis7的一部分新特性做说明(not all)
> **总体概述：**
>
> 大体和之前的redis版本保持一致和稳定，主要是自身底层性能和资源利用率上的优化和提高，如果你生产上系统稳定，不用着急升级到最新的redis7版本，当然，O(∩_∩)O哈哈~，如果你是从零开始的新系统，直接上Redis7.0-GA版。^_^
>
> | 多AOF文件支持 | 7.0 版本中一个比较大的变化就是 aof 文件由一个变成了多个，主要分为两种类型：基本文件(base files)、增量文件(incr files)，请注意这些文件名称是复数形式说明每一类文件不仅仅只有一个。在此之外还引入了一个清单文件(manifest) 用于跟踪文件以及文件的创建和应用顺序（恢复） |
> | --- | --- |
> | config命令增强 | 对于Config Set 和Get命令，支持在一次调用过程中传递多个配置参数。例如，现在我们可以在执行一次Config Set命令中更改多个参数： config set maxmemory 10000001 maxmemory-clients 50% port 6399 |
> | 限制客户端内存使用Client-eviction | 一旦 Redis 连接较多，再加上每个连接的内存占用都比较大的时候， Redis总连接内存占用可能会达到maxmemory的上限，可以增加允许限制所有客户端的总内存使用量配置项，redis.config 中对应的配置项// 两种配置形式：指定内存大小、基于 maxmemory 的百分比。maxmemory-clients 1gmaxmemory-clients 10% |
> | listpack紧凑列表调整 | listpack 是用来替代 ziplist 的新数据结构，在 7.0 版本已经没有 ziplist 的配置了（6.0版本仅部分数据类型作为过渡阶段在使用）listpack 已经替换了 ziplist 类似 hash-max-ziplist-entries 的配置 |
> | 访问安全性增强ACLV2 | 在redis.conf配置文件中，protected-mode默认为yes，只有当你希望你的客户端在没有授权的情况下可以连接到Redis server的时候可以将protected-mode设置为no |
> | Redis Functions | Redis函数，一种新的通过服务端脚本扩展Redis的方式，函数与数据本身一起存储。简言之，redis自己要去抢夺Lua脚本的饭碗 |
> | RDB保存时间调整 | 将持久化文件RDB的保存规则发生了改变，尤其是时间记录频度变化 |
> | 命令新增和变动 | Zset (有序集合)增加 ZMPOP、BZMPOP、ZINTERCARD 等命令Set (集合)增加 SINTERCARD 命令LIST (列表)增加 LMPOP、BLMPOP ，从提供的键名列表中的第一个非空列表键中弹出一个或多个元素。 |
> | 性能资源利用率、安全、等改进 | 自身底层部分优化改动，Redis核心在许多方面进行了重构和改进主动碎片整理V2：增强版主动碎片整理，配合Jemalloc版本更新，更快更智能，延时更低HyperLogLog改进：在Redis5.0中，HyperLogLog算法得到改进，优化了计数统计时的内存使用效率，7更加优秀更好的内存统计报告如果不为了API向后兼容，我们将不再使用slave一词......(政治正确) |
> |  |  |

