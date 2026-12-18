# 布隆过滤器BloomFilter

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / 布隆过滤器BloomFilter

> [返回总目录](../README.md) · [返回分支](README.md)


## 先看看大厂真实需求+面试题反馈

### 现有50亿个电话号码，现有10万个电话号码，<br>如何要快速准确的判断这些电话号码是否已经存在？
> 我让你判断在50亿记录中有没有，不是让你存。 有就返回1，没有返回零。
>
> 1、通过数据库查询-------实现快速有点难。
>
> 2、数据预放到内存集合中：50亿*8字节大约40G，内存太大了。

### 判断是否存在，布隆过滤器了解过吗？

### 安全连接网址，全球数10亿的网址判断

### 黑名单校验，识别垃圾邮件

### 白名单校验，识别出合法用户进行后续处理

### ......

## 是什么

### 一句话

#### 由一个初值都为零的bit数组和多个哈希函数构成，<br>用来快速判断集合中是否存在某个元素
> ![示意图](../images/1b7d0aa776d15fb7.png)<br>图片文字（OCR）：布 隆 过 滤 器 初 始 状 态 0 0 0 0 0 0 0 0 0 0 0 0 0 12 0 13

#### 设计思想
> ![示意图](../images/1b7d0aa776d15fb7.png)<br>图片文字（OCR）：布 隆 过 滤 器 初 始 状 态 0 0 0 0 0 0 0 0 0 0 0 0 0 12 0 13
>
> | 目的 | 减少内存占用 |
> | --- | --- |
> | 方式 | 不保存数据信息，只是在内存中做一个是否存在的标记flag |

- 本质就是判断具体数据是否存在于一个大的集合中

### 备注

#### 布隆过滤器是一种类似set的数据结构，<br>只是统计结果在巨量数据下有点小瑕疵，不够完美
> 布隆过滤器（英语：Bloom Filter）是 1970 年由布隆提出的。
>
> 它实际上是一个很长的二进制数组(00000000)+一系列随机hash算法映射函数，主要用于判断一个元素是否在集合中。
>
> 通常我们会遇到很多要判断一个元素是否在某个集合中的业务场景，一般想到的是将集合中所有元素保存起来，然后通过比较确定。
>
> 链表、树、哈希表等等数据结构都是这种思路。但是随着集合中元素的增加，我们需要的存储空间也会呈现线性增长，最终达到瓶颈。同时检索速度也越来越慢，上述三种结构的检索时间复杂度分别为O(n),O(logn),O(1)。这个时候，布隆过滤器（Bloom Filter）就应运而生
>
> ![示意图](../images/daf47c149d52b304.png)<br>图片文字（OCR）：布 隆 过 滤 器 _ 类 似 于 bit 数 组

## 能干嘛-特点考点

### 高效地插入和查询，占用空间少，返回的结果是不确定性+不够完美。
> ![示意图](../images/1b7d0aa776d15fb7.png)<br>图片文字（OCR）：布 隆 过 滤 器 初 始 状 态 0 0 0 0 0 0 0 0 0 0 0 0 0 12 0 13
>
> | 目的 | 减少内存占用 |
> | --- | --- |
> | 方式 | 不保存数据信息，只是在内存中做一个是否存在的标记flag |

### 重点

#### 一个元素如果判断结果：<br>存在时，元素不一定存在，<br>但是判断结果为<br>不存在时，则一定不存在。

### 布隆过滤器可以添加元素，但是不能删除元素，<br>由于涉及hashcode判断依据，删掉元素会导致误判率增加。

### 小总结

#### 有，是可能有

#### 无，是肯定无

- 可以保证的是，<br>如果布隆过滤器判断一个元素不在一个集合中，那这个元素一定不会在集合中

## 布隆过滤器原理

### 布隆过滤器实现原理和数据结构

#### 原理
> 布隆过滤器原理
>
> 布隆过滤器(Bloom Filter) 是一种专门用来解决去重问题的高级数据结构。
>
> 实质就是一个大型***位数组***和几个不同的无偏hash函数(无偏表示分布均匀)。由一个初值都为零的bit数组和多个个哈希函数构成，用来快速判断某个数据是否存在。但是跟 HyperLogLog 一样，它也一样有那么一点点不精确，也存在一定的误判概率
>
> ![示意图](../images/1b7d0aa776d15fb7.png)<br>图片文字（OCR）：布 隆 过 滤 器 初 始 状 态 0 0 0 0 0 0 0 0 0 0 0 0 0 12 0 13

#### 添加key、查询key
> ![示意图](../images/1b7d0aa776d15fb7.png)<br>图片文字（OCR）：布 隆 过 滤 器 初 始 状 态 0 0 0 0 0 0 0 0 0 0 0 0 0 12 0 13
>
> 添加key时
>
> 使用多个hash函数对key进行hash运算得到一个整数索引值，对位数组长度进行取模运算得到一个位置，
>
> 每个hash函数都会得到一个不同的位置，将这几个位置都置1就完成了add操作。
>
> 查询key时
>
> 只要有其中一位是零就表示这个key不存在，但如果都是1，则不一定存在对应的key。
>
> ***结论：*****有，是可能有                      无，是肯定无**

#### hash冲突导致数据不精准
> 当有变量被加入集合时，通过N个映射函数将这个变量映射成位图中的N个点，
>
> 把它们置为 1（假定有两个变量都通过 3 个映射函数）。
>
> ![示意图](../images/b7e349e669d6f772.png)<br>图片文字（OCR）：Obj1 Fun2 j2 Fun3
>
> | 查询某个变量的时候我们只要看看这些点是不是都是 1， 就可以大概率知道集合中有没有它了 如果这些点，**有任何一个为零则被查询变量一定不在，**如果都是 1，则被查询变量很可能存在，为什么说是可能存在，而不是一定存在呢？那是因为映射函数本身就是散列函数，散列函数是会有碰撞的。（见上图3号坑两个对象都1） |
> | --- |
>
> ![示意图](../images/f9a233c3e34c5c4b.png)<br>图片文字（OCR）：正 是 基 于 布 隆 过 滤 器 的 快 速 检 氵 则 特 我 们 可 以 在 把 数 据 写 入 数 据 库 时 ， 使 布 隆 过 滤 器 做 个 标 记 。 当 缓 存 缺 失 后 ， 应 用 查 询 数 据 库 时 ， 可 以 通 过 查 询 布 隆 过 滤 器 快 涑 判 断 数 据 是 否 存 在 。 如 果 不 存 在 ， 就 不 用 冉 去 数 据 库 中 查 询 了 。 这 样 一 来 ， 即 使 发 生 缓 存 穿 透 了 ， 大 量 请 求 只 会 查 询 Redis 和 布 隆 过 滤 器 ， 而 不 会 积 压 到 数 据 库 ， 也 就 不 会 影 响 数 据 库 的 正 常 运 行 。 布 隆 过 滤 器 可 以 亻 吏 用 Redis 实 现 ， 本 身 就 能 承 担 较 大 的 并 发 访 问 压 力 。

#### hash冲突导致数据不精准2

- 哈希函数
  > 哈希函数的概念是：将任意大小的输入数据转换成特定大小的输出数据的函数，转换后的数据称为哈希值或哈希编码，也叫散列值
  >
  > ![示意图](../images/0241d9d2b3e9a631.png)<br>图片文字（OCR）：输 入 Tom Jack Linda Barry 输 出 DF35G8 56E5RD Hash 丶 Functi0ty / 7483DF 3F4DV4
  >
  > 如果两个散列值是不相同的（根据同一函数）那么这两个散列值的原始输入也是不相同的。
  >
  > 这个特性是散列函数具有确定性的结果，具有这种性质的散列函数称为单向散列函数。
  >
  > 散列函数的输入和输出不是唯一对应关系的，如果两个散列值相同，两个输入值很可能是相同的，但也可能不同，
  >
  > 这种情况称为“散列碰撞（collision）”。
  >
  > 用 hash表存储大数据量时，空间效率还是很低，当只有一个 hash 函数时，还很容易发生哈希碰撞。

- Java中hash冲突java案例
  > **public class**HashCodeConflictDemo<br>{<br>    **public static void**main(String[] args)<br>    {<br>        Set&lt;Integer> hashCodeSet = **new**HashSet<>();<br><br>        **for**(**int**i = 0; i <200000; i++) {<br>            **int**hashCode = **new**Object().hashCode();<br>            **if**(hashCodeSet.contains(hashCode)) {<br>                System.***out***.println(**"****出现了重复的****hashcode: "**+hashCode+**"****\t****运行到****"**+i);<br>                **break**;<br>            }<br>            hashCodeSet.add(hashCode);<br>        }
  >
  > System.***out***.println(**"Aa"**.hashCode());<br>System.***out***.println(**"BB"**.hashCode());<br>System.***out***.println(**"****柳柴****"**.hashCode());<br>System.***out***.println(**"****柴柕****"**.hashCode());
  >
  > <br>    }<br>}

### 使用3步骤

#### 初始化bitmap
> <br>
>
> 布隆过滤器 本质上 是由长度为 m 的位向量或位列表（仅包含 0 或 1 位值的列表）组成，最初所有的值均设置为 0
>
> <br>
>
> ![示意图](../images/a1f2716e52f528f8.png)<br>图片文字（OCR）：0 布 0 过 滤 器 叨 始 化 6 9

#### 添加占坑位
> 当我们向布隆过滤器中添加数据时，为了尽量地址不冲突，会使用多个 hash 函数对 key 进行运算，算得一个下标索引值，然后对位数组长度进行取模运算得到一个位置，每个 hash 函数都会算得一个不同的位置。再把位数组的这几个位置都置为 1 就完成了 add 操作。
>
> 例如，我们添加一个字符串wmyskxz，对字符串进行多次hash(key) → 取模运行→ 得到坑位
>
> ![示意图](../images/d41bd6a91535dd39.png)<br>图片文字（OCR）：0 布 隆 过 滤 器 _ add 操 作 wmyskxz O 。 0

#### 判断是否存在
> 向布隆过滤器查询某个key是否存在时，先把这个 key 通过相同的多个 hash 函数进行运算，查看对应的位置是否都为 1，
>
> 只要有一个位为零，那么说明布隆过滤器中这个 key 不存在；
>
> 如果这几个位置全都是 1，那么说明极有可能存在；
>
> 因为这些位置的 1 可能是因为其他的 key 存在导致的，也就是前面说过的hash冲突。。。。。
>
> 就比如我们在 add 了字符串wmyskxz数据之后，很明显下面1/3/5 这几个位置的 1 是因为第一次添加的 wmyskxz 而导致的；
>
> 此时我们查询一个没添加过的不存在的字符串inexistent-key，它有可能计算后坑位也是1/3/5 ，这就是误判了......笔记见最下面
>
> ![示意图](../images/955c1f090883fb3c.png)<br>图片文字（OCR）：0 布 隆 过 滤 器 _ add 操 作 wmyskxz O 。 0
>
> ![示意图](../images/ae9510399f2330c8.png)<br>图片文字（OCR）：布 隆 过 滤 器 _ 查 询 不 存 在 的 key 时 存 在 误 判 inexistent—key

### 布隆过滤器误判率，为什么不要删除
> 布隆过滤器的误判是指多个输入经过哈希之后在相同的bit位置1了，这样就无法判断究竟是哪个输入产生的，
>
> 因此误判的根源在于相同的 bit 位被多次映射且置 1。
>
> 这种情况也造成了布隆过滤器的删除问题，因为布隆过滤器的每一个 bit 并不是独占的，很有可能多个元素共享了某一位。
>
> 如果我们直接删除这一位的话，会影响其他的元素
>
> 特性
>
> 布隆过滤器可以添加元素，但是不能删除元素。因为删掉元素会导致误判率增加。

### 小总结

#### 是否存在

- 有，是很可能有

- 无，是肯定无，100%无

#### 使用时最好不要让实际元素数量远大于初始化数量，一次给够避免扩容

#### 当实际元素数量超过初始化数量时，应该对布隆过滤器进行重建，<br>重新分配一个 size 更大的过滤器，再将所有的历史元素批量 add 进行

## 布隆过滤器的使用场景

### 解决缓存穿透的问题，和redis结合bitmap使用
> ***缓存穿透是什么***
>
> 一般情况下，先查询缓存redis是否有该条数据，缓存中没有时，再查询数据库。
>
> 当数据库也不存在该条数据时，每次查询都要访问数据库，这就是缓存穿透。
>
> 缓存透带来的问题是，当有大量请求查询数据库不存在的数据时，就会给数据库带来压力，甚至会拖垮数据库。
>
> **可以使用布隆过滤器解决缓存穿透的问题**
>
> 把已存在数据的key存在布隆过滤器中，相当于redis前面挡着一个布隆过滤器。
>
> 当有新的请求时，先到布隆过滤器中查询是否存在：
>
> 如果布隆过滤器中不存在该条数据则直接返回；
>
> 如果布隆过滤器中已存在，才去查询缓存redis，如果redis里没查询到则再查询Mysql数据库
>
> ![示意图](../images/077f60ee9be14e73.png)<br>图片文字（OCR）：台 ， 不 存 在 ， 吧 流 量 提 前 样 截 在 redis 之 前 8100mFi lter 查 是 存 在 是 ， 可 能 有 redis

### 黑名单校验，识别垃圾邮件
> 发现存在黑名单中的，就执行特定操作。比如：识别垃圾邮件，只要是邮箱在黑名单中的邮件，就识别为垃圾邮件。
>
> 假设黑名单的数量是数以亿计的，存放起来就是非常耗费存储空间的，布隆过滤器则是一个较好的解决方案。
>
> 把所有黑名单都放在布隆过滤器中，在收到邮件时，判断邮件地址是否在布隆过滤器中即可。

### 安全连接网址，全球上10亿的网址判断

### 。。。。。。

## 尝试手写布隆过滤器，<br>结合bitmap自研一下体会思想

### 结合bitmap类型手写一个简单的布隆过滤器，体会设计思想

### 整体架构
> ![示意图](../images/dae97f95d2a74d89.png)<br>图片文字（OCR）：MySQL 孬 J 丷 叭 布 隆 过 滤 器 布 烽 过 滤 器 初 始 状 态 0 0 0 0 2 C 0 0 0 0 O 0 二 进 制 数 组 构 建 过 程 1 预 加 载 符 合 条 件 的 记 录 2 计 筻 每 条 记 录 hash 值 3 计 筻 hash 值 对 应 的 bitmap 数 组 亻 立 置 4 修 改 亻 自 为 1 5 0 12 0 13 6 hash id ： 18770531 查 找 元 素 是 否 存 在 的 过 程 ： 1 、 计 算 元 素 的 hash 值 hashfÄ:331780 2 、 计 算 hash 值 对 应 二 进 制 数 组 的 位 置 3 、 找 到 数 组 中 对 应 亻 立 置 的 值 ， 0 代 表 不 存 在 ， 1 代 表 存 在

### 步骤设计

#### redis的setbit/getbit
> ![示意图](../images/80194043c5d00cdb.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > GETBIT whitelistCustomer 1 0 1 127 ． 0 ． 0 ． 七 6379 > keys hitelistCustomer 1 customer: 10 k2 taobao: ip list customer: 11 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > redis 自 带 的 二 进 制 数 组 bitm 叩 布隆 过 器 NNwhiteIistCustomer 在 1772 的 8690 逑 个 位 罟 有 1 表 示 有 “ stomer ： 11 逑 个 用 户 存 在 ， key:customer:11 寸 亢 index ： 1772098756 127 ． 0 ． 0 ． strlng 七 6379 > type whitelistCustomer W 1 e IS u S omer 1772098690

#### setBit的构建过程

- @PostConstruct初始化白名单数据

- 计算元素的hash值

- 通过上一步hash值算出对应的二进制数组的坑位

- 将对应坑位的值的修改为数字1，表示存在

#### getBit查询是否存在

- 计算元素的hash值

- 通过上一步hash值算出对应的二进制数组的坑位

- 返回对应坑位的值，零表示无，1表示存在

### springboot+redis+mybatis案例基础<br>与一键编码环境整合

#### MyBatis 通用 Mapper4

- mybatis-generator

  - http://mybatis.org/generator/

- MyBatis 通用 Mapper4官网

  - https://github.com/abel533/Mapper

- 一键生成

  - t_customer用户表SQL
    > CREATE TABLE `t_customer` (
    >
    > `id` int(20) NOT NULL AUTO_INCREMENT,
    >
    > `cname` varchar(50) NOT NULL,
    >
    > `age` int(10) NOT NULL,
    >
    > `phone` varchar(20) NOT NULL,
    >
    > `sex` tinyint(4) NOT NULL,
    >
    > `birth` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    >
    > PRIMARY KEY (`id`),
    >
    > KEY `idx_cname` (`cname`)
    >
    > ) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4

  - 建springboot的Module

    - mybatis_generator

  - 改POM
    > *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redis7</**groupId**><br>    <**artifactId**>mybatis_generator</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.10</**version**><br>        <**relativePath**/><br>    </**parent**><br><br><br>    <**properties**><br>        *&lt;!--**依赖版本号**--><br>*<**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**java.version**>1.8</**java.version**><br>        <**hutool.version**>5.5.8</**hutool.version**><br>        <**druid.version**>1.1.18</**druid.version**><br>        <**mapper.version**>4.1.5</**mapper.version**><br>        <**pagehelper.version**>5.1.4</**pagehelper.version**><br>        <**mysql.version**>5.1.39</**mysql.version**><br>        <**swagger2.version**>2.9.2</**swagger2.version**><br>        <**swagger-ui.version**>2.9.2</**swagger-ui.version**><br>        <**mybatis.spring.version**>2.1.3</**mybatis.spring.version**><br>    </**properties**><br><br><br>    <**dependencies**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br><br>        *&lt;!--Mybatis**通用**mapper tk**单独使用，自己带着版本号**--><br>*<**dependency**><br>            <**groupId**>org.mybatis</**groupId**><br>            <**artifactId**>mybatis</**artifactId**><br>            <**version**>3.4.6</**version**><br>        </**dependency**><br>        *&lt;!--mybatis-spring--><br>*<**dependency**><br>            <**groupId**>org.mybatis.spring.boot</**groupId**><br>            <**artifactId**>mybatis-spring-boot-starter</**artifactId**><br>            <**version**>${mybatis.spring.version}</**version**><br>        </**dependency**><br>        *&lt;!-- Mybatis Generator --><br>*<**dependency**><br>            <**groupId**>org.mybatis.generator</**groupId**><br>            <**artifactId**>mybatis-generator-core</**artifactId**><br>            <**version**>1.4.0</**version**><br>            <**scope**>compile</**scope**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>        *&lt;!--**通用**Mapper--><br>*<**dependency**><br>            <**groupId**>tk.mybatis</**groupId**><br>            <**artifactId**>mapper</**artifactId**><br>            <**version**>${mapper.version}</**version**><br>        </**dependency**><br>        *&lt;!--persistence--><br>*<**dependency**><br>            <**groupId**>javax.persistence</**groupId**><br>            <**artifactId**>persistence-api</**artifactId**><br>            <**version**>1.0.2</**version**><br>        </**dependency**><br><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>            <**exclusions**><br>                <**exclusion**><br>                    <**groupId**>org.junit.vintage</**groupId**><br>                    <**artifactId**>junit-vintage-engine</**artifactId**><br>                </**exclusion**><br>            </**exclusions**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**resources**><br>            <**resource**><br>                <**directory**>${basedir}/src/main/java</**directory**><br>                <**includes**><br>                    <**include**>**/*.xml</**include**><br>                </**includes**><br>            </**resource**><br>            <**resource**><br>                <**directory**>${basedir}/src/main/resources</**directory**><br>            </**resource**><br>        </**resources**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>                <**configuration**><br>                    <**excludes**><br>                        <**exclude**><br>                            <**groupId**>org.projectlombok</**groupId**><br>                            <**artifactId**>lombok</**artifactId**><br>                        </**exclude**><br>                    </**excludes**><br>                </**configuration**><br>            </**plugin**><br>            <**plugin**><br>                <**groupId**>org.mybatis.generator</**groupId**><br>                <**artifactId**>mybatis-generator-maven-plugin</**artifactId**><br>                <**version**>1.3.6</**version**><br>                <**configuration**><br>                    <**configurationFile**>${basedir}/src/main/resources/generatorConfig.xml</**configurationFile**><br>                    <**overwrite**>true</**overwrite**><br>                    <**verbose**>true</**verbose**><br>                </**configuration**><br>                <**dependencies**><br>                    <**dependency**><br>                        <**groupId**>mysql</**groupId**><br>                        <**artifactId**>mysql-connector-java</**artifactId**><br>                        <**version**>${mysql.version}</**version**><br>                    </**dependency**><br>                    <**dependency**><br>                        <**groupId**>tk.mybatis</**groupId**><br>                        <**artifactId**>mapper</**artifactId**><br>                        <**version**>${mapper.version}</**version**><br>                    </**dependency**><br>                </**dependencies**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br></**project**>

  - 写YML

    - 无

  - mgb配置相关src\main\resources路径下新建

    - config.properties

      - 内容
        > *#t_customer**表包名<br>***package.name**=**com.atguigu.redis7****<br><br>****jdbc.driverClass**= **com.mysql.jdbc.Driver<br>****jdbc.url**= **jdbc:mysql://localhost:3306/bigdata<br>****jdbc.user**= **root<br>****jdbc.password**=**123456**

    - generatorConfig.xml

      - 内容
        > *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>***&lt;!DOCTYPE********generatorConfiguration****<br>****PUBLIC********"-//mybatis.org//DTD MyBatis Generator Configuration 1.0//EN"****<br>****"http://mybatis.org/dtd/mybatis-generator-config_1_0.dtd"*****><br><br>***<**generatorConfiguration**><br>    <**properties****resource****="config.properties"**/><br><br>    <**context****id****="Mysql"****targetRuntime****="MyBatis3Simple"****defaultModelType****="flat"**><br>        <**property****name****="beginningDelimiter"****value****="`"**/><br>        <**property****name****="endingDelimiter"****value****="`"**/><br><br>        <**plugin****type****="tk.mybatis.mapper.generator.MapperPlugin"**><br>            <**property****name****="mappers"****value****="tk.mybatis.mapper.common.Mapper"**/><br>            <**property****name****="caseSensitive"****value****="true"**/><br>        </**plugin**><br><br>        <**jdbcConnection****driverClass****="${jdbc.driverClass}"<br>****connectionURL****="${jdbc.url}"<br>****userId****="${jdbc.user}"<br>****password****="${jdbc.password}"**><br>        </**jdbcConnection**><br><br>        <**javaModelGenerator****targetPackage****="${package.name}.entities"****targetProject****="src/main/java"**/><br><br>        <**sqlMapGenerator****targetPackage****="${package.name}.mapper"****targetProject****="src/main/java"**/><br><br>        <**javaClientGenerator****targetPackage****="${package.name}.mapper"****targetProject****="src/main/java"****type****="XMLMAPPER"**/><br><br>        <**table tableName="t_customer" domainObjectName="Customer"**><br>            <**generatedKey column="id" sqlStatement="JDBC"**/><br>        </**table**><br>    </**context**><br></**generatorConfiguration**>

  - 一键生成
    > ![示意图](../images/d269368ab71e2889.png)<br>图片文字（OCR）：0 〕 Pr0Ject dtx in action2 0 \ d “ S 。 \ 」 巳 帽 儲 in 巳 曰 Pr dtx order8001 eureka server7001 mybatis_generator 0 0 0 0 com•zzw.dtx.order 0 entltles > Order 0 mapper 可 OrderMapper OrderMapper.xml 〔 on g 舁 ro 舁 t 吧 s generatorConfig.xml 1 2 3 4 5 6 7 〔 on g ro 舁 t 吧 s # 方 包 名 package · name.com/ggyy.dtx.order jdbc.driverC1as com.mysql.jdbc jdbc.url jdbc ： mys •//10ca1host:33Ø6/tx rOOt jdbc.password = 123456 generatorConfig.xml generatorconflguration 匚 巳 对 password="${j c · &lt;/jdbcconnection> < j avamode1Generator targetP ka Maven Pr0Jects 0 in actlon2 〔 root 〕 dtx order8001 eureka server7001 V mybatis_generator Lifecycle Plugins ssword } " ntities" er" targ 25 / 舁 om m 《 28 舁 om m 《 m External Libranes 39 t s and Consoles 32 34 36 < sq1mapGenerator targetPa age= < j avaC1ientGenerator tar etpack ${package · .map ge="${package.name} mapper" t%clean .org/apache.maven.plugin compiler .org 〔 h 已 m 引 吧 n ． 司 〔 ； eploy .org/apache.maven.plug 〔 0 stall .org/apache.maven.plugi 亡 」 r .org/apache.maven.plugins: mybatis-generator 〔 arg•mybatis mybatis-generator ： generate mybatis-generator.help .org 舁 a 匚 卜 已 mav 巳 n ． 司 〔 ； Slte @rg 〔 卜 已 m '•' 巳 n ． 司 凵 gins ： spring-boot .org/springframew ； surefire .org 〔 h 已 m 引 吧 n ． 司 凵 Dependencies ktablé tab1eName= "tx 0 r er" domainobj ectName= "Order " < generatedKey column= " id " sqlstatement= " 〕 DBC " / > table> &lt;/context> < /generatorconfiguration >

    - 双击插件mybatis-generator:gererate，一键生成<br>生成entity+mapper接口+xml实现SQL

#### SpringBoot + Mybatis + Redis缓存实战编码

- 建Module

  - 改造我们的redis7_study工程

- POM
  > *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redis7</**groupId**><br>    <**artifactId**>redis7_study</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.10</**version**><br>        <**relativePath**/><br>    </**parent**><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**junit.version**>4.12</**junit.version**><br>        <**log4j.version**>1.2.17</**log4j.version**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>    </**properties**><br><br>    <**dependencies**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        *&lt;!--jedis--><br>*<**dependency**><br>            <**groupId**>redis.clients</**groupId**><br>            <**artifactId**>jedis</**artifactId**><br>            <**version**>4.3.1</**version**><br>        </**dependency**><br>        *&lt;!--lettuce--><br>        &lt;!--&lt;dependency><br>            &lt;groupId>io.lettuce&lt;/groupId><br>            &lt;artifactId>lettuce-core&lt;/artifactId><br>            &lt;version>6.2.1.RELEASE&lt;/version><br>        &lt;/dependency>--><br>        &lt;!--SpringBoot**与**Redis**整合依赖**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-data-redis</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.apache.commons</**groupId**><br>            <**artifactId**>commons-pool2</**artifactId**><br>        </**dependency**><br>        *&lt;!--swagger2--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger2</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger-ui</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        *&lt;!--Mysql**数据库驱动**--><br>*<**dependency**><br>            <**groupId**>mysql</**groupId**><br>            <**artifactId**>mysql-connector-java</**artifactId**><br>            <**version**>5.1.47</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**集成**druid**连接池**--><br>*<**dependency**><br>            <**groupId**>com.alibaba</**groupId**><br>            <**artifactId**>druid-spring-boot-starter</**artifactId**><br>            <**version**>1.1.10</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>com.alibaba</**groupId**><br>            <**artifactId**>druid</**artifactId**><br>            <**version**>1.1.16</**version**><br>        </**dependency**><br>        *&lt;!--mybatis**和**springboot**整合**--><br>*<**dependency**><br>            <**groupId**>org.mybatis.spring.boot</**groupId**><br>            <**artifactId**>mybatis-spring-boot-starter</**artifactId**><br>            <**version**>1.3.0</**version**><br>        </**dependency**><br>        *&lt;!--hutool--><br>*<**dependency**><br>            <**groupId**>cn.hutool</**groupId**><br>            <**artifactId**>hutool-all</**artifactId**><br>            <**version**>5.2.3</**version**><br>        </**dependency**><br>        *&lt;!--persistence--><br>*<**dependency**><br>            <**groupId**>javax.persistence</**groupId**><br>            <**artifactId**>persistence-api</**artifactId**><br>            <**version**>1.0.2</**version**><br>        </**dependency**><br>        *&lt;!--**通用**Mapper--><br>*<**dependency**><br>            <**groupId**>tk.mybatis</**groupId**><br>            <**artifactId**>mapper</**artifactId**><br>            <**version**>4.1.5</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-autoconfigure</**artifactId**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**junit/devtools/test/log4j/lombok/--><br>*<**dependency**><br>            <**groupId**>junit</**groupId**><br>            <**artifactId**>junit</**artifactId**><br>            <**version**>${junit.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>log4j</**groupId**><br>            <**artifactId**>log4j</**artifactId**><br>            <**version**>${log4j.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**>

- YML
  > **server.port**=**7777<br><br>****spring.application.name**=**redis7_study<br><br>***# ========================logging=====================<br>***logging.level.root**=**info<br>****logging.level.com.atguigu.redis7**=**info<br>****logging.pattern.console**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n <br><br>****logging.file.name**=**D:/mylogs2023/redis7_study.log<br>****logging.pattern.file**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n<br><br>***# ========================swagger=====================<br>***spring.swagger2.enabled**=**true<br>***#**在**springboot2.6.X**结合**swagger2.9.X**会提示**documentationPluginsBootstrapper**空指针异常，<br>**#**原因是在**springboot2.6.X**中将**SpringMVC**默认路径匹配策略从**AntPathMatcher**更改为**PathPatternParser**，<br>**#**导致出错，解决办法是**matching-strategy**切换回之前**ant_path_matcher<br>***spring.mvc.pathmatch.matching-strategy**=*ant_path_matcher<br><br>**# ========================redis**单机**=====================<br>***spring.redis.database**=**0<br>***#**修改为自己真实**IP<br>***spring.redis.host**=**192.168.111.185<br>****spring.redis.port**=**6379<br>****spring.redis.password**=**111111<br>****spring.redis.lettuce.pool.max-active**=**8<br>****spring.redis.lettuce.pool.max-wait**=**-1ms<br>****spring.redis.lettuce.pool.max-idle**=**8<br>****spring.redis.lettuce.pool.min-idle**=**0<br><br>***# ========================alibaba.druid=====================<br>***spring.datasource.type**=**com.alibaba.druid.pool.DruidDataSource<br>spring.datasource.driver-class-name**=**com.mysql.jdbc.Driver<br>spring.datasource.url**=**jdbc:mysql://localhost:3306/bigdata?useUnicode=true&characterEncoding=utf-8&useSSL=false<br>spring.datasource.username**=**root<br>spring.datasource.password**=**123456<br>spring.datasource.druid.test-while-idle**=**false<br><br>***# ========================mybatis===================<br>***mybatis.mapper-locations**=**classpath:mapper/*.xml<br>mybatis.type-aliases-package**=**com.atguigu.redis7.entities****<br><br>***# ========================redis**集群**=====================<br>#spring.redis.password=111111<br>##**获取失败 最大重定向次数<br>**#spring.redis.cluster.max-redirects=3<br>#spring.redis.lettuce.pool.max-active=8<br>#spring.redis.lettuce.pool.max-wait=-1ms<br>#spring.redis.lettuce.pool.max-idle=8<br>#spring.redis.lettuce.pool.min-idle=0<br>##**支持集群拓扑动态感应刷新**,**自适应拓扑刷新是否使用所有可用的更新，默认**false**关闭<br>**#spring.redis.lettuce.cluster.refresh.adaptive=true<br>##**定时刷新<br>**#spring.redis.lettuce.cluster.refresh.period=2000<br>#spring.redis.cluster.nodes=192.168.111.185:6381,192.168.111.185:6382,192.168.111.172:6383,192.168.111.172:6384,192.168.111.184:6385,192.168.111.184:6386*

  - \src\main\resources\目录下新建mapper文件夹并拷贝CustomerMapper.xml

- 主启动
  > **package**com.atguigu.redis7;<br><br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br>**import**tk.mybatis.spring.annotation.MapperScan;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-10 23:39<br> */<br>*@SpringBootApplication<br>@MapperScan(**"com.atguigu.redis7.mapper"**) *//import tk.mybatis.spring.annotation.MapperScan;<br>***public class**Redis7Study7777<br>{<br>    **public static void**main(String[] args)<br>    {<br>        SpringApplication.*run*(Redis7Study7777.**class**,args);<br>    }<br>}<br><br>

- 业务类

  - 干活

    - 数据库表t_customer是否OK

    - entity

      - 上一步自动生成的拷贝过来Customer
        > **package**com.atguigu.redis7.entities;<br><br>**import**javax.persistence.GeneratedValue;<br>**import**javax.persistence.Id;<br>**import**javax.persistence.Table;<br>**import**java.io.Serializable;<br>**import**java.util.Date;<br><br>@Table(name = **"t_customer"**)<br>**public class**Customer **implements**Serializable<br>{<br>    @Id<br>    @GeneratedValue(generator = **"JDBC"**)<br>    **private**Integer **id**;<br><br>    **private**String **cname**;<br><br>    **private**Integer **age**;<br><br>    **private**String **phone**;<br><br>    **private**Byte **sex**;<br><br>    **private**Date **birth**;<br><br>    **public**Customer()<br>    {<br>    }<br><br>    **public**Customer(Integer id, String cname)<br>    {<br>        **this**.**id**= id;<br>        **this**.**cname**= cname;<br>    }<br><br>    */**<br>     *****@return****id<br>     */<br>***public**Integer getId() {<br>        **return****id**;<br>    }<br><br>    */**<br>     *****@param******id<br>*****/<br>***public void**setId(Integer id) {<br>        **this**.**id**= id;<br>    }<br><br>    */**<br>     *****@return****cname<br>     */<br>***public**String getCname() {<br>        **return****cname**;<br>    }<br><br>    */**<br>     *****@param******cname<br>*****/<br>***public void**setCname(String cname) {<br>        **this**.**cname**= cname;<br>    }<br><br>    */**<br>     *****@return****age<br>     */<br>***public**Integer getAge() {<br>        **return****age**;<br>    }<br><br>    */**<br>     *****@param******age<br>*****/<br>***public void**setAge(Integer age) {<br>        **this**.**age**= age;<br>    }<br><br>    */**<br>     *****@return****phone<br>     */<br>***public**String getPhone() {<br>        **return****phone**;<br>    }<br><br>    */**<br>     *****@param******phone<br>*****/<br>***public void**setPhone(String phone) {<br>        **this**.**phone**= phone;<br>    }<br><br>    */**<br>     *****@return****sex<br>     */<br>***public**Byte getSex() {<br>        **return****sex**;<br>    }<br><br>    */**<br>     *****@param******sex<br>*****/<br>***public void**setSex(Byte sex) {<br>        **this**.**sex**= sex;<br>    }<br><br>    */**<br>     *****@return****birth<br>     */<br>***public**Date getBirth() {<br>        **return****birth**;<br>    }<br><br>    */**<br>     *****@param******birth<br>*****/<br>***public void**setBirth(Date birth) {<br>        **this**.**birth**= birth;<br>    }<br><br>    @Override<br>    **public**String toString()<br>    {<br>        **return****"Customer{"**+<br>                **"id="**+ **id**+<br>                **", cname='"**+ **cname**+ **'****\'****'**+<br>                **", age="**+ **age**+<br>                **", phone='"**+ **phone**+ **'****\'****'**+<br>                **", sex="**+ **sex**+<br>                **", birth="**+ **birth**+<br>                **'}'**;<br>    }<br>}

    - mapper接口
      > **package**com.atguigu.redis7.mapper;<br><br>**import**com.atguigu.redis7.entities.Customer;<br>**import**tk.mybatis.mapper.common.Mapper;<br><br>**public interface**CustomerMapper **extends**Mapper&lt;Customer> {<br>}<br><br><br>

    - mapperSQL文件
      > *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>***&lt;!DOCTYPE********mapper********PUBLIC********"-//mybatis.org//DTD Mapper 3.0//EN"********"http://mybatis.org/dtd/mybatis-3-mapper.dtd"*****><br>***<**mapper****namespace****="com.atguigu.redis7.mapper.CustomerMapper"**><br>  <**resultMap****id****="BaseResultMap"****type****="com.atguigu.redis7.entities.Customer"**><br>    *&lt;!--<br>      WARNING - @mbg.generated<br>    --><br>*<**id****column****="id"****jdbcType****="INTEGER"****property****="id"**/><br>    <**result****column****="cname"****jdbcType****="VARCHAR"****property****="cname"**/><br>    <**result****column****="age"****jdbcType****="INTEGER"****property****="age"**/><br>    <**result****column****="phone"****jdbcType****="VARCHAR"****property****="phone"**/><br>    <**result****column****="sex"****jdbcType****="TINYINT"****property****="sex"**/><br>    <**result****column****="birth"****jdbcType****="TIMESTAMP"****property****="birth"**/><br>  </**resultMap**><br></**mapper**>

    - service类
      > **package**com.atguigu.redis7.service;<br><br>**import**com.atguigu.redis7.entities.Customer;<br>**import**com.atguigu.redis7.mapper.CustomerMapper;<br>**import**com.atguigu.redis7.utils.CheckUtils;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.PostConstruct;<br>**import**javax.annotation.Resource;<br>**import**java.util.concurrent.*;<br>**import**java.util.concurrent.atomic.AtomicInteger;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-23 13:55<br> */<br>*@Service<br>@Slf4j<br>**public class**CustomerSerivce<br>{<br>    **public static final**String ***CACHE_KEY_CUSTOMER***= **"customer:"**;<br><br>    @Resource<br>    **private**CustomerMapper **customerMapper**;<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    **public void**addCustomer(Customer customer){<br>        **int**i = **customerMapper**.insertSelective(customer);<br><br>        **if**(i > 0)<br>        {<br>            *//**到数据库里面，重新捞出新数据出来，做缓存<br>*customer=**customerMapper**.selectByPrimaryKey(customer.getId());<br>            *//**缓存**key<br>*String key=***CACHE_KEY_CUSTOMER***+customer.getId();<br>            *//**往**mysql**里面插入成功随后再从**mysql**查询出来，再插入**redis<br>***redisTemplate**.opsForValue().set(key,customer);<br>        }<br>    }<br><br>    **public**Customer findCustomerById(Integer customerId){<br>        Customer customer = **null**;<br>        *//**缓存**key**的名称<br>*String key=***CACHE_KEY_CUSTOMER***+customerId;<br>        *//1**查询**redis<br>*customer = (Customer) **redisTemplate**.opsForValue().get(key);<br>        *//redis**无，进一步查询**mysql<br>***if**(customer==**null**){<br>            *//2**从**mysql**查出来**customer<br>*customer=**customerMapper**.selectByPrimaryKey(customerId);<br>            *// mysql**有，**redis**无<br>***if**(customer != **null**) {<br>                *//3**把**mysql**捞到的数据写入**redis**，方便下次查询能**redis**命中。<br>***redisTemplate**.opsForValue().set(key,customer);<br>            }<br>        }<br>        **return**customer;<br>    }<br><br>}

    - controller
      > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.entities.Customer;<br>**import**com.atguigu.redis7.service.CustomerSerivce;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.web.bind.annotation.PathVariable;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**javax.annotation.Resource;<br>**import**java.time.LocalDateTime;<br>**import**java.time.ZoneId;<br>**import**java.util.Random;<br>**import**java.util.Date;<br>**import**java.util.concurrent.ExecutionException;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-23 13:55<br> */<br>*@Api(tags = **"****客户****Customer****接口****+****布隆过滤器讲解****"**)<br>@RestController<br>@Slf4j<br>**public class**CustomerController{<br>    @Resource **private**CustomerSerivce **customerSerivce**;<br><br>    @ApiOperation(**"****数据库初始化****2****条****Customer****数据****"**)<br>    @RequestMapping(value = **"/customer/add"**, method = RequestMethod.***POST***)<br>    **public void**addCustomer() {<br>        **for**(**int**i = 0; i < 2; i++) {<br>            Customer customer = **new**Customer();<br>            customer.setCname(**"customer"**+i);<br>            customer.setAge(**new**Random().nextInt(30)+1);<br>            customer.setPhone(**"1381111xxxx"**);<br>            customer.setSex((**byte**) **new**Random().nextInt(2));<br>            customer.setBirth(Date.*from*(LocalDateTime.*now*().atZone(ZoneId.*systemDefault*()).toInstant()));<br>            **customerSerivce**.addCustomer(customer);<br>        }<br>    }<br>    @ApiOperation(**"****单个用户查询，按****customerid****查用户信息****"**)<br>    @RequestMapping(value = **"/customer/{id}"**, method = RequestMethod.***GET***)<br>    **public**Customer findCustomerById(@PathVariable **int**id) {<br>        **return****customerSerivce**.findCustomerById(id);<br>    }<br>}<br>

- 启动测试Swagger是否OK

  - http://localhost:你的微服务端口/swagger-ui.html#/

  - http://localhost:7777/swagger-ui.html

### 新增布隆过滤器案例

#### code

- BloomFilterInit(白名单)
  > **package**com.atguigu.redis7.filter;<br><br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Component;<br><br>**import**javax.annotation.PostConstruct;<br>**import**javax.annotation.Resource;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-27 14:55<br> ***布隆过滤器白名单初始化工具类，一开始就设置一部分数据为白名单所有，<br>*****白名单业务默认规定：布隆过滤器有，**redis**也有。<br>***/<br>*@Component<br>@Slf4j<br>**public class**BloomFilterInit<br>{<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    @PostConstruct*//**初始化白名单数据，故意差异化数据演示效果**......<br>***public void**init()<br>    {<br>        *//**白名单客户预加载到布隆过滤器<br>*String uid = **"customer:12"**;<br>        *//1**计算**hashcode**，由于可能有负数，直接取绝对值<br>***int**hashValue = Math.*abs*(uid.hashCode());<br>        *//2**通过**hashValue**和**2**的**32**次方取余后，获得对应的下标坑位<br>***long**index = (**long**) (hashValue % Math.*pow*(2, 32));<br>        ***log***.info(uid+**"****对应****------****坑位****index:{}"**,index);<br>        *//3**设置**redis**里面**bitmap**对应坑位，该有值设置为**1<br>***redisTemplate**.opsForValue().setBit(**"whitelistCustomer"**,index,**true**);<br>    }<br>}<br>

  - @PostConstruct初始化白名单数据，故意差异化数据演示效果......

- CheckUtils
  > **package**com.atguigu.redis7.utils;<br><br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Component;<br><br>**import**javax.annotation.Resource;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-27 14:56<br> */<br>*@Component<br>@Slf4j<br>**public class**CheckUtils<br>{<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    **public boolean**checkWithBloomFilter(String checkItem,String key)<br>    {<br>        **int**hashValue = Math.*abs*(key.hashCode());<br>        **long**index = (**long**) (hashValue % Math.*pow*(2, 32));<br>        **boolean**existOK = **redisTemplate**.opsForValue().getBit(checkItem, index);<br>        ***log***.info(**"----->key:"**+key+**"****\t****对应坑位****index:"**+index+**"****\t****是否存在****:"**+existOK);<br>        **return**existOK;<br>    }<br>}<br><br>

- CustomerSerivce
  > **package**com.atguigu.redis7.service;<br><br>**import**com.atguigu.redis7.entities.Customer;<br>**import**com.atguigu.redis7.mapper.CustomerMapper;<br>**import**com.atguigu.redis7.utils.CheckUtils;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.PostConstruct;<br>**import**javax.annotation.Resource;<br>**import**java.util.concurrent.*;<br>**import**java.util.concurrent.atomic.AtomicInteger;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-23 13:55<br> */<br>*@Service<br>@Slf4j<br>**public class**CustomerSerivce<br>{<br>    **public static final**String ***CACHE_KEY_CUSTOMER***= **"customer:"**;<br><br>    @Resource<br>    **private**CustomerMapper **customerMapper**;<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    @Resource<br>    **private**CheckUtils **checkUtils**;<br><br>    **public void**addCustomer(Customer customer){<br>        **int**i = **customerMapper**.insertSelective(customer);<br><br>        **if**(i > 0)<br>        {<br>            *//**到数据库里面，重新捞出新数据出来，做缓存<br>*customer=**customerMapper**.selectByPrimaryKey(customer.getId());<br>            *//**缓存**key<br>*String key=***CACHE_KEY_CUSTOMER***+customer.getId();<br>            *//**往**mysql**里面插入成功随后再从**mysql**查询出来，再插入**redis<br>***redisTemplate**.opsForValue().set(key,customer);<br>        }<br>    }<br><br>    **public**Customer findCustomerById(Integer customerId){<br>        Customer customer = **null**;<br><br>        *//**缓存**key**的名称<br>*String key=***CACHE_KEY_CUSTOMER***+customerId;<br><br>        *//1**查询**redis<br>*customer = (Customer) **redisTemplate**.opsForValue().get(key);<br><br>        *//redis**无，进一步查询**mysql<br>***if**(customer==**null**)<br>        {<br>            *//2**从**mysql**查出来**customer<br>*customer=**customerMapper**.selectByPrimaryKey(customerId);<br>            *// mysql**有，**redis**无<br>***if**(customer != **null**) {<br>                *//3**把**mysql**捞到的数据写入**redis**，方便下次查询能**redis**命中。<br>***redisTemplate**.opsForValue().set(key,customer);<br>            }<br>        }<br>        **return**customer;<br>    }<br><br>    */**<br>     * BloomFilter → redis → mysql<br>     ***白名单：**whitelistCustomer<br>     *****@param******customerId<br>*********@return<br>*****/*
  >
  > @Resource<br>    **private**CheckUtils **checkUtils**;*<br>***public**Customer findCustomerByIdWithBloomFilter (Integer customerId)<br>    {<br>        Customer customer = **null**;<br><br>        *//**缓存**key**的名称<br>*String key = ***CACHE_KEY_CUSTOMER***+ customerId;<br><br>        *//**布隆过滤器**check**，无是绝对无，有是可能有<br>**//===============================================<br>***if**(!**checkUtils**.checkWithBloomFilter(**"whitelistCustomer"**,key))<br>        {<br>            ***log***.info(**"****白名单无此顾客信息****:{}"**,key);<br>            **return null**;<br>        }<br>        *//===============================================<br><br>        //1**查询**redis<br>*customer = (Customer) **redisTemplate**.opsForValue().get(key);<br>        *//redis**无，进一步查询**mysql<br>***if**(customer == **null**) {<br>            *//2**从**mysql**查出来**customer<br>*customer = **customerMapper**.selectByPrimaryKey(customerId);<br>            *// mysql**有，**redis**无<br>***if**(customer != **null**) {<br>                *//3**把**mysql**捞到的数据写入**redis**，方便下次查询能**redis**命中。<br>***redisTemplate**.opsForValue().set(key, customer);<br>            }<br>        }<br>        **return**customer;<br>    }<br>}

- CustomerController
  > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.entities.Customer;<br>**import**com.atguigu.redis7.service.CustomerSerivce;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.web.bind.annotation.PathVariable;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**javax.annotation.Resource;<br>**import**java.time.LocalDateTime;<br>**import**java.time.ZoneId;<br>**import**java.util.Random;<br>**import**java.util.Date;<br>**import**java.util.concurrent.ExecutionException;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-23 13:55<br> */<br>*@Api(tags = **"****客户****Customer****接口****+****布隆过滤器讲解****"**)<br>@RestController<br>@Slf4j<br>**public class**CustomerController<br>{<br>    @Resource **private**CustomerSerivce **customerSerivce**;<br><br>    @ApiOperation(**"****数据库初始化****2****条****Customer****数据****"**)<br>    @RequestMapping(value = **"/customer/add"**, method = RequestMethod.***POST***)<br>    **public void**addCustomer() {<br>        **for**(**int**i = 0; i < 2; i++) {<br>            Customer customer = **new**Customer();<br><br>            customer.setCname(**"customer"**+i);<br>            customer.setAge(**new**Random().nextInt(30)+1);<br>            customer.setPhone(**"1381111xxxx"**);<br>            customer.setSex((**byte**) **new**Random().nextInt(2));<br>            customer.setBirth(Date.*from*(LocalDateTime.*now*().atZone(ZoneId.*systemDefault*()).toInstant()));<br><br>            **customerSerivce**.addCustomer(customer);<br>        }<br>    }<br><br>    @ApiOperation(**"****单个用户查询，按****customerid****查用户信息****"**)<br>    @RequestMapping(value = **"/customer/{id}"**, method = RequestMethod.***GET***)<br>    **public**Customer findCustomerById(@PathVariable **int**id) {<br>        **return****customerSerivce**.findCustomerById(id);<br>    }<br><br>    @ApiOperation(**"BloomFilter****案例讲解****"**)<br>    @RequestMapping(value = **"/customerbloomfilter/{id}"**, method = RequestMethod.***GET***)<br>    **public**Customer findCustomerByIdWithBloomFilter(@PathVariable **int**id) **throws**ExecutionException, InterruptedException<br>    {<br>        **return customerSerivce**.findCustomerByIdWithBloomFilter(id);<br>    }<br>}<br><br>

#### 测试说明

- 布隆过滤器有，redis有

- 布隆过滤器有，redis无

- 布隆过滤器无，直接返回，不再继续走下去
  > <br>
  >
  > ![示意图](../images/7245555b52fc9841.png)<br>图片文字（OCR）：0 ． 0 ． 七 6379 > keys * 127 ． " customer: 35 " 1 ） " k1" 2 ） "whitelistCustomer" 3 ） 4 〕 " 10 " " customer: 36 " 5 ） 6 ） " 12 " · 6379 > get customer: 355 127 ． 0 ． 0 ． 1 ． （ nil) 127 ． 0 ． 0 ． 1 ： 6379 > GETBIT whitelistCustomer 899515511 （ lnteger) 0 127 ． 0 ． 0 ． 1 ： 6379 >
  >
  > ![示意图](../images/7c969f0d13f25370.png)<br>图片文字（OCR）：2922 一 97 一 29 17 ： 99 ： 6 · 351 htt -nio-7777-exec-6] INFO index: 899515511 是 否 存 在 2922 一 97 一 29 17 ： 99 ： 5 · 351 一 n10 一 7777 一 exec 一 6 ] INFO 白 名 单 没 有 该 顾 客 信 息 ： cust 。 m “ ： 355 c om · zzyy · study · utlls · CheckUti1s- com · ZZYY · StudY · 、 Vice · 、 、 ivce— 对 应 坑 位

## 布隆过滤器优缺点

### 优点

#### 高效地插入和查询，内存占用bit空间少

### 缺点

#### 不能删除元素。<br>因为删掉元素会导致误判率增加，因为hash冲突同一个位置可能存的东西是多个共有的，<br>你删除一个元素的同时可能也把其它的删除了。

#### 存在误判，不能精准过滤

- 有，是很可能有

- 无，是肯定无，100%无

## 布谷鸟过滤器(了解)
> 为了解决布隆过滤器不能删除元素的问题，布谷鸟过滤器横空出世。
>
> 论文《Cuckoo Filter：Better Than Bloom》
>
> | https://www.cs.cmu.edu/~binfan/papers/conext14_cuckoofilter.pdf#:~:text=Cuckoo%20%EF%AC%81lters%20support%20adding%20and%20removing%20items%20dynamically,have%20lower%20space%20overhead%20than%20space-optimized%20Bloom%20%EF%AC%81lters. |
> | --- |
>
> ![示意图](../images/a3f1f2de77329241.png)<br>图片文字（OCR）：Cuckoo Filter: Practically Better Than 引 00m Bin Fan ， David G. Andersen, Michael Kaminskyt, Michael D Mitzenmacher* Carnegie Mellon Umversty, lntel Labs, Harvard Unversity {binfan.dga}@cs.cmu.edu ， michael.e.kaminsky@intel.com/ michaelm@eecs.harvard.edu
>
> <br>
>
> 作者将布谷鸟过滤器和布隆过滤器进行了深入的对比，有兴趣的同学可以自己看看。不过，
>
> 按照阳哥企业调研，目前用的比较多比较成熟的就是布隆过滤器，
>
> 企业暂时没有升级换代的需求，考虑到上课时间有限，在此不再展开。

