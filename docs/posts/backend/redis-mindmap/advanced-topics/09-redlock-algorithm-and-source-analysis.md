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
> ![示意图](./images/ch09-001.png)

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
> ![示意图](./images/ch09-002.png)

- 将Key键删除。但也不能乱删，不能说客户端1的请求将客户端2的锁给删除掉，只能自己删除自己的锁

### 上面自研的redis锁对于一般中小公司，<br>不是特别高并发场景足够用了，单机redis小业务也撑得住

## Redis分布式锁-Redlock红锁算法<br>Distributed locks with Redis

### 官网说明

#### https://redis.io/docs/manual/patterns/distributed-locks/

#### 主页说明
> ![示意图](./images/ch09-003.png)
>
> ![示意图](./images/ch09-004.png)

### 为什么学习这个？怎么产生的？

#### 之前我们手写的分布式锁有什么缺点？

- 官网证据
  > ![示意图](./images/ch09-005.png)

- 翻译
  > ![示意图](./images/ch09-006.png)

#### 说人话
> ![示意图](./images/ch09-007.png)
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
> ![示意图](./images/ch09-008.png)![示意图](./images/ch09-009.png)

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
> ![示意图](./images/ch09-010.png)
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
> ![示意图](./images/ch09-011.png)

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
    > ![示意图](./images/ch09-012.png)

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
> ![示意图](./images/ch09-013.png)
>
> <br>
>
> ![示意图](./images/ch09-014.png)

#### 上述源码分析1
> ![示意图](./images/ch09-015.png)
>
> ![示意图](./images/ch09-016.png)

- 通过redisson新建出来的锁key，默认是30秒

#### 上述源码分析2
> RedissonLock.java
>
> lock()---tryAcquire()---tryAcquireAsync()---
>
> ![示意图](./images/ch09-017.png)

#### 上述源码分析3
> <br>
>
> ![示意图](./images/ch09-018.png)

- 流程解释

  - 通过exists判断，如果锁不存在，则设置值和过期时间，加锁成功

  - 通过hexists判断，如果锁已存在，并且锁的是当前线程，则证明是重入锁，加锁成功

  - 如果锁已存在，但锁的不是当前线程，则证明有其他线程持有锁。<br>返回当前锁的过期时间(代表了锁key的剩余生存时间)，加锁失败

#### 上述源码分析4
> ![示意图](./images/ch09-019.png)
>
> | 这里面初始化了一个定时器，dely 的时间是 internalLockLeaseTime/3。在 Redisson 中，internalLockLeaseTime 是 30s，也就是每隔 10s 续期一次，每次 30s。 |
> | --- |
>
> ![示意图](./images/ch09-020.png)

- watch dog自动延期机制
  > 客户端A加锁成功，就会启动一个watch dog看门狗，他是一个后台线程，会每隔10秒检查一下，如果客户端A还持有锁key，那么就会不断的延长锁key的生存时间，默认每次续命又从30秒新开始
  >
  > ![示意图](./images/ch09-021.png)

- 自动续期lua脚本分析
  > ![示意图](./images/ch09-022.png)

#### 解锁
> ![示意图](./images/ch09-023.png)

## 多机案例

### 理论参考来源

#### redis之父提出了Redlock算法解决这个问题

#### 官网
> ![示意图](./images/ch09-008.png)

#### 具体
> ![示意图](./images/ch09-024.png)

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

#### 2022年第8章第4小节　![图标](./images/ch03-003.png) 标记：自定义图标、自定义图标图片1
> ![示意图](./images/ch09-025.png)

#### 2023年第8章第4小节　![图标](./images/ch03-003.png) 标记：自定义图标、自定义图标图片1

- （无标题主题）　![主题图片](./images/ch09-026.png)

#### 2023年第8章第3小节

- MultiLock多重锁
  > ![示意图](./images/ch09-027.png)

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
> ![示意图](./images/ch09-028.png)

#### 进入上一步刚启动的redis容器实例
> ![示意图](./images/ch09-029.png)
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
  > ![示意图](./images/ch09-030.png)

## Redis的缓存过期淘汰策略

### 粉丝反馈的面试题

####  生产上你们的redis内存设置多少?

#### 如何配置、修改redis的内存大小

#### 如果内存满了你怎么办

#### redis清理内存的方式？定期删除和惰性删除了解过吗

#### redis缓存淘汰策略有哪些？分别是什么？你用那个？

#### redis的LRU了解过吗？请手写LRU

- 算法手写code见阳哥大厂第3季视频
  > ![示意图](./images/ch09-031.png)

#### lru和lfu算法的区别是什么

- （无标题主题）　![主题图片](./images/ch09-032.png)

#### 。。。。。。

### Redis内存满了怎么办

#### redis默认内存多少？在哪里查看?如何设置修改?

- 查看Redis最大占用内存
  > ![示意图](./images/ch09-033.png)
  >
  > | 打开redis配置文件，设置maxmemory参数，maxmemory是bytes字节类型，注意转换。 |
  > | --- |

- redis默认内存多少可以用？

  - （无标题主题）　![主题图片](./images/ch09-034.png)

  - 注意，在 64bit 系统下，maxmemory 设置为 0 表示不限制 Redis 内存使用

- 一般生产上你如何配置？

  - 一般推荐Redis设置内存为最大物理内存的四分之三

- 如何修改redis内存设置

  - 通过修改文件配置
    > <br>
    >
    > ![示意图](./images/ch09-035.png)

  - 通过命令修改
    > ![示意图](./images/ch09-036.png)

- 什么命令查看redis内存使用情况?

  - info memory

  - config get maxmemory

#### 真要打满了会怎么样？<br>如果Redis内存使用超出了设置的最大值会怎样？

- 改改配置，故意把最大值设为1个byte试试
  > ![示意图](./images/ch09-037.png)
  >
  > ![示意图](./images/ch09-038.png)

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
> ![示意图](./images/ch09-039.png)

#### lru和lfu算法的区别是什么
> ![示意图](./images/ch09-040.png)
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
> ![示意图](./images/ch09-041.png)

#### 如何配置、修改

- 直接用config命令

- 直接redis.conf配置文件

### redis缓存淘汰策略配置性能建议

#### 避免存储bigkey

#### 开启憜性淘汰，lazyfree-lazy-eviction=yes

