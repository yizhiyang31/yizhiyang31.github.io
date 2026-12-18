# Redis10大数据类型

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis10大数据类型

> [返回总目录](../README.md) · [返回分支](README.md)


## which 10
> 官网：https://redis.io/docs/data-types/
>
> ![示意图](../images/7c90f8333509755f.png)<br>图片文字（OCR）：Redis is an open source (BSD licensed), in-memory data structure store used as a database, cache, message broker, and streaming engine. Redis provides data structures such as strings, hashes, lists, ets, sorted sets with range queries, bitmaps, hyperloglogs, geospatial indexes, and streams. Redis has bL 」 ilt-in replication, Lua scripting, LRU eviction, transactions, and different levels Of on-disk persistence, and provides high availability via Redis Sentinel and 」 tomatic partitioning with Redis Cluster.
>
> ![示意图](../images/0e190250a6bdd4eb.png)<br>图片文字（OCR）：redis Data types Tutorial Strings LlSts Sets Hashes Sorted sets Streams Geospatial HyperLogLog 81tmaps 8itfields USlng RedlS GET STARTED DOCS COMMANDS RESOURCES Redis data types COMMUNITY SUPPORT 苤 K Download Red is data types Overview Of d ata types supported by Redis Redis is a data StrL 」 CtL 」 re server. At its core, Redis provides a collection Of native data types that help YOL 」 solve a wide variety Of problems, from caching tO queuing ℃ event processing. Below is a short description Of each data type, with links tO broader overviews and command references. If you'd like tO try a comprehensive tL 」 torial, see the Redis data types tutorial. Core

### 一图
> ![示意图](../images/ac84fc84d6d9e82a.png)<br>图片文字（OCR）：hello № 囝 0110110101t0111101101101 CA>B>C>CJ { 吕 < C } {A:I, 陟 C•3} 01101101 01101111 01101101 Bitmap BitGield Hash List Sorted 。 s 卩 引 Hyper103 Stream

### 提前声明

#### 这里说的数据类型是value的数据类型，key的类型都是字符串

### 分别是

#### redis字符串（String）
> String（字符串）
>
> string是redis最基本的类型，一个key对应一个value。
>
> string类型是二进制安全的，意思是redis的string可以包含任何数据，比如jpg图片或者序列化的对象 。
>
> string类型是Redis最基本的数据类型，一个redis中字符串value最多可以是512M

#### redis列表（List）
> List（列表）
>
> Redis列表是简单的字符串列表，按照插入顺序排序。你可以添加一个元素到列表的头部（左边）或者尾部（右边）
>
> 它的底层实际是个双端链表，最多可以包含 2^32 - 1 个元素 (4294967295, 每个列表超过40亿个元素)

#### redis哈希表（Hash）
> Redis hash 是一个 string 类型的 field（字段） 和 value（值） 的映射表，hash 特别适合用于存储对象。
>
> Redis 中每个 hash 可以存储 2^32 - 1 键值对（40多亿）
>
> <br>

#### redis集合（Set）
> Set（集合）
>
> Redis 的 Set 是 String 类型的无序集合。集合成员是唯一的，这就意味着集合中不能出现重复的数据，集合对象的编码可以是 intset 或者 hashtable。
>
> Redis 中Set集合是通过哈希表实现的，所以添加，删除，查找的复杂度都是 O(1)。
>
> 集合中最大的成员数为 2^32 - 1 (4294967295, 每个集合可存储40多亿个成员)

#### redis有序集合（ZSet）
> zset(sorted set：有序集合)
>
> Redis zset 和 set 一样也是string类型元素的集合,且不允许重复的成员。
>
> 不同的是每个元素都会关联一个double类型的分数，redis正是通过分数来为集合中的成员进行从小到大的排序。
>
> zset的成员是唯一的,但分数(score)却可以重复。
>
> zset集合是通过哈希表实现的，所以添加，删除，查找的复杂度都是 O(1)。 集合中最大的成员数为 2^32 - 1
>
> <br>

#### redis地理空间（GEO）
> Redis GEO 主要用于存储地理位置信息，并对存储的信息进行操作，包括
>
> <br>
>
> 添加地理位置的坐标。
>
> 获取地理位置的坐标。
>
> 计算两个位置之间的距离。
>
> 根据用户给定的经纬度坐标来获取指定范围内的地理位置集合

#### redis基数统计（HyperLogLog）
> HyperLogLog 是用来做基数统计的算法，HyperLogLog 的优点是，在输入元素的数量或者体积非常非常大时，计算基数所需的空间总是固定且是很小的。
>
> 在 Redis 里面，每个 HyperLogLog 键只需要花费 12 KB 内存，就可以计算接近 2^64 个不同元素的基 数。这和计算基数时，元素越多耗费内存就越多的集合形成鲜明对比。
>
> 但是，因为 HyperLogLog 只会根据输入元素来计算基数，而不会储存输入元素本身，所以 HyperLogLog 不能像集合那样，返回输入的各个元素。

#### redis位图（bitmap）
> ![示意图](../images/eccbe090f8f3da29.png)<br>图片文字（OCR）：， 我 们 可 以 称 之 为 位 图 ） Bit arrays ()r Slmply bitmaps 00 到 00000 一 个 字 节 （ 一 个 byte ） = 8 位 上 图 山 许 许 多 多 的 小 格 子 组 成 ， 每 一 个 格 子 里 面 只 能 放 或 者 0 ， 用 它 来 判 断 Y / N 状 态 说 的 专 业 点 ， 每 一 个 个 小 格 子 就 是 一 个 个 bit
>
> <br>
>
> 由0和1状态表现的二进制位的bit数组

#### redis位域（bitfield）
> 通过bitfield命令可以一次性操作多个比特位域(指的是连续的多个比特位)，它会执行一系列操作并返回一个响应数组，这个数组中的元素对应参数列表中的相应操作的执行结果。
>
> 说白了就是通过bitfield命令我们可以一次性对多个比特位域进行操作。

#### redis流（Stream）
> Redis Stream 是 Redis 5.0 版本新增加的数据结构。
>
> <br>
>
> Redis Stream 主要用于消息队列（MQ，Message Queue），Redis 本身是有一个 Redis 发布订阅 (pub/sub) 来实现消息队列的功能，但它有个缺点就是消息无法持久化，如果出现网络断开、Redis 宕机等，消息就会被丢弃。
>
> <br>
>
> 简单来说发布订阅 (pub/sub) 可以分发消息，但无法记录历史消息。
>
> <br>
>
> 而 Redis Stream 提供了消息的持久化和主备复制功能，可以让任何客户端访问任何时刻的数据，并且能记住每一个客户端的访问位置，还能保证消息不丢失

## 哪里去获得redis常见数据类型操作命令

### 官网英文

#### https://redis.io/commands/

### 中文

#### http://www.redis.cn/commands.html

## Redis 键(key)

### 常用
> ![示意图](../images/34078adfb7a1fc8d.png)<br>图片文字（OCR）：4 5 9 1 0 12 1 3 14 15 1 巧 OEL ke 00 令 于 在 key 存 在 key. O LJ M P ke'/ 列 化 焙 罡 key ， 卉 返 回 披 手 列 化 的 值 ： EXISTS ke'/ 裣 洁 定 key 杲 否 存 在 EXPIRE ke'/ seconds 力 洁 罡 key 过 期 盯 河 。 EXPIREAT kev timestamo EXPIREAT 的 作 EXPIRE 以 ， 都 于 力 key 过 期 盯 河 。 u NIX 盯 河 犀 t()n timestamp). PEXPIRE kev m 刂 e CO n ds 过 key 的 过 期 盯 到 Z 以 呈 秒 i 十 ： PEXPIREAT ke•,' milliseconds-timestamo 过 key 期 盯 河 的 盯 河 〔 un timestamp) 以 呈 秒 汁 KEYS oattern 珩 符 台 洁 定 〔 pattern,bät key 。 M OVE kev,' d b 樗 兰 前 数 据 的 key 移 前 坚 自 定 的 数 据 0 0 兰 中 。 PERSIST ke',' 移 key 的 过 期 盯 河 ， key 持 久 扌 寺 。 PTTL ke',' 以 呈 秒 力 苤 0 返 回 key 的 《 丰 的 过 期 盯 河 。 TTL ke',' 以 秒 力 苤 位 ， 返 回 洁 罡 key 的 《 生 存 盯 河 《 TTL ： time t0 到 。 RANOOMKEY 从 兰 前 数 据 中 随 机 返 回 一 个 key 。 RENAME key newkey 0 改 key 的 称 RENAMENX key newkey 仅 兰 newkey 不 存 在 盯 ， 樗 key 改 力 newkey 。 TYPE key 返 巨 key 所 存 的 值 的 型 ： 不 在 于 EXPIREAT 0 令 蓥 到 的 河 数 -

### 案例

#### keys *

- 查看当前库所有的key

#### exists key

- 判断某个key是否存在

#### type key

- 查看你的key是什么类型

#### del key

- 删除指定的key数据

#### unlink key

- 非阻塞删除，仅仅将keys从keyspace元数据中删除，真正的删除会在后续异步中操作。

#### ttl key

- 查看还有多少秒过期，-1表示永不过期，-2表示已过期

#### expire key 秒钟

- 为给定的key设置过期时间
  > 设置 Key 过期时间，默认-1表示永不过期，-2表示已过期
  >
  > Redis 的过期时间设置有四种形式：
  >
  > • EXPIRE 秒——设置指定的过期时间(秒)，表示的是时间间隔。
  >
  > • PEXPIRE 毫秒——设置指定的过期时间，以毫秒为单位，表示的是时间间隔。
  >
  > • EXPIREAT 时间戳-秒——设置指定的 Key 过期的 Unix 时间，单位为秒，表示的是时间/时刻。
  >
  > • PEXPIREAT 时间戳-毫秒——设置指定的 Key 到期的 Unix 时间，以毫秒为单位，表示的是时间/时刻。
  >
  > expire key seconds [NX|XX|GT|LT]

#### move key dbindex【0-15】

- 将当前数据库的 key移动到给定的数据库 db 当中

#### select dbindex

- 切换数据库【0-15】，默认为0

#### dbsize

- 查看当前数据库key的数量

#### flushdb

- 清空当前库

#### flushall

- 通杀全部库

## 数据类型命令及落地运用

### 官网命令大全网址　标记：urn:mindjet:ExclamationMark

#### 英文

- https://redis.io/commands/

#### 中文

- http://www.redis.cn/commands.html

### 备注

#### 命令不区分大小写，而key是区分大小写的

#### 永远的帮助命令，help @类型

- help @string

- help @list

- help @hash

- help @hyperloglog

- 。。。。。。

### Redis字符串(String)
> 官网地址：https://redis.io/docs/data-types/strings/
>
> <br>
>
> ![示意图](../images/5d140d258cbfc20e.png)<br>图片文字（OCR）：Red is Strings lntroduction tO Redis strings Redis strings store seqL 」 ences Of bytes, including text, serialized objects, and binary arrays. AS such, strings are the most basic Redis data type. They're often used for caching, but they support additional fL 」 nctionality that lets you implement counters and perform bitwise operations, t00 ．
>
> <br>
>
> ![示意图](../images/eb61d7b781913a75.png)<br>图片文字（OCR）：Limits By default, a single Redis string can be a maximum of 512 MB.

#### 常用
> ![示意图](../images/9b2739a464fee7e3.png)<br>图片文字（OCR）：2 4 5 6 7 8 9 1 0 1 1 12 1 3 SET key value 谩 1 旨 key 的 后 GET key 蔌 取 1 旨 key 的 后 。 GETRANGE key start end 返 回 key 中 字 符 翠 后 的 子 字 符 GETSET key value *%É*key 的 值 谩 六 v 血 旧 卉 返 回 key 的 旧 d v ： GETBIT key offset 对 key 所 储 存 的 字 符 串 匾 ， 蔌 取 1 旨 廡 量 上 的 0 （ bit 龙 MGET keyl [key2..l 蔌 取 所 苒 （ 一 个 或 多 个 定 key 的 值 ． SETBIT key offset value 对 key 所 储 存 的 字 符 串 匾 ， 谩 或 适 汾 幅 定 倨 移 量 上 的 位 （ bit 龙 SETEX key seconds value value 关 联 到 key 。 荠 key 的 过 时 间 设 为 seconds （ 以 秒 为 望 0 龙 SETNX key value 只 有 在 key 不 存 在 时 谩 key 的 思 SETRANGE key offset value 甲 value 0 数 渔 巪 洁 定 key 所 存 的 字 符 莘 匾 。 从 倨 愣 量 offset 开 始 。 STRLEN key 返 回 key 所 陸 存 的 字 符 莘 值 的 长 ． MSET key value [key value 一 ] 同 时 谩 一 个 或 多 个 key-value MSETNX key value [key value 一 ] 同 时 谩 一 个 或 多 个 key-value 的 。 兰 且 仅 当 所 有 洁 key 都 不 存 在 PSETEX key milliseconds value 这 个 命 0 和 SETEX 0 似 ， 但 它 以 秒 为 望 位 到 key 的 生 存 时 闫 。 而 不 是 SETEX 命 0 那 ， 以 秒 为 望 0
>
> ![示意图](../images/0692538be4edab10.png)<br>图片文字（OCR）：1 5 18 19 20 INCR key 将 key 中 储 存 的 数 字 值 唁 一 INCRBY key increment key 所 储 存 的 后 加 上 的 庭 量 匾 〔 increment INCRBYFLOAT key increment 将 key 所 储 存 的 后 加 上 的 占 唁 量 后 （ increment 冫 DECR key 将 key 中 储 存 的 数 字 值 0 一 。 DECRBY key decrement key 所 赭 存 的 值 卉 洁 的 量 值 （ decrement 〕 APPEND key value 如 果 key 已 经 存 在 荠 且 是 一 个 字 符 莘 ， APPENO 命 0 v 血 旧 溜 加 到 key 原 的 值 的 苄 过 ．

#### 单值单value

#### 案例

- 最常用

  - set key value
    > set key value [NX|XX] [GET] [EX seconds|PX milliseconds|EXAT unix-time-seconds|PXAT unix-time-milliseconds|KEEPTTL]
    >
    > ![示意图](../images/c0e9436e84f43ca2.png)<br>图片文字（OCR）：命 令 有 “ 、 “ 、 、 xx 以 及 五 个 可 选 参 数 ， 其 中 KEEPTTL 2 ． 6 ． 12 版 本 添 加 的 可 选 参 数 。 · 艹 亠 nds ： 以 杪 为 单 位 设 置 过 期 时 间 · “ m 巨 艹 亠 nds ： 以 亳 秒 为 单 位 设 置 过 期 时 间 KEEPTTL 为 6 ． 0 版 本 添 加 的 可 选 参 数 ， 其 它 为 · “ m “ “ ： 设 置 以 杪 为 单 位 的 UN x 时 间 戳 所 对 应 的 时 间 为 过 期 时 间 · “ “ m 过 巨 艹 亠 nds 一 0 艹 5 “ mp ： 设 置 以 亳 秒 为 单 位 的 “ IX 时 间 戳 所 对 应 的 时 间 为 过 期 时 间 ： 键 不 存 在 的 时 候 设 置 键 值 键 存 在 的 时 候 设 置 键 值 旺 “ “ ： 保 留 设 置 前 指 定 键 的 生 存 时 间 · ： 返 回 指 定 键 原 本 的 值 ， 若 键 不 存 在 时 返 回 n 谊 s 命 令 使 用 “ 、 “ 、 参 数 ， 其 效 果 等 同 于 命 令 。 根 据 官 方 文 档 的 描 述 ， 未 来 版 本 SETEX 、 PSETEX 、 中 SETEX 、 PSETEX 、 SETNX 叾 0 《 > 刂 ． 自 老 亻 《 衤 皮 氵 甸 氵 。 、 “ “ 以 及 G 为 Red 5 6 ． 2 新 增 的 可 选 参 数 。 返 回 值 设 置 成 功 则 返 回 “ ： 返 回 n “ 为 未 执 行 命 令 ， 如 不 满 足 、 “ 条 件 等 。 若 使 用 参 数 ， 则 返 回 该 键 原 来 的 值 ， 或 在 键 不 存 在 时 返 回 二 上 。
    >
    > <br>
    >
    > 如何获得设置指定的 Key 过期的 Unix 时间，单位为秒
    >
    > | System.***out***.println(Long.*toString*(System.*currentTimeMillis*()/1000L)); |
    > | --- |

    - keepttl
      > ![示意图](../images/4f89342472962364.png)<br>图片文字（OCR）：27 ． 0 ． 0 ． 1 ： 6379 > set 27 ． 0 ． 0 ． 1 ： 6379 > ttl lnteger) 29 27 ． 0 ． 0 ． 七 6379 > ttl lnteger) 26 27 ． 0 ． 0 ． 1 ： 6379 > set 27 ． 0 ． 0 ． 1 ： 6379 > ttl lnte e r 127 ． 0 ． 0 ． 七 6379 > （ error) ERR unknown 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > del lnte e r 1 127 ． 0 ． 0 ． 七 6379 > set OK 127 ． 0 ． 0 ． 1 ： 6379 > ttl （ lnteger) 26 127 ． 0 ． 0 ． 1 ： 6379 > set OK 127 ． 0 ． 0 ． 1 ： 6379 > ttl （ lnteger) 16 127 ． 0 ． 0 ． 1 ： 6379 > k1 VI ex 30 k1 k1 k1 V2 k1 command k1 k1 VI ex 30 k1 k1 v111 keepttl k1 with args beginning with:

  - get key

- 同时设置/获取多个键值

  - MSET key value [key value ....]

  - MGET key [key ....]

  - mset/mget/msetnx
    > <br>
    >
    > mset:同时设置一个或多个 key-value 对。
    >
    > ![示意图](../images/e75cbede77e1bfd4.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > flushdb 0 〖 127 、 0 、 0 、 1 ： 637g > keys (empty 1 i s t 0 r set 127 、 0 、 0 、 1 ： 637g mset keyl aa key2 bb key3 c c 0 〖 127 、 0 、 0 、 1 ： 637g > mget keyl key2 key3 2 ） 3 ） C C 127 、 0 、 0 、 1 ： 6379 >
    >
    > <br>
    >
    > mget:获取所有(一个或多个)给定 key 的值。
    >
    > ![示意图](../images/8c8133b5d6ed78e3.png)<br>图片文字（OCR）：root@cloud ： /usr/local/bin 件 (E) 绗 (E) 香 U 终 端 O 帮 助 127 、 0 、 0 、 1 ： 637g > keys 1 ） 'key2 2 ） 'keyS' 3 ） 'keyl' 'key3' 127 、 0 、 0 、 1 ： 637g > get keyl key2 error) ERR wrong number of arguments for 127 、 0 、 0 、 1 ： 637g > mget ke Y 1 ke y2 keyd 1 ） 》 30 、 21 2 ） 3 ） 127 、 0 、 0 、 1 ： 637g > get
    >
    > <br>
    >
    > msetnx:同时设置一个或多个 key-value 对，当且仅当所有给定 key 都不存在。
    >
    > ![示意图](../images/e5b978f97938bde0.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > flushdb 0 〖 127 、 0 、 0 、 1 ： 637g msetnx kl (integer) 127 、 0 、 0 、 1 ： 637g > get kl 127 、 0 、 0 、 1 ： 637g > get k2 127 、 0 、 0 、 1 ： 637g > get k3 127 、 0 、 0 、 1 ： 637g > msetnx k2 0 0 ． 1 ： 6379 > (nil) 127 ． 0 aa k2 bb bb k3 c c e r
    >
    > <br>
    >
    > <br>

- 获取指定区间范围内的值

  - getrange/setrange
    > <br>
    >
    > getrange:获取指定区间范围内的值，类似between......and的关系
    >
    > 从零到负一表示全部
    >
    > <br>
    >
    > ![示意图](../images/f8f6fdf35fefce9c.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 637g > s e t keyS 127 ． 0 ． 0 ． 1 ： 637g > GETRANGE 衲 abcd1234 127 ． 0 ． 0 ． ： 637g > GETRANGE abc 127 ． 0 ． 0 ． ： 037g > abcd1234 keyS 0 一 ] keyS 0 2
    >
    > <br>
    >
    > <br>
    >
    > setrange设置指定区间范围内的值，格式是setrange key值 具体值
    >
    > ![示意图](../images/5557396b0f38c6c5.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 637g > get keyS 到 abcd1234 127 ． 0 ． 0 ． 1 ： 637g SETRANGE (integer) 8 127 ． 0 ． 0 ． 1 ： 637g > get keyS axxx1234 127 ． 0 ． 0 ． 1 ： 637g > keyS

- 数值增减

  - 一定要是数字才能进行加减

  - 递增数字

    - INCR key

  - 增加指定的整数

    - INCRBY key increment

  -  递减数值

    - DECR key

  - 减少指定的整数

    - DECRBY key decrement

- 获取字符串长度和内容追加

  - STRLEN key

  - APPEND key value

- 分布式锁
  > <br>
  >
  > ![示意图](../images/da3cfaa96af9a1e0.png)<br>图片文字（OCR）：set key value [EX seconds] [ PX milliseconds] CNX XX] · EX: key 在 多 少 秒 之 后 过 · PX ： key 在 多 少 秒 之 后 过 期 · NX 当 k 的 时 候 ， 才 创 Ekey ， 效 果 等 同 于 setnx · XX ： 当 ke姬@笥时候 ， 禮 盖 key 127 “ 0 ． 0 ． 1 ： 6379 > set lock pay ex 19 OK 127 ． 0 ． 0 ． 1 ： 6379 > get lock OK (nil) 127 ． 9 ． 9 ． 1 ： 6379 > get lock (nil) NX 127 ． 9 ． 9 ． 1 ： 6379 > set lock order ex 19 NX 127 ． 9 ． 0 ． 1 ： 6379 > set 10 （ k pay ex 19 NX 127 ． 9 ． 9 ． 1 ： 6379 >

  - setnx key value

  -  setex(set with expire)键秒值/setnx(set if not exist)
    > setex:设置带过期时间的key，动态设置。
    >
    > setex 键 秒值 真实值
    >
    > ![示意图](../images/fc3723bc04b428e8.png)<br>图片文字（OCR）：15 he 110 0 〖 (integer) he 1 lo 127 、 0 、 0 、 1 ： 637g > (integer) 6 127 、 0 、 0 、 1 ： 637g > (integer) 一 2 127 、 0 、 0 、 1 ： 637g > (integer) 一 2 127 、 0 、 0 、 1 ： 637g 127 、 0 、 0 、 1 ： 637g > setex kl 127 、 0 、 0 、 1 ： 637g > ttl kl 12 127 、 0 、 0 、 1 ： 637g > get kl ttl kl ttl kl ttl kl get kl
    >
    > setnx:只有在 key 不存在时设置 key 的值。
    >
    > ![示意图](../images/58fe8e9d3765223f.png)<br>图片文字（OCR）：． 6379 > setnx kl he 110 127 ． 0 ． 0 、 1 (integer) 127 、 0 ． 0 、 1 ： 6379 > setnx kl he 1102 (integer) 0 127 、 0 ． 0 、 1 ： 6379 >

  - 下半场-高阶篇详细深度讲解，不要错过，^_^

- getset(先get再set)
  > <br>
  >
  > getset:将给定 key 的值设为 value ，并返回 key 的旧值(old value)。
  >
  > 简单一句话，先get然后立即set
  >
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/1d590f683a4a49be.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > get kl he 1 lo 127 、 0 、 0 、 1 ： 637g > getset kl he 1 lo 127 、 0 、 0 、 1 ： 637g > get kl atguigu 127 、 0 、 0 、 1 ： 637g > atguigu

- 应用场景

  - 比如抖音无限点赞某个视频或者商品，点一下加一次
    > ![示意图](../images/7dfd66cd9a26489e.png)<br>图片文字（OCR）：127 0 0 1 ' 6379 > INCR items. 1 （ lnteger) 1 127 0 0. 1 ： 6379 > INCR items: 1 （ integer) 2 127 0 0 1 ' 6379 > INCR items: 1 （ lnteger) 3

  - 是否喜欢的文章
    > | 阅读数：只要点击了rest地址，直接可以使用incr key 命令增加一个数字1，完成记录数字。 |
    > | --- |
    >
    > ![示意图](../images/1c4c1afafe128d4c.png)<br>图片文字（OCR）：天 涯 时 事 > “ 支 持 天 涯 ， 感 谢 大 家 ！ 凸 喜 欢 作 者 7 9 人 喜 欢 过 0 0 興 到 阅 读 5 1 万 甴 分 享 至 高 14 〕 9 0 在 看 〕 331

### Redis列表(List)
> <br>
>
> ![示意图](../images/fe1487e47344062c.png)<br>图片文字（OCR）：Redis Lists TO explain the List data type it's better tO start with 3 little bit of theory, as the term 0505 often used in 3 n improper way information technology folks. or instance ， Python Lists" are not what the n 3 m e may suggest (Linked Lists), but rather Arrays (the 53 m e data type is called Array in Ruby 彐 〔 tu 引 ， ). From 3 very general point Of view a List is just a sequence of ordered elements: 10201 ， 2 ， 3 is 3 list. 8ut the properties Of a List implemented using a n Array 3 化 very' different from the properties Of 3 List implemented using 3 Linked 05 亡 Redis lists are implemented via Linked Lists. This m ea n 5 that even if you have millions of elements inside 3 05 《 the operation 酊 adding a new element in the head 0 r in the tail of the list is performed CO 门 5 亡 引 过 tim 巳 The speed of adding 3 new element with the LPIJSH command to the head of a list 轟 “ th ten elements is the 53 m e 3 5 adding a n element to the head of list with 1 0 million elements 、 What's the downside? Accessing a n element by de 戈 is very fast in lists implemented with a n Array (constant time indexed a 〔 〔 es 引 and not 50 稔 st in lists implemented by linked lists (where the operation requires a n amount of work proportional to the index of the a 〔 〔 E55E0 element). Redis Lists 3 化 implemented with linked lists because for a 03t3b35e system it is 〔 ruci 剖 tO be 彐 b tO 300 elements tO 3 very long list in 3 very fast way. Another strong 3 小 / antag 巳 3 5 you 目 S e e in a moment, is that Redis Lists can be taken at constant length in constant time. When fast a 〔 〔 E55 tO the middle Of a large 〔 0 〔 tion of elements is important, there is a different data structure that can be used, [ 引 飞 d sorted sets. Sorted sets will be covered later in t05 tutorial. First Steps with Redis Lists The LPIJSH command adds a new element intO 3 list, on the left ()t the head), while the RPIJSH command adds 3 n ew element intO 3 list ,on the right ()t the tail). Finally the LRANG E command extracts ranges Of elements 0 ℃ m lists:

#### 常用
> ![示意图](../images/042e8cac490c057e.png)<br>图片文字（OCR）：2 4 5 6 7 8 9 1 0 BLPOP keyl [key2 ] timeout 土 卉 取 列 的 一 个 元 ， 如 果 列 丢 有 元 柰 会 阻 塞 列 直 到 等 待 超 时 豇 发 现 可 彈 匕 元 豪 六 止 ． BRPOP keyl [key2 ] timeout 移 土 卉 取 列 的 一 个 元 景 ， 如 果 列 丢 有 元 矣 泪 塞 列 丢 直 到 等 待 超 时 或 发 现 可 弳 匕 元 柰 为 止 ： BRPOPLPLISH source destination timeout 从 列 丢 中 彈 土 一 个 匾 将 彈 土 的 元 豪 过 入 到 分 一 个 列 中 荠 返 回 它 。 如 果 列 沿 有 元 会 《 且 塞 列 丢 直 到 等 待 超 时 或 发 现 可 逆 土 元 柰 为 止 ： LINDEX key index 涯 过 索 引 取 列 丢 中 的 元 LINSERT key BEFOREIAFTER pivot value 在 列 丢 的 元 前 或 者 过 入 元 景 LLEN key 蔌 取 列 长 LPOP key 移 土 卉 讦 取 列 的 笙 一 个 元 LPUSH key valuel 、 引 ue2 ] 将 一 个 豇 多 个 后 入 到 列 头 部 LPUSHX key value 将 一 个 豇 多 个 后 入 到 已 存 在 的 列 头 部 LRANGE key start stop 蔌 取 列 唯 定 范 苤 丙 的 元
>
> ![示意图](../images/848b92ae35904f54.png)<br>图片文字（OCR）：1 3 14 1 5 16 17 LREM key count value 涂 列 元 LSET key index value 涯 过 索 引 沿 列 丢 元 的 后 LTRIM key start stop 对 一 个 列 注 行 修 m ） 就 是 说 ， 让 列 只 保 兰 幅 定 区 河 的 的 元 ， 不 在 定 区 闫 之 的 的 元 RPOP key 移 涂 卉 讦 取 列 一 个 元 RPOPLPUSH source destination 涂 列 的 最 一 个 元 卖 。 卉 该 元 添 加 到 另 一 个 列 荠 返 回 RPUSH key valuel 、 引 ue2 ] 在 列 丢 中 加 一 个 豇 多 个 后 RPUSHX key value 为 已 存 在 的 列 添 芤 眉

#### 单key多value

#### 简单说明
> 一个双端链表的结构，容量是2的32次方减1个元素，大概40多亿，主要功能有push/pop等，一般用在栈、队列、消息队列等场景。
>
> left、right都可以插入添加；
>
> 如果键不存在，创建新的链表；
>
> 如果键已存在，新增内容；
>
> 如果值全移除，对应的键也就消失了。
>
> - 它的底层实际是个**双向链表，对两端的操作性能很高，通过索引下标的操作中间的节点性能会较差。**
>
> ![示意图](../images/959f7d018ff24cee.png)

#### 案例

-  lpush/rpush/lrange

-  lpop/rpop
  > <br>
  >
  > ![示意图](../images/d6c2b836ce1e02bd.png)<br>图片文字（OCR）：127 、 0 、 0 、 2 ） 、 3 、 2 127 、 0 、 0 、 127 、 0 、 0 、 、 3 2 ） 、 2 127 、 0 、 0 、 127 、 0 、 0 、 、 3 2 ） 、 2 127 、 0 、 0 、 ： 637g > LRANGE listl ： 637g lpop listl ： 637g > LRANGE listl ： 637g > rpop listl ： 637g > LRANGE listl ： 637g > 0 0 0
  >
  > <br>

-  lindex，按照索引下标获得元素(从上到下)
  > <br>
  >
  > 通过索引获取列表中的元素 lindex key index
  >
  > <br>
  >
  > ![示意图](../images/7661ccf907ad867f.png)<br>图片文字（OCR）：127 、 0 、 127 ． 0 、 0 0 、 ： 6379 > lindex 1i5t2 3 ． 1 ： 637g > lindex 1i5t2 2 ： 637g >

-  llen

  - 获取列表中元素的个数

-  lrem key 数字N 给定值v1    解释(删除N个值等于v1的元素)
  > <br>
  >
  > * 从left往right删除2个值等于v1的元素，返回的值为实际删除的数量
  >
  > *  LREM list3 0 值，表示删除全部给定的值。零个就是全部值
  >
  > <br>
  >
  > ![示意图](../images/3e5264c5319a1e6b.png)<br>图片文字（OCR）：2 ） 动 127 、 0 、 0 、 1 ： 637g > lpush 1ist3 v 1 v 1 (integer) 8 127 、 0 、 0 、 1 ： 637g > LRANGE 1ist3 0 127 、 0 、 0 、 1 ： 637g > LREM 1ist3 2 v 1 2 127 、 0 、 0 、 1 ： 637g > LRANGE 1ist3 0 v 1 v2 v3 v3 v4 vS 、 5 、 31 、 3 、 2 (integer) 2 ） 动 、 5 、 3 、 3 、 21
  >
  > <br>

-  ltrim key 开始index 结束index，截取指定范围的值后再赋值给key
  > <br>
  >
  > ltrim：截取指定索引区间的元素，格式是ltrim list的key 起始索引 结束索引
  >
  > <br>
  >
  > ![示意图](../images/e74fc42f68308bbc.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > lpush listl 0 1 (integer) 10 127 、 0 、 0 、 1 ： 637g > LRANGE listl 0 1 ） 2 ） 3 ） 5 ） 6 ） 7 ） 8 ） " 21 10 ） 127 、 0 、 0 、 1 ： 637g LTRI M listl 3 5 0 〖 127 、 0 、 0 、 1 ： 637g > LRANGE listl 0 2 ） 3 ） 127 、 0 、 0 、 1 ： 637g > 2 3 4 5 6 7 8 9

-  rpoplpush 源列表 目的列表
  > <br>
  >
  > 移除列表的最后一个元素，并将该元素添加到另一个列表并返回
  >
  > <br>
  >
  > ![示意图](../images/831d798e4aa047b8.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 2 ） 127 ． 0 ． 0 ． 2 ） 3 ） 4 ） 5 ） 4 ： 637g > ： 637g > ： 637g > RPOPLPUSH ] ． ist2 ] ． ist3 LRANGE LRANGE ] ． ist2 ] ． ist3 0 0

-  lset key index value
  > <br>
  >
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/920e7ac7ea1e65e9.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > LRANGE 1ist3 0 2 ） 3 ） mysql' 5 ） mysql 6 ） 7 ） 10 ） " 21 127 、 0 、 0 、 1 ： 637g > lset 1ist3 2 C 十 十 0 〖 127 、 0 、 0 、 1 ： 637g > LRANGE 1ist3 0 一 1 2 ） 3 ） ℃ 十 十 5 ） mysql' 6 ） 7 ）

-  linsert key  before/after 已有值 插入的新值
  > <br>
  >
  > 在list某个已有值的前后再添加具体值
  >
  > <br>
  >
  > ![示意图](../images/da7e0624e5bec636.png)<br>图片文字（OCR）：27 、 0 、 0 、 1 ： 637g > LPUSH 1ist3 1 2 a b c 3 d 5 (integer) 8 27 、 0 、 0 、 1 ： 637g > LRANGE 1ist3 0 一 1 27 、 0 、 0 、 1 ： 637g > LI NSERT 1ist3 before 3 orac le (integer) 9 27 、 0 、 0 、 1 ： 637g > LRANGE 1ist3 0 一 1 27 、 0 、 0 、 1 ： 637g > LI NSERT 1ist3 before orac le mysql (integer) 10

- 应用场景

  - 微信公众号订阅的消息
    > 1 大V作者李永乐老师和CSDN发布了文章分别是 11 和 22
    >
    > 2 阳哥关注了他们两个，只要他们发布了新文章，就会安装进我的List
    >
    > lpush likearticle:阳哥id    11 22
    >
    > 3 查看阳哥自己的号订阅的全部文章，类似分页，下面0~10就是一次显示10条
    >
    > lrange likearticle:阳哥id 0 9
    >
    > ![示意图](../images/44e127b004f54f69.png)<br>图片文字（OCR）：中 国 移 动 “ 中 国 联 通 < 订 阅 号 消 息 李 永 乐 老 师 3 但 朋 友 读 过 病 毒 " 了 吗 ？ 文 章 《 D ： 1 1 [ 21 ： 17 7 小 时 前 口 罩 已 戴 到 秋 季 开 学 ， 你 给 娃 讲 明 白 “ 新 冠 李 老 师 独 家 点 ． CSDN 文 章 《 D ： 22 2 小 时 前 “ 飞 天 、 无 影 、 小 蛮 驴 · ' 带 你 走 进 2020 云 栖 大 会 中 小 企 业 数 智 化 转 型 ， 这 个 百 万 级 客 户 市 场 差 点 被 遗 忘 余 下 1 篇 O 囗

### Redis哈希(Hash)

#### 常用
> <br>
>
> <br>
>
> ![示意图](../images/1a1951719cf712e9.png)<br>图片文字（OCR）：1 0 12 1 3 14 H O EL ke',' d2 [fi 引 d21 除 一 个 孬 个 希 丢 享 的 HEXISTS ke'/ fie ℃ 查 希 丢 key 中 。 过 的 享 的 皇 叾 存 在 。 HGET ke•,' 0 引 d 芹 取 存 腌 在 希 丢 中 享 的 的 匾 > HGETALL key 芹 取 在 希 丢 中 key 的 所 亩 享 的 和 匾 H 《 N C R 8Y ke'/ 力 引 d i n cre m e nt 尢 希 丢 key 中 的 过 享 的 的 整 敦 匾 加 上 后 i n cre m e nt 。 H 《 N C R 8YFLOAT ke'/ 力 引 d i n cre m e nt 尢 希 丢 key 中 的 过 享 的 的 中 敦 匾 上 后 increment 。 HKEYS ke',' 芹 取 所 亩 希 丢 中 的 享 的 HLEN ke',' 芹 取 希 蓑 中 享 的 的 敦 量 HMGET keyfieldl [fi 引 d21 芹 取 所 亩 过 享 的 的 匾 HMSET ke',' 力 d 1 val u e 1 [field2 val u e2 1 河 盯 孬 个 力 引 d 一 v 剞 “ 0 《 一 匾 } 的 兰 到 希 丢 key 中 。 HSET ke',' 力 d val u e 希 丢 key 中 的 享 的 力 引 d 的 匾 为 value 。 HSETNX ke•,' 力 引 d val u e 只 在 享 的 力 d 不 存 在 盯 兰 希 丢 享 的 的 匾 。 HVALS kev 芹 取 希 丢 中 所 亩 匾 HSCAN key cursor IMATCH pattern) ICOUNT countl 迭 代 希 丢 中 的 匾 的 。

#### KV模式不变，但V是一个键值对

- Map&lt;String,Map&lt;Object,Object>>

#### 案例

-   hset/hget/hmset/hmget/hgetall/hdel
  > ![示意图](../images/b19d456026865990.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 037g (integer) 0 127 ． 0 ． 0 ． 1 ： 037g 2 ） 3 ） 衲 2 衲 hset hget hashl hashl has h2 has h2 k4 v4 k4 id 127 ． 0 ． 0 ． 1 ： 637g > hmset 127 ． 0 ． 0 ． 1 ： 637g > hmget name 1 i s i age 24 127 ． 0 ． 0 ． 1 ： 637g > hgetall 2 ） 3 ） 的 5 ） 8 ） k2 衲 v2 k3 hgetall hashl has h2 127 ． 0 ． 0 ． 1 ： 037g id 2 ）
  >
  > <br>
  >
  > ![示意图](../images/9445f2a17b8e08c9.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 637g > hde ] · hashl ） ERR W r 0 ng number Of arguments for 127 ． 0 ． 0 ． 1 ： 637g > hde ] · hashl kl k2 (integer) 2 127 ． 0 ． 0 ． 1 ： 637g > hget hashl ） ERR W r 0 ng number Of arguments for 127 ． 0 ． 0 ． 1 ： 637g > hgetall hashl 2 ） 3 ） k4 127 ． 0 ． 0 ． 1 ： 637g > hde ] · hget COmmand COmmand

-  hlen

  - 获取某个key内的全部数量

-  hexists key 在key里面的某个值的key

-  hkeys/hvals
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/7e8e5462b979b5fd.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 127 ． 0 ． 0 ． id 2 ） 2 ） 3 ） ： 637g > ： 637g > HKEYS HKEYS HVALS hashl has h2 has h2 age 127 ． 0 ． 0 ． 1 ： 037g 衲 24 127 ． 0 ． 0 ． 1 ： 637g >

-  hincrby/hincrbyfloat
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/642dcbaa6e45d726.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 037g > (integer) 127 ． 0 ． 0 ． 1 ： 637g > 127 ． 0 ． 0 ． 1 ： 037g (integer) 80 127 ． 0 ． 0 ． ： 637g > 127 ． 0 ． 0 ． ： 637g > 衲 82 ． 7 衲 127 ． 0 ． 0 ． ： 637g > 衲 82 ． 7 衲 127 ． 0 ． 0 ． ： 637g > hset hget has h2 k 1 has h2 kl 77 k ] HIXCRBY has h2 hget has h2 kl 3 HINCRBYFLOAT has h2 hget has h2 k 1 k 1 2 ． 7

-  hsetnx
  > <br>
  >
  > 不存在赋值，存在了无效。
  >
  > <br>
  >
  > ![示意图](../images/4f9006d8a9fe8d36.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 037g (lnteger) 127 ． 0 ． 0 ． 1 ： 037g > (lnteger) 0 ： 037g > ： 637g > HSETXX has h3 HSETNX has h3 hget has h3 kl k ] kl 44 45 127 ． 0 ． 0 ． 127 ． 0 ． 0 ．

- 应用场景

  - JD购物车早期 设计目前不再采用，当前小中厂可用
    > 新增商品 → hset shopcar:uid1024 334488 1
    >
    > 新增商品 → hset shopcar:uid1024 334477 1
    >
    > 增加商品数量 → hincrby shopcar:uid1024 334477 1
    >
    > 商品总数 → hlen shopcar:uid1024
    >
    > 全部选择 → hgetall shopcar:uid1024
    >
    > ![示意图](../images/5bb00e12a74143a4.png)<br>图片文字（OCR）：中 国 移 动 “ 中 国 联 通 全 部 降 价 囵 常 买 （ 0 ） 圆 圆 熊 官 方 旗 舰 店 〉 ProdlD 0 冲 19 ： 30 分 类 丷 优 惠 券 包 邮 尋 生 包 含 “ 时 戏 新 款 侗 版 本 自 带 4018 个 游 戏 京 东 自 营 圆 圆 熊 月 光 宝 盒 游 戏 机 家 庭 版 街 霸 双 人 格 斗 机 97 拳 皇 摇 · 月 光 × 3303 款 游 戏 ， 选 服 务 “ ¥ 499 · 00 O 还 差 61 元 免 运 费 去 凑 单 已 满 1 件 ， 可 低 价 换 购 商 品 换 购 去 换 购 〉 0 JRC Macbook 笔 记 本 电 脑 清 洁 套 装 苹 果 液 晶 屏 幂 清 氵 口 取 Re Clear 大 容 量 版 200m | ， 便 携 丷 ¥ 19 · 00 hincyby 为 你 推 荐 游 ß 瞍 ID 32 英 寸 枳 身 寸 8A 《 m 0 《 m•14 冫 “ n 内 首 3188 两 戏 32 寸 高 液 晶 屏 全 选 合 计 ： ¥ 537 · 00 hgetall 首 页 00 00 分 类 自 定 义 [ ED 可 IT IO 濂 品 异 洞 过 《 购 物 车 一 卜 去 结 算 （ 引 我 的 发 现 O UserlD 囗

### Redis集合(Set)

#### 常用
> <br>
>
> <br>
>
> ![示意图](../images/4402c8733168085f.png)<br>图片文字（OCR）：2 4 5 6 7 8 9 1 0 1 1 1 3 14 1 5 SADD key memberl [member2] 苘 年 自 添 加 一 个 或 多 个 成 SCARD key 蔌 取 隼 自 的 成 贝 数 SDIFF keyl lkey21 返 回 洁 所 有 年 自 的 差 隼 SDIFFSTORE destination keyl [key21 返 回 洁 所 有 年 自 的 差 年 荠 存 在 destination 中 SINTER keyl [key21 返 回 洁 所 有 年 自 的 交 年 SINTERSTORE destination keyl [key21 返 回 洁 所 有 年 自 的 交 年 荠 存 在 destination 中 SISMEMBER k member 判 断 member 兀 是 古 是 自 key 的 成 贝 SMEMBERS key 返 回 隼 自 中 的 所 有 成 吊 SMOVE s ourc e destination member 将 member 兀 从 source 年 台 动 到 destination 年 自 SPOP key 涂 卉 返 隼 自 中 的 一 个 軀 机 元 SRANDMEMBER key [count] 返 回 隼 自 中 一 个 或 多 个 軀 机 菽 SREM key memberl [member2] 涂 隼 自 中 一 个 或 多 个 成 员 SLINION keyl [key21 返 回 所 苒 洁 自 的 卉 SUNIONSTORE destination keyl [key21 所 有 洁 年 台 的 卉 存 赭 在 destination 隼 自 中 SSCAN key cursor [MATCH pattern] [COUNT count] 代 隼 自 # 的 元

#### 单值多value，且无重复

#### 案例

- SADD key member [member ...]

  - 添加元素

- SMEMBERS key

  - 遍历集合中的所有元素

- SISMEMBER key member

  - 判断元素是否在集合中

- SREM key member [member ...]

  - 删除元素

- scard，获取集合里面的元素个数
  > <br>
  >
  > 获取集合里面的元素个数
  >
  > <br>
  >
  > ![示意图](../images/b408f284a8c277aa.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 637g > sadd setl ¥ 2 ¥ 3 (integer) 0 127 ． 0 ． 0 ． 1 ： 637g scard s e t 1 (integer) 5 127 ． 0 ． 0 ． 1 ： 037g > v3 ¥ 4 ¥ 5

- SRANDMEMBER key [数字]
  > *   从set集合里面随机取出2个
  >
  > *   如果超过最大数量就全部取出，
  >
  > *   如果写的值是负数，比如-3 ，表示需要取出3个，但是可能会有重复值。
  >
  > <br>
  >
  > ![示意图](../images/649bb1954833a17b.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． vS 2 ） v2 4 ） v4 127 ． 0 ． 0 ． 2 ） v3 127 ． 0 ． 0 ． vS 2 ） v3 127 ． 0 ． 0 ． vS 2 ） v2 127 ． 0 ． 0 ． 2 ） v3 127 ． 0 ． 0 ． 2 ） v3 127 ． 0 ． 0 ． v2 2 ） v4 127 ． 0 ． 0 ． ： 637g > ： 637g > ： 637g > ： 637g > ： 637g > ： 637g > ： 637g > ： 637g > SMEMBERS setl SRANDMEMBER setl SRANDMEMBER setl SRANDMEMBER setl SRANDMEMBER setl SRANDMEMBER setl SRANDMEMBER setl 2 2 2 2 2 2

  - 从集合中随机展现设置的数字个数元素，元素不删除

- SPOP key [数字]
  > <br>
  >
  > ![示意图](../images/2466e33066ff5c0e.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 2 ） 3 ） 4 ） 4 5 ） 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． ： 637g > SMEMBERS setl ： 637g > s po p setl ： 637g > s po p setl ： 637g > s po p setl ： 637g > s po p setl

  - 从集合中随机弹出一个元素，出一个删一个

-  smove key1 key2 在key1里已存在的某个值
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/0a8ecdcee2f6e5b5.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 3 ） 4 ） 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． (lnteger) 127 ． 0 ． 0 ． 2 ） 衲 矿 127 ． 0 ． 0 ． ： 637g > SMEMBERS setl ： 037g > ： 637g > s mo v e setl set2 a ： 637g > SMEMBERS setl ： 037g >

  - 将key1里已存在的某个值赋给key2

- 集合运算

  - A、B

    - A

      - abc12

    - B

      - 123ax

  - 集合的差集运算 A-B

    - 属于A但不属于B的元素构成的集合

    - SDIFF key [key ...]

  - 集合的并集运算 A ∪ B

    - 属于A或者属于B的元素合并后的集合

    - SUNION key [key ...]

  - 集合的交集运算 A∩B

    - 属于A同时也属于B的共同拥有的元素构成的集合

    - SINTER key [key ...]

    - SINTERCARD numkeys key [key ...] [LIMIT limit]

      - redis7新命令

      - 它不返回结果集，而只返回结果的基数。<br>返回由所有给定集合的交集产生的集合的基数

      - 案例
        > ![示意图](../images/77f4066af1a983a2.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > SADD 0 127 ． 0 ． 0 ． 1 ： 6379 > SADD 0 1 2 3 1 127 ． 0 ． 0 ． 1 ： 6379 > k1 a b c 1 2 k2 1 2 3 a X 127 ． 0 ． 0 ． 1 ： 6379 > SINTER k1 k2 127 ． 0 ． 0 ． 1 ： 6379 > SINTERCARD 2 k1 k2 127 ． 0 ． 0 ． 1 ： 6379 > SINTERCARD 2 k1 k2 limit 1 0

- 应用场景

  - 微信抽奖小程序
    > ![示意图](../images/19dceaee18f92509.png)<br>图片文字（OCR）：全 部 抽 奖 · 每 日 福 利 0 油 奖 详 情 奖 品 ： 《 即 兴 判 》 幻 03 目 哋 日 20 ℃ 0 自 动 奖 上 数 到 憑 · 买 正 版 件 立 即 与 23208 人 已 鬱 河
    >
    > 微信抽奖小程序
    >
    > | 1 用户ID，立即参与按钮 | sadd key 用户ID |
    > | --- | --- |
    > | 2 显示已经有多少人参与了，上图23208人参加 | SCARD key |
    > | 3 抽奖(从set中任意选取N个中奖人) | SRANDMEMBER key 2       随机抽奖2个人，元素不删除SPOP  key 3                         随机抽奖3个人，元素会删除 |

  - 微信朋友圈点赞查看同赞朋友
    > ![示意图](../images/a9795c6459e213c3.png)<br>图片文字（OCR）：中 国 移 动 “ 0 0 1 5 ： 55 中 国 联 通 〈 详 情 同 学 ： 阳 哥 阳 哥 ， 我 要 去 日 狗 了 ， 求 指 导 我 ： ？ ？ ？ 你 说 什 么 ？ 打 错 字 了 吧 ？ 同 学 ： 哈 哈 ， 阳 哥 ， 一 看 你 就 out 了 ， 我 意 思 是 我 要 去 京 东 面 试 了 ， 找 你 要 点 面 试 题 。 我 ： 给 老 子 乁 （ 一 8 一 乁 ） 滚 2020 年 7 月 24 日 10 ： 04 删 除 0 ． 粉 腾 讯 评 论 O 2020 年 7 月 24 日 10 ： 05 囗
    >
    > 微信朋友圈点赞
    >
    > | 1 新增点赞 | sadd pub:msgID  点赞用户ID1  点赞用户ID2 |
    > | --- | --- |
    > | 2 取消点赞 | srem pub:msgID  点赞用户ID |
    > | 3 展现所有点赞过的用户 | SMEMBERS  pub:msgID |
    > | 4 点赞用户数统计，就是常见的点赞红色数字 | scard  pub:msgID |
    > | 5 判断某个朋友是否对楼主点赞过 | SISMEMBER pub:msgID 用户ID |

  - QQ内推可能认识的人
    > <br>
    >
    > ![示意图](../images/c570711273ef655b.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > sadd SI 1 2 3 4 5 （ integer) 5 127 0 0 1 ： 6379 > sadd S2 3 4 5 6 7 （ lnteger) 5 127 ． O O. 1 ： 6379 > SINTER SI S2 127 ． O O. 1 ： 6379 > SDIFF SI S2 O O. 1 ： 6379 > DIFF S2 SI 0 127 ． O. O. 1 ： 6379 > 1 ） 2 ） 3 ） 1 ） 2 ） 127 1 ） " 3 " " 4 " " 5 " " 2 "

### Redis有序集合Zset(sorted set)

#### 多说一句

- 在set基础上，每个val值前加一个score分数值。<br>之前set是k1    v1 v2 v3，<br>现在zset是k1 score1 v1 score2 v2

#### 常用
> ![示意图](../images/e958c59b478fbb42.png)<br>图片文字（OCR）：2 4 5 6 7 8 9 1 0 ZADD key scorel memberl 「 sco 2 member21 苘 有 自 才 加 一 个 或 多 个 成 尉 或 者 老 新 已 存 在 成 到 的 分 数 ZCARD key 蔌 取 有 哔 年 台 的 成 到 数 ZCOUNT key min max 计 巨 在 苒 哔 年 自 中 区 闫 分 数 的 成 数 ZINCRBY key increment member 有 隼 自 中 的 1 旨 定 成 吊 的 分 数 芤 上 庭 量 increment ZINTERSTORE destination numkeys key [key 一 ] 计 的 一 个 或 多 个 有 隼 的 交 年 荠 纭 果 隼 存 赭 在 新 的 有 自 key 中 ZLEXCOUNT ke min max 苣 自 中 计 字 孬 区 河 的 成 数 量 ZRANGE key start stop IWITHSCORESI 涯 过 索 引 区 闫 返 回 苒 哔 台 成 唁 区 闫 内 的 成 ZRANGEBYLEX key min max [LIMIT offset count] 涯 过 字 区 闫 返 回 苒 哔 年 自 的 成 吊 ZRANGEBYSCORE key min max IWITHSCORES] 旧 M 》 到 过 分 数 回 有 自 幅 定 区 河 的 的 成 ZRANK key member 返 回 有 哔 年 自 中 1 旨 成 的 索 引
>
> ![示意图](../images/3d2259ea20f703dd.png)<br>图片文字（OCR）：1 1 12 1 3 14 1 5 16 17 18 19 20 ZREM key member [member 一 ] 序 有 哔 年 自 中 的 一 个 或 多 个 成 吊 ZREMRANGEBYLEX key min max 有 哔 年 自 中 洁 的 字 孬 区 河 的 所 有 成 尉 ZREMRANGEBYRANK key start stop 有 哔 年 自 中 洁 的 排 区 河 的 所 有 成 尉 ZREMRANGEBYSCORE key min max 序 有 哔 年 自 中 洁 的 分 数 区 河 的 所 有 成 尉 ZREVRANGE key start stop IWITHSCORESI 返 回 有 哔 年 中 幅 定 区 闫 的 的 成 尉 涯 过 索 引 ， 分 数 从 到 底 ZREVRANGEBYSCORE key max min IWITHSCORESI 返 回 有 哔 年 中 幅 定 分 数 区 闫 内 的 成 员 。 分 数 从 咼 到 低 啡 哔 ZREVRANK key member 返 回 有 哔 年 自 中 1 旨 成 的 排 有 隼 成 吊 分 数 匾 大 到 小 産 存 ZSCORE key member 返 回 有 哔 年 中 。 成 到 的 分 数 值 ZUNIONSTORE destination numkeys key lkey 一 ] 计 的 一 个 或 多 个 有 隼 的 卉 隼 卉 存 茌 新 的 key 中 ZSCAN key cursor [MATCH patternl [COIJNT count] 代 有 哔 年 自 中 的 元 （ 包 元 成 和 元 分 后 冫

#### 案例

- 向有序集合中加入一个元素和该元素的分数

- ZADD key score member [score member ...]
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/bd440fc8f400a5fc.png)<br>图片文字（OCR）：2 ） 4 ） 2 ） 4 ） 5 ） 0 8 ） 127 ． 0 ． 0 ． 1 ： 637g > (integer) 127 ． 0 ． 0 ． 1 ： 637g > (integer) 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 4 0 ： 637g > ： 037g ： 637g > zadd zadd z s e t ] zsetl 00 v ] 60 v ] 70 v2 80 v3 70 ¥ 2 80 v3 WithSCOres go v4 go ¥ 4 v2 v4 衲 60 衲 v2 衲 70 衲 v3 衲 80 衲 ZRAXGE ZRANGE z s e t 1 zsetl 0 0

  - 添加元素

- ZRANGE key start stop [WITHSCORES]

  - 按照元素分数从小到大的顺序<br>返回索引从start到stop之间的所有元素

- zrevrange
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/06b39c79b5a0e78c.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > ZRANGE zsetl 0 2 ） 》 60 》 、 2 " 70 》 动 、 31 6 ） 》 8 引 8 ） 127 、 0 、 0 、 1 ： 637g 2 ） 、 3 》 8 引 动 、 2 6 ） " 70 》 8 ） 》 60 》 127 、 0 、 0 、 1 ： 637g > ZREVRANGE zsetl 0

- ZRANGEBYSCORE key min max [WITHSCORES] [LIMIT offset count]
  > ![示意图](../images/f01dd44286b1e446.png)<br>图片文字（OCR）：] 27 ． O ． O ． ] ： 巧 37g 4 〕 。 v4 ] 27 ． O ． O ． ] ： 巧 37g 2 〕 4 〕 。 v4 8 〕 ] 27 ． O ． O ． ] ： 巧 37g 2 〕 4 〕 5 〕 。 v4 2 〕 4 〕 ZRAXGEB 、 下0眼E z se [ I 巧 0 go ZRAXGEB 、 下以眼E z se t ] 60 go wi thscores ZRANGEBYSCORE zsetl ()0 go withscores O ． O ． ] ： 37g > ZRAXGEB 、 下以眼E z se t ] 60 ()o wi thscores ] 27 ． O ． O ． ] ： 巧 37g >
  >
  > <br>

  - 获取指定分数范围的元素

    -  withscores

    -  (   不包含

    - limit 作用是返回限制

      -  limit 开始下标步 多少步

- ZSCORE key member
  > zcard ：获取集合中元素个数
  >
  > ![示意图](../images/e52f8e28a26fd0c5.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > zcard zsetl (integet•) 4 127 ． 0 ． 0 ． 1 ： 6379 >
  >
  > <br>
  >
  > <br>
  >
  > zcount ：获取分数区间内元素个数，zcount key 开始分数区间 结束分数区间
  >
  > ![示意图](../images/278253486c7b5245.png)<br>图片文字（OCR）：127 、 0 、 0 、 1 ： 637g > zcount zsetl 60 80 (integer) 3 127 、 0 、 0 、 1 ： 637g >
  >
  > <br>
  >
  > zrank： 获取value在zset中的下标位置
  >
  > ![示意图](../images/c3c6a3bfe7811cee.png)<br>图片文字（OCR）：2 ） 动 6 ） 8 ） 127 、 0 、 0 、 1 ： 637g > ZRANGE zsetl 127 、 0 、 0 、 1 ： 637g > zrank zsetl 0 127 、 0 、 0 、 1 ： 637g > zrank zsetl 127 、 0 、 0 、 1 ： 637g > zrank zsetl 2 》 60 》 、 2 " 70 》 、 31 》 80 》 (integer) (integer) (integer) 127 、 0 、 0 、 1 ： 637g > 0 v 1 v2 v3
  >
  > zscore：按照值获得对应的分数
  >
  > ![示意图](../images/9274a3a1e6c84c3f.png)<br>图片文字（OCR）：127 ． 0 ． 0 彐 ： 6379> ZRANGE zsetl 0 “ v 2 “ “ v 3 “ " 80 " " 90 一 1 withscores 3 ） 6 ） 7 ） 8 ） 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． (nil) 127 ． 0 ． 0 ． (nil) " 60 " 127 ． 0 ． 0 ． " 70 " 127 ． 0 ． 0 ． " 80 " ： 6379 > zscore ： 6379 > zscore ： 6379 > zscore ： 6379 > zscore ： 6379 > zscore zsetl zsetl zsetl zsetl zsetl 60 70 vl v2 vg

  - 获取元素的分数

- ZCARD key

  -  获取集合中元素的数量

- zrem key 某score下对应的value值，作用是删除元素
  > <br>
  >
  > 删除元素，格式是zrem zset的key 项的值，项的值可以是多个
  >
  > <br>
  >
  > zrem key score某个对应值，可以是多个值
  >
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/ab8229d17fdb81e7.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． ： 037g ZRANGE zset2 0 2 ） 4 ） 5 ） v2 衲 衲 70 衲 衲 80 衲 v4 WithSCOres WithSCOres 127 ． 0 ． 0 ． (integer) 127 ． 0 ． 0 ． 2 ） 衲 80 衲 127 ． 0 ． 0 ． ： 037g > z r e m zset2 v2 ： 637g > ZRANGE zset2 0 ： 637g >

- ZINCRBY key increment member

  - 增加某个元素的分数

- ZCOUNT key min max

  - 获得指定分数范围内的元素个数

- ZMPOP 

  - 从键名列表中的第一个非空排序集中弹出一个或多个元素，它们是成员分数对
    > ![示意图](../images/5c9ceb624b06108a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > ZADD myzset 1 one 2 tWO 3 th ree 0 127 ． 0 ． 0 ． 1 ： 6379 > ZRANGE myzset 0 一 1 withscores one 1 two 2 th ree 3 127 ． 0 ． 0 ． 七 6379 > 乙 •IPOP 1 myzset m1n count 1 myzset one 1 127 ． 0 ． 0 ． 1 ： 6379 > ZRANGE myzset 0 一 1 withscores two 2 th ree 3 0 127 ． 0 ． 0 ． 1 ： 6379 >

- zrank key values值，作用是获得下标值

- zrevrank key values值，作用是逆序获得下标值
  > <br>
  >
  > 正序、逆序获得下标索引值
  >
  > <br>
  >
  > ![示意图](../images/c63e189014446443.png)<br>图片文字（OCR）：： 6379 > zt•evrank zsetl v 1 127 、 0 、 0 、 1 (integer) 3 ： 6379 > zt•ank zsetl v 1 127 、 0 ． 0 ． 1 0 127 ． 0 ． 0 ． 1 ： 6379 >

- 应用场景

  - 根据商品销售对商品进行排序显示
    > 思路：定义商品销售排行榜(sorted set集合)，key为goods:sellsort，分数为商品销售数量。
    >
    > | 商品编号1001的销量是9，商品编号1002的销量是15 | zadd goods:sellsort 9 1001 15 1002 |
    > | --- | --- |
    > | 有一个客户又买了2件商品1001，商品编号1001销量加2 | zincrby goods:sellsort 2 1001 |
    > | 求商品销量前10名 | ZRANGE goods:sellsort 0 9 withscores |
    >
    > ![示意图](../images/b8bf277e6583dbbf.png)<br>图片文字（OCR）：127 0 0 1 ： （ lnteger) 1 ） 2 ） 3 ） 4 ） " 11 " 1 ） 2 ） 3 ） 4 ） 127 ． 0 0 1 ． " 1001 " " 9 " " 1002 " " 15 " 127 ． O. O. 1 ： 127 ． O O. 1 ： " 1001 " " 11 " " 1002 " " 15 " 127 ． O O. 1 ： 6379 > 6379 > zadd goods: sellsort 9 1001 15 1002 2 6379 > ZRANGE goods: sellsort 0 10 withscores 6379 > zincrby goods: sellsort 2 1001 6379 > ZRANGE goods: sellsort 0 10 withscores

### Redis位图(bitmap)

#### 一句话

- 由0和1状态表现的二进制位的bit数组

#### 看需求

- 用户是否登陆过Y、N，比如京东每日签到送京豆

- 电影、广告是否被点击播放过

- 钉钉打卡上下班，签到统计

- 。。。。。。

#### 是什么
> ![示意图](../images/3e624c66795f0e48.png)<br>图片文字（OCR）：， 我 们 可 以 称 之 为 位 图 ） Bit arrays ()r Slmply bitmaps 00 到 00000 一 个 字 节 （ 一 个 byte ） = 8 位 上 图 山 许 许 多 多 的 小 格 子 组 成 ， 每 一 个 格 子 里 面 只 能 放 或 者 0 ， 用 它 来 判 断 Y / N 状 态 说 的 专 业 点 ， 每 一 个 个 小 格 子 就 是 一 个 个 bit
>
> 说明：用String类型作为底层数据结构实现的一种统计二值状态的数据类型
>
> 位图本质是数组，它是基于String数据类型的按位的操作。该数组由多个二进制位组成，每个二进制位都对应一个偏移量(我们称之为一个索引)。
>
> Bitmap支持的最大位数是2^32位，它可以极大的节约存储空间，使用512M内存就可以存储多达42.9亿的字节信息(2^32 = 4294967296)

#### 能干嘛

- 用于状态统计

  - Y、N，类似AtomicBoolean

#### 基本命令
> ![示意图](../images/0d5fb47228e360c6.png)<br>图片文字（OCR）：命 令 setbit key offset val getbit key offset bitcount key start end bitop operation destkey key 给 肝 定 key 的 值 的 。 ffsetEd 直 val 获 指 定 k 盯 的 第 。 ffset 位 返 回 扌 旨 定 k 盯 中 [ st 引 tend ] 中 为 1 的 数 量 对 不 同 的 二 进 制 存 储 数 据 进 行 亻 篡 （ AND 、 （ 〕 R 、 NOT 、 XOR) 时 旬 复 杂 度 0 〔 1 〕 0 〔 1 〕

- setbit

  - setbit key offset value
    > <br>
    >
    > ![示意图](../images/f838867373a18a1f.png)<br>图片文字（OCR）：上 2 7 · 0 ． 0 · 1 ： 637 9 > SETB 工 T k1 1 1 （ integer) 0 127 ． 0 ． 0 ． 1 ： 6379 > SETB 工 k1 7 1 （ integer) 0 127 · 0 ． 0 · 1 ： 6379 > get kI 127 ． ． 0 ． 1 ： 6379 > ä*i*setbit kl 1 1 那 么 保 存 到 「 edis 后 的 数 庭 就 是 下 边 汶 个 样 子 这 里 存 的 是 数 据 这 里 存 的 是 下 标

  - setbit 键   偏移位  只能零或者1 

  - Bitmap的偏移量是从零开始算的

- getbit

  - getbit key offset

- strlen
  > ![示意图](../images/2f5b3e8937361c3d.png)<br>图片文字（OCR）：127 ． O. O. 1 ． 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit 0 127 ． O. O. 1 ． 6379 > STRLEN 1 127 ． 0 0 1 6379 > setbit 0 127 ． O O. 1 ． 6379 > STRLEN 2 127 0 0 1 6379 > k2 0 1 k2 7 1 k2 k2 8 1 2
  >
  > 不是字符串长度而是占据几个字节，超过8位后自己按照8位一组一byte再扩容

  - 统计字节数占用多少

- bitcount

  - 全部键里面含有1的有多少个？
    > <br>
    >
    > ![示意图](../images/68b4cd64d184e76e.png)<br>图片文字（OCR）：127 ． O. O. 1 ． 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit k2 0 1 k2 1 1 k2 15 1 127 ． O. O. 1 ： 6379 > bitcount k2 3 0 127 ． O. O. 1 ： 6379 >

- bitop
  > 连续2天都签到的用户
  >
  > 加入某个网站或者系统，它的用户有1000W，做个用户id和位置的映射
  >
  > 比如0号位对应用户id：uid-092iok-lkj
  >
  > 比如1号位对应用户id：uid-7388c-xxx
  >
  > 。。。。。。
  >
  > ![示意图](../images/a8c7d7992fee4ef7.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > （ lntege r) 127 ． 0 ． 0 ． 1 ． 6379 > （ integer) 127 ． 0 ． 1 ． 6379 > （ integer) 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 127 ． 住 0 1 ： 6379 > （ lnteger) 127 ． 0 ． 0 、 1 ． 6379 > （ integer) 127 ． 0 · 0 ． 1 ： 6379 > （ integer) 127 ． 0 ． 0 ． 1 ： 6379 > lnte e r BITOP and destkey 20200808 20200809 127 ． 0 ． 0 1 ． 6379 > lnte r 127 ． 0 · 0 ． 1 ． 6379 > integer) 0 0 0 0 0 0 4 2 1 2 set 1t setbit setbit setbit setbit setbit 20200808 0 20200808 1 1 20200808 2 1 20200808 20200809 0 1 20200809 2 3 1 1 1 BITCOUNT 20200808 BITCOUNT 20200809 BITCOUNT est ey

- setbit和getbit案例说明

  - 按照天
    > ![示意图](../images/310fb032bb9aaf85.png)<br>图片文字（OCR）：127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 127 ． O. O. 1 ： 6379 > 1 27 1 6379 > 27 ． 0 0 ． 1 ． 6379 > setbit setbit setbit setbit setbit I I slgn. SIgn SIgn SIgn SIgn SIgn SIgn u1. 202106 0 ： u1: 202106 ： u1: 202106 ： u1: 202106 202106 u1. 202106 u1. 202106 u1 1 2 3 6 3 30 1 1 1 1 1
    >
    > ![示意图](../images/639d5a4bc8ef0949.png)<br>图片文字（OCR）：127 0 0 1 6379 > BITCOUNT sign u1: 202106 0 30 （ integer) 6 0 127 ． 0 0 1 6379 >

#### 应用场景

- 一年365天，全年天天登陆占用多少字节
  > <br>
  >
  > ![示意图](../images/870c6ff47e710329.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit k2 0 1 k2 1 1 k2 15 1 127 ． O. O. 1 ： 6379 > bitcount k2 3 127 ． O. O. 1 ： 6379 > setbit k2 364 1 0 127 0 0 1 6379 > BITCOUNT k2 127 0 0 1 6379 > STRLEN 2 46 127 ． 0 0 1 6379 >

- 按照年
  > 按年去存储一个用户的签到情况，365 天只需要 365 / 8 ≈ 46 Byte，1000W 用户量一年也只需要 44 MB 就足够了。
  >
  > 假如是亿级的系统，
  >
  > 每天使用1个1亿位的Bitmap约占12MB的内存（10^8/8/1024/1024），10天的Bitmap的内存开销约为120MB，内存压力不算太高。
  >
  > <br>
  >
  > 此外，在实际使用时，最好对Bitmap设置过期时间，让Redis自动删除不再需要的签到记录以节省内存开销。

### Redis基数统计(HyperLogLog)
> ![示意图](../images/574a822a0423c668.png)<br>图片文字（OCR）：Red is HyperLogLog lntroduction tO the Redis HyperLogLog data type HyperLogLog is a data strt 」 cture that estimates the cardinality Of a set. As a probabilistic data StrL 」 CtL 」 re, HyperLogLog trades perfect aCCL 」 racy for efficient space utilization. The Redis HyperLog Log implementation 」 ses up ℃ 12 KB and provides a standard error of 0 ． 81 ％

#### 看需求

- 统计某个网站的UV、统计某个文章的UV

- 什么是UV

  - Unique Visitor，独立访客，一般理解为客户端IP

  - 需要去重考虑

- 用户搜索网站关键词的数量

- 统计用户每天搜索不同词条个数

#### 是什么

- 去重复统计功能的基数估计算法-就是HyperLogLog
  > <br>
  >
  > ![示意图](../images/1ecf7b0dae2936d4.png)<br>图片文字（OCR）：Red i s HyperLogLog Redis 在 2 · & 9 版 本 添 加 了 HyperLogLog 陌 ． Redis HyperLogLog 是 用 某 0 基 数 统 计 的 篡 法 。 HyperLogLog 的 优 中 是 ， 在 输 入 兀 的 数 量 或 者 0 积 韭 常 韭 堂 大 时 。 计 苤 基 数 所 需 的 空 河 是 定 的 、 卉 且 是 很 小 的 ． 在 Redis 面 《 每 个 H 「 Lo Lo 只 需 要 花 12 Ka 存 《 就 可 以 计 苤 近 2 4 个 不 同 元 的 基 数 这 和 计 苤 基 数 时 ， 元 越 多 耗 丙 存 就 越 多 的 台 形 成 鲜 明 对 比 ： 但 是 因 为 HyperLogLog 只 根 奄 输 入 兀 来 计 苤 基 数 而 不 会 肱 存 输 入 元 薪 事 身 。 所 以 HyperLogLog 不 能 蘖 台 那 样 。 返 回 输 入 的 各 个

- 基数

  - 是一种数据集，去重复后的真实个数

  - 案例Case
    > <br>
    >
    > ![示意图](../images/cfbf018e7eda77b8.png)<br>图片文字（OCR）：（ 全 集 〗 = { 2 ， 4 ， 6 ， 8 ， 77 ， 39 ， 去 掉 重 复 的 内 容 基 数 = { 2 ， 4 ， 6 ， 8 ， 77 ， 39 ， 10 } = 7

- 基数统计

  - 用于统计一个集合中不重复的元素个数，就是对集合去重复后剩余元素的计算

- 一句话

  - 去重脱水后的真实数据

#### 基本命令
> 案例见最下：
>
> ![示意图](../images/69c5a764996fa698.png)<br>图片文字（OCR）：号 2 3 命 令 及 庙 还 PFADD key element [element 一 ] 添 加 指 定 兀 到 HyperLogLog 中 ： PFCOUNT y_ 」 一 ] 返 回 名 定 HyperLogLog 的 基 数 估 篡 值 。 E 上 M 上 0 5 迷 旦 y_ 一 Q_u 匹 旦 y 阝 ou ℃ 巳 y 一 一 1 将 多 个 HyperLogLog 台 并 为 一 ， 个 HyperLogLog
>
> ![示意图](../images/668647f6d2b6e860.png)<br>图片文字（OCR）：The API iS consti tuted Of three new commands PFADD va r element element … element PFCOUNT va r PFMERGE dst src src src … src The commands prefix is "PF ” i n honor of Philippe Flajolet 4 ] http://en.wikipedia.org/wiki/Phi1ippe-F1aj01et 4
>
> <br>
>
> ![示意图](../images/fb75ae66ab897ff9.png)<br>图片文字（OCR）：127 ． O. O. 1 ． 6379 > 1 127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 5 127 ． O. O. 1 ： 6379 > OK 127 ． O. O. 1 ： 6379 > 9 127 ． O. O. 1 ： 6379 > pfadd h1101 1 3 4 5 7 9 pfadd h1102 2 4 4 4 6 8 9 PFCOUNT h1102 PFMERGE distResult h1101 h1102 PFCOUNT distResuIt 0

#### 应用场景-编码实战案例见高级篇

- 天猫网站首页亿级UV的Redis统计方案

### Redis地理空间(GEO)

#### 简介
> 移动互联网时代LBS应用越来越多，交友软件中附近的小姐姐、外卖软件中附近的美食店铺、高德地图附近的核酸检查点等等，那这种附近各种形形色色的XXX地址位置选择是如何实现的？
>
> 地球上的地理位置是使用二维的经纬度表示，经度范围 (-180, 180]，纬度范围 (-90, 90]，只要我们确定一个点的经纬度就可以名取得他在地球的位置。
>
> 例如滴滴打车，最直观的操作就是实时记录更新各个车的位置，
>
> 然后当我们要找车时，在数据库中查找距离我们(坐标x0,y0)附近r公里范围内部的车辆
>
> 使用如下SQL即可：
>
> | select taxi from position where x0-r < x < x0 + r and y0-r < y < y0+r |
> | --- |
>
> 但是这样会有什么问题呢？
>
> 1.查询性能问题，如果并发高，数据量大这种查询是要搞垮数据库的
>
> 2.这个查询的是一个矩形访问，而不是以我为中心r公里为半径的圆形访问。
>
> 3.精准度的问题，我们知道地球不是平面坐标系，而是一个圆球，这种矩形计算在长距离计算时会有很大误差

#### 原理
> 核心思想就是将球体转换为平面，区块转换为一点
>
> ![示意图](../images/d3947e276981dd16.png)![示意图](../images/99cfdaf7da0b734c.png)<br>图片文字（OCR）：主 要 分 为 三 步 将 三 维 的 地 球 变 为 二 维 的 坐 标 在 将 二 维 的 坐 标 转 换 为 一 维 的 点 块 最 后 将 一 维 的 点 块 转 换 为 二 进 制 再 通 过 base32 编 码

- 地理知识说明

  - https://baike.baidu.com/item/%E7%BB%8F%E7%BA%AC%E7%BA%BF/5596978?fr=aladdin

#### Redis在3.2版本以后增加了地理位置的处理

#### 命令

- GEOADD  多个经度(longitude)、纬度(latitude)、位置名称(member)添加到指定的 key 中

- GEOPOS  从键里面返回所有给定位置元素的位置（经度和纬度）

- GEODIST 返回两个给定位置之间的距离。

- GEORADIUS 以给定的经纬度为中心， 返回与中心的距离不超过给定最大距离的所有位置元素。

- GEORADIUSBYMEMBER 跟GEORADIUS类似

- GEOHASH返回一个或多个位置元素的 Geohash 表示

#### 命令实操

- 如何获得某个地址的经纬度

  - http://api.map.baidu.com/lbsapi/getpoint/

- GEOADD添加经纬度坐标
  > ![示意图](../images/3f3f0d90faa1db2d.png)<br>图片文字（OCR）：geoadd geoadd 甲 于 存 唱 的 地 空 河 0 到 geoadd 法 下 。 可以将一0或多0经度@ngitud以 纬 度 〔 如 itud 司 、 0 memb 圳 添 加 到 唱 的 key 中 ： GEOADO k 已 舅 long 二 tude latltude 「 [ 10n 恳 二 tude Iat1t 」 0 已 m 已 mb 巴 「
  >
  > ![示意图](../images/e9ad911421eca820.png)<br>图片文字（OCR）：127 0 0 1 ' 6379 > （ lnteger) 3 127 ． 0 0 1 ' 6379 > zset 127 ． 0 0 1 ' 6379 > GEOADD C1ty 116 403963 39 915119 ype C1ty ZRANG E cit 0 一 1 " 天 安 门 ' 116 403414 39 924091 " 故 宫 116 024067 40 362639 " 长 城 " 1 ） " \k5\xa4\xa9\k5\xae\)(89\k9\)(97 \)G8" 2 ） " \xe6\x95\x85\xe5\xae\xa b" 3 ） " \xe9\x95\xbf \xe5\x9f \X8e"
  >
  > 命令如下：
  >
  > GEOADD city 116.403963 39.915119 "天安门" 116.403414 39.924091 "故宫" 116.024067 40.362639 "长城"

  - 中文乱码如何处理
    > <br>
    >
    > ![示意图](../images/600e2c6e38d1f509.png)<br>图片文字（OCR）：[ rootazyy 、 ] # redis- cli _ raw 127 0 0. 1 ． 6379 > ZRANGE C1ty O ． 1 天 安 门 长 城 0 127 ． O. O. 1 ： 6379 >

- GEOPOS返回经纬度
  > ![示意图](../images/f93d00d4f30637dc.png)<br>图片文字（OCR）：geopos geopos 甲 于 从 洁 的 key 圭 回 所 苒 称 ： mem 旄 0 的 0 到 （ 经 度 和 纬 度 〕 geopos 浯 法 如 下 ： 0E0 05 k 已 舅 en 电 已 0 [ m nb 已 「 不 存 在 的 返 回 nilz
  >
  > ![示意图](../images/e997db15515280f7.png)<br>图片文字（OCR）：127 0 0 1 6379 > GEOPOS city 天 安 门 故 宫 116 40396326780319214 116 40341609716415405 39 92409008156928252 127 ． 0 0 1 6379 >
  >
  > **GEOPOS city 天安门     故宫  长城**

- GEOHASH返回坐标的geohash表示
  > ![示意图](../images/b6e3c78624065d0a.png)<br>图片文字（OCR）：geohash Redis GEO 原 甲 geohash 来 保 存 地 位 的 坐 际 。 geohash 用 于 取 一 个 或 多 个 0 兀 的 geohash 值 ： geohash 讠 氵 如 下 ： GEOH 层 SH m 已 mb 巴 「
  >
  > ![示意图](../images/eea541bb29e99b5c.png)<br>图片文字（OCR）：127 0 0 1 ' 6379 > GEOHASH city 天 安 门 故 宫 WX4gOf6f2vo wmgogfqsjO wx4t85y1ktO 长 城

  - geohash算法生成的base32编码值

  - 3维变2维变1维

    - （无标题主题）　![主题图片](../images/7be67292e74e830d.png)

- GEODIST 两个位置之间距离
  > ![示意图](../images/0c19249b39e92e4d.png)<br>图片文字（OCR）：geodist geodist 用 于 返 回 两 个 洁 0 之 间 的 距 叾 ： geodist 讠 氵 如 下 ： 0E0015T m 已 mb 巴 「 1 m 巴 m 匕 「 2 》 km 《 ft 《 ]
  >
  > ![示意图](../images/04704ed6449029ec.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > 59 3390 天 安 门 长 城 m 127 0 0 1 ' 6379 > 59338 9814 127 ． O. O. 1 ： 6379 > GEODIST GEODIST GEODIST city city city 天 安 门 长 城 km 天 安 门 长 城 m [ 呵 ftl mi]
  >
  > GEODIST city 天安门 故宫 km
  >
  > <br>
  >
  > 后面参数是距离单位：
  >
  > m 米
  >
  > km 千米
  >
  > ft 英尺
  >
  > mi 英里

- GEORADIUS
  > georadius 以给定的经纬度为中心， 返回键包含的位置元素当中， 与中心的距离不超过给定最大距离的所有位置元素。
  >
  > GEORADIUS city 116.418017 39.914402 10 km withdist withcoord count 10 withhash desc
  >
  > GEORADIUS city 116.418017 39.914402 10 km withdist withcoord withhash count 10 desc
  >
  > | WITHDIST: 在返回位置元素的同时， 将位置元素与中心之间的距离也一并返回。 距离的单位和用户给定的范围单位保持一致。WITHCOORD: 将位置元素的经度和维度也一并返回。WITHHASH: 以 52 位有符号整数的形式， 返回位置元素经过原始 geohash 编码的有序集合分值。 这个选项主要用于底层应用或者调试， 实际中的作用并不大COUNT 限定返回的记录数。 |
  > | --- |
  >
  > 当前位置(116.418017 39.914402),阳哥在北京王府井
  >
  > ![示意图](../images/5ccd6f11cf202ead.png)<br>图片文字（OCR）：127 0 0. 1 ： 6379 > GEORADIUS city 116 418017 39 914402 10 km withdist withcoord count 10 天 安 门 1 2016 116 40396326780319214 39 91511970338637383 1 6470 116 40341609716415405 39 92409008156928252 127 0. O. 1 ． 6379 > GEORADIUS city 1 ． 6470 116 40341609716415405 39 92409008156928252 天 安 门 1 ． 2016 116 40396326780319214 39 91511970338637383 127 ． O. O. 1 ： 6379 > 当 前 我 自 己 所 在 位 首 经 纬 16 418017 39 914402 10 km withdist withcoord count 10 desc

  - 以半径为中心，查找附近的XXX

- GEORADIUSBYMEMBER 
  > ![示意图](../images/892fbac73de2932f.png)<br>图片文字（OCR）：GEORADIUSBYMEMBER 找 ± 位 于 幅 定 范 围 丙 的 元 寮 《 中 心 点 是 三 定 的 亻 立 舀 兀 寮 决 定
  >
  > <br>
  >
  > ![示意图](../images/e9c7d6e12716da2f.png)<br>图片文字（OCR）：127 0 0. 1 ： 6379 > GEORADIUSbymember city 天 天 安 门 0 0000 4069885555089531 116 40396326780319214 39 91511970338637383 0 9988 4069885568908290 116 40341609716415405 39 92409008156928252 0 127 ． O. O. 1 ： 6379 > 刁 10 km withdist withcoord count 10 withhash

#### 应用场景-编码实战案例见高级篇

- 美团地图位置附近的酒店推送

- 高德地图附近的核酸检查点

### Redis流(Stream)

#### 是什么

- redis5.0之前痛点

  - Redis 消息队列的2种方案

    - List 实现消息队列
      > 按照插入顺序排序，你可以添加一个元素到列表的头部（左边）或者尾部（右边）。
      >
      > 所以常用来做异步队列使用，将需要延后处理的任务结构体序列化成字符串塞进 Redis 的列表，另一个线程从这个列表中轮询数据进行处理。
      >
      > ![示意图](../images/0bfe2b55acd1089e.png)<br>图片文字（OCR）：mylist LAJSH e d 0 消 费 者
      >
      > LPUSH、RPOP 左进右出    RPUSH、LPOP 右进左出
      >
      > ![示意图](../images/c486893ef6b602ef.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > I ush m list a b c d e （ lnteger) 5 1 ： 6379 > rpop mylist 127 ． 0 ． 0 ． 1 ： 6379 > rpop mylist 127 ． 0 ． 0 ． 1 ： 6379 > rpop mylist 127 ． 0 ． 0 ． 1 ： 6379 > rpop mylist 127 ． 0 ． 0 ． 1 ： 6379 > rpop mylist 127 ． 0 ． 0 ． 七 6379 > rpop mylist 127 ． 0 ． 0 ． （ nil) 127 ． 0 ． 0 ． 七 6379 >

      - List 实现方式其实就是点对点的模式

    - (Pub/Sub)
      > ![示意图](../images/bff073c2f841710a.png)<br>图片文字（OCR）：Producer Consumer Consumer Consumer
      >
      > Redis 发布订阅 (pub/sub) 有个缺点就是消息无法持久化，如果出现网络断开、Redis 宕机等，消息就会被丢弃。而且也没有 Ack 机制来保证数据的可靠性，假设一个消费者都没有，那消息就直接被丢弃了。

- Redis5.0版本新增了一个更强大的数据结构-----Stream

- 一句话

  - Redis版的MQ消息中间件+阻塞队列

#### 能干嘛

- 实现消息队列，它支持消息的持久化、支持自动生成全局唯一 ID、支持 ack确认消息的模式、支持消费组模式等，让消息队列更加的稳定和可靠

#### 底层结构和原理说明

- stream结构
  > ![示意图](../images/c810bab4213c677a.png)<br>图片文字（OCR）：Consumer group Last delivered id Message Content Stream direction Consumer Pending ids [ ] Consumer Pending_ids [ ] Consumer Pending ids Stream direction 旧 2 lD3 1 D4 lD5 《 D6 》 D7 lD8 旧 9 旧 10 《 D 1 1 | D12 旧 1 3 | D14 1 D 1 5 》 D16 ConSumer group Last delivered id ConSumer group Last delivered id
  >
  > 一个消息链表，将所有加入的消息都串起来，每个消息都有一个唯一的 ID 和对应的内容
  >
  > | 1 | Message Content | 消息内容 |
  > | --- | --- | --- |
  > | 2 | Consumer group | 消费组，通过XGROUP CREATE 命令创建，同一个消费组可以有多个消费者 |
  > | 3 | Last_delivered_id | 游标，每个消费组会有个游标 last_delivered_id，任意一个消费者读取了消息都会使游标 last_delivered_id 往前移动。 |
  > | 4 | Consumer | 消费者，消费组中的消费者 |
  > | 5 | Pending_ids | 消费者会有一个状态变量，用于记录被当前消费已读取但未ack的消息Id，如果客户端没有ack，这个变量里面的消息ID会越来越多，一旦某个消息被ack它就开始减少。这个pending_ids变量在Redis官方被称之为 PEL(Pending Entries List)，记录了当前已经被客户端读取的消息，但是还没有 ack (Acknowledge character：确认字符），它用来确保客户端至少消费了消息一次，而不会在网络传输的中途丢失了没处理 |

#### 基本命令理论简介

- 队列相关指令
  > <br>
  >
  > ![示意图](../images/708cc9abe28cec83.png)<br>图片文字（OCR）：指 令 名 称 XTRIM XDEL XLEN XRANGE XREVRANGE XREAC 〕 指 令 作 甲 添 加 到 队 列 限 Str m 的 长 度 ， 如 果 已 经 超 长 进 行 截 取 删 消 Str m 中 的 虺 思 长 度 消 列 表 （ 可 以 范 苤 } 忽 略 删 涂 的 0 和 XRANGE 惬 比 区 别 在 于 反 ． ℃ 从 大 到 小 消 〔 泪 孬 / 非 逞 塞 } 回 大 于 旧 的

- 消费组相关指令
  > <br>
  >
  > ![示意图](../images/1b3751599d15ce8e.png)<br>图片文字（OCR）：指 令 名 称 XGROUP CREATE XREAC 〕 GROLIP GROLIP XACK XGROUP SETID XGROUP DELCONSUMER XPENDING XCLAIM XINFO XINFO GROUPS XINFO STREAM 指 令 作 用 创 过 性 彗 者 组 彗 者 组 中 的 虺 0 k 消 虺 0 愤 旀 记 大 “ 已 处 理 “ 谩 彗 者 组 最 舌 涕 送 消 息 的 旧 删 涂 彗 者 组 打 的 待 处 消 息 的 详 细 信 转 0 的 叹 〔 长 耒 处 / 无 法 处 理 的 虺 思 ?JEOStream\Consumer\Group$i*ÉEææ, 打 的 彗 者 组 的 洋 乏 打 的 Str “ m 的 恽 细 信 转 交 其 他 者 绢 过 行 处 〕

- 四个特殊符号

  - - +

    - 最小和最大可能出现的Id

  - $

    - $ 表示只消费新的消息，当前流中最大的 id，可用于将要到来的信息

  - >

    - 用于XREADGROUP命令，表示迄今还没有发送给组中使用者的信息，会更新消费者组的最后 ID

  - *

    - 用于XADD命令中，让系统自动生成 id

#### 基本命令代码实操

- Redis流实例演示

  - 队列相关指令

    - XADD

      - 添加消息到队列末尾
        > XADD 用于向Stream 队列中添加消息，如果指定的Stream 队列不存在，则该命令执行时会新建一个Stream 队列
        >
        > //* 号表示服务器自动生成 MessageID(类似mysql里面主键auto_increment)，后面顺序跟着一堆 业务key/value
        >
        > ![示意图](../images/67152c4377cd2fcc.png)<br>图片文字（OCR）：dd myst ream * id 11 cname Z3 127 ． 0 ． 0 ． 七 6379 > 生 成 的 消 息 ID, 有 两 部 分 鉬 成 ， 秒 间 戳 ． 该 秒 内 产 生 的 弟 1 条 消 息
        >
        > | 信息条目指的是序列号，在相同的毫秒下序列号从0开始递增，序列号是64位长度，理论上在同一毫秒内生成的数据量无法到达这个级别，因此不用担心序列号会不够用。millisecondsTime指的是Redis节点服务器的本地时间，如果存在当前的毫秒时间戳比以前已经存在的数据的时间戳小的话（本地时间钟后跳），那么系统将会采用以前相同的毫秒创建新的ID，也即redis 在增加信息条目时会检查当前 id 与上一条目的 id， 自动纠正错误的情况，一定要保证后面的 id 比前面大，一个流中信息条目的ID必须是单调增的，这是流的基础。 |
        > | --- |
        > | 客户端显示传入规则:Redis对于ID有强制要求，格式必须是时间戳-自增Id这样的方式，且后续ID不能小于前一个ID |
        > | Stream的消息内容，也就是图中的Message Content它的结构类似Hash结构，以key-value的形式存在。 |

        - 消息ID必须要比上个 ID 大
          > ![示意图](../images/6f83e589244dc965.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > xadd myst ream * id 11 cname Z3 " 1659186440665 一 0 " （ error 〕 ERR The ID specified in XADD i s equal 0 r smaller than the target stream top item > Xa mys ream " 1659186440665 一 1 " 127 ． 0 ． 0 ． 1 ： 6379 > 1 cname Z
          >
          > <br>
          >
          > <br>
          >
          > <br>

        - 默认用星号表示自动生成规矩

        - *

          - 用于XADD命令中，让系统自动生成 id

    - XRANGE
      > <br>
      >
      > ![示意图](../images/2ddfdd62662c1156.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > XRANGE m stream " 1659187291808 一 0 " 1 ） " k1" 2 ） " VI" 3 ） " k2" 4 ） " V2" " 1659187302854 一 0 " 1 ） " k3" 2 ） " V3" " 1659187408261 一 0 " 1 ） " k1" 2 ） " 77 " 127 ． 0 ． 0 ． 1 ： 6379 > XRANGE m stream " 1659187291808 一 0 " 1 ） 2 ） 3 ） 1 ） 2 ） 1 ） 2 ） 1 ） 2 ） + count 1 1 ） 1 ） 2 ） 1 ） 2 ） 3 ） 4 ） " k1" " VI" " k2" " V2" 127 ． 0 ． 0 ． 1 ： 6379 >

      - 用于获取消息列表（可以指定范围），忽略删除的消息

      - start 表示开始值，-代表最小值

      - end 表示结束值，+代表最大值

      - count 表示最多获取多少个值

    - XREVRANGE
      > <br>
      >
      > ![示意图](../images/3e9a137af13f420e.png)<br>图片文字（OCR）：127 ． 0 ． 127 ． 0 ． 0 ． 1 ： 6379 > 1 ） 2 ） 3 ） 1 ） 2 ） 1 ） 2 ） 1 ） 2 ） 0 ． 七 6379 XREVRANGE mystream + " 16591874 1 ） " k1" 2 ） " 77 " " 1659187302854 一 0 " 1 ） " k3" 2 ） " V3" " 1659187291808 一 0 " 1 ） 2 ） 3 ） 4 ） " k1" " VI" " k2" " V2" 0

      - 与XRANGE 的区别在于，获取消息列表元素的方向是相反的，end在前，start在后

    - XDEL
      > <br>
      >
      > ![示意图](../images/c5595a9dc5d9aa86.png)<br>图片文字（OCR）：127 ． 0 ． 1 ） 2 ） 3 ） 1 ） 2 ） 1 ） 2 ） 1 ） 2 ） 0 ． 七 6379 > XRANGE myst ream " 1659187291808 一 0 " 1 ） " k1" 2 ） " VI" 3 ） " k2" 4 ） " V2" " 1659187302854 一 0 " 1 ） " k3" 2 " V3" 659187408261 一 1 ） " k1" 2 ） " 77 " 127 ． 0 ． 0 ． 七 6379 > XDEL m stream 659187408261 一 0 （ lnteger) 1 127 ． 0 ． 0 ． 七 6379 > XRANGE m stream _ + 1 ） 1 ） " 1659187291808 一 0 " 1 ） " k1" 2 ） 2 ） " VI" 3 ） " k2" 4 ） " V2" 2 ） 1 ） " 1659187302854 一 0 " 1 ） " k3" 2 ） 2 ） " V3" 127 ． 0 ． 0 ． 1 ： 6379 >

    - XLEN
      > <br>
      >
      > ![示意图](../images/5483e6346f2bcdd0.png)<br>图片文字（OCR）：127 ． 0 ． 1 ） 1 ） 2 ） 2 ） 1 ） 2 ） 1 ） 2 ） 127 ． 0 ． 0 ． 0 ． 七 6379 > XRANGE mystream " 16591872 1 ） " k1" 2 ） " VI" 3 ） " k2" 4 ） " V2" " 1659187302854 一 0 " （ lnteger) 127 ． 0 ． 0 ． 七 6379 > " k3" " V3" > XLEN myst ream 2 0

      - 用于获取Stream 队列的消息的长度

    - XTRIM 

      - 用于对Stream的长度进行截取，如超长会进行截取

      - MAXLEN

        - 允许的最大长度，对流进行修剪限制长度
          > ![示意图](../images/eb8c86c13472ec19.png)<br>图片文字（OCR）：127 ． 0 ． 1 ） 2 ） 1 ） 2 ） 1 ） 2 ） 1 ） 2 ） 0 ． 七 6379 > 《 XRANGE mvstream " 1659255978127 一 0 " 1 ） " k1" 2 ） " VI" " 1659255981953 一 0 " 1 ） " k2" 2 ） " V2" " 1659255984966 一 0 " 1 ） " k3" 2 ） " V3" " 1659255987574 一 0 " 1 ） " k4" 2 ） " V4" 127 ． 0 ． 0 ． 七 6379 > XTRIM m stream maxlen 2 （ lnteger) 2 127 ． 0 ． 2 ） 2 ） 0 ． 七 6379 > 一 " 1659255984966 一 0 " 1 ） " k3" 2 ） " V3" " 1659255987574 一 0 " 1 ） " k4" 2 ） " V4"

      - MINID

        - 允许的最小id，从某个id值开始比该id值小的将会被抛弃
          > <br>
          >
          > ![示意图](../images/29bf3946e066393b.png)<br>图片文字（OCR）：127 ． 0 ． 2 ） 2 ） 1 2 ） 127 ． 0 ． 0 ． 七 6379 > XRANGE myst ream " 1659255984966 一 0 " 3 " 2 ） " V3" " 1659255987574 一 0 " 1 ） " 4 " 2 ） " V4" 0 ． 1 ： 6379 > XTRIM myst ream minid 1659255984966 一 0 （ lnteger) 0 127 ． 0 ． 0 ． 七 6379 > XRANGE myst ream _ + 1 ） 1 ） " 1659255984966 一 0 " 2 ） 1 ） " k3" 2 ） " V3" 2 ） 1 ） " 1659255987574 一 0 " 2 ） 1 ） " k4" 2 ） " V4" 127 ． 0 ． 0 ． 七 6379 > )(TRIM mystream minid 1659255987574 一 0 （ lnteger) 1 0 ． 1 ： 6379 > XRANGE myst ream _ + 127 ． 0 ． 1 ） 1 ） " 1659255987574 一 0 " 1 ） " k4" 2 ） 2 ） " V4" 0 127 ． 0 ． 0 ． 1 ： 6379 >

    - XREAD 

      - 用于获取消息（阻塞/非阻塞），只会返回大于指定ID的消息
        > ![示意图](../images/4c3fddd9d5e82226.png)<br>图片文字（OCR）：XREAD [COUNT count] BLOCK milliseconds] STREAMS key [key ． “ ] 旧 卩 D ． ． ． ] OUNT BLOCK 是 否 已 阻 塞 的 方 式 读 取 消 息 ， 默 认 不 阻 塞 ， 为 0， 表 示 永 远 阝 且 塞

      - 非阻塞
        > | $代表特殊ID，表示以当前Stream已经存储的最大的ID作为最后一个ID，当前Stream中不存在大于当前最大ID的消息，因此此时返回nil |
        > | --- |
        > | 0-0代表从最小的ID开始获取Stream中的消息，当不指定count，将会返回Stream中的所有消息，注意也可以使用0（00/000也都是可以的……） |
        > |  |
        >
        > ![示意图](../images/dca834b90fa91e7b.png)<br>图片文字（OCR）：0 ． 七 6379 > XREAD count 2 streams mystream $ 127 ． 0 ． 0 ． 七 6379 > XREAD count 2 streams mystream 0 一 0 127 ． 0 ． 1 ） 1 ） 2 ） 1 ） 1 ） " 1659256695961 一 0 " 2 ） 1 ） " kl" 2 ） " VI" 2 ） 1 ） " 1659256698964 一 0 " 2 ） 1 ） " k2" 2 ） "V2" 0 ． 1 ： 6379 > 一 127 ． 0 ． 1 ） 1 ） " ream" 2 ） 1 ） 1 ） " 1659256695961 一 0 " 2 ） 1 ） " kl" 2 ） " VI" 2 ） 1 ） " 1659256698964 一 0 " 2 ） 1 ） " k2" 2 ） " V2" 0 127 ． 0 ． 0 ． 1 ： 6379 >

      - 阻塞
        > 请redis-cli启动第2个客户端连接上来
        >
        > ![示意图](../images/7cce33670777f6d1.png)<br>图片文字（OCR）：文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 终 端 0 〕 帮 助 （ H 〕 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 127 ． 0 ． 0 ． 七 6379 > 生 产 者 127 ． 0 ． 0 ． 1 ： 6379 > 终 端 (T) 帮 助 （ H 〕 127 ． 0 ． 127 ． 0 ． 0 ． 七 6379 > XREAD count 1 block " myst 1 ） 1 ） 2 ） 0 ． 1 ： 6379 > 消 费 者 127 ． 0 ． 0 ． 七 6379 > 0 streams m stream 1 ） 生 99S 〕 1 ） " 1659257657079 一 0 " 2 ） 1 ） " k7" 2 ） "V7" 127 ． 0 ． 0 ． 七 6379 > XLEN myst ream lnte e r 6 127 ． 0 ． 0 ． 七 6379 > xadd mystream * k7 v7 " 1659257657079 一 0 " 一 有 消 息 就 回 （ 32

      - 小总结(类似java里面的阻塞队列)
        > | Stream的基础方法，使用xadd存入消息和xread循环阻塞读取消息的方式可以实现简易版的消息队列，交互流程如下 |
        > | --- |
        >
        > ![示意图](../images/2b3f70f740e2bd2c.png)<br>图片文字（OCR）：垃 取 stream
        >
        > <br>
        >
        > 对比List结构
        >
        > <br>
        >
        > ![示意图](../images/91906e5681b8d7ce.png)<br>图片文字（OCR）：mylist LAJSH e d 0 消 费 者

  - 消费组相关指令

    - XGROUP CREATE

      - 用于创建消费者组
        > ![示意图](../images/540fe728f2b8b617.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > XGROUP CREATE myst ream groupA $ XGROUP CREATE myst ream groupB 0 0
        >
        > $表示从Stream尾部开始消费
        >
        > 0表示从Stream头部开始消费
        >
        > 创建消费者组的时候必须指定 ID, ID 为 0 表示从头开始消费，为 $ 表示只消费新的消息，队尾新来

    - XREADGROUP GROUP

      - “>”，表示从第一条尚未被消费的消息开始读取

      - 消费组groupA内的消费者consumer1从mystream消息队列中读取所有消息
        > <br>
        >
        > ![示意图](../images/2856b0540ed3705a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > OK 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > XGROUP CREATE myst ream groupA 0 一 0 XGROUP CREATE myst ream groupB 0 一 0 XREADGROUP GROUP groupA consumerl STREA 卜 IS mystream > 1 ） 1 ） 2 ） （ nil) （ nil) " myst ream 1 ） 1 ） 2 ） 2 ） 1 ） 2 ） 3 ） 1 ） 2 ） " 1659430290156 一 0 " 1 ） " k3" 2 ） " V3" " 1659430293537 一 0 " 1 ） " k4" 2 ） " V4" " 1659430750387 一 0 " 1 ） "id" 2 ） " 11 " stream 中 的 消 息 一 旦 被 消 鉬 里 的 一 个 消 者 读 取 了 ， 就 不 能 再 被 该 消 组 内 的 具 他 消 者 读 取 了 ， 即 同 一 个 消 鉬 里 的 消 者 不 能 消 同 一 条 消 息 。 刚 才 的 XREADGROUP 命 令再执 行 一 次 ， 此 读 到 的 就 是 空 佰 127 ． 0 ． 0 ． 1 ： 6379 > XREADGROUP GROUP groupA consumerl STREAMS myst ream > 127 ． 0 ． 0 ． 1 ： 6379 > XREADGROUP GROUP groupA consumer2 STREAMS myst ream > 0

      - 但是，不同消费组的消费者可以消费同一条消息
        > ![示意图](../images/f4a6eb1634d9216f.png)<br>图片文字（OCR）：0 ． 1 ： 6379 > XREADGROUP GROUP groupA consumer3 STREAMS myst ream > 127 ． 0 ． （ nil 〕 生 0 ． 1 ： 6379 > XREADGROUP GROUP groupB consumerl STREAMS myst ream > " myst ream" 1 ） 1 ） 2 ） nil 127 ． 0 ． 0 ． 1 ： 6379 > 1 ） 2 ） 3 ） 1 ） 2 ） 1 ） 2 ） 1 ） 2 ） " 1659430290156 一 0 " 1 ） " k3" 2 ） " V3" " 1659430293537 一 0 " 1 ） " k4" 2 ） " V4" " 1659430750387 一 0 " 1 ） "id" 2 ） " 11 " 0 ． 1 ： 6379 > XREADGROUP GROUP groupB consumer2 STREAMS myst ream >

      - 消费组的目的？？
        > 让组内的多个消费者共同分担读取消息，所以，我们通常会让每个消费者读取部分消息，从而实现消息读取负载在多个消费者间是均衡分布的
        >
        > ![示意图](../images/9b2c54fe5c2a5260.png)<br>图片文字（OCR）：127 ． 0 ． OK 127 ． 0 ． 1 ） 1 ） 2 ） 1 ） 1 ） 2 ） 127 ． 0 ． 1 ） 1 ） 2 ） （ nil) 0 ． 1 ： 6379 > XGROUP CREATE myst ream groupC 0 一 0 0 ． 1 ： 6379 > XREADGROUP GROUP groupC consumerl count 1 st reams myst ream > " ream" 1 ） 1 ） " 1659430290156 一 0 " 2 ） 1 ） " k3" 2 ） " V3" 127 ． 0 ． 0 ． 1 ： 6379 > XREADGROUP GROUP " myst ream" 1 ） 1 ） " 1659430293537 一 0 " 2 ） 1 ） " k4" 2 ） " V4" roupC consumer2 COUnt 1 St reams myst ream > 0 ． 1 ： 6379 > XREADGROUP GROUP groupC consumer3 count 1 st reams myst ream > " ream" 1 ） 1 ） " 1659430750387 一 0 " 2 ） 1 ） "id" 2 ） " 11 " 1 ： 6379 > XREADGROUP GROUP groupC consumer4 count 1 st reams myst ream > 。 1 ： 6379 >

    - 重点问题
      > | 1问题 | 基于 Stream 实现的消息队列，如何保证消费者在发生故障或宕机再次重启后，仍然可以读取未处理完的消息？ |
      > | --- | --- |
      > | 2 | Streams 会自动使用内部队列（也称为 PENDING List）留存消费组里每个消费者读取的消息保底措施，直到消费者使用 XACK 命令通知 Streams“消息已经处理完成”。 |
      > | 3 | 消费确认增加了消息的可靠性，一般在业务处理完成之后，需要执行 XACK 命令确认消息已经被消费完成 |
      >
      > ![示意图](../images/c38990a4b4e6268d.png)<br>图片文字（OCR）：xadd group create xreadgroup XCIC

    - XPENDING

      - 查询每个消费组内所有消费者「已读取、但尚未确认」的消息
        > ![示意图](../images/300dcbac8ec60ed4.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > XPENDING myst ream rou A 1 ） （ lnteger) 3 2 ） " 1659430290156 一 0 " ． 一 0 所 有 费 者 读 取 的 馬 《 卜 旧 3 ） " 1659430750387 一 0 枷 哂 ． ． ， · · 所 有 费 者 读 取 的 馬 丈 旧 4 ） 1 ） 1 ） "consumerl" 2 ） 127 ． 0 ． 0 ． 七 6379 > XPENDING 1 ） （ lnteger) 3 2 ） " 1659430290156 一 0 " 3 ） " 1659430750387 一 0 " 4 ） 1 ） 1 ） "consumerl" 2 ） " 3 " eam groupB 一 口 气 读 3 条 127 ． 0 ． 0 ． 1 ： 6379 > XPENDING myst ream groupC 1 ） （ lnteger) 3 2 ） " 1659430290156 一 0 " 3 〕 4 ） 1 ） 2 〕 3 ） 12 1 ） 1 ） 1 ） 2 ） " consumerl" " consume r2" " consumer3" 3 个 费 者 分 刂 读 取

      - 查看某个消费者具体读取了哪些数据
        > ![示意图](../images/5e320453b1892c85.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > XPENDING myst ream groupC 1 ） （ lnteger) 3 2 ） " 1659430290156 一 0 " 3 ） 4 ） 1 ） 2 〕 3 ） 12 1 ） 1 〕 1 ） 2 ） " consumerl" " consume r2" " consumer3" 3 个 费 者 分 刂 读 取
        >
        > | 下面抓图所示：consumer2已读取的消息的 ID是1659430293537-0一旦消息1659430293537-0被consumer2处理了consumer2就可以使用 XACK 命令通知 Streams，然后这条消息就会被删除 |
        > | --- |
        >
        > ![示意图](../images/c5278681e43b6b5f.png)<br>图片文字（OCR）：127 ． 0 ． 1 ） 1 ） 2 ） 2 ） 1 2 ） 3 ） 1 ） 2 ） 127 ． 0 ． 2 ） 3 ） 4 ） 0 ． 七 6379 > XRANGE mystream " 1659430290156 一 0 " 1 ） " k3" 2 " V3" " 1659430293537 一 0 " 1 ） " 4 " 2 ） " V4" " 1659430750387 一 0 " 1 ） "id" 2 ） " 11 " 0 ． 七 6379 > XPENDING myst ream groupC " consume r2" （ lnteger) 1204177 （ lnteger) 1 0 127 ． 0 ． 0 ． 1 ： 6379 > + 10 consumer2

    - XACK

      - 向消息队列确认消息处理已完成
        > ![示意图](../images/53d4fa8d48a2b71a.png)<br>图片文字（OCR）：127 ． 0 ． 1 ） 1 ） 2 ） 3 ） 4 ） 0 ． 七 6379 > XPENDING myst ream groupC " 1659430293537 一 0 " " consumer2" + 10 consumer2 （ lnteger) （ lnteger) 127 ． 0 ． 0 ． 七 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > （ empty array) 127 ． 0 ． 0 ． 1 ： 6379 > 1204177 1 XACK mystream groupC 1659430293537 一 0 XPENDING myst ream groupC _ + 10 consumer2 0
        >
        > <br>
        >
        > ![示意图](../images/9c825344d035d7c3.png)<br>图片文字（OCR）：127 ． 0 ． 1 〕 1 ） 2 ） 3 ） 4 ） 2 ） 1 ） 2 ） 3 ） 4 0 ． 七 6379 > XPENDING m stream groupD + 10 consumerl " 1659430290156 一 0 " " consumerl" （ lnteger) 370524 （ lnte 659430293537 一 " consume rl" （ lnteger) 139698 lnte e r 1 127 ． 0 ． 0 ． 七 6379 > （ lnteger) 1 氵 殳 有 a 〔 k 之 前 2 条 记 录 ， 读 亘 ack 功 确 认 一 条 ， 派 回 1 ream groupD 659430293537 一 0 127 ． 0 ． 1 ） 1 ） 2 ） 3 ） 4 〕 0 ． 七 6379 > XPENDING mystream groupD _ + 10 consumerl " 1659430290156 一 0 " " consumerl" （ lnteger) 395434 （ lnte e r) 1 127 ． 0 ． 0 ． 七 6379 > ack 签 寸 后 一 条

  - XINFO 用于打印Stream\Consumer\Group的详细信息
    > ![示意图](../images/16f98a2e8b60d10d.png)<br>图片文字（OCR）：XinfO 12 7 ． 囗 ． 囗 ． I ： 3 7 g 〉 eng 2 〕 4 〕 〔 lnteger 〕 〔 lnteger 〕 last- generated- 《 彐 55s43 囗 75 囗 3 日 7 一 囗 凵 max- deleted- ent ry- 1 囗 〕 凵 囗 一 囗 凵 ent ries- added 12 〕 (lnteger 〕 4 recorded- first- ent ry- id 1 引 14 〕 《 彐 55s43 囗 2S 囗 155 一 囗 g rOUPS 15 5 4 3 囗 2 囗 155 一 囗 k3 2 〕 1 〕 last-entry 日 7 一 囗 凵 2 〕 1 〕 ： 537s 〉 0 12 7 ． 囗 ． 囗 ． I

#### 使用建议

- Stream还是不能100%等价于Kafka、RabbitMQ来使用的，生产案例少，慎用

- 仅仅代表本人愚见，不权威

### Redis位域(bitfield)

#### 了解即可

#### 是什么

- 官网
  > ![示意图](../images/83288dcb9c71750c.png)<br>图片文字（OCR）：BITFIELD key [GET type offset] [SET type offset value] [INCRBY type offset increment] [OVERFLOW WRAPISATIFAIL] BITFIELD 令 可 以 一 个 R 字 符 串 看 作 是 一 个 庄 二 进 制 位 组 成 的 数 组 ， 并 对 汶 《 、 组 中 任 意 偏 移 进 行 访 问 。 可 以 便 用 该 命 令 对 一 个 有 符 号 的 5 位 整 型 数 的 第 1234 位 设 凿 指 定 值 ， 也 可 以 对 一 个 31 亻 立 无 符 号 整 型 数 的 第 4567 位 进 行 取 值 。 类 似 地 ， 丕 命 令 可 以 对 指 定 的 整 数 进 行 自 增 和 自 减 作 ， 可 配 置 的 上 溢 和 下 溢 处 理 作 。 命 令 可 以 在 一 次 讠 周 用 中 同 时 对 多 《 、 垃 范 围 进 行 作 ： 它 接 受 一 系 列 待 BITFIELD 数 组 中 的 每 个 元 素 就 是 对 应 作 的 执 行 执 行 的 作 作 为 参 数 ， 并 返 回 一 《 、 组 例 如 ， 对 位 于 5 位 有 符 号 整 数 的 偏 移 量 100 执 行 自 作 ， 并 获 取 位 于 偏 移 畢 0 上 的 4 位 长 无 符 号 整 数 〉 BITFIELD 旺 y INCRBY l) (integer) 1 2 ） (integer) 0 i 5 100 1 GET u4 相 关 品 令 · APPEND · BITCOU NT 。 BITFIELD · BITOP · BITPOS · DECR · DECRBY · GET · GETBIT · GETRANGE · GETSET · INCR · INCRBY · INCRBYFLOAT

- https://redis.com.cn/commands/bitfield.html

#### 能干嘛
> ![示意图](../images/43cc849c90600e57.png)<br>图片文字（OCR）：用 途 BITFIELD 命 令 的 作 雄 在 于 它 能 够 将 很 多 小 的 整 数 储 存 到 一 个 长 较 大 的 位 中 ， 又 或 者 将 一 《 、 《 丰 庞 大 的 踺 分 割 为 多 《 、 小 的 撻 来 进 行 肱 存 ， 从 而 非 高 效 地 便 总 内 存 ， 便 得 Redis 能 够 得 到 更 多 不 同 的 应 用 一 一 特 引 是 在 实 时 分 析 领 域 ： BITFIELD 能 够 以 指 定 的 方 式 对 计 溢 出 进 行 控 制 的 能 力 ， 便 得 它 可 以 被 应 雄 于 汶 一 领 域 。
>
> hello 等价于 0110100001100101011011000110110001101111
>
> <br>

- 位域修改

- 溢出控制

#### 一句话

- 将一个Redis字符串看作是一个由二进制位组成的数组<br>并能对变长位宽和任意没有字节对齐的指定整型位域进行寻址和修改

#### 命令基本语法
> ![示意图](../images/3f0dd02e3c2a77c2.png)<br>图片文字（OCR）：下 面 是 已 支 持 的 命 令 列 表 _ 返 回 指 定 的 位 域 GET 〈 t 刃 〉 &lt;offset> 一 设 置 指 定 位 域 的 值 并 返 回 它 的 原 值 SET 〈 t 刃 〉 &lt;offset> 〈 valu 〉 · INCRBY 〈 t “ &lt;offset> &lt;increment> _ 自 或 自 河 (ÄDRincrement 为 负 数） 指 定 位 0 的 值 并 返 回 它 的 新 值 还 有 一 个 命 令 通 过 设 舀 溢 出 行 为 来 改 变 调 用 INC Y 指 令 的 后 序 犀 作 ． · OVERFLOW [ W ISAT IFAIL] 当 要 一 个 整 型 时 ， 有 符 号 整 型 在 位 数 前 加 i ， 无 符 号 在 位 数 前 加 u 。 例 如 ， u8 是 一 个 8 位 的 无 符 号 整 型 i16 是 一 个 16 位
>
> <br>
>
> BITFIELD key [GET type offset] [SET type offset value] [INCRBY type offset increment] [OVERFLOW WRAP|SAT|FAIL]

#### 案例

- Ascii码表

  - https://ascii.org.cn/

- 基本命令代码实操

  - BITFIELD key [GET type offset]
    > ![示意图](../images/0374cb43682fcf75.png)
    >
    > ![示意图](../images/6415632925557e4a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > set fieldkey hello 18 0 18 8 OK 127 ． 0 ． 0 ． 1 ： 6379 > BITFIELD 1 ） （ lnteger) 104 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 101 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 108 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 108 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 111 0 127 ． 0 ． 0 ． 七 6379 > fieldkey get fieldkey get fieldkey get fieldkey get fieldkey get 18 18 18 16 24 32     ![示意图](../images/ca077bc12cbbf223.png)<br>图片文字（OCR）：一 湛 制 （ 高 位 < 一 低 亻 瞓 0110 10D0 0110 01D1 0110 11D0 0110 11D0 0110 1111
    >
    > hello 等价于 0110100001100101011011000110110001101111
    >
    > ![示意图](../images/5ef995e2eeaaa47c.png)<br>图片文字（OCR）：BITFIELD 可 以 一 个 R 字 符 串 看 作 是 一 个 由 二 进 制 位 组 成 的 数 组 ， 并 对 汶 亻 、 组 中 任 意 偏 移 进 行 访 问 。 可 以 便 用 该 命 令 对 一 个 有 符 号 的 5 位 整 型 数 的 第 1234 位 设 凿 指 定 值 ， 也 可 以 对 一 个 31 亻 立 无 符 号 整 型 数 的 第 4567 位 进 行 取 值 。 类 似 地 ， 丕 命 令 可 以 对 指 定 的 整 数 进 行 自 增 和 自 减 作 ， 可 配 置 的 上 溢 和 下 溢 处 理 作 。

  - BITFIELD key [SET type offset value]
    > ![示意图](../images/b33dc7bf86e236cf.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > set 1e OK 127 ． 0 ． 0 ． 1 ： 6379 > BITFIELD 18 0 1 ） （ lnteger) 104 127 ． 0 ． 0 ． 七 6379 > BITFIELD 18 8 1 ） （ lnteger) 101 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 108 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 108 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 ） （ lnteger) 11 127 ． 0 ． 0 ． 七 6379 > BITFIELD 1 lnte e r 101 127 ． 0 ． 0 ． 七 6379 > get 1e " hxllo" 127 ． 0 ． 0 ． 七 6379 > fieldkey get fieldkey get fieldkey get fieldkey get fieldkey get fieldkey set 18 16 18 24 18 32 # 从 弟 9 个 位 开 始 ， 妾 下 来 8 个 位 用 有 符 号 数 120 （ 字 母 x ） 替 换 18 8 120
    >
    > <br>
    >
    > ![示意图](../images/33b99d3b82ba1a19.png)

  - BITFIELD key  [INCRBY type offset increment]
    > ![示意图](../images/f47b01953ffe7a18.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > 1 ） （ lnteger) 11 127 ． 0 ． 0 ． 七 6379 > 1 ） （ lnteger) 12 127 ． 0 ． 0 ． 七 6379 > 1 ） （ lnteger) 13 127 ． 0 ． 0 ． 七 6379 > 1 ） （ lnteger) 14 127 ． 0 ． 0 ． 七 6379 > lnte e r 15 1 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > set 1e ey e 0 bitfield fieldkey incrby bitfield fieldkey incrby bitfield fieldkey incrby bitfield fieldkey incrby bitfield fieldkey incrby bitfield fieldkey incrby u4 u4 u4 u4 u4 u4 2 2 2 2 2 2 1 1 1 1 1 1 # 从 弟 3 个 位 开 始 ， 翼 唞 妾 下 来 的 4 位 无 符 号 数 + 1 # 獸 认 。 ve 。 w 为 wrap ， 即 循 溢 出

    - 默认情况下, INCRBY 使用 WRAP 参数

  - 溢出控制OVERFLOW [WRAP|SAT|FAIL]

    - WRAP: 使用回绕（wrap around）方法处理有符号整数和无符号整数的溢出情况
      > <br>
      >
      > ![示意图](../images/b298a584a5fbc676.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > 18 0 1 ） （ lnteger) 97 127 ． 0 ． 0 ． 七 6379 > 18 0 1 lnte e r 97 127 ． 0 ． 0 ． 七 6379 > 18 0 18 0 set test bitfield bitfield bitfield test test test test test get set get set # a 对 应 的 ascl 《 码 佰 97 127 138 # i8 表 示 有 符 号 8 位 二 进 制 ， 范 围 （ ． 128 ． 127 〕 # 獸 认 。 ve 。 w 为 wrap ， 即 循 溢 出 1 lnte e r 127 127 ． 0 ． 0 ． 七 6379 > bitfield 1 lnte e r 127 27 ． 0 ． 0 ． 七 6379 > 1t 1e 〕 （ lnte e r) 一 118 127 ． 0 ． 0 ． 七 6379 >

    - SAT: 使用饱和计算（saturation arithmetic）方法处理溢出，<br>下溢计算的结果为最小的整数值，而上溢计算的结果为最大的整数值
      > ![示意图](../images/1e34c589f6da4407.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > bitfield 1 ） （ lnteger) 一 118 127 ． 0 ． 0 ． 七 6379 > bitfield 1 ） （ lnteger) 一 118 127 ． 0 ． 0 ． 七 6379 > bit test test test get 18 0 overflow sat set i8 0 128 get 18 0

    - FAIL: 命令将拒绝执行那些会导致上溢或者下溢情况出现的计算，<br>并向用户返回空值表示计算未被执行
      > ![示意图](../images/ad526e8843b10378.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > bitfield 1 ） （ lnteger) 一 118 127 ． 0 ． 0 ． 七 6379 > bitfield 1 ） （ lnteger) 一 118 127 ． 0 ． 0 ． 七 6379 > bit 1 ） （ lnteger) 1 127 ． 0 ． 0 ． 七 6379 > bitfield 1 ） （ nil) 127 ． 0 ． 0 ． 1 ： 6379 > test test test test get 18 0 overflow sat set i8 0 128 get 18 0 overflow fail set i8 0 827

### 落地案例实战-高级篇再见
> ![示意图](../images/ac84fc84d6d9e82a.png)<br>图片文字（OCR）：hello № 囝 0110110101t0111101101101 CA>B>C>CJ { 吕 < C } {A:I, 陟 C•3} 01101101 01101111 01101101 Bitmap BitGield Hash List Sorted 。 s 卩 引 Hyper103 Stream

