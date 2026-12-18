# Redis单线程 VS 多线程(入门篇)

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / Redis单线程 VS 多线程(入门篇)

> [返回总目录](../README.md) · [返回分支](README.md)


## 首课重要，后续深度讲解，避免晕菜，先预习混个耳熟

## 面试题

### redis到底是单线程还是多线程？

### IO多路复用听说过吗？

### redis为什么快？

## Redis为什么选择单线程？

### 是什么
> 这种问法其实并不严谨，为啥这么说呢?
>
> | Redis的版本很多3.x、4.x、6.x，版本不同架构也是不同的，不限定版本问是否单线程也不太严谨。1 版本3.x ，最早版本，也就是大家口口相传的redis是单线程，阳哥2016年讲解的redis就是3.X的版本。 2 版本4.x，严格意义来说也不是单线程，而是负责处理客户端请求的线程是单线程，但是开始加了点多线程的东西(异步删除)。---貌似 3 2020年5月版本的6.0.x后及2022年出的7.0版本后，告别了大家印象中的单线程，用一种全新的多线程来解决问题。---实锤 |
> | --- |
>
> 有几个里程碑式的重要版本
>
> ![示意图](../images/89edac642dac0f43.png)<br>图片文字（OCR）：2015 年 4 月 官 方 集 群 方 案 Redis 2 ． 6 Redis 3 ． 0 2018 年 10 月 核 心 代 码 重 构 Redis 5 ． 0 2012 年 10 月 支 ua 脚 本 Redis 4 ． 0 2017 年 7 月 Redis 6 ． 0 2020 年 5 月 多 线 程 ℃ 混 合 持 久 化 、 多 线 程 异 步 删 除 Redis 里 程 碑 版 本 迭 代 时 间 轴 和 重 大 改 进
>
> | 5.0版本是直接升级到6.0版本，对于这个激进的升级，Redis之父antirez表现得很有信心和兴奋，所以第一时间发文来阐述6.0的一些重大功能"Redis 6.0.0 GA is out!"当然，Redis7.0后版本更加厉害 |
> | --- |

### why

#### 厘清⼀个事实我们通常说，<br>Redis是单线程究竟何意？
> Redis是单线程
>
> 主要是指Redis的网络IO和键值对读写是由一个线程来完成的，Redis在处理客户端的请求时包括获取 (socket 读)、解析、执行、内容返回 (socket 写) 等都由一个顺序串行的主线程处理，这就是所谓的“单线程”。这也是Redis对外提供键值存储服务的主要流程。
>
> ![示意图](../images/6833630669600343.png)<br>图片文字（OCR）：Redis 采 用 Reactor 模 式 的 网 络 模 型 ， 对 于 一 个 客 户 端 请 求 ， 主 线 程 负 责 一 个 完 整 的 处 理 过 程 ． 一 同 一 同 一 印 - 耗 时 的 ℃ 作
>
> 但Redis的其他功能，比如持久化RDB、AOF、异步删除、集群数据同步等等，其实是由额外的线程执行的。
>
> Redis命令工作线程是单线程的，但是，整个Redis来说，是多线程的；

#### 请说说演进变化情况？

- Redis3.x单线程时代但性能依旧很快的主要原因

  - 基于内存操作：Redis 的所有数据都存在内存中，因此所有的运算都是内存级别的，所以他的性能比较高；

  - 数据结构简单：Redis 的数据结构是专门设计的，而这些简单的数据结构的查找和操作的时间大部分复杂度都是 O(1)，因此性能比较高；

  - 多路复用和非阻塞 I/O：Redis使用 I/O多路复用功能来监听多个 socket连接客户端，这样就可以使用一个线程连接来处理多个请求，减少线程切换带来的开销，同时也避免了 I/O 阻塞操作

  - 避免上下文切换：因为是单线程模型，因此就避免了不必要的上下文切换和多线程竞争，这就省去了多线程切换带来的时间和性能上的消耗，而且单线程不会导致死锁问题的发生

- 作者原话，官网证据

  - https://redis.io/docs/getting-started/faq/
    > ![示意图](../images/10c2be861075dc71.png)<br>图片文字（OCR）：Redis is single threaded. OW ca n 《 exploit multiple CPU / co res? lt's not very frequent that CPU becomes your bottleneck with Redis, 3 S usually Redis is either memory 0 r network bound. instance, using pipelining RediS running 0 n 3 n average Linux SYStem Can iver 1 million reClL 」 estS per second, so if YOL 」 r application mainly uses O(N) or 0 卩 og （ N 月 commands, it is hardly going t0 u se t00 much CPU. However, tO maximize CPU usage you 〔 an Sta rt multiple instances 耐 Redis in the sa m e bOX and treat them as different S e rve rs ． At some point 3 single bOX may not be enough anyway, SO ifyou want tO use multiple CPUS you 〔 an start thinking some way tO shard earl ier. YOL 」 can find m 0 re information about LlSlng multiple RediS instances i n the Partitioning page. However with RediS 4 ． 0 We Sta rted tO make Redis m 0 th readed. For n OW this iS limited tO deleting objects in the backgroL 」 nd, nd tO blocking commands i mplemented via Red is modL 」 尾& 下 or fL 」 ture releases, the plan is tO make RediS m 0 re and more threaded.![示意图](../images/20e5069d67f88211.png)<br>图片文字（OCR）：Red is 是 单 线 程 的 。 如 何 利 用 多 个 CPIJ / 内 核 ？ CPLJ 并 不 是 您 使 R 到 is 的 瓶 颈 ， 因 为 通 早 Redis 要 么 壹 内 存 限 制 ． 要 么 网 限 制 。 例 如 ． 使 在 平 均 Lin “ 系 统 上 运 行 的 流 水 线 Red 《 5 秒 可 以 发 一 白 万 个 情 求 ， 因 此 ， 如 果 您 的 应 程 序 主 要 便 用 0 (N) 或 0 (log (N) ） 命 令 ， 则 几 乎 不 会 更 用 过 多 的 〔 PIJ 。 但 是 。 为 了 最 大 地 利 用 CP 立 您 可 以 在 同 一 框 中 动 多 个 R 皂 dis 实 例 ， 并 将 它 们 视 为 不 同 的 务 器 。 在 个 时 候 。 单 个 盒 子 可 能 还 不 够 ， 因 此 ， 如 果 您 要 便 用 多 个 CPIJ ， 则 可 以 开 始 考 虑 早 地 过 行 分 片 的 某 种 方 法 。 您 可 以 0 分 区 “ 页 面 中 找 到 芍 关 便 用 多 个 Redis 实 例 的 更 多 信 思 ． 但 是 。 在 Redis 山 0 中 》 我 们 开 冶 Redis 貝 有 更 多 线 程 。 巨 前 ， 这 仅 眼 于 在 后 台 删 除 对 象 。 以 及 距 十 诵 Redis*F 唼 实 现 的 翕 对 于 将 来 的 版 丕 ， 计 划 是 便 Redis 越 来 越 线 程 化 。
    >
    > | 他的大体意思是说 Redis 是基于内存操作的，因此他的瓶颈可能是机器的内存或者网络带宽而并非 CPU，既然 CPU 不是瓶颈，那么自然就采用单线程的解决方案了，况且使用多线程比较麻烦。但是在 Redis 4.0 中开始支持多线程了，例如后台删除、备份等功能。 |
    > | --- |
    >
    > ![示意图](../images/676ed6b39bba45c4.png)<br>图片文字（OCR）：HOW can Redis use multiple CPUS or cores? lt's not very frequent that CPU becomes your bottleneck with Redis, as usually Redis is either memory or network bound. For instance, when using pipelining a Redis instance 」 nning on an average Linux system can deliver 1 million requests per second, SO if your application mainly uses O(N) or O(log(N)) commands, it is hardly going tO use t00 much CPU. However, tO maximize CPU usage you can start multiple instances Of Redis in the same bOX and treat them as different servers. At some point a single bOX may not be enOL 」 gh anyway, SO if you want tO use multiple CPUS YOL 」 can start thinking Of some way tO shard earlier. You can find more information about using multiple RediS instances in the Partitioning page S Of version 4 ℃ ， RediS has started implementing threaded actions. For now this is limited tO deleting bjects in the background and blocking commands implemented via Redis modules. For subsequent eleases, the plan is tO make Redis more and more threaded.

  - Redis 4.0之前一直采用单线程的主要原因有以下三个
    > 简单来说，Redis4.0之前一直采用单线程的主要原因有以下三个：
    >
    > 1 使用单线程模型是 Redis 的开发和维护更简单，因为单线程模型方便开发和调试；
    >
    > 2 即使使用单线程模型也并发的处理多客户端的请求，主要使用的是IO多路复用和非阻塞IO；
    >
    > 3 对于Redis系统来说，主要的性能瓶颈是内存或者网络带宽而并非 CPU。

## 既然单线程这么好，为什么逐渐又加入了多线程特性？

### 单线程也有单线程的苦恼

#### 举个栗子
> 正常情况下使用 del 指令可以很快的删除数据，而当被删除的 key 是一个非常大的对象时，例如时包含了成千上万个元素的 hash 集合时，那么 del 指令就会造成 Redis 主线程卡顿。
>
> 这就是redis3.x单线程时代最经典的故障，大key删除的头疼问题，
>
> 由于redis是单线程的，del  bigKey .....
>
> 等待很久这个线程才会释放，类似加了一个synchronized锁，你可以想象高并发下，程序堵成什么样子？

### 如何解决

#### 使用惰性删除可以有效的避免 Redis 卡顿的问题

#### 案例
> 比如当我（Redis）需要删除一个很大的数据时，因为是单线程原子命令操作，这就会导致 Redis 服务卡顿，
>
> 于是在 Redis 4.0 中就新增了多线程的模块，当然此版本中的多线程主要是为了解决删除数据效率比较低的问题的。
>
> | unlink key |
> | --- |
> | flushdb async |
> | flushall async |
> | 把删除工作交给了后台的小弟（子线程）异步来删除数据了。 |
>
> 因为Redis是单个主线程处理，redis之父antirez一直强调"Lazy Redis is better Redis".
>
> 而lazy free的本质就是把某些cost(主要时间复制度，占用主线程cpu时间片)较高删除操作，
>
> 从redis主线程剥离让bio子线程来处理，极大地减少主线阻塞时间。从而减少删除导致性能和稳定性问题。

#### 在Redis 4.0就引入了多个线程来实现数据的异步惰性删除等功能，<br>但是其处理读写请求的仍然只有一个线程，所以仍然算是狭义上的单线程。

## redis6/7的多线程特性和IO多路复用入门篇

### 对于Redis主要的性能瓶颈是内存或者网络带宽而并非 CPU。
> ![示意图](../images/adb2d8ce92a706dd.png)<br>图片文字（OCR）：Redist± 能 影 响 因 素 CPIJ 内 存 网 络
>
> ![示意图](../images/709c42161eb1e939.png)<br>图片文字（OCR）：HOW can Redis use multiple CPUS or cores? lt•s not very frequent that CPU becomes your bottleneck with Redis, as usually Redis is either memory or network bound. For instance, when using pipelining a Redis instance 」 nning on an average Linux system can deliver 1 million requests per second, SO if your application mainly uses O(N) or O(log(N)) commands, it is hardly going tO use t00 much CPU. However, tO maximize CPU usage you can start multiple instances Of Redis in the same bOX and treat them as different servers. At some point a single bOX may not be enOL 」 gh anyway, SO if you want tO use multiple CPUS YOL 」 can start thinking Of some way tO shard earlier. You can find more information about using multiple RediS instances in the Partitioning page S Of version 4 ℃ ， RediS has started implementing threaded actions. For now this is limited tO deleting bjects in the background and blocking commands implemented via Redis modules. For subsequent eleases, the plan is tO make Redis more and more threaded.

### 第一次听

#### 听不懂没关系，阳哥故意的，先混个耳熟，后续大招先给我预热

### 最后Redis的瓶颈可以初步定为：网络IO

#### redis6/7，真正多线程登场
> 在Redis6/7中，非常受关注的第一个新特性就是多线程。
>
> 这是因为，Redis一直被大家熟知的就是它的单线程架构，虽然有些命令操作可以用后台线程或子进程执行（比如数据删除、快照生成、AOF重写）。但是，从网络IO处理到实际的读写命令处理，都是由单个线程完成的。
>
> 随着网络硬件的性能提升，Redis的性能瓶颈有时会出现在网络IO的处理上，也就是说，单个主线程处理网络请求的速度跟不上底层网络硬件的速度,
>
> 为了应对这个问题:
>
> 采用多个IO线程来处理网络请求，提高网络请求处理的并行度，Redis6/7就是采用的这种方法。
>
> 但是，Redis的多IO线程只是用来处理网络请求的，对于读写操作命令Redis仍然使用单线程来处理。这是因为，Redis处理请求时，网络处理经常是瓶颈，通过多个IO线程并行处理网络操作，可以提升实例的整体处理性能。而继续使用单线程执行命令操作，就不用为了保证Lua脚本、事务的原子性，额外开发多线程互斥加锁机制了(不管加锁操作处理)，这样一来，Redis线程模型实现就简单了

#### 主线程和IO线程是怎么协作完成请求处理的-精讲版

- 四个阶段
  > ![示意图](../images/87f2abeabe706895.png)<br>图片文字（OCR）：主 线 程 接 收 建 立 连 接 请 求 ， üÅRSocket 将 Socket 放 入 全 局 等 待 队 列 以 轮 词 方 式 将 Socket 连 接 分 配 给 线 程 主 线 程 塞 ， 等 待 《 0 线 程 完 成 请 求 读 取 和 解 析 执 行 请 求 的 命 令 操 作 ℃ 线 程 ℃ 线 程 开 始 执 行 并 行 化 执 行 主 线 程 开 始 执 行 · 将 S 。 cket 和 线 程 绑 定 读 取 s ket 中 的 请 求 并 解 析 请 求 解 析 完 成![示意图](../images/c7201786e3d5bce7.png)<br>图片文字（OCR）：骱 段 一 ： 服 务 端 和 客 户 端 建 立 s 。 cke 琏 接 ， 荇 分 配 处 悝 线 程 苜 先 ， 主 程 负 接 收 立 连 求 。 当 有 客 F 岩 求 《 0 庭 立 S k 詭 接 过 主 程 会 0 爬 《 客 F 0 卉 茫 S ket 放 入 全 到 等 郜 0 」 中 ： 紧 接 看 主 0 引 《 轮 河 方 法 吧 S ket 旨 《 分 配 〔 0 骱 段 二 ： ℃ 线 程 读 取 荇 解 析 清 求 主 线 程 一 旦 茫 S ket 分 配 ℃ 线 0 就 会 进 入 过 状 态 等 弓 0 线 程 茏 的 客 求 《 0 因 力 有 多 个 ℃ 程 在 卉 行 《 所 以 ， 这 个 过 程 很 快 就 可 以 完 0 阶 段 三 ： 主 线 程 执 行 清 求 悍 作 等 到 ℃ 线 程 解 析 完 满 求 ， 主 线 程 还 是 会 以 单 线 程 的 方 式 行 汶 些 命 令 作 。 阶 世 ℃ 线 程 回 写 s 。 cke 痢 主 线 程 清 空 全 局 队 列 当 主 线 程 执 行 求 0 丰 冒 会 茫 # 要 返 回 《 果 巪 入 缓 冲 区 ， 然 主 线 程 会 迴 等 ℃ 线 程 ， 茫 泫 些 生 果 回 巪 0 Socket 中 ， 卉 0 回 绻 客 F 河 《 ℃ 线 程 读 取 《 西 求 一 样 ， ℃ 线 程 0 巪 S 。 e 的 ， 也 是 有 多 个 程 在 卉 发 行 所 以 写 S ke 的 湮 訁 也 很 快 。 等 到 ℃ 程 写 S 毹 ketæ, 主 程 会 空 全 到 队 列 ， 等 待 客 F 的 后 续 就![示意图](../images/620092f827aa2526.png)<br>图片文字（OCR）：主 程 请 求 的 命 令 操 作 执 行 完 成 将 结 果 数 据 写 入 缓 冲 区 主 线 程 阻 塞 ， 等 恃 ℃ 线 程 ℃ 线 程 开 始 执 行 完 成 倨 回 写 S 。 cket | 0 线 程 · 将 结 果 数 据 回 写 cekt cket 回 写 完 成 并 行 化 执 行 清 空 等 待 队 列 ， 等 待 后 续 请 求 主 线 程 开 始 执 行

### Unix网络编程中的五种IO模型

#### Blocking IO - 阻塞IO

#### NoneBlocking IO - 非阻塞IO

#### IO multiplexing - IO多路复用

- Linux世界一切皆文件

  - 文件描述符、简称FD，句柄

  - FileDescriptor
    > 文件描述符（File descriptor）是计算机科学中的一个术语，是一个用于表述指向文件的引用的抽象化概念。文件描述符在形式上是一个非负整数。实际上，它是一个索引值，指向内核为每一个进程所维护的该进程打开文件的记录表。当程序打开一个现有文件或者创建一个新文件时，内核向进程返回一个文件描述符。在程序设计中，文件描述符这一概念往往只适用于UNIX、Linux这样的操作系统。
    >
    > ![示意图](../images/a710f3f95bc5a4ef.png)<br>图片文字（OCR）：率 lnstances Of the fi[e descr 、 讠 亡 引 、 c 饭 IS s S e rve as an opaque hand[e 率 亡 0 the under 、 [ying machine-spectfic structure representing an 0 n fi[e, an 0 n socket, 率 u S {@L FiLeInputStream 率 舁 〕 >A [ 讠 ca 亡 讠 巧 s h 0 u [ d no 亡 @g_u_tt_g_c pavani Dtwanj1 @5_@n_C_g JDKI · 9 0 S 0 rC 0 Sink Of bytes. a fi[e descr 、 亡 引 、 is 亡 0 0 、 eate a {@《也n々 Fi [ eOutputStream} 亡 0 contain 讠 亡 ． create their own fi[e descr 、 亡 引 、 s ． public final class Fi1eDescr 、 iptor 、 int fd; private long handle; private private C10seab1e parent; L1st&lt;C10seab1e> otherparents; private boolean closed ； private

- 首次浅谈IO多路复用，<br>IO多路复用是什么

  - 一种同步的IO模型，实现一个线程监视多个文件句柄，<br>一旦某个文件句柄就绪就能够通知到对应应用程序进行<br>相应的读写操作，没有文件句柄就绪时就会阻塞应用程序，<br>从而释放CPU资源

  - 概念

    - I/O ：网络 I/O，尤其在操作系统层面指数据在内核态和用户态之间的读写操作

    - 多路：多个客户端连接（连接就是套接字描述符，即 socket 或者 channel）

    - 复用：复用一个或几个线程。

    - IO多路复用

      - 也就是说一个或一组线程处理多个TCP连接,<br>使用单进程就能够实现同时处理多个客户端的连接，<br>无需创建或者维护过多的进程/线程

    - 一句话:

      - 一个服务端进程可以同时处理多个套接字描述符。

      - 实现IO多路复用的模型有3种：可以分select->poll->epoll三个阶段来描述。

- 场景体验，说人话引出epoll

  - 场景解析
    > 模拟一个tcp服务器处理30个客户socket。
    >
    > 假设你是一个监考老师，让30个学生解答一道竞赛考题，然后负责验收学生答卷，你有下面几个选择：
    >
    > 第一种选择(轮询)：按顺序逐个验收，先验收A，然后是B，之后是C、D。。。这中间如果有一个学生卡住，全班都会被耽误,你用循环挨个处理socket，根本不具有并发能力。
    >
    > 第二种选择(来一个new一个，1对1服务)：你创建30个分身线程，每个分身线程检查一个学生的答案是否正确。 这种类似于为每一个用户创建一个进程或者线程处理连接。
    >
    > 第三种选择(响应式处理，1对多服务)，你站在讲台上等，谁解答完谁举手。这时C、D举手，表示他们解答问题完毕，你下去依次检查C、D的答案，然后继续回到讲台上等。此时E、A又举手，然后去处理E和A。。。这种就是IO复用模型。Linux下的select、poll和epoll就是干这个的。

  - IO多路复用模型，简单明了版理解
    > 将用户socket对应的文件描述符(FileDescriptor)注册进epoll，然后epoll帮你监听哪些socket上有消息到达，这样就避免了大量的无用操作。此时的socket应该采用非阻塞模式。这样，整个过程只在调用select、poll、epoll这些调用的时候才会阻塞，收发客户消息是不会阻塞的，整个进程或者线程就被充分利用起来，这就是事件驱动，所谓的reactor反应模式。
    >
    > ![示意图](../images/89780e1b14a29837.png)<br>图片文字（OCR）：Time division multiplexing [ n 地 足
    >
    > 在单个线程通过记录跟踪每一个Sockek(I/O流)的状态来同时管理多个I/O流. 一个服务端进程可以同时处理多个套接字描述符。
    >
    > 目的是尽量多的提高服务器的吞吐能力。
    >
    > 大家都用过nginx，nginx使用epoll接收请求，ngnix会有很多链接进来， epoll会把他们都监视起来，然后像拨开关一样，谁有数据就拨向谁，然后调用相应的代码处理。redis类似同理，这就是IO多路复用原理，有请求就响应，没请求不打扰。

- 小总结

  - 只使用一个服务端进程可以同时处理多个套接字描述符连接
    > ![示意图](../images/da016d9d9988c292.png)<br>图片文字（OCR）：请 求 客 户 端 清 求 服 务 端 时 ， 实 际 就 是 在 服 务 端 的 Socket 文 件 中 写 入 客 户 端 对 应 的 文 件 庙 述 符 (FiIeDescri ptor) ， 如 果 有 多 个 客 户 端 同 时 清 求 服 务 端 ， 为 每 次 请 求 分 配 一 个 线 程 ， 类 似 每 次 来 都 new 一 个 如 此 就 会 比 较 耗 费 服 务 端 资 源 “ 因 此 ， 我 们 只 使 用 一 个 线 程 来 监 听 多 个 文 件 庙 述 符 ， 这 就 是 ℃ 多 路 复 用 采 用 多 路 丨 / 0 复 用 技 术 可 以 让 单 个 线 程 高 效 的 处 理 多 个 连 接 请 求 一 个 服 务 端 进 程 可 以 同 时 处 理 多 个 套 接 字 扌 苗 述 符 。

- 面试题：redis为什么这么快
  > 备注：
  >
  > IO多路复用+epoll函数使用，才是redis为什么这么快的直接原因，而不是仅仅单线程命令+redis安装在内存中。

#### signal driven IO - 信号驱动IO

#### asynchronous IO - 异步IO

### 简单说明

#### Redis工作线程是单线程的，<br>但是，<br>整个Redis来说，是多线程的；

#### 主线程和IO线程是怎么协作完成请求处理的-精简版
> | I/O 的读和写本身是堵塞的，比如当 socket 中有数据时，Redis 会通过调用先将数据从内核态空间拷贝到用户态空间，再交给 Redis 调用，而这个拷贝的过程就是阻塞的，当数据量越大时拷贝所需要的时间就越多，而这些操作都是基于单线程完成的。 |
> | --- |
>
> ![示意图](../images/6833630669600343.png)<br>图片文字（OCR）：Redis 采 用 Reactor 模 式 的 网 络 模 型 ， 对 于 一 个 客 户 端 请 求 ， 主 线 程 负 责 一 个 完 整 的 处 理 过 程 ． 一 同 一 同 一 印 - 耗 时 的 ℃ 作
>
> | 从Redis6开始，就新增了多线程的功能来提高 I/O 的读写性能，他的主要实现思路是将主线程的 IO 读写任务拆分给一组独立的线程去执行，这样就可以使多个 socket 的读写可以并行化了，采用多路 I/O 复用技术可以让单个线程高效的处理多个连接请求（尽量减少网络IO的时间消耗），将最耗时的Socket的读取、请求解析、写入单独外包出去，剩下的命令执行仍然由主线程串行执行并和内存的数据交互。 |
> | --- |
>
> ![示意图](../images/50c96acf03cc05d9.png)<br>图片文字（OCR）：到 一 0 一 一 0 多 个 ℃ 线 程
>
> | 结合上图可知，网络IO操作就变成多线程化了，其他核心部分仍然是线程安全的，是个不错的折中办法。 |
> | --- |

#### 结论
> | Redis6→7将网络数据读写、请求协议解析通过多个IO线程的来处理 ，对于真正的命令执行来说，仍然使用主线程操作，一举两得，便宜占尽！！！ o(￣▽￣)ｄ |
> | --- |
>
> ![示意图](../images/870af518c4a23f3f.png)<br>图片文字（OCR）：Redis 6 ℃ 多 纟 戋 不 呈 鱼 和 熊 掌 兼 得 多 个 ℃ 线 程 解 决 网 络 ℃ 问 题 多 线 程 红 利 单 个 工 作 纟 呈 保 证 线 程 安 全 高 性 能 单 线 程 红 利

## Redis7默认是否开启了多线程？

### 如果你在实际应用中，发现Redis实例的CPU开销不大但吞吐量却没有提升，<br>可以考虑使用Redis7的多线程机制，加速网络处理，进而提升实例的吞吐量
> | Redis7将所有数据放在内存中，内存的响应时长大约为100纳秒，对于小数据包，Redis服务器可以处理8W到10W的QPS，这也是Redis处理的极限了，对于80%的公司来说，单线程的Redis已经足够使用了。 |
> | --- |
>
> 在Redis6.0及7后，多线程机制默认是关闭的，如果需要使用多线程功能，需要在redis.conf中完成两个设置
>
> ![示意图](../images/d06df54f64624a02.png)<br>图片文字（OCR）：1270 # Redis i s mostly single threaded, however there a re certain threaded 1271 S OW / 0 accesses and other things that a re 1272 opera lons SLIC a S # performed on side threads. 1273 1274 # # NOW it i s alSO possible tO handle Redis clients socket read s and writes 1275 # in different I/O threads. Since especially writing is SO slow, normally 1276 # Redis users use pipelining in order tO speed up the Redis performances per 1277 # CO re, and spawn multiple instances in order tO scale mo re. Using I/O 1278 # threads it is possible tO easily speedup two times Redis without resorting 1279 # tO pipelining nor sharding Of the instance. 1280 1281 # # B default threadin i s disabled, we suggest enabling it only in machines 1282 eas 4 0 r mo re cores, leaving at least one spare CO re. 1283 a ave a # Using mo re than 8 threads is unlikely tO help much. We also recommend using 1284 # threaded I/O only if you actually have performance problems, with Redis 1285 # instances being able tO use a quite big percentage Of CPU time, otherwise 1286 # there is no point in using this feature. 1287 1288 #
>
> ![示意图](../images/e18158ea375c920b.png)<br>图片文字（OCR）：1288 # 1289 # So for i use 2 0 r 3 1/O 1290 # threads, if ou have a 8 cores t r to use 6 threads. ln order to # enable I/O threads use the following configuration directive: 1291 1292 12g3 # io- threads 4 1294 # # Setting iO- threads tO 1 will just use the main thread as usual. 1295 # When I/O threads a re enabled, we only use threads for writes, that i s 1296 # tO thread the write( 2 ） syscall and transfer the client buffers tO the 1297 socket. However it i s alSO possible tO enable threading Of reads and 1298 # protocol parsing using the following configuration directive, by setting 1299 # lt tO yes: 1300 1301 # # io- threads- do- reads no 302 # Usually threading reads doesn' t help much. 1304 1305
>
> 1.设置io-thread-do-reads配置项为yes，表示启动多线程。
>
> 2。设置线程个数。关于线程数的设置，官方的建议是如果为 4 核的 CPU，建议线程数设置为 2 或 3，如果为 8 核 CPU 建议线程数设置为 6，线程数一定要小于机器核数，线程数并不是越大越好。

## 我还是曾经那个少年
> Redis自身出道就是优秀，基于内存操作、数据结构简单、多路复用和非阻塞 I/O、避免了不必要的线程上下文切换等特性，在单线程的环境下依然很快；
>
> 但对于大数据的 key 删除还是卡顿厉害，因此在 Redis 4.0 引入了多线程unlink key/flushall async 等命令，主要用于 Redis 数据的异步删除；
>
> 而在 Redis6/7中引入了 I/O 多线程的读写，这样就可以更加高效的处理更多的任务了，Redis 只是将 I/O 读写变成了多线程，而命令的执行依旧是由主线程串行执行的，因此在多线程下操作 Redis 不会出现线程安全的问题。
>
> Redis 无论是当初的单线程设计，还是如今与当初设计相背的多线程，目的只有一个：让 Redis 变得越来越快。
>
> 所以 Redis 依旧没变，他还是那个曾经的少年，O(∩_∩)O哈哈~

