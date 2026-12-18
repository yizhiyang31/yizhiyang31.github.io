# 缓存预热+缓存雪崩+缓存击穿+缓存穿透

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / 缓存预热+缓存雪崩+缓存击穿+缓存穿透

> [返回总目录](../README.md) · [返回分支](README.md)


## 先看看大厂真实需求+面试题反馈

### 缓存预热、雪崩、穿透、击穿分别是什么？你遇到过那几个情况？

### 缓存预热你是怎么做的？

### 如何避免或者减少缓存雪崩？

### 穿透和击穿有什么区别？他两是一个意思还是截然不同？

### 穿透和击穿你有什么解决方案？如何避免？

### 假如出现了缓存不一致，你有哪些修补方案？

### 。。。。。。

## 缓存预热

### @PostConstruct初始化白名单数据

## 缓存雪崩

### 发生

#### redis主机挂了，Redis 全盘崩溃，偏硬件运维

#### redis中有大量key同时过期大面积失效，偏软件开发

### 预防+解决

#### redis中key设置为永不过期 or 过期时间错开

#### redis缓存集群实现高可用

- 主从+哨兵

- Redis Cluster

- 开启Redis持久化机制aof/rdb，尽快恢复缓存集群

#### 多缓存结合预防雪崩

- ehcache本地缓存 + redis缓存

#### 服务降级

- Hystrix或者阿里sentinel限流&降级
  > ![示意图](../images/e02c674207870cb1.png)<br>图片文字（OCR）：什 么 也 木 有![示意图](../images/20348a3eec93a072.png)<br>图片文字（OCR）：bibi ～ 朋 溃 啦 ！ 别 怛 心 上 车 · 我 尔 回 占 · 返 回 主 页 0 后 退 一 步

#### 人民币玩家

- 阿里云-云数据库Redis版

  - https://www.aliyun.com/product/kvstore?spm=5176.54432.J_3207526240.15.2a3818a5iG19IE

## 缓存穿透

### 是什么

#### 请求去查询一条记录，先查redis无，后查mysql无，都查询不到该条记录，<br>但是请求每次都会打到数据库上面去，导致后台数据库压力暴增，<br>这种现象我们称为缓存穿透，这个redis变成了一个摆设。。。。。。

#### 简单说就是<br>本来无一物，两库都没有。<br>既不在Redis缓存库，也不在mysql，数据库存在被多次暴击风险

### 解决

#### （无标题主题）　![主题图片](../images/f7c245c16cac1d6a.png)

#### 一图
> ![示意图](../images/1b5e62873e98559a.png)<br>图片文字（OCR）：key 和 i! 」 的 乇 效 ke•y—* Red'5 00 甲 为 空 00 敷 菇 阼 ． 一 一

#### 方案1：空对象缓存或者缺省值

- 一般OK
  > **第一种解决方案，回写增强**
  >
  > 如果发生了缓存穿透，我们可以针对要查询的数据，在Redis里存一个和业务部门商量后确定的缺省值(比如，零、负数、defaultNull等)。
  >
  > 比如，键uid:abcdxxx，值defaultNull作为案例的key和value
  >
  > 先去redis查键uid:abcdxxx没有，再去mysql查没有获得 ，这就发生了一次穿透现象。
  >
  > but，可以增强回写机制
  >
  > mysql也查不到的话也让redis存入刚刚查不到的key并保护mysql。
  >
  > 第一次来查询uid:abcdxxx，redis和mysql都没有，返回null给调用者，但是增强回写后第二次来查uid:abcdxxx，此时redis就有值了。
  >
  > 可以直接从Redis中读取default缺省值返回给业务应用程序，避免了把大量请求发送给mysql处理，打爆mysql。
  >
  > 但是，此方法架不住黑客的恶意攻击，有缺陷......，只能解决key相同的情况

- But

  - 黑客或者恶意攻击

    - 黑客会对你的系统进行攻击，拿一个不存在的id 去查询数据，会产生大量的请求到数据库去查询。<br>可能会导致你的数据库由于压力过大而宕掉

    - key相同打你系统

      - 第一次打到mysql，空对象缓存后第二次就返回defaultNull缺省值，<br>避免mysql被攻击，不用再到数据库中去走一圈了

    - key不同打你系统

      - 由于存在空对象缓存和缓存回写(看自己业务不限死)，<br>redis中的无关紧要的key也会越写越多(记得设置redis过期时间)

#### 方案2：Google布隆过滤器Guava解决缓存穿透

- Guava 中布隆过滤器的实现算是比较权威的，<br>所以实际项目中我们可以直接使用Guava布隆过滤器

- Guava’s BloomFilter源码出处

  - https://github.com/google/guava/blob/master/guava/src/com/google/common/hash/BloomFilter.java

- 案例：白名单过滤器

  - 白名单架构说明
    > ![示意图](../images/8ec496f9906b788a.png)<br>图片文字（OCR）：redis 中 存 在 该 key mysql' customer BloomFilter ， fiÄnull 存 在 key reFiS 让 布 亘 滤 器 作 臼 名 单 使 用 ： 白 名 单 里 面 有 的 才 让 涌 过 ， 没 有 直 接 返 回 。 但 是 存 在 误 判 ， 由 于 误 判 率 很 小 ， 1 ％ 的 打 到 mysql, 可 以 接 受 使 用 注 意 ． 所 有 key 都 需 要 往 redis 和 bloomfilter 里 面 放 入 redis#a 不 存 在 i*key 去 找my四《 mysql ， 更 新 redis

  - 误判问题，但是概率小可以接受，不能从布隆过滤器删除

  - 全部合法的key都需要放入Guava版布隆过滤器+redis里面，不然数据就是返回null

  - Coding实战

    - 建Module

      - 修改redis7_study

    - 改POM
      > *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redis7</**groupId**><br>    <**artifactId**>redis7_study</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.10</**version**><br>        <**relativePath**/><br>    </**parent**><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**junit.version**>4.12</**junit.version**><br>        <**log4j.version**>1.2.17</**log4j.version**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>    </**properties**><br><br>    <**dependencies**><br>        *&lt;!--guava Google**开源的**Guava**中自带的布隆过滤器**--><br>*<**dependency**><br>            <**groupId**>com.google.guava</**groupId**><br>            <**artifactId**>guava</**artifactId**><br>            <**version**>23.0</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        *&lt;!--jedis--><br>*<**dependency**><br>            <**groupId**>redis.clients</**groupId**><br>            <**artifactId**>jedis</**artifactId**><br>            <**version**>4.3.1</**version**><br>        </**dependency**><br>        *&lt;!--lettuce--><br>        &lt;!--&lt;dependency><br>            &lt;groupId>io.lettuce&lt;/groupId><br>            &lt;artifactId>lettuce-core&lt;/artifactId><br>            &lt;version>6.2.1.RELEASE&lt;/version><br>        &lt;/dependency>--><br>        &lt;!--SpringBoot**与**Redis**整合依赖**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-data-redis</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.apache.commons</**groupId**><br>            <**artifactId**>commons-pool2</**artifactId**><br>        </**dependency**><br>        *&lt;!--swagger2--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger2</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger-ui</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        *&lt;!--Mysql**数据库驱动**--><br>*<**dependency**><br>            <**groupId**>mysql</**groupId**><br>            <**artifactId**>mysql-connector-java</**artifactId**><br>            <**version**>5.1.47</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**集成**druid**连接池**--><br>*<**dependency**><br>            <**groupId**>com.alibaba</**groupId**><br>            <**artifactId**>druid-spring-boot-starter</**artifactId**><br>            <**version**>1.1.10</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>com.alibaba</**groupId**><br>            <**artifactId**>druid</**artifactId**><br>            <**version**>1.1.16</**version**><br>        </**dependency**><br>        *&lt;!--mybatis**和**springboot**整合**--><br>*<**dependency**><br>            <**groupId**>org.mybatis.spring.boot</**groupId**><br>            <**artifactId**>mybatis-spring-boot-starter</**artifactId**><br>            <**version**>1.3.0</**version**><br>        </**dependency**><br>        *&lt;!--hutool--><br>*<**dependency**><br>            <**groupId**>cn.hutool</**groupId**><br>            <**artifactId**>hutool-all</**artifactId**><br>            <**version**>5.2.3</**version**><br>        </**dependency**><br>        *&lt;!--persistence--><br>*<**dependency**><br>            <**groupId**>javax.persistence</**groupId**><br>            <**artifactId**>persistence-api</**artifactId**><br>            <**version**>1.0.2</**version**><br>        </**dependency**><br>        *&lt;!--**通用**Mapper--><br>*<**dependency**><br>            <**groupId**>tk.mybatis</**groupId**><br>            <**artifactId**>mapper</**artifactId**><br>            <**version**>4.1.5</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-autoconfigure</**artifactId**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**junit/devtools/test/log4j/lombok/--><br>*<**dependency**><br>            <**groupId**>junit</**groupId**><br>            <**artifactId**>junit</**artifactId**><br>            <**version**>${junit.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>log4j</**groupId**><br>            <**artifactId**>log4j</**artifactId**><br>            <**version**>${log4j.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**><br><br><br>

    - 写YML
      > **server.port**=**7777<br><br>****spring.application.name**=**redis7_study<br><br>***# ========================logging=====================<br>***logging.level.root**=**info<br>****logging.level.com.atguigu.redis7**=**info<br>****logging.pattern.console**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n <br><br>****logging.file.name**=**D:/mylogs2023/redis7_study.log<br>****logging.pattern.file**=**%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger- %msg%n<br><br>***# ========================swagger=====================<br>***spring.swagger2.enabled**=**true<br>***#**在**springboot2.6.X**结合**swagger2.9.X**会提示**documentationPluginsBootstrapper**空指针异常，<br>**#**原因是在**springboot2.6.X**中将**SpringMVC**默认路径匹配策略从**AntPathMatcher**更改为**PathPatternParser**，<br>**#**导致出错，解决办法是**matching-strategy**切换回之前**ant_path_matcher<br>***spring.mvc.pathmatch.matching-strategy**=*ant_path_matcher<br><br>**# ========================redis**单机**=====================<br>***spring.redis.database**=**0<br>***#**修改为自己真实**IP<br>***spring.redis.host**=**192.168.111.185<br>****spring.redis.port**=**6379<br>****spring.redis.password**=**111111<br>****spring.redis.lettuce.pool.max-active**=**8<br>****spring.redis.lettuce.pool.max-wait**=**-1ms<br>****spring.redis.lettuce.pool.max-idle**=**8<br>****spring.redis.lettuce.pool.min-idle**=**0<br><br>***# ========================alibaba.druid=====================<br>***spring.datasource.type**=**com.alibaba.druid.pool.DruidDataSource<br>****spring.datasource.driver-class-name**=**com.mysql.jdbc.Driver<br>****spring.datasource.url**=**jdbc:mysql://localhost:3306/bigdata?useUnicode=true&characterEncoding=utf-8&useSSL=false<br>****spring.datasource.username**=**root<br>****spring.datasource.password**=**123456<br>****spring.datasource.druid.test-while-idle**=**false<br><br>***# ========================mybatis===================<br>***mybatis.mapper-locations**=**classpath:mapper/*.xml<br>****mybatis.type-aliases-package**=**com.atguigu.redis7.entities<br><br>***# ========================redis**集群**=====================<br>#spring.redis.password=111111<br>##**获取失败 最大重定向次数<br>**#spring.redis.cluster.max-redirects=3<br>#spring.redis.lettuce.pool.max-active=8<br>#spring.redis.lettuce.pool.max-wait=-1ms<br>#spring.redis.lettuce.pool.max-idle=8<br>#spring.redis.lettuce.pool.min-idle=0<br>##**支持集群拓扑动态感应刷新**,**自适应拓扑刷新是否使用所有可用的更新，默认**false**关闭<br>**#spring.redis.lettuce.cluster.refresh.adaptive=true<br>##**定时刷新<br>**#spring.redis.lettuce.cluster.refresh.period=2000<br>#spring.redis.cluster.nodes=192.168.111.185:6381,192.168.111.185:6382,192.168.111.172:6383,192.168.111.172:6384,192.168.111.184:6385,192.168.111.184:6386*

    - 主启动
      > **package**com.atguigu.redis7;<br><br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br>**import**tk.mybatis.spring.annotation.MapperScan;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-10 23:39<br> */<br>*@SpringBootApplication<br>@MapperScan(**"com.atguigu.redis7.mapper"**) *//import tk.mybatis.spring.annotation.MapperScan;<br>***public class**Redis7Study7777<br>{<br>    **public static void**main(String[] args)<br>    {<br>        SpringApplication.*run*(Redis7Study7777.**class**,args);<br>    }<br>}<br><br>

    - 业务类

      - Case01

        - 新建测试案例，hello入门
          > @Test<br>    **public void**testGuavaWithBloomFilter()<br>    {<br>*//**创建布隆过滤器对象<br>*BloomFilter&lt;Integer> filter = BloomFilter.*create*(Funnels.*integerFunnel*(), 100);<br>*//**判断指定元素是否存在<br>*System.***out***.println(filter.mightContain(1));<br>        System.***out***.println(filter.mightContain(2));<br>*//**将元素添加进布隆过滤器<br>*filter.put(1);<br>        filter.put(2);<br>        System.***out***.println(filter.mightContain(1));<br>        System.***out***.println(filter.mightContain(2));<br>    }

      - Case02

        - GuavaBloomFilterController
          > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.service.GuavaBloomFilterService;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.web.bind.annotation.PathVariable;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**javax.annotation.Resource;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-30 16:50<br> */<br>*@Api(tags = **"google****工具****Guava****处理布隆过滤器****"**)<br>@RestController<br>@Slf4j<br>**public class**GuavaBloomFilterController<br>{<br>    @Resource<br>    **private**GuavaBloomFilterService **guavaBloomFilterService**;<br><br>    @ApiOperation(**"guava****布隆过滤器插入****100****万样本数据并额外****10W****测试是否存在****"**)<br>    @RequestMapping(value = **"/guavafilter"**,method = RequestMethod.***GET***)<br>    **public void**guavaBloomFilter()<br>    {<br>        **guavaBloomFilterService**.guavaBloomFilter();<br>    }<br>}<br><br>

        - GuavaBloomFilterService
          > **package**com.atguigu.redis7.service;<br><br>**import**com.google.common.hash.BloomFilter;<br>**import**com.google.common.hash.Funnels;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.ArrayList;<br>**import**java.util.List;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-30 16:50<br> */<br>*@Service<br>@Slf4j<br>**public class**GuavaBloomFilterService{<br>    **public static final int*****_1W***= 10000;<br>    *//**布隆过滤器里预计要插入多少数据<br>***public static int***size*= 100 * ***_1W***;<br>    *//**误判率**,**它越小误判的个数也就越少**(**思考，是不是可以设置的无限小，没有误判岂不更好**)<br>    //fpp the desired false positive probability<br>***public static double***fpp*= 0.03;<br>    *//**构建布隆过滤器<br>***private static**BloomFilter&lt;Integer> *bloomFilter*= BloomFilter.*create*(Funnels.*integerFunnel*(), *size*,*fpp*);<br>    **public void**guavaBloomFilter(){<br>        *//1**先往布隆过滤器里面插入**100**万的样本数据<br>***for**(**int**i = 1; i <=*size*; i++) {<br>            *bloomFilter*.put(i);<br>        }<br>        *//**故意取**10**万个不在过滤器里的值，看看有多少个会被认为在过滤器里<br>*List&lt;Integer> list = **new**ArrayList<>(10 * ***_1W***);<br>        **for**(**int**i = *size*+1; i <= *size*+ (10 ****_1W***); i++) {<br>            **if**(*bloomFilter*.mightContain(i)) {<br>                ***log***.info(**"****被误判了****:{}"**,i);<br>                list.add(i);<br>            }<br>        }<br>        ***log***.info(**"****误判的总数量：****:{}"**,list.size());<br>    }<br>}<br>

          - 取样本100W数据，查查不在100W范围内，其它10W数据是否存在

          - 上一步结论
            > 现在总共有10万数据是不存在的，误判了3033次，
            >
            > 原始样本：100W
            >
            > 不存在数据:1000001W---1100000W
            >
            > 我们计算下误判率:===========》  ![示意图](../images/5a0ff52219509a93.png)<br>图片文字（OCR）：计 算 器 示 冫 佳 历 史 讠 己 景 彐 2 彐 3 ÷ 12020D = 0 · 03033 记 忆 3033 10 開 開 = 0 ． 03033
            >
            > ![示意图](../images/e6625ec34eee9879.png)<br>图片文字（OCR）：0 VOid 」 BloomFilter&lt;Integer> bloomFilter = BIoomFiIter.Create(FunneIS. integerFunne[ （ ） , / / 化 0 力 》 09 佩 苤 ， input or int 1 1 ； 1 < = 5 tZe b100mFi1ter .put(i), 1 ArrayList&lt;Integer> list new ArrayList<>( initialCapacity: 19 巫 if 〈 bIoomFi1ter 、 ． mightContain( 1 ） ） { Size) ； “ 发 生 了 误 判 ： system.out.println( “ list.add(i); 199g797 1999859 1099882 199g947 十 i ） ； BloomfilterDemo 一 发 生 了 误 判 ： “ 发 生 了 以 判 ： 一 发 生 了 误 判 ： 一 误 判 的 数 量 ．

    - debug源码分析下，看看hash函数

    - 布隆过滤器说明
      > <br>
      >
      > ![示意图](../images/5d0632c93303199e.png)<br>图片文字（OCR）：非 法 请 求 ． 过 滤 99 ％ @ 布 隆 过 器 过 滤 器 误 判 ， 漏 掉 1 ％ 非 法 请 求 @ 返 回 查 询 失 败 ， 并 向 缓 存 中 缓 存 一 个 过 期 时 间 短 的 NULL O 缓 存 查 询 失 败 ， 互 斥 查 询 DB @ 数 据 库 D B 查 询 失 败 返 回 NULL @

- 家庭作业思考题：黑名单使用
  > ![示意图](../images/da2c7da1cbc359a9.png)<br>图片文字（OCR）：让 布 隆 过 滤 器 作 客 吏 用 就 0000000000000 《 不 存 在 茬 荐 后 更 新 过 滤 器 ， 新 庭 加 鼕 望 荐 现 颜 用 户 BloomFilter 黑 名 单 ， 存 在 说 明 准 荐 过 不 存 在 惬 送 複 频 洁 甲 户 抖 音 防 止 准 荐 生 视 频 ， 饿 了 么 防 止 准 荐 巪 优 惠 券 ， 准 荐 过 的 尽 景 别 在 生 0 准 荐 存 在 ． 不 北 送 准 荐 时 先 去 布 隆 泣 滤 器 判 断 ， 说 明 在 里 名 单 里 面 ， 已 经 准 荐 过 不 再 0 准 荐 就 是 新 视 频 ， 准 荐 给 用 F 并 更 新 进 布 隆 泣 滤 器 ， 防 止 下 次 生

## 缓存击穿

### 是什么

#### 大量的请求同时查询一个 key 时，<br>此时这个key正好失效了，就会导致大量的请求都打到数据库上面去

#### 简单说就是热点key突然失效了，暴打mysql

#### 备注

- 穿透和击穿，截然不同

### 危害

#### 会造成某一时刻数据库请求量过大，压力剧增。

#### 一般技术部门需要知道热点key是那些个？做到心里有数防止击穿

### 解决

#### （无标题主题）　![主题图片](../images/325c2c37c30bce38.png)

#### 热点key失效

- 时间到了自然清除但还被访问到

- delete掉的key，刚巧又被访问

#### 方案1：差异失效时间，对于访问频繁的热点key，干脆就不设置过期时间

#### 方案2：互斥跟新，采用双检加锁策略
> 多个线程同时去查询数据库的这条数据，那么我们可以在第一个查询数据的请求上使用一个 互斥锁来锁住它。
>
> 其他的线程走到这一步拿不到锁就等着，等第一个线程查询到了数据，然后做缓存。后面的线程进来发现已经有缓存了，就直接走缓存。
>
> ![示意图](../images/58979dc768e43257.png)<br>图片文字（OCR）：pubtic St ring 9 （ St ring key) { String va tue = redis.get(key); / / 資 询 缓 存 if (vatue ！ = nult) { / / 缓 存 存 在 直 接 返 回 u rn } etse { / / 存 不 存 在 则 对 方 法 加 锁 / / 假 设 请 求 量 很 大 ， 缓 存 过 期 synchronized (TestFuture.ctass) { value = redis.get(key);// 再 Ä—i8redis if (value ！ 。 null) { / / 0 到 数 据 直 接 返 回 ret u rn value; } else { / / 二 次 0 询 缓 存 也 不 存 在 ， 直 接 va = dao.get(key); / / 数 据 缓 存 redis. setnx(key. t ime ） ； / / 返 回 ret u rn

### 案例

#### 天猫聚划算功能实现+防止缓存击穿

#### 模拟高并发的天猫聚划算案例code

- 是什么

  - 生产案例网址
    > ![示意图](../images/90156c1bd503998d.png)<br>图片文字（OCR）：！ Re 卩 0 引 t00 “ 中 国 大 taobao.com 女 装 / 内 衣 巳 T zzwbuy 与 0 互 网 ， 何 “ ． CategOO•' ： 」 ava-Co.. 國 」 “ a 基 我 的 宝 物 车 囗 賣 收 夹 囗 囗 JVM 商 品 分 类 免 开 店 搜 索 囗 干 牛 卖 家 中 心 囗 囗 囗 boot-cloud 三 网 站 航 联 系 客 去 红 包 宝 Taobao 主 题 市 场 家 居 Q 岩 轮 火 机 新 连 衣 裙 四 件 0 00 一 《 0 时 尚 女 鞋 短 半 身 裙 里 士 外 0 行 车 记 录 仪 新 里 鞋 耳 机 时 尚 女 包 沙 左 天 猫 聚 划 算 天 猫 超 市 《 司 法 拍 卖 飞 猪 蘸 行 天 天 特 卖 淘 小 诵 造 新 货 苏 宁 易 淘 宝 心 选 母 婴 箪 装 好 房 租 赁 优 质 商 铺 智 能 生 活 Hi! zzwbuy 0 金 币 抵 涉 会 员 俱 乐 部
    >
    > ![示意图](../images/0fefe670de2dc849.png)<br>图片文字（OCR）：桃 李 酵 母 面 包 早 餐 雩 盒 巧 克 力 多 口 小 食 品 网 纟 I 代 餐 蛋 糕 持 产 爆 款 w 多 囗 烁 元 0 早 天 新 过 保 桃 莩 工 厂 嵐 0 刂 吡 商 長 止 在 加 臨 划 0 ， 1 人 12 刂 后 束 。 0 尽 戌 买 ！ 事 店 动 ¥ 39 ． 80 ． 39 6 元 减 10 元 辽 扌 0 至 北 v 区 v 悛@包的 2 万 + 计 价 58121 圭 鑫 忧 v 汪 干 总 卜 分 19

- 问题，热点key突然失效导致了缓存击穿

- 技术方案实现

  - 分析过程
    > | 步骤 | 说明 |
    > | --- | --- |
    > | 1 | 100%高并发，绝对不可以用mysql实现 |
    > | 2 | 先把mysql里面参加活动的数据抽取进redis，一般采用定时器扫描来决定上线活动还是下线取消。 |
    > | 3 | 支持分页功能，一页20条记录 |
    > |  | 请大家思考，redis里面什么样子的数据类型支持上述功能？ |
    >
    > 高并发+定时任务+分页显示。。。。

  - redis数据类型选型
    > <br>
    >
    > ![示意图](../images/fb982728f998d725.png)<br>图片文字（OCR）：6379 > LPUSH jhS1 PI P2 P3 P4 P5 P6 P7 P8 P9 p10 127 0 0 1 ' lnte 10 6379 > LRANG E jhs1 0 5 27 ． 0 0 1 ） " p10 " 0 27 0 0 1 ' 6379 >

  - springboot+redis实现高并发的聚划算业务V2

    - 建Module

      - 修改redis7_study

    - 改POM

      - 无

    - 写YML

      - 无

    - 主启动

      - 无

    - 业务类

      - entity
        > **package**com.atguigu.redis7.entities;<br><br>**import**io.swagger.annotations.ApiModel;<br>**import**lombok.AllArgsConstructor;<br>**import**lombok.Data;<br>**import**lombok.NoArgsConstructor;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-31 14:24<br> */<br>*@Data<br>@AllArgsConstructor<br>@NoArgsConstructor<br>@ApiModel(value = **"****聚划算活动****producet****信息****"**)<br>**public class**Product<br>{<br>    *//**产品**ID<br>***private**Long **id**;<br>    *//**产品名称<br>***private**String **name**;<br>    *//**产品价格<br>***private**Integer **price**;<br>    *//**产品详情<br>***private**String **detail**;<br>}<br><br>

      - JHSTaskService
        > **package**com.atguigu.redis7.service;<br><br>**import**cn.hutool.core.date.DateUtil;<br>**import**com.atguigu.redis7.entities.Product;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.PostConstruct;<br>**import**java.util.ArrayList;<br>**import**java.util.List;<br>**import**java.util.Random;<br>**import**java.util.concurrent.TimeUnit;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-31 14:26<br> */<br>*@Service<br>@Slf4j<br>**public class**JHSTaskService<br>{<br>    **public  static final**String ***JHS_KEY***=**"jhs"**;<br>    **public  static final**String ***JHS_KEY_A***=**"jhs:a"**;<br>    **public  static final**String ***JHS_KEY_B***=**"jhs:b"**;<br><br>    @Autowired<br>    **private**RedisTemplate **redisTemplate**;<br><br>    */**<br>     ***偷个懒不加**mybatis**了，模拟从数据库读取**100**件特价商品，用于加载到聚划算的页面中<br>*******@return<br>*****/<br>***private**List&lt;Product> getProductsFromMysql() {<br>        List&lt;Product> list=**new**ArrayList<>();<br>        **for**(**int**i = 1; i <=20; i++) {<br>            Random rand = **new**Random();<br>            **int**id= rand.nextInt(10000);<br>            Product obj=**new**Product((**long**) id,**"product"**+i,i,**"detail"**);<br>            list.add(obj);<br>        }<br>        **return**list;<br>    }<br><br>    @PostConstruct<br>    **public void**initJHS(){<br>        ***log***.info(**"****启动定时器淘宝聚划算功能模拟****.........."**+ DateUtil.*now*());<br>        **new**Thread(() -> {<br>            *//**模拟定时器一个后台任务，定时把数据库的特价商品，刷新到**redis**中<br>***while**(**true**){<br>                *//**模拟从数据库读取**100**件特价商品，用于加载到聚划算的页面中<br>*List&lt;Product> list=**this**.getProductsFromMysql();<br>                *//**采用**redis list**数据结构的**lpush**来实现存储<br>***this**.**redisTemplate**.delete(***JHS_KEY***);<br>                *//lpush**命令<br>***this**.**redisTemplate**.opsForList().leftPushAll(***JHS_KEY***,list);<br>                *//**间隔一分钟 执行一遍，模拟聚划算每**3**天刷新一批次参加活动<br>***try**{ TimeUnit.***MINUTES***.sleep(1); } **catch**(InterruptedException e) { e.printStackTrace(); }<br><br>                ***log***.info(**"runJhs****定时刷新****.............."**);<br>            }<br>        },**"t1"**).start();<br>    }<br>}<br>*<br>*

        - 采用定时器将参与聚划算活动的特价商品新增进入redis中

      - JHSProductController
        > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.entities.Product;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.util.CollectionUtils;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**java.util.List;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-31 14:29<br> */<br>*@RestController<br>@Slf4j<br>@Api(tags = **"****聚划算商品列表接口****"**)<br>**public class**JHSProductController<br>{<br>    **public  static final**String ***JHS_KEY***=**"jhs"**;<br>    **public  static final**String ***JHS_KEY_A***=**"jhs:a"**;<br>    **public  static final**String ***JHS_KEY_B***=**"jhs:b"**;<br><br>    @Autowired<br>    **private**RedisTemplate **redisTemplate**;<br><br>    */**<br>     ***分页查询：在高并发的情况下，只能走**redis**查询，走**db**的话必定会把**db**打垮<br>*******@param******page<br>*********@param******size<br>*********@return<br>*****/<br>*@RequestMapping(value = **"/pruduct/find"**,method = RequestMethod.***GET***)<br>    @ApiOperation(**"****按照分页和每页显示容量，点击查看****"**)<br>    **public**List&lt;Product> find(**int**page, **int**size) {<br>        List&lt;Product> list=**null**;<br><br>        **long**start = (page - 1) * size;<br>        **long**end = start + size - 1;<br><br>        **try**{<br>            *//**采用**redis list**数据结构的**lrange**命令实现分页查询<br>*list = **this**.**redisTemplate**.opsForList().range(***JHS_KEY***, start, end);<br>            **if**(CollectionUtils.*isEmpty*(list)) {<br>                *//****TODO******走******DB******查询<br>***}<br>            ***log***.info(**"****查询结果：****{}"**, list);<br>        } **catch**(Exception ex) {<br>            *//**这里的异常，一般是**redis**瘫痪 ，或**redis**网络**timeout<br>****log***.error(**"exception:"**, ex);<br>            *//****TODO******走******DB******查询<br>***}<br><br>        **return**list;<br>    }<br>}<br><br>

    - 备注

      - 至此步骤，上述聚划算的功能算是完成，请思考在高并发下有什么经典生产问题？

    - Bug和隐患说明

      - 热点key突然失效导致可怕的缓存击穿
        > ![示意图](../images/8345a5a24facc305.png)<br>图片文字（OCR）：@postconstr、 uct public void iniOHS(){ [ 。 g ． info （ " 启 动 定 时 器 淘 宝 聚 划 算 功 能 模 拟 一 new Thr 、 ead(() 一 > { +DateUti1 .now()), 不 是 原 子 性 的 命 令 ， 存 在 热 点 缓 存 突 然 失 效 的 患 / / 拟 定 器 。 定 老 为 痔 / ‰ 霧 《 0 五 s 力 h le (true){ / / 殛 ， 过 以 读 9 痔 / ‰ ， 毋 上 勿 是 矽 巭 垆 / / 五 s 巨 st 7 u 头 奠 在 this.redisTemp1ate.de1ete(Constants.JHS KEY) ； this · redisTemp1ate ． opsFor 、 List() .1eftPushA11(Constants.JHS KEY, try name: "tl" { T1meLJnit.MINUTES.s1eep( tlmeout: 1 ） ； } catch (lnter 、 、 uptedExcept10n e) { e.pr 、 intStackTr 、 ace() Log.info("run 〕 hs 定 时 刷 新 ． ） .start(),
        >
        > ![示意图](../images/947c545eb7019c70.png)<br>图片文字（OCR）：@RequestMapping(va1ue " /pruduct/find" , method @APi0P “ ati 。 n （ " 按 照 分 页 和 每 页 显 示 容 量 ， 点 击 查 看 " ） public List&lt;Pr 、 oduct> find(int page, int size) { L1st&lt;Pr 、 oduct> 1ist=nu11; RequestMethod .GET) long star 、 t (page long end 、 + S 1 Z try { SIZe; / / 买 恸 五 s 巨 s 亡 过 为 有 0 《 cq 四 e 瑜 0 必 分 孬 list = this.r 、 LISt().range(Constants.JHS KEY, end); 热 点 ey 突 然 没 有 了 ， mysq 《 被 打 爆 了 ， 。 （ 丌 一 丌 ） 。 star 、 t, 0 1ectionLJti1s.tsEmpty(11st)) / / TO 羽 走 DB 前 Log.1nf0( } catch (Except10n (x) { / / 返 《 一 胡 々 是 re s ． 荪 [ og ． e 、 、 （ " exception: ex), //TODO 走 DB 孬 return list; 或 ： red 讠 s, 《 0 亡 讠 ' ou 亡

        - delete命令执行的一瞬间有空隙，其它请求线程继续找Redis为null

        - 打到了mysql，暴击......

      - 复习again
        > <br>
        >
        > ![示意图](../images/eb2e2ab1af7ceec8.png)<br>图片文字（OCR）：缓 存 问 题 缓 存 更 新 方 式 缓 存 不 一 致 缓 存 穿 透 缓 存 击 穿 缓 存 雪 崩 产 生 原 因 数 据 变 更 、 缓 存 时 效 性 同 步 更 新 失 败 、 异 步 更 新 恶 意 攻 击 热 点 key 失 效 缓 存 扌 圭 掉 解 决 方 案 同 步 更 新 、 失 效 更 新 、 异 步 更 新 、 定 时 更 新 增 加 重 试 、 补 偿 任 务 、 最 终 一 致 空 对 象 缓 存 、 bloomfilter 过 滤 器 互 斥 更 新 、 随 机 退 避 、 差 异 失 效 时 间 快 速 失 败 熔 断 、 主 从 模 式 、 集 群 模 式

      - 最终目的

        - 2条命令原子性还是其次，主要是防止热key突然失效暴击mysql打爆系统，^_^

    - 进一步升级加固案例

      - 复习，互斥跟新，采用双检加锁策略
        > 多个线程同时去查询数据库的这条数据，那么我们可以在第一个查询数据的请求上使用一个 互斥锁来锁住它。
        >
        > 其他的线程走到这一步拿不到锁就等着，等第一个线程查询到了数据，然后做缓存。后面的线程进来发现已经有缓存了，就直接走缓存。
        >
        > ![示意图](../images/58979dc768e43257.png)<br>图片文字（OCR）：pubtic St ring 9 （ St ring key) { String va tue = redis.get(key); / / 資 询 缓 存 if (vatue ！ = nult) { / / 缓 存 存 在 直 接 返 回 u rn } etse { / / 存 不 存 在 则 对 方 法 加 锁 / / 假 设 请 求 量 很 大 ， 缓 存 过 期 synchronized (TestFuture.ctass) { value = redis.get(key);// 再 Ä—i8redis if (value ！ 。 null) { / / 0 到 数 据 直 接 返 回 ret u rn value; } else { / / 二 次 0 询 缓 存 也 不 存 在 ， 直 接 va = dao.get(key); / / 数 据 缓 存 redis. setnx(key. t ime ） ； / / 返 回 ret u rn

      - 差异失效时间
        > 差异失效时间
        >
        > ![示意图](../images/40af110cad9ae3cb.png)<br>图片文字（OCR）：如 何 解 决 缓 存 击 穿 1 新 建 开 辟 两 块 缓 存 ， 主 A 从 B, 先 更 新 B 再 更 新 A ， 严 格 照 这 个 顺 序 。 2 查 询 先 查 询 主 缓 存 A ， 如 果 A 没 有 （ 消 失 或 者 失 效 了 ） 再 查 询 从 缓 存 B 。 定 时 更 新 从 缓 存 B 定 时 更 新 主 缓 存 A

      - JHSTaskService
        > **package**com.atguigu.redis7.service;<br><br>**import**cn.hutool.core.date.DateUtil;<br>**import**com.atguigu.redis7.entities.Product;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.PostConstruct;<br>**import**java.util.ArrayList;<br>**import**java.util.List;<br>**import**java.util.Random;<br>**import**java.util.concurrent.TimeUnit;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-31 14:26<br> */<br>*@Service<br>@Slf4j<br>**public class**JHSTaskService<br>{<br>    **public  static final**String ***JHS_KEY***=**"jhs"**;<br>    **public  static final**String ***JHS_KEY_A***=**"jhs:a"**;<br>    **public  static final**String ***JHS_KEY_B***=**"jhs:b"**;<br><br>    @Autowired<br>    **private**RedisTemplate **redisTemplate**;<br><br>    */**<br>     ***偷个懒不加**mybatis**了，模拟从数据库读取**100**件特价商品，用于加载到聚划算的页面中<br>*******@return<br>*****/<br>***private**List&lt;Product> getProductsFromMysql() {<br>        List&lt;Product> list=**new**ArrayList<>();<br>        **for**(**int**i = 1; i <=20; i++) {<br>            Random rand = **new**Random();<br>            **int**id= rand.nextInt(10000);<br>            Product obj=**new**Product((**long**) id,**"product"**+i,i,**"detail"**);<br>            list.add(obj);<br>        }<br>        **return**list;<br>    }<br><br>    *//@PostConstruct<br>***public void**initJHS(){<br>        ***log***.info(**"****启动定时器淘宝聚划算功能模拟****.........."**+ DateUtil.*now*());<br>        **new**Thread(() -> {<br>            *//**模拟定时器，定时把数据库的特价商品，刷新到**redis**中<br>***while**(**true**){<br>                *//**模拟从数据库读取**100**件特价商品，用于加载到聚划算的页面中<br>*List&lt;Product> list=**this**.getProductsFromMysql();<br>                *//**采用**redis list**数据结构的**lpush**来实现存储<br>***this**.**redisTemplate**.delete(***JHS_KEY***);<br>                *//lpush**命令<br>***this**.**redisTemplate**.opsForList().leftPushAll(***JHS_KEY***,list);<br>                *//**间隔一分钟 执行一遍<br>***try**{ TimeUnit.***MINUTES***.sleep(1); } **catch**(InterruptedException e) { e.printStackTrace(); }<br><br>                ***log***.info(**"runJhs****定时刷新****.............."**);<br>            }<br>        },**"t1"**).start();<br>    }<br><br>    @PostConstruct<br>    **public void**initJHSAB(){<br>        ***log***.info(**"****启动****AB****定时器计划任务淘宝聚划算功能模拟****.........."**+DateUtil.*now*());<br>        **new**Thread(() -> {<br>            *//**模拟定时器，定时把数据库的特价商品，刷新到**redis**中<br>***while**(**true**){<br>                *//**模拟从数据库读取**100**件特价商品，用于加载到聚划算的页面中<br>*List&lt;Product> list=**this**.getProductsFromMysql();<br>                *//**先更新**B**缓存<br>***this**.**redisTemplate**.delete(***JHS_KEY_B***);<br>                **this**.**redisTemplate**.opsForList().leftPushAll(***JHS_KEY_B***,list);<br>                **this**.**redisTemplate**.expire(***JHS_KEY_B***,20L,TimeUnit.***DAYS***);<br>                *//**再更新**A**缓存<br>***this**.**redisTemplate**.delete(***JHS_KEY_A***);<br>                **this**.**redisTemplate**.opsForList().leftPushAll(***JHS_KEY_A***,list);<br>                **this**.**redisTemplate**.expire(***JHS_KEY_A***,15L,TimeUnit.***DAYS***);<br>                *//**间隔一分钟 执行一遍<br>***try**{ TimeUnit.***MINUTES***.sleep(1); } **catch**(InterruptedException e) { e.printStackTrace(); }<br><br>                ***log***.info(**"runJhs****定时刷新双缓存****AB****两层****.............."**);<br>            }<br>        },**"t1"**).start();<br>    }<br>}<br><br>

      - JHSProductController
        > **package**com.atguigu.redis7.controller;<br><br>**import**com.atguigu.redis7.entities.Product;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.util.CollectionUtils;<br>**import**org.springframework.web.bind.annotation.RequestMapping;<br>**import**org.springframework.web.bind.annotation.RequestMethod;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**java.util.List;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-31 14:29<br> */<br>*@RestController<br>@Slf4j<br>@Api(tags = **"****聚划算商品列表接口****"**)<br>**public class**JHSProductController<br>{<br>    **public  static final**String ***JHS_KEY***=**"jhs"**;<br>    **public  static final**String ***JHS_KEY_A***=**"jhs:a"**;<br>    **public  static final**String ***JHS_KEY_B***=**"jhs:b"**;<br><br>    @Autowired<br>    **private**RedisTemplate **redisTemplate**;<br><br>    */**<br>     ***分页查询：在高并发的情况下，只能走**redis**查询，走**db**的话必定会把**db**打垮<br>*******@param******page<br>*********@param******size<br>*********@return<br>*****/<br>*@RequestMapping(value = **"/pruduct/find"**,method = RequestMethod.***GET***)<br>    @ApiOperation(**"****按照分页和每页显示容量，点击查看****"**)<br>    **public**List&lt;Product> find(**int**page, **int**size) {<br>        List&lt;Product> list=**null**;<br><br>        **long**start = (page - 1) * size;<br>        **long**end = start + size - 1;<br><br>        **try**{<br>            *//**采用**redis list**数据结构的**lrange**命令实现分页查询<br>*list = **this**.**redisTemplate**.opsForList().range(***JHS_KEY***, start, end);<br>            **if**(CollectionUtils.*isEmpty*(list)) {<br>                *//****TODO******走******DB******查询<br>***}<br>            ***log***.info(**"****查询结果：****{}"**, list);<br>        } **catch**(Exception ex) {<br>            *//**这里的异常，一般是**redis**瘫痪 ，或**redis**网络**timeout<br>****log***.error(**"exception:"**, ex);<br>            *//****TODO******走******DB******查询<br>***}<br><br>        **return**list;<br>    }<br><br>    @RequestMapping(value = **"/pruduct/findab"**,method = RequestMethod.***GET***)<br>    @ApiOperation(**"****防止热点****key****突然失效，****AB****双缓存架构****"**)<br>    **public**List&lt;Product> findAB(**int**page, **int**size) {<br>        List&lt;Product> list=**null**;<br>        **long**start = (page - 1) * size;<br>        **long**end = start + size - 1;<br>        **try**{<br>            *//**采用**redis list**数据结构的**lrange**命令实现分页查询<br>*list = **this**.**redisTemplate**.opsForList().range(***JHS_KEY_A***, start, end);<br>            **if**(CollectionUtils.*isEmpty*(list)) {<br>                ***log***.info(**"=========A****缓存已经失效了，记得人工修补，****B****缓存自动延续****5****天****"**);<br>                *//**用户先查询缓存**A(**上面的代码**)**，如果缓存**A**查询不到（例如，更新缓存的时候删除了），再查询缓存**B<br>***this**.**redisTemplate**.opsForList().range(***JHS_KEY_B***, start, end);<br>                *//****TODO******走******DB******查询<br>***}<br>            ***log***.info(**"****查询结果：****{}"**, list);<br>        } **catch**(Exception ex) {<br>            *//**这里的异常，一般是**redis**瘫痪 ，或**redis**网络**timeout<br>****log***.error(**"exception:"**, ex);<br>            *//****TODO******走******DB******查询<br>***}<br>        **return**list;<br>    }<br>}

## 总结
> ![示意图](../images/e3775e4cb556a1b7.png)<br>图片文字（OCR）：缓 存 问 题 缓 存 更 新 方 式 缓 存 不 一 致 缓 存 穿 透 缓 存 击 穿 缓 存 雪 崩 产 生 原 因 数 据 变 更 、 缓 存 时 效 性 同 步 更 新 失 败 、 异 步 更 新 恶 意 攻 击 热 点 key 失 效 缓 存 扌 圭 掉 解 决 方 案 同 步 更 新 、 失 效 更 新 、 异 步 更 新 、 定 时 更 新 增 加 重 试 、 补 偿 任 务 、 最 终 一 致 空 对 象 缓 存 、 bloomfilter 过 滤 器 互 斥 更 新 、 随 机 退 避 、 差 异 失 效 时 间 快 速 失 败 熔 断 、 主 从 模 式 、 集 群 模 式

