# Redis入门概述

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis入门概述

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### Redis:REmote Dictionary Server(远程字典服务器)

### 官网解释
> | Remote Dictionary Server(远程字典服务)是完全开源的，使用ANSIC语言编写遵守BSD协议，是一个高性能的Key-Value数据库提供了丰富的数据结构，例如String、Hash、List、Set、SortedSet等等。数据是存在内存中的，同时Redis支持事务、持久化、LUA脚本、发布/订阅、缓存淘汰、流技术等多种功能特性提供了主从模式、Redis Sentinel和Redis Cluster集群架构方案 |
> | --- |
>
> ![示意图](../images/cef188ee3e4c5124.png)<br>图片文字（OCR）：redis DOCUMENTATION About Who's using Redis? Release cycle Trademark Getting started Clients l_ibraries Tools Modules Manual GET STARTED COMMANDS RESOURCES COMMUNITY Download Try Redis Cloud lntroduction tO Redis Learn 三 匕 OL 」 t the Redis open SOL 」 rce proJect Redis is a n open sourca (8SD licensed), in memory data structure store used as a database, meSSage StrUCtl_lreS S strings, hashes, lists, sets, sorted sets with range queries, bitmaps, hyperlog logs, geospatial indexes, and strea ms. Redis has built-in replication, Lua scripting, LRU eviction, transactions, and different levels Of on-disk persistence, and provides high availability via Redis Sentinel and aL 」 tomatic partitioning with Redis Cluster. You ca n r u n atomic operations on these types, like appending tO a string; incrementing the value in a hash; pushing a n element tO a list; computing set i ntersection, union a nd difference; O r gatting the member with highest ranking in a sorted set. To achiave top parformanca, Redis works with a n in-memory dataset Depending 0 n your use case, Redis ca n persist your da 怡 either by periodically dumping the dataset tO disk O r by appendi ng each command tO a disk-based log. You can SO disable parsistence you j ust Rad is supports asynchronous replication, with fast n 0 n blocking synchronization a nd auto- reconnection with partial resynchronization O n net split.

### 拜拜神

#### Redis之父安特雷兹
> ![示意图](../images/5f2dd21a32de2f18.png)<br>图片文字（OCR）：Antlrez
>
> Redis之父Salvatore Sanfilippo，一名意大利程序员，大家更习惯称呼他Antirez
>
> ![示意图](../images/b1dcf64c5434db7e.png)<br>图片文字（OCR）：GoogIe 翻 译 文 字 0 艾 陆 测 到 英 语 Antirez @ 网 站 中 文 〔 筒 体 ） 中 艾 〔 筒 体 〕 安 特 雷 兹 日 语

- Github

  - https://github.com/antirez
    > ![示意图](../images/ebdf3c770ba05f8f.png)<br>图片文字（OCR）：Search orjump t0.. Salvatore Sanfilippo Pull requests lssues Marketplace Explore 日 」 Overview Pinned 口 rax Public 口 Repositories 51 Projects Packages Stars 82 30t ] Z Follow 》 Sponsor radix tree implementation i n 厶 N 引 〔 ． 〔 808 142 口 linenoise 《 Public small 《 f 跹 ont n 已 d altemative to readline and libedit ． 〔 3k 572 口 ad81 《 Public SDL based Lua programming environment for kids similar to 《 [ 记 e 已 ． 〔 538 1 1 contributions in the last year 口 dump1090 Public Dump1090 is 已 simpl 已 Mode S decoder for RTLSDR devices ． 〔 1. 驶 1 · 2k 口 kilo 《 Public text editor in “ than 1 阢 ℃ LO 〔 with syntax highlight and search. ． 〔 5 巧 k b72 口 sds Public Simple Strings library for 〔 ． 〔 土 402 Computer prog rammer based in Sicily, ltaly. 《 mostly write 〔 〕 SS software. 80rn 1 97 孔 NOt a purltan.

- 个人博客

  - http://antirez.com/latest/0

## 能干嘛

### 主流功能与应用

#### 分布式缓存，挡在mysql数据库之前的带刀护卫
> ![示意图](../images/04914f5501b63bfd.png)<br>图片文字（OCR）：0 Client 2 凵 ih 羽 e data 判 芯 唟 Maih e miss look in ？ e 巧 i 壶 詵 databre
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
> ![示意图](../images/2a0d6ad1dd10abb2.png)<br>图片文字（OCR）：Redis se ？ Sr•ple Database 丿 8 8 Cbenb 一 - 耖 8 redis RediS 瑟 詞 h0des Redis CI 2 耻 到 处 00 How is redis ad 七 。 ， used O ． 艹 艹 8一@黑 0 e “ Main Cl.enE Forking V 下 O 0 到 到 000 到 的 0 到 0 的 O 0 0 过 的 00 到 000 到 0 - 8 CI 氆 8 hello 、 “ 0u011010HOHMc1101 《 33 浒 } 3 的 固 [ 耘 B fh:l, 厶 CA) OII 引 0110uu OtlOltOt hash S«4ed 彙 。 、 p 計 司 Sbeam aRChitectuRe 閬 S

### 优势

#### 性能极高 – Redis能读的速度是110000次/秒,写的速度是81000次/秒

#### Redis数据类型丰富，不仅仅支持简单的key-value类型的数据，<br>同时还提供list，set，zset，hash等数据结构的存储
> ![示意图](../images/af975c962f1f441f.png)<br>图片文字（OCR）：Redis is an open source (BSD licensed), in-memory data structure store used as a database, cache, message broker, and streaming engine. Redis provides data structures such as strings, hashes, lists, ets, sorted sets with range queries, bitmaps, hyperloglogs, geospatial indexes, and streams. Redis has bL 」 ilt-in replication, Lua scripting, LRU eviction, transactions, and different levels Of on-disk persistence, and provides high availability via Redis Sentinel and 」 tomatic partitioning with Redis Cluster.

#### Redis支持数据的持久化，可以将内存中的数据保持在磁盘中，<br>重启的时候可以再次加载进行使用

#### Redis支持数据的备份，即master-slave模式的数据备份

### 小总结
> ![示意图](../images/77db7f7124971a75.png)<br>图片文字（OCR）：应 用 场 景 缓 存 加 速 分 布 式 会 话 排 行 榜 场 景 分 布 式 计 数 器 分 布 式 锁 “ ． 内 存 Redis 也 支 持 事 务 、 持 久 化 、 LUA 脚 本 、 发 布 / 订 阅 、 缓 存 淘 汰 、 流 技 术 等 多 种 Redis 是 一 种 Key-Va1ue 类 型 的 缓 存 数 据 库 String Hash RDBß 久 化 List 磁 盘 Set SortedSet AOF 持 久 化

## 去哪下

### 官网地址

#### 英文

- https://redis.io/
  > ![示意图](../images/b9eb1cad0f50dcbf.png)<br>图片文字（OCR）：0 redis Redis GET STARTED DOCS COMMANDS RESOURCES COMMUNITY 0 Download Try Redis Cloud r dis ： 6379 〉 HSET user:l name antirez vocation artist (integer) 2 The open SOurce, in-memory data store used by millions 0 《 developers aS a database, cache, streaming engine, and message red1S red1S broker. Get Started “ 3 ． 14 “ red1S red1S Read the docs "PONG" red1S ： 6379 〉 SET 2 ． 71 ： 6379 〉 INCRBYFLOAT 0 ． 43 ： 6379 〉 RENAhE pi ： 6379 〉 PING ： 6379 〉

#### 中文

- http://www.redis.cn/
  > ![示意图](../images/fbe3d2e511a87244.png)<br>图片文字（OCR）：命 令 客 户 端 文 档 社 区 下 载 支 持 许 可 更 新 日 志 文 童 大 全 论 坛 Re d is 是 一 个 开 源 (BSD 许 可 ） 的 ， 内 存 中 的 数 据 结 构 存 储 系 统 ， 它 可 以 用 亻 乍 数 据 库 、 缓 存 和 消 息 中 间 件 。 它 支 持 多 种 类 型 的 数 据 结 构 ， 如 字 符 串 (strings) ， 散 列 (hashes) ， 列 表 (lists) ， 集 合 (sets) ， 有 序 集 合 (sorted sets ） 与 范 围 查 询 ， bitmaps, hyperloglogs 和 地 理 空 间 (geospatial) 索 引 半 径 查 询 。 Redis 内 置 了 复 制 (replication) ， LUA 脚 本 (Lua LRU 驱 动 事 件 (LRU eviction) ， 事 务 (transactions) 和 不 同 级 别 的 磁 盘 持 久 化 scripting) (persistence) ， 并 通 过 Redise 兵 (Sentinel) 和 自 动 分 区 (Cluster) 提 供 高 可 用 性 (high availability) 查 看 Redis 命 令 大 全 访 问 Redis 论 坛 Redis 使 用 内 存 计 算 器 试 用 (Try it) 准 备 亻 吏 XRedis? 过 互 动 教 程 (interactive tutorial) 将 引 ， 玺 了 解 下 载 (Download it) 最 新 喼 定 版 本 是 redis 6 念 6 想 了 解 更 多 候 洗 版 本 者 测 试 版 本 ？ 点 击 汶 里 查 看 链 接 (Quick links) GTwitter*Q GitkIuEFü 与 Redis 同 步 更 、 我 、 由

- https://www.redis.com.cn/documentation.html

### 下载安装包

#### https://redis.io/download/
> <br>
>
> ![示意图](../images/9d3da3ccd9f7fd4e.png)<br>图片文字（OCR）：redis ． Redis GET STARTED 丷 DOCS COMMANDS RESOURCES COMMUNITY Download Try Redis Cloud Download Redis Stack You can download the last Red is SOL 」 rce files here. For additional options, see the Red iS down loads section below. StabIe （ 7 ． 0 ） Red iS 7 ． 0 includes several n eW user-facing featL 」 res, significant performance optimizations, and ma ny other improvements. lt 引 SO inclL 」 des changes that potentially break backwards compatibility W'ith older versions. Download 7 ℃ ℃ Otes More installation options 2022 ． 6 ． 1 Download the latest Redis Stack Server binaries here, or install With Docker, Homebrew, O r 0 n l_inux. StabIe （ 6 ． 2 ． 2 ） Red is Stack Server extends Redis with modern data models SL 」 Ch as dOCL 」 ment, g raph, time series. Red iS Stack 引 SO includes Redislnsight, a visualization tool for Redis. Read the latest release notes, O r download the latest 6 ． 2 ． 2 binaries: macOS X86 64 Ubuntu 忆 c 引 X86 64 All installation options 一 >

#### 本次Redis7

- redis-7.0.0.tar.gz

#### Redis6
> ![示意图](../images/ef56e7dbd34b9ce7.png)<br>图片文字（OCR）：Older Redis Versions Redis 6 ． 2 Red iS 6 ． 2 includes many n eW commands and improvements. Red iS 6 ． 2 improves 0 n the completeness Of Red is and add resses issues that have been req uested by many L 」 sers freClL 」 ently 0 r 《 or a long time. See the release notes o download 6 ． 2 ． 7 ． Redis 6 ℃ Red is 6 ℃ ()A October, 2021 ） introdL 」 ced SSL, the n ew RESP3 protocol, ACLs, client side caching, diskless repl icas, I/O threads, faster RDB loading, new modL 」 les APls, and many m 0 re improvements. See the release notes o r download 6 ℃ 16 Redis 5 ℃ Red is 5 0 ()A October 2018 ） introduced the new strea m data type, sorted set blocking POP operations, LFU/LRU info in RDB, a clL 」 ster manager in redis-cli, active defragmentation V2, better HyperLogLogs, and many other improvements. See the release notes o download 5 ． 0 ． 14

### 其它文档资料

#### Redis源码地址

- https://github.com/redis/redis
  > ![示意图](../images/7dd0b28b1c347915.png)<br>图片文字（OCR）：Search orjump t0.. 目 redis/ iS 《 PubIic 〈 > Code @ lssues I.6k unstable Pull requests lssues Marketplace Explore 16 @Watch 2 毛 《 lnsights Code . Fork 213 Star 55 卫 ！ 〕 Pull requests 454 0 丿 78 branches 0 268 tags Projects 6 Go to file Security Add file 0 0 0 0 0 0 menwenjun Add module API RM MallocUsableSize 〔 # 1 爵 95 } .codespell Fixes commands' syntices 〔 # 10534 } .github deps tests utils .gitattributes •gltlgnore OO-RELEASENOTES 丷 / 42f 25 19 hours 3g0 8ump github/codeql-action 行 om 1 to 2 〔 # 10535 ） Updated HDR histogram from upsteam after they merged our 徽 in # 10 ． Add module API RM MallocUsableSize （ # 1079 Sharded pubsub publish messagebulk as smessage 〔 # 10792 ） × some commands key spec in json files 〔 # 10779 ） × commands.c build issue on merge （ # 10172 〕 Make git ignore files starting with appendonly.aof （ # 1035 月 Changes http to https in texts （ # 8495 } 11 ， 190 commits 2 months 3g0 28 days 3g0 10 days 3g0 19 hours 3g0 22 hours 3g0 5 days 3g0 4 months 3g0 3 months 3g0 1 5 months 3g0 About Redis is a n in-memory database that persists on disk. The data model is key value, but many different kind of values are supported: Strings, Lists, Sets, Sorted Sets Hashes, Streams, HyperLog Logs, 81tmaps. redis.io 日 」 Readme BSD-3-Clause license 55 · 2k stars 《 艺 6k watching 21 ． 3k forks

- 中国大陆打开慢 多刷几次或梯子试试

#### Redis在线测试

- https://try.redis.io/

#### Redis命令参考

- http://doc.redisfans.com/
  > <br>
  >
  > ![示意图](../images/9391d71e75ecba21.png)<br>图片文字（OCR）：Redis 命 叁 考 Redis 命 令 参 考 不 文 档 是 Redis Command Reference 和 Redis Docu mentation 的 中 二 文 翻 译 版 ： 所 有 Redis 、 命 令 文 尴 均 已 番 畢 完 毕 ， 一 部 分 主 题 (topic) 文 档 ， 比 如 巪 务 、 持 久 化 、 复 制 、 Sentinel, 隼 群 等 文 童 也 已 翻 译 完 毕 。 文 栏 § 前 描 述 的 内 容 以 Redis 2 ． 8 版 丕 为 准 ， 看 更 新 日 ä(change g ） 可 以 了 解 丕 文 档 对 Redis 2 ． 8 所 做 的 更 新 。 你 可 以 涌 满 网 址 doc.redisfans.com 在 线 兑 览 丕 文 档 ， 也 可 以 下 载 PDF 式 或 者 HTML 格 式 的 线 版 。 叩 令 目 录 （ 使 用 CTRL + F 快 速 查 找 ） ： Key 〔 键 ） next ] index Redis 最 重 要 的 String （ 字 符 串 ） Hash 〔 哈 希 表 ） L•st （ 列 表 ） 0 0 0 0 0 0 0 DEL DUMP EXISTS EXPIRE EXPIREAT KEYS MIGRATE 0 0 0 0 0 0 0 APPEND BITCOUNT BITOP DECR DECRBY GET GETBIT 0 0 0 0 0 0 0 HDEL H EXISTS HGET HGETALL HINCRBY HINCRBYFLOAT H KEYS 0 0 0 0 0 0 0 BLPOP BRPOP BRPOPLPUSH LINDEX LINSERT LLEN LPOP

## 怎么玩

### 官网
> <br>
>
> <br>
>
> ![示意图](../images/00218eb068e0c747.png)<br>图片文字（OCR）：Red is 引 so includes. Pub/Sub Lua scripting Keys with a limited time-to-live LRU eviction 0f keys Automatic failover You can u S 巳 Red iS 什 om most programming languages. Red is is written in ANSI C and works 0 n most POSIX systems like Lin ux, *BSD, and Mac OS X, without external dependencies. Linux and OS X are the tWO operating systems Where Red iS iS developed and tested the most, and We recommend using Linux for deployment. Red is may work in Solaris-derived systems like SmartOS, but SL 」 pport is best effort. There is n 0 official SL 」 pport for Windows bL 」 ilds.

### 多种数据类型基本操作和配置

### 持久化和复制，RDB/AOF

### 事务的控制

### 复制，集群等

### ......

## Redis迭代演化和Redis7新特性浅谈

### 时间推移，版本升级

#### VCR
> ![示意图](../images/172d1f53803ba868.png)<br>图片文字（OCR）：01 一 尚 硅 谷 -NoSQLR 门 概 述 一 N 。 认 门 和 0 还 Redi 苤 入 门 介 绍 张 is 数 据 类 解 配 置 什 redis.conf NOSql - 2016 以 V1.3 张 i 、 的 持 久 化 唞 帅 ： 向 合 周 阳 i 、 的 事 务 i ， 的 发 布 订 Red 的 复 制 （ Ma “ / 引 “ e Redis"Java%/•GJedis

- https://www.bilibili.com/video/BV1oW411u75R?p=1

#### Redis之父安特雷兹的发言

- http://antirez.com/news/132

### Redis版本迭代推演介绍

#### 几个里程碑式的重要版本
> 有几个里程碑式的重要版本，最下方笔记
>
> ![示意图](../images/c52c36f8f0ca6d33.png)<br>图片文字（OCR）：Redis 历 史 大 版 本 核 心 特 性 回 顾 2009 2020 R 1 ． 0 2022 Redis2.6 2023 Redis2.8 202 ， Redis3.O 2026 Redis4.O 2017 dis5 ． 0 2020 R i56 ． 0 2022 dis7 、 0 V2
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
> ![示意图](../images/1c4a3db4456038c9.png)<br>图片文字（OCR）：巴 S¯ 一 J1_u ] 一 2 囗 21 1 囗 g 巴 S¯ 1 4 4 巴 S¯ 巴 S¯ 一 J1_u ] 一 2 囗 2 囗 1 亍 5 1 巴 S¯ 一 J1_u ] 一 2 囗 2 囗 1 亍 5 1 巴 S¯ 一 J1_u ] 一 2 囗 2 囗 1 亍 5 1 巴 S¯ 一 J1_u ] 一 2 囗 2 囗 1 亍 5 1 巴 S¯ 1 3 2 巴 S¯ 囗 3 囗 巴 S¯ 巴 S¯ 巴 S¯ 1 囗 7 巴 S¯ 一 Ja_r ] 一 2 囗 21 1 3 5 巴 S¯ 巴 S¯ 2 上 4 3 巴 S¯ 囗 3 5 巴 S¯ 囗 囗 7 巴 S¯ 巴 S¯ 一 J1_u ] 一 2 囗 21 巴 S¯ 1 5 1 巴 S¯ 巴 S¯ 1 3 g 巴 S¯ 一 Ja_r ] 一 2 囗 22 1 囗 2 巴 S¯ 1 囗 1 巴 S¯ 1 上 28 巴 S¯ 1 4 6 巴 S¯ 一 J1_u ] 一 2 囗 22 1 囗 囗 巴 S¯ 一 J1_u ] 一 2 囗 22 1 囗 3 巴 S¯ 1 4 7 巴 S¯ 1 囗 6 巴 S¯ 1 4 5 。 1 4 ． t ar. g z 。 1 5 ． t ar. g z 。 1 ． t ar. g z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 一 C 2 ． 。 g Z 一 C 3 ． 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 一 C 2 ． 。 g Z 一 C 3 ． 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 。 g Z 囗 1 21-Ju1 一 2 囗 2 1 囗 4 一 0 ct— 2 囗 2 1 2 7 2 7 2 7 2 7 1 2 20-Ju1 囗 1 一 S 巴 p 一 2 囗 2 囗 1 囗 一 S 巴 p 一 2 囗 2 囗 2 7 一 0 ct— 2 囗 2 囗 14—D 巴 c— 2 囗 2 囗 囗 1 —F eb— 2 囗 2 1 2 2—F eb— 2 囗 2 1 囗 2—Mar— 2 囗 2 1 2 囗 。 r 一 2 囗 2 囗 一 2 囗 2 1 囗 3 一 冖 2 囗 21 1 1 1 1 囗 7 1 8 2 囗 1 4 1 1 1 3 1 4 1 7 1 1 1 6 1 g 囗 1 3 1 1 2 21-Ju1 囗 4 一 0 ct— 2 囗 2 1 27 。 r 2 B—F eb— 2 囗 2 2 27 。 r 1 1-Ju1 1 B-Ju1 21 一 S 巴 p 一 2 囗 22 一 2 囗 2 1 一 2 囗 2 2 一 2 囗 2 2 一 2 囗 2 2 一 2 囗 2 2 一 2 囗 2 2 2 2 7 7 囗 2 g 2 2 8 2 4 7 1 2 2 8 8 6 4 7 2 2 1 囗 6 3 囗 2 2 1 囗 8 8 2 2 2 1 7 1 7 3 2 2 2 8 7 8 1 2 2 4 囗 4 g 囗 2 2 4 7 5 2 8 2 2 6 1 4 1 8 2 3 5 4 1 1 5 2 3 7 g 5 4 2 2 4 2 4 2 4 6 2 4 3 5 5 3 g 2 4 3 8 3 6 7 2 4 5 4 8 g 3 2 4 5 6 囗 5 囗 2 4 5 7 g 4 囗 2 4 6 5 3 囗 2 2 4 7 6 5 4 2 2 4 8 7 2 8 7 2 8 5 1 1 g 1 2 g 囗 1 8 6 7 2 g 3 囗 2 2 1 2 g 4 3 囗 5 4 2 g 5 5 8 3 g 2 g 5 6 7 8 4 2 g 6 2 8 5 8 2 g 6 3 2 1 6 2 g 6 8 2 囗 5

### Redis7.0新特性概述

#### https://github.com/redis/redis/releases
> <br>
>
> ![示意图](../images/a92ac0196c715dfc.png)<br>图片文字（OCR）：C https://github ℃ om/redis/redis/releases n Repository... 〔 ） Maven Central Re.. Jan 31 0 7 ℃ 一 rcl ． 0 ． dSgISaI Compare 7.0-rc1 Pre-reIease lntroduction to the Redis 7 · 0 release Redis 7 ℃ includes several new user-facing features, significant performance optimizations, and many other improvements. lt SO includes changes that potentially break backwards compatibility with older versions. We urge users t0 review the r 引 ea notes carefully before upgrading. ln 些 而 就 r ， users should be aware of the following changes: 1 。 Redis 7 stores AOF as multiple files in a folder; see Multi-Part AOF below. 2 ． Redis 7 uses a new version 10 format for RDB files, which is incompatible 土 Redis 7 converts ziplist encoded keys t0 listpacks on the fly when loading a n older RD8 format. Conversion applies tO load ing a file from disk or replicating from a Redis master and will slightly increase loading time. 4 ． See sections about breaking changes mentioned below. Here is a comprehensive list of changes in this release compared to & 2 乇 ． Each one includes the PR number that added it SO that you can get m 0 re details at https://github.com/redis/redis/pull/

- 新特性
  > ![示意图](../images/06ae3aef37006711.png)<br>图片文字（OCR）：New Features Redis Functions: A new way to extend Redis with server-side scripts ： # 859 引 see https://redis.io/topics/functlons-lntro ACL: Fine-grained key-based permissions 彐 nd 3 引 ow users 地 support multiple sets 耐 command rules with selectors （ # 997 see https://redis.io/topics/acl#key-permissions and https://redis.io/topics/acl#selectors. Cluster: Sharded (node-specific) Pub/Sub support 〔 # 8621 ） see https://redis.io/topics/pubsub#sharded-pubsub irst-class handling 耐 sub-commands in most contexts (affecting AC categorles, 》 N 0 commandstats, etc. 〕 〔 # 9504 ， # 1014 刀 Command metadata and documentation （ # 10104 } see https://redis.io.com/ands/com mand-docs, https；//redis.io/topics.com/and-tips Command key-specs. A better way for clients to locate key arguments and their 彐 d / “ 酣 e purpose 〔 # 832 # 1012 乙 # 1015 刀 see https://redis.io/topics/key-specs Multi-Part AO mechanism 地 avoid AO rewrite overheads 〔 # 9788 〕 Cluster: Support for hostnames, instead of 甲 addresses only 〔 # 9530 〕 m proved management Of memory consumed by network buffers, and an option tO drop clients when total memory exceeds 彐 limit ： # 868 刀 Cluster: A mechanism for disconnecting cluster bus connections tO prevent uncontrolled buffer growth 〔 # 977 AO 阝 ： Timestamp annotations and support for point-in-time recovery 〔 # 932 司 0 引 support Function flags in EVAL scrlpts 〔 # 1012 see https://redis.io/topics/eval-intro#eval-flags 0 引 Support RESP3 reply for Verbatim and 8ig-Number types 9202

#### 部分新特性总览
> 2022 年 4 月正式发布的 Redis 7.0 是目前 Redis 历史版本中变化最大的版本。
>
> 首先，它有超过 50 个以上新增命令；其次，它有大量核心特性的新增和改进。
>
> ![示意图](../images/ed24c515123f174c.png)<br>图片文字（OCR）：Redis 7 ． 0 核 心 特 性 概 览 0 Redis Functions 0 Client-eviction 0 listpack 0 ACL v2 0 MuIti-part AOF 0 COmmand introspection

- Redis Functions
  > ![示意图](../images/ea32b11e09f44b92.png)<br>图片文字（OCR）：Redis 7 ． 0 核 孬 心 特 噴 生 - Redis Functions 更 高 效 更 剔 用 更 好 管 理 EVAL 久 化 主 从 切 瀅 可 的 盂 失 Redis Functions EVALSHA RDB 。 AO 阝 均 可 久 化 支 自 动 《

- Client-eviction
  > ![示意图](../images/d453c2d3395d7257.png)<br>图片文字（OCR）：Redis 7 ， 0 核 心 特 性 一 Client-eviction 连 接 内 存 占 用 独 立 管 理 meta data meta data maxmemory-clients client buffer client buffer Redis data data

- Multi-part AOF
  > ![示意图](../images/4012c948aac71b0a.png)<br>图片文字（OCR）：Redis 7 ． 0 核 心 特 性 _ Multi-part AOF AOFRW （ PU 刀 0 开 的 （ 閥 / 内 存 开 History AOFRW Redis 无 需 合 并 无 需 新 内 存 00M 风 ， 性 能 抖 动 更 低 资 源 消 ， 更 小 性 能 影 啊

- ACL V2
  > ![示意图](../images/ae46893837087365.png)<br>图片文字（OCR）：Redis 7 ． 0 核 心 特 性 - ACL v2 selector ACL v2 用 户 命 令 控 制 阿 里 云 Redis RBAC DB 访 制 用 户 命 令 控 制 读 写 分 离 智 能 路 由

- 新增命令
  > ![示意图](../images/1c2131460b53e44b.png)<br>图片文字（OCR）：新 tæZMPOP, BZMPOP, LMPOP, BLMPOP 等 新 命 令， 对 于 EXPIRE 和 SET 命 令， 新 增 了 更 多 的 命 令 参 数 选 项 。 例 如 ， ZMPOP 的 格 式 如 下 ： ZMPOP numkeys key [key 一 ] MINIMAX [COUNT count], 而 BZMPOP 是 ZMPOP 的 阝 且 塞 版 本 。

- listpack替代ziplist
  > listpack 是用来替代 ziplist 的新数据结构，在 7.0 版本已经没有 ziplist 的配置了（6.0版本仅部分数据类型作为过渡阶段在使用）
  >
  > <br>
  >
  > ![示意图](../images/ffdd0de688f01b19.png)<br>图片文字（OCR）：Redis 7 ． 0 核 心 特 性 概 览 0 Redis Functions 0 listpack 〔 刁 属 0 MuIti-part AOF

- 底层性能提升(和编码关系不大)
  > ![示意图](../images/1e851f01490bb598.png)<br>图片文字（OCR）：eS 0 皂 Si gni fi cant memory saving and latency improveænts in cluster mode （ # g350 Si gni fi cant memory savings in case 0f lrany hash zset keys （ # 9228 ） Replication backl og and replicas use one global shared repl i catl on buffer （ # 9166 ） Si gni fi cant reduction Of copy 一 一 it memory overheads （ # 8974 ） Free l-uaused capacity in the cluster send buffer （ # 9255 ） hemory efficiency ， make ful 1 use Of client struct 〕 ry for reply buffers 8968 ） Replace zipl ist with listpack in Hash ， List, Zset 888 不 # g36 740 ） Add 5 即 p t for list tne to store 引 “ 尸 nts larger than 4GB （ # 9357 ） Reuse terrvorary client objects for bl ocked cl ients by module （ # 99 ） 鼷 m “ 巳 00 豇 “ nd argument 《 瞪 t limxt ， a 黿 cally grow argv buffer （ # 9528 ） Optimize list tne operations t0 seek frorn the nearest end （ # 9454 ） lrtprovements in fsync tO avoid large 1hTites tO dl sk （ # 9 9 〕 BITSET and BITFIELD SET only propagated *aen the value actually changed （ # 9 3 ） lrnprove latency when a cl ient is l.mblocked by module tirrer （ # 9593 ） Other General llrprovements * llake parti 國 1 sync possibl 巳 after master reboot （ # 8015 ）
  >
  > ![示意图](../images/d4e382aac1f9e293.png)<br>图片文字（OCR）：* 群 集 模 式 下 显 著 节 省 内 存 和 延 迟 （ # g356 ） 呶 果 有 许 多 哈 希 或 zset 键 ， 则 可 显 著 节 省 内 存 （ # 9228 ） 复 制 积 压 工 作 和 副 本 使 用 一 个 全 局 共 卓 复 制 缓 冲 区 （ # 9166 ） ． 显 著 降 低 了 写 入 时 拷 贝 内 存 开 销 （ # 8974 ） 放 集 群 发 送 缓 冲 区 中 未 使 用 的 容 量 （ # 9255 ） 内 存 效 率 ， 充 分 利 用 客 户 端 结 构 内 存 作 为 应 答 缓 冲 区 （ # 8968 ） 女 用 Hash 、 List 、 Zset （ # 8887 、 # 9366 、 # 9740 ） 中 的 listpack 替 添 加 对 列 表 类 型 的 支 扌 寺 ， 以 存 储 大 于 4GB 的 元 素 （ # 9357 ） ． 按 模 块 为 被 阻 止 的 客 户 端 重 用 临 时 客 户 端 对 象 （ # 9940 ） 除 命 令 参 数 计 数 限 制 ， 动 态 增 长 argv 缓 冲 区 （ # 9528 ） 优 化 歹 刂 表 类 型 操 作 以 从 最 近 的 一 端 搜 索 （ # 9454 ） *fsync 中 的 改 进 ， 以 避 免 对 磁 盘 的 大 型 写 入 （ 409 ） *BITSET 和 BITFIELD SET 仅 在 值 实 际 更 改 时 传 播 （ # 9403 ）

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

