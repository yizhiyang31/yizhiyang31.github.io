# Redis经典五大类型源码及底层实现

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / Redis经典五大类型源码及底层实现

> [返回总目录](../README.md) · [返回分支](README.md)


## 粉丝反馈回来的题目
> <br>
>
> ![示意图](../images/b2db298e14270159.png)<br>图片文字（OCR）：KRedis 8 、 redis 的 跳 跃 列 表 了 解 吗 ？ 这 个 数 据 结 构 有 什 么 缺 点 9 、 redis 、 里 、 孑
>
> ![示意图](../images/3ea1b6b098e4253c.png)<br>图片文字（OCR）：1. 自 我 介 绍 ？ 介 绍 自 己 项 目 的 架 构 ？ 、 寸 旺 ？ redis 项 目 里 面 怎 么 用 ？ redis 的 数 据 结 构 都 了 解 那 些 ？ 布 隆 过 滤 器 怎 么 用 ？ r e IS 」
>
> ![示意图](../images/12e03cc8c83adc05.png)<br>图片文字（OCR）：10 、 11 、 redis redis 的 一 、 10 日 口 理 厶 王 还 可 几 、 qps
>
> ![示意图](../images/42ea7fb6e7547c62.png)<br>图片文字（OCR）：6 、 7 、 日 口 redis sprmg 丿 、 map ，
>
> ![示意图](../images/a658e7c513a7c89a.png)<br>图片文字（OCR）：当 上 redis 4 、 redis 的 跳 讠 、 、 日 、 寸 当 、 寸 3 、 阝 些 问 和 空 间
>
> ![示意图](../images/c0afa8bf5f8cac42.png)<br>图片文字（OCR）：18 ， mysql 默 认 事 务 隔 离 级 别 是 啥 ， 解 决 幻 读 如 何 做 的 19 ， Select a ， b from. · · where a = 5 for update 这 个 sql, a 是 主 键 索 引 ， b 是 普 通 索 引 ， 哪 个 加 锁 ？ 加 行 锁 还 是 表 锁 ？ 怎 么 能 产 生 死 锁 20 ， mysql 日 志 有 哪 几 种 明 一 ， RDB 日 口 22 ， redis 23 ， redis 的 bgsave 这 个 命 令 是 用 来 干 啥 的

### Redis数据类型的底层数据结构

#### SDS动态字符串

#### 双向链表

#### 压缩列表ziplist

#### 哈希表hashtable

#### 跳表skiplist

#### 整数集合intset

#### 快速列表quicklist

#### 紧凑列表listpack

### 阅读源码意义

#### 90%没有太大意义，完全为了面试

#### 10%大厂自己内部中间件，比如贵公司自己内部redis重构，<br>阿里云redis，美团tair，滴滴kedis等等

## redis源码在哪里

### \redis-7.0.5\src
> ![示意图](../images/fc575706e7a652c5.png)<br>图片文字（OCR）：REmote Dlctionary Server(Redis) 是 一 个 Salvatore Sanfilippo 写 的 key-value 存 者 系 荒 是 《 丬 二 台 的 彐 E 关 系 型 数 哐 库 。 0 redis 一 Redis 是 一 个 开 源 的 便 总 ANSI C 浯 盲 写 守 BSD 协 议 、 支 亏 、 可 基 于 丙 存 分 布 式 、 可 选 恃 久 性 的 值 对 （ K y 一 Va ] 虻 ） 存 储 数 庭 库 ， 笋 提 供 多 种 悟 盲 的 API,
>
> ![示意图](../images/e1f7d64f586e65c1.png)<br>图片文字（OCR）：re 引 s ． 7 ℃ 巧 modules cl ℃ '_'adlist.c 麾 e e 四 目 ℃ 也 ae evport.c ae kqueue•c 也 ae 虻 〔 t ℃ 也 艹 et ℃ bito 舁 s ℃ 上 卮 c' d ℃ 'c reply.c uchildinfo.c 」 cli common.c ucommands.c 〔 r 〔 16 ℃ 〔 r 〔 54 ℃ 尾 eb 凵 g ℃ ef 儲 g ℃ v 引 ℃ ct ℃ 凵 n 。 n a ℃ 凵 n 。 ns ℃ 也 geohash.c 地 e 。 卜 a h 引 些 r ℃ 十 y 些 rl 。 g 卮 g ℃ ntset.C latency.c =lazyfree•c 目 ist 〔 毳 目 。 me ℃ 也 《 ol 艹 t ℃ 《 ol 艹 巧 ℃ 目 ol 艹 t6 ℃ 目 zf d.c monoton ℃ mtIgg37 ． 64 ℃ networking.c notifYÆ •objectc pqsort.c 凵 5 5 ℃ 一 凵 划 ist ℃ 庸 and ℃ 庸 e 引 s 一 r ℃ hm “ 毳 重 e 引 s h a 。 庸 e 引 s h k 一 rdb ℃ 一 redis-cli.c replication.c 二 」 script.c script a ℃ usds.c =sentinel.c e 舁 凵 a 稱 n 每 ℃ 二 」 setproctltle.c 卜 al ℃ 256 ℃ 0 sh ℃ 》型@。w卮g ℃ r 划 ine ℃ sync10.c 一 syscheck.c et 卜 a ℃ strea 也 t string.c 也 t t 旧 1e0 凵 t ℃ s ℃ t 儲 〔 划 ng ℃ zipma 舁 ℃ 冶 dli h 生 艹 t asciilogo.h '_ 」 atomicvar.h reply.h 」 cli common.h ucluster.h 。 g uconnection.h 。 nnh 引 些 rs 」 “ 〔 16 到 。 a 引 巳 h 'cr 〔 54 '_ 」 debugmacro.h 引 ct 小 '_'endianconv.h Wfmacros.h 凵 n 。 ns 地 e 。 sh 地 e 。 卜 a helper.h ntset.h '_'latency.h 目 ist 〔 廴 h 目 ist malloc.h 一 目 ol 艹 t 也 monoton ℃ mtIgg37 ． 64 =pqsort.h 的 凵 划 i h 学 an 土 h 》 》 rax.h 庸 ax malloc.h 重 e 引 “ s 虻 h 庸 e 引 sm 。 d 引 巳 h resp_parser•h uscript.h ds 。 。 h “ ver ushal.h 25 h 一 。 w 卮 g ol ] 艹 s usparkline h stream.h syscheck.h 一 巳 sth 引 h uutil.h =version.h ipma h 也 zmalloc.h [ 〕 redis-trib.rb [ 0 | m re 《 虻 r h [ 〕 valgrind.sup •gltlgnore [ 〕 Makefile

### https://github.com/redis/redis

## 源码分析参考书，阳哥个人推荐

### 《Redis设计与实现》
> ![示意图](../images/699b5d2379b447ce.png)<br>图片文字（OCR）：Redis 设 计 与 实 现 The 5 为 n and lmplementation of Redis 0 垤 到 龛 卣 苷 还 了 坝 · 戔 亍 丰 島 ， 陌 新 ， 土 大 00 考 低 0 。 ' 0 ， 廾 · 过 大 分 以 及 所 多 @罌是祟慧

### 《Redis5设计与源码分析》
> ![示意图](../images/894c25da2a075b37.png)<br>图片文字（OCR）：Redis 5 设 计 与 源 码 分 析

## Redis源代码的核心部分

### src源码包下面该如何看？

#### 源码分析思路

- 这么多你如何看？

  - 外面考什么就看什么

  - 分类

#### Redis基本的数据结构(骨架)

- Github官网说明
  > https://github.com/redis/redis
  >
  > ![示意图](../images/ca0908ca733013c9.png)<br>图片文字（OCR）：Other C fi | es t hash.c ， t list ． c ， t set ． c 。 t string.c ， t zset ． c and t stream ． c contains the implementation Of Redis data types. They •mplement both a n API to access a given data type, and the client command implementations for these data types. · 跹 implements the Redis event ] 00p ， it's a self contained library which is simple t0 read and understand. · sds.c is the Redis string library, check http://github.com/antirez/sds for mo re information. · anet ． [ is a library tO use POSIX networking in a simpler way compared tO the raw interface exposed by the kernel. dict ． [ is a n implementation of a non-blocking hash table which rehashes incrementally. · scripting ． c implements Lua scripting. lt is completely self-contained and isolated from the rest of the Redis implementation and is simple enoug h tO understand if you are familiar with the Lua API. cluster 还 implements the Redis Cluster. Probably a good read on after being 以 familiar with the rest of the Redis code base. If you want tO read cluster ． c make S u tO read the Redls Cluster specificatlon.

  - Redis对象object.c

  - 字符串t_string.c

  - 列表t_list.c

  - 字典t_hash.c

  - 集合及有序集合t_set.c和t_zset.c

  - 数据流t_stream.c

    - Streams的底层实现结构listpack.c和rax.c

      - 了解

- 简单动态字符串sds.c

- 整数集合intset.c

- 压缩列表ziplist.c

- 快速链表quicklist.c

- listpack

- 字典dict.c

#### Redis数据库的实现

- 数据库的底层实现db.c

- 持久化rdb.c和aof.c

#### Redis服务端和客户端实现

- 事件驱动ae.c和ae_epoll.c

- 网络连接anet.c和networking.c

- 服务端程序server.c

- 客户端程序redis-cli.c

#### 其他

- 主从复制replication.c

- 哨兵sentinel.c

- 集群cluster.c

- 其他数据结构，如hyperloglog.c、geo.c等

- 其他功能，如pub/sub、Lua脚本

## 我们平时说redis是字典数据库KV键值对到底是什么

### 怎样实现键值对（key-value）数据库的

#### redis是key-value 存储系统

- key一般都是String类型的字符串对象

- value类型则为redis对象(redisObject)

  - value可以是字符串对象，<br>也可以是集合数据类型的对象，比如 List 对象、Hash 对象、Set 对象和 Zset 对象

#### 图说
> <br>
>
> ![示意图](../images/3a88c53a9cc62950.png)<br>图片文字（OCR）：到 e 尾 1 Key key 为 字 符 串 国 亠 e 是 字 荇 0 口 valuel 口 亠 Strlng Hash LISt Zset

### 10大类型说明(粗分)

#### 传统的5大类型

- String

- List

- Hash

- Set

- ZSet

#### 新介绍的5大类型
> ![示意图](../images/5ecdaf43f4a20ad8.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > （ integer) 127 0 0 1 ： 6379 > （ lnteger) 127 ． 0 0 1 6379 > strlng 127 ． 0 0 1 6379 > setbit login: u1 1 1 setbit login: u1 2 1 type login: LII 0
>
> ![示意图](../images/9000f70669ef7955.png)<br>图片文字（OCR）：127 ． 0 ． 0 、 1 ： 6379 > （ lnteger) 1 127 ． 0 0 ． 1 6379 > （ lnteger) 1 127 ． 0 0 ． 1 ． 6379 > 127 ． 0 0 ． 1 ． 6379 > （ lnteger) 0 127 ． 0 0 ． 1 ． 6379 > set 127 ． 0 0 ． 1 ． 6379 > pfadd h112 Z3 pfadd h112 li4 type h112 GEOADD city 116 403963 39 ． 915119 type city " 天 安 门 " 116 ． 403414 39 ． 924091 " 故 宫 116 024067 40 ． 362639 " 长 城 "
>
> ![示意图](../images/91efcdf3e74c53d4.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > xadd myst ream * id " 1674811398488 一 0 " 11 cname Z3 127 ． 0 ． 0 ． 七 6379 > stream 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 1 ） （ lnteger) 1 2 ） （ lnteger) 3 127 ． 0 ． 0 ． 七 6379 > strlng 127 ． 0 ． 0 ． 1 ： 6379 > type mystream BITFIELD k1 INCRBY i5 100 1 GET u4 0 type k1 0 引 TF 《 ELD 命 令 可 以 将 一 个 Redis 字 符 串 作 是 一 个 由 二 制 位 纟 且 成 的 数 组 并 对 这 个 数 组 中 任 意 偏 眵 行 访 问 。

- bitmap

  - 实质String

- hyperLogLog

  - 实质String

- GEO

  - 实质Zset

- Stream

  - 实质Stream

- BITFIELD

  - 看具体key

### 上帝视角
> ![示意图](../images/69fa842875527e92.png)<br>图片文字（OCR）：redisDb *redlsdb lSt lSt lSt *SIOW og dict *pubsub channels list *pubsub patterns redisDb dict *dict dict dict *blocking keys dict *ready keys dict *watched keys int id long long avg dict dictwpe *type VO *private dictht ht[2] int rehashindex lnt lterators dictht dictEntry **table, size, sizemask, unsigned long used, dictEntry vo *key Strlng unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, hash unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, RE D 《 S E N C 0 D 《 N G PAW(sdshr) RE D 《 S E N C 0 D 《 N G 胭 RE D 《 S E N C 0 D 《 N G 凵 NKED 凵 ST(list) RE D 《 S E N C 0 D 《 N G ZIP 凵 ST(ziplist) RE D 《 S E N C 0 D 《 N G HT(dict) RE D 《 S E N C 0 D 《 N G INTSET(intset) RE D 《 S E N C 0 D 《 N G SKI lST(sklplist)

### Redis定义了redisObjec结构体<br>来表示string、hash、list、set、zset等数据类型

#### C语言struct结构体语法简介
> ![示意图](../images/12d96cc3a80710bf.png)<br>图片文字（OCR）：定 义 结 构 六 了 违 叟 纭 》 0 您 必 须 底 甲 struct'ä, struct 语 钔 又 了 一 个 包 念 多 个 成 的 新 的 数 类 型 Struct type_name { member typel member namel, member type2 m 已 b 巴 「 name2, member type3 member name3, } object n 已 me S , struct 的 如 下 ： type name 结 类 型 的 称 ， member typel member namel 是 旀 惬 的 壹 量 义 比 如 inti; 者 float f; 者 其 他 有 效 的 壹 量 “ 又 的 昆 · 后 一 0 分 号 之 前 ， 您 可 以 唱 一 0 多 0 壹 量 是 可 的 ： 下 面 是 声 明 一 类 型 800ks ， 壹 量 六 book ： 300k5 t tle [ 52 ] ； autho 「 [ 52 ] ； subject[løø]; book d ； } b00
>
> ![示意图](../images/e1fb0cfe6a8d8523.png)<br>图片文字（OCR）：typedef 关 腱 字 下 面 是 一 种 管 望 的 义 纭 的 方 您 可 以 为 创 的 类 型 一 个 别 。 例 如 ： typedef } 800k5 「 300k5 t00 [ 52 ] ； sub 〕 已 匚 [ 122 ] ； 000k 1d ； 现 在 ， 您 可 以 直 底 甲 。 来 过 E 类 型 的 变 量 而 不 需 底 用 struct 关 字 ： 下 面 是 例 ： 300ks 800k1J 3D0k2 ；

#### Redis中每个对象都是一个 redisObject 结构

#### 字典、KV是什么(重点)

- 每个键值对都会有一个dictEntry

- (源码位置：dict.h)
  > ![示意图](../images/9023bfabca5c56b5.png)<br>图片文字（OCR）：4 46 47 48 50 51 52 54 56 57 58 59 52 #define DICT OK 9 #define DICT ERR 1 typede struct dictEntr void *key; VOid ut 亡 54 亡 u64 ． 冂 亡 64 亡 s64 ； doubLe d; struct dictEntry void *metadata[]; dictEntry; dictEntry 表 示 吊 表 节 的 结 构 。 存 放 了 void *key* 囗 void * va 恤 旨 针 。 *key$ä[ä String3 寸 盅， a 恤 e 訝 能 指 向 Strin 寸 也 能 指 向 集 台 类 型 的 寸 （ 比 如 List+ Hash + Set+ ZseB 寸 *) void *key* 囗 void * va 恤 旨 针 指 向 的 是 内 部 抽 象 的 Redis 对 象 ， Redis 中 的 每 个 对 都 由 redisObject 构 成 S m S OuCKet. An arbitrary number Of bytes (starting at a pointer-aligned address) Of size a S returned by dictType's dictEntryMetadataBytes().
  >
  > ![示意图](../images/6bdd72b00aaf0d15.png)<br>图片文字（OCR）：C:Wsers\zzB'\Desktop\redis-7.O.5\src\server.h - Sublime Text 仁 〔 F 〕 編 〔 E 〕 彦 到 S 〕 找 0 〕 苷 0.0 转 到 〔 G 〕 工 〔 T 〕 项 巨 凹 远 项 〔 N 〕 帮 助 〔 H 〕 859 851 852 853 854 855 856 857 858 859 typedef struct redisObj ect unsigned type ． 4 unsigned encoding: 4 unsigned Iru:LRU_BITS; 讠 亡 refcount ． void *ptr; LRU time (relative t0 global lru clock) 0 0 LFU data (least significant 8 bits frequency and most significant 15 b it s a 〔 〔 e S S time). 屁 芒 数 据 结 构 ： SDS\ 双 向 链 表 、 压 缩 列 表 、 吊 表 、 跳 表 、 整 数 集 台 等

- 重点：从dictEntry到RedisObject
  > ![示意图](../images/9023bfabca5c56b5.png)<br>图片文字（OCR）：4 46 47 48 50 51 52 54 56 57 58 59 52 #define DICT OK 9 #define DICT ERR 1 typede struct dictEntr void *key; VOid ut 亡 54 亡 u64 ． 冂 亡 64 亡 s64 ； doubLe d; struct dictEntry void *metadata[]; dictEntry; dictEntry 表 示 吊 表 节 的 结 构 。 存 放 了 void *key* 囗 void * va 恤 旨 针 。 *key$ä[ä String3 寸 盅， a 恤 e 訝 能 指 向 Strin 寸 也 能 指 向 集 台 类 型 的 寸 （ 比 如 List+ Hash + Set+ ZseB 寸 *) void *key* 囗 void * va 恤 旨 针 指 向 的 是 内 部 抽 象 的 Redis 对 象 ， Redis 中 的 每 个 对 都 由 redisObject 构 成 S m S OuCKet. An arbitrary number Of bytes (starting at a pointer-aligned address) Of size a S returned by dictType's dictEntryMetadataBytes().
  >
  > ![示意图](../images/6bdd72b00aaf0d15.png)<br>图片文字（OCR）：C:Wsers\zzB'\Desktop\redis-7.O.5\src\server.h - Sublime Text 仁 〔 F 〕 編 〔 E 〕 彦 到 S 〕 找 0 〕 苷 0.0 转 到 〔 G 〕 工 〔 T 〕 项 巨 凹 远 项 〔 N 〕 帮 助 〔 H 〕 859 851 852 853 854 855 856 857 858 859 typedef struct redisObj ect unsigned type ． 4 unsigned encoding: 4 unsigned Iru:LRU_BITS; 讠 亡 refcount ． void *ptr; LRU time (relative t0 global lru clock) 0 0 LFU data (least significant 8 bits frequency and most significant 15 b it s a 〔 〔 e S S time). 屁 芒 数 据 结 构 ： SDS\ 双 向 链 表 、 压 缩 列 表 、 吊 表 、 跳 表 、 整 数 集 台 等

#### 这些键值对是如何保存进Redis并进行读取操作，O(1)复杂度
> ![示意图](../images/9876babd1fdb9d84.png)<br>图片文字（OCR）：redisDb *redlsdb dictht dictEntry **table, redisDb dict *dict dict dictht ht[2] dictEntry vo *key Strlng unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, hash unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, RE D 《 S E N C 0 D 《 N G PAW(sdshr) RE D 《 S E N C 0 D 《 N G 胭 RE D 《 S E N C 0 D 《 N G 凵 NKED 凵 ST(list) RE D 《 S E N C 0 D 《 N G ZIP 凵 ST(ziplist) RE D 《 S E N C 0 D 《 N G HT(dict) RE D 《 S E N C 0 D 《 N G INTSET(intset) RE D 《 S E N C 0 D 《 N G SKI lST(sklplist)

#### redisObject +Redis数据类型+Redis 所有编码方式（底层实现）三者之间的关系
> ![示意图](../images/5a84169a10252658.png)<br>图片文字（OCR）：0 \ LJ 虻 丐 \ zzyj \ s 。 p\r is ． 705 rc\ 虻 n r 小 - Sublime T 巳 对 艾 仁 〔 F 〕 辑 〔 E 〕 ： 西 S 〕 找 0 〕 苷 (V) 转 到 〔 G 〕 工 〔 T 〕 项 巨 凹 苣 远 项 〔 N 〕 甚 助 〔 H 〕 850 851 852 853 854 855 856 857 858 859 typedef struct redisObj ect unsigned type ． 4 unsigned encoding: 4 unsigned Iru:LRU_BITS; 讠 亡 refcount; void *ptr; robj ； / * LRU time (relative t0 global lru clock) 0 0 * LFU data (least significant 8 bits frequency and most significant 15 bits a C C e S S time).![示意图](../images/da9a3625684a8fab.png)<br>图片文字（OCR）：redisObject REDIS_STRING 列 表 REDIS LIS 予 集 口 IS ZSET 哈 希 表 REDIS HASH DIS SET 整 数 REDIS ENCODING INT 字 符 串 REDIS ENCODING RAW 双 端 链 表 REDIS ENCODING LINKEDLIST 跳 跃 表 REDIS ENCODING SKIPLIST 压 缩 列 表 REDIS ENCODING ZIPLIST REDIS ENCODING HT 整 数 集 合 REDIS ENCODING INTSET

## 5大结构底层C语言源码分析

### 重点：redis数据类型与数据结构总纲图

#### 源码分析总体数据结构大纲

- SDS动态字符串

- 双向链表

- 压缩列表ziplist

- 哈希表hashtable

- 跳表skiplist

- 整数集合intset

- 快速列表quicklist

- 紧凑列表listpack

#### redis6.0.5
> redis6之前，老版本
>
> ![示意图](../images/aec99f6b7d4b2b36.png)<br>图片文字（OCR）：Redis 数 据 类 型 与 数 据 结 构 之 间 的 关 系 Hash 哈 希 表 List 双 端 链 表 压 缩 列 表 ZipList Sorted Set 跳 表 Set 哈 希 表 整 数 数 组 String 动 态 字 符 串

#### 2021.11.29号之后

#### redis7
> ![示意图](../images/099cca4866c947f8.png)<br>图片文字（OCR）：Redis 数 据 类 型 与 数 据 结 构 之 间 的 关 系 Hash 哈 希 表 listpack List quicklist redis7 版 本 2023 年 Sorted Set 跳 表 listpack Set 哈 希 表 整 数 数 组 String 动 态 字 符 串

#### 复习一下基础篇介绍的redis7新特性，看看数据结构

### 源码分析总体数据结构大纲

#### 程序员写代码时脑子底层思维
> ![示意图](../images/2d37ef127998a52c.png)<br>图片文字（OCR）：Client Redis @ O 内 存

- 上帝视角最右边编码如何来的
  > ![示意图](../images/69fa842875527e92.png)<br>图片文字（OCR）：redisDb *redlsdb lSt lSt lSt *SIOW og dict *pubsub channels list *pubsub patterns redisDb dict *dict dict dict *blocking keys dict *ready keys dict *watched keys int id long long avg dict dictwpe *type VO *private dictht ht[2] int rehashindex lnt lterators dictht dictEntry **table, size, sizemask, unsigned long used, dictEntry vo *key Strlng unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, hash unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, unsigned type 生 unsigned notused 乙 unsigned encoding 生 unsigned lru int refcount, 、 \0 *ptr, RE D 《 S E N C 0 D 《 N G PAW(sdshr) RE D 《 S E N C 0 D 《 N G 胭 RE D 《 S E N C 0 D 《 N G 凵 NKED 凵 ST(list) RE D 《 S E N C 0 D 《 N G ZIP 凵 ST(ziplist) RE D 《 S E N C 0 D 《 N G HT(dict) RE D 《 S E N C 0 D 《 N G INTSET(intset) RE D 《 S E N C 0 D 《 N G SKI lST(sklplist)

- redisObject操作底层定义来自哪里？
  > 笔记最下还有
  >
  > ![示意图](../images/3685578d87350cb2.png)<br>图片文字（OCR）：redisObject REDIS_STRING 列 表 REDIS LIS 予 集 口 IS ZSET 哈 希 表 REDIS HASH DIS SET 整 数 REDIS ENCODING INT 字 符 串 REDIS ENCODING RAW 双 端 链 表 REDIS ENCODING LINKEDLIST 跳 跃 表 REDIS ENCODING SKIPLIST 压 缩 列 表 REDIS ENCODING ZIPLIST REDIS ENCODING HT 整 数 集 合 REDIS ENCODING INTSET
  >
  > ![示意图](../images/2e0c75878602c43a.png)<br>图片文字（OCR）：C:\lJsers\zzyj\Deskto r 巳 引 s ． 7 5 rc\s 巳 。 旧 r 卜 一 Sublime Text 艾 仁 〔 F 〕 辑 〔 E 〕 ： 到 S 〕 0 〕 苷 (V) 转 〔 G 〕 工 〔 T 〕 项 巨 凹 苣 远 项 〔 N 〕 甚 助 〔 H 〕 825 827 828 829 830 831 832 833 834 835 836 837 838 839 849 8d1 842 843 84 845 846 847 848 849 850 851 852 853 854 855 856 / * Objects encoding. Some kind Of objects like Strings and Hashes C a n be * internally represented in multiple ways ． The 'encoding' field of the object is set tO 0 n e Of t h i s fields f00 this object. * / #define #define #define #define #define #define #define #define #define #define #define #define #define #define #define #define #define 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] LRU LRU LRU 08 ] 08 ] 08 ] ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING BITS 24 RAW 9 INT 1 HT 2 ZIPMAP 3 / * LINKEDLIST 4 ZIPLIST 5 / * INTSET 6 / * SKIPLIST 7 / EMBSTR 8 / * QUICKLIST 9 / STRENVI 19 / * LISTPACK 11 / aW * / ncoded a S integer * / ncoded a s hash table * / 0 longer used: old hash encoding. * / * No longer used: OId list encoding. * / 0 longer used: old list/hash/zset encoding. ncoded a S intset * / Encoded a s mbedded sds Encoded a s nCOded S Encoded a s C LOCK PIA)( ((I<&lt;LRU_BITS)-I) / * 卜 x C LOCK_RESOLUTION 1999 / * LRU clock skiplist * / string encoding * / linked list of listpacks * / radix tree Of listpacks * / a listpack * / 」 e of obj->lru * / m S * / / * GIobaI object n e ve 0 destroyed. SHARED REFCOUNT INT MA)( STATIC_REFCOUNT (INT 卜 泓 X 一 1 ） / * Object allocated in the stack. FIRST SPECIAL REFCOUNT 08 」 STATIC REFCOUNT typedef struct redisObj ect unsigned type ． 4 unsigned encoding: 4 unsigned Iru:LRU_BITS; 讠 亡 refcount; void *ptr; robj; / * LRU time (relative t0 global lru clock) 0 0 * LFU data (least significant 8 bits frequency and most significant 15 bits a C C e S S time).

### 从set hello world说起

#### 每个键值对都会有一个dictEntry
> set hello word为例，因为Redis是KV键值对的数据库，每个键值对都会有一个dictEntry(源码位置：dict.h)，
>
> 里面指向了key和value的指针，next 指向下一个 dictEntry。
>
> key 是字符串，但是 Redis 没有直接使用 C 的字符数组，而是存储在redis自定义的 SDS中。
>
> **value 既不是直接作为字符串存储，也不是直接存储在 SDS 中，而是存储在redisObject 中**。
>
> 实际上五种常用的数据类型的任何一种，都是通过 redisObject 来存储的。
>
> ![示意图](../images/405cb77de00daeb8.png)<br>图片文字（OCR）：46 47 48 50 51 52 54 56 57 58 59 69 typede struct dictEntry { 讠 d *key; ut 亡 54 亡 u64 ； 亡 64 亡 s64 ； doubLe d; struct dictEntry *next• } dictEntry;   ![示意图](../images/cbb1b8b092f61585.png)<br>图片文字（OCR）：dictEntry v010 ． 0VOid• key val ostruct dictEnt r ． next "hello" unsigned type(string) "world" void* tr

#### 看看类型

- type  键

#### 看看编码

- object encoding hello

### redisObjec结构的作用
> 为了便于操作，Redis采用redisObjec结构来统一五种不同的数据类型，这样所有的数据类型就都可以以相同的形式在函数间传递而不用使用特定的类型结构。同时，为了识别不同的数据类型，redisObjec中定义了type和encoding字段对不同的数据类型加以区别。简单地说，redisObjec就是string、hash、list、set、zset的父类，可以在函数间传递时隐藏具体的类型信息，所以作者抽象了redisObjec结构来到达同样的目的。
>
> ![示意图](../images/dea625fe70d98a26.png)<br>图片文字（OCR）：850 851 852 853 854 855 856 857 858 859 typedef struct redisObj ect { unsigned type ． 4 unsigned encoding: 4 unsigned Iru:LRU_BITS; 讠 亡 refcount; void *ptr; } robj ；![示意图](../images/2200383de7d31e56.png)<br>图片文字（OCR）：unsngned 巧 棋 」 ； 严 对 象 的 类 型 ， 包 扌 OBJ STRING. OBJ_LIST 、 OBJ HASH 、 OBJ_SET 、 OBJ_ZSET ， unsigned “ c 。 山 生 严 具 体 的 数 据 啕 ， unsigned lruLRU BITS ， 严 24 位 ， 对 象 最 后 一 次 被 命 令 程 序 访 问 的 时 间 ， 与 内 存 回 收 有 关 前 refcount ， 严 引 用 计 数 。 当 refcount 为 0 的 时 候 ， 表 示 该 对 象 己 经 小 被 任 伺 对 象 引 用 ， 则 可 以 进 行 垃 圾 回 收 了 *ptr; 严 指 向 对 象 实 际 的 数 据 结 构 ，

#### RedisObject各字段的含义
> ![示意图](../images/59a084c0f51e0b65.png)<br>图片文字（OCR）：h05t5 #define / * Global obje( 08 ] SHARED REFCOUNT INT MA)( #define OBJ_STATIC_REFCOUNT (INT 卜 泓 X 一 1 ） / * Object a110( #define 08 ] FIRST SPECIAL REFCOUNT 08 」 STATIC REFCOUNT typedef struct redisObj ect { unsigned type ． 4 unsigned encoding: 4 unsigned Iru:LRU_BITS; / * LRU time (relative tO glc * LFU data (least significi and most significant 15 讠 亡 refcount; void *ptr; } robj ；![示意图](../images/76ab134b5524fdbf.png)<br>图片文字（OCR）：RedisObject type:4 encoding:4 Lru:LRU bits i nt refcount VOid * t r 当 前 亻 自 对 象 的 数 据 类 型 当 前 值 对 象 庑 层 存 储 的 编 码 类 型 采 用 LRU 筻 法 滔 除 内 存 中 的 对 记 录 对 弓 次 数 指 向 真 正 的 底 层 数 据 结 构 的 指 针
>
> 1 4位的type表示具体的数据类型
>
> 2 4位的encoding表示该类型的物理编码方式见下表，同一种数据类型可能有不同的编码方式。
>
> (比如String就提供了3种:int embstr raw)
>
> ![示意图](../images/9c8ccb38e515dfbc.png)<br>图片文字（OCR）：598v 599 609 601 602 603 604 695 606 607 608 699 610 611 / * Objects encoding. Some kind Of objects like Strings and Hashes C a n be * internally represented in multiple ways ． The 'encoding' field of the object is set tO 0 n e Of t h i s fields f00 this object. * / #define #define #define #define #define #define #define #define #define #define #define 8 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] 08 ] ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING ENCODING RA 9 INT 1 HT 2 ZIPMAP 3 / * LINKEDLIST 4 ZIPLIST 5 / * INTSET 6 / * Raw representation * / Encoded a S integer * / Encoded a s hash table * / Encoded a S zipmap * / / * No longer used: OId list encoding. Encoded a S ziplist * / Encoded a S intset * / SKIPLIST 7 / * Encoded a S EMBSTR 8 / * Embedded sds QUICKLIST 9 / * Encoded a S STRENVI 19 / * Encoded a S a skiplist * / string encoding * / linked list of ziplists * / radix tree Of listpacks * /
>
> 3 lru字段表示当内存超限时采用LRU算法清除内存中的对象。
>
> 4 refcount表示对象的引用计数。
>
> 5 ptr指针指向真正的底层数据结构的指针。

#### 案例

- set age 17
  > set age 17
  >
  > ![示意图](../images/aa9f60b583e63846.png)<br>图片文字（OCR）：RedisObject type: (strmg) encoding:int Lru refcount void *ptr( 数 字 ）
  >
  > | type | 类型 |
  > | --- | --- |
  > | encoding | 编码，此处是数字类型 |
  > | lru | 最近被访问的时间 |
  > | refcount | 等于1，表示当前对象被引用的次数 |
  > | ptr | value值是多少，当前就是17 |

### 经典5大数据结构解析

#### 各个类型的数据结构的编码映射和定义
> ![示意图](../images/0258308c1d50200f.png)<br>图片文字（OCR）：927 928 929 930 931 932 933 934 935 936 937 938 939 940 941 ObJect.C char *strEncoding(int encoding) { switch (encoding) { C S C S C S C S C S C S C S C S C S 08 」 08 」 08 」 08 」 08 」 08 」 08 」 08 」 08 」 ENCODING RAW: ENCODING INT: return "hashtable" ENCODING HT: return quicklist " ENCODING QUICKLIST ： r 、 etur 、 n "listpack ENCODING LISTPACK: “ lntset “ ENCODING INTSET: return 'skiplist " ENCODING SKIPLIST: r 、 etur 、 n ENCODING EMBSTR ： ENCODING STRENVI: default

#### Debug Object key

- 再看一次set age 17
  > set age 17
  >
  > ![示意图](../images/aa9f60b583e63846.png)<br>图片文字（OCR）：RedisObject type: (strmg) encoding:int Lru refcount void *ptr( 数 字 ）
  >
  > | type | 类型 |
  > | --- | --- |
  > | encoding | 编码，此处是数字类型 |
  > | lru | 最近被访问的时间 |
  > | refcount | 等于1，表示当前对象被引用的次数 |
  > | ptr | value值是多少，当前就是17 |

- 上述解读

  - 命令
    > ![示意图](../images/26a4bacdb4e9d076.png)<br>图片文字（OCR）：Redis Debug Object ． ， 是 一 · 个 命 《 redis Debug Object 品 基 苓 i 氵 去 如 下 。 它 不 应 愤 客 产 所 原 甲 ． 「 已 0 二 5 127 。 2 。 2 。 1 ： 5379 > DE8LJG 08JECT k 已 舅 可 用 版 本 返 回 值 兰 keyä-ä 时 返 回 苒 关 启 0 ： 兰 key 不 存 在 时 返 回 一 个 错 误 ：

  - 案例

    - 开启前
      > ![示意图](../images/1a5e6224ec020a56.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > get k1 127 ． 0 ． 0 ． 七 6379 > DEBUG ob •ect k1 （ error) ERR DEBUG command not allowed. If the enable- debu therwise you need tO set this option in e COn lgura 10n 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > confi et enable- e- e u 127 ． 0 ． 0 ． 七 6379 > 0 127 ． 0 ． 0 ． 1 ： 6379 > _ command 0 tion S set tO "local" you can run from a IocaI connection, 0 1 e, an e server. 1 〕 2 ena

    - 开启后
      > ![示意图](../images/7700115e3ca101e5.png)<br>图片文字（OCR）：131 # 132 # enable- protected- configs no 133 # enable _ debu _ command no enable- debu _ command local 134 135 ena e- mo u e- comman no 136
      >
      > Value at: 内存地址
      >
      > refcount: 引用次数
      >
      > encoding: 物理编码类型
      >
      > serializedlength: 序列化后的长度（注意这里的长度是序列化后的长度，保存为rdb文件时使用了该算法，不是真正存贮在内存的大小),会对字串做一些可能的压缩以便底层优化
      >
      > lru：记录最近使用时间戳
      >
      > lru_seconds_idle：空闲时间
      >
      > ![示意图](../images/2ba9cdcebd06d0b9.png)<br>图片文字（OCR）：[ rootazyy 、 ] # redis- server /myredis/redis7. conf [ rootazyy 、 ] # redis- cli 一 a 111111 Warning: Using a password with 127 ． 0 ． 0 ． 七 6379 > 0 ． 1 ： 6379 > get k1 127 ． 0 ． 0 ． 七 6379 > DEBUG object k1 127 ． 0 ． Value 127 ． 0 ． 一 u' option on the command line interface may not be safe. at: 0X7fa040e56fa0 refcount: 1 encoding: embstr serializedlength: 3 lru: 14189758 1 ru seconds idle: 5 > ge 0 ． 1 ： 6379 > DEBUG object k1 Value at: 0X7fa040e56fa0 refcount: 1 encoding: embst r serializedlength: 3 lru: 14189832 1 ru seconds idle: 1 0 127 ． 0 ． 0 ． 七 6379 >
      >
      > <br>
      >
      > <br>

#### String数据结构介绍

- 3大物理编码方式

  - RedisObject内部对应3大物理编码
    > ![示意图](../images/de2ac6cdc02191ef.png)<br>图片文字（OCR）：RedisObject type:4 encoding:4 Lru:LRU bits i nt refcount VOid * t r 当 前 亻 自 对 象 的 数 据 类 型 当 前 值 对 象 庑 层 存 储 的 编 码 类 型 采 用 LRU 筻 法 滔 除 内 存 中 的 对 记 录 对 弓 次 数 指 向 真 正 的 底 层 数 据 结 构 的 指 针![示意图](../images/2200383de7d31e56.png)<br>图片文字（OCR）：unsngned 巧 棋 」 ； 严 对 象 的 类 型 ， 包 扌 OBJ STRING. OBJ_LIST 、 OBJ HASH 、 OBJ_SET 、 OBJ_ZSET ， unsigned “ c 。 山 生 严 具 体 的 数 据 啕 ， unsigned lruLRU BITS ， 严 24 位 ， 对 象 最 后 一 次 被 命 令 程 序 访 问 的 时 间 ， 与 内 存 回 收 有 关 前 refcount ， 严 引 用 计 数 。 当 refcount 为 0 的 时 候 ， 表 示 该 对 象 己 经 小 被 任 伺 对 象 引 用 ， 则 可 以 进 行 垃 圾 回 收 了 *ptr; 严 指 向 对 象 实 际 的 数 据 结 构 ，

  - int

    - 保存long 型(长整型)的64位(8个字节)有符号整数

    - 9223372036854775807

      - （无标题主题）　![主题图片](../images/92d89b535934d30a.png)

    - 上面数字最多19位

    - 补充

      - 只有整数才会使用 int，如果是浮点数， Redis 内部其实先将浮点数转化为字符串值，然后再保存。

  - embstr

    - 代表 embstr 格式的 SDS(Simple Dynamic String 简单动态字符串),保存长度小于44字节的字符串

    - EMBSTR 顾名思义即：embedded string，表示嵌入式的String

  - raw

    - 保存长度大于44字节的字符串

- 3大物理编码案例

  - 案例测试
    > ![示意图](../images/51271c84b3eb7341.png)<br>图片文字（OCR）：127 ． O. O. 1 ： 6379 > OK ， lnt" 127 ． O O OK ， lnt" 127 ． O O OK 127 ． O O 1 1 1 1 1 6379 > 6 6379 > 63 6379 > 63 6379 > 37 23 甬 数 字 set k1 object encoding k1 set k1 23456789123456789 encoding k1 长 ， 过 小 于 20 的 数 0 Ject set k1 Ject set k1 Ject set k1 Ject 2 5678912345678911 encoding k1 ， embstr" 127 ． 0 0 OK 127 ． O O ， embstr" OK ， embstr" bc 甬 字 符 串 encoding k1 长 度 大 于 等 于 20 长 ， 过 小 于 4 羽 勺 字 aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa encoding k1
    >
    > ![示意图](../images/b0a6e3c0068b366e.png)<br>图片文字（OCR）：127 ． O. O. 1 ： 6379 > OK 127 ． 0 127 ． 0 0 0 1 1 ： 6379 > set k1 Ject 0 aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa 长 度 大 于 的 字 符 串 encoding k1

  - C语言中字符串的展现
    > 假如现在展现一个字符串:Redis
    >
    > ![示意图](../images/beebc7823ac60193.png)<br>图片文字（OCR）：C 语 言 中 字 符 串 展 示
    >
    > ![示意图](../images/ec404a92def52cdf.png)<br>图片文字（OCR）：46 47 48 49 50 51 52 54 56 59 typede struct dictEntry { void *key; uint64 t u64 ； 冂 亡 64 亡 s64; double d; struct 1ctEntry votd } dictEntry; next• VOidS v01d• struct dictEntry dictEntr key vat ． next " h 刨 0 “ unsigned type(string) V01a• tr "world" sds
    >
    > **Redis没有直接复用C语言的字符串，而是****新建了属于自己的结构-----SDS**
    >
    > **在Redis数据库里，包含字符串值的键值对都是由SDS实现的(Redis中所有的键都是由字符串对象实现的即底层是由SDS实现，Redis中所有的值对象中包含的字符串对象底层也是由SDS实现)。**
    >
    > ![示意图](../images/49b14eb5383f4c03.png)<br>图片文字（OCR）：buf[ ] 存 储 际 内 容

  - SDS简单动态字符串

    - sds.h源码分析
      > ![示意图](../images/1d86e0d7be194a6e.png)<br>图片文字（OCR）：43 45 46 47 48 50 51 52 54 56 57 58 59 63 66 68 69 typedef char *sds• / * Note: sdshdr5 is n e ve 0 used, just a C C e S S the flags byte directly. * However is here tO document the la out Of type 5 SDS strings. struct attribute （ (_packed_) ） sdshdr5 unsigned char flags; / * 3 lsb 0 ype, and 5 msb of string length * / char buf[]; struct attribute （ (_packed_) ） sdshdr8 { u 讠 亡 8 亡 len; / * used * / u 讠 亡 8 亡 alloc; / * exclL 」 ding the header and null unsigned char flags; / * 3 lsb of type, 5 unused char buf[]; struct attribute （ (_packed_) ） sdshdr 、 15 u 讠 亡 16 亡 len; / * used * / bits * / u 讠 6 亡 alloc ； / * exclL 」 ding the header and null terminator * / unsigned char flags; / * 3 lsb of type, 5 unused bits * / char buf[]; struct attribute （ (_packed_) ） sdshdr32 { u 讠 亡 32 亡 len; / * used * / u 讠 亡 32 亡 alloc ； / * exclL 」 ding the header and null terminator * / unsigned char flags; / * 3 lsb of type, 5 unused bits * / char buf[]; struct attribute （ (_packed_) ） sdshdr 、 64 { u 讠 亡 54 亡 len; / * used * / u 讠 亡 54 亡 alloc ； / * exclL 」 ding the header and null terminator * / unsigned char flags; / * 3 lsb of type, 5 unused bits * / char buf[]; Ien a110c flags buf[] 字 符 串 长 度 分 配 的 空 间 长 度 sds 类 型 字 节 数 组

    - 说明
      > ![示意图](../images/0eee88684d967528.png)<br>图片文字（OCR）：、 一 个 字 苻 到 大 为 512 MB SDS int len int alloc char flags char buf[l 由 崆 制![示意图](../images/82bdffabd36bded9.png)<br>图片文字（OCR）：严 sds.h 吖 如 还 t —attribute— （ (. 一 ed 一 月 h 山 8 { uint8_tlen ， 严 当 前 字 符 数 组 的 长 度 ， uint8 talloc 严 当 前 字 符 数 组 总 共 分 配 的 内 存 大 小 ， tmsrgned char flags, 严 当 前 字 符 数 组 的 属 性 、 用 来 标 识 到 底 是 s h 击 8 还 是 sd 」 庸 16 等 ， char butll; 严 字 符 串 真 正 的 值 * /
      >
      > | Redis中字符串的实现,SDS有多种结构（sds.h）：sdshdr5、(2^5=32byte)sdshdr8、(2 ^ 8=256byte)sdshdr16、(2 ^ 16=65536byte=64KB)sdshdr32、 (2 ^ 32byte=4GB)sdshdr64，2的64次方byte＝17179869184G用于存储不同的长度的字符串。 len 表示 SDS 的长度，使我们在获取字符串长度的时候可以在 O(1)情况下拿到，而不是像 C 那样需要遍历一遍字符串。 alloc 可以用来计算 free 就是字符串已经分配的未使用的空间，有了这个值就可以引入预分配空间的算法了，而不用去考虑内存分配的问题。 buf 表示字符串数组，真存数据的。 |
      > | --- |
      >
      > ![示意图](../images/d12c6b78be200d26.png)<br>图片文字（OCR）：43 45 typedef char *sds; ／ Note: sdshdr5 is n e v e r used, we just a 匚 匚 e s s the flags byte directly. 0 到 V 工 S 0 0 匚 ((_packed_)) 47 struct attribute unsigned h 尸 flags ； / * 3 1sb 0 h 尸 buf[]; 59 ((_packed_)) 51v struct attribute uint8 亡 1en• ／ used ／ uint8 亡 a110c• ／ * excluding the unsigned h 尸 flags ； ／ 3 1sb 0 h 尸 buf[]; 55 ((_packed_)) 57v struct attribute u 讠 n 亡 ] 5 亡 1en• ／ used ／ u 讠 n 亡 ] 5 亡 a110c• ／ * excluding th unsigned h 尸 flags ； / * 3 1sb 0 h 尸 buf[]; ((_packed_)) 63v struct attribute u 讠 n 亡 32 亡 1en• ／ used ／ u 讠 n 亡 32 亡 a110c• ／ * excluding th unsigned h 尸 flags ； / * 3 1sb 0 h 尸 buf[]; ((_packed_)) 69v struct attribute YPe sdshdr5 type, a d 5 msb of string length ／ sdshdr8 header a d nu11 terminator ／ type, 5 unused bits ／ sdshdr16 { header nd nu11 terminator * / type, 5 unused bits ／ sdshdr32 { header nd nu11 terminator * / type, 5 unused bits ／ sdshdr64 { 79 u 讠 n 亡 54 亡 1en• ／ used ／ uint64 亡 a110c• ／ * excluding the header and nu11 terminator * / unsigned h 尸 flags ； / * 3 1sb of type, 5 unused bits ／ h 尸 buf[];

    - 官网

      - https://github.com/antirez/sds

  - Redis为什么重新设计一个 SDS 数据结构？
    > ![示意图](../images/feeffefb656145ad.png)<br>图片文字（OCR）：C 语 言 中 字 符 串 展 示
    >
    > C语言没有Java里面的String类型，只能是靠自己的char[]来实现，字符串在 C 语言中的存储方式，想要获取 「Redis」的长度，需要从头开始遍历，直到遇到 '\0' 为止。所以，Redis 没有直接使用 C 语言传统的字符串标识，而是自己构建了一种名为简单动态字符串 SDS（simple dynamic string）的抽象类型，并将 SDS 作为 Redis 的默认字符串。
    >
    > ![示意图](../images/ba687853222a2620.png)<br>图片文字（OCR）：51 52 54 56 57 58 59 63 66 68 struct attribute （ (_packed_) ） sdshdr8 { u 讠 亡 8 亡 len; / * used * / u 讠 亡 8 亡 alloc; / * exclL 」 ding the header and null terminator * / unsigned char flags; / * 3 lsb of type, 5 unused bits * / char buf[]; struct attribute （ (_packed_) ） sdshdr 、 15 { u 讠 亡 16 亡 len; / * used * / u 讠 6 亡 alloc ； / * exclL 」 ding the header and null terminator * / unsigned char flags; / * 3 lsb of type, 5 unused bits * / char buf[]; struct attribute （ (_packed_) ） sdshdr32 { u 讠 亡 32 亡 len; / * used * / u 讠 亡 32 亡 alloc ； / * exclL 」 ding the header and null terminator * / unsigned char flags; / * 3 lsb of type, 5 unused bits * / char buf[];
    >
    > |  | C语言 | SDS |
    > | --- | --- | --- |
    > | **字符串长度处理** | 需要从头开始遍历，直到遇到 '\0' 为止，时间复杂度O(N) | 记录当前字符串的长度，直接读取即可，时间复杂度 O(1) |
    > | **内存重新分配** | 分配内存空间超过后，会导致数组下标越级或者内存分配溢出 | 空间预分配SDS 修改后，len 长度小于 1M，那么将会额外分配与 len 相同长度的未使用空间。如果修改后长度大于 1M，那么将分配1M的使用空间。惰性空间释放有空间分配对应的就有空间释放。SDS 缩短时并不会回收多余的内存空间，而是使用 free 字段将多出来的空间记录下来。如果后续有变更操作，直接使用 free 中记录的空间，减少了内存的分配。 |
    > | **二进制安全** | 二进制数据并不是规则的字符串格式，可能会包含一些特殊的字符，比如 '\0' 等。前面提到过，C中字符串遇到 '\0' 会结束，那 '\0' 之后的数据就读取不上了 | 根据 len 长度来判断字符串结束的，二进制安全的问题就解决了 |

  - 源码分析

    - 用户API

      - set k1 v1底层发生了什么？调用关系
        > ![示意图](../images/ebd3548f43044081.png)<br>图片文字（OCR）：《 《 〔 \Users \ D 巳 s 0 \ r 巳 引 s ． 7 ℃ 5\src\t strin ℃ ． 孬 〔 E 〕 到 S 〕 找 0 〕 苷 (V) 转 〔 G 〕 t stnng.c ublime T 对 工 〔 T 〕 项 巨 凹 苣 远 项 〔 N 〕 甚 助 〔 H 〕 284 285 286 287 288 289 290 291 292 293 294 295 296 297 298 / * S ET key 」 e CNX] CXX] CKEEPTTL] CGET] [ EX &lt;seconds>] [ PX &lt;milliseconds>] conds-timestamp>] CPXAT &lt;milliseconds-timestamp>] * / void setCommand client (c) { robJ *expit 、 e NULL 亡 un1t = UNIT SECONDS ； 讠 亡 flags = 08 」 NO_FLAGS• if （ pat 、 seExtendedStringArgumentsOrRepIy( c, &flags, &unit, &expit 、 e, C 泓 「 捐 SET) tr b •ectEncodin c 一 > 引 、 2 2 setGenericCommand c,flags,c->at 、 gv[1]丿C一〉引 、 gv[2],expit 、 e,unit,NLJLL NULL);

    - 3大物理编码方式
      > <br>
      >
      > ![示意图](../images/0923bbf8201f979d.png)<br>图片文字（OCR）：127 ． O. O. 1 ： 6379 > OK " lnt" 127 ． O. O. 1 ： 6379 > OK 127 ． O O 1 79 > 1 ． 6379 > 123 object encoding k3 9 > object encoding k3 set k3 abcdefghijklmnopqrstuvwxyzabcdeffasdffsdaadsx 9 > object encoding k3 set k3 S t k3 abc ， embstr" 127 ． 0 0 OK 127 0 0

      - INT 编码格式

        - （无标题主题）　![主题图片](../images/e1cc8c6614b1e122.png)

        - set k1 123
          > 命令示例： set k1 123
          >
          > 当字符串键值的内容可以用一个64位有符号整形来表示时，Redis会将键值转化为long型来进行存储，此时即对应 OBJ_ENCODING_INT 编码类型。内部的内存结构表示如下:
          >
          > ![示意图](../images/c29f1359ffebc9d7.png)<br>图片文字（OCR）：type (REDIS_STRING) encoding (OBJ_ENCODING_INT) refcount ptr( 123 ）
          >
          > | Redis 启动时会预先建立 10000 个分别存储 0~9999 的 redisObject 变量作为共享对象，这就意味着如果 set字符串的键值在 0~10000 之间的话，则可以 **直接指向共享对象 而不需要再建立新对象，此时键值不占空间！**set k1 123set k2 123 |
          > | --- |
          >
          > ![示意图](../images/ae0aa810654f14e0.png)<br>图片文字（OCR）：亠 亠 (REDIS_STRING) encoding (OBJ_ENCODING_INT) refcount ptr( 100 ）
          >
          > redis源代码：server.h,笔记下面还有
          >
          > ![示意图](../images/c558ad032087aad8.png)<br>图片文字（OCR）：C:\Users\zzyj\Deskt0 r 巳 引 s ． 7 5 src server 卜 - Sublime T 艾 仁 〔 F 〕 辑 〔 E 〕 ： 到 S 〕 0 〕 苷 (V) 转 〔 G 〕 #define OB 」 SHARED INTEGERS 111 工 〔 T 〕 项 § 凹 19999 苣 远 项 〔 N 〕 甚 助 〔 H 〕
          >
          > redis6源代码：object.c笔记下面还有
          >
          > ![示意图](../images/0c68f08e75517c94.png)<br>图片文字（OCR）：460 461 462 463 464 465 466 467 468 469 470 471 472 473 474 475 476 477 478 479 480 481 482 483 484 485 486 487 488 489 / * Check i+ we 〔 a n represent t h i s string a S a long integer. * Note t at we a 0 e S u 0 e t at a strlng arger t a n 22 C a 0 S 1 S not representable a S a 32 n 0 0 64 bit integer. len sdslen(s) ； 字 符 畢 长 度 小 于 等 于 20 目 字 符 畢 ong 类 。 功 len < = & & string21(s,1en,&va1ue) { 1 S 0 JeC 1 S C 0 S [ 0 S S 0 0 OO 〕 〔 [ ． Note that we avoid using shared integers when maxmemory is used because every object needs tO have a private LRU field f00 the LRU algorithm to 到 00k well. * / !(server.maxmemory_policy & MAXMEMORY_FLAG 「 SHARED INTEGERS)) & & value 〉 = 9 & & value < 08 」 SHARED INTEGERS) dect 、 RefCount(o); incrRefCount(shat 、 ed 。 integers ； shat 、 ed 。 integers [value]; (o->encoding = OBJ_ENCODING RAW) { sdsfree o 一 〉 tr o->encoding = OBJ_ENCODING INT; (void*) value, o->ptr ma memo § 在 1 開 開 以 内 ， 直 接 便 共 旱 象 值 e 1 s e if (o->encoding = OBJ_ENCODING_EMBSTR) { decrRefCount(0); return createStringObj ectFromLongLongForVaIue (value ） ；
          >
          > redis7源代码：object.c笔记下面还有
          >
          > ![示意图](../images/f5d2f53410de2057.png)<br>图片文字（OCR）：692 693 604 695 606 607 608 609 610 611 612 613 614 615 616 617 618 619 620 621 622 623 624 625 626 627 628 629 630 631 632 ObJect.C * tO enCOde Ob 00de0 tO S Ve * / robj *tryObjectEncoding(robj * 0 ） { SdS S o->ptr; / * make S u 0 e this is a string object, the only type encode in this function. Other types u S e encoded memory efficient representations but a 0 e handled by the commands implementing * the type. serverAssertWithInfo(NLJLL,o,o->type = 08 」 一 STRI 「 拓 ） ； if bJe t ry some specialized encoding only f00 objects that a 0 e RAbJ 00 EMBSTR encoded, in other 到 ords objects that a 0 e still in represented by a n actually array Of chars. （ ！ sdsEncodedObject(0)) It not safe tO encode shared objects: shared objects C a n be shared everywhere in the "object space" Of Redis and may end in places where they a 0 e not handled. bJe handle them only a S values in the keyspace. (o->refcount 〉 1 ） return Check if we C a n represent this string a S a long integer. Note that we a 0 e S u 0 e that a string larger than 22 chars is not representable a S a 32 n 0 0 64 bit integer. len sdslen(s); (len < = & & str 、 ing21(s,1en,&va1ue)) { / * This object is encodable a S a long. Try tO u S e a shared object. * Note that we avoid using shared integers when maxmemory is used * because every object needs tO have a private LRU field f00 the LRU * algorithm to 到 00k well. * /
          >
          > ![示意图](../images/331c0a15e1ae8e07.png)<br>图片文字（OCR）：ObJect.C 523 524 525 525 527 528v 529v 539 531 532 533v 534 535 535 537v 538 539 541 542 543 545 545 547 548 549 559 551 552 Check if we 匚 a n represent this string a s a long integer. Note that we a r e s u r e that a string larger than 29 chars is not representable a s a 32 n 0 r 54 bit integer. (len < = 29 & & string21(s,1en,&va1ue)) { 工 S 0 工 S 匚 0 S T tO S Note that we avoid using shared integers when maxmemory is used because every object needs to have a private LRU field fo r the LRU algorithm t0 work we11. ／ S 。 !(set 、 vet 、 .maxmemory policy & MAXMEMORY FLAG NO SHARED INTEGERS) ） & & value > = & & value < OB 」 SHARED INTEGERS decrRefCount(o) ； incrRefCount(shat 、 ed 。 integer 、 s [value]) , shared 。 、 sCva1ue] ； （ 0 >encoding OBJ_ENCODING R 众 闪 ） { sdsfree(o >ptr 、 ）； o->encoding = OBJ_ENCODING INT• 0 一 > tr （ 0 >encoding OBJ_ENCODING EMBSTR) { e1se if decrRefCount(o) ； r 、 etur 、 n cr 、 eateStr 、 ingObj ectFromLongLongForVa1ue (value ） ；

      - EMBSTR编码格式

        - （无标题主题）　![主题图片](../images/f43f4cb6f9ab315b.png)

        - set k1 abc
          > redis源代码：object.c
          >
          > ![示意图](../images/2b1876713ae65eaf.png)<br>图片文字（OCR）：118 #define 08 」 ENCODING EMBSTR SIZE LIMIT 44 o->encoding = OBJ_ENCODING INT• 4S 匕 481 482 483 484 485 486 487 488 489 490 491 492 493 494 495 496 497 498 499 509 (void*) value, o->ptr else if (o->encoding = 08 」 E decrRefCount(0); ING_EMBSTR) { If the r 、 etur 、 n createStringObjectF omLongLongForVaIue (value ） ； string is small and i still RAbJ encoded, t ry the EMBSTR encoding whi 0 0 In this representation the bject and the SDS string a 0 e allocated miSSeS. (len < = BJ_ENCODING_EMB R_SIZE_LIMI ） { (o—>encodin = 08 」 ENCODING EMBSTR emb = createEmbeddedStringObject(s,sdslen(s)); OUn 0 emb;
          >
          > | 对于长度小于 44的字符串，Redis 对键值采用OBJ_ENCODING_EMBSTR 方式，EMBSTR 顾名思义即：embedded string，表示嵌入式的String。从内存结构上来讲 即字符串 sds结构体与其对应的 redisObject 对象分配在同一块连续的内存空间，字符串sds嵌入在redisObject对象之中一样。 |
          > | --- |
          >
          > ![示意图](../images/92174a7218b22ade.png)<br>图片文字（OCR）：81 86 90 91 94 96 98 109 101 102 103 104 195 106 197 108 109 1 1 2 / * Create a string object with encoding OBJ_ENC 〔 )DING EMBSTR , that is a n object where the sds string is actually a n unmodifiable string * allocated in the s a m e chunk a s the object itself. * / robj *createEmbeddedStringObject const char *ptr, size 亡 len) { robj * 0 zmalloc(sizeof (robj)+ sizeof(struct sdshdr8)+1en+1); struct sdshdr8 *sh o->type = 08 」 STRING; o->encoding = OBJ_ENCODING_EMBSTR; 0 一 > tr = sh+1 0 一 >refcount 1 （ server ． maxmemory_policy & MAXMEMORY_FLAG LFU) { O—>IPU O—>IPU （ LFUGetTimeInMinutes （ ） < < 8 ） 》 LFU INIT VAL; = LRU_CLOCK(); sh—>len len; sh->alloc len; sh 一 >flags = SDS TYPE_8; (ptr = SDS NOINIT) sh->buf[len] else if (ptr) { memcpy( sh ->buf, ptr, len); sh->buf[len] memset （ sh ->buf, 1en+1);
          >
          > ![示意图](../images/d127f367d8478da1.png)<br>图片文字（OCR）：111 112v 113 114 115 116 117 118 119v 120 121 122 123 124 Create a string object with EMBSTR encoding if it is smaller than OBJ_ENC 〔 )DING_EMBSTR_SIZE_LIMIT, otherwise the RAbJ encoding is The current limit Of is chosen S 0 that the biggest string object 0 the 64 byte a 0 e n a Of jemalloc. #define 08 ] ENCODING EMBSTR SIZE LIMIT 44 〔 on S C ar p r, size 亡 len) { 」 C 01 Jec (len < = 08 」 ENCODING EMBSTR SIZE LIMIT return createEmbeddedStringObject(ptr,Ien); return createRawStringObject(ptr, len);

          - 进一步createEmbeddedStringObject方法
            > <br>
            >
            > redis源代码：object.c
            >
            > ![示意图](../images/7d52c3c4f9d9f508.png)<br>图片文字（OCR）：81 86 90 91 94 96 98 109 101 102 103 104 195 106 197 108 109 1 1 2 / * Create a string object with encoding OBJ_ENC 〔 )DING EMBSTR , that is a n object where the sds string is actually a n unmodifiable string * allocated in the s a m e chunk a s the object itself. * / robj *createEmbeddedStringObject const char *ptr, size 亡 len) { robj * 0 zmalloc(sizeof (robj)+ sizeof(struct sdshdr8)+1en+1); struct sdshdr8 *sh o->type = 08 」 STRING; o->encoding = OBJ_ENCODING_EMBSTR; 0 一 > tr = sh+1 0 一 >refcount 1 （ server ． maxmemory_policy & MAXMEMORY_FLAG LFU) { O—>IPU O—>IPU （ LFUGetTimeInMinutes （ ） < < 8 ） 》 LFU INIT VAL; = LRU_CLOCK(); sh—>len len; sh->alloc len; sh 一 >flags = SDS TYPE_8; (ptr = SDS NOINIT) sh->buf[len] else if (ptr) { memcpy( sh ->buf, ptr, len); sh->buf[len] memset （ sh ->buf, 1en+1);![示意图](../images/a287ae1ea82b8589.png)<br>图片文字（OCR）：（ REDIS_STRIN6) encoding (OBJ_ENCODING_EMBSTR) refcount ptr 0 № c flags bufC'abc")

      - RAW 编码格式

        - （无标题主题）　![主题图片](../images/24ae6bcec6654af4.png)

        - set k1 大于44长度的一个字符串,随便写
          > ![示意图](../images/6b61ee4c00af7e72.png)<br>图片文字（OCR）：111 112v 113 114 115 116 117 118 119v 120 121 122 123 124 Create a string object with EMBSTR encoding if it is smaller than OBJ_ENC 〔 )DING_EMBSTR_SIZE_LIMIT, otherwise the RAbJ encoding is The current limit Of is chosen S 0 that the biggest string object 0 the 64 byte a 0 e n a Of jemalloc. #define 08 ] ENCODING EMBSTR SIZE LIMIT 44 〔 on S C ar p r, size 亡 len) { 」 C 01 Jec (len < = 08 」 ENCODING EMBSTR SIZE LIMIT return createEmbeddedStringObject(ptr,Ien); return createRawStringObject(ptr, len);
          >
          > 当字符串的键值为长度大于44的超长字符串时，Redis 则会将键值的内部编码方式改为OBJ_ENCODING_RAW格式，这与OBJ_ENCODING_EMBSTR编码方式的不同之处在于，此时动态字符串sds的内存与其依赖的redisObject的内存不再连续了
          >
          > ![示意图](../images/45bfeec3e196a23f.png)<br>图片文字（OCR）：(REDIS_STRING) encoding (OBJ_ENCODING_RAW) sds refcount 0 № c p 123 ） 到 09s bufC'abcdef9h 刂 kl. ..")

      - 明明没有超过阈值，为什么变成 raw 了
        > ![示意图](../images/3c8fc5c25a4c9a2f.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > OK 127 ． O O " embstr" 127 ． O O 1 1 6379 > 2 （ integer) 127 ． 0 0. 1 ： 6379 > " ab" 127 ． 0 住 1 ： 6379 > set k3 6379 > APPEND get k3 object encoding k3 对 于 embstr, 由 于 其 实 现 是 只 的 ， 因 此 在 对 embstr 对 象 行 修 改 ， 都 k3 b 会 先 转 化 为 ra w 再 行 修 改 。 因 此 ， 只 要 是 修 改 embstr*•]-*, 修 改 后 的 对 象 一 定 是 ra w 的 ， 无 论 是 古 判 了 44 个 字 节 object encoding k3
        >
        > <br>
        >
        > 判断不出来，就取最大Raw

  - 转变逻辑图
    > ![示意图](../images/6de52aba8516a069.png)<br>图片文字（OCR）：鰹 不 [ 01000 从 # 享 里 苴 引 0000 享 长 小 于 44 庭 mb 三 t 「 0 分 分 引 处 西 老 原 灯

  - 案例结论
    > 只有整数才会使用 int，如果是浮点数， Redis 内部其实先将浮点数转化为字符串值，然后再保存。
    >
    > embstr 与 raw 类型底层的数据结构其实都是 SDS (简单动态字符串，Redis 内部定义 sdshdr 一种结构)。
    >
    > 那这两者的区别见下图：
    >
    > | 1 int | Long类型整数时，RedisObject中的ptr指针直接赋值为整数数据，不再额外的指针再指向整数了，节省了指针的空间开销。 |
    > | --- | --- |
    > | 2 embstr | 当保存的是字符串数据且字符串小于等于44字节时，embstr类型将会调用内存分配函数，只分配一块连续的内存空间，空间中依次包含 redisObject 与 sdshdr 两个数据结构，让元数据、指针和SDS是一块连续的内存区域，这样就可以避免内存碎片 |
    > | 3 raw | 当字符串大于44字节时，SDS的数据量变多变大了，SDS和RedisObject布局分家各自过，会给SDS分配多的空间并用指针指向SDS结构，raw 类型将会调用两次内存分配函数，分配两块内存空间，一块用于包含 redisObject结构，而另一块用于包含 sdshdr 结构 |
    >
    > ![示意图](../images/fc7bb127cec0304e.png)<br>图片文字（OCR）：(REDIS_STRINS) 巴 忧 cd (OBJ_E 卜 JCODING_INT 〕 refcount 3 〕 int (REDIS_STRIN€) 它 吡 Odi 四 (CBJ_ENCCDING_EMBSTA) refcount flags buf("abc") embstr （ REDIS_STRING) encoding (OBJ_ENCODING_RAW) refcount p 123 ） Raw sds 0 № c 到 09s bufC'abcdefgh 刂 kl.

- 总结

  - Redis内部会根据用户给的不同键值而使用不同的编码格式，自适应地选择较优化的内部编码格式，而这一切对用户完全透明!

#### Hash数据结构介绍

- 案例

  - redis6

    - 案例
      > **hash-max-ziplist-entries：使用压缩列表保存时哈希集合中的最大元素个数。**
      >
      > **hash-max-ziplist-value：使用压缩列表保存时哈希集合中单个元素的最大长度。**
      >
      > Hash类型键的字段个数 小于 hash-max-ziplist-entries 并且每个字段名和字段值的长度 小于 hash-max-ziplist-value 时，
      >
      > Redis才会使用 OBJ_ENCODING_ZIPLIST来存储该键，前述条件任意一个不满足则会转换为 OBJ_ENCODING_HT的编码方式
      >
      > ![示意图](../images/89d84632cd67e42e.png)<br>图片文字（OCR）：127 ． OK 127 ． OK 127 27 0 0 1 6379 > config get hash* " hash- max- ziplist- entries" 默 认 配 置 " 512 " " hash- max- ziplist- value" O. O. 1 ： 6379 > config set hash- max- ziplist- entries 3 O. O. 1 ： 6379 > con 1g set a S _ max- ZIP 1St- va ue 8 " hash- max- ziplist- entries" " hash- max- ziplist- value" 0 0 1 ． 6379 > （ integer) 1 79 > " zi list" 127 ． 0 0 1 6379 > （ integer) O 79 > " hashtable" set user01 name Z3 字 段 值 长 度 大 于 8 ， 鯿 码 格 会 由 刀 PLI ST 方 式 切 换 为 Hashtablefiit object encoding user01 userOl name z3aaaaaaa object encoding user01
      >
      > ![示意图](../images/d11a99e9c5fa4704.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > OK 6379 > list" " ZI 127 0 0 1 ： 6379 > OK 127 0 0 1 6379 > " hashtable" 127 0 0 1 6379 > hmset user01 name 1i4 age object encoding user01 hmset user01 name 1i4 age object encoding user01 0 28 28 score score 98 98 bi rt h 19981111

    - 结构

      - hash-max-ziplist-entries：使用压缩列表保存时哈希集合中的最大元素个数。

      - hash-max-ziplist-value：使用压缩列表保存时哈希集合中单个元素的最大长度。

    - 结论

      - 1.哈希对象保存的键值对数量小于 512 个；<br>2.所有的键值对的健和值的字符串长度都小于等于 64byte（一个英文字母一个字节） 时用ziplist，反之用hashtable

      - ziplist升级到hashtable可以，反过来降级不可以
        > 一旦从压缩列表转为了哈希表，Hash类型就会一直用哈希表进行保存而不会再转回压缩列表了。
        >
        > <br>
        >
        > 在节省内存空间方面哈希表就没有压缩列表高效了。

    - 流程
      > ![示意图](../images/a8c5516f90d5c9f1.png)<br>图片文字（OCR）：h max_zl 为 w 或 emb > hash ziplist 转 换 为 hashtable plist-value

    - 源码分析

      - t_hash.c

        - 在 Redis 中，hashtable 被称为字典（dictionary），它是一个数组+链表的结构

        - OBJ_ENCODING_HT 编码分析
          > OBJ_ENCODING_HT 这种编码方式内部才是真正的哈希表结构，或称为字典结构，其可以实现O(1)复杂度的读写操作，因此效率很高。
          >
          > 在 Redis内部，从 OBJ_ENCODING_HT类型到底层真正的散列表数据结构是一层层嵌套下去的，组织关系见面图：
          >
          > ![示意图](../images/7a348e90a44915c8.png)![示意图](../images/56b55d5a5413a80a.png)<br>图片文字（OCR）：dictEntry dictht dict 0 引 ENCOC 〕 ING HT
          >
          > 源代码：dict.h
          >
          > ![示意图](../images/7e0bd6cc34f5bb3f.png)<br>图片文字（OCR）：t 灬 “ { 希 条 目 typedef str•uct void *key; VOid 巫 al ； uint64 t U64 · int64 564 ； doubl d; struct d ， tEntry *next; } dictEntry; typedef str t dictType { uint64 ()h hFunction) (const void *key) 。 void keyD ） (void *privdata, cOnst void •key); )(void *privdata, const void •obj); VOid 巫 val int （ eyC pare)(void *privdata, const void *keyl, const void *key2) ； structor) (void •privdata, void *key ） ； void （ ke val structor) (void •privdata, void j ） ； VOid } dictTy / This o hash table structure. Every dictionary has t 以 0 of this a s we imple en incremental rehashing, for the 01d to the new table. typedef tr 〔 t dictht { 希 表 dict En 巫 巫 t ble · unsign d I g size; unsig d I ng sizenask ； uns ig ed ng used; } dictht typedef str （ t dict { ！ 亨 典 《 dictTy void rivdata• dictht ht [ 2 ]; long rehashidx; / 庫 rehashing not in progress if rehashidx uns igned long iterators; / 巫 number of iterators currently running ． ／ } dict ；
          >
          > ![示意图](../images/c70dfef24a6275fa.png)<br>图片文字（OCR）：h05t5 Find ResultS 36 37 38 40 41 46 48 50 / * Check the length Of a number Of objects tO S e e if we need tO convert ziplist tO a real hash. Note that we only check string encoded object a S their string length C a n be queried in constant time. void hashTypeTryConversion 0 、 Obj *O, robj * * argv, 讠 亡 stat 、 t, 讠 亡 end) { 亡 1 。 if (o->encoding ！ = OBJ_ENCODING_ZIPLIST) r 、 etur 、 n for 、 if (sdsEncodedObject(at 、 gv[i]) & & hashTypeConvert (), OBJ_ENCODING HT); br 、 eak
          >
          > ![示意图](../images/44970e24df44e59a.png)<br>图片文字（OCR）：/ * Check if the ziplist needs to be converted to a hash table * / (hashTypeLength(o) > server.hash max ziplist entries) hashTypeConvert (), 8 ] ENCODING

          - 每个键值对都会有一个dictEntry

        - hset命令解读
          > ![示意图](../images/db3a8dd05ccffa8a.png)<br>图片文字（OCR）：535v 535 537 538 539v 541 542 543 545 545 547 548 549 559 551 552v 553 554 555v 555 557 558 559 559 551 552 void client (c) { 9 1 , C robj *o; ((c->argc ％ 2 ） addRep1yErrorFormat （ c , Of COmmand c->cmd > n a me o = hashT eLookuplAh 、 iteOrCr 、 eate(c,c->at 、 gv[l])) hashTypeTryConversion o,c->at 、 gv, ,c->at 、 gc-l), 土 < c->argc; 土 + 一 2 ） for 、 2 NULL created + = !hashTypeSet(o,c->at 、 gv[i]->ptt 、 ,c->at 、 gv[i+l]->ptt 、 ,HASH SET COPY); ／ HMSET (deprecated) and HSET return value is different. ／ c->at 、 gv[ø]->ptt 、 ； 目 cmdnameC1] (cmdname[l] ／ HSET ／ addRep1yLongLong( c , ct 、 eated); ／ HMSET ／ addRep1y(), shat 、 ed.ok); signa1ModifiedKey(c,c->db,c->at 、 gv[l]); notifyKeyspaceEvent(NOTIFY HASH, "hset" 、 gv[l] ,c->db->id) ；

          - 类型
            > ![示意图](../images/a393b028f88bb5c1.png)<br>图片文字（OCR）：37v 38 49 45 59 55 ／ Check the length of a number of objects to s e e if we need to convert a ziplist to a real hash. Note that we only check string encoded objects a s their string length 匚 a n be queried in constant time. void 4 心 了 亚 § 亚 《 4 三 4 《 45k robj *o, robj * * argv, int stat 、 t, 讠 n 亡 end) { StZe 亡 Sum 9 (o >encoding ！ = OBJ_ENCODING ZIPLIST) r 、 etur 、 n stat 、 t; 土 < = end; 土 + + ） { for 、 if if (!sdsEncodedObject(at 、 gv[i])) COntInue (len > server.hash max ziplist value) { hashTypeConvert(), OBJ_ENCODING HT); S m + 一 (!zip1istSafeToAdd(o >ptt 、 , sum) hashTypeConvert(), OBJ_ENCODING HT);

      - ziplist.c
        > Ziplist 压缩列表是一种紧凑编码格式，总体思想是多花时间来换取节约空间，即以部分读写性能为代价，来换取极高的内存空间利用率，
        >
        > 因此只会用于 字段个数少，且字段值也较小 的场景。压缩列表内存利用率极高的原因与其连续内存的特性是分不开的。
        >
        > ![示意图](../images/72f89223d0030806.png)<br>图片文字（OCR）：h05t5 t ha 5 h × SdS.h t string.c × ObJect.C × server.h × 1 2 3 4 5 6 7 8 9 / * The ziplist is a specially encoded dually linked list that is designed tO be ve ry memory efficient. It stores bOth strings and integer values, 0 enCOded S Of Of characters. It allows push and pop operations 0 n either side Of the list 0 （ 1 ） Of the memory used by the ziplist, the actual complexity is related tO the amount Of memory used by the ziplist.
        >
        > <br>
        >
        > 想想我们的学过的一种GC垃圾回收机制：标记--压缩算法
        >
        > 当一个 hash对象 只包含少量键值对且每个键值对的键和值要么就是小整数要么就是长度比较短的字符串，那么它用 ziplist 作为底层实现

        - ziplist，什么样
          > 源代码：ziplist.c
          >
          > 为了节约内存而开发的，它是由连续内存块组成的顺序型数据结构，有点类似于数组
          >
          > ziplist是一个经过特殊编码的双向链表，它不存储指向前一个链表节点prev和指向下一个链表节点的指针next而是存储上一个节点长度和当前节点长度，通过牺牲部分读写性能，来换取高效的内存空间利用率，节约内存，是一种时间换空间的思想。只用在字段个数少，字段值小的场景里面
          >
          > ![示意图](../images/76b3e8a42fc66118.png)<br>图片文字（OCR）：ZIPLIST OVERALL LAYOUT The general layout Of the ziplist is a S follows ： 14 16 18 &lt;zlbytes> &lt;zltail> &lt;zllen> &lt;entry> &lt;entry> NOTE: aII fields a 0 e stored in little endian, &lt;entry> &lt;zlend> if not specified otherwise.
          >
          > ![示意图](../images/680156387ced8528.png)<br>图片文字（OCR）：zlbytes zltail zllen entryl en 呵 2 entryN zlend
          >
          > ![示意图](../images/09590a6fb274c626.png)<br>图片文字（OCR）：压 缩 列 表 包 含 的 各 个 节 点 ， 节 点 长 度 由 节 点 内 容 觉 定 压 缩 表 占 用 内 存 字 节 数 zlbytes 节 点 数 量 zltail zllen entryl entry2 节 点 entry3 entryN zlend 节 点 至 起 始 节 的 偏 移 量 硃 值 OxFF ， 压 维 列 表 禾 端

          - （无标题主题）　![主题图片](../images/443f144b600525d6.png)

          - ziplist各个组成单元什么意思
            > ![示意图](../images/afd116226c9168f4.png)<br>图片文字（OCR）：zlbytes zltail zlien entryX zlend 类 型 uint32 uint32 uintl 6 t t t 列 表 节 点 uint8 t 4 字 节 4 字 节 2 字 节 不 定 1 字 节 记 录 整 个 压 缩 列 表 占 用 的 内 存 字 节 数 ： 在 对 压 缩 列 表 进 行 内 存 重 分 配 ， 或 者 诅 zlend 的 位 置 时 使 用 记 录 压 缩 列 表 表 尾 节 点 距 离 压 缩 列 表 的 起 始 地 址 有 多 少 字 节 ： 通 过 这 个 偏 移 量 ， 程 序 无 须 遍 历 整 个 压 缩 列 表 就 可 以 确 定 表 尾 节 点 的 地 址 记 录 了 压 缩 列 表 包 含 的 节 点 数 量 ， 当 这 个 属 性 的 值 小 于 0 T16 一 x （ 65535 ） 时 ， 这 个 属 性 的 值 就 是 压 缩 列 表 包 含 节 点 的 数 量 ； 当 这 个 值 等 于 NT16 x 时 ． 节 点 的 真 实 数 量 需 要 遍 历 整 个 压 蝙 列 表 才 能 计 算 得 出 压 列 表 包 含 的 各 个 节 点 ， 节 点 的 长 度 由 节 点 保 存 的 内 容 决 定 特 殊 值 0xFF （ 十 进 制 255 ), 用 于 标 记 压 缩 列 表 的 末 端

        - zlentry，压缩列表节点的构成

          - 官网源码
            > ![示意图](../images/7b537a0ca82a9620.png)<br>图片文字（OCR）：268v 269 270 271 272 273 274 275 276 277 278 279 280 281 282 283v 284 285 286 287 288 289 / * bJe u S e this function tO receive information about a ziplist entry. * Note that this is not hO 到 the data is actually encoded, is just what we * get filled by a function in 00de0 tO operate m 0 0 e easily. * / typedef struct zlentry { unsigned unsigned unsigned zlentry; 亡 char len• encoding; Bytes used tO encode the previous ent ry len*/ Bytes used tO encode this ent ry type/len. F00 example strings have a 1 , 2 0 0 5 bytes header. lntegers always u S e a single byte.*/ Bytes used tO represent the actual entry. F00 strings this is just the string length while f00 integers it is 1 , 2, 3 , 4, 8 0 0 （ f00 4 bit immediate) depending 0 n the Set to ZIP_STR * 0 0 ZIP INT * depending 0 n the ent ry encoding. However f00 4 bits C S S m of 」 es and must be range-checked. * / Pointer tO the ve ry sta rt of the entry, that is, this points tO prev-entry-len field. * /

          - zlentry实体结构解析
            > ziplist.c
            >
            > ![示意图](../images/9af6953b2ed0152d.png)

        - ziplist存取情况
          > ![示意图](../images/f70a1d4e082bf398.png)<br>图片文字（OCR）：zlbytes zltail p revlen zllen encoding entryl entry2 zlend entrydata prevlen encodlng ent rydata
          >
          > ![示意图](../images/8cb388a1db1e9955.png)<br>图片文字（OCR）：第 二 个 加 的 键 值 对 zlbytes zItai1 第 一 个 添 加 的 键 值 对 zIIen nname" 最 新 添 加 的 键 值 对 nprogralmer" zlend
          >
          > | prevlen | 记录了前一个节点的长度； |
          > | --- | --- |
          > | encoding | 记录了当前节点实际数据的类型以及长度 |
          > | data | 记录了当前节点的实际数据 |

          - zlentry解析
            > 压缩列表zlentry节点结构：每个zlentry由前一个节点的长度、encoding和entry-data三部分组成
            >
            > ![示意图](../images/e8f2afaf5a0884c5.png)<br>图片文字（OCR）：／ / 压 涟 表 壭 点 结 构 typedef s t r u c t zlentry { / ／ prevrawlensize ： 上 一 个 壭 点 的 长 度 所 占 的 字 壭 / ／ prevrawlen: 上 一 个 壭 点 的 长 度 / ／ ] 卫 n “ ： 鳊 码 当 前 壭 点 长 度 le 门 所 要 的 字 壭 / ／ len: 当 前 壭 点 长 度 / ／ 当 前 壭 点 的 h ader 大 刁 headersize / ／ 当 前 壭 点 的 鳊 码 格 式 / ／ 当 前 壭 点 指 针 } zlentry ， Redis zipl ist 的 zlentry 结 构 prevrawlensize prevrawlen lensize headersize encoding Redis 的 ziplist 的 zlentry
            >
            > 前节点：(前节点占用的内存字节数)表示前1个zlentry的长度，privious_entry_length有两种取值情况：1字节或5字节。取值1字节时，表示上一个entry的长度小于254字节。虽然1字节的值能表示的数值范围是0到255，但是压缩列表中zlend的取值默认是255，因此，就默认用255表示整个压缩列表的结束，其他表示长度的地方就不能再用255这个值了。所以，当上一个entry长度小于254字节时，prev_len取值为1字节，否则，就取值为5字节。记录长度的好处：占用内存小，1或者5个字节
            >
            > enncoding：记录节点的content保存数据的类型和长度。
            >
            > content：保存实际数据内容
            >
            > ![示意图](../images/e9204a3f7a68e417.png)<br>图片文字（OCR）：前 一 个 节 点 《 前 一 节 点 长 度 I | prevrawlen 前 一 节 点 长 度 信 息 节 点 头 部 信 息 的 长 度 headersize 当 前 节 点 节 点 数 据 编 码 信 息 （ 包 含 数 据 长 度 信 息 ） 《 前 一 节 点 长 度 信 息 长 度 prevrawlensize 「 长 信 息 的 长 度 1 lensize 节 点 数 据 数 据 长 度 len

          - 为什么zlentry这么设计？数组和链表数据结构对比
            > privious_entry_length，encoding长度都可以根据编码方式推算，真正变化的是content，而content长度记录在encoding里 ，因此entry的长度就知道了。entry总长度 = privious_entry_length字节数+encoding字节数+content字节数
            >
            > ![示意图](../images/fef491bb45aa533b.png)<br>图片文字（OCR）：ziplist 内 结 构 uint32_t （ 4 字 节 ） uint32_t （ 4 字 节 ） uint16_t （ 2 字 节 ） uint8_t （ 1 字 节 ） 长 度 小 于 254 uint8 t （ 1 字 节 ） en 呵 结 构 长 度 大 于 255 uint8_t*5 （ 5 字 节 ）
            >
            > 为什么entry这么设计？记录前一个节点的长度？
            >
            > 链表在内存中，一般是不连续的，遍历相对比较慢，而ziplist可以很好的解决这个问题。如果知道了当前的起始地址，因为entry是连续的，entry后一定是另一个entry，想知道下一个entry的地址，只要将当前的起始地址加上当前entry总长度。如果还想遍历下一个entry，只要继续同样的操作。

        - 明明有链表了，为什么出来一个压缩链表?
          > 1 普通的双向链表会有两个指针，在存储数据很小的情况下，我们存储的实际数据的大小可能还没有指针占用的内存大，得不偿失。ziplist 是一个特殊的双向链表没有维护双向指针:previous next；而是存储上一个 entry的长度和当前entry的长度，通过长度推算下一个元素在什么地方。牺牲读取的性能，获得高效的存储空间，因为(简短字符串的情况)存储指针比存储entry长度更费内存。这是典型的“时间换空间”。
          >
          > 2 链表在内存中一般是不连续的，遍历相对比较慢而ziplist可以很好的解决这个问题，普通数组的遍历是根据数组里存储的数据类型找到下一个元素的(例如int类型的数组访问下一个元素时每次只需要移动一个sizeof(int)就行)，但是ziplist的每个节点的长度是可以不一样的，而我们面对不同长度的节点又不可能直接sizeof(entry)，所以ziplist只好将一些必要的偏移量信息记录在了每一个节点里，使之能跳到上一个节点或下一个节点。
          >
          > 备注:sizeof实际上是获取了数据在内存中所占用的存储空间，以字节为单位来计数。
          >
          > 3 头节点里有头节点里同时还有一个参数 len，和string类型提到的 SDS 类似，这里是用来记录链表长度的。因此获取链表长度时不用再遍历整个链表，直接拿到len值就可以了，这个时间复杂度是 O(1)

        - ziplist总结
          > ziplist为了节省内存，采用了紧凑的连续存储。
          >
          > <br>
          >
          > ziplist是一个双向链表，可以在时间复杂度为 O(1) 下从头部、尾部进行 pop 或 push。
          >
          > <br>
          >
          > 新增或更新元素可能会出现连锁更新现象(致命缺点导致被listpack替换)。
          >
          > 不能保存过多的元素，否则查询效率就会降低，数量小和内容小的情况下可以使用。

  - redis7

    - 案例
      > **hash-max-listpack-entries：使用压缩列表保存时哈希集合中的最大元素个数。**
      >
      > **hash-max-listpack-value：使用压缩列表保存时哈希集合中单个元素的最大长度。**
      >
      > Hash类型键的字段个数 小于 hash-max-listpack-entries且每个字段名和字段值的长度 小于 hash-max-listpack-value 时，
      >
      > Redis才会使用OBJ_ENCODING_LISTPACK来存储该键，前述条件任意一个不满足则会转换为 OBJ_ENCODING_HT的编码方式
      >
      > ![示意图](../images/fa615189a9e8910b.png)<br>图片文字（OCR）：0 ． 0 ． 七 6379 > config get hash* 127 ． " hash- max- ziplist- value" 1 ） 2 ） " 64 " " hash- max- ziplist- entries" 3 ） 4 〕 " 512 " " hash- max- listpack- value" 5 ） 6 ） " 64 " " hash- max- listpack- entries" 7 ） 8 " 512 " 0 ． 0 ． 七 6379 > config set hash- max- listpack- entries 3 127 ． OK 0 ． 0 ． 1 ： 6379 > config set hash- max- listpack- value 5 127 ． 0 ． 0 ． 七 6379 > COn 1g get a S * 127 ． " hash- max- ziplist- value" 1 ） 2 ） " hash- max- ziplist- entries" 3 ） 4 〕 " hash- max- listpack- value" 5 ） 6 ） " hash- max- listpack- entries" 7 ） 0 127 ． 0 ． 0 ． 七 6379 >笔记下面还有
      >
      > ![示意图](../images/a5d18570bbd3d4a2.png)<br>图片文字（OCR）：0 ． 0 ． 1 ： 6379 > config set 127 ． OK 0 ． 0 ． 1 ： 6379 > config set 127 ． OK 0 ． 0 ． 1 ： 6379 > config get 127 ． " hash- max- ziplist- value" 1 ） 2 ） 3 ） 5 ） 7 ） hash- max- ziplist- ent ries 7 hash- max- ziplist- value 7 hash* " hash- max- ziplist- entries" " hash- max- listpack- value" " hash- max- listpack- entries" 0 127 ． 0 ． 0 ． 1 ： 6379 >笔记下面还有
      >
      > ![示意图](../images/b9f6701312178013.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > " listpack" 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 七 6379 > " hashtable" 127 ． 0 ． 0 ． 1 ： 6379 > config set hash- max- listpack- ent ries 2 config set hash- max- listpack- value 4 hset user01 id 1 name Z3 OB 」 ECT ENCODING user01 hset user01 id 1 name Z3 age 22 OB 」 ECT ENCODING user01 0END

    - 结构

      - hash-max-listpack-entries：使用紧凑列表保存时哈希集合中的最大元素个数。

      - hash-max-listpack-value：使用紧凑列表保存时哈希集合中单个元素的最大长度。

    - 结论

      - 1.哈希对象保存的键值对数量小于 512 个；<br>2.所有的键值对的健和值的字符串长度都小于等于 64byte（一个英文字母一个字节） 时用listpack，反之用hashtable

      - listpack升级到hashtable可以，反过来降级不可以

    - 流程(同前，只不过ziplist修改为listpack)
      > ![示意图](../images/a2f56e0245d0bad3.png)<br>图片文字（OCR）：列 轰 为 w 或 emb > hash i 转 挨 为 hashtable h max_zl plist-value

    - 源码分析

      - 源码说明

        - 实现：object.c
          > ![示意图](../images/d3560ff8996de0c9.png)<br>图片文字（OCR）：ObJect.C 250 251v robj *createHashObject(void) { 252 253 254 255 256 257 “ s 讠 祀 d char *z1 = 1pNew(ø); robj * 0 o->encoding 00 〗 二 《 （ 00 真 《 二 〔 $ t04 （ 《

        - 实现：listpack.c
          > ![示意图](../images/a2c5518fa284ed90.png)<br>图片文字（OCR）：0 \ LJ 虻 丐 \ zzyj \ s 。 p\r is ． 705 rc\ 祛 t ck - Sublime Text 艾 仁 〔 F 〕 辑 〔 E 〕 ： 西 S 〕 找 0 〕 苷 (V) 转 到 〔 G 〕 工 〔 T 〕 项 巨 凹 苣 远 项 〔 N 〕 甚 助 〔 H 〕 llStpack.C #define LP HDR SIZE 5 / * 32 bit total 1en + 16 bit number of elements.
          >
          > ![示意图](../images/f8961c1c5af6483b.png)<br>图片文字（OCR）：236 237 238 239 240 241 242 245 246 247 248 249 listpack.c / * Create a new, empty listpack. * S C C S S eW 0 00 0 * Pre-aIIocate at least -capacity- bytes Of memory, over-allocated memory C a n be shrunk by 'IpShrinkToFit- unsigned char *IpNew(size 亡 capacity) { unsigned char *lp = lp malloc(capacity 〉 LP HDR SIZE+I ？ capacity （ lp NULL) r 、 etur 、 n N U L L IpSetTotaIBytes(Ip,LP HDR SIZE+I); IpSetNumEIements(Ip, ） ； lp [ LP HDR_SIZE] LP EOF; LP HDR_SIZE+I);
          >
          > | lpNew 函数创建了一个空的 listpack，一开始分配的大小是 LP_HDR_SIZE 再加 1 个字节。LP_HDR_SIZE 宏定义是在 listpack.c 中，它默认是 6 个字节，其中 4 个字节是记录 listpack 的总字节数，2 个字节是记录 listpack 的元素数量。此外，listpack 的最后一个字节是用来标识 listpack 的结束，其默认值是宏定义 LP_EOF。和 ziplist 列表项的结束标记一样，LP_EOF 的值也是 255 |
          > | --- |

        - 实现2：object.c
          > ![示意图](../images/498fd252d911bf2b.png)<br>图片文字（OCR）：251 252 253 254 255 256 257 robj *ct 、 eateHashObject(void) { “ s 讠 祀 d char *z1 = 1pNew(ø); robj *O o->encoding 00 〗 二 《 （ 00 真 《 二 〔 $ t04 （ 《 ； Creation and parsing 0 會 objects 42 V robj 叫 《 三 4 4 〕 bj ect （ 讠 n 亡 type , void *ptt 、 ） { zmalloc(sizeof ' 、 obj * 0 o >type = type ； o->encoding = OBJ_ENCODING R 众 闪 ． o->ptr 、 = ptt 、 ； O- >refcount 1 ／ Set the LRU to the current lruclock (minutes resolution alternatively the L 凵 counter. （ set 、 vet 、 ． maxmemory policy & (A)Cv1EPIORY FLAG LFU) { 59 51 55 O >lru O >lru (LFUGetTimeInMinutes()<<8) 》 LFU INIT VAL; LRU CLOCK();

      - 明明有ziplist了，为什么出来一个listpack紧凑列表?

        - 复习
          > ![示意图](../images/794ecd14f4e75201.png)<br>图片文字（OCR）：zlbytes zltail prevlen zllen encoding entryl entry2 ent rydata prevlen encoding zlend ent rydata
          >
          > ![示意图](../images/4566de4473288fea.png)<br>图片文字（OCR）：压 缩 列 表 里 的 莓 个 节 点 中 的 prevlen 属 性 都 记 录 了 「 前 一 个 节 点 的 长 度 」 prevlen 属 性 的 空 间 大 小 跟 前 一 个 节 点 长 度 值 有 关 ， 比 如 而 且 · 如 果 前 一 个 节 点 的 长 度 小 于 2 5 4 字 节 ， 那 么 prevlen 属 性 需 要 用 1 字 节 的 空 间 来 保 存 汶 个 长 度 值 ， · 如 果 前 一 个 节 点 的 长 度 大 于 等 于 2 5 4 字 节 ， 那 么 prevlen 属 性 需 要 用 5 字 节 的 空 间 来 保 存 汶 个 长 度 值 ，

        - ziplist的连锁更新问题
          > 压缩列表新增某个元素或修改某个元素时，如果空间不不够，压缩列表占用的内存空间就需要重新分配。而当新插入的元素较大时，可能会导致后续元素的 prevlen 占用空间都发生变化，从而引起「连锁更新」问题，导致每个元素的空间都要重新分配，造成访问压缩列表性能的下降。
          >
          > 案例说明：**压缩列表每个节点正因为需要保存前一个节点的长度字段，就会有连锁更新的隐患**
          >
          > 第一步：现在假设一个压缩列表中有多个连续的、长度在 250～253 之间的节点，如下图：
          >
          > ![示意图](../images/18e170599ccac4fe.png)<br>图片文字（OCR）：zlbytes zltail zllen 长 度 介 于 长 度 介 于 250 ～ 253 字 节 250 一 253 字 节 e2 长 度 介 于 2 ～ 253 字 节 zlend
          >
          > 因为这些节点长度值小于 254 字节，所以 prevlen 属性需要用 1 字节的空间来保存这个长度值，一切OK，O(∩_∩)O哈哈~
          >
          > <br>
          >
          > 第二步：这时，如果将一个长度大于等于 254 字节的新节点加入到压缩列表的表头节点，即新节点将成为entry1的前置节点，如下图：
          >
          > ![示意图](../images/2a645cebc912ab0c.png)<br>图片文字（OCR）：长 度 介 于 长 度 介 于 2 ～ 253 字 节 250 、 253 字 节 zlbytes zltail zllen 长 度 介 于 2 ～ 2 字 节 eN new 长 度 超 过 254 字 节 el e2 zlend
          >
          > 因为entry1节点的prevlen属性只有1个字节大小，无法保存新节点的长度，此时就需要对压缩列表的空间重分配操作并将entry1节点的prevlen 属性从原来的 1 字节大小扩展为 5 字节大小。
          >
          > <br>
          >
          > 第三步：连续更新问题出现
          >
          > ![示意图](../images/26f5dd75cfbb515f.png)<br>图片文字（OCR）：zlbytes zlbytes zlbytes zlbytes zltail zltail zltail zltail zllen zllen zllen zllen el 长 过 254 字 节 并 引 发 对 e2 的 扩 展 el 长 度 超 过 254 字 兯 e2 e2 长 度 超 过 254 字 兯 长 度 超 过 254 字 节 el el 并 引 发 对 的 扩 e2 一 只 扩 展 下 去 一 e2 eN eN eN eN zlend zlend zlend zlend 扩 展 至 壘 后 一 个 节 点 ，
          >
          > entry1节点原本的长度在250～253之间，因为刚才的扩展空间，此时entry1节点的长度就大于等于254，因此原本entry2节点保存entry1节点的 prevlen属性也必须从1字节扩展至5字节大小。entry1节点影响entry2节点，entry2节点影响entry3节点......一直持续到结尾。这种在特殊情况下产生的连续多次空间扩展操作就叫做「连锁更新」

        - 结论
          > listpack 是 Redis 设计用来取代掉 ziplist 的数据结构，它通过每个节点记录自己的长度且放在节点的尾部，来彻底解决掉了 ziplist 存在的连锁更新的问题

      - listpack结构
        > ![示意图](../images/a532f19e18813d14.png)<br>图片文字（OCR）：structure A listpack is en 匚 00E0 inta 3 single linear chunk af memory lt has 3 fixed length header of six bytes (instead of ten bytes of ziplist, since we n 0 longer need 3 pointer to the start of the last element). The header is followed by the llstpack elements. ln theory the data structure does not need any terminator, however for certain concerns, 3 speclal entry marking the end Of the listpack is provided, in the form Of 3 single byte with value 斗 （ 255L The main advantages of the terminator are the ability to scan the listpack without holding nd comparing at each iteration) the 30d 耐 the end of the listpack, and to recognize easily if 彐 listpack is “ 酬 formed or truncated. These advantages ar 已 in the 尾 e 彐 of the writer, worth the additional byte needed ln the representation. &lt;tot-bytes> &lt;num-elements> &lt;element-l> &lt;eIement-N) &lt;llstpack-end-bb ， te> The six byte header, composed of the tot-bytes 3n0 num-elements fields is encoded in the following ay ： tot- 0 es ： 32 bit unsigned integer holding the total amount of bytes representing the listpack. lncluding the header itself and the term inator. ThlS bas 化 彐 is the total 引 ze of the 引 地 tion needed 地 ho the listpack and 引 地 s to jump at the end in order to scan the tp 彐 欲 in reverse order, from the last to the first element, when needed. num-elements ： 15 bit unsigned integer holdlng the total number 耐 elements the listpack ho & However if this 力 e 尾 is set to 5553s which is the greatest unsigned integer representable in 15 bit, it means that the number of listpack elements is not known, so 3 LIST-LENGTH operation “ 引 require to fu scan the listpack. This happens when, so m e point, the tp 彐 欲 has 3 number of elements equal 0 r greater than 55535 ． The num-elements field will be set again 地 3 lower number the flrst time 3 LIST-LENGTH operation detects the elements count returned in the representable range. AII integers in the listpack are stored in t 尾 endian format if not otherwise specified (certain s 0 encodings are in big endian because it is m 0 re natural tO represent them in this ay for the ay the specificatian maps tO 〔 code).

        - 官网

          - https://github.com/antirez/listpack/blob/master/listpack.md

        - listpack由4部分组成：<br>total Bytes、Num Elem、Entry以及End
          > ![示意图](../images/a35fa331a69099cf.png)<br>图片文字（OCR）：&lt;tot 一 bytes> &lt;num-elements> LP 卜 们 R SIZE &lt;element-l> &lt;e1ement-N> &lt;listpac k-end ． byte> - 末 尾 标 志 -
          >
          > | Total Bytes | 为整个listpack的空间大小，占用4个字节，每个listpack最多占用4294967295Bytes。 |
          > | --- | --- |
          > | num-elements | 为listpack中的元素个数，即Entry的个数占用2个字节 |
          > | element-1~element-N | 为每个具体的元素 |
          > | listpack-end-byte | 为listpack结束标志，占用1个字节，内容为0xFF。 |
          >
          > <br>
          >
          > ![示意图](../images/d893e1c1fc10c4b6.png)<br>图片文字（OCR）：整 个 列 表 占 用 字 节 数 total_bytes 元 素 个 数 Size entry entry entryÉEtä encoding content lenth entry LISTPACK 底 结 尾 标 识 end 记 录 content 的 类 型 和 长 度 实 际 数 据 encoding + content 忘 长 度

        - entry结构
          > ![示意图](../images/9e87965dbeee43b6.png)<br>图片文字（OCR）：Elements representation Each element in 3 listpack has the following structure. < n 匚 Od1n 一 > < 1 （ Th 飞 5 飞 5 an eI 已 的 巴 nt ） The element type and element tOtal length 3 re always present. The element data itself sometimes is missing, since certain small elements are directly represented lnside the spare bits of the encoding type. The encoding type is basically useful to understand what kind of data follows since strings can be encoded as t 尾 endian integers, and strings can h 悒 multiple string length fields bits in order 地 reduce space usage. The element data is the data itself, like 3 n integer or an array of bytes representing 彐 strlng. n 引 ly the element total length, is used in order to traverse the list backward from the end of the listpack to lts head, and is needed since otherwise there is no unique way t0 parse the entry from right to 尾 比 so we n 0 地 be ab tojump to the left of the speclfled amount of bytes. Each element can always be parsed left-to-right. The first two bits of the first byte select the encoding. There 彐 3 total of 3 possibilities. The first tWO encodings represents small strings. The thlrd encodlng lnstead is used in order tO specify other sub-encodings.

          - 当前元素的编码类型（entry-encoding）

          - 元素数据 (entry-data)

          - 以及编码类型和元素数据这两部分的长度 (entry-len)

          - listpackEntry结构定义：listpack.h
            > ![示意图](../images/dd84585fd8643ca2.png)<br>图片文字（OCR）：48 49 50 51 52 54 55 / * Each ent ry in the listpack is either a string or a n integer. typedef struct { / * bJhen string is used, it is provided with the length (slen). u 讠 亡 32 亡 slen• / * bJhen integer is used, Long Long lval; IistpackEntry; 'sval' is N U L L , and lval holds the valL 」

      - ziplist内存布局 VS listpack内存布局
        > ![示意图](../images/7e1ce41827cd0bc4.png)<br>图片文字（OCR）：ziplist 内 结 构 uint32_t （ 4 字 节 ） uint32_t （ 4 字 节 ） uint16_t （ 2 字 节 ） uint8_t （ 1 字 节 ） 长 度 小 于 254 uint8 t （ 1 字 节 ） en 呵 结 构 长 度 大 于 255 uint8_t*5 （ 5 字 节 ）
        >
        > 和ziplist 列表项类似，listpack 列表项也包含了元数据信息和数据本身。不过，为了避免ziplist引起的连锁更新问题，listpack 中的每个列表项
        >
        > 不再像ziplist列表项那样保存其前一个列表项的长度。
        >
        > ![示意图](../images/5fbe378130483b54.png)<br>图片文字（OCR）：listpack 实 bytes% uint32_t （ 4 字 节 ） listpack 总 字 节 长 度 ments uint16_t （ 2 字 节 ） 当 前 元 素 数 element 结 构 listpack 元 素 i!$tpåCk uint8_t （ 1 字 节 ） 终 结 柝 志

- hash的两种编码格式

  - redis6

    - ziplist

    - hashtable

  - redis7

    - listpack

    - hashtable

#### List数据结构介绍

- 案例

  - redis6

    - 案例
      > ![示意图](../images/eed73f7370196190.png)<br>图片文字（OCR）：127 " list- compress- dept h " 127 127 ． O. O. 1 ： 6379 > 0 0 1 ． 6379 > confi et list* " list- max- ziplist- size" 獸 认 配 罟 list 1 6379 > type Iist1 0这是Redis6的案例说明
      >
      > (1) ziplist压缩配置：list-compress-depth 0
      >
      > 表示一个quicklist两端不被压缩的节点个数。这里的节点是指quicklist双向链表的节点，而不是指ziplist里面的数据项个数
      >
      > 参数list-compress-depth的取值含义如下：
      >
      > 0: 是个特殊值，表示都不压缩。这是Redis的默认值。
      >
      > 1: 表示quicklist两端各有1个节点不压缩，中间的节点压缩。
      >
      > 2: 表示quicklist两端各有2个节点不压缩，中间的节点压缩。
      >
      > 3: 表示quicklist两端各有3个节点不压缩，中间的节点压缩。
      >
      > 依此类推…
      >
      > (2) ziplist中entry配置：list-max-ziplist-size -2
      >
      > 当取正值的时候，表示按照数据项个数来限定每个quicklist节点上的ziplist长度。比如，当这个参数配置成5的时候，表示每个quicklist节点的ziplist最多包含5个数据项。当取负值的时候，表示按照占用字节数来限定每个quicklist节点上的ziplist长度。这时，它只能取-1到-5这五个值，
      >
      > 每个值含义如下：
      >
      > -5: 每个quicklist节点上的ziplist大小不能超过64 Kb。（注：1kb => 1024 bytes）
      >
      > -4: 每个quicklist节点上的ziplist大小不能超过32 Kb。
      >
      > -3: 每个quicklist节点上的ziplist大小不能超过16 Kb。
      >
      > -2: 每个quicklist节点上的ziplist大小不能超过8 Kb。（-2是Redis给出的默认值）
      >
      > -1: 每个quicklist节点上的ziplist大小不能超过4 Kb。

    - Redis6版本前的List的一种编码格式

      - list用quicklist来存储，quicklist存储了一个双向链表，每个节点都是一个ziplist
        > ![示意图](../images/4c539fead72e512b.png)<br>图片文字（OCR）：head quicklist zi plist quicklist quicklist ziplist quicklist ziplist 怡 i 《 quicklist ziplist
        >
        > 在Redis3.0之前，list采用的底层数据结构是ziplist压缩列表+linkedList双向链表
        >
        > 然后在高版本的Redis中底层数据结构是quicklist(替换了ziplist+linkedList)，而quicklist也用到了ziplist
        >
        > 结论：quicklist就是「双向链表 + 压缩列表」组合，因为一个 quicklist 就是一个链表，而链表中的每个元素又是一个压缩列表
        >
        > ![示意图](../images/f63fa23f1a334b60.png)<br>图片文字（OCR）：在 较 早 版 本 的 redis 中 ， list 有 两 种 底 层 实 现 ： · 当 列 表 对 象 中 元 素 的 长 度 比 较 小 或 者 数 量 比 较 少 的 时 候 ， 采 用 压 缩 列 表 ziplist 来 存 储 · 当 列 表 对 象 中 元 素 的 长 度 比 较 大 或 者 数 量 比 较 多 的 时 候 ， 则 会 转 而 使 用 双 向 列 表 linkedlist 来 两 者 各 有 优 缺 卓 · ziplist 的 优 点 是 内 存 紧 凑 ， 访 问 效 率 高 ， 缺 点 是 更 新 效 率 低 ， 且 数 据 量 较 大 时 ， 可 能 导 致 大 量 的 内 存 复 制 · linkedlist 的 优 点 是 节 点 修 改 的 效 率 高 ， 但 是 需 要 额 外 的 内 存 开 消 ， 井 且 节 点 较 多 时 ， 会 产 生 大 量 的 内 存 碎 片 为 了 结 合 两 者 的 优 中 ， 在 redis 3 ． 2 之 后 ， list 的 底 层 实 现 变 为 快 速 列 表 uicklisto

    - quicklist总纲
      > quicklist 实际上是 zipList 和 linkedList 的混合体，它将 linkedList按段切分，每一段使用 zipList 来紧凑存储，多个 zipList 之间使用双向指针串接起来。
      >
      > ![示意图](../images/790298740daaee9e.png)<br>图片文字（OCR）：head quickList quickListNode tail quickListNode next ziplist z lbytes quickListNode ziplist ziplist entryl next entry2 next entryN zlend

      - 是ziplist和linkedlist的结合体

    - 源码分析

      - quicklist.h，head和tail指向双向列表的表头和表尾

        - quicklist结构
          > ![示意图](../images/69686e674b5cc5d9.png)<br>图片文字（OCR）：195 195 197 198 199 119 111 112 113 typedef struct quicklist { quick1istNode *head; quick1istNode *tail; unsigned Long count ． unsigned Long len• int fi11 ： QL 卜 I L L BITS; ／ total count of a11 entries in a11 ziplists ／ ／ number of quick1istNodes ／ ／ fi11 factor fo r individual nodes ／ unsigned int compress ： QL COMP BITS• ／ depth of end nodes not to compress;o=off ／ unsigned int bookmark count: QL BM BITS ． quick1istBookmar 、 k bookmat 、 ks [ ] ；
          >
          > ![示意图](../images/c6a0013af23874f4.png)<br>图片文字（OCR）：typedef struct quicklist { / * 指 向 双 向 列 表 的 表 头 * / quick1istN0de *head; · * 指 向 双 向 列 表 的 表 尾 * / quick1istNode *tail, / * 所 有 的 ziplist 中 一 共 存 了 多 少 个 元 素 * / unsigned long count, / * 双 向 链 表 的 长 度 ， node 的 数 量 * / unsigned long len ， lnt fill / * f 主 11 factor for individual nodes * / 16 ； 16 ； ／ * 压 缩 深 度 ， 9 ： 不 压 缩 ； * / unsigned int compress } quicklist,

        - quicklistNode结构
          > ![示意图](../images/d4e1518bc3f79cf8.png)<br>图片文字（OCR）：46 48 50 51 52 54 56 57 typedef struct quickIistNode { struct quickIistNode *prev; struct uickIistNode *next• unsigned char *zl; unsigned 讠 亡 unsigned 讠 亡 unsigned 讠 亡 unsigned 讠 亡 unsigned 讠 亡 unsigned 讠 亡 Quick1istNode SZ; COUnt 15 encoding 2 2 reCOmpreSS attempted compress ziplist size in bytes * / count Of items in ziplist * / RAbJ==1 0 0 LZF==2 * / N 〔 刑 E = = 1 0 0 ZIPLIST==2 * / Wa S preViOUS COmpreSSed? * / 1 ． / * node can't compress; t00 small * / 19 ． / * more bits tO steal f00 future usage * /
          >
          > ![示意图](../images/51034ddaac12732a.png)<br>图片文字（OCR）：typedef s t r u c t quick1istNode { struct quick1istNode *prev ； ／ * 前 一 个 节 点 * / struct quick1istNode *next ； / * 后 一 个 节 点 * / unsigned unsigned unsigned unsigned unsigned unsigned unsigned unsigned char * zl ； / * 指 向 实 际 的 ziplist * / int int int int int int int 丷 ； / * 当 前 ziplist 占 用 多 少 字 节 * / ： 16 ； 严 当 前 ziplist 中 存 储 了 多 少 个 元 素 ， 占 16bit （ 下 同 ） ， 最 大 65536 个 * / count encoding ： 2 ； / * 是 否 采 用 了 LZF 压 缩 算 氵 去 压 缩 节 点 ， 1 ： RAW 2 ： LZF * / ： 2 ； / * 2 ： ziplist ， 未 来 可 能 支 持 其 他 结 构 存 储 呵 container ： 1 ； / * 当 前 是 不 是 已 经 被 解 压 出 来 作 临 时 用 * / recompress / * 测 试 用 * / attempted_compress ： 10 ； / * 预 留 给 未 来 使 用 * ／ ext ra } quicklistNode;

      - quicklistNode中的*zl指向一个ziplist，<br>一个ziplist可以存放多个元素
        > ![示意图](../images/e1590b74e22e61d6.png)<br>图片文字（OCR）：quicklist *tail COUnt quicklistNode NULL quicklistNode pre *tail zlbytes *head lbytes zltail quicklistNode pre *tail quicklistNode pre *tail 0 zlb 000000000000 zltail entry lbytes zltail ent pre *tail N entry zlend entryN zlend zltail entry entryN ent entryN zlen

  - redis7

    - 案例
      > ![示意图](../images/1a72ac3bc14a2213.png)<br>图片文字（OCR）：127 ． 1 ） 2 ） 3 ） 4 〕 5 ） 6 ） 0 ． 0 ． 七 6379 > config get list* " list- comp ress- depth" " list- max- ziplist- size" " list- max- listpack- size" 0 127 ． 0 ． 0 ． 1 ： 6379 > redi s7 版 本
      >
      > listpack紧凑列表
      >
      > 是用来替代 ziplist 的新数据结构，在 7.0 版本已经没有 ziplist 的配置了（6.0版本仅部分数据类型作为过渡阶段在使用）

    - 源码说明

      - 实现：t_list.c
        > 本图最下方有lpush命令执行后直接调用pushGenericCommand命令
        >
        > ![示意图](../images/8febf2ed1f4a1856.png)<br>图片文字（OCR）：235 235 237 238 239 249 241 245 245 248 249 259 251 252 254 255 255 257 258 259 2 251 252 253 255 255 257 258 push if key exists. void 同《§心《§5§ö《《（《心@玉逃l(c1槌nt *c, int where, 讠 n 亡 (x) { znt ] robj *lobj = 100kupKeyWrite (c ->db, c 一 > 訓 、 gv [ 1 ] ） (checkType(c,10bj,OBJ LIST)) 0 lobj ） { f (xx) { addRep1y(), shar 、 ed.czero), 10bj = createQuick1istObject(), quick1istSetOptions(10bj ->ptr, s erver 。 1ist max listpack size, S erver 。 list com ress de th dbAdd(c->db,c->ar 、 gv[l],lobj), for 2 1istTypePush(10bj,c->ar 、 gv[j],where), redi s7 版 本 ， 《 i pa 替 换 addRep1yLongLong(), 1istTypeLength (lobj ） ） char *event = (where = = LIST HEAD) ？ "lpush" signa1ModifiedKey(c,c->db,c->ar 、 gv[l]), rpush" notifyKeyspaceEvent (NOTIFY LIST,event,c->ar 、 gv[l],c->db->id), void ushCommand client (c) { pushGenericConunand (), LIST HEAD,ø),

        - 看看redis6的相同文件t_list.c
          > ![示意图](../images/ac55184c17fc36a9.png)<br>图片文字（OCR）：293 295 295 297 298 219 211 212 213 214 215 215 217 218 22a 221 222 223 224 225 225 227 228 239 231 232 233 234 235 235 237 if (sdslen(c->ar 、 gv[j]->ptr) > LIST 卜 X ITEM_SIZE ） { addRep1yError(c, "E1ement t00 1ar 、 ge"), robj *lobj = 100kupKeyWrite(c->db,c->ar 、 gv[l]), (lobj & & 10bj ->type ！ = 08 ] LIST) { addRep1y(), 、 ed wrongtypeerr) for 2 (!lobj) { 10bj = createQuick1istObject( ） quick1istSetOptions (lobj ->ptr, s erver 。 list max_ziplist size, S erver 。 list compress depth dbAdd(c->db,c->ar 、 gv[l],lobj), 1istTypePush(10bj,c->ar 、 gv[j],where), pushed*+ 。 addRep1yLongLong(), (lobj ？ 1istTypeLength (lobj ） (pushed) { char *event = (where = = LIST HEAD) ？ "lpush" signa1ModifiedKey(c,c->db,c->ar 、 gv[l]), 9 rpush" notifyKeyspaceEvent (NOTIFY LIST,event,c->ar 、 gv[l],c->db->id), server.dirty + = pushed void 1pushCommand(c1ient (c) { pushGener 、 icCommand(c,LIST HEAD),

      - 实现：object.c
        > ![示意图](../images/9a1043db8fa298c2.png)<br>图片文字（OCR）：229 230 231 232 233 234 235 236 ObJect.C robj *ct 、 eateQuick1istObj ect （ void) { quicklist *1 quickIistCreate(); robj * 0 createObject(OBJ LIST,I); o->encoding = OBJ_ENCODING QUICKLIST;

    - Redis7的List的一种编码格式

      - list用quicklist来存储，quicklist存储了一个双向链表，每个节点都是一个listpack

      - quicklist 

        - 是listpack和linkedlist的结合体

#### Set数据结构介绍

- 案例
  > Redis用intset或hashtable存储set。如果元素都是整数类型，就用intset存储。
  >
  > 如果不是整数类型，就用hashtable（数组+链表的存来储结构）。key就是元素的值，value为null。
  >
  > ![示意图](../images/c7ffaca156e38bdc.png)<br>图片文字（OCR）：12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > C 0 n 1g g e set- m a X- intset- entries 2 5 12 config set 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > OK 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > config get set- m a X- intset- entries S * set- m a X- intset- entries 3 12 7 ． 囗 ． 囗 ． 1 （ integer 〕 12 7 ． 囗 ． 囗 ． 1 intset 12 7 ． 囗 ． 囗 ． 1 （ integer 〕 12 7 ． 囗 ． 囗 ． 1 5 3 7 g > 5 3 7 g 5 3 7 g > 4 5 3 7 g s a d d s e t 1 12 3 ect encoding s a d d s e t 1 ect encoding 集 合 元 素 都 是 《 。 ng 《 。 ng 类 型 ． 并 且 元 素 个 ntset-entries 编碼 就 是 intset, 反 之 就 是 hashtable set set 《 hashtable 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > （ integer 〕 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g intset 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > （ integer 〕 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > 《 hashtable 12 7 ． 囗 ． 囗 ． 1 ： 5 3 7 g > S a d d S e t 2 g 2 2 3 3 7 2 囗 3 5 8 5 47 7 5 8 囗 7 ct encoding set 2 S a d d S e t 2 2 2 3 3 7 2 囗 3 5 8 5 47 7 5 8 囗 8 encoding set 2 0

  - set-proc-title 修改进程标题以显示一些运行时信息

- Set的两种编码格式

  - intset

  - hashtable 

- 源码分析

  - t_set.c
    > ![示意图](../images/b398e01055cc3f1f.png)<br>图片文字（OCR）：264 265 266 267 268 269 270 271 272 273 274 275 276 277 278 279 280 281 282v 283 284 285 286 287 288 void 卜 孬 44 （ 4 心 :client (c) { robj *set• 讠 亡 j, added set = 100kupKeylAh 、 ite(c->db,c->at 、 gv[l]); (set N U L L setTypeCreate(c->at 、 gv[2] ->ptr); set dbAdd(c->db,c->at 、 gv[l],set); for 、 （ set ->type ！ = 08 」 SET) { addReply(), 、 ed ．“ 、 ongtypeerr); 2 if （ ！ § § § 4 《 set ， c 一 〉 引 、 gv [ j ] 一 〉 ptr ） ） added++; (added) { signa1ModifiedKey(), c->db, C一〉引 、 gv[l]); notifyKeyspaceEvent(NOTIFY SET, "sadd",c->at 、 gv[l],c->db->id); server.dit 、 ty + = added• addReplyLongLong( ‰ added );![示意图](../images/fca5bd8a66e48240.png)<br>图片文字（OCR）：52v 54 56 57v 58 59 62v 63v 66v 68 69 73 76 亡 setTypeAdd 0 、 0bj *subject, sds value) { [ 0 g [ 0 llval• ub •ect—>encodin = 08 」 ENCODING HT { dict *ht subject->ptr; dictEntry *de dictAddRaw(ht, NULL); 千 (de) { dictSetKey(ht,de, sdsdup(value)); dictSetVa1(ht,de, N U L L r 、 etur 、 n 1 if （ ubject->encoding = 08 」 ENCODING INTSE if (isSdsRepresentab1eAsLongLong(va1ue,&11va1) 亡 8 亡 S C C S S subject->ptr = intsetAdd(subject->ptr,IIvaI,&success); (success) { / * Convert tO regular set when the intset contains * t00 (intsetLen(subject->ptr) > server.set max intset entries setTypeConvert(subject,OBJ_ENCODING HT r 、 etur 、 n 1 / * FaiIed tO get integer from object, convert tO regular set. setTypeConvert(subject,OBJ_ENCODING HT);

#### ZSet数据结构介绍

- 案例

  - redis6
    > 当有序集合中包含的元素数量超过服务器属性 server.zset_max_ziplist_entries 的值（默认值为 128 ），
    >
    > 或者有序集合中新添加元素的 member 的长度大于服务器属性 server.zset_max_ziplist_value 的值（默认值为 64 ）时，
    >
    > redis会使用跳跃表作为有序集合的底层实现。
    >
    > 否则会使用ziplist作为有序集合的底层实现
    >
    > ![示意图](../images/a3bbc361daa6ae38.png)<br>图片文字（OCR）：127 127 ． OK 127 ． OK 127 1 ） 2 ） 3 ） 4 ） 0 0 ． 1 ． 6379 > confi et zset* " Z set- max- ziplist- " 128 " " z set- max- ziplist- value" 默 认 嘲 置 O. O. 1 ： 6379 > config set z set- max- ziplist- entries 3 O. O. 1 ： 6379 > config set z set- max- ziplist- value 6 0 0 1 ． 6379 > confi et zset* " Z set- max- ziplist- " 3 " " z set- max- ziplist- value"
    >
    > ![示意图](../images/9971f736d03c6363.png)<br>图片文字（OCR）：127 0 0 1 ' 6379 > zadd zset1 80 a 70 b 90 C （ lnteger) 3 127 0 住 1 ' 637 " ziplist" （ lnteger) 127 0 0. 1 " skiplist （ lnteger) 127 0 住 1 ' 637 " ziplist" （ lnteger) 127 0 0. 1 ' 6379 > " skiplist" 127 ． O. O. 1 ： 6379 > ect encoding zset1 127 0 0 1 ' 6379 > zadd zset1 100 d 1 > object encoding zset1 127 0 0 1 ' 6379 > zadd zset2 80 aaaaa 1 Ject encoding zset2 127 0 0 1 ' 6379 > zadd zset2 80 aaaaaxxx 1 0 ct encoding zset2

  - redis7
    > ![示意图](../images/272ecefc1ada7679.png)<br>图片文字（OCR）：27 ． 0 ． 0 ． 七 6379 > config get zset* " zset- max- ziplist- value" " zset- max- ziplist- entries" " 128 " " zset- max- listpack- entries" " 128 " " zset- max- listpack- value" 0 ． 0 ． 七 6379 > config set zset- max- listpack- ent ries 3 127 ． OK 0 ． 0 ． 1 ： 6379 > config set zset- max- listpack- value 4 127 ． 127 ． 0 ． 0 ． 七 6379 > COn 1g ge ZSe * " zset- max- ziplist- value" 1 ） " zset- max- ziplist- entries" 3 ） 4 ） " zset- max- listpack- entries" 5 ） 6 ） " zset- max- listpack- value" 7 ） 127 ． 0 ． 0 ． 七 6379 >下面还有步骤
    >
    > ![示意图](../images/433b9d5a5d06f3dd.png)<br>图片文字（OCR）：0 ． 0 ． 七 6379 > config get zset* 127 ． " zset- max- ziplist- value" 1 ） " zset- max- ziplist- entries" 3 ） 4 〕 " zset- max- listpack- entries" 5 ） 6 ） " zset- max- listpack- value" 7 ） 127 ． 0 ． 0 ． 1 ： 6379 > ZADD zset1 80 a 90 b 95 C （ lnteger) 3 6379 > type zsetl 127 ． 0 ． 0 ． 七 127 ． 0 ． 0 ． 七 6379 > OB 」 ECT ENCODING zsetl 127 ． 0 ． 0 ． 七 6379 > zadd zset1 100 d lnte e r 1 27 ． 0 ． 0 ． 七 6379 > OB 」 ECT ENCODING zsetl " s ki list" 127 ． 0 ． 0 ． 七 6379 >

- ZSet的两种编码格式

  - redis6

    - ziplist

    - skiplist

  - redis7

    - listpack

    - skiplist

- redis6源码分析

  - t_zset.c
    > ![示意图](../images/43f2760bbe18959c.png)<br>图片文字（OCR）：COmmand S set internal encoding 卜 mory management Of The function does not it if needed. * / nvert the sorted from ziplist to hashtable+skiplist. take ownership Of the 'ele' SDS string, but copies 讠 亡 zsetAdd （ bj *zobj, doubLe score, sds e1e 讠 亡 *flags, doub *newscot 、 e ） { u 0 n options intO simple tO check va 0 S 。 （ *flags & ZAD INCR) ！ = 9 亡 ln C 讠 亡 nx = （ *flags & ZAD (X) ！ = 0 讠 亡 xx = （ *flags & ZAD (X) ！ = 9 *flags 9 ． / * bJe'II return 0 u 0 response flags. dOLlb CurSCOre; / * NaN a S input is a n e 0 00 0 regardless Of aII the other parameters. (isnan(score)) { *flags 2400 一 NA r 、 etur 、 n 9 * U date the sorted set accordin tO it s encoding. （ zobj ->encoding = OBJ_ENCODING_ZIPLIST) { ((eptr = zz1Find(Z0bj->ptr,e1e,&curscot 、 e)) ！ / * NX? Return, S a m e element already exists. *flags 》 240 一 N( 〕 P ； = NULL) {
    >
    > ![示意图](../images/d8a1ec2716048dcf.png)<br>图片文字（OCR）：/ * Optimize: check if the element is t00 large 0 0 the list * becomes t00 long *before* executing zzllnsert. * / zobj->ptr = zzllnsert(zobj->ptr,ele,score); (zzILength(zobj->ptr) 〉 server.zset max ziplist entries zsetConvert （ zobj , OBJ_ENCODING_SKIPLIST) ； *neWSCOre SCOre ； *flags *flags else if zob *ZS | ： ZADD ADDED; 1 | ： ZADD 「 ℃ 六 1 —>enCOdin zobj->ptr; = 08 」 ENCODING SKIPLIST zskipIistNode *znode dictEntry *de• dictFind(zs->dict,e1e); ()e ！ = NULL / * NX? Return, S a m e element already exists. *flags 卜 ZADD NOP; r 、 etur 、 n 1 C rS COre *(doubLe*)di ℃ tGetVa1(de);

- redis7源码分析

  - t_zset.c
    > ![示意图](../images/e1e5e0dc912836da.png)<br>图片文字（OCR）：1318 1319 1329 1321 1322 1323 1324 1325 1325 1327 1328 1329 1339 1331 1332 1333 1334 1335 1335 1337 1338 1339 1349 1341 1342 1343 1344 1345 1345 1347 1348 1349 1359 1351 1352 znt zsetAdd robj *zobj, doubLe score, sds e1e, options into simple t 0 check \ r S 。 ()n flags & ZADD IN INCR) ！ ln C int in flags, int *out flags, doubLe *newscore) { int nx = ()n flags int xx = ()n flags int gt = ()n flags int 1t = ()n flags *out flags CurSCOre, NaN a S input is & ZADD IN ） ！ & ZADD IN (X) ！ & ZADD IN (T) ！ & ZADD IN (T) ！ lde'll ret u rn ou r response flags. n e r r 0 r regardless Of 11 the other parameters. (isnan(score)) { *out flags = ZADD 0 訂 NAN retu rn 9 Update the sorted set according t 0 its e coding. (zobj ->encoding OB]_ENCODING LISTPACK { unsigned char *ep r, （ (eptr zz1Find(zobj ->ptr,ele,&cur 、 score)) ！ = NX? Return ， S me element already exists. *out flags 《 ： ZADD 0 訂 NOP, retu rn 1 NULL Prepare the S [ 0 r e for the increment if needed. (incr) { SCOre + = C u rS COre (isnan(score)) { *out flags 《 ： ZADD 0 訂 NAN retu rn 9

### 小总结

#### redis6类型-物理编码-对应表
> <br>
>
> ![示意图](../images/2809bcb2d049d81c.png)<br>图片文字（OCR）：REDIS STRING REDIS STRING REDIS STRING REDIS LIST REDIS LIST REDIS HASH REDIS HASH REDIS SET REDIS SET REDIS ZSET REDIS ZSET REDIS ENCODING INT REDIS ENCODING EM8STR REDIS ENCODING RAW REDIS ENCODING ZIPLIST REDIS ENCODING LINKEDLIST REDIS ENCODING ZIPLIST REOIS ENCODING HT REDIS ENCODING INTSET REDIS ENCODING HT REDIS ENCODING ZIPLIST REDIS ENCODING SKIPLIST 庄 甲 整 数 匾 现 的 字 荇 串 的 象 庄 甲 embstr 的 管 望 动 态 字 符 莘 窭 现 的 字 符 对 象 庄 甲 望 动 态 字 荇 窭 现 的 字 符 率 的 象 底 甲 压 缩 列 表 现 的 列 表 的 象 庄 甲 双 逆 表 现 的 列 表 的 象 底 甲 压 缩 列 表 现 的 晗 希 的 象 庄 甲 字 窦 现 的 晗 希 灯 象 底 甲 整 数 隼 台 现 的 隼 台 的 象 庄 甲 字 窦 现 的 圭 合 灯 象 底 甲 压 缩 列 表 现 的 有 圭 台 对 象 庄 甲 和 字 窭 现 的 苒 自 的 象

#### redis6数据类型对应的底层数据结构
> 1. 字符串
>
> int:8个字节的长整型。
>
> embstr:小于等于44个字节的字符串。
>
> raw:大于44个字节的字符串。
>
> Redis会根据当前值的类型和长度决定使用哪种内部编码实现。
>
> 2. 哈希
>
> ziplist(压缩列表):当哈希类型元素个数小于hash-max-ziplist-entries 配置(默认512个)、同时所有值都小于hash-max-ziplist-value配置(默认64 字节)时，
>
> Redis会使用ziplist作为哈希的内部实现，ziplist使用更加紧凑的 结构实现多个元素的连续存储，所以在节省内存方面比hashtable更加优秀。
>
> hashtable(哈希表):当哈希类型无法满足ziplist的条件时，Redis会使 用hashtable作为哈希的内部实现，因为此时ziplist的读写效率会下降，而hashtable的读写时间复杂度为O(1)。
>
> 3. 列表
>
> ziplist(压缩列表):当列表的元素个数小于list-max-ziplist-entries配置 (默认512个)，同时列表中每个元素的值都小于list-max-ziplist-value配置时 (默认64字节)，
>
> Redis会选用ziplist来作为列表的内部实现来减少内存的使 用。
>
> linkedlist(链表):当列表类型无法满足ziplist的条件时，Redis会使用 linkedlist作为列表的内部实现。quicklist  ziplist和linkedlist的结合以ziplist为节点的链表(linkedlist)
>
> 4. 集合
>
> intset(整数集合):当集合中的元素都是整数且元素个数小于set-max-intset-entries配置(默认512个)时，Redis会用intset来作为集合的内部实现，从而减少内存的使用。
>
> hashtable(哈希表):当集合类型无法满足intset的条件时，Redis会使用hashtable作为集合的内部实现。
>
> 5. 有序集合
>
> ziplist(压缩列表):当有序集合的元素个数小于zset-max-ziplist- entries配置(默认128个)，同时每个元素的值都小于zset-max-ziplist-value配 置(默认64字节)时，
>
> Redis会用ziplist来作为有序集合的内部实现，ziplist 可以有效减少内存的使用。
>
> skiplist(跳跃表):当ziplist条件不满足时，有序集合会使用skiplist作 为内部实现，因为此时ziplist的读写效率会下降。

#### redis6数据类型以及数据结构的关系
> <br>
>
> ![示意图](../images/da04be9354a80d18.png)<br>图片文字（OCR）：Redis 数 据 类 型 与 数 据 结 构 之 间 的 关 系 Hash 哈 希 表 List 双 端 链 表 压 缩 列 表 ZipList Sorted Set 跳 表 Set 哈 希 表 整 数 数 组 String 动 态 字 符 串

#### redis7数据类型以及数据结构的关系
> ![示意图](../images/099cca4866c947f8.png)<br>图片文字（OCR）：Redis 数 据 类 型 与 数 据 结 构 之 间 的 关 系 Hash 哈 希 表 listpack List quicklist redis7 版 本 2023 年 Sorted Set 跳 表 listpack Set 哈 希 表 整 数 数 组 String 动 态 字 符 串

#### redis数据类型以及数据结构的时间复杂度
> <br>
>
> ![示意图](../images/b5b372e024f6b191.png)<br>图片文字（OCR）：名 称 哈 希 表 跳 表 双 向 链 表 压 缩 列 表 整 数 数 组 时 间 复 杂 度 O(I) O(logN) O(N) O(N) O(N)

## skiplist跳表面试题

### 为什么引出跳表

#### 先从一个单链表来讲
> 对于一个单链表来讲，即便链表中存储的数据是有序的，如果我们要想在其中查找某个数据，也只能从头到尾遍历链表。
>
> 这样查找效率就会很低，时间复杂度会很高O(N)
>
> ![示意图](../images/054ce6bb7f7073d9.png)

#### 痛点
> ![示意图](../images/40ff13c98cf9f71b.png)<br>图片文字（OCR）：3 5 8 1 8 汶 我 们 比 较 8 次 数 组 和 涟 表 各 有 优 缺 点 链 表 谰 历 的 时 候 ， 时 间 复 杂 度 最 差 会 出 现 O （ N), 我 们 优 化 一 下 ， 尝 试 空 间 时 间 ， 给 链 表 加 个 索 引 ， 称 为 " 索 引 升 级 " ， 两 两 取 首 即 可 。
>
> <br>
>
> 解决方法：升维，也叫空间换时间。

- 优化
  > ![示意图](../images/0f7cc6ea36e6416e.png)<br>图片文字（OCR）：n/8 n/4 n/2 笙 彐 层 ， 2 的 彐 灰 方 等 于 8 笙 2 层 ， 2 的 2 灰 方 等 于 4 5 1 层 ， 2 的 1 次 方 等 于 2 3 5 8 数 组 和 链 表 各 有 优 缺 点 链 表 谰 历 的 时 候 ， 时 间 复 杂 度 最 差 会 出 现 O （ N), 我 们 优 化 一 下 ， 尝 试 空 间 时 间 ， 给 链 表 加 个 索 引 ， 称 为 " 索 引 升 级 " ， 两 两 取 首 即 可 。 20 20 20 20 一 层 ， 找 18 需 要 比 较 8 次
  >
  > 从这个例子里，我们看出，加来一层索引之后，查找一个结点需要遍历的结点个数减少了，也就是说查找效率提高了。

- 优化2

  - 画了一个包含64个结点的链表，按<br>照前面讲的这种思路，建立了五级索引
    > ![示意图](../images/2cc52a42997ca6fe.png)

### 是什么

#### 跳表是可以实现二分查找的有序链表
> <br>
>
> skiplist是一种以空间换取时间的结构。
>
> 由于链表，无法进行二分查找，因此借鉴数据库索引的思想，提取出链表中关键节点（索引），先在关键节点上查找，再进入下层链表查找，提取多层关键节点，就形成了跳跃表
>
> but
>
> 由于索引也要占据一定空间的，所以，索引添加的越多，空间占用的越多

#### 总结来讲 跳表 = 链表 + 多级索引

### 跳表时间+空间复杂度介绍

#### 跳表的时间复杂度
> 跳表查询的时间复杂度分析，如果链表里有N个结点，会有多少级索引呢？
>
> 按照我们前面讲的，两两取首。每两个结点会抽出一个结点作为上一级索引的结点，以此估算：
>
> 第一级索引的结点个数大约就是n/2，
>
> 第二级索引的结点个数大约就是n/4，
>
> 第三级索引的结点个数大约就是n/8，依次类推......
>
> 也就是说，第k级索引的结点个数是第k-1级索引的结点个数的1/2，那第k级索引结点的个数就是n/(2^k)
>
> ![示意图](../images/f9467338108e174a.png)<br>图片文字（OCR）：假 设 索 引 有 h 级 ， 最 高 级 的 索 引 有 2 个 结 点 。 通 过 上 面 的 公 式 ，
>
> ![示意图](../images/34a69d1db7366918.png)<br>图片文字（OCR）：我 们 可 以 得 到 n / （ 2h ） ： 2 ， 从 而 求 得 h=log2n-1
>
> ![示意图](../images/b384615182f22c9a.png)<br>图片文字（OCR）：如 果 包 含 原 始 链 表 这 一 层 ， 整 个 跳 表 的 高 度 就 是 log-zn
>
> ![示意图](../images/5fd92bb957149c07.png)<br>图片文字（OCR）：〗 0 的 20 h=log2n—l 0 0 (logn)

- 时间复杂度是O(logN)

#### 跳表的空间复杂度
> 跳表查询的空间复杂度分析
>
> 比起单纯的单链表，跳表需要存储多级索引，肯定要消耗更多的存储空间。那到底需要消耗多少额外的存储空间呢？
>
> 我们来分析一下跳表的空间复杂度。
>
> 第一步：首先原始链表长度为n，
>
> 第二步：两两取首，每层索引的结点数：n/2, n/4, n/8 ... , 8, 4, 2 每上升一级就减少一半，直到剩下2个结点,以此类推；如果我们把每层索引的结点数写出来，就是一个等比数列。
>
> ![示意图](../images/7d1f35fb9e049fd2.png)<br>图片文字（OCR）：讎 々 卜 为 n 争 亇 鲒 点 妯 | 亇 私 索 引 的 点 数 ：
>
> 这几级索引的结点总和就是n/2+n/4+n/8…+8+4+2=n-2。所以，跳表的空间复杂度是O(n) 。也就是说，如果将包含n个结点的单链表构造成跳表，我们需要额外再用接近n个结点的存储空间。
>
> 第三步：思考三三取首，每层索引的结点数：n/3, n/9, n/27 ... , 9, 3, 1 以此类推；
>
> 第一级索引需要大约n/3个结点，第二级索引需要大约n/9个结点。每往上一级，索引结点个数都除以3。为了方便计算，我们假设最高一级的索
>
> 引结点个数是1。我们把每级索引的结点个数都写下来，也是一个等比数列
>
> ![示意图](../images/34f762d4cff1c292.png)<br>图片文字（OCR）：讎 々 卜 为 n 亇 点 私 引 、
>
> 通过等比数列求和公式，总的索引结点大约就是n/3+n/9+n/27+…+9+3+1=n/2。尽管空间复杂度还是O(n) ，但比上面的每两个结点抽一个结点的索引构建方法，要减少了一半的索引结点存储空间。
>
> **所以空间复杂度是O(n)；**

- 所以空间复杂度是O(N)

### 优缺点
> **优点：**
>
> 跳表是一个最典型的空间换时间解决方案，而且只有在数据量较大的情况下才能体现出来优势。而且应该是读多写少的情况下才能使用，所以它的适用范围应该还是比较有限的
>
> **缺点：**
>
> 维护成本相对要高，
>
> 在单链表中，一旦定位好要插入的位置，插入结点的时间复杂度是很低的，就是O(1)
>
> but
>
> 新增或者删除时需要把所有索引都更新一遍，为了保证原始链表中数据的有序性，我们需要先找
>
> 到要动作的位置，这个查找操作就会比较耗时最后在新增和删除的过程中的更新，时间复杂度也是O(log n)

