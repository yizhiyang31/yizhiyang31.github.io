# Redlock算法和底层源码分析

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / Redlock算法和底层源码分析

> [返回总目录](../README.md) · [返回分支](README.md)


## 当前代码为8.0版接上一步

### 自研一把分布式锁，<br>面试中回答的主要考点

#### 按照JUC里面java.util.concurrent.locks.Lock接口规范编写

#### lock()加锁关键逻辑
> | 加锁的Lua脚本，通过redis里面的hash数据模型，加锁和可重入性都要保证 |
> | --- |
> | 加锁不成，需要while进行重试并自旋 |
> | 自动续期，加个钟 |
>
> ![示意图](../images/e63c3a790405fe46.png)<br>图片文字（OCR）：@Over、 、 public boolean tr 、 yLock(10ng tlme, if(time ！ 一 unit · toseconds(tlme) , S 、 1ng SCr 、 IP TimeLJnit unit) throws lnterr 、 uptedExcept10n "if redis.call( 《 exists 《 ,KEYS[I]) ø or redis.call( 'hexists "redis.call( 《 hincrby' ,KEYS[I] ,ARGV[I] ,1) "redis. call( 《 expire' ,KEYS[I] ,ARGV[2]) "return 1 "return ø "end" 《 ,KEYS[I] RGV [ 1 ] ） 1 then Sy 、 " 10ckName ： +10ckName+ '\t' + 'uuidvalue ： +UUidVa1Ue) 丿 h le （ ！ stringRedisTemp1ate · execute(new Defau1tRedisScr1pt<>(scr1pt, B001ean · class) , 、 ays 讠 s 亡 （ 10ckName) Str 、 lng. ueOf( expireTime ） ） ） try { TimeUnit.MILLISECONDS.s1eep( tlmeout: 29 ） ； } catch (lnterr 、 uptedExcept10n e) { e.pr 、 intStackTr 、 ace(), renewExp1re(), u n

- 加锁

  - 加锁实际上就是在redis中，给Key键设置一个值，为避免死锁，并给定一个过期时间

- 自旋

- 续期

#### unlock解锁关键逻辑
> | 考虑可重入性的递减，加锁几次就要减锁几次 |
> | --- |
> | 最后到零了，直接del删除 |
>
> <br>
>
> ![示意图](../images/13735d58ca04225a.png)<br>图片文字（OCR）：@Over、 、 public void unlock() Str 、 1ng scr 、 1Pt "if redis.call( 'HEXISTS' ,KEYS[I],ARGV[I]) ø then n 1 "elseif redis.call( 'HINCRBY' ,KEYS[I] ,ARGV[I] 疒 1 ） return redis.call( 《 del 《 ,KEYS[I]) return ø " end " ø then System. .pr 、 lntln( " 10ckName ： +10ckName+ '\t + 'uuidvalue: +UUidVa1Ue) , Long flag = stringRedisTemp1ate.execute(new Defau1tRedisScr 、 lpt<>(scr 、 1Pt, Arr 、 ays .asL 讠 s 亡 （ 10ckName ） uuidvalue) ； if(flag null) throw new RuntimeExcept10n("This lock doesn't EXIST"), Long.c1ass)

- 将Key键删除。但也不能乱删，不能说客户端1的请求将客户端2的锁给删除掉，只能自己删除自己的锁

### 上面自研的redis锁对于一般中小公司，<br>不是特别高并发场景足够用了，单机redis小业务也撑得住

## Redis分布式锁-Redlock红锁算法<br>Distributed locks with Redis

### 官网说明

#### https://redis.io/docs/manual/patterns/distributed-locks/

#### 主页说明
> ![示意图](../images/2c88dd0238856de9.png)<br>图片文字（OCR）：omman S IentS cumentatlon ommunlty O u eS upport ree Distributed locks with Redis Distributed lOCkS are 3 very USefUl primitive in many environments where different processes must operate with shared resources in a mutually excl L 」 Sive 、 · There are 3 number libraries and blog posts describing hOW tO implement a DLM (Distributed LOCk Manager) with Redis, but every library uses 3 different approach, and many use 3 simple approach with lower guarantees compared t0 what 〔 引 〕 be achieved with 引 ightly m 0 re 〔 om plex designs. This page is 引 〕 atte 0 rovide 3 m ore 〔 anonica ] algorithm tO implement distributed lOCkS with Redis. We propose 引 〕 algorithm called Redlock, hich implements 3 DLM which we believe tO be safer than the vanilla single instance 3 pproach. We hop e community will analyze it, provide feedback, 引 〕 d u se it as 3 starting point for the implementations or more complex or alternative designs.
>
> ![示意图](../images/c18f8ba4a7140050.png)<br>图片文字（OCR）：使 用 Red is 的 分 布 式 锁 Redis 的 分 布 式 锁 模 式 在 不 同 进 程 必 须 以 互 斥 方 式 使 用 共 享 资 源 的 许 多 环 境 中 ， 分 布 式 浈 是 一 个 非 常 有 厍 的 原 浯 。 有 许 多 库 和 博 客 文 亘 庙 述 了 如 何 使 用 现 DLM （ 分 布 式 锁 管 理 器 〕 ， 但 莓 个 库 都 1 吏 用 不 同 的 方 法 ， 并 且 许 多 库 使 用 简 单 的 方 氵 去 ， 与 裆 微 复 杂 的 方 氵 去 相 比 ， 保 证 较 低 设 计 。 本 页 庙 述 了 一 一 个 更 规 范 篡 法 来 使 用 Redis 实 现 分 布 式 锁 。 我 们 提 出 了 一 种 称 为 RedI 。 ck 的 筻 法 ， 它 实 现 了 我 们 认 为 比 普 通 单 实 例 方 氵 去 更 安 全 的 DLMO 我 们 希 望 社 区 对 其 进 行 分 析 、 提 供 反 馈 ， 并 将 真 用 作 实 或 电 复 杂 或 替 代 设 计 的 起 点 。

### 为什么学习这个？怎么产生的？

#### 之前我们手写的分布式锁有什么缺点？

- 官网证据
  > ![示意图](../images/7b631ed869783824.png)<br>图片文字（OCR）：Why FaiIover-based lmplementations Are NOt Enough TO understand what We want tO improve, let's analyze the 」 rrent state Of affairs with most Redis- based distributed lock libraries. The simplest way tO 」 se Redis tO lOCk a res0L 」 rce iS tO create a key in a n instance. The key iS usually created with a limited time tO live, using the Redis expires feature, SO that eventually it will get released (property 2 in our list). When the client needs tO release the SOL 」 ℃ it deletes the key. SL 」 perficially this works well, but there is a problem: this is a single point Of faill 」 re in our architecture. What happens if the Redis master goes down? W 刂 add a replica! And 」 se it if the master iS 」 navailable. ThiS iS unfortunately not viable. By dOing SO We can't implement 0 」 r safety property Of mutual exclusion, because Redis replication iS asynchronous. There iS a race condition with this model: 2 ． 3 ． 4 ． Client A acquires the lOCk in the master. The master crashes before the write tO the key iS transmitted tO the replica. The replica gets promoted tO master. Client B acqL 」 ires the lock tO the same resou ℃ e A already holds a lock for. SAFETY VIOLATION!

- 翻译
  > ![示意图](../images/45bb2799e2ae7bca.png)<br>图片文字（OCR）：为 什 么 基 于 故 障 车 多 的 实 施 是 不 够 的 为 了 畦 解 我 们 想 要 改 进 的 地 方 ， 让 我 们 分 析 一 下 大 多 数 基 于 Redis 的 分 布 式 锁 库 的 现 状 。 便 Redis 锁 定 资 源 的 简 单 方 法 是 在 实 例 中 创 建 一 个 键 。 便 用 Redis 的 过 功 能 ， 密 钥 通 是 在 有 垠 的 生 存 河 内 创 建 的 ， 因 此 终 它 会 被 放 〔 我 们 列 表 中 的 属 性 2 ） 。 当 客 户 端 要 放 资 源 时 ， 它 会 删 除 表 面 上 汶 很 好 ， 但 有 一 个 伺 题 ： 是 我 们 架 构 中 的 单 点 故 过 。 如 果 Redis master 宕 机 了 怎 么 办 ？ 好 吧 ， 让 我 们 添 加 一 个 副 丕 ！ 如 果 主 人 不 可 ， 便 总 它 。 不 幸 的 是 ， 是 不 可 行 的 。 汶 样 做 我 们 无 法 实 现 互 的 全 属 性 ， 因 为 Redis 复 制 是 异 步 的 。 此 模 型 存 在 竞 争 条 件 Client A 获 取 master 中 的 锁 。 2 ． 在 对 镌 的 写 入 传 输 到 副 丕 之 前 ， 主 版 务 器 崩 溘 了 。 3 ． 副 不 被 提 升 为 主 。 4 ． 客 户 端 8 获 取 对 同 一 资 源 A 已 持 有 锁 的 锁 。 违 反 安 全 规 定 ！ 有 时 在 恃 殊 情 况 下 ， 例 如 在 故 过 间 ， 多 个 客 户 端 可 以 同 时 扌 # 有 锁 是 完 全 没 问 题 的 。 如 果 是 汶 种 情 况 ， 可 以 便 用 基 于 复 制 的 解 决 方 案 。 否 则 ， 我 们 建 议 实 施 丕 文 档 中 描 述 的 解 决 方 案 。 亻 欤

#### 说人话
> ![示意图](../images/f79883b7abd18e59.png)<br>图片文字（OCR）：3 突 然 mast 宕 机 1 set 分 布 锁 卉 获 锁 成 功 2 异 步 机 吧 同 步 4 主 从 切 从 机 升 级 为 主 机 5 客 户 成 功 1 客 户 A 湮 过 dis 的 s 酯 令 津 分 布 浈 成 功 卉 有 锁 ． 2 正 况 主 从 都 有 分 布 浈 。 3 奕 然 土 故 違 了 ， mast 还 没 来 得 同 步 数 给 引 a ， 此 时 引 a 虻 上 没 有 对 应 锁 的 信 ． 4 从 机 引 a 上 位 。 变 砹 了 新 mast 。 5 客 户 巳 照 样 可 以 同 样 的 建 锁 成 功 ， 土 现 了 可 情 况 ： 一 锁 被 多 建 多 甲 。 CAP 里 面 的 CP 到 了 破 坏 ， 而 且 redis 无 论 望 机 、
>
> | 线程 1 首先获取锁成功，将键值对写入 redis 的 master 节点，在 redis 将该键值对同步到 slave 节点之前，master 发生了故障；redis 触发故障转移，其中一个 slave 升级为新的 master，此时新上位的master并不包含线程1写入的键值对，因此线程 2 尝试获取锁也可以成功拿到锁，此时相当于有两个线程获取到了锁，可能会导致各种预期之外的情况发生，例如最常见的脏数据。 |
> | --- |
>
> 我们加的是排它独占锁，同一时间只能有一个建redis锁成功并持有锁，严禁出现2个以上的请求线程拿到锁。危险的

### Redlock算法设计理念

#### redis之父提出了Redlock算法解决这个问题
> Redis也提供了Redlock算法，用来实现**基于多个实例的**分布式锁。
>
> 锁变量由多个实例维护，即使有实例发生了故障，锁变量仍然是存在的，客户端还是可以完成锁操作。
>
> Redlock算法是实现高可靠分布式锁的一种有效解决方案，可以在实际开发中使用。最下方还有笔记
>
> ![示意图](../images/cd59fb9db182462f.png)<br>图片文字（OCR）：The RedlOCk Algorithm ln the distributed version of the algorithm we assume we have N Redis masters. Those nodes are tot ， independent, so we don't use replication or any other implicit coordination system. We already described how to acquire and release the lock safely in a single instance. We for granted that the algorithm will use this method tO acquire and release the lOCk in a single instance. ln our examples we set N=S, which a reasonable value SO we need tO run 5 Redis masters on different computers or virtual machines in 0 「 d 巳 r tO ensure th they'll 地 i 》 in a mostly independent way. ln o to acquire the 《 oc the client performs the following operations ： 3 、 lt gets the current time in milliseconds 、 lt tries to acquire the lock in the N instances sequentially, using the same key name 引 记 random value in 《 the instances. During step 2 ， when setting the bck in each instance the client uses a timeout which is small compared tO the tOt 彐 《 lOCk 彐 utO 吖 e 《 e 彐 s 巳 time in orde 「 tO acquire it. Fo 「 example if the auto-release time is 10 seconds, the timeout could 0 巳 in the ～ 5 ． 50 milliseconds range 、 This prevents the client from remaining blocked fo 「 a long time trying to talk with a Redis node which is down: if an instance is not availaöle we should try tO talk with the next instance ASAP. The client computes how much time elapsed in order to acquire the lock, by subtracting from the current time the timestamp oötained in step l. 仟 and only if the client was able tO acquire the lOCk in the majority Of the instances ()t least 3), and the tOtal time elapsed tO acquire the lOCk is less than lock validity time the lock is considered 地 be acquired. If the lock was acquired, its validity time is considered to the initial validity time minus the time ela sed S 匚 om ut 巳 0 ste 3 、![示意图](../images/7562ddcf7a80acdd.png)<br>图片文字（OCR）：红 锁 算 法 在 苤 法 的 分 布 踬 事 中 ， 我 们 设 我 们 有 N 个 Redis 主 节 。 些 节 甲 是 金 獯 立 的 ， 所 以 我 们 不 甲 后 制 或 任 何 其 他 协 系 统 ． 我 们 已 经 述 了 如 何 在 望 个 例 中 安 金 地 获 取 和 放 锁 ： 我 们 想 当 然 地 认 为 苤 法 窨 底 甲 个 方 法 在 苤 个 例 获 取 和 放 ． 在 我 们 的 示 例 中 。 我 们 设 N=5, 是 一 个 乸 毖 的 值 ， 因 此 我 们 需 在 不 同 的 计 苤 机 或 虚 拟 机 上 运 行 5 个 Redis master ， 以 谁 保 它 们 以 几 乎 獯 立 的 方 发 生 故 違 ： 为 了 获 取 锁 ， 客 户 端 疯 行 以 下 作 ： 它 以 秒 为 望 位 获 取 当 前 时 闫 ： 2 ． 它 芸 在 祈 有 N 个 实 例 中 顺 获 取 锁 ， 在 所 有 实 例 中 使 甲 同 的 名 和 随 机 值 。 在 步 2 ， 在 每 个 实 例 中 谩 锁 时 ， 客 户 端 使 用 与 锁 巨 动 放 时 闫 相 比 较 小 的 超 时 来 获 取 锁 ． 莎 」 如 ， 如 果 § 动 絳 放 时 闫 为 10 秒 ， 则 超 时 可 在 ～ 5 一 50 秒 范 围 内 ． 可 以 防 止 客 户 端 在 芸 试 与 已 关 闭 的 Redis 节 湮 信 时 长 时 闫 处 于 咀 塞 状 态 ： 如 果 一 个 实 例 不 可 用 ， 我 们 应 该 尽 快 芸 过 与 下 一 个 实 例 通 启 ． 3 ． 客 户 通 过 从 当 前 时 河 去 步 1 中 获 得 的 时 闫 戳 来 计 苤 获 得 锁 所 甲 的 时 河 ． 当 且 仅 当 客 户 端 能 够 在 大 多 数 实 例 （ 至 少 3 个 ） 中 获 得 锁 时 ， 卉 且 获 得 锁 的 时 间 小 于 浈 有 效 ， 则 认 为 获 了 锁 ． 4 ． 如 果 获 得 了 锁 ， 则 其 有 效 时 闫 被 认 为 是 初 始 有 效 时 间 减 去 经 过 的 时 河 ， 娅 步 3 中 计 苤 的 那 样 ． 5 ． 如 果 客 户 惴 庄 于 种 原 因 能 获 得 锁 （ 堊 么 无 法 浈 走 N ／ 2 + 1 个 实 例 ， 要 么 有 效 为 负 ） ， 它 将 芸 试 解 浈 所 有 实 例 （ 即 使 是 它 认 为 不 能 浈 走 的 实 例 ） 可 以 浈 走 ）

#### 设计理念
> 该方案也是基于（set 加锁、Lua 脚本解锁）进行改良的，所以redis之父antirez 只描述了差异的地方，大致方案如下。
>
> 假设我们有N个Redis主节点，例如 N = 5这些节点是完全独立的，我们不使用复制或任何其他隐式协调系统，
>
> 为了取到锁客户端执行以下操作：
>
> | 1 | 获取当前时间，以毫秒为单位； |
> | --- | --- |
> | 2 | 依次尝试从5个实例，使用相同的 key 和随机值（例如 UUID）获取锁。当向Redis 请求获取锁时，客户端应该设置一个超时时间，这个超时时间应该小于锁的失效时间。例如你的锁自动失效时间为 10 秒，则超时时间应该在 5-50 毫秒之间。这样可以防止客户端在试图与一个宕机的 Redis 节点对话时长时间处于阻塞状态。如果一个实例不可用，客户端应该尽快尝试去另外一个 Redis 实例请求获取锁； |
> | 3 | 客户端通过当前时间减去步骤 1 记录的时间来计算获取锁使用的时间。当且仅当从大多数（N/2+1，这里是 3 个节点）的 Redis 节点都取到锁，并且获取锁使用的时间小于锁失效时间时，锁才算获取成功； |
> | 4 | 如果取到了锁，其真正有效时间等于初始有效时间减去获取锁所使用的时间（步骤 3 计算的结果）。 |
> | 5 | 如果由于某些原因未能获得锁（无法在至少 N/2 + 1 个 Redis 实例获取锁、或获取锁的时间超过了有效时间），客户端应该在所有的 Redis 实例上进行解锁（即便某些Redis实例根本就没有加锁成功，防止某些节点获取到锁但是客户端没有得到响应而导致接下来的一段时间不能被重新获取锁）。 |
>
> 该方案为了解决数据不一致的问题，直接舍弃了异步复制只使用 master 节点，同时由于舍弃了 slave，为了保证可用性，引入了 N 个节点，官方建议是 5。阳哥本次教学演示用3台实例来做说明。
>
> 客户端只有在满足下面的这两个条件时，才能认为是加锁成功。
>
> 条件1：客户端从超过半数（大于等于N/2+1）的Redis实例上成功获取到了锁；
>
> 条件2：客户端获取锁的总耗时没有超过锁的有效时间。

#### 解决方案
> ![示意图](../images/5ab117fd48011b24.png)<br>图片文字（OCR）：redisE&*AP, 为 了 解 决 CP 的 风 ， 采 用 N 个 节 点 ， N 为 奇 数 ， 上 面 的 3 个 ma r 各 茎 完 全 独 立 ， 不 是 芏 从 或 者 集 群
>
> 为什么是奇数？  N = 2X + 1   (N是最终部署机器数，X是容错机器数)
>
> | 1 先知道什么是容错  失败了多少个机器实例后我还是可以容忍的，所谓的容忍就是数据一致性还是可以Ok的，CP数据一致性还是可以满足  加入在集群环境中，redis失败1台，可接受。2X+1 = 2 * 1+1 =3，部署3台，死了1个剩下2个可以正常工作，那就部署3台。  加入在集群环境中，redis失败2台，可接受。2X+1 = 2 * 2+1 =5，部署5台，死了2个剩下3个可以正常工作，那就部署5台。2 为什么是奇数？   最少的机器，最多的产出效果  加入在集群环境中，redis失败1台，可接受。2N+2= 2 * 1+2 =4，部署4台  加入在集群环境中，redis失败2台，可接受。2N+2 = 2 * 2+2 =6，部署6台 |
> | --- |

- 容错公式

### 天上飞的理念(RedLock)必然有落地的实现(Redisson)

#### redisson实现

- Redisson是java的redis客户端之一，提供了一些api方便操作redis

- redisson之官网

  - https://redisson.org/

- redisson之Github

  - https://github.com/redisson/redisson/wiki/%E7%9B%AE%E5%BD%95

- redisson之解决分布式锁

  - https://github.com/redisson/redisson/wiki/8.-Distributed-locks-and-synchronizers

## 使用Redisson进行编码改造V9.0

### 你怎么知道该这样使用？

#### 官网说话
> ![示意图](../images/16c43075b161af14.png)<br>图片文字（OCR）：https://github ℃ 同 步 器#81 -Ø*Ääreentrant-lock 8 ． 1 ． 可 重 入 锁 （ Reentrant Lock) 基 于 Redis 的 鼹 disson: 分 孑 0 讠 ： 亡 J 重 少 、 RLock 」 a “ 寸 象 实 到 了 java. util ． concurrent .locks 。 Lock 接 口 。 (Async) 、 反 射 式 (Reactive) 和 R 刘 ava2 标 准 的 接 口 。 RLock lock redisson .getLock("anyLock" ） / ／ 品 常 见 的 使 用 方 法 10 匚 k ． lock （ ), 同 时 还 提 供 了 异 步 大 家 都 知 道 ， 如 果 负 责 储 存 汶 个 分 布 式 锁 的 R iss 。 n 节 点 宕 机 以 后 ， 而 且 汶 个 锁 正 好 处 于 锁 任 的 状 态 时 ， 这 个 锁 会 出 现 锁 死 的 状 态 。 为 了 免 汶 种 情 况 的 发 生 ， R iss 。 n 内 部 提 供 了 一 个 监 控 锁 的 看 门 狗 ， 它 的 作 雄 是 在 Red 。 n 实 例 被 关 闭 前 ， 不 断 的 延 长 锁 的 有 效 。 默 认 情 况 下 ， 看 门 狗 的 检 杳 锁 的 超 时 时 间 是 30 秒 钟 ， 也 可 以 iäiÜ%fConfig.lockWatchdogTimeout*9 行 指 定。 另 外 R iss 。 n 还 通 过 加 锁 的 方 法 提 供 了 1 “ seTi 的 参 数 来 指 定 加 锁 的 时 间 。 超 过 汶 个 时 间 后 锁 便 自 动 解 开 了 。 / ／ 加 锁 以 后 1 自 动 解 锁 / ／ 无 讠 周 用 “ 1 。 ck 方 法 手 动 解 锁 10 匚 k ． lock （ 12J TimeUnit ． SECONDS) ； / ／ 试 加 锁 ， 品 多 等 待 12 猁 ， 上 锁 以 后 19 秒 自 动 解 锁 b001s n res = IOCk ． tryLock(18e, 13J TimeUnit .SECONDS), 督 （ res) { try { } finally { lock. unlock( ),

#### https://github.com/redisson/redisson/wiki/8.-%E5%88%86%E5%B8%83%E5%BC%8F%E9%94%81%E5%92%8C%E5%90%8C%E6%AD%A5%E5%99%A8#81-%E5%8F%AF%E9%87%8D%E5%85%A5%E9%94%81reentrant-lock

### V9.0版本修改

#### POM
> <br>
>
> <br>
>
> *&lt;!--redisson--><br>*<**dependency**><br>    <**groupId**>org.redisson</**groupId**><br>    <**artifactId**>redisson</**artifactId**><br>    <**version**>3.13.4</**version**><br></**dependency**>

#### RedisConfig
> **package**com.atguigu.redislock.config;<br><br>**import**org.redisson.Redisson;<br>**import**org.redisson.api.RedissonClient;<br>**import**org.redisson.config.*;<br>**import**org.springframework.context.annotation.Bean;<br>**import**org.springframework.context.annotation.Configuration;<br>**import**org.springframework.data.redis.connection.lettuce.LettuceConnectionFactory;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.data.redis.serializer.GenericJackson2JsonRedisSerializer;<br>**import**org.springframework.data.redis.serializer.StringRedisSerializer;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Configuration<br>**public class**RedisConfig<br>{<br>    @Bean<br>    **public**RedisTemplate&lt;String, Object> redisTemplate(LettuceConnectionFactory lettuceConnectionFactory)<br>    {<br>        RedisTemplate&lt;String,Object> redisTemplate = **new**RedisTemplate<>();<br>        redisTemplate.setConnectionFactory(lettuceConnectionFactory);<br>        *//**设置**key**序列化方式**string<br>*redisTemplate.setKeySerializer(**new**StringRedisSerializer());<br>        *//**设置**value**的序列化方式**json<br>*redisTemplate.setValueSerializer(**new**GenericJackson2JsonRedisSerializer());<br><br>        redisTemplate.setHashKeySerializer(**new**StringRedisSerializer());<br>        redisTemplate.setHashValueSerializer(**new**GenericJackson2JsonRedisSerializer());<br><br>        redisTemplate.afterPropertiesSet();<br><br>        **return**redisTemplate;<br>    }<br><br>    *//**单**Redis**节点模式<br>*@Bean<br>    **public**Redisson redisson()<br>    {<br>        Config config = **new**Config();<br>        config.useSingleServer().setAddress(**"redis://192.168.111.175:6379"**).setDatabase(0).setPassword(**"111111"**);<br>        **return**(Redisson) Redisson.*create*(config);<br>    }<br>}

#### InventoryController
> **package**com.atguigu.redislock.controller;<br><br>**import**com.atguigu.redislock.service.InventoryService;<br>**import**com.atguigu.redislock.service.InventoryService2;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.web.bind.annotation.GetMapping;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:23<br> */<br>*@RestController<br>@Api(tags = **"redis****分布式锁测试****"**)<br>**public class**InventoryController<br>{<br>    @Autowired<br>    **private**InventoryService **inventoryService**;<br><br>    @ApiOperation(**"****扣减库存，一次卖一个****"**)<br>    @GetMapping(value = **"/inventory/sale"**)<br>    **public**String sale()<br>    {<br>        **return****inventoryService**.sale();<br>    }<br><br>    @ApiOperation(**"****扣减库存****saleByRedisson****，一次卖一个****"**)<br>    @GetMapping(value = **"/inventory/saleByRedisson"**)<br>    **public**String saleByRedisson()<br>    {<br>        **return inventoryService**.saleByRedisson();<br>    }<br>}<br><br>

#### 从现在开始不再用我们自己手写的锁了

#### InventoryService
> **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**com.atguigu.redislock.mylock.DistributedLockFactory;<br>**import**com.atguigu.redislock.mylock.RedisDistributedLock;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.redisson.Redisson;<br>**import**org.redisson.api.RLock;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-25 16:07<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService2<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br>    @Autowired<br>    **private**DistributedLockFactory **distributedLockFactory**;<br><br>    @Autowired<br>    **private**Redisson **redisson**;<br>    **public**String saleByRedisson()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        RLock redissonLock = **redisson**.getLock(key);<br>        redissonLock.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{
>
> redissonLock.unlock();<br>        }<br>        **return**retMessage+**"\t"**+**"****服务端口号：****"**+**port**;<br>    }*<br>*}<br>

#### 测试

- 单机

  - OK

- JMeter

  - Bug
    > ![示意图](../images/de0d78fb257aaca3.png)<br>图片文字（OCR）：成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 289 289 289 289 289 289 289 2922 一 19 一 27 16 ： 5 9 ： 9 · 5 5 9 ERROR 37984 [ iO 一 7777 一 exec 一 29 ] 0 ． a ． c ． c ． C ． [ ． [ ． [ / ] · [dispatcher 、 、 vlet] Ser 、 vlet.ser 、 vlce() for 、 ser 、 vlet [dlspatcher 、 Ser 、 vlet] 1 n context with path [ ] thr 、 巴刂 exceptlon [Request pr 、 ocesslng failed; nested exceptlon 1 s java.lang.lllegalmonitor 、 StateExcept10n ： attempt t0 unlock lock, not locked by cur 、 、 ent thr 、 ead by node id ： 8fead322 一 9786 一 122 一 be8 一 1551b89a79 a thr 、 ead-id ： 195 ] with 、 00t C a u S e java.lang. 111ega1MonitorStateException Create breakpoint attempt t0 unlock lock, not locked by cur 、 、 ent thr 、 ead b node id: 8fead322 一 9786 一 122 一 be8 一 1551b89a79 a thr 、 ead-id: 195 < 6 、 edlsson · RedissonLock. 1ambda$un10ckAsync$3(RedissonLock. java ： 625 、 [ 、 edlsson 一 3 ． 13 ． ． jar 、 ： 3 ． 13 ． ] 、 edlsson · m1 S C · RedissonPr 、 omise · 1ambda$onComp1ete$0(RedissonPpomi S e 嘰 java ： 187 、 edisson-3.13.4.jar 、 ： 3 lines> 、 edlsson · ml S C · RediSSonpr 、 omlse · 、 （ Redissonpromise. java ： 82 ） 、 [ 、 edlsson 一 3 ． 13 ． ． jar 、 ： 3 ． 13 ． ] 、 edlsson · cllent · handler 、 · CommandDecoder 、 · comp1eteResponse(CommandDecodep · java ： 5 ） 、 edisson-3.13.4

  - 解决

    - 业务代码修改为V9.1版
      > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**com.atguigu.redislock.mylock.DistributedLockFactory;<br>**import**com.atguigu.redislock.mylock.RedisDistributedLock;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.redisson.Redisson;<br>**import**org.redisson.api.RLock;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-25 16:07<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br>    @Autowired<br>    **private**DistributedLockFactory **distributedLockFactory**;<br><br>    @Autowired<br>    **private**Redisson **redisson**;<br>    **public**String saleByRedisson()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        RLock redissonLock = **redisson**.getLock(key);<br>        redissonLock.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **if**(redissonLock.isLocked() && redissonLock.isHeldByCurrentThread())<br>            {<br>                redissonLock.unlock();<br>            }<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }*<br>*}<br><br>

## Redisson源码解析

### 加锁

### 可重入

### 续命

### 解锁

### 分析步骤

#### Redis 分布式锁过期了，但是业务逻辑还没处理完怎么办

- 还记得之前说过的缓存续命吗？

#### 守护线程“续命”
> 额外起一个线程，定期检查线程是否还持有锁，如果有则延长过期时间。
>
> <br>
>
> Redisson 里面就实现了这个方案，使用“看门狗”定期检查（每1/3的锁时间检查1次），如果线程还持有锁，则刷新过期时间；

#### 在获取锁成功后，给锁加一个 watchdog，watchdog 会起一个定时任务，在锁没有被释放且快要过期的时候会续期
> ![示意图](../images/32419f29f754969a.png)<br>图片文字（OCR）：Pull requests 目 Search orjump t0.. redisson / redisson lssues > Code O lssues 150 Pull requests 20 @ Actions Marketplace 日 」 Wiki Explore C) Security [ lnsights 8 ． Distributed locks and synchronizers Nikita Koksharov edited this page on 1 9 Jun 。 52 revisions 8 ． 1 ． Lock Redis based distributed reentrant LOCk Object for 」 ava and implements java util ． concurrent ． locks ． Loc interface. If Redisson instance which 3 《 uired lock crashes then such 〔 k could han forever in ac u i red state. To avaid this Redisson maintains 《 0 《 k watchdog, it prolongs lock expiration while lock holder Redlsson instance is 訕 v 已 By default 《 0 《 k watchdog timeout is 彐 0 seconds and can be 〔 ha nged through Config.lockWatchdogTimeout setting. AISO Redisson allow tO specify leaseTime parameter during ] 0 〔 k acquisition. After specified time interval locked ] 0 〔 k will be released automatically. RLock Object behaves according tO the Java LOCk specification. lt means only lock OW ne r thread can unlock it otherwise lllegal 卜 bnitorStateException would be thrown. Otherwise consider tO use RSemaphore Object
>
> <br>
>
> ![示意图](../images/b13b2fff061c3456.png)<br>图片文字（OCR）：8 ． 1 ． 可 重 入 锁 (Reentrant Lock) 基 于 Redis 的 Redisson 分 布 式 可 重 入 锁 RLock Java 对 象 实 现 了 java.uti1.concurrent.10cks.Lock 接 囗 。 同 时 还 提 供 了 异 步 (Async) 、 反 射 式 （ Reactive) 和 RxJava2 标 准 的 接 囗 。 RLock 10 （ k = redisson.getLock("anyLock"); / / 最 常 见 的 使 用 方 法 lock ． 10 （ k() ； 大 家 都 知 道 ， 如 果 负 责 储 存 这 个 分 布 式 锁 的 Redisson 节 点 宕 机 以 后 ， 而 且 这 个 锁 正 好 处 于 锁 住 的 状 态 时 ， 这 个 锁 会 出 现 锁 死 的 状 态 。 为 了 避 免 这 种 情 况 的 发 生 ， Redisson 内 部 提 供 了 一 个 监 控 锁 的 看 门 狗 ， 它 的 作 用 是 在 Rediss 。 n 实 例 被 关 闭 前 ， 不 断 的 延 长 锁 的 有 效 期 。 默 认 情 况 下 ， 看 门 狗 的 检 查 锁 的 超 时 时 间 是 30 秒 钟 ， 也 可 以 通 过 修 改 Config 」 ockWatchdogTimeout 来 另 行 指 定 。 另 外 Rediss 。 n 还 通 过 加 锁 的 方 法 提 供 了 1easeTime 的 参 数 来 指 定 加 锁 的 时 间 。 超 过 这 个 时 间 后 锁 便 自 动 解 开 了 。

#### 上述源码分析1
> ![示意图](../images/5bbd0d950353bbcf.png)<br>图片文字（OCR）：RedissonLock.Java 119 122 121 122 123 125 125 127 128 129 132 131 132 135 135 139 1d9 1d3 1d5 明 1d5 1d7 1d8 1d9 152 RedissonLock > RedissonLockO protected final LockPubSub pubSub; final CommandAsyncExecutor 、 comnandExecutor, public RedissonLock(CommandAsyncExecutor 、 commandExecutor, Str 、 1ng name) { super(commandExecutor 、 , this · conmandExecutor = commandExecutor 、 ； this.id commandExecutor 、 ． etConnectIonMana 0 etld this · LockLeaseTime commandExecutor 、 · getconnectionmanager 、 （） · getcfg( ） · getLockL•JatchdogT lmeout( 1 S · n ame this.pubsub = commandExecutor 、 、 （） 、 、 V1ce() .getLockPubSub(), protected Str 、 1ng getEntr 、 yName() { return entryName; } Str 、 ing getChanne1Name() { return prefixName( prefix: "redisson_lock channel" 司 司 getName()), } protected Str 、 lng get LockName （ long thr 、 eadld) { return id + @Over、 、 public void lock() { try { lock( leaseTime: 一 1 interruptibly: false); unlt: null, } catch (lnter 、 r 、 uptedExcept10n e) { throw new 111ega1StateExcept10n(), + thr 、 eadld;
>
> ![示意图](../images/e4a19795c038fbbc.png)<br>图片文字（OCR）：孙 ontroller.Java RedissonLockjava private codec codec; 〔 on 到 g.j v 、 、 VICe 率 config 0 亡 讠 on f 引 、 enab[ 。 g Redisson Refer 、 ence feature. 率 Defau[t va[ue iS TRUE boolean reference abled = true; private Tr 、 anspor 、 tMOde tra sportmode = Tr 、 anspor 、 t凹0de．幫10； private private private private private private private private EventLOOPGr 、 oup e ent LOOPGroup; long 10ckWatchdogTimeout boolean keepPubSubOrder boolean decodeInExecutor 39 1999 false; boolean usescriptcache = false; int minC1eanUpDe1ay int maxC1eanUpDe1ay 5 ； 39 69 }

- 通过redisson新建出来的锁key，默认是30秒

#### 上述源码分析2
> RedissonLock.java
>
> lock()---tryAcquire()---tryAcquireAsync()---
>
> ![示意图](../images/2030231190d8c20b.png)<br>图片文字（OCR）：private < T > RFutur 、 e&lt;Long> 、 yAcqu1r 、 eAsync(10ng wa1tTime, long 1easeT1me, TimeLJnit unit, long thr 、 eadld) { if (1easeT1me ！ 一 return 、 yLockInner 、 Async waitTime, 1easeT1me, unit, thr 、 eadld, RedisCommands.EVAL LONG), RFutUr 、 e&lt;Long> tt1Rema1n1ngFutur 、 e = 、 yLockInner 、 Async waitTime, commandExecutor · getconnectionmanager 、 （） · getCfg( ） · getLockWatchdogT1meout() , TimeLJnit.MILLISECONDS, thr 、 eadld, RedisCommands.EVAL LO G ） ； tt1Rema1mngFutur 、 e.onComp1ete((tt1R a1n1ng, e if if (e ！ = null) [ock acquired (tt1Rema1n1ng null) S C u eExpIratIonRenewa tt1Rema1mngFutur 、 e; 锁 的 逻 辑 会 井 入 到 org.redisson.RedissonLock#tryAcquireAsync 中 ， 在 获 取 锁 ． 功 后 ， 会 井 入 scheduleExpirationRenewal t 0 e a

#### 上述源码分析3
> <br>
>
> ![示意图](../images/b3fb0ffffdffe845.png)<br>图片文字（OCR）：< T > RFutur 、 e&lt;T> 、 yLockInner 、 Async(10ng wa1tTime, long 1easeT1me, TimeLJnit unit, long thr 、 eadld, RedisStrictCommand&lt;T> interna1LockLeaseTime = unit.toMi11is(1easeT1me), return eva1L•Jr 、 iteAs n C etName Lon COdeC.INSTANCE command scnpt: 'if (redis.call( 'exists KEYS[I]) 9 ） then "redis.call( KEYS[I], "redis.call( pexpire', KEYS [ 1 ] n 1 ； 1 S · C a exiStS KEYS ARGV[2], 1 ） ； , ARGV[I]); 1 , ARGV ARGV[2], 1 ） ； , 众 RGV [ 1 ] ） ； 2 1 "redis.call('hincrby', KEYS[I], "redis.call( pexpire', KEYS [ 1 ] n 1 ； " end• "return redis.call( pttl collectlons.stng etonLtst getName KEYS[I]);' LOC Le me 如 果 钅 龙 卜 存 在 ， 则 诵 过 hset 设 舀 它 的 值 ， 并 设 舀 过 时 间 如 果 锁 已 存 在 ， 并 目 锁 的 是 当 前 线 程 ， 则 iMEhincrby 给 数 值 涕 增 1 t e n getLockName(thr 、 eadld)); 如 果 锁 已 存 在 ， 但 并 三 线 程 ， 则 回 过 时 间 用

- 流程解释

  - 通过exists判断，如果锁不存在，则设置值和过期时间，加锁成功

  - 通过hexists判断，如果锁已存在，并且锁的是当前线程，则证明是重入锁，加锁成功

  - 如果锁已存在，但锁的不是当前线程，则证明有其他线程持有锁。<br>返回当前锁的过期时间(代表了锁key的剩余生存时间)，加锁失败

#### 上述源码分析4
> ![示意图](../images/eaed5de26153a540.png)<br>图片文字（OCR）：private void schedu1eExp1r 、 ationRenewa1 long thr 、 eadld) EXP1r 、 ationEn 、 y e n 、 y = new Exp1ra 10nEntr 、 y(), EXP1r 、 ationEntr 、 y 01dEntr 、 y = EXPIRATION RENEWAL MAP.putIfAbsent(getEntr 、 yName() if (01dEntr 、 y ！ = null) { 01dEntr 、 y · addThr 、 eadld(thr 、 eadld) ； } else { entr .addThreadId thr 、 eadld); 、 、 atlon()
>
> | 这里面初始化了一个定时器，dely 的时间是 internalLockLeaseTime/3。在 Redisson 中，internalLockLeaseTime 是 30s，也就是每隔 10s 续期一次，每次 30s。 |
> | --- |
>
> ![示意图](../images/a41315981045400c.png)<br>图片文字（OCR）：Exp1rat10nEntry null) { EXPIRA TION RENEWAL MAP.get(getEntryName()); Timeout t S k = [ onnandExe [ utO 「 ． 昌 已 t 匚 onn 已 匚 tion ， n 已 昌 已 「 （ ） ． newTimeout (new TimerTask( ） { @（》V巴 001d 巴 public VOid run (Timeout timeout ） t hrOWS Exception { = EXPIRA TION RENEWAL MAP.get(getEntryName()); Exp1rat10nEntry if null) { Long th 「 已 010 if （ th 「 已 010 ent .getFirstThreadId （ ） ； null) { renewExpirationAsync （ th 「 已 010 ), RFutu 「 已 《 日 001 已 n > futu 「 已 ． on 匚 0m01 已 t 已 （ 已 ） 一 > { null) { [ og ． 已 「 「 0 「 （ " （ an ] t update IOCk if 0 “ ） { / 7 0 已 5 匚 0 已 du £ 已 1 亡 5 已 [ f delay: internalLOCkLeaseTime ／ 3, 昌 已 tN m 已 （ ）

- watch dog自动延期机制
  > 客户端A加锁成功，就会启动一个watch dog看门狗，他是一个后台线程，会每隔10秒检查一下，如果客户端A还持有锁key，那么就会不断的延长锁key的生存时间，默认每次续命又从30秒新开始
  >
  > ![示意图](../images/2f25aad4292f08e2.png)<br>图片文字（OCR）：RFutur 、 e&lt;B001ean> fUtUr 、 e 、 enewExpir 、 ationAsync(thr 、 eadld); futur 、 e.oncomplete()r 、 es, e ！ = null) { Log.er 、 、 or 、 ("Can't update lock + getName() + / / reschedu[e itse[f delay: interna1LockLeaseTime / 3 , e e · setTimeout(task) ； TimeLJnit .MILLISECONDS) ；

- 自动续期lua脚本分析
  > ![示意图](../images/32322537e6ef61c8.png)<br>图片文字（OCR）：protected RFuture B001ean （ long threadld) { return eva1L•Jr 、 iteAsync(getName(), LongCOdeC.INSTANCE, RedisCommands.EVAL BOOLE scnpt: "if (redis.call( hexists KEYS[I], 众 RGV [ 2 ] ） 1 ） then "redis.call( pexpire', KEYS[I], 众 RGV [ 1 ] ） ； "return 1 ； 'end; "return ø; collections ． 讠 g 亡 廴 ist(getName()) , interna1LockLeaseTime, getLockName(thr 、 eadld)),

#### 解锁
> ![示意图](../images/75686d63559a2307.png)<br>图片文字（OCR）：protected RFutur 、 e&lt;B001ean> unlocklnner 、 Async(10ng thr 、 eadld) { return eva1L•Jr 、 iteAs n C etName Lon COdeC.INSTANCE RedisCommands.EVAL BOOLE scnpt: 》 if (redis.call( 'hexists KEYS[I], 众 RGV [ 3 ] ） ø) then KEYS[2], ARGV[I]); n 1 ； "end• 如 果 释 放 锁 的 线 程 和 已 存 在 锁 的 线 程 不 是 同 一 个 线 程 ， 回 n " 10ca1 COunter redis.call('hincrby', KEYS[I], ARGV[3], "if (counter > ø) then "redis.call( 'pexpire', KEYS [ 1 ] "return ø; "redis.call( 'del' KEYS[I]); "redis.call( publish 《 "return 1 ； "end; n 1 ． , ARGV[2]); Arr 、 ays.asList(getName(), getChanne1Name()), LockpubSub UNLOCK MESSAGE, + iMEhincrbyj±B1, 先 放 乛 次 锁 。 若 乘 刂 次 数 还 大 于 0 ， 则 证 明 当 前 钅 炎 是 重 入 锁 ， 胤 新 过 时 间 若 乘 刂 次 数 小 于 0 ， 删 除 key 并 发 布 兰 放 的 息 ， 角 苷 功 interna1LockLeaseTime, getLockName(thr 、

## 多机案例

### 理论参考来源

#### redis之父提出了Redlock算法解决这个问题

#### 官网
> ![示意图](../images/cd59fb9db182462f.png)<br>图片文字（OCR）：The RedlOCk Algorithm ln the distributed version of the algorithm we assume we have N Redis masters. Those nodes are tot ， independent, so we don't use replication or any other implicit coordination system. We already described how to acquire and release the lock safely in a single instance. We for granted that the algorithm will use this method tO acquire and release the lOCk in a single instance. ln our examples we set N=S, which a reasonable value SO we need tO run 5 Redis masters on different computers or virtual machines in 0 「 d 巳 r tO ensure th they'll 地 i 》 in a mostly independent way. ln o to acquire the 《 oc the client performs the following operations ： 3 、 lt gets the current time in milliseconds 、 lt tries to acquire the lock in the N instances sequentially, using the same key name 引 记 random value in 《 the instances. During step 2 ， when setting the bck in each instance the client uses a timeout which is small compared tO the tOt 彐 《 lOCk 彐 utO 吖 e 《 e 彐 s 巳 time in orde 「 tO acquire it. Fo 「 example if the auto-release time is 10 seconds, the timeout could 0 巳 in the ～ 5 ． 50 milliseconds range 、 This prevents the client from remaining blocked fo 「 a long time trying to talk with a Redis node which is down: if an instance is not availaöle we should try tO talk with the next instance ASAP. The client computes how much time elapsed in order to acquire the lock, by subtracting from the current time the timestamp oötained in step l. 仟 and only if the client was able tO acquire the lOCk in the majority Of the instances ()t least 3), and the tOtal time elapsed tO acquire the lOCk is less than lock validity time the lock is considered 地 be acquired. If the lock was acquired, its validity time is considered to the initial validity time minus the time ela sed S 匚 om ut 巳 0 ste 3 、

#### 具体
> ![示意图](../images/8f13497905941af7.png)<br>图片文字（OCR）：Redlock 实 现 antirez 提 出 的 redl k 篡 法 大 概 是 送 样 的 在 R is 的 分 布 式 环 中 ， 我 们 假设 有 N 个 Redis mastero 汶 些 节 白 完 全 互 相 独 ， 不 存 在 主 从 叟 制 或 者 具 他 集 群 协 调 犋 制 。 我 们 确 保 将 在 N 个 篓 例 上 便 用 与 在 Red is 单 实 例 下 相 同 方 氵 去 获 取 和 释 放 锁 。 现 在 我 们 假 设 有 5 个 Redis master%,ä, 同 时 我 们 栾 要 在 5 台 服 务 器 上 面 运 行 汶 些 Redis 实 例 ， 汶 样 保 证 他 们 不 会 同 时 都 宕 为 了 取 到 锁 ， 客 户 端 应 该 执 行 以 下 犀 作 ： · 获 取 当 前 凵 nixdÜ 间 ， 以 事 秒 为 单 位 。 · 依 次 尝 试 从 5 个 例 ， 便 相 同 的 k 巳 y 和 目 有 唯 一 性 的 value 〔 例 如 IJ 引 D ） 获 取 锁 。 当 IäRedis 求 获 取 锁 时 ， 客 户 端 应 该 设 置 一 个 网 络 连 接 和 响 应 超 时 时 间 ， 汶 个 起 时 时 间 应 该 小 于 锁 的 失 效 时 间 。 例 如 你 的 锁 自 动 失 效 时 间 为 1 0 秒 ， 则 超 时 时 间 应 该 在 5 一 50 事 秒 之 间 。 汶 样 可 以 避 免 服 务 器 端 R is 已 烃 扌 圭 控 的 情 况 下 ， 客 户 端 还 在 死 死 地 等 待 响 应 结 果 。 如 果 服 务 器 端 没 有 在 规 定 时 间 末 响 应 ， 客 户 端 应 该 尽 快 尝 试 去 另 外 一 个 R is 实 例 求 获 取 锁 。 · 客 户 端 便 用 当 前 时 间 减 去 开 始 获 取 锁 时 间 （ 步 1 记 景 的 时 间 ） 就 得 到 获 取 锁 便 雄 的 时 间 。 当 且 仅 当 从 大 多 數 （ N / 2 + 1 ， 送 里 是 彐 个 节 点 ） 的 R is 节 点 都 取 到 锁 ， 荇 目 便 用 的 间 小 于 锁 失 效 间 时 ， 锁 才 算 获 取 成 功 。 · 如 果 取 到 了 锁 ， key 的 真 正 有 效 时 间 等 于 有 效 时 间 减 去 获 取 锁 所 便 的 时 间 （ 步 3 计 篡 的 结 · 如 果 因 为 某 些 原 因 ， 获 取 锁 失 败 （ 没 有 在 至 少 N / 2 + 1 个 Redis 实 例 取 到 锁 競 者 取 锁 时 间 已 经 超 过 了 有 效 时 间 ） 。 客 户 端 应 该 在 所 有 的 R is 实 例 上 进 行 解 锁 〔 即 便 某 些 Redis 实 例 根 不 就 没 有 加 锁 成 功 ， 防 止 某 些 节 点 获 取 到 锁 但 是 客 户 端 没 有 得 到 响 应 而 导 致 接 下 来 的 一 段 时 间 不 能 被 重 新 获 取 锁 ） 。

#### 小总结
> 这个锁的算法实现了多redis实例的情况，相对于单redis节点来说，优点在于 防止了 单节点故障造成整个服务停止运行的情况且在多节点中锁的设计，及多节点同时崩溃等各种意外情况有自己独特的设计方法。
>
> Redisson 分布式锁支持 MultiLock 机制可以将多个锁合并为一个大锁，对一个大锁进行统一的申请加锁以及释放锁。
>
> 最低保证分布式锁的有效性及安全性的要求如下：
>
> 1.互斥；任何时刻只能有一个client获取锁
>
> 2.释放死锁；即使锁定资源的服务崩溃或者分区，仍然能释放锁
>
> 3.容错性；只要多数redis节点（一半以上）在使用，client就可以获取和释放锁
>
> 网上讲的基于故障转移实现的redis主从无法真正实现Redlock:
>
> 因为redis在进行主从复制时是异步完成的，比如在clientA获取锁后，主redis复制数据到从redis过程中崩溃了，导致没有复制到从redis中，然后从redis选举出一个升级为主redis,造成新的主redis没有clientA 设置的锁，这是clientB尝试获取锁，并且能够成功获取锁，导致互斥失效；

### 代码参考来源

#### https://github.com/redisson/redisson/wiki/8.-Distributed-locks-and-synchronizers

#### 2022年第8章第4小节　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1
> ![示意图](../images/7d02d583956cfbdc.png)<br>图片文字（OCR）：8 ． 4 ． 红 锁 （ Red Lock) 基 于 R is 的 山 。 n 红 鲼 舵 55 。 nR 北 L 。 匚 k 对 象 实 现 了 引 k 介 绍 的 加 锁 篡 法 ． 该 对 象 也 可 以 用 某 将 多 个 RLock 对 关 联 为 一 个 红 锁 ， 每 个 RLock 对 象 实 例 可 以 来 § 于 不 同 的 R 。 n 例 ： RLock RLock RLock 10 [ kI 10 [ k2 10 [ k3 · 10 匚 k2 “ ） , redissonInstance3 .getLOCk(" 10 匚 k3 “ ） , RedissonRedLOCk 10 匚 k = n 已 R 亡 戔 550nR 巴 0L0 匚 k （ 10 [ kI 」 同 时 加 ： lockl 1 囗 匚 k2 1 。 匚 k3 / 红 存 大 部 分 节 点 上 加 成 功 成 功 。 10 [ k ． unIO [ k （ ） ； IOCk2, 10 匚 k3 ） , 大 冢 都 知 ， 如 果 负 舀 储 存 分 布 锁 的 些 R is 节 点 宕 机 以 。 而 且 这 锁 正 好 处 于 锁 住 的 状 态 时 ， 些 锁 窨 比 现 锁 死 的 状 态 。 为 了 避 免 这 种 况 的 发 生 。 R i “ 。 n 内 部 供 了 一 个 监 控 鲼 的 音 门 狗 ， 它 的 作 用 是 在 R is n 实 例 愤 关 前 。 不 断 的 延 长 鲼 的 有 效 ： 默 认 情 况 下 。 音 门 狗 的 苣 锁 的 超 时 时 河 是 30 秒 冲 ， 也 可 以 行 指 定． Rediss 。 n 还 通 过 加 锁 的 方 氵 却 者 共 了 1 “ 0 艹 的 参 数 来 指 走 加 锁 的 时 河 。 超 过 这 个 时 河 锁 使 巨 动 解 开 了 。 RedissonRedLOCk 10 匚 k = n 已 R 亡 戔 550nR 巴 0L0 匚 k （ 10 [ kI 」 IOCk2, 10 匚 k3 ） , 给 1 。 醵 1 ， 1 k2 ， 1 囗 匚 k3 加 ， 如 果 没 有 手 动 开 的 话 ， 1 后 会 自 动 开 10 [ k ． IO 匚 k （ 12 ， ． SECONOS) / 为 加 等 待 1 “ 秒 时 闾 ， # 存 加 成 功 12 秒 后 自 动 开 IOCk.tryLOCk(IOø, 12 ， .SECONOS) 0001 已 「 5 10 《 k · 」 n10 [ k 〔 〕 ；

#### 2023年第8章第4小节　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1

- （无标题主题）　![主题图片](../images/b66469d8f6538a44.png)

#### 2023年第8章第3小节

- MultiLock多重锁
  > ![示意图](../images/b411f3070298e47d.png)<br>图片文字（OCR）：8 ． 3 ． 重 基 于 Redis 的 分 布 式 nu1tiLOCk 对 象 允 许 将 № ck 对 象 分 生 卉 苞 们 作 为 单 个 锁 处 理 。 每 个 RLock 对 象 可 能 层 于 不 同 的 Redisson 例 。 mu1tiLock 如 果 获 取 頭 溃 的 Redisson 实 例 mu1tiLoek 可 能 会 永 远 0 在 获 取 状 态 ： 为 了 睚 免 汶 种 冠 Redisson 会 护 浈 着 门 狗 ， 它 会 五 锁 有 者 Redisson 实 例 处 于 活 动 状 忑 延 长 锁 到 期 「 畦 默 认 情 况 下 ， 锁 门 狗 起 为 30 秒 ， 可 以 通 过 “ “ - 可 以 定 义 获 取 祯 期 闾 的 数 。 在 定 的 时 闾 闾 隔 百 《 锁 迮 的 紋 将 自 动 柽 放 。 № lt 让 k 对 象 的 行 为 符 合 “ Lock 规 范 。 这 意 珠 萏 只 有 锁 所 有 者 线 程 才 能 锁 它 ， 则 11 № g 莉 n 《 t 。 at “ 0 被 抛 出 。 0 则 考 虑 便 R m h 。 对 象 。 RLock 10rk1 = redissonl. getLOCk("10Ck1"); RLcck 10 （ k2 = redisson2.E9tLOCk("10Ck2"); RLock 10 [ k 《 = d 《 50n 」 ． getLock("10Ck3"); RLOck multiLoek = anyRedisson.get"u1tiLOCk(lOCk1. 10 （ k2 ， 10 亡 k3); / ／ traditional 1 k 川 eth mu1tiLOCk.10 k （ 丿 ／ or acquire lock and autonaticaliy 刂n10匚@ it a+ter 19 50 [ orß mu1tiLOCk.10Ck(10, TimeUnit.SECONOS)G / ／ 00 《 10 [ k aquisition up tO 迎 COndS / ／ änd automatically 0n10 [ k after 19 50C0 到 dS boolean res = mu1tiLOCk.tryLOCk(1ee, 13 ， TimeUnit.SECONDS); (res) { try' { } 丰 in ly { 刂 1tiLo 匚 k0m10 [ k() ；

### 案例

#### docker走起3台redis的master机器，本次设置3台master各自独立无从属关系
> docker run -p 6381:6379 --name redis-master-1 -d redis
>
> docker run -p 6382:6379 --name redis-master-2 -d redis
>
> docker run -p 6383:6379 --name redis-master-3 -d redis
>
> 执行成功见下：
>
> ![示意图](../images/6dfe71134c26f246.png)<br>图片文字（OCR）：[ root@zzyy [ root@zzyy 、 ] # docker 3 I ： 3 7 g 〔 fffa ] 〔 42s35 〔 2 1 〔 3 7 7 4 囗 4 g 3 2 〔 日 日 [ root@zzyy [ root@zzyy 、 ] # docker 3 日 2 ： 3 7 g 一 n 3 一 1 一 d redis 4 日 囗 7 7 囗 31 〔 e73 一 n 3 一 2 一 d redis ael 3 3 fb43SI 5 囗 dS4 囗 3 〔 f357 e71221 b3457 bdl ebfce2 d [ root@zzyy [ root@zzyy 、 ] # docker run 3 日 3 ： 3 7 g 2 51 a555 e23 g eec4 a57 〔 3 e 2 5 4 囗 I g 5 eS 日 4 日 2 一 n 3 一 3 一 d redis 4 31 g 5 CS 3 el 3 4 〔 g 7 7 [ root@zzyy [ root@zzyy CONTAINER ID 2 51 a555 e23 g e ael 3 3 〔 fffa 日 加 〔 日 日 [ root@zzyy docker PS IMAGE CO"•IAND docker docker docker CREATED STATUS PORTS NAMES 一 ent rypolnt. 一 ent rypolnt. 一 ent rypolnt. ago ago ago ： 3 日 2 ： 3 日 I 一 〉 537s / tcp ， 一 〉 537s / t 〔 p ， 一 〉 537s / tcp ， ： 3 日 2 ： 3 日 I ->a378/tcp ->637S/tcp ->a378/tcp

#### 进入上一步刚启动的redis容器实例
> ![示意图](../images/f5878a237f064493.png)<br>图片文字（OCR）：[ rootazyy 、 ] # docker exec ” it 一 /bin,/bash rootaf745fca6d6e /data# redi s- cli 一 p 6379 127 0 0 1 ' 6379 > keys * （ empty array) 0 127 ． O. O. 1 ． 6379 >
>
> docker exec -it redis-master-1 /bin/bash   或者 docker exec -it redis-master-1 redis-cli
>
> <br>
>
> docker exec -it redis-master-2 /bin/bash   或者 docker exec -it redis-master-2 redis-cli
>
> docker exec -it redis-master-3 /bin/bash   或者 docker exec -it redis-master-3 redis-cli

#### 建Module

- redis_redlock

#### 改POM
> *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"****xmlns:xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi:schemaLocation****="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.3.10.RELEASE</**version**><br>        <**relativePath**/> *&lt;!-- lookup parent from repository --><br>*</**parent**><br><br>    <**groupId**>com.atguigu.redis.redlock</**groupId**><br>    <**artifactId**>redis_redlock</**artifactId**><br>    <**version**>0.0.1-SNAPSHOT</**version**><br><br><br>    <**properties**><br>        <**java.version**>1.8</**java.version**><br>    </**properties**><br><br>    <**dependencies**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br><br>        <**dependency**><br>            <**groupId**>org.redisson</**groupId**><br>            <**artifactId**>redisson</**artifactId**><br>            <**version**>3.19.1</**version**><br>        </**dependency**><br><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>1.18.8</**version**><br>        </**dependency**><br>        *&lt;!--swagger--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger2</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        *&lt;!--swagger-ui--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger-ui</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.apache.commons</**groupId**><br>            <**artifactId**>commons-lang3</**artifactId**><br>            <**version**>3.4</**version**><br>            <**scope**>compile</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>cn.hutool</**groupId**><br>            <**artifactId**>hutool-all</**artifactId**><br>            <**version**>5.8.11</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-configuration-processor</**artifactId**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>    </**dependencies**>
>
> *<br>*
>
> <
>
> **build**
>
> ><br>        <
>
> **plugins**
>
> ><br>            <
>
> **plugin**
>
> ><br>                <
>
> **groupId**
>
> >org.springframework.boot</
>
> **groupId**
>
> ><br>                <
>
> **artifactId**
>
> >spring-boot-maven-plugin</
>
> **artifactId**
>
> ><br>                <
>
> **configuration**
>
> ><br>                    <
>
> **excludes**
>
> ><br>                        <
>
> **exclude**
>
> ><br>                            <
>
> **groupId**
>
> >org.springframework.boot</
>
> **groupId**
>
> ><br>                            <
>
> **artifactId**
>
> >spring-boot-configuration-processor</
>
> **artifactId**
>
> ><br>                        </
>
> **exclude**
>
> ><br>                    </
>
> **excludes**
>
> ><br>                </
>
> **configuration**
>
> ><br>            </
>
> **plugin**
>
> ><br>        </
>
> **plugins**
>
> ><br>    </
>
> **build**
>
> ><br><br></
>
> **project**
>
> >

#### 写YML
> **server.port**=**9090<br>****spring.application.name**=**redlock<br><br><br>****spring.swagger2.enabled**=**true<br><br><br>****spring.redis.database**=**0<br>****spring.redis.password**=<br>**spring.redis.timeout**=**3000<br>****spring.redis.mode**=**single<br><br>****spring.redis.pool.conn-timeout**=**3000<br>****spring.redis.pool.so-timeout**=**3000<br>****spring.redis.pool.size**=**10<br><br>****spring.redis.single.address1**=**192.168.111.185:6381<br>spring.redis.single.address2**=**192.168.111.185:6382<br>spring.redis.single.address3**=**192.168.111.185:6383**

#### 主启动
> <br>
>
> **package**com.atguigu.redis.redlock;<br><br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br><br>@SpringBootApplication<br>**public class**RedisRedlockApplication<br>{<br><br>    **public static void**main(String[] args)<br>    {<br>        SpringApplication.*run*(RedisRedlockApplication.**class**, args);<br>    }<br><br>}<br><br>

#### 业务类

- 配置

  - CacheConfiguration
    > <br>
    >
    > **package**com.atguigu.redis.redlock.config;<br><br>**import**org.apache.commons.lang3.StringUtils;<br>**import**org.redisson.Redisson;<br>**import**org.redisson.api.RedissonClient;<br>**import**org.redisson.config.*;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.boot.autoconfigure.condition.ConditionalOnClass;<br>**import**org.springframework.boot.autoconfigure.condition.ConditionalOnExpression;<br>**import**org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;<br>**import**org.springframework.boot.context.properties.EnableConfigurationProperties;<br>**import**org.springframework.context.annotation.Bean;<br>**import**org.springframework.context.annotation.Configuration;<br><br>**import**java.util.ArrayList;<br>**import**java.util.Arrays;<br>**import**java.util.List;<br><br>@Configuration<br>@EnableConfigurationProperties(RedisProperties.**class**)<br>**public class**CacheConfiguration {<br><br>    @Autowired<br>    RedisProperties **redisProperties**;<br><br>    @Bean<br>    RedissonClient redissonClient1() {<br>        Config config = **new**Config();<br>        String node = **redisProperties**.getSingle().getAddress1();<br>        node = node.startsWith(**"redis://"**) ? node : **"redis://"**+ node;<br>        SingleServerConfig serverConfig = config.useSingleServer()<br>                .setAddress(node)<br>                .setTimeout(**redisProperties**.getPool().getConnTimeout())<br>                .setConnectionPoolSize(**redisProperties**.getPool().getSize())<br>                .setConnectionMinimumIdleSize(**redisProperties**.getPool().getMinIdle());<br>        **if**(StringUtils.*isNotBlank*(**redisProperties**.getPassword())) {<br>            serverConfig.setPassword(**redisProperties**.getPassword());<br>        }<br>        **return**Redisson.*create*(config);<br>    }<br><br>    @Bean<br>    RedissonClient redissonClient2() {<br>        Config config = **new**Config();<br>        String node = **redisProperties**.getSingle().getAddress2();<br>        node = node.startsWith(**"redis://"**) ? node : **"redis://"**+ node;<br>        SingleServerConfig serverConfig = config.useSingleServer()<br>                .setAddress(node)<br>                .setTimeout(**redisProperties**.getPool().getConnTimeout())<br>                .setConnectionPoolSize(**redisProperties**.getPool().getSize())<br>                .setConnectionMinimumIdleSize(**redisProperties**.getPool().getMinIdle());<br>        **if**(StringUtils.*isNotBlank*(**redisProperties**.getPassword())) {<br>            serverConfig.setPassword(**redisProperties**.getPassword());<br>        }<br>        **return**Redisson.*create*(config);<br>    }<br><br>    @Bean<br>    RedissonClient redissonClient3() {<br>        Config config = **new**Config();<br>        String node = **redisProperties**.getSingle().getAddress3();<br>        node = node.startsWith(**"redis://"**) ? node : **"redis://"**+ node;<br>        SingleServerConfig serverConfig = config.useSingleServer()<br>                .setAddress(node)<br>                .setTimeout(**redisProperties**.getPool().getConnTimeout())<br>                .setConnectionPoolSize(**redisProperties**.getPool().getSize())<br>                .setConnectionMinimumIdleSize(**redisProperties**.getPool().getMinIdle());<br>        **if**(StringUtils.*isNotBlank*(**redisProperties**.getPassword())) {<br>            serverConfig.setPassword(**redisProperties**.getPassword());<br>        }<br>        **return**Redisson.*create*(config);<br>    }<br><br><br>    */**<br>     ***单机<br>*******@return<br>*****/<br>    /*@Bean<br>    public Redisson redisson()<br>    {<br>        Config config = new Config();<br><br>        config.useSingleServer().setAddress("redis://192.168.111.147:6379").setDatabase(0);<br><br>        return (Redisson) Redisson.create(config);<br>    }*/<br><br>*}<br><br>

  - RedisPoolProperties
    > <br>
    >
    > **package**com.atguigu.redis.redlock.config;<br><br>**import**lombok.Data;<br><br>@Data<br>**public class**RedisPoolProperties {<br><br>    **private int****maxIdle**;<br><br>    **private int****minIdle**;<br><br>    **private int****maxActive**;<br><br>    **private int****maxWait**;<br><br>    **private int****connTimeout**;<br><br>    **private int****soTimeout**;<br><br>    */**<br>     ***池大小<br>***/<br>***private  int****size**;<br><br>}

  - RedisProperties
    > <br>
    >
    > **package**com.atguigu.redis.redlock.config;<br><br>**import**lombok.Data;<br>**import**lombok.ToString;<br>**import**org.springframework.boot.context.properties.ConfigurationProperties;<br><br>@ConfigurationProperties(prefix = **"spring.redis"**, ignoreUnknownFields = **false**)<br>@Data<br>**public class**RedisProperties {<br><br>    **private int****database**;<br><br>    */**<br>     ***等待节点回复命令的时间。该时间从命令发送成功时开始计时<br>***/<br>***private int****timeout**;<br><br>    **private**String **password**;<br><br>    **private**String **mode**;<br><br>    */**<br>     ***池配置<br>***/<br>***private**RedisPoolProperties **pool**;<br><br>    */**<br>     ***单机信息配置<br>***/<br>***private**RedisSingleProperties **single**;<br><br><br>}<br><br>

  - RedisSingleProperties
    > <br>
    >
    > **package**com.atguigu.redis.redlock.config;<br><br>**import**lombok.Data;<br><br>@Data<br>**public class**RedisSingleProperties {<br>    **private**String **address1**;<br>    **private**String **address2**;<br>    **private**String **address3**;<br>}

- controller
  > **package**com.atguigu.redis.redlock.controller;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.redisson.Redisson;<br>**import**org.redisson.RedissonMultiLock;<br>**import**org.redisson.RedissonRedLock;<br>**import**org.redisson.api.RLock;<br>**import**org.redisson.api.RedissonClient;<br>**import**org.redisson.config.Config;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.boot.autoconfigure.data.redis.RedisProperties;<br>**import**org.springframework.web.bind.annotation.GetMapping;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>@RestController<br>@Slf4j<br>**public class**RedLockController {<br><br>    **public static final**String ***CACHE_KEY_REDLOCK***= **"ATGUIGU_REDLOCK"**;<br><br>    @Autowired<br>    RedissonClient **redissonClient1**;<br><br>    @Autowired<br>    RedissonClient **redissonClient2**;<br><br>    @Autowired<br>    RedissonClient **redissonClient3**;<br><br>    **boolean****isLockBoolean**;<br><br>    @GetMapping(value = **"/multiLock"**)<br>    **public**String getMultiLock() **throws**InterruptedException<br>    {<br>        String uuid =  IdUtil.*simpleUUID*();<br>        String uuidValue = uuid+**":"**+Thread.*currentThread*().getId();<br><br>        RLock lock1 = **redissonClient1**.getLock(***CACHE_KEY_REDLOCK***);<br>        RLock lock2 = **redissonClient2**.getLock(***CACHE_KEY_REDLOCK***);<br>        RLock lock3 = **redissonClient3**.getLock(***CACHE_KEY_REDLOCK***);<br><br>        RedissonMultiLock redLock = **new**RedissonMultiLock(lock1, lock2, lock3);<br>        redLock.lock();<br>        **try<br>**{<br>            System.***out***.println(uuidValue+**"****\t****"**+**"---come in biz multiLock"**);<br>            **try**{ TimeUnit.***SECONDS***.sleep(30); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>            System.***out***.println(uuidValue+**"****\t****"**+**"---task is over multiLock"**);<br>        } **catch**(Exception e) {<br>            e.printStackTrace();<br>            ***log***.error(**"multiLock exception "**,e);<br>        } **finally**{<br>            redLock.unlock();<br>            ***log***.info(**"****释放分布式锁成功****key:{}"**, ***CACHE_KEY_REDLOCK***);<br>        }<br><br>        **return****"multiLock task is over  "**+uuidValue;<br>    }<br><br>}<br><br>

#### 测试

- http://localhost:9090/multilock

- 命令

  - ttl ATGUIGU_REDLOCK

  - HGETALL ATGUIGU_REDLOCK

  - shutdown

  - docker start redis-master-1

  - docker exec -it redis-master-1 redis-cli

- 结论
  > ![示意图](../images/a1f40f9f12840797.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > keys （ empty array) 127 0 0 1 ' 6379 > keys 1 ） " ATGUIGU_REDLOCK" 127 ． O. O. 1 ： 6379 > type ATGU IGU REDLOCK hash 127 1 ） 2 ） 127 0 0 1 ． 6379 > HGETALL ATGUIGU REDLOCK " 9a58f830 一 f7d7- 46e1 一 b434 ba6e75872e2b 39 " 0 0 1 6379 >

## Redis的缓存过期淘汰策略

### 粉丝反馈的面试题

####  生产上你们的redis内存设置多少?

#### 如何配置、修改redis的内存大小

#### 如果内存满了你怎么办

#### redis清理内存的方式？定期删除和惰性删除了解过吗

#### redis缓存淘汰策略有哪些？分别是什么？你用那个？

#### redis的LRU了解过吗？请手写LRU

- 算法手写code见阳哥大厂第3季视频
  > ![示意图](../images/ea058fbeb8fc7462.png)<br>图片文字（OCR）：。 ' 硅 谷 」 ava 大 厂 面 试 题 第 3 季 跳 槽 必 刷 题 目 + 必 扫 技 术 盲 点 （ 周 阳 主 讲 ） 〔 刃 39 万 〔 ] 7898 2020 一 10 一 20 11 ： 1 省 硅 尚 硅 谷 发 消 息 就 业 规 划 、 简 历 模 板 、 毕 业 设 计 ， 加 小 谷 姐 姐 0 为 TA3f 电 + 关 注 127 ℃ 万 0 0 过 00 到 0 过 到 到 还 弹 幕 列 表 视 频 选 集 P61 一 redis 分 布 式 锁 总 结 回 顾 P62 61 redis 内 存 调 整 默 认 查 看 P63 62 一 redis 打 满 内 存 00M P64 63 一 redis 内 存 淘 汰 策 巾 P65 」 ru 算 法 简 介 自 动 连 播 ℃ ） P66 P67 P68 P69 65 」 ru 的 思 想 66 一 巧 用 Lin d 卜 ashMap 完 成 《 藍 法 67 一 手 后 LRIJ 一 上 68 一 手 后 LRIJ 一 下 05 ： 27 10 ： 28 03 还 9 19 ： 30 06 ： 55 07 ： 50 1 5 0 07 ： 10

#### lru和lfu算法的区别是什么

- （无标题主题）　![主题图片](../images/06437a4ed095a593.png)

#### 。。。。。。

### Redis内存满了怎么办

#### redis默认内存多少？在哪里查看?如何设置修改?

- 查看Redis最大占用内存
  > ![示意图](../images/fc2a99e3631d7d6e.png)<br>图片文字（OCR）：I 囗 g I 囗 7 囗 I 囗 71 I 囗 7 2 I 囗 7 3 I 囗 7 4 I 囗 7 5 I 囗 7 I 囗 7 7 I 囗 7 日 I 囗 7 g I 囗 日 囗 I 囗 日 I I 囗 日 2 I 囗 日 3 I 囗 日 4 I 囗 日 5 I 囗 日 I 囗 日 7 I 囗 日 日 I 囗 日 g I 囗 g 囗 I 囗 g I I 囗 g 2 I 囗 g 3 I 囗 g 4 I 囗 g 5 Set a memory usage limit tO the specified amount of bytes. When the memory limit is reached Redis will t ry tO remove keys according tO the eviction policy selected (see maxmemory- policy 〕 ． If Redis can t remove keys according tO the policy ， 0 r if the policy Redis will start tO reply with e r ro rs tO commands tO nOeVlCtlOn that would u S e more memory ， like SET ， LPUSH ， and S 0 on ， and will continue tO reply tO read- only commands like GET. This option is usually useful when using Redis as an LRU 0 r LFU cache ， 0 r tO set a hard memory limit for an instance (using the noeviction policy 〕 ． WARNING. If you have replicas attached tO an instance with maxmemory on ， the size Of the output buffers needed tO feed the replicas a re subtracted from the used memory count ， S 0 that network problems / resyncs will not trigger a IOOP where keys a re evicted ， and in turn the output buffer Of replicas full with DELS Of keys evicted triggering the deletion Of more keys ， and S 0 forth until the database completely emptied. ln short. if you have replicas attached it is suggested that you set a lower limit for maxmemory S 0 that there is some free R 斛 1 on the system for replica output buffers (but this not needed if the policy 《 noeviction ). maxmemory 〈 ytes>
  >
  > | 打开redis配置文件，设置maxmemory参数，maxmemory是bytes字节类型，注意转换。 |
  > | --- |

- redis默认内存多少可以用？

  - （无标题主题）　![主题图片](../images/c3906f6f19409670.png)

  - 注意，在 64bit 系统下，maxmemory 设置为 0 表示不限制 Redis 内存使用

- 一般生产上你如何配置？

  - 一般推荐Redis设置内存为最大物理内存的四分之三

- 如何修改redis内存设置

  - 通过修改文件配置
    > <br>
    >
    > ![示意图](../images/af6166336cb4e190.png)<br>图片文字（OCR）：I n short if yo u have replicas attached it is suggested that yo u set a lower # limit for maxmemo ry SO that there is some f ree RAM 0 n the system for repli ca # output buffers （ but this is not needed if the policy is ， noeviction' ） ． maxmemo r &lt;b teS> maxmemo ry 104857600 OW Redi s will select what tO remove when maxmemo ry # is reached. YO u can select one from the following behaviors

  - 通过命令修改
    > ![示意图](../images/0f70cf632010aab8.png)<br>图片文字（OCR）：O. O. 1 ： 6379 > config set maxmemo ry 104857600 127 ． OK O O. 1 ' 6379 > config get maxmemo ry 127 ． 1 ） " maxmemo 2 ） " 104857600 "

- 什么命令查看redis内存使用情况?

  - info memory

  - config get maxmemory

#### 真要打满了会怎么样？<br>如果Redis内存使用超出了设置的最大值会怎样？

- 改改配置，故意把最大值设为1个byte试试
  > ![示意图](../images/02c45f7bcb5ff219.png)<br>图片文字（OCR）：I n short if yo u have replicas attached # limit for maxmemo ry SO that there is some # output buffers （ but this is not needed if it is suggested that yo u set a lower f ree RAM 0 n the system for repli ca the policy is ， noeviction' ） ． åaxmemo ry 1 # is reached. hOW Redi s will select what tO remove when maxmemo ry YO u can select one from the following behaviors.
  >
  > ![示意图](../images/52806cd930a98dd0.png)<br>图片文字（OCR）：12 1 ） " maxmemo ry" 1g get maxmemo ry 2 ） " 1 " error) 127 ． O O 00 卜 1 command not allowed when used memo ry > 1 ． 6379 > ， maxmemo ry ，

#### 结论

- 设置了maxmemory的选项，假如redis内存使用达到上限

- 没有加上过期时间就会导致数据写满maxmemory<br>为了避免类似情况，引出下一章内存淘汰策略

### 往redis里写的数据是怎么没了的?它如何删除的？

#### redis过期键的删除策略
> 如果一个键是过期的，那它到了过期时间之后是不是马上就从内存中被被删除呢？？
>
> 如果回答yes，立即删除，你自己走还是面试官送你走？
>
> 如果不是，那过期后到底什么时候被删除呢？？是个什么操作？

#### 三种不同的删除策略

- 立即删除
  > Redis不可能时时刻刻遍历所有被设置了生存时间的key，来检测数据是否已经到达过期时间，然后对它进行删除。
  >
  > 立即删除能保证内存中数据的最大新鲜度，因为它保证过期键值会在过期后马上被删除，其所占用的内存也会随之释放。但是立即删除对cpu是最不友好的。因为删除操作会占用cpu的时间，如果刚好碰上了cpu很忙的时候，比如正在做交集或排序等计算的时候，就会给cpu造成额外的压力，让CPU心累，时时需要删除，忙死。。。。。。。
  >
  > 这会产生大量的性能消耗，同时也会影响数据的读取操作。

  - 总结：对CPU不友好，用处理器性能换取存储空间 （拿时间换空间）

- 惰性删除
  > 数据到达过期时间，不做处理。等下次访问该数据时，
  >
  > 如果未过期，返回数据 ；
  >
  > 发现已过期，删除，返回不存在。
  >
  > 惰性删除策略的缺点是，它对内存是最不友好的。
  >
  > 如果一个键已经过期，而这个键又仍然保留在redis中，那么只要这个过期键不被删除，它所占用的内存就不会释放。
  >
  > 在使用惰性删除策略时，如果数据库中有非常多的过期键，而这些过期键又恰好没有被访问到的话，那么它们也许永远也不会被删除(除非用户手动执行FLUSHDB)，我们甚至可以将这种情况看作是一种内存泄漏–无用的垃圾数据占用了大量的内存，而服务器却不会自己去释放它们，这对于运行状态非常依赖于内存的Redis服务器来说,肯定不是一个好消息

  - 总结：对memory不友好，用存储空间换取处理器性能（拿空间换时间）

  - 开启憜性淘汰，lazyfree-lazy-eviction=yes

- 上面两种方案都走极端

  - 定期删除
    > 定期删除策略是前两种策略的折中：
    >
    > 定期删除策略每隔一段时间执行一次删除过期键操作并通过限制删除操作执行时长和频率来减少删除操作对CPU时间的影响。
    >
    > | 周期性轮询redis库中的时效性数据，采用随机抽取的策略，利用过期数据占比的方式控制删除频度 特点1：CPU性能占用设置有峰值，检测频度可自定义设置 特点2：内存压力不是很大，长期占用内存的冷数据会被持续清理 总结：周期性抽查存储空间 （随机抽查，重点抽查） |
    > | --- |
    >
    > **举例：**
    >
    > | redis默认每隔100ms检查是否有过期的key，有过期key则删除。注意：redis不是每隔100ms将所有的key检查一次而是随机抽取进行检查(如果每隔100ms,全部key进行检查，redis直接进去ICU)。因此，如果只采用定期删除策略，会导致很多key到时间没有删除。 |
    > | --- |
    >
    > 定期删除策略的难点是确定删除操作执行的时长和频率：如果删除操作执行得太频繁或者执行的时间太长，定期删除策略就会退化成立即删除策略，以至于将CPU时间过多地消耗在删除过期键上面。如果删除操作执行得太少，或者执行的时间太短，定期删除策略又会和惰性删除束略一样，出现浪费内存的情况。因此，如果采用定期删除策略的话，服务器必须根据情况，合理地设置删除操作的执行时长和执行频率。

    - 定期抽样key，判断是否过期

    - 漏网之鱼

#### 上述步骤都过堂了，还有漏洞吗?
> 1 定期删除时，从来没有被抽查到
>
> 2 惰性删除时，也从来没有被点中使用过
>
> 上述两个步骤======>  大量过期的key堆积在内存中，导致redis内存空间紧张或者很快耗尽
>
> 必须要有一个更好的兜底方案......

#### redis缓存淘汰策略登场。。。。。。O(∩_∩)O哈哈~

### redis缓存淘汰策略

#### redis配置文件
> 【MEMORY MANAGEMENT】
>
> ![示意图](../images/c03dd35a97e74a3b.png)<br>图片文字（OCR）：I 囗 g I 囗 g 7 I 囗 g 日 I I 囗 囗 I I 囗 I I I 囗 2 I I 囗 3 I I 囗 4 I I 囗 5 I I 囗 I I 囗 日 I I 囗 g I I I 囗 1112 1113 1114 1115 1115 1117 I I I 日 I I I g 112 囗 1121 112 112 112 4 MAKMEMORY POLICY. ho Redis will select what tO remove when maxmemory is reached. You can select one from the following behaviors VI 〔 USlng apprOXlma y eyS 诩 1 S allkeys- ru 一 〉 Evict any key using approximated LRU. volatile—lfu 一 〉 Evict using approximated LFU ， only keys with an expire set. allkeys- lfu 一 〉 Evict any key using approximated LFU. volatile—random 一 〉 Remove a random key having an expire set. allkeys- random 一 〉 Remove a random key ， any key. volatile—ttl 一 〉 Remove the key with the nea rest expire time (minor TTL 〕 LRU means Least Recently Used LFU means Least Frequently Used 80th LRU ， LFU and volatile—ttl are implemented using approximated randomized algorithms Note: with any of the above poli 〔 ies ， when there are n 0 suitable keys for 〔 ， a n more memory. These are usually commands that create n ew keys ， add data 0 r modify existing keys. A few examples a re ： SET ， INCR ， HSET ， LPUSH ， SUNIONSTORE ， SORT (due to the STORE argument 〕 ， and EXEC 〔 if the t ransaction includes any command that requires memory 〕 ． The default

#### lru和lfu算法的区别是什么
> ![示意图](../images/4e10963322ff3df0.png)<br>图片文字（OCR）：1108 # LRU means Least Recently Used 1109 # LFU means Least FrequentIy Used
>
> **区别**
>
> LRU：最近最少使用页面置换算法，淘汰最长时间未被使用的页面，看页面最后一次被使用到发生调度的时间长短，首先淘汰最长时间未被使用的页面。
>
> LFU：最近最不常用页面置换算法，淘汰一定时期内被访问次数最少的页，看一定时间段内页面被使用的频率，淘汰一定时期内被访问次数最少的页
>
> **举个栗子**
>
> 某次时期Time为10分钟,如果每分钟进行一次调页,主存块为3,若所需页面走向为2 1 2 1 2 3 4
>
> 假设到页面4时会发生缺页中断
>
> 若按LRU算法,应换页面1(1页面最久未被使用)，但按LFU算法应换页面3(十分钟内,页面3只使用了一次)
>
> 可见LRU关键是看页面最后一次被使用到发生调度的时间长短,而LFU关键是看一定时间段内页面被使用的频率!

#### 有哪些(redis7版本)

- noeviction: 不会驱逐任何key，表示即使内存达到上限也不进行置换，所有能引起内存增加的命令都会返回error

- allkeys-lru: 对所有key使用LRU算法进行删除，优先删除掉最近最不经常使用的key，用以保存新数据

- volatile-lru: 对所有设置了过期时间的key使用LRU算法进行删除

- allkeys-random: 对所有key随机删除

- volatile-random: 对所有设置了过期时间的key随机删除

- volatile-ttl: 删除马上要过期的key

- allkeys-lfu: 对所有key使用LFU算法进行删除

- volatile-lfu: 对所有设置了过期时间的key使用LFU算法进行删除

#### 上面总结

- 2 * 4 得8

- 2个维度

  - 过期键中筛选

  - 所有键中筛选

- 4个方面

  - LRU

  - LFU

  - random

  - ttl

- 8个选项

#### 你平时用哪一种
> ![示意图](../images/bf6196305ac28200.png)<br>图片文字（OCR）：在 所 有 的 key 都 是 最 近 最 经 常 使 ， 那 么 就 需 要 选 择 allkeys-lru 进 行 置 换 最 近 最 不 经 堂 使 用 的 key, 如 果 你 不 确 定 使 用 哪 种 策 略 ， 那 么 准 荐 使 用 allkeys-lru 如 果 所 有 的 key 的 访 问 概 率 都 是 差 不 多 的 ， 那 么 可 以 选 allkeys-random 策 略 去 置 数 据 如 果 对 数 据 有 足 够 的 了 解 ， 能 够 为 key 指 定 hint （通 过 expire/ttl 指 定） ， 那 么 可 以 选 择 volati le-ttl 进 行 置 换

#### 如何配置、修改

- 直接用config命令

- 直接redis.conf配置文件

### redis缓存淘汰策略配置性能建议

#### 避免存储bigkey

#### 开启憜性淘汰，lazyfree-lazy-eviction=yes

