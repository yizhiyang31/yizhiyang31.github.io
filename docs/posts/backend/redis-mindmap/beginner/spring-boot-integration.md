# SpringBoot集成Redis

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / SpringBoot集成Redis

> [返回总目录](../README.md) · [返回分支](README.md)


## 总体概述

### jedis-lettuce-RedisTemplate三者的联系

## 本地Java连接Redis常见问题，小白注意

### bind配置请注释掉

### 保护模式设置为no

### Linux系统的防火墙设置

### redis服务器的IP地址和密码是否正确

### 忘记写访问redis的服务端口号和auth密码

### 无脑粘贴脑图笔记......o(╥﹏╥)o

## 集成Jedis

### 是什么

#### Jedis Client是Redis官网推荐的一个面向java客户端，<br>库文件实现了对各类API进行封装调用

### 步骤

#### 建Module

- redis7_study

#### 改POM
> *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redis7</**groupId**><br>    <**artifactId**>redis7_study</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.10</**version**><br>        <**relativePath**/><br>    </**parent**><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**junit.version**>4.12</**junit.version**><br>        <**log4j.version**>1.2.17</**log4j.version**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>    </**properties**><br><br>    <**dependencies**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        *&lt;!--jedis--><br>*<**dependency**><br>            <**groupId**>redis.clients</**groupId**><br>            <**artifactId**>jedis</**artifactId**><br>            <**version**>4.3.1</**version**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**--><br>*<**dependency**><br>            <**groupId**>junit</**groupId**><br>            <**artifactId**>junit</**artifactId**><br>            <**version**>${junit.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>log4j</**groupId**><br>            <**artifactId**>log4j</**artifactId**><br>            <**version**>${log4j.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**><br><br>

#### 写YML
> **server.port**=**7777<br><br>****spring.application.name**=**redis7_study<br>**

#### 主启动
> **package**com.atguigu.redis7;<br><br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-11-17 16:36<br> */<br>*@SpringBootApplication<br>**public class**Redis7Study7777<br>{<br>    **public static void**main(String[] args)<br>    {<br>        SpringApplication.*run*(Redis7Study7777.**class**,args);<br>    }<br>}<br><br>

#### 业务类

- 入门案例
  > @Slf4j<br>**public class**JedisDemo<br>{<br>    **public static void**main(String[] args)<br>    {<br>        Jedis jedis = **new**Jedis(**"192.168.111.185"**,6379);<br><br>        jedis.auth(**"111111"**);<br><br>        ***log***.info(**"redis conn status:{}"**,**"****连接成功****"**);<br>        ***log***.info(**"redis ping retvalue:{}"**,jedis.ping());<br><br>        jedis.set(**"k1"**,**"jedis"**);<br>        ***log***.info(**"k1 value:{}"**,jedis.get(**"k1"**));<br>    }<br>}

- 家庭作业5+1
  > **package**com.atguigu.redis7.test;<br><br>**import**redis.clients.jedis.Jedis;<br><br>**import**java.util.*;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-11-17 16:39<br> */<br>***public class**JedisDemo<br>{<br>    **public static void**main(String[] args)<br>    {<br>        *//**连接本地的**Redis**服务，自己的**ip**和端口和密码<br>*Jedis jedis = **new**Jedis(**"192.168.111.181"**,6379);<br>        *//**如果**Redis**服务设置了密码，需要下面这行，没有就不需要<br>*jedis.auth(**"111111"**);<br><br>        *//key<br>*Set&lt;String> keys = jedis.keys(**"*"**);<br>        **for**(Iterator iterator = keys.iterator(); iterator.hasNext();) {<br>            String key = (String) iterator.next();<br>            System.***out***.println(key);<br>        }<br>        System.***out***.println(**"jedis.exists====>"**+jedis.exists(**"k2"**));<br>        System.***out***.println(jedis.ttl(**"k1"**));<br>        *//String<br>        //jedis.append("k1","myreids");<br>*System.***out***.println(jedis.get(**"k1"**));<br>        jedis.set(**"k4"**,**"k4_redis"**);<br>        System.***out***.println(**"----------------------------------------"**);<br>        jedis.mset(**"str1"**,**"v1"**,**"str2"**,**"v2"**,**"str3"**,**"v3"**);<br>        System.***out***.println(jedis.mget(**"str1"**,**"str2"**,**"str3"**));<br>        *//list<br>*System.***out***.println(**"----------------------------------------"**);<br>        *//jedis.lpush("mylist","v1","v2","v3","v4","v5");<br>*List&lt;String> list = jedis.lrange(**"mylist"**,0,-1);<br>        **for**(String element : list) {<br>            System.***out***.println(element);<br>        }<br>        *//set<br>*jedis.sadd(**"orders"**,**"jd001"**);<br>        jedis.sadd(**"orders"**,**"jd002"**);<br>        jedis.sadd(**"orders"**,**"jd003"**);<br>        Set&lt;String> set1 = jedis.smembers(**"orders"**);<br>        **for**(Iterator iterator = set1.iterator(); iterator.hasNext();) {<br>            String string = (String) iterator.next();<br>            System.***out***.println(string);<br>        }<br>        jedis.srem(**"orders"**,**"jd002"**);<br>        System.***out***.println(jedis.smembers(**"orders"**).size());<br>        *//hash<br>*jedis.hset(**"hash1"**,**"userName"**,**"lisi"**);<br>        System.***out***.println(jedis.hget(**"hash1"**,**"userName"**));<br>        Map&lt;String,String> map = **new**HashMap&lt;String,String>();<br>        map.put(**"telphone"**,**"138xxxxxxxx"**);<br>        map.put(**"address"**,**"atguigu"**);<br>        map.put(**"email"**,**"zzyybs@126.com"**);*//**课后有问题请给我发邮件<br>*jedis.hmset(**"hash2"**,map);<br>        List&lt;String> result = jedis.hmget(**"hash2"**, **"telphone"**,**"email"**);<br>        **for**(String element : result) {<br>            System.***out***.println(element);<br>        }<br><br>        *//zset<br>*jedis.zadd(**"zset01"**,60d,**"v1"**);<br>        jedis.zadd(**"zset01"**,70d,**"v2"**);<br>        jedis.zadd(**"zset01"**,80d,**"v3"**);<br>        jedis.zadd(**"zset01"**,90d,**"v4"**);<br><br>        List&lt;String> zset01 = jedis.zrange(**"zset01"**, 0, -1);<br>        zset01.forEach(System.***out***::println);<br>    }<br>}<br><br>

  - 一个key

  - 常用五大数据类型

## 集成lettuce

### 是什么
> Lettuce是一个Redis的Java驱动包，Lettuce翻译为生菜，没错，就是吃的那种生菜，所以它的Logo长这样
>
> ![示意图](../images/d0a14bc9607abee9.png)<br>图片文字（OCR）：《 0 Lettuce![示意图](../images/db2e57a594450509.png)

### lettuce VS Jedis
> ![示意图](../images/115fa1352ddf04ec.png)<br>图片文字（OCR）：Jedis 和 Lettuce 的 区 别 j 丽 is 和 L 酣 茈 e 都 是 R 丽 is 的 客 户 端 ， 它 们 都 可 以 连 接 R 丽 is 服 务 器 ， 但 是 在 Sp 丽 gB00t2 ． 0 之 后 默 认 都 是 便 雄 的 Lettuce 汶 个 客 户 端 连 接 Redis 服 务 器 。 因 为 当 便 用 J 丽 is 客 户 端 连 接 R 丽 is 服 务 器 的 时 候 ， 莓 个 线 程 都 要 莖 自 己 创 建 的 Jedis 实 例 去 连 接 R 丽 is 客 户 端 ， 当 有 很 多 个 鈽 程 的 时 候 ， 不 仅 开 诮 大 要 反 复 的 创 建 关 闭 一 个 d 虑 连 接 ， 而 且 也 是 线 程 不 全 的 一 个 程 通 过 Jedis 实 例 更 改 R is 服 务 器 中 的 数 庭 之 会 影 响 另 一 ． 个 线 程 。 但 是 如 果 便 用 L 酣 茈 e 汶 个 客 户 端 连 接 Redis 服 务 器 的 时 候 ， 下 会 出 现 上 面 的 情 况 ， 一 当 有 多 个 程 都 要 连 接 R 丽 is 服 务 器 的 时 候 ， 可 以 保 证 只 创 建 一 个 L 酣 uce 连 接 ， 便 所 有 的 线 程 共 享 汶 一 个 LettL ℃ e 连 接 ， 汶 样 可 以 减 少 创 建 关 闭 一 个 L 酣 uce 连 接 时 候 的 开 锥 ； 而 且 汶 种 方 式 也 是 线 程 全 的 ， 不 会 出 现 一 个 线 程 通 过 L 酣 uce 更 改 R 丽 is 服 务 器 中 的 数 庭 之 后 而 影 响 另 一 个 鈽 程 的 情 况 ，

### 案例

#### 改POM
> *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redis7</**groupId**><br>    <**artifactId**>redis7_study</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.10</**version**><br>        <**relativePath**/><br>    </**parent**><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**junit.version**>4.12</**junit.version**><br>        <**log4j.version**>1.2.17</**log4j.version**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>    </**properties**><br><br>    <**dependencies**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        *&lt;!--jedis--><br>*<**dependency**><br>            <**groupId**>redis.clients</**groupId**><br>            <**artifactId**>jedis</**artifactId**><br>            <**version**>4.3.1</**version**><br>        </**dependency**><br>        *&lt;!--lettuce--><br>*<**dependency**><br>            <**groupId**>io.lettuce</**groupId**><br>            <**artifactId**>lettuce-core</**artifactId**><br>            <**version**>6.2.1.RELEASE</**version**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**--><br>*<**dependency**><br>            <**groupId**>junit</**groupId**><br>            <**artifactId**>junit</**artifactId**><br>            <**version**>${junit.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>log4j</**groupId**><br>            <**artifactId**>log4j</**artifactId**><br>            <**version**>${log4j.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**><br><br>

#### 业务类
> **package**com.atguigu.redis7.test;<br><br>**import**io.lettuce.core.RedisClient;<br>**import**io.lettuce.core.RedisFuture;<br>**import**io.lettuce.core.RedisURI;<br>**import**io.lettuce.core.SortArgs;<br>**import**io.lettuce.core.api.StatefulRedisConnection;<br>**import**io.lettuce.core.api.async.RedisAsyncCommands;<br>**import**io.lettuce.core.api.sync.RedisCommands;<br>**import**lombok.extern.slf4j.Slf4j;<br><br>**import**java.util.HashMap;<br>**import**java.util.List;<br>**import**java.util.Map;<br>**import**java.util.Set;<br>**import**java.util.concurrent.ExecutionException;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-11-17 17:05<br> */<br>*@Slf4j<br>**public class**LettuceDemo<br>{<br>    **public static void**main(String[] args)<br>    {<br>        *//**使用构建器**RedisURI.builder<br>*RedisURI uri = RedisURI.*builder*()<br>                .*redis*(**"192.168.111.181"**)<br>                .withPort(6379)<br>                .withAuthentication(**"default"**,**"111111"**)<br>                .build();<br>        *//**创建连接客户端<br>*RedisClient client = RedisClient.*create*(uri);<br>        StatefulRedisConnection conn = client.connect();<br>        *//**操作命令**api<br>*RedisCommands&lt;String,String> commands = conn.sync();<br><br>        *//keys<br>*List&lt;String> list = commands.keys(**"*"**);<br>        **for**(String s : list) {<br>            ***log***.info(**"key:{}"**,s);<br>        }<br>        *//String<br>*commands.set(**"k1"**,**"1111"**);<br>    String s1 = commands.get(**"k1"**);<br>    System.***out***.println(**"String s ==="**+s1);<br><br>        *//list<br>*commands.lpush(**"myList2"**, **"v1"**,**"v2"**,**"v3"**);<br>    List&lt;String> list2 = commands.lrange(**"myList2"**, 0, -1);<br>    **for**(String s : list2) {<br>     System.***out***.println(**"list ssss==="**+s);<br>    }<br>    *//set<br>*commands.sadd(**"mySet2"**, **"v1"**,**"v2"**,**"v3"**);<br>    Set&lt;String> set = commands.smembers(**"mySet2"**);<br>    **for**(String s : set) {<br>     System.***out***.println(**"set ssss==="**+s);<br>    }<br>    *//hash<br>*Map&lt;String,String> map = **new**HashMap<>();<br>        map.put(**"k1"**,**"138xxxxxxxx"**);<br>        map.put(**"k2"**,**"atguigu"**);<br>        map.put(**"k3"**,**"zzyybs@126.com"**);*//**课后有问题请给我发邮件<br><br>*commands.hmset(**"myHash2"**, map);<br>    Map&lt;String,String> retMap = commands.hgetall(**"myHash2"**);<br>    **for**(String k : retMap.keySet()) {<br>     System.***out***.println(**"hash  k="**+k+**" , v=="**+retMap.get(k));<br>    }<br><br>    *//zset<br>*commands.zadd(**"myZset2"**, 100.0,**"s1"**,110.0,**"s2"**,90.0,**"s3"**);<br>    List&lt;String> list3 = commands.zrange(**"myZset2"**,0,10);<br>    **for**(String s : list3) {<br>     System.***out***.println(**"zset ssss==="**+s);<br>    }<br><br>    *//sort<br>*SortArgs sortArgs = **new**SortArgs();<br>    sortArgs.alpha();<br>    sortArgs.desc();<br><br>    List&lt;String> list4 = commands.sort(**"myList2"**,sortArgs);<br>    **for**(String s : list4) {<br>     System.***out***.println(**"sort ssss==="**+s);<br>    }<br><br>        *//**关闭<br>*conn.close();<br>        client.shutdown();<br>    }<br>}<br><br>

## 集成RedisTemplate-推荐使用

### 连接单机

#### boot整合redis基础演示

- 建Module

  - redis7_study

- 改POM
  > *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redis7</**groupId**><br>    <**artifactId**>redis7_study</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.10</**version**><br>        <**relativePath**/><br>    </**parent**><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**junit.version**>4.12</**junit.version**><br>        <**log4j.version**>1.2.17</**log4j.version**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>    </**properties**><br><br><br>    <**dependencies**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        *&lt;!--jedis--><br>*<**dependency**><br>            <**groupId**>redis.clients</**groupId**><br>            <**artifactId**>jedis</**artifactId**><br>            <**version**>4.3.1</**version**><br>        </**dependency**><br>        *&lt;!--lettuce--><br>*<**dependency**><br>            <**groupId**>io.lettuce</**groupId**><br>            <**artifactId**>lettuce-core</**artifactId**><br>            <**version**>6.2.1.RELEASE</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**与**Redis**整合依赖**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-data-redis</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.apache.commons</**groupId**><br>            <**artifactId**>commons-pool2</**artifactId**><br>        </**dependency**><br>        *&lt;!--swagger2--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger2</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger-ui</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**junit/devtools/test/log4j/lombok/hutool--><br>*<**dependency**><br>            <**groupId**>junit</**groupId**><br>            <**artifactId**>junit</**artifactId**><br>            <**version**>${junit.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>log4j</**groupId**><br>            <**artifactId**>log4j</**artifactId**><br>            <**version**>${log4j.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**>

- 写YML
  > **server.port**=**7777<br><br>****spring.application.name**=**redis7_study<br><br>***# ========================logging=====================<br>***logging.level.root**=**info<br>****logging.level.com.atguigu.redis7**=**info<br>****logging.pattern.console**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n <br><br>****logging.file.name**=**D:/mylogs2023/redis7_study.log<br>****logging.pattern.file**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n<br><br>***# ========================swagger=====================<br>***spring.swagger2.enabled**=**true<br>***#**在**springboot2.6.X**结合**swagger2.9.X**会提示**documentationPluginsBootstrapper**空指针异常，<br>**#**原因是在**springboot2.6.X**中将**SpringMVC**默认路径匹配策略从**AntPathMatcher**更改为**PathPatternParser**，<br>**#**导致出错，解决办法是**matching-strategy**切换回之前**ant_path_matcher<br>***spring.mvc.pathmatch.matching-strategy**=*ant_path_matcher<br><br>**# ========================redis**单机**=====================<br>***spring.redis.database**=**0<br>***#**修改为自己真实**IP<br>***spring.redis.host**=**192.168.111.185****<br>****spring.redis.port**=**6379<br>****spring.redis.password**=**111111<br>****spring.redis.lettuce.pool.max-active**=**8<br>****spring.redis.lettuce.pool.max-wait**=**-1ms<br>****spring.redis.lettuce.pool.max-idle**=**8<br>****spring.redis.lettuce.pool.min-idle**=**0**

- 主启动
  > **package**com.atguigu.redis7;<br><br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-11-17 16:36<br> */<br>*@SpringBootApplication<br>**public class**Redis7Study7777<br>{<br>    **public static void**main(String[] args)<br>    {<br>        SpringApplication.*run*(Redis7Study7777.**class**,args);<br>    }<br>}<br><br>

- 业务类

  - 配置类

    - RedisConfig
      > **package**com.atguigu.redis7.config;<br><br>**import**org.springframework.context.annotation.Bean;<br>**import**org.springframework.context.annotation.Configuration;<br>**import**org.springframework.data.redis.connection.lettuce.LettuceConnectionFactory;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.data.redis.serializer.GenericJackson2JsonRedisSerializer;<br>**import**org.springframework.data.redis.serializer.StringRedisSerializer;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-11-17 17:34<br> */<br>*@Configuration<br>**public class**RedisConfig<br>{<br>    */**<br>     * redis**序列化的工具配置类，下面这个请一定开启配置<br>*** 127.0.0.1:6379> keys *<br>     * 1) "ord:102"**序列化过<br>*** 2) "\xac\xed\x00\x05t\x00\aord:102"**野生，没有序列化过<br>*** this.redisTemplate.opsForValue(); //**提供了操作**string**类型的所有方法<br>*** this.redisTemplate.opsForList(); //**提供了操作**list**类型的所有方法<br>*** this.redisTemplate.opsForSet(); //**提供了操作**set**的所有方法<br>*** this.redisTemplate.opsForHash(); //**提供了操作**hash**表的所有方法<br>*** this.redisTemplate.opsForZSet(); //**提供了操作**zset**的所有方法<br>*******@param******lettuceConnectionFactory<br>*********@return<br>*****/<br>*@Bean<br>    **public**RedisTemplate&lt;String, Object> redisTemplate(LettuceConnectionFactory lettuceConnectionFactory)<br>    {<br>        RedisTemplate&lt;String,Object> redisTemplate = **new**RedisTemplate<>();<br><br>        redisTemplate.setConnectionFactory(lettuceConnectionFactory);<br>        *//**设置**key**序列化方式**string<br>*redisTemplate.setKeySerializer(**new**StringRedisSerializer());<br>        *//**设置**value**的序列化方式**json**，使用**GenericJackson2JsonRedisSerializer**替换默认序列化<br>*redisTemplate.setValueSerializer(**new**GenericJackson2JsonRedisSerializer());<br><br>        redisTemplate.setHashKeySerializer(**new**StringRedisSerializer());<br>        redisTemplate.setHashValueSerializer(**new**GenericJackson2JsonRedisSerializer());<br><br>        redisTemplate.afterPropertiesSet();<br><br>        **return**redisTemplate;<br>    }<br>}<br><br>

    - SwaggerConfig
      > **package**com.atguigu.redis7.config;<br><br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.context.annotation.Bean;<br>**import**org.springframework.context.annotation.Configuration;<br>**import**springfox.documentation.builders.ApiInfoBuilder;<br>**import**springfox.documentation.builders.PathSelectors;<br>**import**springfox.documentation.builders.RequestHandlerSelectors;<br>**import**springfox.documentation.service.ApiInfo;<br>**import**springfox.documentation.spi.DocumentationType;<br>**import**springfox.documentation.spring.web.plugins.Docket;<br>**import**springfox.documentation.swagger2.annotations.EnableSwagger2;<br><br>**import**java.time.LocalDateTime;<br>**import**java.time.format.DateTimeFormatter;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-11-17 17:44<br> */<br>*@Configuration<br>@EnableSwagger2<br>**public class**SwaggerConfig<br>{<br>    @Value(**"${spring.swagger2.enabled}"**)<br>    **private**Boolean **enabled**;<br><br>    @Bean<br>    **public**Docket createRestApi() {<br>        **return new**Docket(DocumentationType.***SWAGGER_2***)<br>                .apiInfo(apiInfo())<br>                .enable(**enabled**)<br>                .select()<br>                .apis(RequestHandlerSelectors.*basePackage*(**"com.atguigu.redis7"**)) *//**你自己的**package**<br>*.paths(PathSelectors.*any*())<br>                .build();<br>    }<br>    **public**ApiInfo apiInfo() {<br>        **return new**ApiInfoBuilder()<br>                .title(**"springboot****利用****swagger2****构建****api****接口文档****"**+**"****\t****"**+ DateTimeFormatter.*ofPattern*(**"yyyy-MM-dd"**).format(LocalDateTime.*now*()))<br>                .description(**"springboot+redis****整合****,****有问题给管理员阳哥邮件****:zzyybs@126.com"**)<br>                .version(**"1.0"**)<br>                .termsOfServiceUrl(**"https://www.atguigu.com/"**)<br>                .build();<br>    }<br>}<br><br><br>

  - service
    > **package**com.atguigu.redis7.service;<br><br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.Resource;<br>**import**java.util.UUID;<br>**import**java.util.concurrent.ThreadLocalRandom;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-14 15:11<br> */<br>*@Service<br>@Slf4j<br>**public class**OrderService<br>{<br>    **public static final**String ***ORDER_KEY***= **"order:"**;<br><br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    **public void**addOrder()<br>    {<br>        **int**keyId = ThreadLocalRandom.*current*().nextInt(1000)+1;<br>        String orderNo = UUID.*randomUUID*().toString();<br>        **redisTemplate**.opsForValue().set(***ORDER_KEY***+keyId,**"****京东订单****"**+ orderNo);<br>        ***log***.info(**"=====>****编号****"**+keyId+**"****的订单流水生成****:{}"**,orderNo);<br>    }<br><br>    **public**String getOrderById(Integer id)<br>    {<br>        **return**(String)**redisTemplate**.opsForValue().get(***ORDER_KEY***+ id);<br>    }<br>}<br><br>

  - controller
    > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.service.OrderService;<br><br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.web.bind.annotation.PathVariable;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**javax.annotation.Resource;<br>**import**java.util.concurrent.ThreadLocalRandom;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-14 15:08<br> */<br>*@Api(tags = **"****订单接口****"**)<br>@RestController<br>@Slf4j<br>**public class**OrderController<br>{<br>    @Resource<br>    **private**OrderService **orderService**;<br><br>    @ApiOperation(**"****新增订单****"**)<br>    @RequestMapping(value = **"/order/add"**,method = RequestMethod.***POST***)<br>    **public void**addOrder()<br>    {<br>        **orderService**.addOrder();<br>    }<br><br><br>    @ApiOperation(**"****按****orderId****查订单信息****"**)<br>    @RequestMapping(value = **"/order/{id}"**, method = RequestMethod.***GET***)<br>    **public**String findUserById(@PathVariable Integer id)<br>    {<br>        **return****orderService**.getOrderById(id);<br>    }<br>}<br>

- 测试

  - 丝袜哥

    - http://localhost:7777/swagger-ui.html#/

  - 序列化问题
    > ![示意图](../images/e537e3c326c102dc.png)<br>图片文字（OCR）：1 2 ） 3 ） 4 ） 5 ） 6 ） 8 ） 9 ） 10 ） 11 ） 12 ） 13 ） 14 ） 3 ） 4 ） 5 ） 6 ） 7 8 〕 9 〕 xac xed × 00 X05t × 00 border: 11 " " myZset2" " k4" " st r1" " hashl" " zset01" " hash2" " st r2" " mySet2" " myL1st2" "orders" " myHash2" " st r3" 键 e 刃 和 佰 (value) 都 是通 过 SpringW 供 的 SeriaIizerF•91J 化 到 数 据 库 的 。 RedisTempIateü 认 使用 的 NJdkSeriaIizationRedisSeriaIizer, StringRedisTempIateü 认 使用 的 NStringRedisSeriaIizero KEY 被 序 列 化 成 样 ， 线 上 通 过 KEY 去 询 对 应 的 VALUE*E* 不 方 便 ， 127 ． 0 ． 0 ． 七 6379 > ke S * " \ × 00 \ × 05t \ × 00 \ 0 " k4" " st r1" " hashl" " zset01" " k1" " order: 936 " a S 2 " e r: 11 "

    - why
      > ![示意图](../images/18316ad570a0e4f0.png)<br>图片文字（OCR）：RedisConfig•Java R 巳 引 sT 巳 m 到 va Redis7Study7777.Java 凤 RedisSer1alizer•Java · RedisTemplate 0 DefaultValueOperat10ns•Java OrderServicf RedisTemplate > defaultSerializer private boolean n lized false; private boolean enable faultserializer = true• private @Nu11ab1e RedisSeria1izer < ？ > defaultserializer; private @Nu11ab1e C1assLoader 、 c1assLoader 95 98 122 121 122 123 12d 125 /rawtypes/ /rawtypes/ /rawtypes/ /rawtypes/ private private @Nu11ab1e private @Nu11ab1e private @Nu11ab1e @Nu11ab1e private ISS 1 a disSer1a1iz keySeria1izer _ null ； valueserializer = null ； hashKeySeria1izer _ null ； hashvalueserializer &lt;Str 、 lng> stringserializer null ； .strtng() 」 private @Nu11ab1e Scr 、 1ptExecutor 、 &lt;K> scriptExecutor,

      - JDK 序列化方式 （默认）惹的祸
        > JDK 序列化方式 （默认）
        >
        > org.springframework.data.redis.serializer.JdkSerializationRedisSerializer ，
        >
        > 默认情况下，RedisTemplate 使用该数据列化方式，我们来看下源码 RedisTemplate#afterPropertiesSet()
        >
        > ![示意图](../images/e860ecd404700caa.png)<br>图片文字（OCR）：122 121 122 125 127 可 128 129 132 131 132 133 13d 135 135 137 138 public RedisTemp1ate() { } @Over、 、 public void after 、 Pr 、 0p巴 、 tles t() { super.after 、 、 0p巴 、 tlesset(), boolean defaultused false; if (defaultserializer _ null) { defaultserializer _ new JdkSer 、 ia1izationRedisSer 、 ializer 、 （ c1assLoader ！ = null ？ c1assLoader ： this.getC1ass().getC1assLoader 、 ()),

#### 其它api调用命令，课堂时间有限，<br>恳请各位一定自己多动手练习（家庭作业）

### 连接集群

#### 启动redis集群6台实例

#### 第一次改写YML
> **server.port**=**7777<br><br>****spring.application.name**=**redis7_study<br><br>***# ========================logging=====================<br>***logging.level.root**=**info<br>****logging.level.com.atguigu.redis7**=**info<br>****logging.pattern.console**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n <br><br>****logging.file.name**=**D:/mylogs2023/redis7_study.log<br>****logging.pattern.file**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n<br><br>***# ========================swagger=====================<br>***spring.swagger2.enabled**=**true<br>***#**在**springboot2.6.X**结合**swagger2.9.X**会提示**documentationPluginsBootstrapper**空指针异常，<br>**#**原因是在**springboot2.6.X**中将**SpringMVC**默认路径匹配策略从**AntPathMatcher**更改为**PathPatternParser**，<br>**#**导致出错，解决办法是**matching-strategy**切换回之前**ant_path_matcher<br>***spring.mvc.pathmatch.matching-strategy**=*ant_path_matcher<br>*<br>
>
> *# ========================redis**集群**=====================<br>***spring.redis.password**=**111111<br>***#**获取失败 最大重定向次数<br>***spring.redis.cluster.max-redirects**=**3<br>****spring.redis.lettuce.pool.max-active**=**8<br>****spring.redis.lettuce.pool.max-wait**=**-1ms<br>****spring.redis.lettuce.pool.max-idle**=**8<br>****spring.redis.lettuce.pool.min-idle**=**0****<br>****spring.redis.cluster.nodes**=**192.168.111.175:6381,192.168.111.175:6382,192.168.111.172:6383,192.168.111.172:6384,192.168.111.174:6385,192.168.111.174:6386**

#### 直接通过微服务访问redis集群

- 一切OK　![图标](../images/238ea0d3ee4b2167.png) 标记：自定义图标、自定义图标图片1

- http://localhost:7777/swagger-ui.html#/

#### 问题来了　![图标](../images/a2fbea7c1e4948d5.png) 标记：自定义图标、自定义图标图片1

- 人为模拟，master-6381机器意外宕机，手动shutdown

- 先对redis集群命令方式，手动验证各种读写命令，看看6384是否上位

- Redis Cluster集群能自动感知并自动完成主备切换，对应的slave6384会被选举为新的master节点

- 微服务客户端再次读写访问试试　![图标](../images/460021ad86561baf.png) 标记：自定义图标、自定义图标图片1

  - 故障现象

    - SpringBoot客户端没有动态感知到RedisCluster的最新集群信息

    - 经典故障
      > 【故障演练】 Redis Cluster集群部署采用了3主3从拓扑结构，数据读写访问master节点， slave节点负责备份。当master宕机主从切换成功，redis手动OK，but 2个经典故障
      >
      > ![示意图](../images/9cac70b292ee999d.png)<br>图片文字（OCR）：2922 一 97 一 19 16 ： 98 ： 3 嘰 592 [http-nio-7777-exec-7] ERROR 、 g.apache.catalina.cor 、 e.container 、 Base. [ Tomcat ] · · [ / ] ． [dlspatcher 、 Ser 、 vlet]- Ser 、 vlet.ser 、 vlce() for 、 ser 、 vlet [dlspatcher 、 Ser 、 vlet] 1 n context with path [ ] thr 、 ew exceptlon [Request 00 C S S 1 n nested XC tlon 1 S 0 0 · S 、 、 、 k.dao. u 0 TImeoutExce tlon: RediS command out• nested exceptlon 1 S io.let_tuce.cor 、 e.RedisCommandTimeoutExcept10n: command timed out after 、 1 minute(s)] with 、 00t C a u S e 10 · ettUCe.COr 、 e.Re ISComman TImeoutExceptIOn: Comman tlme out a 、 1 mlnute S iO. lettuce · C or e · inter 、 nal · Except10nFactor 、 y · 、 eateTimeoutExcept10n( ExceptionFactory · java ： 59 ） iO. lettuce · C or e · 、 nal · FUtUr 、 es · 、 Java ： 2 6 iO. lettuce · C 0 e · LettUCeFUtUr 、 es · 、 （ 嘰 Java ： 7 、 g. 、 lngfr 、 、 data · 、 edis · connectlon · lettuce · LettuceConnect10n · awalt （ LettuceConnect10n · Java ： 1961 at 、 g• spr 、 lngframewor 、 k. · 、 · connection · lettuce · LettuceConnection · 1ambda$doInvoke$4(LettuceConnection · java ： 929 ） 、 g• 、 、 、 · 、 · connection · LettuceInvoker 、 $synchr 、 onlzer 、 · java ： 673 、 g• spr 、 lngframewor 、 k. data · 、 edis · connection · lettuce · LettuceInvoker 、 $Defau1tS1ng1eInvocat10nSpec · get （ LettuceInvoker at
      >
      > ![示意图](../images/ff556df0b351035a.png)<br>图片文字（OCR）：2922 一 12 一 11 19 ： 19 ： 2 · 919 [http-n10-7777-exec-4] ERROR 、 g.apache.catalina.cor 、 e.container 、 Base. · ． [ / ] ． [dlspatcher 、 Ser 、 vlet]- Ser 、 vlet.ser 、 vlce() for 、 ser 、 vlet [dlspatcher 、 Ser 、 vlet] 1 n context with path [ ] thr 、 巴刂 exceptlon [Request 、 ocessln nested XC tlon 1 S 0 0 · S 、 、 、 、 edis.RedisconnectIonFaiIur 、 tlon: RediS connectlon failed; nested exceptlon 1 S iO.1ettuce.cor 、 e.RedisConnectionExcept10n: LJnab1e tO connect tO 192 ． 168 ． 111 ． 185 ： 6381 ] with 、 00t C a u S Java.net.ConnectExcept10n ： connection 、 efused ： n 0 fur 、 ther 、 infor 、 mation

  - 导致原因

    - SpringBoot 2.X 版本， Redis默认的连接池采用 Lettuce<br>当Redis 集群节点发生变化后，Letture默认是不会刷新节点拓扑

  - 解决方案

    - 1 排除lettuce采用jedis（不推荐）
      > ![示意图](../images/086fc653d44deb75.png)<br>图片文字（OCR）：将 Letture 二 方 包 仲 裁 控 &lt;dependency> 1 &lt;groupld.org springframework boot&lt;/groupld> 2 &lt;artifactld>spring-boot-starter-data-redis&lt;/artifactld> 3 < vers > 2 ． 彐 ． 12 ． RELEASE&lt;/verSIOn> 4 5 5 &lt;groupld>io ． lettuce< /groupld> 7 &lt;artifactld>lettuce core&lt;/artifactld> 8 9 19 &lt;/dependency> 11 然 后 ， 引 入 相 关 二 方 包 &lt;dependency> 1 &lt;groupld>redis 。 ients&lt;/groupld> 2 &lt;artifactld>jedis&lt;/artifactld> 3 4 &lt;/dependency> 5

    - 2 重写连接工厂实例（极度不推荐）
      > //仅做参考，不写，不写，不写。
      >
      > <br>
      >
      > @Bean
      >
      > public DefaultClientResources lettuceClientResources() {
      >
      > return DefaultClientResources.create();
      >
      > }
      >
      > @Bean
      >
      > public LettuceConnectionFactory lettuceConnectionFactory(RedisProperties redisProperties, ClientResources clientResources) {
      >
      > ClusterTopologyRefreshOptions topologyRefreshOptions = ClusterTopologyRefreshOptions.builder()
      >
      > .enablePeriodicRefresh(Duration.ofSeconds(30)) //按照周期刷新拓扑
      >
      > .enableAllAdaptiveRefreshTriggers() //根据事件刷新拓扑
      >
      > .build();
      >
      > ClusterClientOptions clusterClientOptions = ClusterClientOptions.builder()
      >
      > //redis命令超时时间,超时后才会使用新的拓扑信息重新建立连接
      >
      > .timeoutOptions(TimeoutOptions.enabled(Duration.ofSeconds(10)))
      >
      > .topologyRefreshOptions(topologyRefreshOptions)
      >
      > .build();
      >
      > LettuceClientConfiguration clientConfiguration = LettuceClientConfiguration.builder()
      >
      > .clientResources(clientResources)
      >
      > .clientOptions(clusterClientOptions)
      >
      > .build();
      >
      > RedisClusterConfiguration clusterConfig = new RedisClusterConfiguration(redisProperties.getCluster().getNodes());
      >
      > clusterConfig.setMaxRedirects(redisProperties.getCluster().getMaxRedirects());
      >
      > clusterConfig.setPassword(RedisPassword.of(redisProperties.getPassword()));
      >
      > LettuceConnectionFactory lettuceConnectionFactory = new LettuceConnectionFactory(clusterConfig, clientConfiguration);
      >
      > return lettuceConnectionFactory;
      >
      > }

    - 3 刷新节点集群拓扑动态感应

      - 官网
        > https://github.com/lettuce-io/lettuce-core/wiki/Redis-Cluster#user-content-refreshing-the-cluster-topology-view
        >
        > ![示意图](../images/ce82a303191b54af.png)<br>图片文字（OCR）：Refreshing the cluster topology view The Redis Cluster configuration may change at rl 」 ntime. New nodes can be added, the master for a specific slOt can change. Lettuce handles 卜 ℃ V D and ASK redirects transparently but in case t00 many commands run intO redirects, you should refresh the cluster topology view. The topology is bound tO a RedisC1usterC1ient instance. All cluster connections that are created by 0 n e RedisC1usterC1ient instance share the sa m e cluster topology view. The view can be updated in three ways: 能 Either by calling RedisC1usterC1ient ． re10adPartitions Period ic updates in the background based 0 n an interval 乙 Adaptive updates in the background based on persistent d isconnects and MOVED / 〖 redirections 8y default, commands fo 目 ow -ASK and MOVED redlrects up tO 5 times until the command execution is considered to be failed. Background topology u pdating starts w•th the first connection obtained through RedisClusterClient 。
        >
        > <br>
        >
        > ![示意图](../images/5425494fcc5beff2.png)<br>图片文字（OCR）：https //github.com/lettuce-io/Iettuce-core/wiki/Redis-CIuster#user-content-refreshing-the-cluster-topOlogy-view Lettuce 处 理 Moved 和 Ask 永 久 重 定 向 ， 白 于 命 令 重 定 向 ， 必 须 刷 新 节 点 扌 t* 见 条 。 而 自 适 应 扌 卜 胤 新 (Adaptive updates) 与 定 时 炻 扑 刷 新 (Peri0dic updates) 默 认 关 闭 解 决 方 案 调 用 RedisClusterClient.reloadPartitions · 后 台 基 于 时 间 间 隔 的 周 刷 新 · 后 台 基 于 持 续 的 断 开 和 移 动 、 重 定 向 的 自 适 应 更 新

  - 第二次改写YML
    > **server.port**=**7777<br><br>****spring.application.name**=**redis7_study<br><br>***# ========================logging=====================<br>***logging.level.root**=**info<br>****logging.level.com.atguigu.redis7**=**info<br>****logging.pattern.console**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n <br><br>****logging.file.name**=**D:/mylogs2023/redis7_study.log<br>****logging.pattern.file**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n<br><br>***# ========================swagger=====================<br>***spring.swagger2.enabled**=**true<br>***#**在**springboot2.6.X**结合**swagger2.9.X**会提示**documentationPluginsBootstrapper**空指针异常，<br>**#**原因是在**springboot2.6.X**中将**SpringMVC**默认路径匹配策略从**AntPathMatcher**更改为**PathPatternParser**，<br>**#**导致出错，解决办法是**matching-strategy**切换回之前**ant_path_matcher<br>***spring.mvc.pathmatch.matching-strategy**=*ant_path_matcher<br><br>*
    >
    > *# ========================redis**集群**=====================<br>***spring.redis.password**=**111111<br>***#**获取失败 最大重定向次数<br>***spring.redis.cluster.max-redirects**=**3<br>****spring.redis.lettuce.pool.max-active**=**8<br>****spring.redis.lettuce.pool.max-wait**=**-1ms<br>****spring.redis.lettuce.pool.max-idle**=**8<br>****spring.redis.lettuce.pool.min-idle**=**0<br>***#**支持集群拓扑动态感应刷新**,**自适应拓扑刷新是否使用所有可用的更新，默认**false**关闭<br>***spring.redis.lettuce.cluster.refresh.adaptive**=**true<br>***#**定时刷新<br>***spring.redis.lettuce.cluster.refresh.period**=**2000<br>spring.redis.cluster.nodes**=**192.168.111.175:6381,192.168.111.175:6382,192.168.111.172:6383,192.168.111.172:6384,192.168.111.174:6385,192.168.111.174:6386**

