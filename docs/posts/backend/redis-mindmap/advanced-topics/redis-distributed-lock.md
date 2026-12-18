# 手写Redis分布式锁

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / 手写Redis分布式锁

> [返回总目录](../README.md) · [返回分支](README.md)


## 粉丝反馈回来的题目

### Redis除了拿来做缓存，你还见过基于Redis的什么用法？

#### 数据共享，分布式Session

#### 分布式锁

#### 全局ID

#### 计算器、点赞

#### 位统计

#### 购物车

#### 轻量级消息队列

- list

- stream

#### 抽奖

#### 点赞、签到、打卡

#### 差集交集并集，用户关注、可能认识的人，推荐模型

#### 热点新闻、热搜排行榜

### Redis 做分布式锁的时候有需要注意的问题？

### 你们公司自己实现的分布式锁是否用的setnx命令实现？<br>这个是最合适的吗？你如何考虑分布式锁的可重入问题？

### 如果是 Redis 是单点部署的，会带来什么问题？

#### 那你准备怎么解决单点问题呢？

### Redis集群模式下，比如主从模式，CAP方面有没有什么问题呢？

### 那你简单的介绍一下 Redlock 吧？你简历上写redisson，你谈谈

### Redis分布式锁如何续期？看门狗知道吗？

### 。。。。。。

## 锁的种类

### 单机版同一个JVM虚拟机内，synchronized或者Lock接口

### 分布式多个不同JVM虚拟机，单机的线程锁机制不再起作用，资源类在不同的服务器之间共享了。

## 一个靠谱分布式锁需要具备的条件和刚需

### 独占性

#### OnlyOne，任何时刻只能有且仅有一个线程持有

### 高可用

#### 若redis集群环境下，不能因为某一个节点挂了而出现获取锁和释放锁失败的情况

#### 高并发请求下，依旧性能OK好使

### 防死锁

#### 杜绝死锁，必须有超时控制机制或者撤销操作，有个兜底终止跳出方案

### 不乱抢

#### 防止张冠李戴，不能私下unlock别人的锁，只能自己加锁自己释放，自己约的锁含着泪也要自己解

### 重入性

#### 同一个节点的同一个线程如果获得锁之后，它也可以再次获取这个锁。

## 分布式锁
> <br>
>
> ![示意图](../images/da3cfaa96af9a1e0.png)<br>图片文字（OCR）：set key value [EX seconds] [ PX milliseconds] CNX XX] · EX: key 在 多 少 秒 之 后 过 · PX ： key 在 多 少 秒 之 后 过 期 · NX 当 k 的 时 候 ， 才 创 Ekey ， 效 果 等 同 于 setnx · XX ： 当 ke姬@笥时候 ， 禮 盖 key 127 “ 0 ． 0 ． 1 ： 6379 > set lock pay ex 19 OK 127 ． 0 ． 0 ． 1 ： 6379 > get lock OK (nil) 127 ． 9 ． 9 ． 1 ： 6379 > get lock (nil) NX 127 ． 9 ． 9 ． 1 ： 6379 > set lock order ex 19 NX 127 ． 9 ． 0 ． 1 ： 6379 > set 10 （ k pay ex 19 NX 127 ． 9 ． 9 ． 1 ： 6379 >

### setnx key value
> <br>
>
> ![示意图](../images/6fbd443c1637fe55.png)<br>图片文字（OCR）：127 ． O O. 1 ： 6379 1 127 ． O. O. 1 ： 6379 > 127 ． O. O. 1 ： 6379 1 127 ． O. O. 1 ： 6379 > setnx k1 true setnx k1 true EXPIRE k1 60
>
> <br>
>
> <br>
>
> 差评，setnx+expire不安全，两条命令非原子性的

### set key value [EX seconds] [PX milliseconds] [NX|XX]

## 重点

### JUC中AQS锁的规范落地参考+可重入锁考虑+Lua脚本+Redis命令一步步实现分布式锁

## Base案例(boot+redis)

### 使用场景：

#### 多个服务间保证同一时刻同一时间段内同一用户只能有一个请求(防止关键业务出现并发攻击)

### 建Module

#### redis_distributed_lock2

#### redis_distributed_lock3

### 改POM
> *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"<br>****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.redislock</**groupId**><br>    <**artifactId**>redis_distributed_lock2</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.6.12</**version**><br>        <**relativePath**/> *&lt;!-- lookup parent from repository --><br>*</**parent**><br><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>8</**maven.compiler.source**><br>        <**maven.compiler.target**>8</**maven.compiler.target**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>    </**properties**><br><br><br><br>    <**dependencies**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        *&lt;!--SpringBoot**与**Redis**整合依赖**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-data-redis</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.apache.commons</**groupId**><br>            <**artifactId**>commons-pool2</**artifactId**><br>        </**dependency**>*<br>        &lt;!--swagger2--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger2</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger-ui</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**boottest/lombok/hutool--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>cn.hutool</**groupId**><br>            <**artifactId**>hutool-all</**artifactId**><br>            <**version**>5.8.8</**version**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**>

### 写YML
> **server.port**=**7777<br><br>****spring.application.name**=**redis_distributed_lock<br>***# ========================swagger2=====================<br># http://localhost:7777/swagger-ui.html<br>***swagger2.enabled**=**true<br>****spring.mvc.pathmatch.matching-strategy**=*ant_path_matcher<br><br>**# ========================redis**单机**=====================<br>***spring.redis.database**=**0<br>****spring.redis.host**=**192.168.111.185<br>****spring.redis.port**=**6379<br>****spring.redis.password**=**111111<br>****spring.redis.lettuce.pool.max-active**=**8<br>****spring.redis.lettuce.pool.max-wait**=**-1ms<br>****spring.redis.lettuce.pool.max-idle**=**8<br>****spring.redis.lettuce.pool.min-idle**=**0**

### 主启动
> **package**com.atguigu.redislock;<br><br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-12 22:20<br> */<br>*@SpringBootApplication<br>**public class**RedisDistributedLockApp7777<br>{<br>    **public static void**main(String[] args)<br>    {<br>        SpringApplication.*run*(RedisDistributedLockApp7777.**class**,args);<br>    }<br>}<br><br>

### 业务类

#### Swagger2Config
> **package**com.atguigu.redislock.config;<br><br>**import**org.springframework.beans.BeansException;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.beans.factory.config.BeanPostProcessor;<br>**import**org.springframework.context.annotation.Bean;<br>**import**org.springframework.context.annotation.Configuration;<br>**import**org.springframework.web.servlet.mvc.method.RequestMappingInfoHandlerMapping;<br>**import**springfox.documentation.builders.ApiInfoBuilder;<br>**import**springfox.documentation.builders.PathSelectors;<br>**import**springfox.documentation.builders.RequestHandlerSelectors;<br>**import**springfox.documentation.service.ApiInfo;<br>**import**springfox.documentation.spi.DocumentationType;<br>**import**springfox.documentation.spring.web.plugins.Docket;<br>**import**springfox.documentation.spring.web.plugins.WebMvcRequestHandlerProvider;<br>**import**springfox.documentation.swagger2.annotations.EnableSwagger2;<br><br>**import**java.time.LocalDateTime;<br>**import**java.time.format.DateTimeFormatter;<br>**import**java.util.List;<br>**import**java.util.stream.Collectors;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-12 21:55<br> */<br>*@Configuration<br>@EnableSwagger2<br>**public class**Swagger2Config<br>{<br>    @Value(**"${swagger2.enabled}"**)<br>    **private**Boolean **enabled**;<br><br>    @Bean<br>    **public**Docket createRestApi() {<br>        **return new**Docket(DocumentationType.***SWAGGER_2***)<br>                .apiInfo(apiInfo())<br>                .enable(**enabled**)<br>                .select()<br>                .apis(RequestHandlerSelectors.*basePackage*(**"com.atguigu.redislock"**)) *//**你自己的**package<br>*.paths(PathSelectors.*any*())<br>                .build();<br>    }<br>    **private**ApiInfo apiInfo() {<br>        **return new**ApiInfoBuilder()<br>                .title(**"springboot****利用****swagger2****构建****api****接口文档****"**+**"****\t****"**+ DateTimeFormatter.*ofPattern*(**"yyyy-MM-dd"**).format(LocalDateTime.*now*()))<br>                .description(**"springboot+redis****整合****"**)<br>                .version(**"1.0"**)<br>                .termsOfServiceUrl(**"https://www.baidu.com/"**)<br>                .build();<br>    }<br><br>}<br><br><br>

#### RedisConfig
> **package**com.atguigu.redislock.config;<br><br>**import**org.springframework.context.annotation.Bean;<br>**import**org.springframework.context.annotation.Configuration;<br>**import**org.springframework.data.redis.connection.lettuce.LettuceConnectionFactory;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.data.redis.serializer.GenericJackson2JsonRedisSerializer;<br>**import**org.springframework.data.redis.serializer.StringRedisSerializer;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-02 11:25<br> */<br>*@Configuration<br>**public class**RedisConfig<br>{<br>    @Bean<br>    **public**RedisTemplate&lt;String, Object> redisTemplate(LettuceConnectionFactory lettuceConnectionFactory)<br>    {<br>        RedisTemplate&lt;String,Object> redisTemplate = **new**RedisTemplate<>();<br>        redisTemplate.setConnectionFactory(lettuceConnectionFactory);<br>        *//**设置**key**序列化方式**string<br>*redisTemplate.setKeySerializer(**new**StringRedisSerializer());<br>        *//**设置**value**的序列化方式**json<br>*redisTemplate.setValueSerializer(**new**GenericJackson2JsonRedisSerializer());<br><br>        redisTemplate.setHashKeySerializer(**new**StringRedisSerializer());<br>        redisTemplate.setHashValueSerializer(**new**GenericJackson2JsonRedisSerializer());<br><br>        redisTemplate.afterPropertiesSet();<br><br>        **return**redisTemplate;<br>    }<br>}<br><br><br>

#### InventoryService
> **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        **lock**.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **lock**.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br><br>

#### InventoryController
> **package**com.atguigu.redislock.controller;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**com.atguigu.redislock.service.InventoryService;<br>**import**io.swagger.annotations.Api;<br>**import**io.swagger.annotations.ApiOperation;<br>**import**lombok.Getter;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.web.bind.annotation.GetMapping;<br>**import**org.springframework.web.bind.annotation.ResponseStatus;<br>**import**org.springframework.web.bind.annotation.RestController;<br><br>**import**java.util.concurrent.atomic.AtomicInteger;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-12 17:05<br> */<br>*@RestController<br>@Api(tags = **"redis****分布式锁测试****"**)<br>**public class**InventoryController<br>{<br>    @Autowired<br>    **private**InventoryService **inventoryService**;<br><br>    @ApiOperation(**"****扣减库存，一次卖一个****"**)<br>    @GetMapping(value = **"/inventory/sale"**)<br>    **public**String sale()<br>    {<br>        **return****inventoryService**.sale();<br>    }<br>}<br>

### 丝袜哥

#### http://localhost:7777/swagger-ui.html#/

## 手写分布式锁思路分析2023

### 大家来找茬

#### 上面测试通过求吐槽

- 初始化版本简单添加

  - 业务类

    - InventoryService
      > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        **lock**.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **lock**.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br><br>

    - 请将7777的业务逻辑代码原样拷贝到8888

  - 加了synchronized或者Lock

- nginx分布式微服务架构

  - 问题

    - V2.0版本代码分布式部署后，单机锁还是出现超卖现象，需要分布式锁

      - （无标题主题）　![主题图片](../images/9315c170bc61ec73.png)

    - Nginx配置负载均衡

      - 命令地址+配置地址

        - 命令地址

          - /usr/local/nginx/sbin

        - 配置地址

          - /usr/local/nginx/conf

      - 启动

        - /usr/local/nginx/sbin

          - ./nginx

        - 启动Nginx并测试通过，浏览器看到nginx欢迎welcome页面

      - /usr/local/nginx/conf目录下修改配置文件<br>nginx.conf新增反向代理和负载均衡配置
        > ![示意图](../images/9aed8a3aa89a0777.png)<br>图片文字（OCR）：#gzip 0 n ； upstream myngl server 192 server 192 ． server { listen 68 ． 111 ． 1 ： 1111 weight=l; ， 111 ． 1 ： 2222 weight=l; server name #charset koi8- r; t; #access_log logs/host. a cess 10g maln; location / #root rOX index html a S S t index. htm //m n lnx I n ex.

      - 关闭

        - /usr/local/nginx/sbin

          - ./nginx -s stop

      - 指定配置启动
        > ![示意图](../images/083d2a49b9ad1f94.png)<br>图片文字（OCR）：u S r 10Ca1 n inx Sbin [ rootazyy sbin] # ll 总 用 量 3736 1 root root 3825536 7 月 29 22 ： 34 rwxr- xr- X. nglnx [ rootazyy sbin] # [ rootazyy sbin] # [ rootazyy sbin] # /nginx 一 c /usr/local/nginx/conf/nginx conf [ rootazyy sbin]# [ rootazyy sbin]# 0 [ rootazyy sbin] #
        >
        > ./nginx -c /usr/local/nginx/conf/nginx.conf

        - 在/usr/local/nginx/sbin路径下执行下面的命令

        - ./nginx -c /usr/local/nginx/conf/nginx.conf

      - 重启

        - /usr/local/nginx/sbin

          - ./nginx -s reload

    - V2.0版本代码修改+启动两个微服务

      - 7777

        - InventoryService
          > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        **lock**.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **lock**.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br><br>

      - 8888

        - InventoryService
          > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        **lock**.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **lock**.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br><br>

      - 通过Nginx访问，你的Linux服务器地址IP，反向代理+负载均衡

        - 可以点击看到效果，一边一个，默认轮询

        - http://192.168.111.185/inventory/sale

    - 上面纯手点验证OK，下面高并发模拟

      - （无标题主题）　![主题图片](../images/85bf1aeb7fb86832.png)

      - 线程组redis
        > <br>
        >
        > ![示意图](../images/7d3b92372a5f8ec0.png)<br>图片文字（OCR）：到 TTP ， 啦 线 程 组 名 称 ： ##*Hredis 在 取 样 詣 误 后 要 行 的 动 作 线 程 訕 ： 2 囗 囗 Ramp-Up PeriOd ()n seconds) ： 囗 环 次 訕 永 远 1 [ 囗 Delay Th read creation until needed i! 周

        - 100个商品足够了

      - http请求
        > ![示意图](../images/004e6b2708bf8a28.png)<br>图片文字（OCR）：V Test Plan V ] rea d Group1 V ／ HTTP Request2 Aggregate R 已 po 改 HTTP Request Na m 已 HTTP Request2 〔 omm 已 n d 分 布 式 V2 £ ， nginx 访 问 7777 88 8asic Advanced Web Server Protocol [http]: HTTP Request http Path: Server Na m e or 甲 ： /inventory/sale 1g2 口 6 1 1 L175 Po 改 N 凵 m ber: Conten 匚 ] 0 、 巧 “ 0 m b d 5

      - jmeter压测
        > ![示意图](../images/0427e027918b7736.png)<br>图片文字（OCR）：RedisDistributedLockA RedisDistributedLockApp7777 ． 7777 / > ÉN0t Started Spmng 800t 成 功 卖 出 一 个 商 品 ， Debugger [ 》 〔 0n5 引 e 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 97 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 95 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 93 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 91 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 89 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 87 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 85 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 83 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 81 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 79 服 务 端 口 库 存 軀 余 ． 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 72 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 68 服 务 端 口 9 服 务 端 口 76 服 务 端 《 ] 79 服 务 端 口 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888 ： 8888
        >
        > ![示意图](../images/2defe4edcdbe1834.png)<br>图片文字（OCR）：Debugger [ 》 〔 0n5 引 e 0 Spmng 800t ， Running RedisDistributedLockA RedisDistributedLockApp7777 ： 7777 ／ Not Starte 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 98 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： ％ 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 92 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 99 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 88 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 86 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 8 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 82 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： 89 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 78 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 76 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 75 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 71 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 短 余 ： 69 服 务 端 口 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 73 服 务 端 口 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777 ： 7777

      - 76号商品被卖出2次，出现超卖故障现象

    - bug-why

      - 为什么加了synchronized或者Lock还是没有控制住？

      - 解释
        > 在单机环境下，可以使用synchronized或Lock来实现。
        >
        > 但是在分布式系统中，因为竞争的线程可能不在同一个节点上（同一个jvm中），
        >
        > 所以需要一个让所有进程都能访问到的锁来实现(比如redis或者zookeeper来构建)
        >
        > 不同进程jvm层面的锁就不管用了，那么可以利用第三方的一个组件，来获取锁，未获取到锁，则阻塞当前想要运行的线程

    - 分布式锁出现

      - 能干嘛

        - 跨进程+跨服务

        - 解决超卖

        - 防止缓存击穿

  - 解决

    - 上redis分布式锁setnx
      > <br>
      >
      > ![示意图](../images/d940839289fd9592.png)<br>图片文字（OCR）：RedlS_ S ET EX seconds 一 Set the specified expire time, in seconds. 囗 口 头 那 PX mi//iseconds _ _ Set the s pecified expire ti me, in milliseconds. 卜 以 _ _ Only set the key if it does not already exist. xx _ _ Only set the key if it already exist.

    - 官网

      - https://redis.io/commands/set

- redis分布式锁

  - 修改为3.1版
    > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        String uuidValue = IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();<br><br>        Boolean flag = **stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue);<br>        **if**(!flag){<br>            *//**暂停**20**毫秒后递归调用<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>            sale();<br>        }**else**{<br>            **try**{<br>                *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>                *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>                *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                    **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                    retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                    System.***out***.println(retMessage);<br>                }**else**{<br>                    retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>                }<br>            }**finally**{<br>                **stringRedisTemplate**.delete(key);<br>            }<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br>

    - 通过递归重试的方式

    - 问题

      - 测试手工OK，测试Jmeter压测5000OK

      - 递归是一种思想没错，但是容易导致StackOverflowError，不太推荐，进一步完善

  - 修改为3.2版
    > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        String uuidValue = IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();<br>        **while**(!**stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue)){<br>            *//**暂停20毫秒，类似CAS自旋<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>        }<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **stringRedisTemplate**.delete(key);<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br>

    - 多线程判断想想JUC里面说过的虚假唤醒，用while替代if

    - 用自旋替代递归重试

- 宕机与过期+防止死锁

  - 当前代码为3.2版接上一步

  - 问题

    - 部署了微服务的Java程序机器挂了，代码层面根本没有走到finally这块，<br>没办法保证解锁(无过期时间该key一直存在)，这个key没有被删除，需要加入一个过期时间限定key

  - 解决

    - 修改为4.1版
      > **while**(!**stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue))<br>{<br>    *//**暂停**20**毫秒，进行递归重试**.....<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>}<br><br>**stringRedisTemplate**.expire(key,30L,TimeUnit.***SECONDS***);
      >
      > 请大家思考可以这么操作吗?

    - 4.1版本结论　![图标](../images/a2fbea7c1e4948d5.png) 标记：自定义图标、自定义图标图片1

      - 设置key+过期时间分开了，必须要合并成一行具备原子性
        > <br>
        >
        > ![示意图](../images/c1a18c6feab7e1f5.png)<br>图片文字（OCR）：public Str 、 ing sale() Str 、 1ng 、 etmessage Str 、 ing key zzyyRedisLock" Str 、 1ng value IdLJti1.stmpLeUUID()+ ： +Thr 、 ead.currentThread().getId(), h le （ !stringRedisTemp1ate.opsFor 、 Va1ue().setIfAbsent(key, value)) / / 00 的 似 是 饧 5 try { T1meUnit.MILLISECONDS.s1eep( tlmeout: 29 ） ； } catch (lnterr 、 uptedExcept10n e) { e.pr 、 intStackTr 、 ace() stringRedisTemp1ate.exp1r 、 e(key, tlmeout: IOL, TimeUnit.SECONDS); / / 1 彦 0 惹 Str 、 1ng 、 esult stringRedisTemp1ate · OPS For 、 value() · get （ " inventoryøøl " ） , / / 2 为 是 00 lnteger 、 inventor 、 yNumber 、 r 、 esult null ？ 9 lnteger 、 .parselnt(r 、 esult) ,

    - 修改为4.2版
      > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        String uuidValue = IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();<br><br>        **while**(!**stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue,30L,TimeUnit.***SECONDS***))<br>        {<br>            *//**暂停毫秒<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>        }<br><br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            **stringRedisTemplate**.delete(key);<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br>

      - Jmeter压测OK
        > <br>
        >
        > ![示意图](../images/40290fe79a292d6d.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > （ nil) 127 ． 0 ． 0 ． 1 ： 6379 > nil 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 27 ． 0 ． 0 ． 1 ： 6379 > 27 ． 0 ． 0 ． 1 ： 6379 > set 1nventory001 5000 get 1nventory001 get zzyyRedisLock get zzyyRedisLock get zzyyRe 1sLOC " 17C447f146bd407aab826041e77a482 七 183 " 127 ． 0 ． 0 ． 七 6379 > get zzyyRedisLock " 7546f3052Cd34C00befae23a36536df7 ： 151 " " 1618 " nil) get 1nventory001 ge lnven 0 ry get zzyyRedisLock 0

    - 4.2版本结论　![图标](../images/a2fbea7c1e4948d5.png) 标记：自定义图标、自定义图标图片1

      - 加锁和过期时间设置必须同一行，保证原子性

- 防止误删key的问题

  - 当前代码为4.2版接上一步

  - 问题

    - 实际业务处理时间如果超过了默认设置key的过期时间？？尴尬￣□￣｜｜

    - 张冠李戴，删除了别人的锁
      > ![示意图](../images/f5f880f3251abd00.png)<br>图片文字（OCR）：时 间 点 TI Redis set 亻 t va\ue 进 程 A 进 程 B 0 一 顿 操 作 set vawe set 一 顿 操 作

  - 解决

    - 只能自己删除自己的，不许动别人的

    - 修改为5.0版
      > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        String uuidValue = IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();<br><br>        **while**(!**stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue,30L,TimeUnit.***SECONDS***))<br>        {<br>            *//**暂停毫秒<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>        }<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber+**"****\t****"**+uuidValue;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            *// v5.0**判断加锁与解锁是不是同一个客户端，同一个才行，自己只能删除自己的锁，不误删他人的<br>***if**(**stringRedisTemplate**.opsForValue().get(key).equalsIgnoreCase(uuidValue)){<br>                **stringRedisTemplate**.delete(key);<br>            }<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br>

- Lua保证原子性

  - 当前代码为5.0版接上一步
    > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        String uuidValue = IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();<br><br>        **while**(!**stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue,30L,TimeUnit.***SECONDS***))<br>        {<br>            *//**暂停毫秒<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>        }<br><br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber+**"****\t****"**+uuidValue;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            *// v5.0**判断加锁与解锁是不是同一个客户端，同一个才行，自己只能删除自己的锁，不误删他人的<br>***if**(**stringRedisTemplate**.opsForValue().get(key).equalsIgnoreCase(uuidValue))<br>            {<br>                **stringRedisTemplate**.delete(key);<br>            }<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br><br>

  - 问题

    - finally块的判断+del删除操作不是原子性的

  - 启用lua脚本编写redis分布式锁判断+删除判断代码

    - lua脚本
      > ![示意图](../images/8a3ae684e2006acd.png)<br>图片文字（OCR）：Lua 设 计 目 的 冥 谩 计 苎 的 是 六 Lua 4 寺 ' 性 Lua 是 一 种 轻 量 小 巧 的 苓 言 用 标 准 C 语 言 写 并 湃 代 码 形 开 放 。 从 而 为 0 甲 程 供 瑟 恬 的 扩 和 定 制 功 能 ． ． 讠 鼽 十 苎 的 是 为 了 嵌 入 0 甲 程 中 。 Lua 是 巴 西 里 约 热 丙 卢 天 主 教 丈 字 (PontificaI Catnolic University Ri0 de 」 an ℃ 〕 里 的 一 一 个 研 小 绢 于 1993 ： 幸 发 日 勹 泫 刂 且 0 苋 有 飞 Rob 巳 lerusalimscny 、 Waldemar Celes 和 Luiz Henrique de FigueiredO. 惺 李 中 ． 从 而 六 过 甲 惺 适 的 扩 和 定 制 功 能 ： 轻 级 它 甲 旀 茬 C 浯 言 写 荠 以 源 代 码 形 开 如 译 仅 仅 一 百 余 K ， 可 以 很 方 使 的 入 别 的 过 已 可 扩 展 L “ 憐 了 喲 易 于 使 甲 的 扩 接 二 和 机 制 ： 宿 芏 言 〔 湮 是 C C 斗 + 〕 这 些 功 《 老 L “ 可 以 底 甲 它 们 ， 就 是 苓 莱 丙 的 功

    - 官网

      - https://redis.io/docs/reference/patterns/distributed-locks/

      - 官方脚本
        > https://redis.io/docs/reference/patterns/distributed-locks/
        >
        > ![示意图](../images/ddfadfbe6853c254.png)<br>图片文字（OCR）：redis Command key specificati Command tips Debugging Gophe 「 protocol lnternals Modules API Optimization Patterns gulk 《 0 彐 din Distributed locks Secondary indexing Patterns example P ℃ toco 《 spec S1gnal handling SentineI clients Redis Stack GET STARTED DOCS COMMANDS RESOURCES COMMUNITY Search... 認 K Basically the random value iS used in order tO release the lOCk in a safe way, with a script that tells Redis: remove the key only if it exists and the value stored at the key is exactly the 0 n e 《 expect tO be. This is accomplished by the following Lua script: if redis.ca11("get",KEYS[1]) ARGV[ 1 ] then return redis.ca11("del",KEYS[1]) return 0 end ThiS iS important in order tO avoid removing a lOCk that was created by another client. For example a client may acquire the lock, get blocked performing some operation for longer than the lock validity time (the time at which the key will expire), and later remove the lock, that was already acquired by some other client. USing just DEL iS not safe as a client may rem OVe another client's lOCk. With the above script instead every lock is "signed" with a random string, SO the lock will be removed on if it iS still the 0 n e that was set by the client trying tO remove it.

  - Lua脚本浅谈

    - Lua脚本初识

      - Redis调用Lua脚本通过eval命令保证代码执行的原子性，直接用return返回脚本执行后的结果值

      - eval luascript numkeys [key [key ...]] [arg [arg ...]]

      - helloworld入门

        - 1-hello lua
          > <br>
          >
          > <br>
          >
          > ![示意图](../images/b311f64f6e39715c.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 EVAL "hello lua" 127 ． 0 ． 0 ． 1 ： 6379 > " return ' hello lua'" 0

        - 2-set k1 v1 get k1
          > <br>
          >
          > ![示意图](../images/a3f9e3ad9c61734a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > set k1 v1 get k1 EVAL " redis. call( ' set' get k1 0 kl' retu rn redis. call( ' get' 0

        - 3-mset
          > <br>
          >
          > ![示意图](../images/eecb9e858cb11b11.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > " 12 " 127 ． 0 ． 0 ． 1 ： 6379 > EVAL " retu rn redis. call( get k1 get k2 0 ' mset' KEYS[ 1 ] ， ARGV[ 1 ] ， KEYS[ 2 ] ， ARGV[ 2 ] ） " 2 k1 k2 11 12

    - Lua脚本进一步

      - Redis分布式锁lua脚本官网练习
        > ![示意图](../images/e3b546bca03afe03.png)<br>图片文字（OCR）：OK KEYS[ 1 ] 〕 =ARGV[ 1 ] KEYS[ 1 ] ） =ARGV[ 1 ] 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > et ZZ RedisLock " 1111 一 2222 一 3333 " 127 ． 0 ． 0 ． 七 6379 > eval 111 一 2222 一 3333 （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > eval 111 一 2222 一 3333 （ lnteger) 0 0 127 ． 0 ． 0 ． 1 ： 6379 > "if redis. call( ' et' "if redis. call( ' get' then return redis. call( ' del' then retu rn redis. call( ' del' KEYS[ 1 ] 〕 KEYS[ 1 ] ） else return 0 end" else retu rn 0 end" 1 zz RedisLock 1 zzyyRedisLock 1
        >
        > | eval "if redis.call('get',KEYS[1])==ARGV[1] then return redis.call('del',KEYS[1]) else return 0 end" 1 zzyyRedisLock 1111-2222-3333 |
        > | --- |

      - 条件判断语法
        > ![示意图](../images/6205cfd9118dca1e.png)<br>图片文字（OCR）：f （ 布 尔 条 件 ） then 业 务 代 码 elseif( 布 尔 条 件 ） then 业 务 代 码 el 艹 if （ 布 尔 条 件 ） then else end

      - 条件判断案例
        > <br>
        >
        > ![示意图](../images/8d8cf3d8fde6d406.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > （ lnteger) 0 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 > eval eval eval eval eval "if 5 > 7 then retu rn "if 5 < 7 then retu rn "if KEYS[ 1 ] >KEYS[ 2 ] "if KEYS[ 1 ] &lt;KEYS[ 2 ] 1 else retu rn 0 end" 1 else retu rn 0 end" 0 0 then retu rn ARGV[ 1 ] else retu rn ARGV[ 2 ] then retu rn ARGV[ 1 ] else retu rn ARGV[ 2 ] end" end" 2 7 5 1 0 2 7 5 1 0 script numkeys [ key [ key ] ] [ a rg 「 a rg 一 段 脚 本 两 个 KEYS ， 空 格 后 面 就 是 参 数 ARGV 动 态 传 入 参 数 ， 下 标 从 1 丹 始 ， 大 5ARGV[1] 多 少 个 ey ， 下 标 从 1 丹 始 KEYS [ 1 ]

  - 解决

    - 修改为6.0版code
      > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **private**Lock **lock**= **new**ReentrantLock();<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        String key = **"zzyyRedisLock"**;<br>        String uuidValue = IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();<br><br>        **while**(!**stringRedisTemplate**.opsForValue().setIfAbsent(key, uuidValue,30L,TimeUnit.***SECONDS***))<br>        {<br>            *//**暂停毫秒<br>***try**{ TimeUnit.***MILLISECONDS***.sleep(20); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>        }<br><br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber+**"****\t****"**+uuidValue;<br>                System.***out***.println(retMessage);<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**finally**{<br>            *//V6.0**将判断**+**删除自己的合并为**lua**脚本保证原子性<br>*String luaScript =<br>                    **"if (redis.call('get',KEYS[1]) == ARGV[1]) then "**+<br>                        **"return redis.call('del',KEYS[1]) "**+<br>                    **"else "**+<br>                        **"return 0 "**+<br>                    **"end"**;<br>            **stringRedisTemplate**.execute(**new**DefaultRedisScript<>(luaScript, Boolean.**class**), Arrays.*asList*(key), uuidValue);<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}

      - bug说明
        > ![示意图](../images/1bcefdc489534ac4.png)<br>图片文字（OCR）：999 2922 一 19 一 1 18 ： 17 ： 3 9 · 2 5 9 ERROR 12298 口 ： 7777 [ n10 一 7777 一 exec 一 1 ] 0 ． a ． c ． c ． C ． [ ． [ ． [ / ] · [dispatcher 、 、 vlet] Ser 、 vlet.ser 、 vice() for 、 ser 、 vlet [dlspatcher 、 Ser 、 vlet] 1 n context wlth path [ ] thr 、 巴刂 exceptlon [Request pr 、 ocesslng failed; nested exceptlon 1 S 、 g.spr 、 lngfr 、 amewor 、 k.data.r 、 edis.Red1sSystemExcept10n ： Unknown 、 edis exceptlon; nested except10n 1 S java.lang .LJnsuppor 、 tedOper 、 ationExcept10n ： io.lettuce.cor 、 e.output.statusoutput does not suppor 、 t set(long)] with 、 00t C a u S e · LI n S u ortedO e 03 t i 0 n E × 〔 e tion Create break Oint io.lettuce.cor 、 e.out ut ． StatusOut ut does not s u or 、 t set 10n at io.lettuce.cor 、 e. output.CommandOutput.set(CommandOLJtput. java: 127 、 e-6.1.9.RELEASE.jar 、 :6.1.9.RELEASE] at iO. 、 、 otocol .RedisStateMachine.safeSet(RedisStatemachine. java ： 778 、 e-6.1.9.RELEASE.jar 、 ： 6
        >
        > | **stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script), Arrays.*asList*(key),value); |
        > | --- |
        > | **stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script,Long.**class**), Arrays.*asList*(key),value); //使用该构造方法，不然报错 |
        >
        > ![示意图](../images/40a7142d28fe2f4e.png)<br>图片文字（OCR）：率 Creates a 门 ew {@L i DefauL tRedisScript @2_g_c_gm script must no 亡 be {@L iteraL nu[[}. @egc_gm resuLtType c an be {@LiteraL nu[[}. public Defau1tRedisScr 、 ipt(Str 、 ing scr 、 ipt, @Nu11ab1e C1ass&lt;T> 、 esu1tType this · 、 iptText(scr 、 1Pt) this.resu1tT e resu1tT e ·

- 可重入锁+设计模式

  - 当前代码为6.0版接上一步

    - while判断并自旋重试获取锁+setnx含自然过期时间+Lua脚本官网删除锁命令

    - 问题

      - 如何兼顾锁的可重入性问题？

      - 如何兼顾锁的可重入性问题？

      - 如何兼顾锁的可重入性问题？

    - 复习写好一个锁的条件和规约
      > ![示意图](../images/fd41234e59fbae5e.png)<br>图片文字（OCR）：一 个 靠 谱 分 布 式 锁 需 要 具 备 的 条 件 和 刚 需 高 可 用 防 死 锁 不 乱 抢 重 入 性

  - 可重入锁(又名递归锁)

    - 说明
      > 可重入锁又名递归锁
      >
      > 是指在同一个线程在外层方法获取锁的时候，再进入该线程的内层方法会自动获取锁(前提，锁对象得是同一个对象)，不会因为之前已经获取过还没释放而阻塞。
      >
      > 如果是1个有 synchronized 修饰的递归调用方法，程序第2次进入被自己阻塞了岂不是天大的笑话，出现了作茧自缚。
      >
      > 所以Java中ReentrantLock和synchronized都是可重入锁，可重入锁的一个优点是可一定程度避免死锁。

    - “可重入锁”这四个字分开来解释：

      - 可：可以。

      - 重：再次。

      - 入：进入。

      - 锁：同步锁。

      - 进入什么

        - 进入同步域（即同步代码块/方法或显式锁锁定的代码）

      - 一句话

        - 一个线程中的多个流程可以获取同一把锁，持有这把同步锁可以再次进入。

        - 自己可以获取自己的内部锁

    - JUC知识复习，可重入锁出bug会如何影响程序

    - 可重入锁种类

      - 隐式锁（即synchronized关键字使用的锁）默认是可重入锁
        > 指的是可重复可递归调用的锁，在外层使用锁之后，在内层仍然可以使用，并且不发生死锁，这样的锁就叫做可重入锁。
        >
        > 简单的来说就是：在一个synchronized修饰的方法或代码块的内部调用本类的其他synchronized修饰的方法或代码块时，是永远可以得到锁的
        >
        > 与可重入锁相反，不可重入锁不可递归调用，递归调用就发生死锁。

        - 同步块
          > **package**com.atguigu.juc.senior.prepare;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-05-14 11:59<br> */<br>***public class**ReEntryLockDemo<br>{<br>    **public static void**main(String[] args)<br>    {<br>        **final**Object objectLockA = **new**Object();<br><br>        **new**Thread(() -> {<br>            **synchronized**(objectLockA)<br>            {<br>                System.***out***.println(**"-----****外层调用****"**);<br>                **synchronized**(objectLockA)<br>                {<br>                    System.***out***.println(**"-----****中层调用****"**);<br>                    **synchronized**(objectLockA)<br>                    {<br>                        System.***out***.println(**"-----****内层调用****"**);<br>                    }<br>                }<br>            }<br>        },**"a"**).start();<br>    }<br>}<br><br>

        - 同步方法
          > **package**com.atguigu.juc.senior.prepare;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-05-14 11:59<br> ***在一个**Synchronized**修饰的方法或代码块的内部调用本类的其他**Synchronized**修饰的方法或代码块时，是永远可以得到锁的<br>***/<br>***public class**ReEntryLockDemo<br>{<br>    **public synchronized void**m1()<br>    {<br>        System.***out***.println(**"-----m1"**);<br>        m2();<br>    }<br>    **public synchronized void**m2()<br>    {<br>        System.***out***.println(**"-----m2"**);<br>        m3();<br>    }<br>    **public synchronized void**m3()<br>    {<br>        System.***out***.println(**"-----m3"**);<br>    }<br><br>    **public static void**main(String[] args)<br>    {<br>        ReEntryLockDemo reEntryLockDemo = **new**ReEntryLockDemo();<br><br>        reEntryLockDemo.m1();<br>    }<br>}<br><br>

      - Synchronized的重入的实现机理
        > 每个锁对象拥有一个锁计数器和一个指向持有该锁的线程的指针。
        >
        > 当执行monitorenter时，如果目标锁对象的计数器为零，那么说明它没有被其他线程所持有，Java虚拟机会将该锁对象的持有线程设置为当前线程，并且将其计数器加1。
        >
        > <br>
        >
        > 在目标锁对象的计数器不为零的情况下，如果锁对象的持有线程是当前线程，那么 Java 虚拟机可以将其计数器加1，否则需要等待，直至持有线程释放该锁。
        >
        > 当执行monitorexit时，Java虚拟机则需将锁对象的计数器减1。计数器为零代表锁已被释放。

      - 显式锁（即Lock）也有ReentrantLock这样的可重入锁。
        > **package**com.atguigu.juc.senior.prepare;<br><br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-05-14 11:59<br> ***在一个**Synchronized**修饰的方法或代码块的内部调用本类的其他**Synchronized**修饰的方法或代码块时，是永远可以得到锁的<br>***/<br>***public class**ReEntryLockDemo<br>{<br>    **static**Lock *lock*= **new**ReentrantLock();<br><br>    **public static void**main(String[] args)<br>    {<br>        **new**Thread(() -> {<br>            *lock*.lock();<br>            **try<br>**{<br>                System.***out***.println(**"----****外层调用****lock"**);<br>                *lock*.lock();<br>                **try<br>**{<br>                    System.***out***.println(**"----****内层调用****lock"**);<br>                }**finally**{<br>                    *//**这里故意注释，实现加锁次数和释放次数不一样<br>**//**由于加锁次数和释放次数不一样，第二个线程始终无法获取到锁，导致一直在等待。<br>****lock*.unlock(); *//**正常情况，加锁几次就要解锁几次<br>*}<br>            }**finally**{<br>                *lock*.unlock();<br>            }<br>        },**"a"**).start();<br><br>        **new**Thread(() -> {<br>            *lock*.lock();<br>            **try<br>**{<br>                System.***out***.println(**"b thread----****外层调用****lock"**);<br>            }**finally**{<br>                *lock*.unlock();<br>            }<br>        },**"b"**).start();<br><br>    }<br>}<br>

  - lock/unlock配合可重入锁进行AQS源码分析讲解

    - 切记，一般而言，你lock了几次就要unlock几次

  - 思考，上述可重入锁计数问题，redis中那个数据类型可以代替

    - K，K，V
      > ![示意图](../images/22c61cbeedf6c1d0.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ． （ integer) 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > ， 0 ． 0 ． 1 ： 6379 > a s h 1 ， 6379 > hset 一 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 11 1 0 ． 0 ． 1 ： 6379 > type z z yRedisLock 0
      >
      > hset  zzyyRedisLock 29f0ee01ac77414fb8b0861271902a94:1

    - Map&lt;String,Map&lt;Object,Object>>

    - 案例命令
      > ![示意图](../images/1bff7ce7e81f3a8a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > lnte e r 127 ． 0 ． 0 ． 七 6379 > （ lnteger) 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 > lnte e r 127 ． 0 ． 0 ． 七 6379 > （ lnteger) 1 2 3 2 1 0 HEXISTS zzyyRedisLock 1111 一 2222 HSET zzyyRedisLock 1111 一 2222 1 HINCRBY zzyyRe 1sLoc 1111 一 2222 1 HINCRBY zzyyRedisLock 1111 一 2222 1 HGET zzyyRedisLock 1111 一 2222 HINCRBY zzyyRedisLock 1111 一 2222 HINCRBY zzyyRedisLock 1111 一 2222 HINCRBY zzyyRedisLock 1111 一 2222 hget zzyyRedisLock 1111 一 2222 1 1 127 ． 0 ． 0 ． 1 ： 6379 > e r 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > lnte
      >
      > | hset key field value |
      > | --- |
      > | hset redis锁名字(zzyyRedisLock)  某个请求线程的UUID+ThreadID  加锁的次数 |

    - 小总结

      - setnx，只能解决有无的问题

        - 够用但是不完美

      - hset，不但解决有无，还解决可重入问题

  - 思考+设计重点(一横一纵)

    - 目前有2条支线，<br>目的是保证同一个时候只能有一个线程持有锁进去redis做扣减库存动作

    - 2个分支

      - 1

        - 保证加锁/解锁，lock/unlock
          > ![示意图](../images/0c4c2243aa0d2ad9.png)<br>图片文字（OCR）：一 个 靠 谱 分 布 式 锁 需 要 具 备 的 条 件 和 刚 需 高 可 用 防 死 锁 不 乱 抢 重 入 性

      - 2

        - 扣减库存redis命令的原子性
          > <br>
          >
          > ![示意图](../images/1ab1281e6d62ac25.png)<br>图片文字（OCR）：/ ， 0 斧 彦 0 惹 Str 、 1ng 、 esult stringRedisTemp1ate · OPS For 、 value() · get （ " inventoryøøl " ） , stringRedisTemp1ate · opsFor 、 value() · set( "inventoryøøl' ,Str 、 lng. va[ueOf( / / 2 为 《 在 是 0 起 lnteger lnventor 、 yNumber 、 r 、 esult / / 3 扔说@在 次 凝 少 一 个 if(lnventor 、 yNumber 、 > 9 ） null ？ 9 lnteger 、 .parselnt(r 、 esult) , -lnventor 、 yNumber)), 、 etMessage J J 买 《 System ． out 、 lntln(r 、 etmessage+"\t testReEnter 、 （）； }els 、 etMessage +lnventor 、 、 ； + " 服 务 端 凵 号 ' +port ） ；

  - lua脚本

    - redis命令过程分析
      > ![示意图](../images/7fddc3e2b860b428.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 0 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 3 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 4 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 3 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 0 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > EXISTS zzyyRedisLock HSET zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 1 HGET zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 HINCRBY zzyyRedisLock 29f0ee01aC77414fb8b0861271902a94 ： 1 DEL zzyyRedisLock 0 1 1 1 1

    - 加锁lua脚本lock

      - 先判断redis分布式锁这个key是否存在

        - EXISTS key
          > ![示意图](../images/01e3e310f0fae7e3.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > EXISTS zzyyRedisLock （ lnteger) 0 0 127 ． 0 ． 0 ． 1 ： 6379 >

          - 返回零说明不存在，hset新建当前线程属于自己的锁BY UUID:ThreadID
            > ![示意图](../images/a5aa1301da6beb25.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > HSET zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 1 （ lnteger) 1
            >
            > HSET zzyyRedisLock 0c90d37cb6ec42268861b3d739f8b3a8:1      1
            >
            > 命令       key                value = UUID:ThreadID                                 次数

          - 返回壹说明已经有锁，需进一步判断是不是当前线程自己的

            - HEXISTS key uuid:ThreadID
              > ![示意图](../images/103ccf3df508c68a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > HEXISTS zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 （ lnteger) 0
              >
              > HEXISTS zzyyRedisLock 0c90d37cb6ec42268861b3d739f8b3a8:1

              - 返回零说明不是自己的

              - 返回壹说明是自己的锁，自增1次表示重入
                > ![示意图](../images/c395ac6a0f41b06f.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 3 127 ． 0 ． 0 ． 1 ： 6379 > HEXISTS HINCRBY HINCRBY 0 zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 1 zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 1
                >
                > HINCRBY key field increment
                >
                > <br>
                >
                > HINCRBY zzyyRedisLock 0c90d37cb6ec42268861b3d739f8b3a8:1 1

      - 上述设计修改为Lua脚本

        - V1
          > if redis.call('exists','key') == 0 then
          >
          > redis.call('hset','key','uuid:threadid',1)
          >
          > redis.call('expire','key',30)
          >
          > return 1
          >
          > elseif redis.call('hexists','key','uuid:threadid') == 1 then
          >
          > redis.call('hincrby','key','uuid:threadid',1)
          >
          > redis.call('expire','key',30)
          >
          > return 1
          >
          > else
          >
          > return 0
          >
          > end
          >
          > | 相同部分是否可以替换处理？？？hincrby命令可否替代hset命令 |
          > | --- |

        - V2
          > if redis.call('exists','key') == 0 or redis.call('hexists','key','uuid:threadid') == 1 then
          >
          > redis.call('hincrby','key','uuid:threadid',1)
          >
          > redis.call('expire','key',30)
          >
          > return 1
          >
          > else
          >
          > return 0
          >
          > end

        - V3
          > | key | KEYS[1] | zzyyRedisLock |
          > | --- | --- | --- |
          > | value | ARGV[1] | 2f586ae740a94736894ab9d51880ed9d:1 |
          > | 过期时间值 | ARGV[2] | 30   秒 |
          >
          > if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then
          >
          > redis.call('hincrby',KEYS[1],ARGV[1],1)
          >
          > redis.call('expire',KEYS[1],ARGV[2])
          >
          > return 1
          >
          > else
          >
          > return 0
          >
          > end

      - 测试
        > ![示意图](../images/e6a65aafa89f5917.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > S[ 1 ] ， ARGV[ 1 ] ， 1 ） （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > S[ 1 ] ， ARGV[ 1 ] ， 1 ） （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > S[ 1 ] ， ARGV[ 1 ] ， 1 ） （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > EVAL "if redis. call( ' exists' ， KEYS[ 1 ] ） 0 0 r redis. call( ' hexists' redis. call( ' expi re' ， KEYS[ 1 ] ， ARGV[ 2 ] ） retu rn 1 else retu rn 0 end" 1 HGET zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 EVAL "if redis. call( ' exists' ， KEYS[ 1 ] ） 0 0 r redis. call( ' hexists' redis. call( ' expi re' ， KEYS[ 1 ] ， ARGV[ 2 ] ） retu rn 1 else retu rn 0 end" 1 HGET zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 EVAL "if redis. call( ' exists' ， KEYS[ 1 ] ） 0 0 r redis. call( ' hexists' redis. call( ' expi re' ， KEYS[ 1 ] ， ARGV[ 2 ] ） retu rn 1 else retu rn 0 end" 1 HGET zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 1 then redis. call( ' hincrby' ， KEY KEYS[ 1 ] ， ARGV[ 1 ] ） zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 30 1 then redis. call( ' hincrby' ， KEY KEYS[ 1 ] ， ARGV[ 1 ] ） zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 30 1 then redis. call( ' hincrby' ， KEY KEYS[ 1 ] ， ARGV[ 1 ] ） zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 30
        >
        > <br>
        >
        > | EVAL "if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then redis.call('hincrby',KEYS[1],ARGV[1],1) redis.call('expire',KEYS[1],ARGV[2]) return 1 else return 0 end" 1 zzyyRedisLock 0c90d37cb6ec42268861b3d739f8b3a8:1 30 |
        > | --- |
        > | HGET zzyyRedisLock 0c90d37cb6ec42268861b3d739f8b3a8:1 |
        > |  |

    - 解锁lua脚本unlock

      - 设计思路：有锁且还是自己的锁

        - HEXISTS key uuid:ThreadID
          > ![示意图](../images/103ccf3df508c68a.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > HEXISTS zzyyRedisLock 0C90d37Cb6eC42268861b3d739f8b3a8 ： 1 （ lnteger) 0
          >
          > HEXISTS zzyyRedisLock 0c90d37cb6ec42268861b3d739f8b3a8:1

          - 返回零，说明根本没有锁，程序块返回nil

          - 不是零，说明有锁且是自己的锁，<br>直接调用HINCRBY 负一 表示每次减个一，解锁一次。<br>直到它变为零表示可以删除该锁Key，del 锁key

          - 全套流程
            > ![示意图](../images/467bc05e201d8b59.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > S[ 1 ] ， ARGV[ 1 ] ， 1 ） （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > S[ 1 ] ， ARGV[ 1 ] ， 1 ） （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > S 1 ， ARGV 1 ， 1 lnte e r 1 27 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > （ lnteger) 2 127 ． 0 ． 0 ． 1 ： 6379 > （ lnteger) 1 127 ． 0 ． 0 ． 1 ： 6379 > lnte e r 0 EVAL "if redis. call( ' exists' call( ' expi re' ， KEYS[ 1 ] ， ARGV[ 2 ] ） retu rn 1 EVAL "if redis. call( ' exists' call( ' expi re' ， KEYS[ 1 ] ， ARGV[ 2 ] ） retu rn 1 EVAL "if redis. call( ' exists' call ' ex ire' KEYS 1 redis. redis. redis. KEYS[ 1 ] ） KEYS[ 1 ] ） KEYS[ 1 ] ） ARGV 2 return 1 redis. call( ' hexists' 0 end" 1 retu rn redis. call( ' hexists 0 end" 1 retu rn redis. call( ' hexists else return 1 then redis. call( ' hincrby' KEYS[ 1 ] ， ARGV[ 1 ] 〕 KEY zzyyRedisLock 2f586ae740a94736894ab9d51880ed9d ： 1 30 1 then redis. call( ' hincrby' KEYS[ 1 ] ， ARGV[ 1 ] ） KEY zzyyRedisLock 2f586ae740a94736894ab9d51880ed9d ： 1 30 1 then redis. call( ' hincrby' KEYS[ 1 ] ， ARGV[ 1 ] ） KEY ZZ RedisLock 2f586ae740a94736894ab9d51880ed9d ： 1 30 HEXISTS zzyyRedisLock 2f586ae740a94736894ab9d51880ed9d ． HGET zzyyRedisLock 2f586ae740a94736894ab9d51880ed9d ： 1 HINCRBY HINCRBY HINCRBY zzyyRedisLock zzyyRedisLock zzyyRedisLock 2f586ae740a94736894ab9d51880ed9d ： 1 2f586ae740a94736894ab9d51880ed9d ： 1 2f586ae740a94736894ab9d51880ed9d ： 1 0 end" 1 1 1 1
            >
            > ![示意图](../images/60d609c8ffe9ada5.png)<br>图片文字（OCR）：127 ． 0 ． 住 1 ： 6379 > del zzyyRedisLock

      - 上述设计修改为Lua脚本

        - V1
          > **if redis.call('HEXISTS',lock,uuid:threadID) == 0 then**
          >
          > **return nil**
          >
          > **elseif redis.call('HINCRBY',lock,uuid:threadID,-1) == 0 then**
          >
          > **return redis.call('del',lock)**
          >
          > **else**
          >
          > **return 0**
          >
          > **end**

        - V2
          > **if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then**
          >
          > **return nil**
          >
          > **elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then**
          >
          > **return redis.call('del',KEYS[1])**
          >
          > **else**
          >
          > **return 0**
          >
          > **end**
          >
          > <br>
          >
          > | eval "if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then return nil elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then return redis.call('del',KEYS[1]) else return 0 end" 1 zzyyRedisLock 2f586ae740a94736894ab9d51880ed9d:1 |
          > | --- |

      - 测试全套流程
        > ![示意图](../images/7a1c7aa2829f0835.png)<br>图片文字（OCR）：IS. Ca IS. Ca KEYS[ lnteger 〕 2 7 ． 囗 ． 囗 ． I ： 3 7 g 〉 KEYS[ lnteger 〕 2 7 ． 囗 ． 囗 ． I ： 3 7 g 〉 KEYS[ 12 7 ． 囗 ． 囗 ． I ： 3 7 g 〉 2 7 ． 工 工 1 ： 3 7 g 〉 EVAL 工 re IS 。 〔 3 0 exlsts KEYS 1 〕 0 IS 。 〔 3 0 exlsts KEYS 1 ARGV ln C y ARGV[2] 〕 end 1 zzyyRedisLock 2f5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 edg EVAL if redis. call 〔 exists KEYS[ 0 r redis. call(' hexists KEYS[ ARGV[ ARGV[2] 〕 end 1 zzyyRedisLock 2f5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 edg EVAL if redis. call 〔 exists KEYS[ 0 r redis. call(' hexists KEYS[ ARGV[ 3 囗 3 囗 3 囗 then then call call hincrby hincrby KEYS KEYS[ KEYS[ ARGV ARGV [ 1 ], 1 〕 ARGV [ 1 ], 1 〕 call call eXPlr eXPlr eXPlr ARGV[2] 〕 end 1 zzyyRedisLock 2 5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 eval if end 〔 lnteger 〕 eval if 12 7 ． 囗 ． 囗 ． I ： 3 7 g 〉 end 〔 lnteger 〕 12 7 ． 囗 ． 囗 ． I ： 3 7 g 〉 redis. 〔 all(' HEXISTS KEYS[I] ， ARGV[ 囗 then retu rn 1 zzyyRedisLock 2f5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 edgd ： I redis. call 〔 HEXISTS KEYS[ ARGV[ then return 1 zzyyRedisLock 2f5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 edgd ： I ARGV[ then return zzyyRedisLock 2f5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 edgd ： I (lnteger 〕 1 eval 1f redis. call 〔 HEXISTS KEYS[ ARGV[ then return nil nil nil nil elseif elseif elseif elseif 〔 all 〔 《 HINCRBY 〔 all 〔 《 HINCRBY 〔 all 〔 《 HINCRBY call HINCRBY KEYS[ 1 ], ARGV[I ], KEYS[ 1 ], ARGV[I ], KEYS[ 1 ], ARGV[ KEYS[ ARGV[ then retu rn redis. call then return redis. call then return redis. call then return redis. call del del del del KE KE KE KE end 1 zzyyRedisLock 2f5 日 5ae74 囗 as4735 日 S4ab 彐 d51 日 日 囗 edgd ： I (nil 〕

  - 将上述lua脚本整合进入微服务Java程序

    - 复原程序为初始无锁版
      > **package**com.atguigu.redislock.service;<br><br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>        *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>        *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>            **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>            retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber+**"****\t****"**;<br>            System.***out***.println(retMessage);<br>        }**else**{<br>            retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br>}<br><br><br>

    - 新建RedisDistributedLock类并实现JUC里面的Lock接口

    - 满足JUC里面AQS对Lock锁的接口规范定义来进行实现落地代码

    - 结合设计模式开发属于自己的<br>Redis分布式锁工具类

      - lock方法的全盘通用讲解

      - lua脚本

        - 加锁lock
          > if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then
          >
          > redis.call('hincrby',KEYS[1],ARGV[1],1)
          >
          > redis.call('expire',KEYS[1],ARGV[2])
          >
          > return 1
          >
          > else
          >
          > return 0
          >
          > end

        - 解锁unlock
          > if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then
          >
          > return nil
          >
          > elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then
          >
          > return redis.call('del',KEYS[1])
          >
          > else
          >
          > return 0
          >
          > end

      - 工厂设计模式引入

        - 通过实现JUC里面的Lock接口，实现Redis分布式锁RedisDistributedLock
          > **package**com.atguigu.redislock.mylock;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.data.redis.support.collections.DefaultRedisList;<br>**import**org.springframework.stereotype.Component;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Condition;<br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-18 18:32<br> */<br>//@Component**引入**DistributedLockFactory**工厂模式，从工厂获得而不再从**spring**拿到<br>***public class**RedisDistributedLock **implements**Lock<br>{<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br><br>    **private**String **lockName**;*//KEYS[1]<br>***private**String **uuidValue**;*//ARGV[1]<br>***private long****expireTime**;*//ARGV[2]<br>***public**RedisDistributedLock(StringRedisTemplate stringRedisTemplate, String lockName)<br>    {<br>        **this**.**stringRedisTemplate**= stringRedisTemplate;<br>        **this**.**lockName**= lockName;<br>        **this**.**uuidValue**= IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();*//UUID:ThreadID<br>***this**.**expireTime**= 30L;<br>    }<br>    @Override<br>    **public void**lock()<br>    {<br>        tryLock();<br>    }<br>    @Override<br>    **public boolean**tryLock()<br>    {<br>        **try**{tryLock(-1L,TimeUnit.***SECONDS***);} **catch**(InterruptedException e) {e.printStackTrace();}<br>        **return false**;<br>    }<br><br>    */**<br>     ***干活的，实现加锁功能，实现这一个干活的就**OK**，全盘通用<br>*******@param******time<br>*********@param******unit<br>*********@return<br>*********@throws****InterruptedException<br>     */<br>*@Override<br>    **public boolean**tryLock(**long**time, TimeUnit unit) **throws**InterruptedException{<br>        **if**(time != -1L){<br>            **this**.**expireTime**= unit.toSeconds(time);<br>        }<br>        String script =<br>                **"if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then "**+<br>                        **"redis.call('hincrby',KEYS[1],ARGV[1],1) "**+<br>                        **"redis.call('expire',KEYS[1],ARGV[2]) "**+<br>                        **"return 1 "**+<br>                **"else "**+<br>                        **"return 0 "**+<br>                **"end"**;<br><br>        System.***out***.println(**"script: "**+script);<br>        System.***out***.println(**"lockName: "**+**lockName**);<br>        System.***out***.println(**"uuidValue: "**+**uuidValue**);<br>        System.***out***.println(**"expireTime: "**+**expireTime**);<br><br>        **while**(!**stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script,Boolean.**class**), Arrays.*asList*(**lockName**),**uuidValue**,String.*valueOf*(**expireTime**))) {<br>            TimeUnit.***MILLISECONDS***.sleep(50);<br>        }<br>        **return true**;<br>    }<br><br>    */**<br>     ***干活的，实现解锁功能<br>***/<br>*@Override<br>    **public void**unlock()<br>    {<br>        String script =<br>                **"if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then "**+<br>                **"   return nil "**+<br>                **"elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then "**+<br>                **"   return redis.call('del',KEYS[1]) "**+<br>                **"else "**+<br>                **"   return 0 "**+<br>                **"end"**;<br>        *// nil = false 1 = true 0 = false<br>*System.***out***.println(**"lockName: "**+**lockName**);<br>        System.***out***.println(**"uuidValue: "**+**uuidValue**);<br>        System.***out***.println(**"expireTime: "**+**expireTime**);<br>        Long flag = **stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script, Long.**class**), Arrays.*asList*(**lockName**),**uuidValue**,String.*valueOf*(**expireTime**));<br>        **if**(flag == **null**)<br>        {<br>            **throw new**RuntimeException(**"This lock doesn't EXIST"**);<br>        }<br><br>    }<br><br>    *//===**下面的**redis**分布式锁暂时用不到**=======================================<br>    //===**下面的**redis**分布式锁暂时用不到**=======================================<br>    //===**下面的**redis**分布式锁暂时用不到**=======================================<br>*@Override<br>    **public void**lockInterruptibly() **throws**InterruptedException<br>    {<br><br>    }<br><br>    @Override<br>    **public**Condition newCondition()<br>    {<br>        **return null**;<br>    }<br>}<br>

        - InventoryService直接使用上面的代码设计，有什么问题
          > ![示意图](../images/32e2b9c050639697.png)<br>图片文字（OCR）：Lock redisDistributedLock public Str 、 ing sale() new lockName: RedisDistr 、 ibutedLock(stringRedisTemp1ate, 汶 样 redi< 获 得 钅 蛔 疫 写 死 了 ， 亻 口 以 后 有 zookeeper ， mysq 《 做 分 沛 九 需 要 再 加 ， 引 入 工 0 模 式 ææyyRedisLock"), redisDistributedLock. lock() , Str 、 1ng 、 etmessage

        - 考虑扩展，本次是redis实现分布式锁，以后zookeeper、mysql实现那？？

        - 引入工厂模式改造7.1版code

          - DistributedLockFactory
            > **package**com.atguigu.redislock.mylock;<br><br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Component;<br><br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-18 18:53<br> */<br>*@Component<br>**public class**DistributedLockFactory<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    **private**String **lockName**;<br><br>    **public**Lock getDistributedLock(String lockType)<br>    {<br>        **if**(lockType == **null**) **return null**;<br><br>        **if**(lockType.equalsIgnoreCase(**"REDIS"**)){<br>            **lockName**= **"zzyyRedisLock"**;<br>            **return new**RedisDistributedLock(**stringRedisTemplate**,**lockName**);<br>        } **else if**(lockType.equalsIgnoreCase(**"ZOOKEEPER"**)){<br>            *//****TODO zookeeper******版本的分布式锁实现<br>*****return new**ZookeeperDistributedLock();<br>        } **else if**(lockType.equalsIgnoreCase(**"MYSQL"**)){<br>            *//****TODO mysql******版本的分布式锁实现<br>*****return null**;<br>        }<br><br>        **return null**;<br>    }<br>}

          - RedisDistributedLock
            > **package**com.atguigu.redislock.mylock;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.data.redis.support.collections.DefaultRedisList;<br>**import**org.springframework.stereotype.Component;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Condition;<br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-18 18:32<br> */<br>//@Component**引入**DistributedLockFactory**工厂模式，从工厂获得而不再从**spring**拿到<br>***public class**RedisDistributedLock **implements**Lock<br>{<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br><br>    **private**String **lockName**;*//KEYS[1]<br>***private**String **uuidValue**;*//ARGV[1]<br>***private long****expireTime**;*//ARGV[2]<br><br>***public**RedisDistributedLock(StringRedisTemplate stringRedisTemplate, String lockName){<br>        **this**.**stringRedisTemplate**= stringRedisTemplate;<br>        **this**.**lockName**= lockName;<br>        **this**.**uuidValue**= IdUtil.*simpleUUID*()+**":"**+Thread.*currentThread*().getId();*//UUID:ThreadID<br>***this**.**expireTime**= 30L;<br>    }<br>    @Override<br>    **public void**lock(){<br>        tryLock();<br>    }<br>    @Override<br>    **public boolean**tryLock(){<br>        **try**{tryLock(-1L,TimeUnit.***SECONDS***);} **catch**(InterruptedException e) {e.printStackTrace();}<br>        **return false**;<br>    }<br><br>    */**<br>     ***干活的，实现加锁功能，实现这一个干活的就**OK**，全盘通用<br>*******@param******time<br>*********@param******unit<br>*********@return<br>*********@throws****InterruptedException<br>     */<br>*@Override<br>    **public boolean**tryLock(**long**time, TimeUnit unit) **throws**InterruptedException{<br>        **if**(time != -1L){<br>            **this**.**expireTime**= unit.toSeconds(time);<br>        }<br>        String script =<br>                **"if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then "**+<br>                        **"redis.call('hincrby',KEYS[1],ARGV[1],1) "**+<br>                        **"redis.call('expire',KEYS[1],ARGV[2]) "**+<br>                        **"return 1 "**+<br>                **"else "**+<br>                        **"return 0 "**+<br>                **"end"**;<br>        System.***out***.println(**"script: "**+script);<br>        System.***out***.println(**"lockName: "**+**lockName**);<br>        System.***out***.println(**"uuidValue: "**+**uuidValue**);<br>        System.***out***.println(**"expireTime: "**+**expireTime**);<br>        **while**(!**stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script,Boolean.**class**), Arrays.*asList*(**lockName**),**uuidValue**,String.*valueOf*(**expireTime**))) {<br>            TimeUnit.***MILLISECONDS***.sleep(50);<br>        }<br>        **return true**;<br>    }<br><br>    */**<br>     ***干活的，实现解锁功能<br>***/<br>*@Override<br>    **public void**unlock()<br>    {<br>        String script =<br>                **"if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then "**+<br>                **"   return nil "**+<br>                **"elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then "**+<br>                **"   return redis.call('del',KEYS[1]) "**+<br>                **"else "**+<br>                **"   return 0 "**+<br>                **"end"**;<br>        *// nil = false 1 = true 0 = false<br>*System.***out***.println(**"lockName: "**+**lockName**);<br>        System.***out***.println(**"uuidValue: "**+**uuidValue**);<br>        System.***out***.println(**"expireTime: "**+**expireTime**);<br>        Long flag = **stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script, Long.**class**), Arrays.*asList*(**lockName**),**uuidValue**,String.*valueOf*(**expireTime**));<br>        **if**(flag == **null**)<br>        {<br>            **throw new**RuntimeException(**"This lock doesn't EXIST"**);<br>        }<br><br>    }<br><br>    *//===**下面的**redis**分布式锁暂时用不到**=======================================<br>    //===**下面的**redis**分布式锁暂时用不到**=======================================<br>    //===**下面的**redis**分布式锁暂时用不到**=======================================<br>*@Override<br>    **public void**lockInterruptibly() **throws**InterruptedException<br>    {<br><br>    }<br><br>    @Override<br>    **public**Condition newCondition()<br>    {<br>        **return null**;<br>    }<br>}<br>

          - InventoryService使用工厂模式版
            > **package**com.atguigu.redislock.service;<br><br>**import**ch.qos.logback.core.joran.conditional.ThenAction;<br>**import**cn.hutool.core.util.IdUtil;<br>**import**cn.hutool.core.util.StrUtil;<br>**import**com.atguigu.redislock.mylock.DistributedLockFactory;<br>**import**com.atguigu.redislock.mylock.RedisDistributedLock;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.omg.IOP.TAG_RMI_CUSTOM_MAX_STREAM_FORMAT;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.atomic.AtomicInteger;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-12 17:04<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br>    @Autowired<br>    **private**DistributedLockFactory **distributedLockFactory**;<br>    <br>    **public**String sale()<br>    {<br><br>        String retMessage = **""**;<br><br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0)<br>            {<br>                inventoryNumber = inventoryNumber - 1;<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber+**"****\t****服务端口****:"**+**port**;<br>                System.***out***.println(retMessage);<br>                **return**retMessage;<br>            }<br>            retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**+**"****\t****服务端口****:"**+**port**;<br>        }**catch**(Exception e){<br>            e.printStackTrace();<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>        **return**retMessage;<br>    }*<br>*}<br>

        - 单机+并发测试通过

          - http://localhost:7777/inventory/sale

  - 可重入性测试重点

    - 可重入测试？？？

      - InventoryService类新增可重入测试方法
        > **package**com.atguigu.redislock.service;<br><br>**import**com.atguigu.redislock.mylock.DistributedLockFactory;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Service;<br><br>**import**javax.annotation.Resource;<br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-30 12:28<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br>    @Autowired<br>    **private**DistributedLockFactory **distributedLockFactory**;<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber+**"****\t****"**;<br>                System.***out***.println(retMessage);<br>                testReEnter();<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**catch**(Exception e){<br>            e.printStackTrace();<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br><br>    **private void**testReEnter()<br>    {<br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            System.***out***.println(**"################****测试可重入锁****#######"**);<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>    }<br>}<br><br><br>*/**<br><br> //1**查询库存信息<br>**String result = stringRedisTemplate.opsForValue().get("inventory001");<br> //2**判断库存是否足够<br>**Integer inventoryNumber = result == null ? 0 : Integer.parseInt(result);<br> //3**扣减库存<br>**if(inventoryNumber > 0) {<br> stringRedisTemplate.opsForValue().set("inventory001",String.valueOf(--inventoryNumber));<br> retMessage = "**成功卖出一个商品，库存剩余**: "+inventoryNumber+"\t";<br> System.out.println(retMessage);<br> }else{<br> retMessage = "**商品卖完了，**o(╥**﹏**╥)o";<br> }<br> */*

      - http://localhost:7777/inventory/sale

      - 结果　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1
        > ![示意图](../images/06d17f7be1509be2.png)<br>图片文字（OCR）：SCr 、 IP 1 1 S · C a XI S S ('hincr 、 by ,KEYS[I],ARGV[I],I) ,KEYS[1],ARGV[2]) 10ckName ： Z Z RedisLock ,KEYS[I],ARGV[I]) , K EYS 1 1 S · C a XI S S , K EYS 1 、 etur 、 n 1 、 etur 、 n 1 , ARGV 1 1 n 1 S · C a 、 etur 、 n 9 end uuidVa1ue ： 111112f82C62 61a9f6ba9b1992e9fd9 ： 32 、 eTIme: 成 功 卖 出 一 个 商 品 ， 库 存 剩 余 ： “ 99 服 务 端 口 ： 7777 scr 、 1Pt ： if 、 edis.call( ,KEYS[I]) 9 0 r 、 edis.call( hexists ('hincr 、 by ,KEYS[I],ARGV[I],I) 、 edis.call('explr 、 ,KEYS[1],ARGV[2]) 1 then r 、 edis.call else 、 etur 、 n 9 end 10ckName ： Z Z RedisLock UUidVa1Ue: 25ef1 11dce2 9ef98f7955d97f 2a67 ： 32 explr 、 eT1me ： 39 10ckName ： Z Z RedisLock UUidVa1Ue: 25ef1 11dce2 9ef98f7955d97f 2a67 ： 32 explr 、 eT1me ： 39 10ckName ： zzyyRed1SLock uuidVa1ue ： 111112f82C62 61a9f6ba9b1992e9fd9 ： 32 可 重 入 有 bug UU 旧 不 一 致 ， 、 eTIme: 2922 一 19 一 19 1 ： 5 3 ： 99 · 9 5 8 ERROR 46898 [ n10 一 7777 一 exec 一 1 ] 0 ． a ． c ． c ． C ． [ ． [ ． [ / ] · [dispatcher 、 、 vlet] Ser 、 v1et2 .ser 、 vlce() for 、 ser 、 vlet [dlspatcher 、 Ser 、 vlet] 1 n context with path [ ] thr 、 巴刂 exceptlon [Request pr 、 ocesslng failed; nested except10n 1 S java.1ang.RuntimeExcept10n ： This lock doesn't EXIST] with 、 00t C a u S e

        - ThreadID一致了但是UUID不OK，o(╥﹏╥)o

    - 引入工厂模式改造7.2版code

      - DistributedLockFactory
        > **package**com.atguigu.redislock.mylock;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.stereotype.Component;<br><br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-23 22:40<br> */<br>*@Component<br>**public class**DistributedLockFactory<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    **private**String **lockName**;<br>    **private**String **uuidValue**;<br><br>    **public**DistributedLockFactory()<br>    {<br>        **this**.**uuidValue**= IdUtil.*simpleUUID*();*//UUID<br>*}<br><br>    **public**Lock getDistributedLock(String lockType)<br>    {<br>        **if**(lockType == **null**) **return null**;<br><br>        **if**(lockType.equalsIgnoreCase(**"REDIS"**)){<br>            **lockName**= **"zzyyRedisLock"**;<br>            **return new**RedisDistributedLock(**stringRedisTemplate**,**lockName**,**uuidValue**);<br>        } **else if**(lockType.equalsIgnoreCase(**"ZOOKEEPER"**)){<br>            *//****TODO zookeeper******版本的分布式锁实现<br>*****return new**ZookeeperDistributedLock();<br>        } **else if**(lockType.equalsIgnoreCase(**"MYSQL"**)){<br>            *//****TODO mysql******版本的分布式锁实现<br>*****return null**;<br>        }<br>        **return null**;<br>    }<br>}<br><br>

      - RedisDistributedLock
        > **package**com.atguigu.redislock.mylock;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**lombok.SneakyThrows;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br><br>**import**java.util.Arrays;<br>**import**java.util.Timer;<br>**import**java.util.TimerTask;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Condition;<br>**import**java.util.concurrent.locks.Lock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-23 22:36<br> */<br>***public class**RedisDistributedLock **implements**Lock<br>{<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    **private**String **lockName**;<br>    **private**String **uuidValue**;<br>    **private long****expireTime**;<br><br>    **public**RedisDistributedLock(StringRedisTemplate stringRedisTemplate, String lockName,String uuidValue)<br>    {<br>        **this**.**stringRedisTemplate**= stringRedisTemplate;<br>        **this**.**lockName**= lockName;<br>        **this**.**uuidValue**= uuidValue+**":"**+Thread.*currentThread*().getId();<br>        **this**.**expireTime**= 30L;<br>    }<br><br>    @Override<br>    **public void**lock()<br>    {<br>        **this**.tryLock();<br>    }<br>    @Override<br>    **public boolean**tryLock()<br>    {<br>        **try<br>**{<br>            **return this**.tryLock(-1L,TimeUnit.***SECONDS***);<br>        } **catch**(InterruptedException e) {<br>            e.printStackTrace();<br>        }<br>        **return false**;<br>    }<br><br>    @Override<br>    **public boolean**tryLock(**long**time, TimeUnit unit) **throws**InterruptedException<br>    {<br>        **if**(time != -1L)<br>        {<br>            **expireTime**= unit.toSeconds(time);<br>        }<br><br>        String script =<br>                **"if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then "**+<br>                    **"redis.call('hincrby',KEYS[1],ARGV[1],1) "**+<br>                    **"redis.call('expire',KEYS[1],ARGV[2]) "**+<br>                    **"return 1 "**+<br>                **"else "**+<br>                    **"return 0 "**+<br>                **"end"**;<br>        System.***out***.println(**"lockName: "**+**lockName**+**"****\t****"**+**"uuidValue: "**+**uuidValue**);<br><br>        **while**(!**stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script, Boolean.**class**), Arrays.*asList*(**lockName**), **uuidValue**, String.*valueOf*(**expireTime**)))<br>        {<br>            **try**{ TimeUnit.***MILLISECONDS***.sleep(60); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>        }<br><br>        **return true**;<br>    }<br><br>    @Override<br>    **public void**unlock()<br>    {<br>        String script =<br>                **"if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then "**+<br>                    **"return nil "**+<br>                **"elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then "**+<br>                    **"return redis.call('del',KEYS[1]) "**+<br>                **"else "**+<br>                        **"return 0 "**+<br>                **"end"**;<br>        System.***out***.println(**"lockName: "**+**lockName**+**"****\t****"**+**"uuidValue: "**+**uuidValue**);<br>        Long flag = **stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script, Long.**class**), Arrays.*asList*(**lockName**), **uuidValue**, String.*valueOf*(**expireTime**));<br>        **if**(flag == **null**)<br>        {<br>            **throw new**RuntimeException(**"****没有这个锁，****HEXISTS****查询无****"**);<br>        }<br>    }<br><br>    *//=========================================================<br>*@Override<br>    **public void**lockInterruptibly() **throws**InterruptedException<br>    {<br><br>    }<br>    @Override<br>    **public**Condition newCondition()<br>    {<br>        **return null**;<br>    }<br>}<br><br>

      - InventoryService类新增可重入测试方法
        > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**com.atguigu.redislock.mylock.DistributedLockFactory;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br>    @Autowired<br>    **private**DistributedLockFactory **distributedLockFactory**;<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>                **this**.testReEnter();<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**catch**(Exception e){<br>            e.printStackTrace();<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br><br><br>    **private void**testReEnter()<br>    {<br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            System.***out***.println(**"################****测试可重入锁****####################################"**);<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>    }<br>}

    - 单机+并发+可重入性，测试通过

- 自动续期

  - 确保redisLock过期时间大于业务执行时间的问题

    - Redis分布式锁如何续期？

  - CAP

    - Redis集群是AP

      - AP

        - redis异步复制造成的锁丢失，<br>比如：主节点没来的及把刚刚set进来这条数据给从节点，master就挂了，从机上位但从机上无该数据

    - Zookeeper集群是CP

      - CP
        > <br>
        >
        > <br>
        >
        > ![示意图](../images/22d8614d7576f2cf.png)<br>图片文字（OCR）：ZooKeeper 服 务 器 组 客 户 端 follower serverl 0 ZooKeeper 服 务 器 A 19 之 16 & 80 ． 100 丶 leader server2 ZooKeeperühRÉB 19 之 16 & 80 ． 101 Request 2 号 机 server3 follower ZooKeeper 服 务 器 （ 192 ． 16 & 80 ． 102 Request 1 号 机 Request Request 3 号 机 Request zk 是 CPJHi* 亻 田 号 枳 汪 册 给 ， se 丨 erl 庐 」 力 三 %setver2 ， setver2fi 步 纟 合 各 个 f ower ， 为 了 保 证 一 致 性 ， 只 有 整 个 过 程 都 成 功 了 ， 1 号 枳 才 收 到 汪 册 成 功 。

      - 故障
        > ![示意图](../images/12861187ae290ae4.png)<br>图片文字（OCR）：ZooKeeper 服 务 器 组 客 户 端 follower serverl 0 ZooKeeper 服 务 器 A 19 之 16 & 80 ． 100 ea r server ooKeeper&hRÉB 19 之 16 & 80 ． 101 Request 2 号 机 server3 follower ZooKeeper 服 务 器 （ 192 ． 16 & 80 ． 102 Request 1 号 机 Request Request 3 号 机 Request 当 《 eade 丨 店 或 者 网 络 故 下 ， 整 个 ZK 集 群 会 重 新 选 举 新 渚 大 ， 选 举 间 client 不 可 以 汪 册 ， 即 zk 不 可 厍 ， 所 以 牺 牲 了 可 厍 性 A 。 只 有 选 举 出 新 渚 大 后 ， 系 统 才 动 王 册 。 故 zk 为 了 保 证 数 扌 启 一 致 性 牺 牲 了 可 靠 性 。 由 于 在 大 型 分 布 式 系 统 中 故 难 以 j 辟 免 ， 《 eader 出 故 可 能 性 很 高 ， 所 以 緱 多 大 型 系 统 都 不 会 选 择 zk 的 原 因 。

    - 顺便复习<br>Eureka集群是AP

      - AP
        > ![示意图](../images/479324a2b89d1106.png)<br>图片文字（OCR）：同 步 3 同 步 2 clientl 0000 client2 EureakEAPJ*, 俣 证 咼 可 甲 而 0 性 了 一 致 性 clientl æ=serverl ， se e 扌 《 皆 讠 斥 client 成 功 clientl 咼 兴 《 《 走 了 server1SÄ*server2, 为 保 证 可 甲 ， 都 是 异 步 河 步 的 ： 000000 client3 下 的 就 是

    - 顺便复习<br>Nacos集群是AP
      > ![示意图](../images/72992322b9be69be.png)<br>图片文字（OCR）：服 务 注 册 与 发 现 框 架 CAP 模 型 控 制 台 管 理 社 区 活 跃 度 Eureka Zookeeper Consul Nacos CP CP 支 持 不 支 持 支 持 支 持 低 (2.x 版 本 闭 源 ） 中 高 高

  - 加个钟，lua脚本
    > | hset zzyyRedisLock 111122223333:11 3 |
    > | --- |
    > | EXPIRE zzyyRedisLock 30 |
    > | ttl zzyyRedisLock |
    > | 。。。。。 |
    > | eval "if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 1 then return redis.call('expire',KEYS[1],ARGV[2]) else return 0 end" 1 zzyyRedisLock 111122223333:11 30 |
    > | ttl zzyyRedisLock |
    >
    > | //==============自动续期if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 1 then  return redis.call('expire',KEYS[1],ARGV[2])else  return 0end |
    > | --- |

  - 8.0版新增自动续期功能

    - 修改为V8.0版程序

    - del掉之前的lockName    zzyyRedisLock

    - RedisDistributedLock
      > <br>
      >
      > **package**
      >
      > com.atguigu.redislock.mylock;<br><br>
      >
      > **import**
      >
      > cn.hutool.core.util.IdUtil;<br>
      >
      > **import**
      >
      > org.springframework.beans.factory.annotation.
      >
      > Autowired
      >
      > ;<br>
      >
      > **import**
      >
      > org.springframework.data.redis.core.StringRedisTemplate;<br>
      >
      > **import**
      >
      > org.springframework.data.redis.core.script.DefaultRedisScript;<br>
      >
      > **import**
      >
      > org.springframework.data.redis.support.collections.DefaultRedisList;<br>
      >
      > **import**
      >
      > org.springframework.stereotype.
      >
      > Component
      >
      > ;<br><br>
      >
      > **import**
      >
      > java.util.Arrays;<br>
      >
      > **import**
      >
      > java.util.Timer;<br>
      >
      > **import**
      >
      > java.util.TimerTask;<br>
      >
      > **import**
      >
      > java.util.concurrent.TimeUnit;<br>
      >
      > **import**
      >
      > java.util.concurrent.locks.Condition;<br>
      >
      > **import**
      >
      > java.util.concurrent.locks.Lock;<br><br>
      >
      > */**<br> *****@auther****zzyy<br> *****@create****2022-10-18 18:32<br> */<br>*
      >
      > **public class**
      >
      > RedisDistributedLock
      >
      > **implements**
      >
      > Lock<br>{<br>
      >
      > **private**
      >
      > StringRedisTemplate
      >
      > **stringRedisTemplate**
      >
      > ;<br><br>
      >
      > **private**
      >
      > String
      >
      > **lockName**
      >
      > ;
      >
      > *//KEYS[1]<br>*
      >
      > **private**
      >
      > String
      >
      > **uuidValue**
      >
      > ;
      >
      > *//ARGV[1]<br>*
      >
      > **private long**
      >
      > **expireTime**
      >
      > ;
      >
      > *//ARGV[2]<br><br>*
      >
      > **public**
      >
      > RedisDistributedLock(StringRedisTemplate stringRedisTemplate,String lockName,String uuidValue)<br>    {<br>
      >
      > **this**
      >
      > .
      >
      > **stringRedisTemplate**
      >
      > = stringRedisTemplate;<br>
      >
      > **this**
      >
      > .
      >
      > **lockName**
      >
      > = lockName;<br>
      >
      > **this**
      >
      > .
      >
      > **uuidValue**
      >
      > = uuidValue+
      >
      > **":"**
      >
      > +Thread.*currentThread*().getId();<br>
      >
      > **this**
      >
      > .
      >
      > **expireTime**
      >
      > =
      >
      > 30L
      >
      > ;<br>    }<br>
      >
      > @Override<br>
      >
      > **public void**
      >
      > lock()<br>    {<br>        tryLock();<br>    }<br><br>
      >
      > @Override<br>
      >
      > **public boolean**
      >
      > tryLock()<br>    {<br>
      >
      > **try**
      >
      > {tryLock(-
      >
      > 1L
      >
      > ,TimeUnit.
      >
      > ***SECONDS***
      >
      > );}
      >
      > **catch**
      >
      > (InterruptedException e) {e.printStackTrace();}<br>
      >
      > **return false**
      >
      > ;<br>    }<br><br>
      >
      > */**<br>     **
      >
      > *干活的，实现加锁功能，实现这一个干活的就*
      >
      > *OK*
      >
      > *，全盘通用<br>*
      >
      > ******@param***
      >
      > ***time<br>***
      >
      > ******@param***
      >
      > ***unit<br>***
      >
      > ******@return<br>*********@throws****InterruptedException<br>     */<br>*
      >
      > @Override<br>
      >
      > **public boolean**
      >
      > tryLock(
      >
      > **long**
      >
      > time, TimeUnit unit)
      >
      > **throws**
      >
      > InterruptedException<br>    {<br>
      >
      > **if**
      >
      > (time != -
      >
      > 1L
      >
      > )<br>        {<br>
      >
      > **this**
      >
      > .
      >
      > **expireTime**
      >
      > = unit.toSeconds(time);<br>        }<br><br>        String script =<br>
      >
      > **"if redis.call('exists',KEYS[1]) == 0 or redis.call('hexists',KEYS[1],ARGV[1]) == 1 then "**
      >
      > +<br>
      >
      > **"redis.call('hincrby',KEYS[1],ARGV[1],1) "**
      >
      > +<br>
      >
      > **"redis.call('expire',KEYS[1],ARGV[2]) "**
      >
      > +<br>
      >
      > **"return 1 "**
      >
      > +<br>
      >
      > **"else "**
      >
      > +<br>
      >
      > **"return 0 "**
      >
      > +<br>
      >
      > **"end"**
      >
      > ;<br><br>        System.
      >
      > ***out***
      >
      > .println(
      >
      > **"script: "**
      >
      > +script);<br>        System.
      >
      > ***out***
      >
      > .println(
      >
      > **"lockName: "**
      >
      > +
      >
      > **lockName**
      >
      > );<br>        System.
      >
      > ***out***
      >
      > .println(
      >
      > **"uuidValue: "**
      >
      > +
      >
      > **uuidValue**
      >
      > );<br>        System.
      >
      > ***out***
      >
      > .println(
      >
      > **"expireTime: "**
      >
      > +
      >
      > **expireTime**
      >
      > );<br><br>
      >
      > **while**
      >
      > (!
      >
      > **stringRedisTemplate**
      >
      > .execute(
      >
      > **new**
      >
      > DefaultRedisScript<>(script,Boolean.
      >
      > **class**
      >
      > ), Arrays.*asList*(
      >
      > **lockName**
      >
      > ),
      >
      > **uuidValue**
      >
      > ,String.*valueOf*(
      >
      > **expireTime**
      >
      > ))) {<br>            TimeUnit.
      >
      > ***MILLISECONDS***
      >
      > .sleep(
      >
      > 50
      >
      > );<br>        }<br>
      >
      > **this**.renewExpire();<br>
      >
      > **return true**
      >
      > ;<br>    }<br><br>
      >
      > */**<br>     **
      >
      > *干活的，实现解锁功能<br>*
      >
      > **/<br>*
      >
      > @Override<br>
      >
      > **public void**
      >
      > unlock()<br>    {<br>        String script =<br>
      >
      > **"if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 0 then "**
      >
      > +<br>
      >
      > **"   return nil "**
      >
      > +<br>
      >
      > **"elseif redis.call('HINCRBY',KEYS[1],ARGV[1],-1) == 0 then "**
      >
      > +<br>
      >
      > **"   return redis.call('del',KEYS[1]) "**
      >
      > +<br>
      >
      > **"else "**
      >
      > +<br>
      >
      > **"   return 0 "**
      >
      > +<br>
      >
      > **"end"**
      >
      > ;<br>
      >
      > *// nil = false 1 = true 0 = false<br>*
      >
      > System.
      >
      > ***out***
      >
      > .println(
      >
      > **"lockName: "**
      >
      > +
      >
      > **lockName**
      >
      > );<br>        System.
      >
      > ***out***
      >
      > .println(
      >
      > **"uuidValue: "**
      >
      > +
      >
      > **uuidValue**
      >
      > );<br>        System.
      >
      > ***out***
      >
      > .println(
      >
      > **"expireTime: "**
      >
      > +
      >
      > **expireTime**
      >
      > );<br>        Long flag =
      >
      > **stringRedisTemplate**
      >
      > .execute(
      >
      > **new**
      >
      > DefaultRedisScript<>(script, Long.
      >
      > **class**
      >
      > ), Arrays.*asList*(
      >
      > **lockName**
      >
      > ),
      >
      > **uuidValue**
      >
      > ,String.*valueOf*(
      >
      > **expireTime**
      >
      > ));<br>
      >
      > **if**
      >
      > (flag ==
      >
      > **null**
      >
      > )<br>        {<br>
      >
      > **throw new**
      >
      > RuntimeException(
      >
      > **"This lock doesn't EXIST"**
      >
      > );<br>        }<br>    }<br><br>
      >
      > **private void**renewExpire()<br>    {<br>        String script =<br>                **"if redis.call('HEXISTS',KEYS[1],ARGV[1]) == 1 then "**+<br>                        **"return redis.call('expire',KEYS[1],ARGV[2]) "**+<br>                        **"else "**+<br>                        **"return 0 "**+<br>                        **"end"**;<br><br>        **new**Timer().schedule(**new**TimerTask()<br>        {<br>            @Override<br>            **public void**run()<br>            {<br>                **if**(**stringRedisTemplate**.execute(**new**DefaultRedisScript<>(script, Boolean.**class**), Arrays.*asList*(**lockName**),**uuidValue**,String.*valueOf*(**expireTime**))) {<br>                    renewExpire();<br>                }<br>            }<br>        },(**this**.**expireTime*** 1000)/3);<br>    }
      >
      > <br><br>
      >
      > *//===*
      >
      > *下面的*
      >
      > *redis*
      >
      > *分布式锁暂时用不到*
      >
      > *=======================================<br>    //===*
      >
      > *下面的*
      >
      > *redis*
      >
      > *分布式锁暂时用不到*
      >
      > *=======================================<br>    //===*
      >
      > *下面的*
      >
      > *redis*
      >
      > *分布式锁暂时用不到*
      >
      > *=======================================<br>*
      >
      > @Override<br>
      >
      > **public void**
      >
      > lockInterruptibly()
      >
      > **throws**
      >
      > InterruptedException<br>    {<br><br>    }<br><br>
      >
      > @Override<br>
      >
      > **public**
      >
      > Condition newCondition()<br>    {<br>
      >
      > **return null**
      >
      > ;<br>    }<br>}<br><br><br><br>

    - InventoryService
      > **package**com.atguigu.redislock.service;<br><br>**import**cn.hutool.core.util.IdUtil;<br>**import**com.atguigu.redislock.mylock.DistributedLockFactory;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.beans.factory.annotation.Value;<br>**import**org.springframework.data.redis.core.StringRedisTemplate;<br>**import**org.springframework.data.redis.core.script.DefaultRedisScript;<br>**import**org.springframework.stereotype.Service;<br><br>**import**java.util.Arrays;<br>**import**java.util.concurrent.TimeUnit;<br>**import**java.util.concurrent.locks.Lock;<br>**import**java.util.concurrent.locks.ReentrantLock;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-10-22 15:14<br> */<br>*@Service<br>@Slf4j<br>**public class**InventoryService<br>{<br>    @Autowired<br>    **private**StringRedisTemplate **stringRedisTemplate**;<br>    @Value(**"${server.port}"**)<br>    **private**String **port**;<br>    @Autowired<br>    **private**DistributedLockFactory **distributedLockFactory**;<br><br>    **public**String sale()<br>    {<br>        String retMessage = **""**;<br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            *//1**查询库存信息<br>*String result = **stringRedisTemplate**.opsForValue().get(**"inventory001"**);<br>            *//2**判断库存是否足够<br>*Integer inventoryNumber = result == **null**? 0 : Integer.*parseInt*(result);<br>            *//3**扣减库存<br>***if**(inventoryNumber > 0) {<br>                **stringRedisTemplate**.opsForValue().set(**"inventory001"**,String.*valueOf*(--inventoryNumber));<br>                retMessage = **"****成功卖出一个商品，库存剩余****: "**+inventoryNumber;<br>                System.***out***.println(retMessage);<br>                *//**暂停几秒钟线程,为了测试自动续期<br>***try**{ TimeUnit.***SECONDS***.sleep(120); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>            }**else**{<br>                retMessage = **"****商品卖完了，****o(╥****﹏****╥)o"**;<br>            }<br>        }**catch**(Exception e){<br>            e.printStackTrace();<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>        **return**retMessage+**"****\t****"**+**"****服务端口号：****"**+**port**;<br>    }<br><br><br>    **private void**testReEnter()<br>    {<br>        Lock redisLock = **distributedLockFactory**.getDistributedLock(**"redis"**);<br>        redisLock.lock();<br>        **try<br>**{<br>            System.***out***.println(**"################****测试可重入锁****####################################"**);<br>        }**finally**{<br>            redisLock.unlock();<br>        }<br>    }<br>}

      - 记得去掉可重入测试testReEnter()

      - InventoryService业务逻辑里面故意sleep一段时间测试自动续期

#### 总结

- synchronized<br>单机版OK，上分布式死翘翘

  - nginx分布式微服务<br>单机锁不行/(ㄒoㄒ)/~~

    - 取消单机锁，<br>上redis分布式锁setnx

      - 只加了锁，没有释放锁，<br>出异常的话，可能无法释放锁，<br>必须要在代码层面finally释放锁

      - 宕机了，部署了微服务代码层面根本没有走到finally这块，<br>没办法保证解锁，这个key没有被删除，<br>需要有lockKey的过期时间设定

      - 为redis的分布式锁key，增加过期时间<br>此外，还必须要setnx+过期时间必须同一行

        - 必须规定只能自己删除自己的锁，<br>你不能把别人的锁删除了,<br>防止张冠李戴，1删2,2删3

          - unlock变为Lua脚本保证

            - 锁重入，hset替代setnx+lock变为Lua脚本保证

              - 自动续期

