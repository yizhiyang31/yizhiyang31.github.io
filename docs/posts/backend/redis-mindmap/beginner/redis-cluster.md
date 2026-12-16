# Redis集群(cluster)

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis集群(cluster)

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### 定义
> **由于数据量过大**，单个Master复制集难以承担，因此需要对多个复制集进行集群，形成水平扩展每个复制集只负责存储整个数据集
>
> 的一部分，这就是Redis的集群，其作用是提供在多个Redis节点间共享数据的程序集。
>
> ![示意图](../images/439382befadf1034.png)![示意图](../images/26da466427bd5bc7.png)

### 官网

#### https://redis.io/docs/reference/cluster-spec/

### 一图
> ![示意图](../images/0243e256872bc4dc.png)<br>图片文字（OCR）：Redis CIu±er read/write CI iehts 一 2 一 0 弋 SI 一 CIients 0 一 8

### 一句话

#### Redis集群是一个提供在多个Redis节点间共享数据的程序集

#### Redis集群可以支持多个Master

## 能干嘛

### Redis集群支持多个Master，每个Master又可以挂载多个Slave

#### 读写分离

#### 支持数据的高可用

#### 支持海量数据的读写存储操作

### 由于Cluster自带Sentinel的故障转移机制，内置了高可用的支持，无需再去使用哨兵功能

### 客户端与Redis的节点连接，不再需要连接集群中所有的节点，只需要任意连接集群中的一个可用节点即可

### 槽位slot负责分配到各个物理服务节点，由对应的集群来负责维护节点、插槽和数据之间的关系

## 集群算法-分片-槽位slot

### 官网出处
> ![示意图](../images/0dc8b787d9286230.png)<br>图片文字（OCR）：redis Documentatlon About Getting started Data types USlng RedlS Managing RedlS Command tips Modules API Sentinel clients GET STARTED DOCS COMMANDS RESOURCES COMMUNITY SUPPORT Download Command key specificatic PrOtOCOl spec Client handling EVlCtlOn Overview Of Red is Cluster main components Key distribution model The cluster's key space is split intO 16384 slots, effectively setting an upper limit for the cluster size of 16384 master nodes (however, the suggested max size Of nodes is on the order of ～ 1000 nodes). Each master node in a cluster handles a 」 bset of the 16384 hash slots. The cluster is stable when there iS no cluster reconfigt 」 ration in progress (i.e. where hash SlOtS are being moved from one node tO another). When the cluster is stable, a single hash slOt will be served by a single node (however the serving node can have one or more replicas that will replace it in the case Of net splits or failures, and that can be 」 sed in order tO scale read operations where reading stale data is acceptable). The base algorithm used tO map keys tO hash slots is the following (read the next paragraph for the hash tag exception tO this rt 」 《 刨 ： HASH SLOT CRC16( key ） mod 16384

#### 翻译说明
> ![示意图](../images/8da1ece0a4f903d2.png)<br>图片文字（OCR）：GoogIe 翻 译 文 字 0 艾 网 站 英 语 中 文 （ 简 ） 德 语 中 文 〔 筒 体 〕 日 语 The cluster's key space is split intO 1 6384 slots, effectively setting an upper limit for the cluster size Of 1 6384 master nodes (however, the suggested max size Of nodes is on the order of ～ 1 000 nodes). Each master node in a cluster handles a subset of the 1 6384 hash SlOtS. The cluster is stable when there is no cluster reconflguration in progress (i.e. where hash SlOtS are being moved from one node 10 another). When the cluster is stable, a single hash slOt will be served by a single node (however the serving node can have one or more replicas that will replace it in the case Of net splits or failures, and that can be used in order ℃ scale read operations where reading stale data is acceptable). 集 群 的 蕊 钥 空 间 被 分 成 16384 ' 1 、 ， 有 效 地 设 置 了 16384 个 主 节 点 的 集 群 大 小 上 限 〔 但 是 ， 建 议 的 最 大 节 点 大 小 约 为 1000 个 节 翎 集 群 中 的 莓 个 主 节 点 处 理 16384 个 哈 希 的 一 ， 1 、 寻 集 。 当 没 有 集 群 生 新 配 正 在 进 行 时 〔 即 晗 希 从 一 个 节 点 移 动 到 另 一 个 节 点 〕 是 定 的 。 当 集 群 稳 定 时 ， 单 个 哈 希 将 由 单 个 节 点 扌 是 供 报 务 〔 但 是 ， 服 务 节 点 可 以 有 一 个 或 多 个 副 本 ， 在 双 络 分 裂 或 故 蓮 的 信 况 下 替 懊 它 ， 并 且 可 以 于 扩 展 读 取 旧 数 据 是 可 接 受 的 操 作 ） ：

### redis集群的槽位slot
> ![示意图](../images/151c578a3ef5d175.png)<br>图片文字（OCR）：Redis 集 群 的 数 据 分 片 Red is 集 群 一 ， 而 是 弓 ] 入 了 一 Red is 集 群 有 16384 个 眙 希 ， 莓 个 key 通 过 CRCI 6 校 验 后 对 1 5384 取 模 来 决 定 放 置 哪 个 集 群 的 莓 个 节 点 负 责 一 部 分 hash 鬯 举 个 例 子 比 如 当 前 集 群 有 3 个 节 点 ， 那 么 ．
>
> ![示意图](../images/2713349da93a2320.png)<br>图片文字（OCR）：HASH SLOT = C RC 16(key) mod 16384 每 个 key 都 通 过 计 篡 得 到 对 应 的 s t 槽 位 0 ． 16383 上 面 的 数 砍 成 3 0 redis 存 弘 61 个 hash ． 弘 61 ． 10922 0 redis 10923 ． 16383 0 redis 存韉弘62个hash@“ 5 1 +hashö

### redis集群的分片
> | 分片是什么 | 使用Redis集群时我们会将存储的数据分散到多台redis机器上，这称为分片。简言之，集群中的每个Redis实例都被认为是整个数据的一个分片。 |
> | --- | --- |
> | 如何找到给定key的分片 | 为了找到给定key的分片，我们对key进行CRC16(key)算法处理并通过对总分片数量取模。然后，使用确定性哈希函数，这意味着给定的key将多次始终映射到同一个分片，我们可以推断将来读取特定key的位置。 |
>
> ![示意图](../images/2713349da93a2320.png)<br>图片文字（OCR）：HASH SLOT = C RC 16(key) mod 16384 每 个 key 都 通 过 计 篡 得 到 对 应 的 s t 槽 位 0 ． 16383 上 面 的 数 砍 成 3 0 redis 存 弘 61 个 hash ． 弘 61 ． 10922 0 redis 10923 ． 16383 0 redis 存韉弘62个hash@“ 5 1 +hashö

### 他两的优势
> **最大优势，方便扩缩容和数据分派查找**
>
> ![示意图](../images/61427e28a80eece2.png)<br>图片文字（OCR）：吉 构 很 容 毙 添 加 或 者 册 」 除 节 比 如 如 果 我 想 新 添 加 个 节 点 D ， 我 需 要 从 节 点 A, 已 C 中 得 部 分 临 到 D 上 ． 如 果 我 想 移 除 节 点 A ， 需 要 将 A 中 的 移 到 8 和 C 节 点 上 然 后 将 没 有 任 何 临 的 A 节 点 从 集 群 中 移 除 即 可 ． 由 于 从 一 个 节 点 将 晗 希 檑 移 动 到 一 个 节 点 并 不 会 停 止 服 务 ， 所 以 无 论 添 加 删 除 者 改 变 某 个 节 点 的 哈 希 临 的 数 量 都 不 会 造 成 集 群 不 可 厍 的 状 态 ．
>
> ![示意图](../images/3154f59bdcd5d8ac.png)<br>图片文字（OCR）：HASH SLOT = C RC 16(key) mod 16384 每 个 key 都 通 过 计 篡 得 到 对 应 的 s t 槽 位 0 ． 16383 上 面 的 数 砍 成 3 0 redis 存 弘 61 个 hash ． 弘 61 ． 10922 0 redis 10923 ． 16383 0 redis 存韉弘62个hash@“ 5 1 +hashö

### slot槽位映射，一般业界有3种解决方案

#### 哈希取余分区
> ![示意图](../images/42982022952c7447.png)<br>图片文字（OCR）：0 redis 写 作 hash(key)/3 0 redis 0 redis
>
> | 2亿条记录就是2亿个k,v，我们单机不行必须要分布式多机，假设有3台机器构成一个集群，用户每次读写操作都是根据公式：hash(key) % N个机器台数，计算出哈希值，用来决定数据映射到哪一个节点上。 |
> | --- |
> | 优点：  简单粗暴，直接有效，只需要预估好数据规划好节点，例如3台、8台、10台，就能保证一段时间的数据支撑。使用Hash算法让固定的一部分请求落到同一台服务器上，这样每台服务器固定处理一部分请求（并维护这些请求的信息），起到负载均衡+分而治之的作用。 |
> | 缺点：   原来规划好的节点，进行扩容或者缩容就比较麻烦了额，不管扩缩，每次数据变动导致节点有变动，映射关系需要重新进行计算，在服务器个数固定不变时没有问题，如果需要弹性扩容或故障停机的情况下，原来的取模公式就会发生变化：Hash(key)/3会变成Hash(key) /?。此时地址经过取余运算的结果将发生很大变化，根据公式获取的服务器也会变得不可控。某个redis机器宕机了，由于台数数量变化，会导致hash取余全部数据重新洗牌。 |

- 缺点那？？？
  > ![示意图](../images/42982022952c7447.png)<br>图片文字（OCR）：0 redis 写 作 hash(key)/3 0 redis 0 redis
  >
  > |  |
  > | --- |
  > | 缺点： |
  > | 原来规划好的节点，进行扩容或者缩容就比较麻烦了额，不管扩缩，每次数据变动导致节点有变动，映射关系需要重新进行计算，在服务器个数固定不变时没有问题，如果需要弹性扩容或故障停机的情况下，原来的取模公式就会发生变化：Hash(key)/3会变成Hash(key) /?。此时地址经过取余运算的结果将发生很大变化，根据公式获取的服务器也会变得不可控。某个redis机器宕机了，由于台数数量变化，会导致hash取余全部数据重新洗牌。 |

#### 一致性哈希算法分区

- 是什么
  > 一致性Hash算法背景
  >
  > 一致性哈希算法在1997年由麻省理工学院中提出的，设计目标是为了解决
  >
  > 分布式缓存数据变动和映射问题，某个机器宕机了，分母数量改变了，自然取余数不OK了。

- 能干嘛

  - 提出一致性Hash解决方案。<br>目的是当服务器个数发生变动时，<br>尽量减少影响客户端到服务器的映射关系

- 3大步骤

  - 算法构建一致性哈希环
    > 一致性哈希环
    >
    > 一致性哈希算法必然有个hash函数并按照算法产生hash值，这个算法的所有可能哈希值会构成一个全量集，这个集合可以成为一个hash空间[0,2^32-1]，这个是一个线性空间，但是在算法中，我们通过适当的逻辑控制将它首尾相连(0 = 2^32),这样让它逻辑上形成了一个环形空间。
    >
    > 它也是按照使用取模的方法，前面笔记介绍的节点取模法是对节点（服务器）的数量进行取模。而一致性Hash算法是对2^32取模，简单来说，一致性Hash算法将整个哈希值空间组织成一个虚拟的圆环，如假设某哈希函数H的值空间为0-2^32-1（即哈希值是一个32位无符号整形），整个哈希环如下图：整个空间按顺时针方向组织，圆环的正上方的点代表0，0点右侧的第一个点代表1，以此类推，2、3、4、……直到2^32-1，也就是说0点左侧的第一个点代表2^32-1， 0和2^32-1在零点中方向重合，我们把这个由2^32个点组成的圆环称为Hash环。
    >
    > ![示意图](../images/f9059a2c68326ed3.png)

  - redis服务器IP节点映射
    > 节点映射
    >
    > 将集群中各个IP节点映射到环上的某一个位置。
    >
    > 将各个服务器使用Hash进行一个哈希，具体可以选择服务器的IP或主机名作为关键字进行哈希，这样每台机器就能确定其在哈希环上的位置。假如4个节点NodeA、B、C、D，经过IP地址的哈希函数计算(hash(ip))，使用IP地址哈希后在环空间的位置如下：
    >
    > ![示意图](../images/9c20c306a436483d.png)<br>图片文字（OCR）：NOde D 4 Hash N0de 8 Hash

  - key落到服务器的落键规则
    > 当我们需要存储一个kv键值对时，首先计算key的hash值，hash(key)，将这个key使用相同的函数Hash计算出哈希值并确定此数据在环上的位置，**从此位置沿环顺时针“行走”**，第一台遇到的服务器就是其应该定位到的服务器，并将该键值对存储在该节点上。
    >
    > 如我们有Object A、Object B、Object C、Object D四个数据对象，经过哈希计算后，在环空间上的位置如下：根据一致性Hash算法，数据A会被定为到Node A上，B被定为到Node B上，C被定为到Node C上，D被定为到Node D上。
    >
    > ![示意图](../images/e9a894a084f5d6bd.png)

- 优点

  - 一致性哈希算法的容错性
    > **容错性**
    >
    > 假设Node C宕机，可以看到此时对象A、B、D不会受到影响。一般的，在一致性Hash算法中，如果一台服务器不可用，则受影响的数据仅仅是此服务器到其环空间中前一台服务器（即沿着逆时针方向行走遇到的第一台服务器）之间数据，其它不会受到影响。简单说，就是C挂了，受到影响的只是B、C之间的数据且这些数据会转移到D进行存储。
    >
    > ![示意图](../images/9bb0850716d9388e.png)<br>图片文字（OCR）：Node D Hash Hash( Node A Hash Node B Hash ObjectC Hash NOde C

  - 一致性哈希算法的扩展性
    > 扩展性
    >
    > 数据量增加了，需要增加一台节点NodeX，X的位置在A和B之间，那收到影响的也就是A到X之间的数据，重新把A到X的数据录入到X上即可，
    >
    > 不会导致hash取余全部数据重新洗牌。
    >
    > ![示意图](../images/a6c6ea56937d8797.png)<br>图片文字（OCR）：Node D Hash Hash( Node A Hash Hash NOde C Hash Node B Hash ObjectC

- 缺点

  - 一致性哈希算法的数据倾斜问题
    > Hash环的数据倾斜问题
    >
    > 一致性Hash算法在服务**节点太少时**，容易因为节点分布不均匀而造成**数据倾斜**（被缓存的对象大部分集中缓存在某一台服务器上）问题，
    >
    > 例如系统中只有两台服务器：
    >
    > ![示意图](../images/5de819861c2070fd.png)

- 小总结
  > 为了在节点数目发生改变时尽可能少的迁移数据
  >
  > 将所有的存储节点排列在收尾相接的Hash环上，每个key在计算Hash后会顺时针找到临近的存储节点存放。
  >
  > 而当有节点加入或退出时仅影响该节点在Hash环上顺时针相邻的后续节点。
  >
  > 优点
  >
  > 加入和删除节点只影响哈希环中顺时针方向的相邻的节点，对其他节点无影响。
  >
  > 缺点
  >
  > 数据的分布和节点的位置有关，因为这些节点不是均匀的分布在哈希环上的，所以数据在进行存储时达不到均匀分布的效果。

#### 哈希槽分区

- 是什么
  > 1 为什么出现
  >
  > ![示意图](../images/559bca5148d602e8.png)<br>图片文字（OCR）：一 致 「 生 哈 希 算 法 的 数 据 倾 斜 问 题
  >
  > 哈希槽实质就是一个数组，数组[0,2^14 -1]形成hash slot空间。
  >
  > 2 能干什么
  >
  > 解决均匀分配的问题，在数据和节点之间又加入了一层，把这层称为哈希槽（slot），用于管理数据和节点之间的关系，现在就相当于节点上放的是槽，槽里放的是数据。
  >
  > ![示意图](../images/8ccb546b6dadfac6.png)<br>图片文字（OCR）：河 000000 到 0 redis
  >
  > 槽解决的是粒度问题，相当于把粒度变大了，这样便于数据移动。哈希解决的是映射问题，使用key的哈希值来计算所在的槽，便于数据分配
  >
  > 3 多少个hash槽
  >
  > 一个集群只能有16384个槽，编号0-16383（0-2^14-1）。这些槽会分配给集群中的所有主节点，分配策略没有要求。
  >
  > 集群会记录节点和槽的对应关系，解决了节点和槽的关系后，接下来就需要对key求哈希值，然后对16384取模，余数是几key就落入对应的槽里。HASH_SLOT = CRC16(key) mod 16384。以槽为单位移动数据，因为槽的数目是固定的，处理起来比较容易，这样数据移动问题就解决了。

  - HASH_SLOT = CRC16(key) mod 16384

- 哈希槽计算
  > Redis 集群中内置了 16384 个哈希槽，redis 会根据节点数量大致均等的将哈希槽映射到不同的节点。当需要在 Redis 集群中放置一个 key-value时，redis先对key使用crc16算法算出一个结果然后用结果对16384求余数[ CRC16(key) % 16384]，这样每个 key 都会对应一个编号在 0-16383 之间的哈希槽，也就是映射到某个节点上。如下代码，key之A 、B在Node2， key之C落在Node3上
  >
  > ![示意图](../images/47f3662a3054ef24.png)<br>图片文字（OCR）：00 0000000000000000000000000 0 筷 15383 00000000000 O 一 5450 0 redis 存 储 5451 个 貊 h 赫 ． 鞯 上 面 的 数 泪 莰 成 3 酚 5 51 一 《 0922 0 redis 存 储 5452 个 貊 h 赫 ． 《 0923 一 15 彐 83 0 redis 存 储 5451 个 貊 h 赫 ．![示意图](../images/4112f010a5489987.png)<br>图片文字（OCR）：@Te st public void test3() / / 讠 m or 亡 讠 0 ． [ettuce. C re · c[uster 、 .S[otHash; System.out.pr 、 1nt1n(S10tHash.getSLot( key: " 众 " ） ), System.out.pr 、 1nt1n(S10tHash.getSLot( key: " 8 " ） ） ； System.out.pr 、 1nt1n(S10tHash.getSLot( key: "C")); System.out.pr 、 1nt1n(S10tHash.getSLot( key: " he110 ' / / 5373 / / 5

### 经典面试题<br>为什么redis集群的最大槽数是16384个？

#### 为什么redis集群的最大槽数是16384个？
> Redis集群并没有使用一致性hash而是引入了哈希槽的概念。Redis 集群有16384个哈希槽，每个key通过CRC16校验后对16384取模来决定放置哪个槽，集群的每个节点负责一部分hash槽。但为什么哈希槽的数量是16384（2^14）个呢？
>
> | CRC16算法产生的hash值有16bit，该算法可以产生2^16=65536个值。换句话说值是分布在0~65535之间，有更大的65536不用为什么只用16384就够？作者在做mod运算的时候，为什么不mod65536，而选择mod16384？  HASH_SLOT = CRC16(key) mod 65536为什么没启用 |
> | --- |
>
> https://github.com/redis/redis/issues/2576
>
> ![示意图](../images/b2d38f12ca1ada9a.png)<br>图片文字（OCR）：why redis-cluster use 16384 slots? # 2576 Closed qunchenmy opened this issue on 1 2 May 2015 。 19 comments qunchenmy commented on 12 May 2015 why redis-cluster use 15384 s ？ 00 50 can have 2 ^ 1 5 一 1 = 55535 different remainders. antirez commented on 1 2 May 2015 is: Contributor 1 ． No “ heartbeat packets carry the full configuration of 3 n 已 that can be replaced in 3 n idempotent ay with the 0 尾 in order to update 3 n 00 config. This means they contal n the slots configuration for 3 node, in form, that uses 2k of space withl 6k slots, but ou 适 use 3 prohibitive 8k of space uslng 55k 到 ot & 2 ． At the same time it is unlikely that Redis Cluster would “ 3 尾 to more than 1 開 2 mater nodes because of other design tradeoffs. So 16k was in the rlght range to ensure enough 引 0 per master with 3 max 耐 10 閬 maters, but 彐 small enough number to propagate the 到 ot configuratlon as 3 raw bitmap easlly. Note that in small clusters the bitmap w00 be hard 地 compress because when N is small the bitmap would have slots/N bits set that is 3 large percentage of bits set

#### 说明1
> ![示意图](../images/469bd0c22c08a050.png)<br>图片文字（OCR）：antirez commented on 1 2 May 2015 is: Contributor 1 ． No “ heartbeat packets carry the full configuration of 3 n 已 that can be replaced in 3 n idempotent ay with the 0 尾 in order to update 3 n 00 config. This means they contal n the slots configuration for 3 node, in form, that uses 2k of space withl 6k slots, but ou 适 use 3 prohibitive 8k of space USlng 55k 到 ot & 2 ． At the same time it is unlikely that Redis Cluster would “ 3 尾 to more than 1 開 2 mater nodes because of other design tradeoffs. So 16k was in the rlght range to ensure enough 引 0 per master with 3 max 耐 10 閬 maters, but 彐 small enough number to propagate the 到 ot configuratlon as 3 raw bitmap easlly. Note that in small clusters the bitmap w00 be hard 地 compress because when N is small the bitmap would have slots/N bits set that is 3 large percentage of bits set<br>
>
> | 正常的心跳数据包带有节点的完整配置，可以用幂等方式用旧的节点替换旧节点，以便更新旧的配置。这意味着它们包含原始节点的插槽配置，该节点使用2k的空间和16k的插槽，但是会使用8k的空间（使用65k的插槽）。同时，由于其他设计折衷，Redis集群不太可能扩展到1000个以上的主节点。因此16k处于正确的范围内，以确保每个主机具有足够的插槽，最多可容纳1000个矩阵，但数量足够少，可以轻松地将插槽配置作为原始位图传播。请注意，在小型群集中，位图将难以压缩，因为当N较小时，位图将设置的slot / N位占设置位的很大百分比。 |
> | --- |
>
> ![示意图](../images/4a6dbe98bb89106b.png)<br>图片文字（OCR）：typedef struct { char sig [ 4 ] ； / 倌 号 标 示 丷 uint32_t urnt16 t uint16_t uint64_t uint64 t uint64_t uns igned totten ； / * 消 息 总 长 度 丷 type ； 消 息 类 型 ， 用 于 区 分 meet ， p 巧 ‰ pong 等 消 息 丷 COunt ； / 寥 冫 meet ， ping ， ping 消 息 类 型 / currentEpoch; / * 当 前 发 送 节 点 的 配 置 纪 元 丷 configEpoch; / * 主 节 点 / 从 节 点 的 主 节 点 配 置 纪 元 丷 offset; / 复 制 偏 量 丷 char mystots ICLUSTER_SLOTS/8 ] ； ／ * 发 送 节 点 负 责 的 槽 信 息 丷 C a r S veo CLUSTER_NAMELEN ； ／ * uint16_t port ； / 囗 号 準 / uint16—t ftags; / 发 送 节 点 标 识 区 分 主 从 角 色 ， 是 否 下 线 等 丷 unsigned char state; 发 送 节 点 所 处 的 集 群 状 态 丷 unsigned char mftagst31; / * 消 息 标 识 丷 union c1usterMsgData data / 粼 消 息 正 文 丷 ； } cIusterMsg ； nodeld 車 ／

#### 说明2
> ![示意图](../images/517770355f5ce7a1.png)<br>图片文字（OCR）：typedef struct { char sig [ 4 ] ； / 倌 号 标 示 丷 uint32_t urnt16 t uint16_t uint64_t uint64 t uint64_t uns igned totten ； / * 消 息 总 长 度 丷 type ； 消 息 类 型 ， 用 于 区 分 meet ， p 巧 ‰ pong 等 消 息 丷 COunt ； / 寥 冫 meet ， ping ， ping 消 息 类 型 / currentEpoch; / * 当 前 发 送 节 点 的 配 置 纪 元 丷 configEpoch; / * 主 节 点 / 从 节 点 的 主 节 点 配 置 纪 元 丷 offset; / 复 制 偏 量 丷 char mystots ICLUSTER_SLOTS/8 ] ； ／ * 发 送 节 点 负 责 的 槽 信 息 丷 C a r S veo CLUSTER_NAMELEN ； ／ * uint16_t port ； / 囗 号 準 / uint16—t ftags; / 发 送 节 点 标 识 区 分 主 从 角 色 ， 是 否 下 线 等 丷 unsigned char state; 发 送 节 点 所 处 的 集 群 状 态 丷 unsigned char mftagst31; / * 消 息 标 识 丷 union c1usterMsgData data / 粼 消 息 正 文 丷 ； } cIusterMsg ； nodeld 車 ／
>
> (1)如果槽位为65536，发送心跳信息的消息头达8k，发送的心跳包过于庞大。
>
> 在消息头中最占空间的是myslots[CLUSTER_SLOTS/8]。 当槽位为65536时，这块的大小是: 65536÷8÷1024=8kb
>
> 在消息头中最占空间的是myslots[CLUSTER_SLOTS/8]。 当槽位为16384时，这块的大小是: 16384÷8÷1024=2kb
>
> 因为每秒钟，redis节点需要发送一定数量的ping消息作为心跳包，如果槽位为65536，这个ping消息的消息头太大了，浪费带宽。
>
> (2)redis的集群主节点数量基本不可能超过1000个。
>
> 集群节点越多，心跳包的消息体内携带的数据越多。如果节点过1000个，也会导致网络拥堵。因此redis作者不建议redis cluster节点数量超过1000个。 那么，对于节点数在1000以内的redis cluster集群，16384个槽位够用了。没有必要拓展到65536个。
>
> <br>
>
> (3)槽位越小，节点少的情况下，压缩比高，容易传输
>
> Redis主节点的配置信息中它所负责的哈希槽是通过一张bitmap的形式来保存的，在传输过程中会对bitmap进行压缩，但是如果bitmap的填充率slots / N很高的话(N表示节点数)，bitmap的压缩率就很低。 如果节点数很少，而哈希槽数量很多的话，bitmap的压缩率就很低。

#### 计算结论
> ![示意图](../images/50ae335c1bd08dcb.png)<br>图片文字（OCR）：Redis 集 群 中 内 置 了 16384 个 哈 希 槽 ， red i s 会 根 据 节 点 数 量 大 致 均 等 的 将 哈 希 槽 映 射 到 不 同 的 节 点 。 当 需 要 在 集 群 中 放 置 一 个 Red i s key-val ue 时 ， redis 先 对 key 使 用 crc16 算 法 算 出 一 个 结 果 然 后 用 结 果 对 16384 求 余 数 [ CRC16(key) ％ 16384 ] ， 这 样 每 个 key 都 会 对 应 一 个 编 号 在 16383 之 间 的 哈 希 槽 ， 也 就 是 映 射 到 某 个 节 点 上 。 如 下 代 码 ， key 之 A 、 3 在 Node2 ， key 之 C 落 在 Node3 上 000000000000000000000000000000 O 一 5450 0 redis 存 储 5451 个 貊 h 赫 ． 0-15333 鞯 上 面 的 数 泪 莰 成 3 酚 5 51 一 《 0922 0 redis 存 储 5452 个 貊 h 赫 ． 000000 000000 《 《 0923 一 15 彐 83 0 redis 存 储 5451 个 貊 h 赫 ． @Te st / / 讠 m or 亡 讠 0 ． [ettuce. C re · 、 .S[otHash; System.out.pr 、 1nt1n(S10tHash.getSLot( key: " 众 " ） ), System.out.pr 、 1nt1n(S10tHash.getSLot( key: " 8 " ） ） ； System.out.pr 、 1nt1n(S10tHash.getSLot( key: "C")); System.out.pr 、 1nt1n(S10tHash.getSLot( key: " he110 ' / / 5373 / / 5

### Redis集群不保证强一致性，这意味着在特定的条件下，Redis集群<br>可能会丢掉一些被系统收到的写入请求命令
> <br>
>
> ![示意图](../images/d46a23f33e723323.png)<br>图片文字（OCR）：Write safety Red iS Cluster L 」 ses asynchronous replication between nodes, and last failover Wins implicit merge fL 」 nction. ThiS mea ns that the last elected master dataset eventL 」 引《y replaces all the other replicas. There is always a window Of time when it iS possible tO 旧 ： ： 二 ： dL 」 ring partitions. However these windows a re very different i n the case Of a client that iS COn nected tO the majority Of masters, and a client that iS con nected tO the minority 0 《 masters.

## 集群环境案例步骤

### 3主3从redis集群配置

#### 找3台真实虚拟机，各自新建

- mkdir -p /myredis/cluster

#### 新建6个独立的redis实例服务

- 本次案例设计说明(ip会有变化)

  - https://processon.com/diagraming/5fe6d76ce401fd549c8fe708

- IP：192.168.111.175+端口6381/端口6382

  - vim  /myredis/cluster/redisCluster6381.conf
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6381****logfile "/myredis/cluster/cluster6381.log"****pidfile /myredis/cluster6381.pid****dir /myredis/cluster****dbfilename dump6381.rdb****appendonly yes****appendfilename "appendonly6381.aof"****requirepass 111111****masterauth 111111********cluster-enabled yes****cluster-config-file nodes-6381.conf****cluster-node-timeout 5000** |
    > | --- |

  - vim  /myredis/cluster/redisCluster6382.conf
    > <br>
    >
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6382****logfile "/myredis/cluster/cluster6382.log"****pidfile /myredis/cluster6382.pid****dir /myredis/cluster****dbfilename dump6382.rdb****appendonly yes****appendfilename "appendonly6382.aof"****requirepass 111111****masterauth 111111********cluster-enabled yes****cluster-config-file nodes-6382.conf****cluster-node-timeout 5000** |
    > | --- |

- IP：192.168.111.172+端口6383/端口6384

  - vim  /myredis/cluster/redisCluster6383.conf
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6383****logfile "/myredis/cluster/cluster6383.log"****pidfile /myredis/cluster6383.pid****dir /myredis/cluster****dbfilename dump6383.rdb****appendonly yes****appendfilename "appendonly6383.aof"****requirepass 111111****masterauth 111111****<br>****cluster-enabled yes****cluster-config-file nodes-6383.conf****cluster-node-timeout 5000** |
    > | --- |
    >
    > ****

  - vim  /myredis/cluster/redisCluster6384.conf
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6384****logfile "/myredis/cluster/cluster6384.log"****pidfile /myredis/cluster6384.pid****dir /myredis/cluster****dbfilename dump6384.rdb****appendonly yes****appendfilename "appendonly6384.aof"****requirepass 111111****masterauth 111111********cluster-enabled yes****cluster-config-file nodes-6384.conf****cluster-node-timeout 5000** |
    > | --- |

- IP：192.168.111.174+端口6385/端口6386

  - vim  /myredis/cluster/redisCluster6385.conf
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6385****logfile "/myredis/cluster/cluster6385.log"****pidfile /myredis/cluster6385.pid****dir /myredis/cluster****dbfilename dump6385.rdb****appendonly yes****appendfilename "appendonly6385.aof"****requirepass 111111****masterauth 111111********cluster-enabled yes****cluster-config-file nodes-6385.conf****cluster-node-timeout 5000** |
    > | --- |

  - vim  /myredis/cluster/redisCluster6386.conf
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6386****logfile "/myredis/cluster/cluster6386.log"****pidfile /myredis/cluster6386.pid****dir /myredis/cluster****dbfilename dump6386.rdb****appendonly yes****appendfilename "appendonly6386.aof"****requirepass 111111****masterauth 111111********cluster-enabled yes****cluster-config-file nodes-6386.conf****cluster-node-timeout 5000** |
    > | --- |

- 启动6台redis主机实例

  - redis-server /myredis/cluster/redisCluster6381.conf

  - 。。。。。。

  - redis-server /myredis/cluster/redisCluster6386.conf

#### 通过redis-cli命令为6台机器构建集群关系

- 构建主从关系命令
  > //注意，注意，注意自己的真实IP地址     //注意，注意，注意自己的真实IP地址
  >
  > | **redis-cli -a 111111****--cluster create********--cluster-replicas 1****192.168.111.175:6381 192.168.111.175:6382 192.168.111.172:6383 192.168.111.172:6384 192.168.111.174:6385 192.168.111.174:6386** |
  > | --- |
  >
  > --cluster-replicas 1 表示为每个master创建一个slave节点 ![示意图](../images/868e7987896dda0e.png)<br>图片文字（OCR）：[ rootazyy C uster] # re 1 S- C 1 一 a 111111 一 一 C uster create 72 ： 6383 192 ． 168 ． 111 ． 172 ： 6384 192 ． 168 ． 111 ． 174 ： 6385 192 ． 168 ． 111 ． 174 ： 6386 一 C uster- rep lcas 1 192 ． 168 ． 111 ． 175 ： 6381 192 ． 168 ． 111 ． 175 ： 6382 192 ． 168 ． 111 ． 1 command line interface may not be safe. Warning: Using a password with Master[ 0 ] 一 > Slots 0 一 5460 Master[ 1 ] 一 > Slots 5461 _ 10922 Master 2 一 > SIots 10923 _ 16383 一 u' option on the on on 6 nodes. Adding replica 192 ． 168 ． 111 ． 172 ： 6384 tO 192 ． 168 ． 111 ． 175 ： 6381 Adding replica 192 ． 168 ． 111 ． 174 ： 6386 tO 192 ． 168 ． 111 ． 172 ： 6383 ding replica 192 ． 168 ． 111 ． 175 ： 6382 tO 192 ． 168 ． 111 ． 174 ： 6385 卜 上 S: 卜 上 S 卜 上 S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 1 slots: [ 0 一 5460 ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 replicates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 5461 一 10922 ] 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384 replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6 5 slots: [ 10923 一 16383 ] 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 replicates C32ea8f9342C1d13f18dC248204098842962f6C5 Can I set the above configuration? （ type ' yes' tO accept) ： yes
  >
  > ![示意图](../images/a229d782d3925545.png)<br>图片文字（OCR）：> > > performing CIuster Check （ using node 1g2 ． 168 ． 111 ． 175 ： 6381 ） 凹 ： S: 凹 ： 凹 ： S: S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381 slots: [ 0 一 5460 ] （ 5461 slots) master 1 additional replica( S) ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 slots: （ 0 slots) slave replicates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6385 slots: [ 10923 一 16383 ] （ 5461 slots) master 1 additional replica( S) C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 5461 一 10922 ] （ 5462 slots) master 1 additional replica( S) 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384 slots: （ 0 slots) slave replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 slots: （ 0 slots) slave [ OK] AII nodes agree about slots configuration. > > > Check for open slots. > > > Check slots coverage. ！ ÜK] AI 16384 slots covered.

- 一切OK的话，3主3从搞定
  > <br>
  >
  > ![示意图](../images/66fedcf8f4a5a25f.png)<br>图片文字（OCR）：> > > performing CIuster Check （ using node 1g2 ． 168 ． 111 ． 175 ： 6381 ） 凹 ： S: 凹 ： 凹 ： S: S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381 slots: [ 0 一 5460 ] （ 5461 slots) master 1 additional replica( S) ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 slots: （ 0 slots) slave replicates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6385 slots: [ 10923 一 16383 ] （ 5461 slots) master 1 additional replica( S) C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 5461 一 10922 ] （ 5462 slots) master 1 additional replica( S) 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384 slots: （ 0 slots) slave replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 slots: （ 0 slots) slave [ OK] AII nodes agree about slots configuration. > > > Check for open slots. > > > Check slots coverage. ！ ÜK] AI 16384 slots covered.

#### 链接进入6381作为切入点，查看并检验集群状态

- 链接进入6381作为切入点，查看节点状态
  > 最下面还有笔记
  >
  > ![示意图](../images/e51690366399c395.png)<br>图片文字（OCR）：[ rootazyy cluster] # redis- cli 一 a 111111 一 p 6381 一 u op 10n on the command line interface may not be safe. Wa rnlng: passwor WI 127 ． 0 ． 0 ． ： 6381 infO replication # Re role: master sIaveO: i = 192 ． 168 ． 111 ． 172 0 rt = 6384 state=online offset=532 la = 1 master failover state: no- failover master_ replid: C07469100C38d3446fd5b36faebCea87CdC382C2 master_replid2: master_ repl_offset: 532 second_ repl_offset: _ 1 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 1 repl_backlog_histlen: 532 127 ． 0 ． 0 ． 1 ： 6381 > 127 ． 0 ． 0 ． 1 ： 6381 > 127 ． 0 ． 0 ． 1 ： 6381 > 127 ． 0 ． 0 ． 七 6381 > set MOVED 12706 （ error) OK " V2" set get 0 k1 VI 192 ． 168 ． 111 ． 174 ： 6385 k2 V2 k2
  >
  > ![示意图](../images/e535c96045387db3.png)<br>图片文字（OCR）：127 0 0. 1 ： 6381 > cluster nodes 841d887a c94d f90de3ca0694da9ca8e8d b9a28f2 70106195 2 connected f b72b1036f992145Cf332ea3a8aeb4fa6a588889 4783e547973e8a0179080a45682f50e878985884 70104000 3 connected 6278214da93683debC f7e93ea08a5b445C800214 617e598ea bc c C21e9e03224e1C C17d090a2b942f 70106000 1 connected 6753e3bb260fd b7 b949a0388e1a30152a ce37eb5 0 127 ． O. O. 1 ． 6381 > 192 192 192 ． 168 ． 111 ． 147 ： 6386@16386 192 ． 168 ． 111 ． 147 ： 6384@16384 192 ． 168 ． 111 ． 147 ： 6385@16385 192 ． 168 ． 111 ． 147 ： 6381@16381 168 168 111 ． 147 ' 6383@16383 111 ． 147 ' 6382@16382 278214da93683debCf7e93ea08a5b445C800214 0 16089 0 1608970107203 3 connected 10923 一 16383 fb72b1036f992145C f332ea3a8aeb4fa6a588889 0 16089 0 1608970106000 2 connected 5461 一 10922 st bb260fdb7b949a0388e1a30152a ce37eb5 0 16089 yself ， 0 1608970105000 1 connected 住 5460 maste

- info replication
  > ![示意图](../images/dbe05c3721604613.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > infO replication role: master connec e S aves: sIaveO: i = 192 ． 168 ． 111 ． 172 ， po rt ： 6384 ， state=online, offset=140, Iag=1 master a1 over state: no- ailover master_ replid: ff64b1e135fee8f088b26239C7414d38b2d21a75 master_replid2: master_ repl_offset: 140 second_ repl_offset: _ 1 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 1 repl_backlog_histlen: 140 127 ． 0 ． 0 ． 1 ： 6381 >

- cluster info
  > ![示意图](../images/204df8ac68b2cff9.png)<br>图片文字（OCR）：C uster cluster cluster cluster cluster cluster cluster 127 ． 0 ． 0 ． 七 6381 > cluster infO state: 0 slots assigned: 16384 cluster slots 0 k: 16384 cluster slots_pfail: 0 cluster slots fail: 0 known nodes: 6 slze: 3 cluster_current_epoch: 6 cluster_my_epoch: 1 cluster stats messages_pmg_sent: 206 cluster stats messages_pong_sent: 223 stats messages_sent: cluster stats messages_pmg_received: 218 cluster stats messages_pong_received: 206 stats messages_meet 429 received: 5 stats messages_ received: 429 total cluster links buffer limit exceeded: 0 127 ． 0 ． 0 ． 1 ： 6381 >

- cluster nodes
  > ![示意图](../images/2afd53a242c73fcc.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > cluster nodes ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d onnected e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C32ea8f9342C1d13f18dC248204098842962f6C5 22e70460bC148ea877209C91618059635d6a0127 onnected 175 ： 6382@16382 亠 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657611325000 5 C 192 ． 168 ． 111 ． 175 ： 6381@1638 myself, master _ 0 1657611323000 1 connected 0 一 5460 192 ． 168 ． 111 ． 192 ． 168 ． 111 ． 174 ： 6385@1638 master 0 1657611326000 5 connected 10923 一 16383 0 1657611326000 3 connected 5461 一 10922 192 ． 168 ． 111 ． 172 ： 6383@1638 172 ： 6384@16384 e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 0 1657611325055 1 C 192 ． 168 ． 111 ． 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386@16386 亠 C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657611326269 3 C onnected 127 ． 0 ． 0 ． 1 ： 6381 >

### 3主3从redis集群读写

#### 对6381新增两个key，看看效果如何
> <br>
>
> ![示意图](../images/39fbdd2115c33b97.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > set MOVED 12706 e r ro r 127 ． 0 ． 0 ． 七 6381 > 七 6381 > get 127 ． 0 ． 0 ． MOVED 12706 （ error) 127 ． 0 ． 0 ． 七 6381 > set 七 6381 > get 127 ． 0 ． 0 ． " V2" 127 ． 0 ． 0 ． 1 ： 6381 > k1 VI 192 ． 168 ． 111 ． 174 ： 6385 k1 192 ． 168 ． 111 ． 174 ： 6385 k2 V2 2

#### 为什么报错
> 一定注意槽位的范围区间，需要路由到位，路由到位，路由到位，路由到位
>
> ![示意图](../images/a0de5397adc38514.png)<br>图片文字（OCR）：Master[ 0 ] 一 > Slots aster[ 1 ] 一 > Slots Master 2 一 > Slots Adding replica 192 ． Adding replica 192 ． ding replica 192 ． on on 6 nodes. 0 _ 5460 5461 _ 10922 10923 _ 16383 168 ． 111 ． 172 ： 6384 tO 192 ． 168 ． 111 ． 175 ： 6381 168 ． 111 ． 174 ： 6386 tO 192 ． 168 ． 111 ． 172 ： 6383 168 ． 111 ． 175 ： 6382 tO 192 ． 168 ． 111 ． 174 ： 6385 卜 上 S: 卜 上 S 卜 上 S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 1 slots: [ 0 一 5460 ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 replicates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 5461 一 10922 ] 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384 replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6 5 slots: [ 10923 一 16383 ] 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 replicates C32ea8f9342C1d13f18dC248204098842962f6C5 Can I set the above configuration? （ type ' yes' tO accept) ： yes

#### 如何解决

- 防止路由失效加参数-c并新增两个key
  > 加入参数-c，优化路由
  >
  > ![示意图](../images/f63f6af30f0ebb38.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > set MOVED 12706 （ error) 七 6381 > get 127 ． 0 ． 0 ． MOVED 12706 （ error) 127 ． 0 ． 0 ． 七 6381 > 127 ． 0 ． 0 ． 1 ： 6381 > set OK 1 ： 6381 > get 127 ． 0 ． 0 ． " V2" 1 ： 6381 > qult 127 ． 0 ． 0 ． k1 VI 192 ． 168 ． 111 ． 174 ： 6385 k1 192 ． 168 ． 111 ． 174 ： 6385 k2 V2 k2 [ rootazyy cluster] # redis- cli 一 a 111111 一 p 6381 一 C e command interface may not be safe. Warn1ng: US1ng a passwor WI 一 u OP 10n on 127 ． 0 ． 0 ． 七 6381 > 127 ． 0 ． 0 ． 七 6381 > set k1 VI > Redi rected to slot [ 12706 ] located at 192 ． 168 ． 111 ． 174 ： 6385 > ge 0 192 ． 168 ． 111 ． 174 ： 6385 >

#### 查看集群信息
> ![示意图](../images/2afd53a242c73fcc.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > cluster nodes ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d onnected e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C32ea8f9342C1d13f18dC248204098842962f6C5 22e70460bC148ea877209C91618059635d6a0127 onnected 175 ： 6382@16382 亠 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657611325000 5 C 192 ． 168 ． 111 ． 175 ： 6381@1638 myself, master _ 0 1657611323000 1 connected 0 一 5460 192 ． 168 ． 111 ． 192 ． 168 ． 111 ． 174 ： 6385@1638 master 0 1657611326000 5 connected 10923 一 16383 0 1657611326000 3 connected 5461 一 10922 192 ． 168 ． 111 ． 172 ： 6383@1638 172 ： 6384@16384 e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 0 1657611325055 1 C 192 ． 168 ． 111 ． 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386@16386 亠 C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657611326269 3 C onnected 127 ． 0 ． 0 ． 1 ： 6381 >

#### 查看某个key该属于对应的槽位值<br>CLUSTER KEYSLOT 键名称
> <br>
>
> ![示意图](../images/e14390dba37aa82c.png)<br>图片文字（OCR）：192 ． 168 ． 111 ． 174 ： 6385 > cluster nodes e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381@16381 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： onnected ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382@16382 onnected C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383@16383 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386@16386 master S ave e 0 1657614513003 1 connected 0 一 5460 CC e7 0 1657614512000 1 C slave C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657614512000 5 C master _ 0 1657614512599 3 connected 5461 一 10922 slave C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657614512094 3 C onnected 192 ． 168 ． 111 ． 174 ： 6385 > > Redi rected to slot 192 ． 168 ． 111 ． 175 ： 6381 > lnte e r 12706 92 ． 168 ． 111 ． 175 ： 6381 > lnte e r) 449 192 ． 168 ． 111 ． 175 ： 6381 > get k2 [ 449 ] located at 192 ． 168 ． 111 ． 175 ： 6381 cluster C uS e r keyslot k1 2 eys 0 看 某 个 y 的 槽 位 佰

### 主从容错切换迁移案例

#### 容错切换迁移

- 主6381和从机切换，先停止主机6381

  - 6381主机停了，对应的真实从机上位

  - 6381作为1号主机分配的从机以实际情况为准，具体是几号机器就是几号

- 再次查看集群信息,本次6381主6384从
  > ![示意图](../images/0fdc6fc14d76063c.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6383 > cluster nodes ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d onnected e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 22e70460bC148ea877209C91618059635d6a0127 onnected 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 onnected C32ea8f9342C1d13f18dC248204098842962f6C5 0 127 ． 0 ． 0 ． 七 6383 > 192 ． 168 ． 111 ． 192 ． 168 ． 111 ． 192 ． 168 ． 111 ． 175 ： 6382@16382 192 ． 168 ． 111 ． 175 ： 6381@16381 192 ． 168 ． 111 ． 174 ： 6385@16385 192 ． 168 ． 111 ． 174 ： 6386@16386 72 ： 6383@16383 slave C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657615733324 5 C master 0 1657615733626 1 connected 0 一 5460 master 0 1657615733000 5 connected 10923 一 16383 S ave e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 0 1657615733828 1 C slave C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657615734331 3 C myself master _ 0 1657615734000 3 connected 5461 一 10922
  >
  > 6381master假如宕机了，6384是否会上位成为了新的master?

- 停止主机6381,再次查看集群信息
  > ![示意图](../images/1f09e92615dc67c1.png)<br>图片文字（OCR）：92 ． 168 ． 111 ． 175 ： 6381 > SHUTDOWN ot connected> uit [ r00 azyy C u S e r] # re IS- C 1 一 a 111111 一 C 一 p 6382 Warning: Using a password with 一 u' option on the command line interface may not be safe. 127 ． 0 ． 0 ． 七 6382 > keys * 1 ） " k1" 127 ． 0 ． 0 ． 1 ： 6382 > get k1 > Redi rected tO slOt [ 12706 ] located at 192 ． 168 ． 111 ． 174 ： 6385 > cluster nodes e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 22e70460bC148ea877209C91618059635d6a0127 ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d onnected C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C32ea8f9342C1d13f18dC248204098842962f6C5 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 onnected 192 ． 168 ． 111 ． 174 ： 6385 > 192 ． 168 ． 111 192 ． 168 ． 111 ． 192 ． 168 ． 111 192 ． 168 ． 111 192 ． 168 ． 111 ． 174 ： 6385 192 ． 168 ． 111 ． 175 ： 6381@16381 192 ． 168 ． 111 ． 174 ： 6386@16386 172 ： 6384@16384 174 ： 6385@16385 172 ： 6383@16383 fail 1657617145075 1657617142548 1 disconnected master, 0 657617171546 7 connected 0 一 5460 ma S e r 74f4b733725ae6Ca45bC903fb5b10C2583 0 1657617170000 5 C myself, master 0 1657617171000 5 connected 10923 一 16383 0 16 7617170124 3 connected 5461 一 10922 master S ave c32ea8 9342C1d13f18dC248204098842962f6C5 0 1657617171139 3 C6381宕机了，6384上位成为了新的master。
  >
  > 备注：本次脑图笔记6381为主下面挂从6384。每次案例下面挂的从机以实际情况为准，具体是几号机器就是几号

  - 6384成功上位并正常使用
    > <br>
    >
    > ![示意图](../images/03099b662e1bb4fa.png)<br>图片文字（OCR）：192 ． 168 ． 111 ． 172 ： 6384 > infO replication # Replication master connected slaves: 0 master failover state: no- failover master_rep 1 ： 488 eeae 7784 92 ee08 588fe509b78bf2d master_ replid2: ff64b1e135fee8f088b26239C7414d38b2d21a75 master_ repl_offset: 8378 second_ repl_offset: 8327 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 15 repl_backlog_histlen: 8364 192 ． 168 ． 111 ． 172 ： 6384 > > Redirected to slot " 63810ve r" 192 ． 168 ． 111 ． 174 ： 6385 > > Redi rected to slot " V2" 192 ． 168 ． 111 ． 172 ： 6384 > 1 ） " k2" 192 ． 168 ． 111 ． 172 ： 6384 > get k1 [ 12706 ] located at 192 ． 168 ． 111 ． 174 ： 6385 get k2 [ 449 ] located at 192 ． 168 ． 111 ． 172 ： 6384 keys * 0

- 随后，6381原来的主机回来了，是否会上位？

  - 恢复前
    > ![示意图](../images/46e7556d4f985e30.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6382 > cluster nodes ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 000 5 connected C51aae74f4b733725ae6Ca45bC903fb5b10C2583 e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 22e70460bC148ea877209C91618059635d6a0127 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 onnected C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 175 ： 6382@16382 192 ． 168 ． 111 ． 174 ： 6385@16385 192 ． 168 ． 111 ． 175 ： 6381@16381 192 ． 168 ． 111 ． 172 ： 6384@16384 192 ． 168 ． 111 ． 174 ： 6386@16386 192 ． 168 ． 111 ． 172 ： 6383@16383 myself, slave C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657617755 0 1657617756546 5 connected 10923 一 16383 master fail 1657617144552 1657617142000 1 disconnected master, 0 1657617756747 7 connected 0 一 5460 ma S e r slave C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657617756243 3 C master _ 0 1657617756000 3 connected 5461 一 10922 127 ． 0 ． 0 ． 七 6382 > u1t [ rootazyy 、 ] # S 一 e rOOt rOOt 6309 1 7836 6515 re re 1 S 0 15 ： 20 ？ 0 17 ： 22 ptS/1 00 ： 00 ： 31 redis server 0 ． 0 ． 0 ． 0 ： _ CO 0 r=au 0 re 6382 [ cluster] IS

  - 恢复后
    > ![示意图](../images/f384891aa5434c51.png)<br>图片文字（OCR）：[ rootazyy 、 ] # PS _ efl g rep redis rOOt rOOt 6309 1 0 15 ： 20 ？ 7836 6515 0 17 ： 22 t S 1 00 ： 00 ： 31 redis server 0 ． 0 ． 0 ． 0 ： 6382 [ cluster] _ color=auto redis 00 ： 00 ： 00 re redis- server /m redis/cluster/redisCluster6381. conf [ rootazyy [ rootazyy 、 ] # PS 一 e grep re IS rOOt rOOt rOOt 6309 7844 1 0 15 ： 20 ？ 1 1 17 ： 23 ？ 00 ： 00 ： 31 redis server 0 ． 0 ． 0 ． 0 ： 6382 [ cluster] 00 ： 00 ： 00 redis server 0 ． 0 ． 0 ． 0 ： 6381 [ cluster] 7857 6515 0 17 ： 23 ptS/1 grep _ CO or=au 0 re IS [ rootazyy 、 ] # redis- cli 一 a 111111 一 p 6381 一 C Warning: Using a password with 127 ． 0 ． 0 ． 七 6381 > cluster nodes ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d onnected 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 onnected e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 000 7 connected C32ea8f9342C1d13f18dC248204098842962f6C5 22e70460bC148ea877209C91618059635d6a0127 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 127 ． 0 ． 0 ． 1 ： 6381 > 一 u' option on the command line interface may not be safe. 192 ． 168 ． 111 ． 175 ： 6382@16382 192 ． 168 ． 111 ． 174 ： 6386@16386 192 ． 168 ． 111 ． 175 ： 6381@16381 192 ． 168 ． 111 ． 172 ： 6383@16383 192 ． 168 ． 111 ． 172 ： 6384@16384 192 ． 168 ． 111 ． 174 ： 6385@16385 slave C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657617805616 5 C slave C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657617807534 3 C myself, slave 22e70460bC148ea877209C91618059635d6a0127 0 1657617804 master master master 0 1657617807131 3 connected 5461 一 10922 0 1657617806119 7 connected 0 一 5460 0 1657617806000 5 connected 10923 一 16383
    >
    > ![示意图](../images/bec0da5a546b51c0.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > infO replication # Replication slave master host: 192 ． 168 ． 111 ． 172 master_port: 6384 master link_status: up master last iO seconds_ago: 7 master_sync_ln_p rog ress: 0 slave read_repl_offset: 9890 slave_ repl_offset: 9890 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: 488deeaed7784bf92fee08fbb588fe509b78bf2d master_replid2: master_ repl_offset: 9890 second_ repl_offset: _ 1 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 8393 repl_backlog_histlen: 1498 0 127 ． 0 ． 0 ． 七 6381 >

    - 6381不会上位并以从节点形式回归

#### 集群不保证数据一致性100%OK，一定会有数据丢失情况，

- Redis集群不保证强一致性，这意味着在特定的条件下，Redis集群<br>可能会丢掉一些被系统收到的写入请求命令
  > <br>
  >
  > ![示意图](../images/d46a23f33e723323.png)<br>图片文字（OCR）：Write safety Red iS Cluster L 」 ses asynchronous replication between nodes, and last failover Wins implicit merge fL 」 nction. ThiS mea ns that the last elected master dataset eventL 」 引《y replaces all the other replicas. There is always a window Of time when it iS possible tO 旧 ： ： 二 ： dL 」 ring partitions. However these windows a re very different i n the case Of a client that iS COn nected tO the majority Of masters, and a client that iS con nected tO the minority 0 《 masters.

#### 手动故障转移 or 节点从属调整该如何处理

- 上面一换后6381、6384主从对调了，和原始设计图不一样了，该如何

- 重新登陆6381机器

- 常用命令

  - CLUSTER FAILOVER
    > ![示意图](../images/7011e2fa36d67ac9.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > cluster nodes ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d onnected 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 onnected e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 000 7 connected C32ea8f9342C1d13f18dC248204098842962f6C5 22e70460bC148ea877209C91618059635d6a01 192 ． 168 ． 111 ． 175 ： 6382@16382 192 ． 168 ． 111 ． 174 ： 6386@16386 192 ． 168 ． 111 ． 175 ： 6381@16381 2 ． 168 ． 111 ． 172 ： 6383@16383 192 ． 168 ． 111 ． 172 ： 6384@16384 192 ． 168 ． 111 ． 174 ： 6385@16385 192 ． 168 ． 111 ． 175 ： 6382@16382 。 168 ． 111 ． 174 ： 6386@16386 slave C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 1657619 〔 slave C32ea8f9342C1d13f18dC248204098842962f6C5 0 1657619 〔 myself, slave 22e70460bC148ea877209C91618059635d6a0127 0 ] master master master 0 1657619680858 3 connected 5461 一 10922 0 1657619680000 7 connected 0 一 5460 0 1657619680555 5 connected 10923 一 16383 C51aae74f4b7337 127 ． 0 ． 0 ． 七 6381 > C LUSTER FAI LOVER OK 127 ． 0 ． 0 ． 七 6381 > cluster nodes ad40b2ad4370bee 4 Oa 0 4a 6 a41 onnected OC 3 f8d 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 onnected slave C51aae74f4b733725ae6Ca45bC903fb5b10C2583 0 16576197 slave C32ea8f9342C1d13f18dC248204098842962f6C5 0 16576197 e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 一 0 1657619711000 8 connected 0 一 5460 C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383@16383 master _ 0 1657619710000 3 connected 5461 一 10922 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384@16384 slave e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 0 16576197 onnected C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6385@16385 master _ 0 1657619710000 5 connected 10923 一 16383 0 127 ． 0 ． 0 ． 七 6381 >

### 主从扩容案例

#### 新建6387、6388两个服务实例配置文件+新建后启动

- IP：192.168.111.174+端口6387/端口6388

  - vim  /myredis/cluster/redisCluster6387.conf
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6387****logfile "/myredis/cluster/cluster6387.log"****pidfile /myredis/cluster6387.pid****dir /myredis/cluster****dbfilename dump6387.rdb****appendonly yes****appendfilename "appendonly6387.aof"****requirepass 111111****masterauth 111111****<br>****cluster-enabled yes****cluster-config-file nodes-6387.conf****cluster-node-timeout 5000** |
    > | --- |
    >
    > ****

  - vim  /myredis/cluster/redisCluster6388.conf
    > **<br>**
    >
    > | **bind 0.0.0.0****daemonize yes****protected-mode no****port 6388****logfile "/myredis/cluster/cluster6388.log"****pidfile /myredis/cluster6388.pid****dir /myredis/cluster****dbfilename dump6388.rdb****appendonly yes****appendfilename "appendonly6388.aof"****requirepass 111111****masterauth 111111********cluster-enabled yes****cluster-config-file nodes-6388.conf****cluster-node-timeout 5000********** |
    > | --- |
    >
    > ****

#### 启动87/88两个新的节点实例，此时他们自己都是master
> <br>
>
> ![示意图](../images/1976a5fd8507216b.png)<br>图片文字（OCR）：[ rootazyy cluster] # redis- server /myredis/cluster/redisCluster6387. conf [ rootazyy cluster] # redis- server /myredis/cluster/redisCluster6388. conf rOOt rOOt rOOt rOOt rOOt 00 ： 00 ： [ rootazyy cluster] # [ rootazyy cluster] # PS _ efl g rep redis 3452 3464 3897 3909 1 1 1 1 3921 2926 0 0 0 1 0 22 ： 22 ： 22 ： 22 ： 22 ： 15 0 15 0 39 0 39 0 39 pts/O 00 ： 00 ： 04 00 ： 00 ： 04 00 ： 00 ： 00 00 ： 00 ： 00 redis redis redis redis _ server _ server _ server _ server [ cluster] 0 ． 0 ． 0 ． 0 ： 6385 [ cluster] 0 ． 0 ． 0 ． 0 ： 6386 [ cluster] 0 ． 0 ． 0 ． 0 ： 6387 6388 [ cluster] 0 ． 0 ． 0 ． 0 ： 00 g rep _ CO or=au 0 re IS

- redis-server /myredis/cluster/redisCluster6387.conf

- redis-server /myredis/cluster/redisCluster6388.conf

#### 将新增的6387节点(空槽号)作为master节点加入原集群
> | 将新增的6387作为master节点加入原有集群redis-cli -a 密码 --cluster add-node 自己实际IP地址:6387 自己实际IP地址:63816387 就是将要作为master新增节点6381 就是原来集群节点里面的领路人，相当于6387拜拜6381的码头从而找到组织加入集群redis-cli -a 111111  --cluster add-node 192.168.111.174:6387 192.168.111.175:6381 |
> | --- |
>
> ![示意图](../images/bcf86773eb0f952a.png)<br>图片文字（OCR）：[ rootazyy cluster] # redis- cli 一 a 111111 _ cluster add- node 192 ． 168 ． 111 ． 174 ： 6387 192 ． 168 ． 111 ． 175 ： 6381 Warn1ng: US1ng a passwor WI 一 u' OP 10n on e comman 1ne 1n e r ace may no e Sa e. > > > Adding node 1g2 ． 168 ． 111 ． 174 ： 6387 tO cluster 1g2 ． 168 ． 111 ． 175 ： 6381 > > > performing CIuster Check （ using node 1g2 ． 168 ． 111 ． 175 ： 6381 ） 凹 ： 凹 ： S: S: 凹 ： S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381 slots: [ 0 一 5460 ] （ 5461 slots) master 1 additional replica( S) C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 5461 一 10922 ] （ 5462 slots) master 1 additional replica( S) 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 slots: （ 0 slots) slave replicates C32ea8f9342C1d13f18dC248204098842962f6C5 ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 slots: （ 0 slots) slave replicates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 C51aae74f4b733725ae6Ca45bC903fb5b10C2583 102 ． 168 ． 111 ． 174 ： 6385 slots: [ 10923 一 16383 ] （ 5461 slots) master 1 additional replica( S) 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384 slots: （ 0 slots) slave replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 [ OK] AII nodes agree about slots configuration.
>
> ![示意图](../images/6e43eff8e28a5a71.png)<br>图片文字（OCR）：AII nodes agree about slots configuration. [ OKI Check for open slots. Check slots coverage. AII 16384 slots covered. [ OK] Getting functions f rom cluster Send FUNCTION LIST to 1g2 ． 168 ． 111 ． 174 ： 6387 tO verify there is no functions in it Send FUNCTION RESTORE to 1g2 、 168 、 111 ． 174 ： 6387 > > Send 〔 LUSTER MEET tO node 1g2 ． 168 ． 111 ． 174 ： 6387 tO make 1t j 01n the cluster. r00 ZYY C u S e r

#### 检查集群情况第1次
> | redis-cli -a 密码 --cluster check 真实ip地址:6381 |
> | --- |
>
> <br>
>
> | redis-cli -a 111111 --cluster check 192.168.111.175:6381 |
> | --- |
>
> ![示意图](../images/30fdeb96f25bde33.png)<br>图片文字（OCR）：[OK] New node added correctly. [ root@zzyy cluster]# [ root@zzyy cluster]# Warn1ng: US1ng a passwor 诩 工 t I g 2 ． 15 日 ． I I I ． 175 ： 3 日 I 〔 e45e75f2 I g 2 ． 15 日 ． I I I ． 172 ： 3 日 3 〔 〔 32 eaE fS I g 2 ． 15 日 ． I I I ． 174 ： 3 日 7 〔 4 feb6 37 巳 keys per slOt on average. —cluster check I g 2 ． 15 ． I I I ． 17 5 ： 3 I 一 u OptlOn COmman keys 《 5 4 51 slots keys 《 5 4 2 slots ． 〕 一 〉 囗 keys slots 囗 卜 1 卜 1 S 卜 1 卜 1 S 〉 performing CIuster Check （ using node 192 ． 168 ． I I I ． 175 ： 6381 e4ae75f2faagaf 囗 ab 彐 f4bd247 囗 574b 彐 〔 〔 3d 囗 日 7e7 1 g 2 ． 15 ． I I I ． 17 5 ： 3 I slots. [ 囗 一 545 囗 ] 〔 5451 slots 〕 master 1 additional replica(s 〕 〔 32e3 fs342 〔 I d13fI d 〔 24 2 囗 4 囗 g 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 SIOtS. [ 5451 一 I 囗 s22 ] 〔 5452 slots 〕 master 1 additional replica( s 〕 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 ad40 b2 ad437 囗 beedb4 dO adO d4 ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 3ca45b 〔 囗 3fb5b1 囗 〔 25 3 〔 51 aae f b 7 4 4 733725a 5 〔 a45b 〔 g 囗 3fb5bI 囗 〔 25 日 3 1 2 ． 15 ． I I I ． 17 4 ： 3 5 SIOtS. [ I 囗 s23 一 153 3 ] 〔 5451 slots 〕 master 1 additional replica(s 〕 4 feb6a7eeOed2b3gffEa474cf41BSab2a554a40f I g 2 ． 15 ． I I I ． 17 4 ： 3 7 slots slOts 〕 master 22e7 囗 45 囗 b 〔 14 日 ea 日 772 囗 g 〔 SIBI 日 囗 5s535d5 ] 127 1 g 2 ． 15 ． I I I ． 17 2 ： 3 4 slots slOts 〕 slave 暫 晡 殳 有 被 分 派 到 槽 号 。 t

#### 重新分派槽号(reshard )
> | 重新分派槽号命令:redis-cli -a 密码 --cluster **reshard**IP地址:端口号redis-cli -a 密码 --cluster reshard 192.168.111.175:6381 |
> | --- |
>
> ![示意图](../images/6731ac816f98c97e.png)<br>图片文字（OCR）：root@zz cluster —cluster resha rd I 2 ． 15 ． I I I ． 17 5 ： 3 I Warn1ng: Using 3 password with 一 u optlon on the command line interface may not be safe 〉 〉 〉 performing CIuster Check （ using node 192 ． 168 ． III ． 175 ： 6381 ） 卜 1 卜 1 S 卜 1 卜 1 S e4ae75f2faagaf 囗 ab 彐 f4bd247 囗 574b 彐 〔 〔 3d 囗 日 7e7 1 g 2 ． 15 ． I I I ． 17 5 ： 3 I slots. [ 囗 一 545 囗 ] 〔 5451 slots 〕 master 1 additional replica(s 〕 〔 32e3 fs342 〔 I d13fI d 〔 24 2 囗 4 囗 g 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 SIOtS. [ 5451 一 I 囗 s22 ] 〔 5452 slots 〕 master 1 additional replica( s 〕 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 ad40 b2 ad437 囗 beedb4 dO adO d4 ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 3ca45b 〔 囗 3fb5b1 囗 〔 25 3 c51 aae f b 7 4 4 733725a 5 〔 a45b 〔 g 囗 3fb5bI 囗 〔 25 日 3 1 2 ． 15 ． I I I ． 17 4 ： 3 5 SIOtS. [ I 囗 s23 一 153 3 ] 〔 5451 slots 〕 master 1 additional replica(s 〕 4 feb6a7eeOed2b3gffEa474cf41BSab2a554a40f I g 2 ． 15 ． I I I ． 17 4 ： 3 7 slots slOts 〕 master 22e7 囗 45 囗 b 〔 14 日 ea 日 772 囗 g 〔 SIBI 日 囗 5s535d5 ] 127 1 g 2 ． 15 ． I I I ． 17 2 ： 3 4 slots slOts 〕 slave replicates ae75f2fa af 囗 f4bd247 囗 574 c 〔 3d 囗 日 7e7 [OK] AII nodes ag ree about slots configuration. Check for open slots. Check slots coverage [OK] AII 16384 slots covered. HO 屏 many slots dO you want tO move (from tO 153 日 4 〕 ？ 4 囗 g What is the receiving node ID9 4fe a7e ed2b3Sf 花 5474Cf41 日 gab2a554a4 囗 f Please enter all the s ou rc e node IDs
>
> ![示意图](../images/fa2bb20ee7a439db.png)<br>图片文字（OCR）：S S 卜 1 卜 1 S 囗 fb4b 彐 3 75 2e2eE ldbl 5 2d 5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 ad40 b2 ad437 囗 beedb4 dO adO d4 ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 3ca45b 〔 囗 3fb5b1 囗 〔 25 3 c51 aae f b 7 4 4 733725a 5 〔 a45b 〔 g 囗 3fb5bI 囗 〔 25 日 3 SIOtS. [ I 囗 s23 一 153 3 ] 〔 5451 slots 〕 master 1 additional re I 主 〔 3 s 4 e 37 eeO e 2 g 4 7 4 〔 41 g 3 35 5 4 34 囗 22e7 囗 45 囗 b 〔 14 日 ea 日 772 囗 g 〔 SIBI 日 囗 5s535d5 ] 127 slots slOts 〕 slave I g 2 ． 15 日 ． I I I ． 17 4 ： 3 日 5 I 2 ． ． I I I ． 17 4 ： 3 7 I g 日 ． I I I ． 17 2 ： 3 日 4 replicates ae75f2fa af 囗 f4bd247 囗 574 c 〔 3d 囗 日 7 [OK] AII nodes ag ree about slots configuration. Check for open slots. Check slots coverage What iS the receiving node ID9 e 37 eeO e 2 g 4 7 4 〔 41 g 3 3554 34 囗 Please enter all the s ou rc e n 0 e Type all tO u S e all the nodes as sou rce nodes for the hash slots Type done 0 u entered all the source nodes IDs Source node #1 all Ready tO move slots 4 囗 g SOLI 卜 1 ． e4ae75f2faasaf 囗 ab 彐 f4bd247 囗 574b 彐 C 〔 3d 囗 日 7e7 1 2 ． ． I I I ． 17 5 ： 3 I slots. [ 囗 一 545 囗 ] 〔 5451 slots 〕 master 1 additional replica(s 〕

#### 检查集群情况第2次
> | redis-cli --cluster check 真实ip地址:6381 |
> | --- |
>
> | redis-cli -a 111111 --cluster check 192.168.111.175:6381 |
> | --- |
>
> <br>
>
> ![示意图](../images/2b9c031c29eb06b0.png)<br>图片文字（OCR）：[ root@zzyy cluster]# paSSWOr 诩 工 I g 2 ． 15 日 ． I I I ． 175 ： 3 日 I 〔 e45e75f2 I g 2 ． 15 日 ． I I I ． 172 ： 3 日 3 〔 〔 32 ea 日 fS I g 2 ． 15 日 ． I I I ． 174 ： 3 日 5 〔 〔 5133e74 ． I g 2 ． 15 日 ． I I I ． 174 ： 3 日 7 〔 4 feb6 a7 e [OK] 3 keys in 4 masters. keys per slOt on average. -cluster check I g 2 ． 15 日 ． I I I ． 17 5 ： 3 日 I 一 u OP ln keys slots keys slots keys slots keys slots 〉 〉 〉 performing CIuster Check （ using node 192 ． 168 ． III ． 175 ： 6381 ） 卜 1 卜 1 S 卜 1 卜 1 S e45e75f2f33s5f 囗 ab 彐 f4bd247 囗 574b 彐 〔 〔 3d 囗 日 7e7 1 g 2 ． 15 ． I I I ． 17 5 ： 3 I SIOtS. [ 1355 一 545 囗 ] 〔 4 囗 ga slOts 〕 master 3 工 工 0n3 I 〔 3 S 〔 32e3 日 s342 〔 I d13fI 日 d 〔 24 日 2 囗 4 囗 g 日 日 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 S OtS 日 2 7 一 I 囗 g 2 2 〔 4 囗 ga S Ots 〕 master 3 工 工 0n3 lCa S 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32e3 s342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 ad40 b2 ad437 囗 beedb4 dO adO d4 ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725aa5Ca45b 〔 囗 3fb5b1 囗 〔 25 3 g 2 ． 15 日 ． I I I ． 17 4 ： 3 日 5 1 additional replica(s 〕 4 feb6 37 ] ed2b3Sff 5474 〔 f41 sab2355434 囗 f I g 2 ． 15 ． I I I ． 17 4 ： 3 7 22e7 囗 45 囗 b 〔 14 日 ea 日 772 囗 g 〔 SIBI 日 囗 5s535d5a 囗 127 1 g 2 ． 15 ． I I I ． 17 2 ： 3 4 slots slOts 〕 slave replicates ae75f2fa af 囗 f4bd247 囗 574 c 〔 3d 囗 日 7e7 [OK] AII nodes aq ree about slots confiquration.

- 槽号分派说明
  > | 为什么6387是3个新的区间，以前的还是连续？重新分配成本太高，所以前3家各自匀出来一部分，从6381/6383/6385三个旧节点分别匀出1364个坑位给新节点6387 |
  > | --- |
  >
  > ![示意图](../images/05cdffd82e5e0a26.png)<br>图片文字（OCR）：> > > performing CIuster Check （ using node 1g2 ． 168 ． 111 ． 175 ： 6381 ） 凹 ： 凹 ： S: S: 凹 ： 凹 ： S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381 slots: [ 1365 一 5460 ] （ 4096 slots) master 1 addl lona rep 1Ca S c32ea 5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 6827 一 10922 ] （ 4096 slots) master 1 addl lona rep 1Ca( S 〕 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 slots: （ 0 slots) slave replicates C32ea8f9342C1d13f18dC248204098842962f6C5 ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 slots: （ 0 slots) slave replicates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 c51aa 192 ． 168 ． 111 ． 174 ： 6385 slots: [ 12288 一 16383 ] （ 4096 slots) master 1 addl lona rep 1Ca S slots: 0 一 1364 ， 5461 一 6826 ， 10923 一 12287 4096 slots master 22e70460 C148ea877209C91618059635 6a0127 192 ． 168 ． 111 ． 172 ： 6384 slots: （ 0 slots) slave replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 [ OK] AII nodes aaree about slots configuration. > > > Check for open slots.

#### 为主节点6387分配从节点6388
> | 命令：redis-cli -a 密码 --cluster add-node ip:新slave端口 ip:新master端口 --cluster-slave --cluster-master-id 新主机节点ID redis-cli -a 111111 --cluster add-node 192.168.111.174:6388 192.168.111.174:6387 --cluster-slave --cluster-master-id 4feb6a7ee0ed2b39ff86474cf4189ab2a554a40f-------这个是6387的编号，按照自己实际情况 |
> | --- |
>
> ![示意图](../images/c6a478a94fa8d7a8.png)<br>图片文字（OCR）：[ root@zzyy cluster] b23554 囗 f Warning: Using a password with Adding node 192 ． ． I I I ． 174 ： 6388 —cluster add—node I g 2 ． 15 ． I I I ． 17 4 ： 3 一 u option on the command line interface tO 192 ． 168 ． I I I ． 174 ： 6387 may I 2 ． ． I I I ． 17 4 ： 3 7 be safe -cluster-master-id 4feb6a7eeOed2b3gffEa474cf41BS not 卜 1 卜 1 卜 1 S performin CIuster Check u s 1n node 192 ． 168 ． I I I ． 174 ： 6387 4feh537 ] ed2b3Sff 5474 〔 f41 s3b2355434 囗 f I g 2 ． 15 ． I I I ． 17 4 ： 3 7 SIOtS. [ 囗 一 1354 ] ， [ 5451 一 25 ] ， [ I 囗 s23 一 122 7 ] 〔 4 囗 ga slOts 〕 master slots slOts 〕 slave replicates ae75f2fa af 囗 f4bd247 囗 574 c 〔 3d 囗 日 7e7 c51 aae f b 7 4 4 733725a 5 〔 a45b 〔 g 囗 3fb5bI 囗 〔 25 日 3 1 2 ． 15 ． I I I ． 17 4 ： 3 5 SIOtS. [ 122 一 153 3 ] 〔 4 囗 ga slots 〕 master 1 additional replica(s 〕 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 g 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 SIOtS. [ 27 一 I 囗 s22 ] 〔 4 囗 ga slots 〕 master 1 additional replica(s 〕 e45e75 2faasa 囗 ab 彐 f4bd247 囗 574b 彐 C 〔 3d 囗 日 7e7 1 g 2 ． 15 ． I I I ． 17 5 ： 3 I SIOtS. [ 1355 一 545 囗 ] 〔 4 囗 ga slots 〕 master 1 additional replica(s 〕 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32ea s342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 ad40 b2 ad437 囗 beedb4 dO adO d4 ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 3ca45b 〔 囗 3fb5b1 囗 〔 25 3 [OK] AII nodes ag ree about slots configuration. Check for open slots. Check slots coverage [OK] AII 16384 slots 。 〕 vered.
>
> ![示意图](../images/7c7a205bb86d29c9.png)<br>图片文字（OCR）：tO make it jOin the cluster. Send CLUSTER MEET to node 192 ． ． I I I ． 174 ： 6388 Waiting for the cluster tO j 01n configure node aS repUca Of 192 ． 168 ． I I I ． 174 ： 6387 ． [OK] N 110de a(l(led corre 〔 tly.

#### 检查集群情况第3次
> | redis-cli --cluster check 真实ip地址:6381 |
> | --- |
>
> | redis-cli -a 111111 --cluster check 192.168.111.175:6381 |
> | --- |
>
> ![示意图](../images/eb88d7cbc2d6f586.png)<br>图片文字（OCR）：[ root@zzyy cluster Warn1ng: US1ng a pas I g 2 ． 15 日 ． I I I ． 17 5 ： 3 日 I I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 3 I g 2 ． 15 日 ． I I I ． 17 4 ： 3 日 5 I 2 ． ． I I I ． 17 4 ： 3 7 -cluster check 1 g 乙 15 111. 17 5 ： 3 1 一 3 111111 〔 e45e75f2 〔 〔 32 eaE 〔 〔 51 e74 ． 〔 4 feb6 醇 e keys S OtS keys slots keys slots keys slots 1 may not be safe S 3 VeS 。 [OK] 3 keys in 4 masters. keys per slOt on average. 〉 〉 〉 performing CIuster Check （ using node 192 ． 168 ． III ． 175 ： 6381 ） 卜 1 卜 1 S S 卜 1 卜 1 e4ae75f2faagaf 囗 ab 彐 f4bd247 囗 574b 彐 〔 〔 3d 囗 日 7e7 1 g 2 ． 15 ． I I I ． 17 5 ： 3 I SIOtS. [ 1355 一 545 囗 ] 〔 4 囗 ga slOts 〕 master 1 additional replica(s 〕 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 g 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 SIOtS. [ 27 一 I 囗 s22 ] 〔 4 囗 ga slOts 〕 master 1 additional replica( s 〕 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32ea fs342 〔 I d13 I d 〔 24 2 囗 4 囗 42s52 〔 5 21 e7 1 be54ff173e477ab4f4faaf7c13da I g 2 ． 15 日 ． I I I ． 17 4 ： 3 日 日 slots slOts 〕 slave replicates 4fe a7e ed2b3Sf 花 5474Cf41 日 gab2a554 囗 f ad40b2ad4370beedb4dOadOd4ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 〔 a45b 〔 囗 3fb5b1 囗 〔 25 3 c51 aae f b 7 4 4 733725a 5 〔 a45b 〔 g 囗 3fb5bI 囗 〔 25 日 3 1 2 ． ． I I I ． 17 4 ： 3 5 SIOtS. [ 122 一 153 3 ] 〔 4 囗 ga slOts 〕 master 1 additional replica(s 〕 4 eeOed2b3gffEa474cf41BSab2a554a40f I g 2 ． 15 ． I I I ． 17 4 ： 3 7

### 主从缩容案例

#### 目的：6387和6388下线
> ![示意图](../images/895580206dc273a4.png)<br>图片文字（OCR）：rOOt rOOt rOOt 0 ． 0 ． 0 ． 0 ： 6387 rOOt 0 ． 0 ． 0 ． 0 ： rOOt rOOt 00 ： 00 ： [ rootazyy [ rootazyy 、 ] # PS _ efl grep redis 3483 3500 3512 3527 3594 3693 1 1 1 1 3372 3609 0 09 ： 0 10 ： 0 10 ： 0 10 ： 0 10 ： 0 10 ： 59 0 00 0 00 0 00 0 02 pts/O 05 pts/l 00 ： 00 ： 01 00 ： 00 ： 01 00 ： 00 ： 01 00 ： 00 ： 01 redis redis redIS redis 00 g rep _ server _ server _ server _ server 0 ． 0 ． 0 ． 0 ： 6385 0 ． 0 ． 0 ． 0 ： 6386 [ cluster] cluster [ cluster] 6388 [ cluster] _ COIor=aUtO redis

#### 检查集群情况第一次，先获得从节点6388的节点ID
> | redis-cli -a 密码 --cluster check 192.168.111.174:6388 |
> | --- |
>
> ![示意图](../images/62e31690634317e2.png)<br>图片文字（OCR）：Using a password with Wa rnlng: 192 ． 168 ． 111 ． 174 ： 6385 （ c51aae74. 。 111 ． 175 ： 6381 （ e46e75f2 ． 192 ． 168 。 111 ． 172 ： 6383 （ c32ea8f9. 192 ． 168 。 111 ． 174 ： 6387 （ 4feb6a7e. 192 ． 168 [ OK] 3 keys in 4 masters. 0 ． 00 keys per slOt on average. 一 u' option on the 1 keys 1 4096 slots 1 keys ] 4096 slots 0 keys 1 4096 slots 1 keys 1 4096 slots command ] 1 slaves. ] 1 slaves. 1 1 slaves. 1 1 slaves. > > > performing CIuster Check （ using node 1g2 ． 168 ． 111 ． 174 ： 6385 ） 凹 ： S: 凹 ： C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6385 slots: [ 12288 一 16383 ] （ 4096 slots) master 1 additional re lica s 18e7 8 4 81 e54 173e4776 4 4 aa 7C13 a 192 ． 168 ． 111 ． 174 ： 6388 S 0 S: （ 0 S 0 S) S ave replicates 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381 slots: [ 1365 一 5460 ] （ 4096 slots) master 1 additional replica( S)

#### 从集群中将4号从节点6388删除
> <br>
>
> | 命令：redis-cli -a 密码 --cluster del-node ip:从机端口 从机6388节点ID **redis-cli -a 111111 --cluster****del-node****192.168.111.174:6388 218e7b8b4f81be54ff173e4776b4f4faaf7c13da** |
> | --- |
>
> ![示意图](../images/67548ae6a25f2bcc.png)<br>图片文字（OCR）：[ rootazyy Wa r > > > Rem0VIn > > > en lng > > > Sending 、 ] # redis- cli 一 a 111111 一 cluster del- node 192 ． 168 ． 111 ． 174 ： 6388 218e7b8b4f81be54ff173e4776b4f4faaf7C13da node 218e7b8b4f81be54ff173e4776b4f4faaf7 （ 13da f rom cluster 1g2 、 168 、 111 ． 174 ： 6388 messages 0 （ uS er. 〔 LUSTER RESET SOFT to the deleted node.
>
> | redis-cli -a 111111 --cluster check 192.168.111.174:6385 |
> | --- |
>
> 检查一下发现，6388被删除了，只剩下7台机器了。
>
> ![示意图](../images/898b05240e4469e6.png)<br>图片文字（OCR）：[ root@zzyy redis— 〔 主 一 3 111111 Warnlng: 3 paSSWOr 诩 工 I g 2 ． 15 日 ． I I I ． 174 ： 3 日 5 〔 〔 51 I g 2 ． 15 日 ． I I I ． 175 ： 3 日 I 〔 e45e75f2 I g 2 ． 15 日 ． I I I ． 172 ： 3 日 3 〔 〔 32 ea 日 fS I g 2 ． 15 日 ． I I I ． 174 ： 3 日 7 〔 4 feb6 a7 e [OK] 3 keys in 4 masters. keys per slOt on average. -cluster check I g 2 ． 15 日 ． I I I ． 17 4 ： 3 日 5 lne 一 u OP 工 COmman keys slots keys slots keys slots keys slots 卜 1 卜 1 卜 1 S S 卜 1 〉 performing CIuster Check （ using node 192 ． 168 ． III ． 174 ： 6385 ） 〔 51 aae f b 7 4 4 733725a 5 〔 a45b 〔 g 囗 3fb5bI 囗 〔 25 日 3 1 2 ． 15 ． I I I ． 17 4 ： 3 5 SIOtS. [ 122 一 153 3 ] 〔 4 囗 ga slOts 〕 master 1 additional replica(s 〕 e4ae75f2faasaf 囗 ab 彐 f4bd247 囗 574b 彐 C 〔 3d 囗 日 7e7 1 g 2 ． 15 ． I I I ． 17 5 ： 3 I SIOtS. [ 1355 一 545 囗 ] 〔 4 囗 ga slOts 〕 master 1 additional replica(s 〕 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 g 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 SIOtS. [ 27 一 I 囗 s22 ] 〔 4 囗 ga slOts 〕 master 1 additional replica( s 〕 ad40b2ad4370beedb4dOadOd4ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 3ca45b 〔 囗 3fb5b1 囗 〔 25 3 22e7 囗 45 囗 b 〔 14 日 ea 日 772 囗 g 〔 SIBI 日 囗 5s535d5a 囗 127 1 g 2 ． 15 ． I I I ． 17 2 ： 3 4 slots slOts 〕 slave replicates ae75f2fa af 囗 f4bd247 囗 574 c 〔 3d 囗 日 7e7 4feb6a7eeOed2b3gffEa474cf41BSab2a554a40f I g 2 ． 15 ． I I I ． 17 4 ： 3 7 SIOtS. [ 囗 一 1354 ] ， [ 5451 一 25 ] ， [ I 囗 s23 一 122 7 ] 〔 4 囗 ga slots 〕 master 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32ea fs342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 fOK1 AII nodes aa ree about slots confiauration.

#### 将6387的槽号清空，重新分配，本例将清出来的槽号都给6381
> | **redis-cli -a 111111 --cluster reshard 192.168.111.175:6381** |
> | --- |
>
> ![示意图](../images/75ccd74552948a65.png)<br>图片文字（OCR）：[ rootazyy 、 ] # redis- cli 一 a 111111 一 cluster reshard 192 ． 168 ． 111 ． 175 ： 6381 1ne lnterface Warn1ng: US1ng a passwor W1t 一 u' optlon on t e comman > > > performin CIuster Check usin node 1g2 ． 168 ． 111 ． 175 ： 6381 ） 卜 上 凹 ： 凹 ： S: S: 凹 ： S: e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 192 ． 168 ． 111 ． 175 ： 6381 S 0 S: [ 1365 一 5460 ] （ 4096 S 0 S) mas e r 1 additional replica( S) C51aae74f4b733725ae6Ca45bC903fb5b10C2583 192 ． 168 ． 111 ． 174 ： 6385 slots: [ 12288 一 16383 ] （ 4096 slots) master 1 additional replica( S) C32ea8f9342C1d13f18dC248204098842962f6C5 192 ． 168 ． 111 ． 172 ： 6383 slots: [ 6827 一 10922 ] （ 4096 slots) master 1 additional replica( S) 098fb4b9983f768982e2e8f1db1e1b85C68C2df5 192 ． 168 ． 111 ． 174 ： 6386 slots: （ 0 slots) slave replicates C32ea8f9342C1d13f18dC248204098842962f6C5 ad40b2ad4370beedb4dOadOd4ad6fa41beb08f8d 192 ． 168 ． 111 ． 175 ： 6382 slots: （ 0 slots) slave re licates C51aae74f4b733725ae6Ca45bC903fb5b10C2583 feb6a7ee0ed2b39ff86474Cf418gab2a554a40f 192 ． 168 ． 111 ． 174 ： 6387 S 0 S: [ 0 一 1364 ] ， [ 5461 一 6826 ] ， [ 10923 一 12287 ] （ 4096 slots) master 22e70460bC148ea877209C91618059635d6a0127 192 ． 168 ． 111 ． 172 ： 6384 slots: （ 0 slots) slave replicates e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 [ OK] AII nodes agree about slots configuration.
>
> ![示意图](../images/d87e23d5ee6d7b17.png)<br>图片文字（OCR）：[ OK] AII nodes aaree about slots configuration. > > > Check for open slots. > > > Check slots coverage. [ OK] AII 16384 slots covered. HOW many slots dO you want tO move from 1 tO 16384 ？ 4096 What is the receiving node ID? e46e75 2 aa96 06 9 4 2470674 8CC3 087e7 Please enter all the source no e IDs. Type ' all' tO use all the nodes as source nodes for the hash slots. Type ' done' once ou entered all the source nodes IDS. Source node # 七 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f Source node # 2 ： one Ready tO move 4096 slots. Source nodes: 凹 ： 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f slots: [ 0 一 1364 ] ， [ 5461 一 6826 ] ， [ 10923 一 12287 ] Destination node: 凹 ： e46e75f2faa96f06b9f4bd2470674b8CC3d087e7 slots: [ 1365 一 5460 ] （ 4096 slots) master I replica( S) Resharding plan: 192 ． 168 ． 111 ． 174 ： 6 （ 4096 slots) 192 ． 168 ． 111 ． 175 ： 6381 6381 节 点 master 6387 节 点 id ， ， 由 他 接 受 空 出 来 的 槽 位 告 知 删 除 6387 from 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f Moving slOt 1 from 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f Moving slOt 2 from 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f
>
> ![示意图](../images/f21d86273c6503ba.png)

#### 检查集群情况第二次
> | redis-cli -a 111111 --cluster check 192.168.111.175:6381 4096个槽位都指给6381，它变成了8192个槽位，相当于全部都给6381了，不然要输入3次，一锅端 |
> | --- |
>
> ![示意图](../images/72355db399901db5.png)<br>图片文字（OCR）：[ rootazyy 、 ] # redis- cli 一 a 111111 Warning: Using a password with 192 ． 168 ． 111 ． 175 ： 6381 （ e46e75f2 ． 192 ． 168 ． 111 ． 174 ： 6385 （ c51aae74. 192 ． 168 ． 111 ． 172 ： 6383 （ c32ea8f9. [ OK] 3 keys in 3 m a S t e r S ． _ cluster check 192 ． 168 ． 111 ． 175 ： 6381 nterface 一 u' OP > 2 keys ] 8192 slots 《 2 slaves. > 1 keys 1 4096 slots ] 1 slaves. > 0 keys ] 4096 slots ] 1 slaves.

#### 将6387删除
> | 命令：redis-cli -a 密码 --cluster del-node ip:端口 6387节点ID redis-cli -a 111111 --cluster del-node 192.168.111.174:6387 4feb6a7ee0ed2b39ff86474cf4189ab2a554a40f |
> | --- |
>
> ![示意图](../images/d055c1ae25b7ee6c.png)<br>图片文字（OCR）：[ rootazyy Wa r > > > Rem0VIn > > > en lng > > > Sending 「 root@zzv 、 ] # redis- cli 一 a 111111 一 cluster del- node 192 ． 168 ． 111 ． 174 ： 6387 4feb6a7ee0ed2b39ff86474Cf4189ab2a554a40f node 4feb6a7eeOed2b39ff86474 （ f418gab2a554a40f f rom cluster 1g2 ． 168 ． 111 ． 174 ： 6387 messages 0 （ uS er. 〔 LUSTER RESET SOFT to the deleted node.

#### 检查集群情况第三次,6387/6388被彻底祛除
> | redis-cli -a 111111 --cluster check 192.168.111.175:6381 |
> | --- |
>
> ![示意图](../images/cce54c00bbb577e8.png)<br>图片文字（OCR）：[ root@zzyy 、 ] # redis— 〔 主 一 3 111111 Warnlng: 3 paSSWOr 诩 工 I g 2 ． 15 日 ． I I I ． 175 ： 3 日 I 〔 e45e75f2 I g 2 ． 15 日 ． I I I ． 174 ： 3 日 5 〔 51 〔 32 fS I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 3 eyS S 0 —cluster check I g 2 ． 15 ． I I I ． 17 5 ： 3 I ln 一 u OP 工 COmman keys 《 I g 2 slots 1 keys slots keys slots 〉 〉 〉 performing CIuster Check （ using node 192 ． 168 ． III ． 175 ： 6381 ） e45 e7 I ． 17 5 ： 3 日 I 卜 1 卜 1 S S SIOtS [ 囗 一 25 ] [ I 囗 s23 一 122 7 ] I g 2 slots master 1 addltlona rep 工 〔 訓 引 〔 51 33e74f4b7337253H5 〔 345b 〔 g 囗 3fb5bI 囗 〔 25 3 1 g 2 ． 15 ． I I I ． 17 4 ： 3 5 SIOtS [ 122 一 153 3 ] 〔 4 囗 ga slOts 〕 master 1 add 〔 32e3 日 fs342 〔 I d13fI 日 d 〔 24 日 2 囗 4 囗 g 日 日 42s52f5 〔 5 1 g 2 ． 15 ． I I I ． 17 2 ： 3 3 SIOtS [ 日 27 一 I 囗 s22 ] 〔 4 囗 ga slOts 〕 master 1 add 5 2df5 1 g 2 ． 15 ． I I I ． 17 4 ： 3 slots slOts 〕 slave replicates 〔 32e3 fs342 〔 I d13fI d 〔 24 2 囗 4 囗 42s52f5 〔 5 ad40b2ad4370beedb4dOadOd4ada fa41 bebOBfEd 1 g 乙 15 土 111. 17 5 ： 3 2 slots slOts 〕 slave replicates 〔 51 aae74f4b733725a 3ca45b 〔 囗 3fb5b1 囗 〔 25 3 22e7 囗 45 囗 b 〔 14 日 ea 日 772 囗 g 〔 SIBI 日 囗 5s535d5a 囗 127 1 g 2 ． 15 ． I I I ． 17 2 ： 3 4 slots slOts 〕 slave replicates ae75f2fa af 囗 f4bd247 囗 574 c 〔 3d 囗 日 7e7 [OK] AII nodes ag ree about slots configuration. Check for open slots. Check slots coverage [OK] AII 16384 slots 。 〕 vered.
>
> ![示意图](../images/274d250041fec419.png)<br>图片文字（OCR）：[ root@zzyy PS 一 ef g rep redis 囗 g ： 5 g I 囗 ： 囗 囗 I 囗 ： 囗 囗 I 囗 ： 囗 囗 I 囗 ： 囗 2 rOOt rOOt rOOt rOOt rOOt rOOt rOOt 3 4 日 3 3 5 囗 囗 3 512 3 5 2 7 3 5 g 4 4 日 g 5 5 囗 7 4 囗 囗 ： 囗 囗 ： 27 囗 囗 ： 囗 囗 ： 25 囗 囗 ： 囗 囗 ： 24 囗 囗 ： 囗 囗 ： 21 3 日 7 ： 3 日 7 cluster] [ cluster] [ cluster] cluster] 3 3 7 2 3 囗 g 4 g 14 I I I I ： 3 7 pts/O pts/l pts/2 3 日 5 3 日 5 g rep —COIor=aLltO [ root@zzyy Warning: Using a password keys 12 7 ． 囗 ． 囗 ． I ： 3 日 7 〉 set vl 12 7 ． 囗 ． 囗 ． I ： 3 日 7 〉 with (error 〕 CLUSTERDOWN Hash slot not served (error 〕 CLUSTERDOWN Hash slot not served 127 ． 囗 ． 囗 ． I ： 3 日 7 〉 qult [ root@zzyy Warning: Using a password with set vl 12 7 ． 囗 ． 囗 ． I ： 3 日 日 〉 (error 〕 CLUSTERDOWN Hash slot not served 127 ． 囗 ． 囗 ． I ： 3 〉 0 option on the command line interface may not be safe option on the command line interface may not be safe

## 集群常用操作命令和CRC16算法分析

### 不在同一个slot槽位下的多键操作支持不好，通识占位符登场
> ![示意图](../images/a19265f40d17ed93.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > set k1 VI > Redi rected tO slOt [ 12706 ] located at 192 ． 168 ． 111 ． 174 ： 6385 OK 192 ． 168 ． 111 ． 174 ： 6385 > set k2 V2 > Redi rected tO slOt [ 449 ] located at 192 ． 168 ． 111 ． 175 ： 6381 OK 192 ． 168 ． 111 ． 175 ： 6381 > set k3 V3 OK 。 111 ． 175 ： 6381 > keys * 192 ． 168 2 ） " k2" 192 ． 168 ． 111 ． 175 ： 6381 > m et k1 k2 k3 CROSSSLOT Keys ln request on' t a S tO t e same S Ot （ error) 192 ． 168 ． 111 ． 175 ： 6381 > mset k1 11 k2 12 k3 13 CROSSS LOT Keys in request don' t hash tO the same slOt （ error)
>
> | 不在同一个slot槽位下的键值无法使用mset、mget等多键操作 |
> | --- |
> | 可以通过{}来定义同一个组的概念，使key中{}内相同内容的键值对放到一个slot槽位去，对照下图类似k1k2k3都映射为x，自然槽位一样 |
>
> ![示意图](../images/e3168884516e9c11.png)<br>图片文字（OCR）：192 ． 168 ． 111 ． 175 ： 6381 > mget k1 k2 k3 （ error) CROSSSLOT Keys in request don' t hash 192 ． 168 ． 111 ． 175 ： 6381 > mset k1 11 k2 12 k3 13 （ error) CROSSSLOT Keys in re uest don' t hash 192 ． 168 ． 111 ． 175 ： 6381 > mset 1 × 11 2 × 12 > Redi rected tO slOt [ 16287 ] ocate at 192 ． to the same slot to the same slot X 13 168 ． 111 ． 174 ： 6385 OK 192 ． 168 ． 111 ． 1 ） 2 ） " 12 " 3 ） " 13 " 174 ： 6385 > mget k1{ 刈 k2{ 刈 k3{ 刈 192 ． 168 ． 111 ． 174 ： 6385 >

### Redis集群有16384个哈希槽，每个key通过CRC16校验后对16384取模来决定放置哪个槽。<br>集群的每个节点负责一部分hash槽

#### CRC16源码浅谈
> **cluster.c源码分析一下看看**![示意图](../images/0573d344cc61f006.png)<br>图片文字（OCR）：丨 OK] AII nodes agree about slots configuration. > > > Check for open slots. > > > Check slots coverage. [ OK] AII 16384 slots covered.
>
> ![示意图](../images/42beb4b8221483e6.png)<br>图片文字（OCR）：908 909 910 911 912v 913 914 915 916 917 918v 919 920 921 922 923 924 925 926 927 928 929 930 931 932 933 934 935 936 937 Key space handling bJe have 1538d hash slots. The hash sIOt Of a given key is obtained a S the least significant 14 bits Of the COC15 of the key. However if the key contains the { ． ． } pattern, only the part between { and } is hashed. This may be useful in the future tO force certain keys tO be in the S a m e node (assuming n 0 resharding is in progress). 巧 讠 祀 d 讠 亡 keyHashS10t(char *key, 讠 亡 keylen ） { 亡 S for 、 (s / * No (s for 、 (e / * No / * start-end indexes of { and } * / s < keylen; S++) (key[s] br 、 eak ' { ' ？ Hash the whole key. This is the base c a s keylen ） return c ' 、 C16 （ key, keylen ） & øx3FFF found? Check if we have the corresponding ' } ' S+I e < keylen; e++) (key[e] br 、 eak ' } ' 0 0 nothing between { } ？ Hash the whole key ． * / keylen S+I) return crc16(key, keylen ） & øx3FFF / * If we a 0 e here there is bOth a { and a } 0 n its right. Hash * what is in the middle between { and } ． return crc16(keY+s+I,e-s-I) & øx3FFF

### 常用命令

#### 集群是否完整才能对外提供服务
> ![示意图](../images/1b4d91fd44b5c987.png)<br>图片文字（OCR）：# By default Redis Cluster nodes stop accepting queries if they detect there 1671 # is at least a hash slOt uncovered （ no available node is serving (t) ． 1672 # This way if the cluster is partially down （ fO r example a range Of hash slots 1673 # a re no longer covered) all the cluster becomes, eventually, unavailable. 1674 # lt automatically retu rns available as soon as all the slots a re covered again. 1675 1676 # # However sometimes you want the subset of the cluster which is working, 1677 # tO continue tO accept queries for the part of the key space that i s still 1678 # covered. ln order tO dO SO ， just set the Eluster- require- full- coverage 1679 # optlon tO no. 1680 1681 # # cluster- requi re- full- coverage ye S 1682 1683
>
> | 默认YES，现在集群架构是3主3从的redis cluster由3个master平分16384个slot，每个master的小集群负责1/3的slot，对应一部分数据。cluster-require-full-coverage： 默认值 yes , 即需要集群完整性，方可对外提供服务 通常情况，如果这3个小集群中，任何一个（1主1从）挂了，你这个集群对外可提供的数据只有2/3了， 整个集群是不完整的， redis 默认在这种情况下，是不会对外提供服务的。 |
> | --- |
> | 如果你的诉求是，集群不完整的话也需要对外提供服务，需要将该参数设置为no ，这样的话你挂了的那个小集群是不行了，但是其他的小集群仍然可以对外提供服务。 |

- cluster-require-full-coverage

#### CLUSTER COUNTKEYSINSLOT 槽位数字编号

- 1，该槽位被占用

- 0，该槽位没占用

#### CLUSTER KEYSLOT 键名称

- 该键应该存在哪个槽位上

