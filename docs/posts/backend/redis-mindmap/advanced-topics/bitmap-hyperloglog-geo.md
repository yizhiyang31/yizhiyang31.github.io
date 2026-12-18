# 案例落地实战bitmap/hyperloglog/GEO

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / 案例落地实战bitmap/hyperloglog/GEO

> [返回总目录](../README.md) · [返回分支](README.md)


## 先看看大厂真实需求+面试题反馈

### 面试题1

#### 抖音电商直播，主播介绍的商品有评论，1个商品对应了1系列的评论，排序+展现+取前10条记录

#### 用户在手机App上的签到打卡信息：1天对应1系列用户的签到记录，新浪微博、钉钉打卡签到，来没来如何统计？

#### 应用网站上的网页访问信息：1个网页对应1系列的访问点击，淘宝网首页，每天有多少人浏览首页？

#### 你们公司系统上线后，说一下UV、PV、DAU分别是多少？

#### 。。。。。。

### 面试题2
> 面试问
>
> 记录对集合中的数据进行统计
>
> 在移动应用中，需要统计每天的新增用户数和第2天的留存用户数；
>
> 在电商网站的商品评论中，需要统计评论列表中的最新评论；
>
> 在签到打卡中，需要统计一个月内连续打卡的用户数；
>
> 在网页访问记录中，需要统计独立访客（Unique Visitor，UV）量。
>
> 。。。。。。
>
> 痛点：
>
> 类似今日头条、抖音、淘宝这样的额用户访问级别都是亿级的，请问如何处理？

### 需求痛点

#### 亿级数据的收集+清洗+统计+展现

#### 一句话

- 存的进+取得快+多维度

#### 真正有价值的是统计。。。。。。

## 统计的类型有哪些？

### 亿级系统中<br>常见的四种统计

#### 聚合统计

- 统计多个集合元素的聚合结果，就是前面讲解过的交差并等集合统计

- 复习命令
  > ![示意图](../images/621985672d0c7384.png)<br>图片文字（OCR）：A B abc12 123a × 属 于 A 但 不 属 于 B 的 元 素 构 成 的 集 合 集 合 的 差 集 运 算 A- B SDIFF key [key 一 ] 集 合 运 算 集 合 的 并 集 运 算 A B 集 合 的 交 集 运 算 A 「 旧 属 于 A 或 者 属 于 B 的 元 素 合 并 后 的 集 合 SUNION key [key 一 ] 属 于 A 同 时 也 属 于 B 的 共 同 拥 有 的 元 素 构 成 的 集 合 SINTER key [key 一 ] SINTERCARD numkeys key Ckey 一 ] [LIMIT limit]

- 交并差集和聚合函数的应用

#### 排序统计

- 抖音短视频最新评论留言的场景，请你设计一个展现列表。<br>考察你的数据结构和设计思路

- 设计案例和回答思路
  > **以抖音vcr最新的留言评价为案例，所有评论需要两个功能，按照时间排序(正序、反序)+分页显示**
  >
  > **能够排序+分页显示的redis数据结构是什么合适？**
  >
  > ![示意图](../images/d71cb27b073c21c2.png)<br>图片文字（OCR）：中 国 移 动 01 ： 01 1782 条 评 论 0 过 尔 不 得 恭 喜 梅 西 《 一 了 0 这 个 夜 熬 的 值 了 12 一 19 ， 广 东 回 复 8 条 回 复 〉 言 野 钓 朕 盟 军 哥 一 回 复 3 条 回 复 〉 0 我 家 里 有 只 猪 0443 075 半 场 2 ℃ 到 下 半 场 80 分 钟 左 右 2 分 钟 2 球 （ 2 ． 2 ） 再 到 加 时 梅 西 3 ： 2 又 遇 到 姆 巴 佩 的 帽 子 戏 法 （ 3 ： 3 ） 点 球 大 战 阿 根 廷 4 比 2 恭 喜 阿 根 廷 获 得 2022 大 力 神 杯 12 ． ． 19 ． 广 东 讠

  - answer

    - zset
      > <br>
      >
      > ![示意图](../images/6d8ecb8614b621ff.png)<br>图片文字（OCR）：127 0 0. 1 ： 6379 > ZADD itemz 1621058594271 VI 1621058594272 V2 1621058594277 V3 （ integer) 3 O O. 1 ： 6379 > ZRANGE itemz 0 2 127 1 ） " VI" 2 ） " V2" 3 ） " V3" O O. 1 ： 6379 > ZREVRANGE itemz 0 2 127 1 ） " V3" 2 ） " V2" 3 ） " VI" O O. 1 ： 6379 > ZRANGEBYSCORE itemz 1621058594271 1621058594280 127 1 ） " VI" 2 ） " V2" 3 ） " V3" O O. 1 ： 6379 > ZRANGEBYSCORE itemz 1621058594271 1621058594280 limit 0 5 127 1 ） " VI" 2 ） " V2" 3 ） " V3" 0 127 ． O. O. 1 ： 6379 >

    - 在⾯对需要展示最新列表、排行榜等场景时，<br>如果数据更新频繁或者需要分页显示，建议使⽤ZSet

#### 二值统计

- 集合元素的取值就只有0和1两种。<br>在钉钉上班签到打卡的场景中，我们只用记录有签到(1)或没签到(0)

- 见bitmap

#### 基数统计

- 指统计⼀个集合中不重复的元素个数

- 见hyperloglog

## hyperloglog

### 说名词，行话谈资

#### 什么是UV

- Unique Visitor，独立访客，一般理解为客户端IP

- 需要去重考虑

#### 什么是PV

- Page View，页面浏览量

- 不用去重

#### 什么是DAU

- Daily Active User

  - 日活跃用户量

    - 登录或者使用了某个产品的用户数(去重复登录的用户)

  - 常用于反映网站、互联网应用或者网络游戏的运营情况

#### 什么是MAU

- MonthIy Active User

  - 月活跃用户量

#### 假如上述术语，你不知道？o(╥﹏╥)o

### 看需求
> 很多计数类场景，比如 每日注册 IP 数、每日访问 IP 数、页面实时访问数 PV、访问用户数 UV等。
>
> 因为主要的目标高效、巨量地进行计数，所以对存储的数据的内容并不太关心。
>
> 也就是说它只能用于统计巨量数量，不太涉及具体的统计对象的内容和精准性。
>
> 统计单日一个页面的访问量(PV)，单次访问就算一次。
>
> 统计单日一个页面的用户访问量(UV)，即按照用户为维度计算，单个用户一天内多次访问也只算一次。
>
> 多个key的合并统计，某个门户网站的所有模块的PV聚合统计就是整个网站的总PV。

### 是什么(小白篇讲解过，快速复习一下)

#### 基数

- 是一种数据集，去重复后的真实个数

- 案例Case
  > <br>
  >
  > ![示意图](../images/cfbf018e7eda77b8.png)<br>图片文字（OCR）：（ 全 集 〗 = { 2 ， 4 ， 6 ， 8 ， 77 ， 39 ， 去 掉 重 复 的 内 容 基 数 = { 2 ， 4 ， 6 ， 8 ， 77 ， 39 ， 10 } = 7

#### 去重复统计功能的基数估计算法-就是HyperLogLog
> <br>
>
> ![示意图](../images/1ecf7b0dae2936d4.png)<br>图片文字（OCR）：Red i s HyperLogLog Redis 在 2 · & 9 版 本 添 加 了 HyperLogLog 陌 ． Redis HyperLogLog 是 用 某 0 基 数 统 计 的 篡 法 。 HyperLogLog 的 优 中 是 ， 在 输 入 兀 的 数 量 或 者 0 积 韭 常 韭 堂 大 时 。 计 苤 基 数 所 需 的 空 河 是 定 的 、 卉 且 是 很 小 的 ． 在 Redis 面 《 每 个 H 「 Lo Lo 只 需 要 花 12 Ka 存 《 就 可 以 计 苤 近 2 4 个 不 同 元 的 基 数 这 和 计 苤 基 数 时 ， 元 越 多 耗 丙 存 就 越 多 的 台 形 成 鲜 明 对 比 ： 但 是 因 为 HyperLogLog 只 根 奄 输 入 兀 来 计 苤 基 数 而 不 会 肱 存 输 入 元 薪 事 身 。 所 以 HyperLogLog 不 能 蘖 台 那 样 。 返 回 输 入 的 各 个

#### 基数统计

- 用于统计一个集合中不重复的元素个数，就是对集合去重复后剩余元素的计算

#### 一句话

- 去重脱水后的真实数据

#### 基本命令
> ![示意图](../images/5ea42c5a508aec67.png)<br>图片文字（OCR）：命 令 pfadd key element 嘰 pfCOL 」 nt key pgmerge new key keyl key2 将 所 有 元 素 添 加 到 key 中 统 计 y 的 估 算 值 （ 青 确 〕 å#key* 新 key
>
> ![示意图](../images/668647f6d2b6e860.png)<br>图片文字（OCR）：The API iS consti tuted Of three new commands PFADD va r element element … element PFCOUNT va r PFMERGE dst src src src … src The commands prefix is "PF ” i n honor of Philippe Flajolet 4 ] http://en.wikipedia.org/wiki/Phi1ippe-F1aj01et 4
>
> ![示意图](../images/fb75ae66ab897ff9.png)<br>图片文字（OCR）：127 ． O. O. 1 ． 6379 > 1 127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 5 127 ． O. O. 1 ： 6379 > OK 127 ． O. O. 1 ： 6379 > 9 127 ． O. O. 1 ： 6379 > pfadd h1101 1 3 4 5 7 9 pfadd h1102 2 4 4 4 6 8 9 PFCOUNT h1102 PFMERGE distResult h1101 h1102 PFCOUNT distResuIt 0

### HyPerLogLog如何做的？如何演化出来的？

#### 基数统计就是HyperLogLog

#### 去重复统计你先会想到哪些方式？

- HashSet

- bitmap
  > 如果数据显较大亿级统计,使用bitmaps同样会有这个问题。
  >
  > bitmap是通过用位bit数组来表示各元素是否出现，每个元素对应一位，所需的总内存为N个bit。
  >
  > 基数计数则将每一个元素对应到bit数组中的其中一位，比如bit数组010010101(按照从零开始下标，有的就是1、4、6、8)。
  >
  > 新进入的元素只需要将已经有的bit数组和新加入的元素进行按位或计算就行。这个方式能大大减少内存占用且位操作迅速。
  >
  > But，假设一个样本案例就是一亿个基数位值数据，一个样本就是一亿
  >
  > 如果要统计1亿个数据的基数位值,大约需要内存100000000/8/1024/1024约等于12M,内存减少占用的效果显著。
  >
  > 这样得到统计一个对象样本的基数值需要12M。
  >
  > 如果统计10000个对象样本(1w个亿级),就需要117.1875G将近120G，可见使用bitmaps还是不适用大数据量下(亿级)的基数计数场景，
  >
  > 但是bitmaps方法是精确计算的。

- 结论

  - 样本元素越多内存消耗急剧增大，难以管控+各种慢，<br>对于亿级统计不太合适，大数据害死人，o(╥﹏╥)o

  - 量变引起质变

- 办法？

  - 概率算法
    > 通过牺牲准确率来换取空间，对于不要求绝对准确率的场景下可以使用，因为概率算法不直接存储数据本身，
    >
    > 通过一定的概率统计方法预估基数值，同时保证误差在一定范围内，由于又不储存数据故此可以大大节约内存。
    >
    > HyperLogLog就是一种概率算法的实现。

#### 原理说明

- 只是进行不重复的基数统计，不是集合也不保存数据，只记录数量而不是具体内容。

- 有误差

  - Hyperloglog提供不精确的去重计数方案

  - 牺牲准确率来换取空间，误差仅仅只是0.81%左右

- 这个误差如何来的?论文地址和出处

  - http://antirez.com/news/75

  - Redis之父安特雷兹回答
    > ![示意图](../images/0cf1a59bf67eee35.png)<br>图片文字（OCR）：The Redis implementation The standard e r ro r Of HyperLogLog is ] .04/sqrt(m), where "m ， used 、 Redis uses 1 5384 registers ， so the standard e r r O r is 0 ． 8 〕 ％ ． is the numbe r Of Since the hash function used in the Redis implementation has a 64 bit output ， ] 4 bits Of t he hash output in orde r tO address our 1 6k registers ， we a re left with 50 bits ， SO the longest run Of ze roes we can encounter will fit a 6 bit register. why a Redis Hype rLogLog value only uses 12k bytes fO r 16k registers. registers and We This is
    >
    > ![示意图](../images/455cdc7862d243f3.png)<br>图片文字（OCR）：public static void main(Str 、 lng[] 田 、 gs) System.out.pr 、 1nt1n(1.04 / 凹 ath ． sqr 亡 （ 16384 ） ） ； ArticleServlce D ： devsoft 〕 9 · 998125 jdk1.8.ø lll\bin\java.exe

### 淘宝网站首页亿级UV的Redis统计方案

#### 需求

- UV的统计需要去重，一个用户一天内的多次访问只能算作一次

- 淘宝、天猫首页的UV，平均每天是1~1.5个亿左右

- 每天存1.5个亿的IP，访问者来了后先去查是否存在，不存在加入

#### 方案讨论

- 用mysql

  - 傻X，o(╥﹏╥)o，不解释

- 用redis的hash结构存储
  > ![示意图](../images/bf77c568762a3a26.png)<br>图片文字（OCR）：127 0 0 1 ' 6379 > （ lnteger) 1 127 ． O O. 1 ： 6379 > （ lnteger) （ integer) （ lnteger) （ integer) 127 ． 0 0 1 ' set 20210518uv 192 168 111 1 1 hget 20210518uv 192 168 111 1 127 0 0 1 ' 6379 > hset 20210518uv 192 ． 168 ． 111 ． 2 1 1 127 ． O O. 1 ： 6379 > hset 20210518uv 192 ． 168 ． 111 ． 3 1 1 127 0 0 1 ' 6379 > hset 20210518uv 192 ． 168 ． 111 ． 4 1 1 127 ． O O. 1 ： 6379 > hset 20210518uv 192 ． 168 ． 111 ． 5 1 1 6379 hgetall 20210518uv 1 ） 2 ） 3 ） 4 ） 5 ） 6 ） 7 ） " 192 ． 168 ． 11 " 192 ． 168 ． 111 ． 2 " " 192 ． 168 ． 111 ． 3 " " 192 ． 168 ． 111 ． 4 "

  - 说明
    > redis——hash = &lt;keyDay,&lt;ip,1>>
    >
    > <br>
    >
    > 按照ipv4的结构来说明，每个ipv4的地址最多是15个字节(ip = "192.168.111.1"，最多xxx.xxx.xxx.xxx)
    >
    > <br>
    >
    > 某一天的1.5亿 * 15个字节= 2G，一个月60G，redis死定了。o(╥﹏╥)o

- hyperloglog
  > ![示意图](../images/0d0bfd6bcb354237.png)<br>图片文字（OCR）：Red i s HyperLogLog Redis 在 2 · & 9 版 本 添 加 了 HyperLogLog 陌 ． Redis HyperLogLog 是 用 某 0 基 数 统 计 的 篡 法 。 HyperLogLog 的 优 中 是 ， 在 输 入 兀 的 数 量 或 者 0 积 韭 常 韭 堂 大 时 。 计 苤 基 数 所 需 的 空 河 是 定 的 、 卉 且 是 很 小 的 ． 在 Redis 面 《 每 个 H 「 Lo Lo 只 需 要 花 12 Ka 存 《 就 可 以 计 苤 近 2 4 个 不 同 元 的 基 数 这 和 计 苤 基 数 时 ， 元 越 多 耗 丙 存 就 越 多 的 台 形 成 鲜 明 对 比 ： 但 是 因 为 HyperLogLog 只 根 奄 输 入 兀 来 计 苤 基 数 而 不 会 肱 存 输 入 元 薪 事 身 。 所 以 HyperLogLog 不 能 蘖 台 那 样 。 返 回 输 入 的 各 个
  >
  > **为什么是只需要花费12Kb？**
  >
  > ![示意图](../images/92e04deb30dc258e.png)<br>图片文字（OCR）：1 000 000 2 000 000 3 000 000 1 6384 个 桶 000 000
  >
  > <br>
  >
  > ![示意图](../images/225450985794229f.png)<br>图片文字（OCR）：Redis 使 用 了 214 ： 16384 个 桶 ， 按 照 上 面 的 标 准 差 误 差 为 0 ． 81 ％ ， 度 相 当 高 。 个 ℃ ng 型 哈 希 值 的 前 14 个 比 特 用 来 确 定 桶 编 号 ， 剩 下 的 50 个 比 特 用 来 亻 故 基 数 估 计 。 而 26 ： 64 ， 所 以 只 需 要 用 6 个 比 特 表 示 下 标 值 ， 在 一 般 情 况 下 ， 一 个 HLL 数 据 结 构 占 用 内 存 的 大 小 为 16384 * 6 / 8 = 12kB, Redis 将 这 种 情 况 称 为 密 集 (dense) 存 储 。

#### HyperLogLogService
> <br>
>
> **package**com.atguigu.redis.service;<br><br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.PostConstruct;<br>**import**javax.annotation.Resource;<br>**import**java.util.Random;<br>**import**java.util.concurrent.TimeUnit;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2021-05-02 18:16<br> */<br>*@Service<br>@Slf4j<br>**public class**HyperLogLogService<br>{<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    */**<br>     ***模拟后台有用户点击首页，每个用户来自不同**ip**地址<br>***/<br>*@PostConstruct<br>    **public void**init()<br>    {<br>        ***log***.info(**"------****模拟后台有用户点击首页，每个用户来自不同****ip****地址****"**);<br>        **new**Thread(() -> {<br>            String ip = **null**;<br>            **for**(**int**i = 1; i <=200; i++) {<br>                Random r = **new**Random();<br>                ip = r.nextInt(256) + **"."**+ r.nextInt(256) + **"."**+ r.nextInt(256) + **"."**+ r.nextInt(256);<br><br>                Long hll = **redisTemplate**.opsForHyperLogLog().add(**"hll"**, ip);<br>                ***log***.info(**"ip={},****该****ip****地址访问首页的次数****={}"**,ip,hll);<br>                *//**暂停几秒钟线程<br>***try**{ TimeUnit.***SECONDS***.sleep(3); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>            }<br>        },**"t1"**).start();<br>    }<br><br>}<br><br>

#### HyperLogLogController
> **package**com.atguigu.redis.controller;<br><br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**javax.annotation.Resource;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2021-05-02 18:16<br> */<br>*@Api(description = **"淘宝****亿级****UV****的****Redis****统计方案****"**)<br>@RestController<br>@Slf4j<br>**public class**HyperLogLogController<br>{<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    @ApiOperation(**"****获得****IP****去重后的首页访问量****"**)<br>    @RequestMapping(value = **"/uv"**,method = RequestMethod.***GET***)<br>    **public long**uv()<br>    {<br>        *//pfcount<br>***return****redisTemplate**.opsForHyperLogLog().size(**"hll"**);<br>    }<br><br>}<br>

## GEO

### Redis之GEO

#### 大厂面试题简介
> **面试题说明：**
>
> 移动互联网时代LBS应用越来越多，交友软件中附近的小姐姐、外卖软件中附近的美食店铺、打车软件附近的车辆等等。
>
> 那这种附近各种形形色色的XXX地址位置选择是如何实现的？
>
> 会有什么问题呢？
>
> 1.查询性能问题，如果并发高，数据量大这种查询是要搞垮mysql数据库的
>
> 2.一般mysql查询的是一个平面矩形访问，而叫车服务要以我为中心N公里为半径的圆形覆盖。
>
> 3.精准度的问题，我们知道地球不是平面坐标系，而是一个圆球，这种矩形计算在长距离计算时会有很大误差，mysql不合适

#### 地理知识说明

- 经纬度
  > 经纬度
  >
  > 经度与纬度的合称组成一个坐标系统。又称为地理坐标系统，它是一种利用三度空间的球面来定义地球上的空间的球面坐标系统，能够标示地球上的任何一个位置。
  >
  > 经线和纬线
  >
  > 是人们为了在地球上确定位置和方向的，在地球仪和地图上画出来的，地面上并线。
  >
  > 和经线相垂直的线叫做纬线(纬线指示东西方向)。纬线是一条条长度不等的圆圈。最长的纬线就是赤道。
  >
  > 因为经线指示南北方向，所以经线又叫子午线。 国际上规定，把通过英国格林尼治天文台原址的经线叫做0°所以经线也叫本初子午线。在地球上经线指示南北方向，纬线指示东西方向。
  >
  > 东西半球分界线：东经160° 西经20°
  >
  > 经度和维度
  >
  > 经度(longitude)：东经为正数，西经为负数。东西经
  >
  > 纬度(latitude)：北纬为正数，南纬为负数。南北纬
  >
  > <br>
  >
  > ![示意图](../images/3fc16bb9c422e2f6.png)<br>图片文字（OCR）：经 线 鈴 纬 线 00 二 12 / 00 二 58

#### 如何获得某个地址的经纬度

- http://api.map.baidu.com/lbsapi/getpoint/

#### 命令复习，第二次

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
  > | GEOPOS city 天安门 故宫 |
  > | --- |
  >
  > <br>
  >
  > ![示意图](../images/e997db15515280f7.png)<br>图片文字（OCR）：127 0 0 1 6379 > GEOPOS city 天 安 门 故 宫 116 40396326780319214 116 40341609716415405 39 92409008156928252 127 ． 0 0 1 6379 >

- GEOHASH返回坐标的geohash表示
  > ![示意图](../images/b6e3c78624065d0a.png)<br>图片文字（OCR）：geohash Redis GEO 原 甲 geohash 来 保 存 地 位 的 坐 际 。 geohash 用 于 取 一 个 或 多 个 0 兀 的 geohash 值 ： geohash 讠 氵 如 下 ： GEOH 层 SH m 已 mb 巴 「
  >
  > | GEOHASH city 天安门 故宫 长城 |
  > | --- |
  >
  > ![示意图](../images/eea541bb29e99b5c.png)<br>图片文字（OCR）：127 0 0 1 ' 6379 > GEOHASH city 天 安 门 故 宫 WX4gOf6f2vo wmgogfqsjO wx4t85y1ktO 长 城

  - geohash算法生成的base32编码值

  - 3维变2维变1维

    - （无标题主题）　![主题图片](../images/7be67292e74e830d.png)

- GEODIST 两个位置之间距离
  > ![示意图](../images/0c19249b39e92e4d.png)<br>图片文字（OCR）：geodist geodist 用 于 返 回 两 个 洁 0 之 间 的 距 叾 ： geodist 讠 氵 如 下 ： 0E0015T m 已 mb 巴 「 1 m 巴 m 匕 「 2 》 km 《 ft 《 ]
  >
  > | GEODIST city 天安门 长城 km |
  > | --- |
  >
  > ![示意图](../images/04704ed6449029ec.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > 59 3390 天 安 门 长 城 m 127 0 0 1 ' 6379 > 59338 9814 127 ． O. O. 1 ： 6379 > GEODIST GEODIST GEODIST city city city 天 安 门 长 城 km 天 安 门 长 城 m [ 呵 ftl mi]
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
  > GEORADIUS city 116.418017 39.914402 10 km withdist withcoord count 10 desc
  >
  > | WITHDIST: 在返回位置元素的同时， 将位置元素与中心之间的距离也一并返回。 距离的单位和用户给定的范围单位保持一致。WITHCOORD: 将位置元素的经度和维度也一并返回。WITHHASH: 以 52 位有符号整数的形式， 返回位置元素经过原始 geohash 编码的有序集合分值。 这个选项主要用于底层应用或者调试， 实际中的作用并不大COUNT 限定返回的记录数。 |
  > | --- |
  >
  > 当前位置(116.418017 39.914402),阳哥在王府井
  >
  > ![示意图](../images/5ccd6f11cf202ead.png)<br>图片文字（OCR）：127 0 0. 1 ： 6379 > GEORADIUS city 116 418017 39 914402 10 km withdist withcoord count 10 天 安 门 1 2016 116 40396326780319214 39 91511970338637383 1 6470 116 40341609716415405 39 92409008156928252 127 0. O. 1 ． 6379 > GEORADIUS city 1 ． 6470 116 40341609716415405 39 92409008156928252 天 安 门 1 ． 2016 116 40396326780319214 39 91511970338637383 127 ． O. O. 1 ： 6379 > 当 前 我 自 己 所 在 位 首 经 纬 16 418017 39 914402 10 km withdist withcoord count 10 desc

  - 以半径为中心，查找附近的XXX

- GEORADIUSBYMEMBER 
  > ![示意图](../images/892fbac73de2932f.png)<br>图片文字（OCR）：GEORADIUSBYMEMBER 找 ± 位 于 幅 定 范 围 丙 的 元 寮 《 中 心 点 是 三 定 的 亻 立 舀 兀 寮 决 定
  >
  > <br>
  >
  > ![示意图](../images/e9c7d6e12716da2f.png)<br>图片文字（OCR）：127 0 0. 1 ： 6379 > GEORADIUSbymember city 天 天 安 门 0 0000 4069885555089531 116 40396326780319214 39 91511970338637383 0 9988 4069885568908290 116 40341609716415405 39 92409008156928252 0 127 ． O. O. 1 ： 6379 > 刁 10 km withdist withcoord count 10 withhash

### 美团地图位置附近的酒店推送

#### 需求分析

- 美团app附近的酒店
  > ![示意图](../images/bbdeb88c47f30f53.png)<br>图片文字（OCR）：目 的 地 北 京 今 天 入 住 1 《 月 22 日 周 日 我 的 附 近 0 酒 店 住 宿 明 天 喪 店 1 月 23 日 周 一 查 找 酒 店 0 酒 店 情 侣 主 题 北 京 店 必 住 榜 0 酒 店 宾 讵 0 酒 店 情 侣 主 题 情 趣 房 冒 全 季 酒 店 长 楹 天 街 店 & 013 ： 46 共 1 过 > 约 ] 00 个 果 约 ] 个 里 约 31 01 个 生 约 3 開 个 聖 M420 起 档 》 阳 区 、 常 考 庄 东 方 北 区 号 一 凸 巳 盘 古 七 星 酒 店 ． 聚 福 园 自 助 餐 厅 0 综 舍 自 助 《 亚 运 0 匕 四 中 27 号 盘 古 七 星 ． “ ] g&km 冒 7 天 酒 店 北 京 朝 阳 北 路 堂 营 地 铁 站 店 0 vl 79![示意图](../images/29f20f9c728e11d0.png)<br>图片文字（OCR）：0 试 试 索 “ 朝 阳 大 悦 城 “ 0013 ： 46 地 图 史 多 筛 选 智 能 排 序 国 考 特 惠 位 0 距 离 特 色 圭 题 - 价 格 / 星 级 钟 点 房 亲 子 酒 店 超 值 一 口 0 8 酒 店 （ 北 京 朝 阳 北 路 黄 渠 地 铁 站 店 ） 4 ． 6 好 。 置 好 ． 店 + ． 50 十 消 距 您 自 ] ． 5 公 里 近 地 黄 渠 站 “ 传 媒 大 学 一 渐 地 停 车 1 小 的 前 有 人 订 看 过 的 店 28 起 《 00 ， 0 过 0 7 天 酒 店 ． 北 京 朝 阳 北 路 常 營 地 铁 站 经 皇 凵 4 口 · 人 员 服 别 周 到 。 50 + 消 詎 您 步 巧 9 佣 米 》 近 茸 ， 传 理 大 / 管 庄 天 天 价 约 逝 樾 生 唏 0 玄 假 到 3 间 逮 0 虐 店 “ ” ¥ 179 起 汉 庭 （ 北 京 凿 营 地 铁 站 店 ） 经 济 型 4 ． 3 价 格 讲 超 级 划 。 50 + 消 您 步 行 0 米 ， 诟 营 - 传 大 / 0 庄 卡 影 诅 量 詎 地 蓬 车 邑 分 前 有 人 订 华 0 两 0 覦 店 v257 北 京 懋 就 阁 酒 店 舒 适 里 4 ． 6 好 ． 孬 前 台 接 待 不 “ 00 十 消 & 看 过 距 您 自 矍 ] ． 4 公 里 近 地 黄 渠 站 “ 传 大 学 一![示意图](../images/7d2c7d9564526327.png)<br>图片文字（OCR）：智 能 排 序 直 线 距 离 景 点 行 政 区 商 业 区 地 铁 线 国 考 考 点 机 场 车 站 医 院 0 试 试 瞍 索 “ 朝 阳 大 悦 城 “ 价 槲 星 级 500 米 内 1 公 里 内 2 公 里 内 4 公 里 内 8 公 里 内 10 公 里 内 地 图 史 多 筛 选 ¥ 257 北 京 懋 就 阁 酒 店 舒 适 4 ． 6 好 · 孬 前 台 接 待 不 “ 5D00 十 消 & 着 过 - 距 您 线 1 ． 4 公 里 近 地 黄 · 传 媒 大

- 摇个妹子，附近的妹子
  > ![示意图](../images/a1569054752572f2.png)<br>图片文字（OCR）：1 1 月 6 日 晚 上 18 ： 20 我 是 附 近 妹 妹 以 上 是 打 招 呼 的 内 容 你 已 添 加 了 TERA ， 现 在 可 以 开 始 聊 天 了 。 下 午 车 23 我 是 附 近 妹 妹 ， 上 门 做 核 酸 500 需 要 吗 ？ 傻 逼 我 楼 下 免 費 做

- 高德地图附近的人或者一公里以内的各种营业厅、加油站、理发店、超市.....

- 找个单车

- 。。。。。。

#### 架构设计

- Redis的新类型GEO
  > <br>
  >
  > ![示意图](../images/68c41517fa5a233b.png)<br>图片文字（OCR）：redis 命 令 客 户 端 文 档 社 区 下 载 支 持 许 可 更 新 日 志 文 章 大 全 论 坛 Re d is 是 一 个 开 源 (BSD 许 可 ） 的 ， 内 存 中 的 数 据 结 构 存 储 系 统 ， 它 可 以 用 亻 乍 数 据 库 、 缓 存 和 消 息 中 间 件 。 它 支 持 多 种 类 型 的 数 据 结 构 ， 如 字 符 串 (strings) ， 散 列 (hashes) ， 列 表 lists sets ， 有 序 集 合 (sorted sets ） 与 范 围 查 询 ， bitmaps, hyperloglogs 和 地 理 空 间 (geospatial) 索 引 半 径 查 询 。 Redis 内 置 了 复 制 (replication) ， LUA 脚 本 (Lua LRU 驱 动 事 件 (LRU eviction) ， 事 务 (transactions) 和 不 同 级 别 的 磁 盘 持 久 化 scripting) (persistence) ， 并 通 过 Redise 兵 (Sentinel) 和 自 动 分 区 (Cluster) 提 供 高 可 用 性 (high availability) 查 看 Redis 命 令 大 全 访 问 Redis 论 坛 Redis 使 用 内 存 计 算 器

- 命令

  - http://www.redis.cn/commands/geoadd.html

#### 编码实现

- 关键点

  - （无标题主题）　![主题图片](../images/65bbdfa340017160.png)

- GeoController
  > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.service.GeoService;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.geo.*;<br>**import**org.springframework.data.redis.connection.RedisGeoCommands;<br>**import**org.springframework.web.bind.annotation.GetMapping;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**javax.annotation.Resource;<br>**import**java.util.HashMap;<br>**import**java.util.List;<br>**import**java.util.Map;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-25 12:12<br> */<br>*@Api(tags = **"****美团地图位置附近的酒店推送****GEO"**)<br>@RestController<br>@Slf4j<br>**public class**GeoController<br>{<br>    @Resource<br>    **private**GeoService **geoService**;<br><br>    @ApiOperation(**"****添加坐标****geoadd"**)<br>    @RequestMapping(value = **"/geoadd"**,method = RequestMethod.***GET***)<br>    **public**String geoAdd()<br>    {<br>        **return****geoService**.geoAdd();<br>    }<br><br>    @ApiOperation(**"****获取经纬度坐标****geopos"**)<br>    @RequestMapping(value = **"/geopos"**,method = RequestMethod.***GET***)<br>    **public**Point position(String member)<br>    {<br>        **return****geoService**.position(member);<br>    }<br><br>    @ApiOperation(**"****获取经纬度生成的****base32****编码值****geohash"**)<br>    @RequestMapping(value = **"/geohash"**,method = RequestMethod.***GET***)<br>    **public**String hash(String member)<br>    {<br>        **return****geoService**.hash(member);<br>    }<br><br>    @ApiOperation(**"****获取两个给定位置之间的距离****"**)<br>    @RequestMapping(value = **"/geodist"**,method = RequestMethod.***GET***)<br>    **public**Distance distance(String member1, String member2)<br>    {<br>        **return****geoService**.distance(member1,member2);<br>    }<br><br>    @ApiOperation(**"****通过经度纬度查找北京王府井附近的****"**)<br>    @RequestMapping(value = **"/georadius"**,method = RequestMethod.***GET***)<br>    **public**GeoResults radiusByxy()<br>    {<br>        **return****geoService**.radiusByxy();<br>    }<br><br>    @ApiOperation(**"****通过地方查找附近****,****本例写死天安门作为地址****"**)<br>    @RequestMapping(value = **"/georadiusByMember"**,method = RequestMethod.***GET***)<br>    **public**GeoResults radiusByMember()<br>    {<br>        **return****geoService**.radiusByMember();<br>    }<br><br>}<br><br>

- GeoService
  > **package**com.atguigu.redis7.service;<br><br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.geo.Distance;<br>**import**org.springframework.data.geo.GeoResults;<br>**import**org.springframework.data.geo.Metrics;<br>**import**org.springframework.data.geo.Point;<br>**import**org.springframework.data.geo.Circle;<br>**import**org.springframework.data.redis.connection.RedisGeoCommands;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br>**import**org.springframework.web.bind.annotation.GetMapping;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br><br>**import**java.util.HashMap;<br>**import**java.util.List;<br>**import**java.util.Map;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-25 12:11<br> */<br>*@Service<br>@Slf4j<br>**public class**GeoService<br>{<br>    **public static final**String ***CITY***=**"city"**;<br><br>    @Autowired<br>    **private**RedisTemplate **redisTemplate**;<br><br>    **public**String geoAdd()<br>    {<br>        Map&lt;String, Point> map= **new**HashMap<>();<br>        map.put(**"****天安门****"**,**new**Point(116.403963,39.915119));<br>        map.put(**"****故宫****"**,**new**Point(116.403414 ,39.924091));<br>        map.put(**"****长城****"**,**new**Point(116.024067,40.362639));<br><br>        **redisTemplate**.opsForGeo().add(***CITY***,map);<br><br>        **return**map.toString();<br>    }<br><br>    **public**Point position(String member) {<br>        *//**获取经纬度坐标<br>*List&lt;Point> list= **this**.**redisTemplate**.opsForGeo().position(***CITY***,member);<br>        **return**list.get(0);<br>    }<br><br><br>    **public**String hash(String member) {<br>        *//geohash**算法生成的**base32**编码值<br>*List&lt;String> list= **this**.**redisTemplate**.opsForGeo().hash(***CITY***,member);<br>        **return**list.get(0);<br>    }<br><br><br>    **public**Distance distance(String member1, String member2) {<br>        *//**获取两个给定位置之间的距离<br>*Distance distance= **this**.**redisTemplate**.opsForGeo().distance(***CITY***,member1,member2, RedisGeoCommands.DistanceUnit.***KILOMETERS***);<br>        **return**distance;<br>    }<br><br>    **public**GeoResults radiusByxy() {<br>        *//**通过经度，纬度查找附近的**,**北京王府井位置**116.418017,39.914402<br>*Circle circle = **new**Circle(116.418017, 39.914402, Metrics.***KILOMETERS***.getMultiplier());<br>        *//**返回**50**条<br>*RedisGeoCommands.GeoRadiusCommandArgs args = RedisGeoCommands.GeoRadiusCommandArgs.*newGeoRadiusArgs*().includeDistance().includeCoordinates().sortAscending().limit(50);<br>        GeoResults&lt;RedisGeoCommands.GeoLocation&lt;String>> geoResults= **this**.**redisTemplate**.opsForGeo().radius(***CITY***,circle, args);<br>        **return**geoResults;<br>    }<br><br>    **public**GeoResults radiusByMember() {<br>        *//**通过地方查找附近<br>*String member=**"****天安门****"**;<br>        *//**返回**50**条<br>*RedisGeoCommands.GeoRadiusCommandArgs args = RedisGeoCommands.GeoRadiusCommandArgs.*newGeoRadiusArgs*().includeDistance().includeCoordinates().sortAscending().limit(50);<br>        *//**半径**10**公里内<br>*Distance distance=**new**Distance(10, Metrics.***KILOMETERS***);<br>        GeoResults&lt;RedisGeoCommands.GeoLocation&lt;String>> geoResults= **this**.**redisTemplate**.opsForGeo().radius(***CITY***,member, distance,args);<br>        **return**geoResults;<br>    }<br>}<br><br>

## bitmap

### 大厂真实面试题案例

#### 日活统计

#### 连续签到打卡

#### 最近一周的活跃用户

#### 统计指定用户一年之中的登陆天数

#### 某用户按照一年365天，哪几天登陆过？哪几天没有登陆？全年中登录的天数共计多少？

### 是什么
> ![示意图](../images/3e624c66795f0e48.png)<br>图片文字（OCR）：， 我 们 可 以 称 之 为 位 图 ） Bit arrays ()r Slmply bitmaps 00 到 00000 一 个 字 节 （ 一 个 byte ） = 8 位 上 图 山 许 许 多 多 的 小 格 子 组 成 ， 每 一 个 格 子 里 面 只 能 放 或 者 0 ， 用 它 来 判 断 Y / N 状 态 说 的 专 业 点 ， 每 一 个 个 小 格 子 就 是 一 个 个 bit
>
> 说明：用String类型作为底层数据结构实现的一种统计二值状态的数据类型
>
> 位图本质是数组，它是基于String数据类型的按位的操作。该数组由多个二进制位组成，每个二进制位都对应一个偏移量(我们可以称之为一个索引或者位格)。Bitmap支持的最大位数是2^32位，它可以极大的节约存储空间，使用512M内存就可以存储多大42.9亿的字节信息(2^32 = 4294967296)
>
> <br>

#### 一句话

- 由0和1状态表现的二进制位的bit数组

### 能干嘛

#### 用于状态统计

- Y、N，类似AtomicBoolean

#### 看需求

- 用户是否登陆过Y、N，比如京东每日签到送京豆

- 电影、广告是否被点击播放过

- 钉钉打卡上下班，签到统计

- 。。。。。。

### 京东签到领取京豆

#### 需求说明
> ![示意图](../images/2cd608b912e295ff.png)<br>图片文字（OCR）：zzyybuy 0 @ 签 到 成 功 ， 种 唐 分 京 筌 到 日 历 { 八 月 } 0 榷 您 得 凸 P S 员 匕 207 戏 与 动 0 东 爪 还 工 貝 与 牒 务 ． 20 信 返 蔌 轻 囵 0 爪 下 的 烹 0 0@開 生 岳 与 0 豆 00 的 包 0
>
> | 签到日历仅展示当月签到数据签到日历需展示最近连续签到天数假设当前日期是20210618，且20210616未签到若20210617已签到且0618未签到，则连续签到天数为1若20210617已签到且0618已签到，则连续签到天数为2连续签到天数越多，奖励越大所有用户均可签到截至2020年3月31日的12个月，京东年度活跃用户数3.87亿，同比增长24.8%，环比增长超2500万，此外，2020年3月移动端日均活跃用户数同比增长46%假设10%左右的用户参与签到，签到用户也高达3千万。。。。。。o(╥﹏╥)o |
> | --- |

#### 小厂方法，传统mysql方式

- 建表SQL
  > | **CREATE TABLE**user_sign<br>(<br>  **keyid**BIGINT **NOT NULL PRIMARY KEY**AUTO_INCREMENT,<br>  **user_key****VARCHAR**(200),**#****京东用户****ID<br>**sign_date DATETIME,**#****签到日期**(20210618)<br>  sign_count **INT**#连续签到天数<br>) |
  > | --- |
  > | **INSERT INTO**user_sign(user_key,sign_date,sign_count)<br>**VALUES**(**'20210618-xxxx-xxxx-xxxx-xxxxxxxxxxxx'**,**'2020-06-18 15:11:12'**,1); |
  > | **SELECT<br>**sign_count<br>**FROM<br>**user_sign<br>**WHERE<br>****user_key**= **'20210618-xxxx-xxxx-xxxx-xxxxxxxxxxxx'<br>****AND**sign_date **BETWEEN****'2020-06-17 00:00:00'****AND****'2020-06-18 23:59:59'<br>****ORDER BY<br>**sign_date **DESC<br>**LIMIT 1; |

- 困难和解决思路
  > 方法正确但是难以落地实现，o(╥﹏╥)o。
  >
  > 签到用户量较小时这么设计能行，但京东这个体量的用户（估算3000W签到用户，一天一条数据，一个月就是9亿数据）
  >
  > 对于京东这样的体量，如果一条签到记录对应着当日用记录，那会很恐怖......
  >
  > 如何解决这个痛点？
  >
  > 1 一条签到记录对应一条记录，会占据越来越大的空间。
  >
  > 2 一个月最多31天，刚好我们的int类型是32位，那这样一个int类型就可以搞定一个月，32位大于31天，当天来了位是1没来就是0。
  >
  > 3 一条数据直接存储一个月的签到记录，不再是存储一天的签到记录。

#### 大厂方法，基于Redis的Bitmaps实现签到日历

- 建表-按位-redis bitmap
  > 在签到统计时，每个用户一天的签到用1个bit位就能表示，
  >
  > 一个月（假设是31天）的签到情况用31个bit位就可以，一年的签到也只需要用365个bit位，根本不用太复杂的集合类型

### 命令复习，第二次
> ![示意图](../images/0d5fb47228e360c6.png)<br>图片文字（OCR）：命 令 setbit key offset val getbit key offset bitcount key start end bitop operation destkey key 给 肝 定 key 的 值 的 。 ffsetEd 直 val 获 指 定 k 盯 的 第 。 ffset 位 返 回 扌 旨 定 k 盯 中 [ st 引 tend ] 中 为 1 的 数 量 对 不 同 的 二 进 制 存 储 数 据 进 行 亻 篡 （ AND 、 （ 〕 R 、 NOT 、 XOR) 时 旬 复 杂 度 0 〔 1 〕 0 〔 1 〕

#### setbit

- setbit key offset value
  > <br>
  >
  > ![示意图](../images/f838867373a18a1f.png)<br>图片文字（OCR）：上 2 7 · 0 ． 0 · 1 ： 637 9 > SETB 工 T k1 1 1 （ integer) 0 127 ． 0 ． 0 ． 1 ： 6379 > SETB 工 k1 7 1 （ integer) 0 127 · 0 ． 0 · 1 ： 6379 > get kI 127 ． ． 0 ． 1 ： 6379 > ä*i*setbit kl 1 1 那 么 保 存 到 「 edis 后 的 数 庭 就 是 下 边 汶 个 样 子 这 里 存 的 是 数 据 这 里 存 的 是 下 标

- setbit 键   偏移位  只能零或者1 

- Bitmap的偏移量是从零开始算的

#### getbit

- getbit key offset

#### setbit和getbit案例说明

- 按照天
  > ![示意图](../images/310fb032bb9aaf85.png)<br>图片文字（OCR）：127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 1 127 ． O. O. 1 ： 6379 > 127 ． O. O. 1 ： 6379 > 1 27 1 6379 > 27 ． 0 0 ． 1 ． 6379 > setbit setbit setbit setbit setbit I I slgn. SIgn SIgn SIgn SIgn SIgn SIgn u1. 202106 0 ： u1: 202106 ： u1: 202106 ： u1: 202106 202106 u1. 202106 u1. 202106 u1 1 2 3 6 3 30 1 1 1 1 1
  >
  > ![示意图](../images/639d5a4bc8ef0949.png)<br>图片文字（OCR）：127 0 0 1 6379 > BITCOUNT sign u1: 202106 0 30 （ integer) 6 0 127 ． 0 0 1 6379 >

- 按照年
  > 按年去存储一个用户的签到情况，365 天只需要 365 / 8 ≈ 46 Byte，1000W 用户量一年也只需要 44 MB 就足够了。
  >
  > 假如是亿级的系统，
  >
  > 每天使用1个1亿位的Bitmap约占12MB的内存（10^8/8/1024/1024），10天的Bitmap的内存开销约为120MB，内存压力不算太高。在实际使用时，最好对Bitmap设置过期时间，让Redis自动删除不再需要的签到记录以节省内存开销。

#### bitmap的底层编码说明，get命令操作如何

- 实质是二进制的ascii编码对应

- redis里用type命令看看bitmap实质是什么类型？？？

- man ascii
  > <br>
  >
  > ![示意图](../images/05b8e498a1527e5d.png)<br>图片文字（OCR）：描 述 ASCII 是 美 国 对 于 信 息 交 换 的 标 准 代 码 ， 它 是 7 位 码 ， 许 多 8 位 码 （ 比 如 1 01 SOH 2 02 STX EOT 104 68 44 D 6 06 ACK 010 8 08 BS ISO 8859 ． 1 LinUX 作 为 它 们 的 下 半 部 分 。 对 应 的 国 际 ASSII 是 下 列 的 表 格 包 含 这 注 意 C 程 序 ， \X ， Oct 001 002 003 005 006 007 011 012 Manual a 128 ASCII 字 符 ． 扩 展 （ 转 义 ） Dec Hex Char Oct Dec Hex Char 100 64 40 @ 65 41 A 66 42 B 67 43 C 69 45 E 70 46 F 107 71 47 G 110 72 48 H 111 73 49 1 ISO 646 。 tO 的 默 认 字 符 集 ） 容 纳 ASCII 英 · ， O ] 蓄 004 4 04 5 7 000 0 OO NUL 3 03 07 9 09 HT ETX 05 ENQ BEL 101 102 103 105 106 10 OA LF 112 74 4A 」 e ascii(7) line 8 （ re s s h for hel ult)

- 设置命令
  > ![示意图](../images/c07d2e6b6e55838e.png)<br>图片文字（OCR）：1 1 127 unknown comma ERR 127 127 ． O. O. 1 ： 6379 > 127 ． O. O. 1 ． 6379 > setbit k1 1 1 127 ． O. O. 1 ： 6379 > setbit k1 7 1 0 0 1 ' 6379 > 01000001 上 面 命 的 二 进 制 表 示 刂 表 示 ` 000001 是 面 命 令 的 二 with args beginning with: O 6379 > get k1 0
  >
  > | 两个setbit命令对k1进行设置后，对应的二进制串就是0100 0001 |
  > | --- |
  > | 二进制串就是0100 0001对应的10进制就是65，所以见下图： |
  >
  > ![示意图](../images/a682fb0e330e6f75.png)<br>图片文字（OCR）：应 用 程 序 位 置 终 端 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 作 为 它 们 的 下 半 部 分 。 对 应 的 国 际 ASSII 是 O @ 1 01 SOH 2 02 STX 6 06 ACK 70 46 010 8 08 BS for hel 下 列 的 表 格 包 含 这 注 意 C 程 序 ， \X ， 128 ASCII 字 符 ． 扩 展 （ 转 义 ） 计 算 器 HEX DEC BIN 程 序 员 41 65 01C0 D001 Oct 001 002 003 005 006 007 011 012 013 014 Manual a Dec Hex Char Oct Dec He 004 4 04 5 7 000 0 OO NUL 3 03 07 9 09 HT ETX EOT 05 ENQ BEL 10 102 103 104 105 106 66 42 B 43 C 67 68 44 D 69 45 E 107 71 47 110 72 48 H 111 73 49 1 112 74 4A 」 113 75 4B K 114 76 4C L QWORD 8 5 2 0 h 7 4 ult) CE 9 6 3 10 OA LF 11 OB VT 12 OC FF e ascii( 刀 line 10 （ re S S tO

#### strlen
> ![示意图](../images/2f5b3e8937361c3d.png)<br>图片文字（OCR）：127 ． O. O. 1 ． 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit 0 127 ． O. O. 1 ． 6379 > STRLEN 1 127 ． 0 0 1 6379 > setbit 0 127 ． O O. 1 ． 6379 > STRLEN 2 127 0 0 1 6379 > k2 0 1 k2 7 1 k2 k2 8 1 2
>
> 不是字符串长度而是占据几个字节，超过8位后自己按照8位一组一byte再扩容

- 统计字节数占用多少

#### bitcount

- 全部键里面含有1的有多少个？
  > <br>
  >
  > ![示意图](../images/68b4cd64d184e76e.png)<br>图片文字（OCR）：127 ． O. O. 1 ． 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit k2 0 1 k2 1 1 k2 15 1 127 ． O. O. 1 ： 6379 > bitcount k2 3 0 127 ． O. O. 1 ： 6379 >

- 一年365天，全年天天登陆占用多少字节
  > <br>
  >
  > ![示意图](../images/870c6ff47e710329.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit 127 ． O. O. 1 ： 6379 > setbit k2 0 1 k2 1 1 k2 15 1 127 ． O. O. 1 ： 6379 > bitcount k2 3 127 ． O. O. 1 ： 6379 > setbit k2 364 1 0 127 0 0 1 6379 > BITCOUNT k2 127 0 0 1 6379 > STRLEN 2 46 127 ． 0 0 1 6379 >

#### bitop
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

### 案例实战见下一章，bitmap类型签到+结合布隆过滤器，案例升级

