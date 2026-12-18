# BigKey

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / BigKey

> [返回总目录](../README.md) · [返回分支](README.md)


## 面试题

### 阿里广告平台，海量数据里查询某一固定前缀的key

### 小红书，你如何生产上限制keys */flushdb/flushall等危险命令以防止误删误用？

### 美团，MEMORY USAGE 命令你用过吗？

### BigKey问题，多大算big？你如何发现？如何删除？如何处理？

### BigKey你做过调优吗？惰性释放lazyfree了解过吗?

### Morekey问题，生产上redis数据库有1000W记录，你如何遍历？key *可以吗?

### ......

## MoreKey案例

### 大批量往redis里面插入2000W测试数据key

#### Linux Bash下面执行，插入100W
> ![示意图](../images/5522ec2293e4d85f.png)<br>图片文字（OCR）：[ rootazyy 、 ] # fO 以 （ i=l; i < ： 100 * 10000 ； i++) ） ； dO echO "set k$i v$i" > > /tmp/redisTest. txt done; [ rootazyy 、 ] #
>
> # 生成100W条redis批量设置kv的语句(key=kn,value=vn)写入到/tmp目录下的redisTest.txt文件中
>
> <br>
>
> for((i=1;i<=100*10000;i++)); do echo "set k$i v$i" >> /tmp/redisTest.txt ;done;

#### 通过redis提供的管道--pipe命令插入100W大批量数据
> 结合自己机器的地址：
>
> cat /tmp/redisTest.txt | /opt/redis-7.0.0/src/redis-cli -h 127.0.0.1 -p 6379 -a 111111 --pipe
>
> 多出来的5条，是之前阳哥自己的其它测试数据 ，参考阳哥机器硬件，100w数据插入redis花费5.8秒左右
>
> ![示意图](../images/780a9dd385dd96e6.png)<br>图片文字（OCR）：[ rootazyy 、 ] # cat tm redisTest. txt 0 Warning: Using a password with AII data transferred. Waiting for the last Last reply received from se rve r. errors: 0 ， replies: 1000000 [ rootazyy 、 ] # [ rootazyy 、 ] # redis- cli 一 a 111111 dbsize Warn1ng: US1ng a passwo （ lnteger) 1000005 [ rootazyy 、 ] # t redis- 7 ． 0 ． 0 S rc redis- cli command line optlon reply. command optlon 一 h 127 ． 0 ． 0 ． 1 6379 一 a 111111 interface may not be safe. interface may not be safe.

### 某快递巨头真实生产案例新闻

#### 新闻
> ![示意图](../images/4eb9391dc4f18f3d.png)<br>图片文字（OCR）：近 全 事 古 《 发 啊 ： 前 几 天 片 生 了 顺 级 运 工 程 师 的 库 事 # 危 命 令 数 某 公 0 损 400 万 什 么 样 的 Red 卜 令 苜 如 此 力 》 造 成 娟 此 大 的 损 实 ？ 興 体 消 息 如 下 ： 今 天 又 看 到 了 PHP 工 程 加 在 线 执 行 了 Red 卜 庭云头条报@》 公 司 技 术 部 发 生 2 起 本 度 PO 级 大 事 故 》 造 成 公 司 金 损 400 万 ， 原 因 虹 下 彐 于 PHP 工 程 直 作 上 线 r 丽 圄 执 行 wxdb （ 此 处 省 ） cf8 @这样的命令 ， 导 致 r is 锁 《 0 导 致 CP 」 飙 升 ， 引 起 》 斤 支 何 钅 蕊 蔗 卡 住 。 等 十 几 秒 孬 中 后 。 所 有 的 情 求 流 景 全 部 挤 压 到 了 rds 数 库 中 。 使 数 《 库 产 生 了 雪 崩 效 应 。 发 生 了 故 厙 宕 租 事 件 · 该 公 到 示 ， 妊 再 犯 类 似 事 故 。 将 0 壁 开 蛑 。 表 示 之 后 芸 i 步 收 回 运 唯 部 吾 顶 仅 限 。 新 壳 这 个 消 息 舌 ， 我 心 又 一 惊 ， 为 什 么 这 么 级 的 问 还 在 犯 ？ 为 什 丿 上 的 危 鑰 霏 今 没 有 被 禁 用 ？ 这 事 件 报 洹 出 家 真 是 宽 得 很 低 级 且 不 说 是 哪 家 公 0 ， 发 生 样 的 事 蘸 ， 不 管 是 大 公 0 还 是 小 公 0 ， 我 觉 得 都 不 应 该 ， 相 关 负 两 人 应 该 引 省 葬 瞑 ！ 对 R is 秸 微 点 使 经 箍 的 人 都 知 启 苤 戋 上 是 不 能 执 行 keys 生 相 关 品 令 的 》 虽 其 瑚 匹 配 功 能 便 总 非 常 方 住 也 很 虽 大 ， 在 小 数 倨 量 情 况 下 硬 用 没 什 么 问 题 ， 数 哐 0 大 导 数 Redis 锁 0 及 CPIJ 飙 升 ， 在 扌 产 环 境 建 议 孥 或 砉 重 0 名 ！

#### keys * 你试试100W花费多少秒遍历查询
> ![示意图](../images/218f2e62b06e836a.png)<br>图片文字（OCR）：" k218692 " 999994 ） " k93231 " 999995 ） " k438007 " 999996 ） " k748852 " 999997 ） " k71631 " 999998 ） " k190349 " 999999 " k186636 " 1000000 ） 33 ． 66S 127 ． 0 ． 0 ． 1 6379 > （ lnteger) 1000000 127 ． 0 ． 0 ． 七![示意图](../images/a9d861f931918d84.png)<br>图片文字（OCR）：" k518434 " 999992 ） " k758479 " 999993 ） " k231115 " 999994 ） " k218692 " 999995 ） " k93231 " 999996 ） " k438007 " 999997 ） " k748852 " 999998 ） " k71631 " 999999 ） " k190349 " 1000000 " k186636 " 1000001 ） 127 ． 0 ． 0 ． 七 6379 > FLUSHDB 2 ． 16S 〕 七 6379 > keys * 127 ． 0 ． 0 ． （ empty array) 0 127 ． 0 ． 0 ． 1 ： 6379 >
>
> key * 这个指令有致命的弊端，在实际环境中最好不要使用
>
> ![示意图](../images/d68071281523a89b.png)<br>图片文字（OCR）：汶 个 指 令 没 有 酣 s limit 参 数 ， 是 要 一 次 性 吐 出 所 有 满 足 条 亻 牛 的 key, 白 于 redis 是 单 线 程 的 ， 其 所 有 操 作 都 是 原 子 的 ， 而 keys 算 法 是 历 算 法 ， 复 杂 是 O(n), 如 果 实 例 中 有 干 万 级 以 上 的 key, 汶 个 指 令 就 会 导 致 Redis 服 务 卡 顿 ， 所 有 读 写 Redis 的 其 它 的 指 令 都 会 被 延 后 甚 至 会 超 时 报 谄 ， 可 能 会 引 起 缓 存 雪 崩 甚 至 数 据 库 宕 机 。

#### 生产上限制keys */flushdb/flushall等危险命令以防止误删误用？

- 通过配置设置禁用这些命令，redis.conf在SECURITY这一项中
  > ![示意图](../images/2d50534bb93072ed.png)<br>图片文字（OCR）：# lt is alSO possible tO completely kill a command by renaming it intO 1040 # an empty strmg: 1041 1042 # rename- command CONFIG 1043 # rename- command keys 1044 rename- command flushdb 1045 rename- command FLUSHALL 1046 1047 # Please note that changing the name Of commands that a re logged intO the 1048 # AOF file 0 r transmitted tO replicas may cause problems. 1049 1050
  >
  > <br>
  >
  > ![示意图](../images/80621b24335dcc1e.png)<br>图片文字（OCR）：七 6379 > keys * 127 ． 0 ． 0 ． ERR unknown command （ error) 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > flushdb ERR unknown command （ error) 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > flushall ERR unknown command （ error) 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > keys' ， with args beginning with: ' flushdb' ' flushall' with args beginning with: with args beginning with:

### 不用keys *避免卡顿，那该用什么

#### scan命令登场

- https://redis.io/commands/scan/

- https://redis.com.cn/commands/scan.html

- 一句话，类似mysql limit的但不完全相同

#### Scan 命令用于迭代数据库中的数据库键

- 语法
  > ![示意图](../images/b54431d5dac5e81d.png)<br>图片文字（OCR）：SCAN cursor [MATCH pattern] [COUNT count] 基 于 游 标 的 迭 代 器 ， 需 要 基 于 上 一 次 的 游 标 延 续 之 前 的 迭 代 过 程 以 0 作 为 游 标 开 始 一 次 新 的 迭 代 ， 直 到 命 令 返 回 游 标 0 完 成 一 次 遍 历 不 保 证 每 次 执 行 都 返 回 某 个 给 定 数 量 的 元 素 ， 支 持 模 糊 查 询 一 次 返 回 的 数 量 不 可 控 ， 只 能 是 大 概 率 符 合 co u n t 参 数

- 特点
  > ![示意图](../images/3115c7f526fcbc84.png)<br>图片文字（OCR）：语 法 redis Scan 命 台 基 事 浯 法 如 下 ： 5 〔 层 N 匚 」 「 SO 「 [ ÅT 〔 pattern] LCOLINT ![示意图](../images/73c27a78dc3b0356.png)<br>图片文字（OCR）：CLlrSOr _ 《 小 ： pattern - 匹 配 的 ： count 一 从 数 窦 多 少 元 · 认 值 大 10 。
  >
  > SCAN 命令是一个基于游标的迭代器，每次被调用之后， 都会向用户返回一个新的游标， 用户在下次迭代时需要使用这个新游标作为 SCAN 命令的游标参数， 以此来延续之前的迭代过程。
  >
  > SCAN 返回一个包含两个元素的数组，
  >
  > 第一个元素是用于进行下一次迭代的新游标，
  >
  > 第二个元素则是一个数组， 这个数组中包含了所有被迭代的元素。如果新游标返回零表示迭代已结束。
  >
  > SCAN的遍历顺序
  >
  > 非常特别，它不是从第一维数组的第零位一直遍历到末尾，而是采用了高位进位加法来遍历。之所以使用这样特殊的方式进行遍历，是考虑到字典的扩容和缩容时避免槽位的遍历重复和遗漏。

- 使用
  > ![示意图](../images/f0f6880e613b981b.png)<br>图片文字（OCR）：5 〔 层 N 匚 」 「 SO 「 [ ÅT 〔 pattern] LCOLINT CLlrSOr _ 《 小 ： pattern - 匹 配 的 ： count 一 从 数 窦 多 少 元 · 认 值 大 10 。 4 6 7 8 13 11 12 13 14 15 ． 3 ． ． 1 ： 537g > keys 127 1 ） "db number" 2 ） "keyl" 引 "myKey" 12 7 ． 3 ． ． 1 ： 537g > SC n 3 MATCH 1 ） 2 ） 1 ） "db number" 12 7 ． 3 ． ． 1 ： 537g > SC n 2 MATCH 2 ） 1 ） "myKey" 12 7 ． 3 ． ． 1 ： 537g > SC n 1 MATCH 2 ） 1 ） "keyl" 12 7 ． 3 ． ． 1 ： 537g > SC n 3 MATCH 2 ） (empty list 0 r set ） COUNT 1 COUNT 1 COUNT 1 COUNT 1

## BigKey案例

### 多大算Big

#### 参考《阿里云Redis开发规范》
> ![示意图](../images/2d18d48471b5c44e.png)<br>图片文字（OCR）：原 文 （ 强 制 〕 。 拒 绝 bigkey 〔 防 止 网 卡 流 量 、 查 讠 劬 string 类 型 控 制 在 IOKB 以 内 ， hash 、 list 、 set 、 zset 元 素 个 数 不 要 超 过 5000 。 反 例 ： 一 个 包 含 200 万 个 元 素 的 巧 st 。 非 字 符 串 fibigkey, 不 要 使 用 d 引 删 除 ， 使 用 hscan 、 sscam zscan 方 式 渐 进 式 删 除 ， 同 时 要 注 意 防 止 bigkey 过 期 时 间 自 动 删 除 问 题 （ 例 如 一 个 200 万 的 zset 设 置 1 小 时 过 期 ， 会 触 发 d el 操 作 ， 造 成 阻 塞 ， 而 且 该 操 作 不 会 出 现 在 查 讠 旬 中 0 ate ncy 可 查〕L

#### string和二级结构

- string是value，最大512MB但是≥10KB就是bigkey

- list、hash、set和zset，个数超过5000就是bigkey

  - 疑问？？？

    - list

      - （无标题主题）　![主题图片](../images/b0b71be925b0e9a9.png)

    - hash

      - （无标题主题）　![主题图片](../images/ceba4aa6779dde8c.png)

    - set

      - （无标题主题）　![主题图片](../images/1d49e18f7c956225.png)

    - 。。。。。。

### 哪些危害

#### 内存不均，集群迁移困难

#### 超时删除，大key删除作梗

#### 网络流量阻塞

### 如何产生

#### 社交类

- 王心凌粉丝列表，典型案例粉丝逐步递增

#### 汇总统计

- 某个报表，月日年经年累月的积累

### 如何发现

#### redis-cli --bigkeys
> **好处，见最下面总结**
>
> 给出每种数据结构Top 1 bigkey，同时给出每种数据类型的键值个数+平均大小
>
> **不足**
>
> 想查询大于10kb的所有key，--bigkeys参数就无能为力了，需要用到memory usage来计算每个键值的字节数
>
> redis-cli --bigkeys -a 111111
>
> | redis-cli -h 127.0.0.1 -p 6379 -a 111111 --bigkeys |
> | --- |
> | 每隔 100 条 scan 指令就会休眠 0.1s，ops 就不会剧烈抬升，但是扫描的时间会变长redis-cli -h 127.0.0.1 -p 7001 –-bigkeys -i 0.1 |
>
> ![示意图](../images/c26607fa9b9cfce0.png)<br>图片文字（OCR）：# Scanning the entire keyspace tO find biggest keys as well as # average sizes per key type. You can use 一 i 0 ． 1 tO sleep 0 ． 1 sec # per 100 SCAN commands （ not usually needed) 。 [ 00 ． 00 Biggest list found so far [ 00 ． 00 Biggest string found SO far [ 00 ． 00 Biggest string found SO far summa ry Sampled 4 keys in the keyspace! "list"' with 5 items " k2 冖 with 2 bytes " k3 冖 with 66 bytes Total key length in bytes is 10 （ avg len 2 ． 50 ） list found " list" has 5 items B1ggest Biggest string found " k3 灬 has 66 bytes 1 lists with 5 items （ 25 ． 00 ％ Of keys, avg size 5 ． 00 ） 0 hashs with 0 fields （ 00 ． 00 ％ Of keys, avg size 0 ． 00 ） 3 strings with 70 bytes （ 75 ． 00 ％ Of keys, avg size 23 ． 33 ） 0 st reams with 0 ent ries （ 00 ． 00 ％ Of keys, avg size 0 ． 00 ） 0 sets with 0 membe rs （ 00 ． 00 ％ Of keys, avg size 0 ． 00 ） 0 zsets with 0 membe rs （ 00 ． 00 ％ Of keys, avg size 0 ． 00 ） [ rootazyy 、 ] #

#### MEMORY USAGE 键

- 计算每个键值的字节数
  > ![示意图](../images/f43848ac7f82cdc0.png)<br>图片文字（OCR）：MEMORY USAGE key [SAMPLES count] MEMORY IJSAGE#+± 出 一 个 ” 和 它 的 值 在 RAM 中 所 占 的 字 节 数 。 返 回 的 结 果 是 Y 的 值 以 及 为 管 理 该 分 配 的 内 存 总 字 节 数 。 其 中 c 囗 皿 t 表 亍 抽 样 的 元 素 个 对 于 嵌 套 数 庭 类 型 ， 可 以 便 选 顶 SAMPLES 数 ， 默 认 值 为 5 。 当 要 抽 样 所 有 元 素 时 ， 便 用 SAMPLES 0 语 法 redis MEMORY USAGE 、 命 令 基 〕 吾 氵 去 如 下 redis 127 ． 0 ． 0 ． 1 ： 6379 〉 斟 ℃ 尺 Y LISAGE y CSAMPLES count]

- 官网

  - https://redis.com.cn/commands/memory-usage.html

### 如何删除

#### 参考《阿里云Redis开发规范》
> ![示意图](../images/2d18d48471b5c44e.png)<br>图片文字（OCR）：原 文 （ 强 制 〕 。 拒 绝 bigkey 〔 防 止 网 卡 流 量 、 查 讠 劬 string 类 型 控 制 在 IOKB 以 内 ， hash 、 list 、 set 、 zset 元 素 个 数 不 要 超 过 5000 。 反 例 ： 一 个 包 含 200 万 个 元 素 的 巧 st 。 非 字 符 串 fibigkey, 不 要 使 用 d 引 删 除 ， 使 用 hscan 、 sscam zscan 方 式 渐 进 式 删 除 ， 同 时 要 注 意 防 止 bigkey 过 期 时 间 自 动 删 除 问 题 （ 例 如 一 个 200 万 的 zset 设 置 1 小 时 过 期 ， 会 触 发 d el 操 作 ， 造 成 阻 塞 ， 而 且 该 操 作 不 会 出 现 在 查 讠 旬 中 0 ate ncy 可 查〕L

#### 官网

- https://redis.io/commands/scan/

#### 普通命令

- String

  - 一般用del，如果过于庞大unlink

- hash

  - 使用hscan每次获取少量field-value，再使用hdel删除每个field

  - 命令
    > ![示意图](../images/1c2d727ec6dff0f7.png)<br>图片文字（OCR）：Redis HSCAN 命 甲 于 洙 代 冶 希 中 的 鼕 后 灯 ： 语 法 redis HSCAN 品 基 法 如 下 。 5 [ 射 刂 匚 」 「 SO 「 [ ÅT 〔 pattern] LCOLINT CLlrSOr _ 《 小 ： pattern - 匹 配 的 ： count 一 从 数 窦 多 少 元 · 认 值 大 10 。 可 用 版 本 返 回 值 返 回 的 每 个 元 都 是 一 个 元 每 一 个 元 元 一 个 字 〔 和 （ “ 地 到 生 ：

  - 阿里手册
    > ![示意图](../images/09d509d5842dc551.png)<br>图片文字（OCR）：1 · HashH*: hscan + hdel public void de1BigHash(String host, int port, String passwor 、 d, new ]edis(host, port), ]edis jedis String bigHashKey) { if （ pas sword ！ = nu11 & & ！ “ j edis 。 auth (password); C u rS 0 .equals(password)) { ScanParams() ． 匚 ount （ 193 ） ； ScanResu1t&lt;Entry&lt;String, jedis 。 hscan(bigHashKey , String> > scanResuIt C SOr List&lt;Entry&lt;String, String>> entryList = scanResu1t.getResu1t(), if (entr 、 yList ！ = nu11 & & ！ entr 、 yList.isEmpty()) { for (Entr 、 y&lt;String, Str 、 ing> entr 、 y ： entr 、 yList) { jedis.hde1(bigHashKey, entr 、 y.getKey()); scanResu1t .getStr 、 ingCursor 、 0 ； C SOr } while （ ！ " “ .equals(cursor)); ／ ／ 梁 b 讠 g 々 jedis 。 del （ bigHashKey) ，

- list

  - 使用ltrim渐进式逐步删除，直到全部删除完成

  - 命令
    > ![示意图](../images/5f3ae3bfa8a09e4a.png)<br>图片文字（OCR）：Redis Ltrim 一 个 列 行 修 (trim ， 就 是 说 ， 让 列 表 只 保 琶 区 河 内 的 元 蓑 ， 不 在 唁 区 河 之 的 的 元 蓑 都 满 三 蜍 ： 下 际 0 汞 亍 列 表 的 笙 一 个 元 ， 以 1 表 亍 列 表 的 一 0 亓 ， 以 此 类 ： 你 也 可 以 底 用 负 数 下 ， 以 一 1 表 示 列 表 的 最 舌 一 ' 沅 的 数 第 二 个 元 以 此 类 惬 ： redis Ltrim 命 基 事 法 如 下 ： 「 已 0 二 5 127 。 2 。 2 。 1 ： 5379 > LTRIVI KEY NANE START STOP 可 用 版 本 返 回 值 命 台 行 成 勤 时 ． 返 回 ok 。 一 2 示 列
    >
    > ![示意图](../images/7bd2fab3f3c64b2e.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > RPUSH list 1 2 3 4 5 （ lnteger) 5 127 ． 0 ． 0 ． 1 ： 6379 > LRANGE list 0 一 1 1 ） 2 ） 3 ） 5 ） 127 ． 0 ． 0 ． 1 ： 6379 > LTRIM list 0 2 OK 127 ． 0 ． 0 ． 1 ： 6379 > LRANGE list 0 一 1 1 ） 2 ） 3 ） 0 127 ． 0 ． 0 ． 1 ： 6379 >

  - 阿里手册
    > <br>
    >
    > ![示意图](../images/d01574ead52225f4.png)<br>图片文字（OCR）：艺 ListB*: ltrim public void de1BigList(String host, int port, String passwor 、 d, new ]edis(host, port), ]edis jedis if （ pas sword ！ = nu11 & & ！ “ .equals(password)) { j edis 。 auth (password); edis 。 11en(bigListKey), long 11en String bigListKey) { int left = 193 ． 诃 h 主 1 巳 (counter < llen) { ／ / 次 犭 亻 左 得 伊 产 j edis 。 1trim(bigListKey counter + = left ． ／ / 發 《 0 key jedis 。 del （ bigListKey) ， 1eft , 11 巳 n 〕 ,

- set

  - 使用sscan每次获取部分元素，再使用srem命令删除每个元素

  - 命令
    > <br>
    >
    > ![示意图](../images/604f9d359a5de9a9.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > SSCAN set 0 1 ） " 伊 2 ） 1 ） 3 ） 4 ） 5 ） 127 ． 0 ． 0 ． 1 ： 6379 > SREM set a b （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > SMEMBERS set 1 ） 3 ） 5 ） 0 127 ． 0 ． 0 ． 1 ： 6379 >

  - 阿里手册
    > <br>
    >
    > ![示意图](../images/dd62f970477b168b.png)<br>图片文字（OCR）：土 SetBJ*: sscan + srem public void de1BigSet(String host, int por 、 t, String password, new ]edis(host, port), ]edis jedis if （ pas sword ！ = nu11 & & ！ “ .equals(password)) { j edis 。 auth (password); new ScanParams() ． 匚 ount （ 193 ） ； C u rS 0 jedis 。 sscan( bigSetKey 丿 ScanResuIt&lt;String> scanResuIt scanResu1t 。 getResu1t （ 〕 ， List&lt;Str 、 ing> memberList if (memberList ！ = nu11 & & !memberList.isEmpty()) { for （ String member memberList) { j edis ． s rem( bigSetKey, member); scanResu1t .getStr 、 ingCursor 、 0 ； C SOr } while （ ！ " “ .equals(cursor)); ／ ／ 0 》 梁 b 讠 g 々 jedis 。 del （ bigSetKey) ； Str 、 ing bigSetKey ） { Cu TS 0

- zset

  - 使用zscan每次获取部分元素，再使用ZREMRANGEBYRANK命令删除每个元素

  - 命令
    > ![示意图](../images/a72a6268c27c73b9.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > ZADD salary 3000 Z3 4000 Ii4 5000 W5 7000 S7 （ lnteger) 4 127 ． 0 ． 0 ． 1 ： 6379 > ZRANGE salary 0 一 1 withscores 1 ） 2 ） 3 ） 4 〕 5 ） 6 ） 7 ） 8 ） " Z3" " 3000 " " li4" " 4000 " " W5" " 5000 " " 7000 " 127 ． 0 ． 0 ． 1 ： 6379 > ZSCAN salary 0 1 ） " 伊 2 ） 1 ） 2 ） 3 ） 4 ） 5 ） 6 ） 7 ） 8 ） " Z3" " 3000 " " li4" " 4000 " " W5" " 5000 " " 7000 " 127 ． 0 ． 0 ． 1 ： 6379 > ZREMRANGEBYRANK salary 0 1 （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > ZRANGE salary 0 一 1 withscores
    >
    > ![示意图](../images/5c3f7499a8b0b204.png)<br>图片文字（OCR）：1 ） " W5" 2 ） " 5000 " 3 ） 4 〕 " 7000 " 0 127 ． 0 ． 0 ． 1 ： 6379 >

  - 阿里手册
    > <br>
    >
    > ![示意图](../images/1c2a26ec40b06b5c.png)<br>图片文字（OCR）：4 ． SortedSetE*: zscan + zrem public void de18igZset(String host, int por 、 t, String password, new ]edis(host, port), ]edis jedis if （ pas sword ！ = nL 」 11 & & ！ “ .equals(password)) { j edis 。 auth (password); new ScanParams() ． 匚 ount （ 193 ） ； 、 匚 」 rS 0 ScanResu1t&lt;Tup1e> scanResu1t = jedis.zscan(bigZsetKey, scanResu1t. getResu1t （ ） ； List&lt;Tup1e> tup1eList if (tup1eList ！ = nu11 & & ！ tup1eList.isEmpty()) { for (Tup1e tuple ： tup1eList) { jedis.zrem(bigZsetKey, tup1e.getE1ement()); scanResu1t .getStr 、 ingCursor 、 0 ； C SOr } while （ ！ " “ .equals(cursor)); ff]*bigkey jedis .del （ bigZsetKey) , String bigZsetKey) { Cu rS 0

## BigKey生产调优

### redis.conf配置文件LAZY FREEING相关说明

#### 阻塞和非阻塞删除命令
> ![示意图](../images/d693f320556f3cd0.png)<br>图片文字（OCR）：117g 1180 # 一 0ne is called DEL and is a blocking 1181 # deletion 0f the ob'ect. lt means that the se rve r St0PS processlng new commands the 就 mo ry associated with an 0bject in a synch ronous 1182 # in order t0 rec alm a 1183 # way. If the key deleted is associated with a small object, the time needed 1184 # in order t0 execute the DEL command is very small and compa rable t0 most 0the r 1185 # 0 { 1 ） 盯 0 《 log_N) commands in Redis. However if the key is associated with an 1186 # aggregated value containing millions 0f elements, the server can block f0 r 1187 # a long time （ even seconds) in order t0 complete the operation. 1188 # 118g # FO r the above reasons Redis 鼠 S0 offers non blocking deletion primitives 11g0 # such as UNLINK （ non blocking DEL) and the ASYNC option 0f FLUSHALL and 11g1 # comman S ， 1n 0 r e r 0 rec a1m memo ry 1n aC groun OSe comman S 1192 # are executed in constant time. Another thread will incrementally free the 11g3 # object in the backg round as fast as possible. 11g4 # 11g5 # DEL ， UNLINK and ASYNC option 0f FLUSHALL and FLUSHDB are user- controlled. 11g6 # lt' S 叩 t0 the deslgn 0f the application t0 unde rstand when it is a good 11g7 # idea t0 use one 0 「 the 0the r. However the Redis se rve r sometimes has t0 11g8 # delete keys or flush the wh01e database as a side effect 0f 0ther ope rations. 1199 # Specifically Red1S deletes ob]ects independently 0f a user call in the 12 《 following scenarios: Redis 有 两 个 原 浯 来 删 除 。 一 种 称 为 DEL, 是 对 象 的 阻 塞 删 除 。 汶 意 味 巷 服 务 器 停 止 处 理 新 命 令 ， 以 便 以 同 步 方 式 回 收 与 对 象 关 联 的 所 有 内 存 。 如 果 删 除 的 键 与 一 个 小 对 象 相 关 联 ， 则 执 行 DEL 命 令 所 需 的 时 间 非 常 短 ， 可 与 大 多 数 其 他 命 令 相 媲 美 Redis 中 的 1 ） 或 O(Iog-N) 命 令 。 但 是 如 果 键 与 包 含 数 百 万 个 元 素 的 聚 台 值 相 关 联 ， 则 服 务 器 可 能 会 阝 且 塞 很 长 时 间 〔 甚 至 几 秒 钟 〕 才 能 完 成 作 。 基 于 上 述 原 因 ， Redis 还 提 供 了 非 阝 且 塞 删 除 原 浯 ， 例 如 UNLINK （ 非 阻 塞 DEL) I 以 ． FLUSHALL 和 FLUSHDB 命 令 的 ASYNCj*Ifi I 以 亻 更 在 后 台 回 收 内 存 。 汶 些 命 令 在 恒 定 时 间 内 执 行 。 另 一 ^ 线 程 将 尽 可 能 快 地 逐 步 放 后 台 中 的 对 象 。 FLUSHALL 和 FLUSH D B 的 DEL 、 UNLINK 和 ASYNC 选 《 页 是 厍 户 控 制 的 。 汶 取 决 于 应 程 序 的 设 计 ， 以 了 解 何 时 亻 吏 其 中 一 个 是 ， 1 、 好 主 意 。 然 而 ， 作 为 其 亻 也 操 亻 乍 的 副 作 ， Redis 服 务 器 有 时 不 得 不 删 除 或 刷 新 整 个 数 据 库 。 具 体 而 言 ， Redis 在 以 下 场 景 中 独 立 于 户 调 用 删 除 对 象 ．

#### 优化配置
> ![示意图](../images/a32c480b923c8131.png)<br>图片文字（OCR）：1217 1218 1221 1222 1223 224 225 1226 1227 1228 1229 1231 1232 1233 1234 1235 1236 1237 1238 1239 # ln all the above cases the default is tO delete objects in a blocking way, # like if DEL was called. However you can configure each case specifically 1219 # in order tO 1220 # was called, lazyf ree- lazy laz f ree- laz a Z ree- a Z re lca- aZ instead release memo ry in a non- blocking way like if UNLINK using the following configuration directives. _ evlctlon no _ eX 1 re no _ server- e no - 。 钞 卜 为 u S no 改 为 Yes # lt is alSO possible, for the d 5 e “ 》 LO replace the u S e r code DEL calls # with UNLINK calls is not easy, tO modify the default behavior Of the DEL # command tO act exactly like UNLINK, using the following configuration 1230 # directive: lazyf ree- lazy- user- del no # FLUSHDB, FLUSHALL, SCRIPT FLUSH and FUNCTION FLUSH support bOth asynchronous and synchronous # deletion, which can be controlled by passing the [ SYNCI ASYNC] flags intO the # commands. When neither flag is passed, this directive will be used tO determine # if the data should be deleted asynchronously. uazyf ree- lazy- user- flush no

