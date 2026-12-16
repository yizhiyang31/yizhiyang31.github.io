# 缓存双写一致性之更新策略探讨

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / 缓存双写一致性之更新策略探讨

> [返回总目录](../README.md) · [返回分支](README.md)


## 反馈回来的面试题

### 一图
> ![示意图](../images/10f2f5a24d9546e8.png)<br>图片文字（OCR）：0 。 VO 1 OK, 直 接 从 redis 获 得 并 返 回 2 redis%, mysql 有 redis 回 写 机 制 用 查 询 方 法 三 部 曲 2 next, redis 无 ， 从 mysq 《 获 得 并 返 回 3 完 成 2 步 同 时 ， 讲 msyql 数 据 回 Sredis ， 两 边 数 据 一 致
>
> 问题，上面业务逻辑你用java代码如何写？

### 你只要用缓存，就可能会涉及到redis缓存与数据库双存储双写，<br>你只要是双写，就一定会有数据一致性的问题，<br>那么你如何解决一致性问题？

### 双写一致性，你先动缓存redis还是数据库mysql哪一个？why？

### 延时双删你做过吗？会有哪些问题？

### 有这么一种情况，微服务查询redis无mysql有，为保证数据双写一致性回写redis你需要注意什么？<br>双检加锁策略你了解过吗？如何尽量避免缓存击穿？

### redis和mysql双写100%会出纰漏，做不到强一致性，你如何保证最终一致性？

### 。。。。。。

## 缓存双写一致性，谈谈你的理解

### 如果redis中有数据

#### 需要和数据库中的值相同

### 如果redis中无数据

#### 数据库中的值要是最新值，且准备回写redis

### 缓存按照操作来分，细分2种

#### 只读缓存

#### 读写缓存

- 同步直写策略

  - 写数据库后也同步写redis缓存，缓存和数据库中的数据⼀致；

  - 对于读写缓存来说，要想保证缓存和数据库中的数据⼀致，就要采⽤同步直写策略

- 异步缓写策略

  - 正常业务运行中，mysql数据变动了，但是可以在业务上容许出现一定时间后才作用于redis，比如仓库、物流系统

  - 异常情况出现了，不得不将失败的动作重新修补，有可能需要借助kafka或者RabbitMQ等消息中间件，实现重试重写

### 一图代码你如何写

#### 问题》》》？
> ![示意图](../images/10f2f5a24d9546e8.png)<br>图片文字（OCR）：0 。 VO 1 OK, 直 接 从 redis 获 得 并 返 回 2 redis%, mysql 有 redis 回 写 机 制 用 查 询 方 法 三 部 曲 2 next, redis 无 ， 从 mysq 《 获 得 并 返 回 3 完 成 2 步 同 时 ， 讲 msyql 数 据 回 Sredis ， 两 边 数 据 一 致
>
> 问题，上面业务逻辑你用java代码如何写？

#### 采用双检加锁策略
> 多个线程同时去查询数据库的这条数据，那么我们可以在第一个查询数据的请求上使用一个 互斥锁来锁住它。
>
> 其他的线程走到这一步拿不到锁就等着，等第一个线程查询到了数据，然后做缓存。
>
> 后面的线程进来发现已经有缓存了，就直接走缓存。
>
> ![示意图](../images/49e5762505020902.png)<br>图片文字（OCR）：pubtic St ring 9 （ St ring key) { String va tue = redis.get(key); / / 資 询 缓 存 if (vatue ！ = nult) { / / 缓 存 存 在 直 接 返 回 u rn } etse { / / 存 不 存 在 则 对 方 法 加 锁 / / 假 设 请 求 量 很 大 ， 缓 存 过 期 synchronized (TestFuture.ctass) { value = redis.get(key);// 再 Ä—i8redis if (value ！ 。 null) { / / 0 到 数 据 直 接 返 回 ret u rn value; } else { / / 二 次 0 询 缓 存 也 不 存 在 ， 直 接 va = dao.get(key); / / 数 据 缓 存 redis. setnx(key. t ime ） ； / / 返 回 ret u rn

#### Code
> **package**com.atguigu.redis.service;<br><br>**import**com.atguigu.redis.entities.User;<br>**import**com.atguigu.redis.mapper.UserMapper;<br>**import**io.swagger.models.auth.In;<br>**import**lombok.extern.slf4j.Slf4j;<br>**import**org.slf4j.Logger;<br>**import**org.slf4j.LoggerFactory;<br>**import**org.springframework.beans.factory.annotation.Autowired;<br>**import**org.springframework.data.redis.core.RedisTemplate;<br>**import**org.springframework.data.redis.core.ValueOperations;<br>**import**org.springframework.stereotype.Service;<br>**import**org.springframework.web.bind.annotation.PathVariable;<br><br>**import**javax.annotation.Resource;<br>**import**java.util.concurrent.TimeUnit;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2021-05-01 14:58<br> */<br>*@Service<br>@Slf4j<br>**public class**UserService {<br>    **public static final**String ***CACHE_KEY_USER***= **"user:"**;<br>    @Resource<br>    **private**UserMapper **userMapper**;<br>    @Resource<br>    **private**RedisTemplate **redisTemplate**;<br><br>    */**<br>     ***业务逻辑没有写错，对于小厂中厂**(QPS**《**=1000)**可以使用，但是大厂不行<br>*******@param******id<br>*********@return<br>*****/<br>***public**User findUserById(Integer id)<br>    {<br>        User user = **null**;<br>        String key = ***CACHE_KEY_USER***+id;<br><br>        *//1**先从**redis**里面查询，如果有直接返回结果，如果没有再去查询**mysql<br>*user = (User) **redisTemplate**.opsForValue().get(key);<br><br>        **if**(user == **null**)<br>        {<br>            *//2 redis**里面无，继续查询**mysql<br>*user = **userMapper**.selectByPrimaryKey(id);<br>            **if**(user == **null**)<br>            {<br>                *//3.1 redis+mysql**都无数据<br>**//**你具体细化，防止多次穿透，我们业务规定，记录下导致穿透的这个**key**回写**redis<br>***return**user;<br>            }**else**{<br>                *//3.2 mysql**有，需要将数据写回**redis**，保证下一次的缓存命中率<br>***redisTemplate**.opsForValue().set(key,user);<br>            }<br>        }<br>        **return**user;<br>    }<br><br><br>    */**<br>     ***加强补充，避免突然**key**失效了，打爆**mysql**，做一下预防，尽量不出现击穿的情况。<br>*******@param******id<br>*********@return<br>*****/<br>***public**User findUserById2(Integer id)<br>    {<br>        User user = **null**;<br>        String key = ***CACHE_KEY_USER***+id;<br><br>        *//1**先从**redis**里面查询，如果有直接返回结果，如果没有再去查询**mysql**，<br>**//**第**1**次查询**redis**，加锁前<br>*user = (User) **redisTemplate**.opsForValue().get(key);<br>        **if**(user == **null**) {<br>            *//2**大厂用，对于高**QPS**的优化，进来就先加锁，保证一个请求操作，让外面的**redis**等待一下，避免击穿**mysql<br>***synchronized**(UserService.**class**){<br>                *//**第**2**次查询**redis**，加锁后<br>*user = (User) **redisTemplate**.opsForValue().get(key);<br>                *//3**二次查**redis**还是**null**，可以去查**mysql**了**(mysql**默认有数据**)<br>***if**(user == **null**) {<br>                    *//4**查询**mysql**拿数据**(mysql**默认有数据**)<br>*user = **userMapper**.selectByPrimaryKey(id);<br>                    **if**(user == **null**) {<br>                        **return null**;<br>                    }**else**{<br>                        *//5 mysql**里面有数据的，需要回写**redis**，完成数据一致性的同步工作<br>***redisTemplate**.opsForValue().setIfAbsent(key,user,7L,TimeUnit.***DAYS***);<br>                    }<br>                }<br>            }<br>        }<br>        **return**user;<br>    }<br><br>}<br><br>

## 数据库和缓存一致性的几种更新策略

### 目的

#### 总之，我们要达到最终一致性！
> 给缓存设置过期时间，定期清理缓存并回写，是保证最终一致性的解决方案。
>
> 我们可以对存入缓存的数据设置过期时间，所有的**写操作以数据库为准**，对缓存操作只是尽最大努力即可。也就是说如果数据库写成功，缓存更新失败，那么只要到达过期时间，则后面的读请求自然会从数据库中读取新值然后回填缓存，达到一致性，切记，要以mysql的数据库写入库为准。
>
> 上述方案和后续落地案例是调研后的主流+成熟的做法，但是考虑到各个公司业务系统的差距，
>
> 不是100%绝对正确，不保证绝对适配全部情况，请同学们自行酌情选择打法，合适自己的最好。

### 可以停机的情况，^_^

#### 挂牌报错，凌晨升级，温馨提示，服务降级

#### 单线程，这样重量级的数据操作最好不要多线程

### 我们讨论4种更新策略

#### 先更新数据库，再更新缓存　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1

- 异常问题1
  > 1 先更新mysql的某商品的库存，当前商品的库存是100，更新为99个。
  >
  > 2 先更新mysql修改为99成功，然后更新redis。
  >
  > 3 此时假设异常出现，更新redis失败了，这导致mysql里面的库存是99而redis里面的还是100 。
  >
  > 4  上述发生，会让数据库里面和缓存redis里面数据不一致，读到redis脏数据

- 异常问题2
  > 【先更新数据库，再更新缓存】，A、B两个线程发起调用
  >
  > **【正常逻辑】**
  >
  > 1 A update mysql 100
  >
  > 2 A update redis 100
  >
  > 3 B update mysql 80
  >
  > 4 B update redis 80
  >
  > =============================
  >
  > **【异常逻辑】多线程环境下，A、B两个线程有快有慢，有前有后有并行**
  >
  > 1 A update mysql 100
  >
  > 3 B update mysql 80
  >
  > 4 B update redis 80
  >
  > 2 A update redis 100
  >
  > =============================
  >
  > 最终结果，mysql和redis数据不一致，o(╥﹏╥)o，
  >
  > mysql80,redis100

#### 先更新缓存，再更新数据库　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1

- 不太推荐　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1

  - 业务上一般把mysql作为底单数据库，保证最后解释

- 异常问题2
  > 【先更新缓存，再更新数据库】，A、B两个线程发起调用
  >
  > **【正常逻辑】**
  >
  > 1 A update redis 100
  >
  > 2 A update mysql 100
  >
  > 3 B update redis 80
  >
  > 4 B update mysql 80
  >
  > ====================================
  >
  > **【异常逻辑】多线程环境下，A、B两个线程有快有慢有并行**
  >
  > A update redis  100
  >
  > B update redis  80
  >
  > B update mysql 80
  >
  > A update mysql 100
  >
  > ----mysql100,redis80

#### 先删除缓存，再更新数据库　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1

- 异常问题

  - 步骤分析1，先删除缓存，再更新数据库
    > 阳哥自己这里写20秒，是自己故意乱写的，表示更新数据库可能失败，实际中不可能...O(∩_∩)O哈哈~
    >
    > 1  A线程先成功删除了redis里面的数据，然后去更新mysql，此时mysql正在更新中，还没有结束。（比如网络延时）
    >
    > B突然出现要来读取缓存数据。
    >
    > | ![示意图](../images/d900feadbb67c9e6.png)<br>图片文字（OCR）：public void deleteor 、 der 、 Data()r 、 der 、 or 、 d 、 ） try(Jed1s jed1S RedisUt11s.getJedis()) / / 过 的 先 成 r 讠 彦 jedls.del( key: or 、 der 、 .getld()+ " ), / / 2 经 0 知 塑 s 、 、 Dao / / 00 秒 以 真 霆 咝 务 逻 0 寺 0 走 釤 与 7 ． 只 芯 汐 了 荃 try { T1meUnit.SECONDS.s1eep( tlmeout: 29 ） ； } catch (lnterr 、 uptedExcept10n e) { e.pr 、 1ntStackTr 、 ace() }catch (Except10n e){ e.pr 、 1ntStackTr 、 ace(), |
    > | --- |

  - 步骤分析2，先删除缓存，再更新数据库
    > 2 此时redis里面的数据是空的，B线程来读取，先去读redis里数据(已经被A线程delete掉了)，此处出来2个问题：
    >
    > 2.1     B从mysql获得了旧值
    >
    > B线程发现redis里没有(缓存缺失)马上去mysql里面读取，从数据库里面读取来的是旧值。
    >
    > 2.2     B会把获得的旧值写回redis
    >
    > 获得旧值数据后返回前台并回写进redis(刚被A线程删除的旧数据有极大可能又被写回了)。
    >
    > | ![示意图](../images/c58405a25f9150b3.png)<br>图片文字（OCR）：public Or 、 d 、 selector 、 der 、 Data()r 、 der 、 or 、 d 、 ） try(Jed1s jed1S RedisUt11s.getJedis()) / r 讠 s ， 小 ysq[i Str 、 1ng 、 esult jedls.get()r 、 der 、 .getld() + " ), if 0 、 esult ！ = null) { return （ Or 、 d 、 ） JSON.parse(r 、 esult), }els .getOr 、 、 ById()r 、 、 .getld()), / / 2 经 0 勾 会寿凶mysq[å乞0的彬过为为@苤旌 s jedls.set()r 、 der 、 .getld()+ ",or 、 der 、 .toStr 、 lng()), }catch (Except10n e){ e.pr 、 1ntStackTr 、 ace(), return nu11 ； |
    > | --- |

  - 步骤分析3，先删除缓存，再更新数据库
    > 3
    >
    > A线程更新完mysql，发现redis里面的缓存是脏数据，A线程直接懵逼了，o(╥﹏╥)o
    >
    > 两个并发操作，一个是更新操作，另一个是查询操作，
    >
    > A删除缓存后，B查询操作没有命中缓存，B先把老数据读出来后放到缓存中，然后A更新操作更新了数据库。
    >
    > 于是，在缓存中的数据还是老的数据，导致缓存中的数据是脏的，而且还一直这样脏下去了。

  - 上面3步骤串讲梳理
    > 4 总结流程：
    >
    > （1）请求A进行写操作，删除redis缓存后，工作正在进行中，更新mysql......A还么有彻底更新完mysql，还没commit
    >
    > （2）请求B开工查询，查询redis发现缓存不存在(被A从redis中删除了)
    >
    > （3）请求B继续，去数据库查询得到了mysql中的旧值(A还没有更新完)
    >
    > （4）请求B将旧值写回redis缓存
    >
    > （5）请求A将新值写入mysql数据库
    >
    > 上述情况就会导致不一致的情形出现。
    >
    > | 时间 | 线程A | 线程B | 出现的问题 |
    > | --- | --- | --- | --- |
    > | t1 | 请求A进行写操作，删除缓存成功后，工作正在mysql进行中...... |  |  |
    > | t2 |  | 1 缓存中读取不到，立刻读mysql，由于A还没有对mysql更新完，读到的是旧值 2 还把从mysql读取的旧值，写回了redis | 1 A还没有更新完mysql，导致B读到了旧值 2 线程B遵守回写机制，把旧值写回redis，导致其它请求读取的还是旧值，A白干了。 |
    > | t3 | A更新完mysql数据库的值，over |  | redis是被B写回的旧值，mysql是被A更新的新值。出现了，数据不一致问题。 |
    >
    > 总结一下：
    >
    > | 先删除缓存，再更新数据库 | 如果数据库更新失败或超时或返回不及时，导致B线程请求访问缓存时发现redis里面没数据，缓存缺失，B再去读取mysql时，从数据库中读取到旧值，还写回redis，导致A白干了，o(╥﹏╥)o |
    > | --- | --- |

- 解决方案

  - 采用延时双删策略 
    > ![示意图](../images/0467cc475ddc288c.png)<br>图片文字（OCR）：public void deleteor 、 der 、 Data()r 、 der 、 or 、 d 、 ） try(Jed1s jed1S RedisUt11s.getJedis()) jedls.del( key: or 、 der 、 .getld()+' " ） ； 、 、 Dao / / 0 冫 彦 雛 真 咝 务 逻 0 显 致 迦 0 ut: 2 ） ； jedls.del( key: or 、 der 、 .getld()+' " ） ； C XCep 10 n e.pr 、 1ntStackTr 、 ace() } catch (lnterr 、 uptedExcept10n e) { e.pr 、 intStackTr 、 ace()
    >
    > <br>
    >
    > ![示意图](../images/48b476584dfaf11f.png)<br>图片文字（OCR）：加 上 s [ eep 的 这 段 时 间 ， 就 是 为 了 让 线 程 B 能 够 先 从 数 据 库 读 取 数 据 ， 冉 把 缺 失 的 数 据 写 入 缓 存 ， 然 后 ， 线 程 A 冉 进 行 删 除 。 所 以 ， 线 程 Asleep 的 时 间 ， 就 需 要 大 扌 线 程 B 读 取 数 据 冉 写 入 缓 存 的 时 间 。 这 样 一 来 ， 其 它 线 程 读 取 数 据 时 ， 会 发 现 缓 存 缺 失 ， 所 以 会 从 数 据 库 中 读 取 最 新 值 。 因 为 这 个 方 案 会 在 第 一 次 删 除 缓 存 值 后 ， 延 迟 一 段 时 间 冉 次 进 行 删 除 ， 所 以 我 们 也 把 它 叫 做 “ 延 迟 双 删 "

  - 双删方案面试题

    - 这个删除该休眠多久呢
      > 线程A sleep的时间，就需要大于线程B读取数据再写入缓存的时间。
      >
      > 这个时间怎么确定呢？
      >
      > 第一种方法：
      >
      > 在业务程序运行的时候，统计下线程读数据和写缓存的操作时间，自行评估自己的项目的读数据业务逻辑的耗时，
      >
      > 以此为基础来进行估算。然后写数据的休眠时间则在读数据业务逻辑的耗时基础上加百毫秒即可。
      >
      > 这么做的目的，就是确保读请求结束，写请求可以删除读请求造成的缓存脏数据。
      >
      > 第二种方法：
      >
      > 新启动一个后台监控程序，比如后面要讲解的WatchDog监控程序，会加时

    - 这种同步淘汰策略，吞吐量降低怎么办？
      > ![示意图](../images/95df31cc0910f4a5.png)<br>图片文字（OCR）：public void de1eteDoub1eOr 、 der 、 De1ay2()r 、 der 、 or 、 d 、 ） try(Jed1s jed1S RedisUt11s.getJedis()) / ， 0 经 的 成 0 、 讠 彦 jedls.del( key: or 、 der 、 .getld()+ " ), / / 2 纟 塑 s 、 、 Dao / / 00 秒 Comp1etab1eFutur 、 e.suppLyAsync(() 一 > { / / 3 舅 过 次 为 步 。 / 7 已 起 一 、 个 经 ． 是 步 。 / / 过 与 的 谚 小 浇 一 一 行 了 阿 。 返 吆 又 在 员 。 return jedis.del( key: or 、 der.getld() + n e) { e.pr 、 intStackTr 、 ace() · enComp ete t,u system.out.pr 、 lntln( system.out.pr 、 lntln( }).exceptlonally(e 一 > { system.out.pr 、 lntln( return 44L ； }catch (Except10n e){ e.pr 、 1ntStackTr 、 ace(), +e · getmessage()),

    - 后续看门狗WatchDog源码分析

#### 先更新数据库，再删除缓存　![图标](../images/a2fbea7c1e4948d5.png) 标记：自定义图标、自定义图标图片1

- 异常问题
  > 先更新数据库，再删除缓存
  >
  > | 时间 | 线程A | 线程B | 出现的问题 |
  > | --- | --- | --- | --- |
  > | t1 | 更新数据库中的值...... |  |  |
  > | t2 |  | 缓存中立刻命中，此时B读取的是缓存旧值。 | A还没有来得及删除缓存的值，导致B缓存命中读到旧值。 |
  > | t3 | 更新缓存的数据，over |  |  |
  >
  > | 先更新数据库，再删除缓存 | 假如缓存删除失败或者来不及，导致请求再次访问redis时缓存命中，读取到的是缓存旧值。 |
  > | --- | --- |

- 业务指导思想

  - 微软云

    - https://docs.microsoft.com/en-us/azure/architecture/patterns/cache-aside

  - 我们后面的阿里巴巴canal也是类似的思想

    - 上述的订阅binlog程序在mysql中有现成的中间件叫canal，可以完成订阅binlog日志的功能。

- 解决方案
  > ![示意图](../images/3d9d1a69d4e118a2.png)<br>图片文字（OCR）：消 息 队 列 7 、 操 作 的 数 据 以 及 （ * ） 5 、 删 除 缓 存 失 败 菲 业 务 代 码 、 操 作 的 以 8 、 重 过 」 除 操 作 4 、 出 操 作 的 数 啹 以 及 key 订 阅 binlog 程 序 3 、 产 生 bin | 。 g 操 作 日 志 binloga 2 、 写 入 bin 《 0 缓 存 业 务 代 码 1 、 更 新 数 库 数 据 库 流 程 如 下 图 所 示 ： （ 1 ） 更 新 数 据 库 数 据 （ 2 ） 数 据 库 会 将 操 作 信 息 写 入 bin 《 。 g 日 志 当 中 （ 3 ） 订 阅 程 序 提 取 出 所 需 要 的 数 据 以 及 key （ 4 ） 另 起 一 段 非 业 务 代 码 ， 获 得 该 信 息 （ 5 ） 尝 试 删 除 缓 存 操 作 ， 发 现 删 除 失 败 （ 6 ） 将 这 些 信 息 发 送 至 消 息 队 列 （ 7 ） 重 新 从 消 息 队 列 中 获 得 该 数 据 ， 重 试 操 作 。
  >
  > | 1 可以把要删除的缓存值或者是要更新的数据库值暂存到消息队列中（例如使用Kafka/RabbitMQ等）。2 当程序没有能够成功地删除缓存值或者是更新数据库值时，可以从消息队列中重新读取这些值，然后再次进行删除或更新。3 如果能够成功地删除或更新，我们就要把这些值从消息队列中去除，以免重复操作，此时，我们也可以保证数据库和缓存的数据一致了，否则还需要再次进行重试4 如果重试超过的一定次数后还是没有成功，我们就需要向业务层发送报错信息了，通知运维人员。 |
  > | --- |

- 类似经典的分布式事务问题，只有一个权威答案

  - 最终一致性

    - 流量充值，先下发短信实际充值可能滞后5分钟，可以接受

    - 电商发货，短信下发但是物流明天见

### 小总结

#### 如何选择方案？利弊如何
> 在大多数业务场景下，
>
> 阳哥个人建议是(仅代表我个人，不权威)，优先**使用先更新数据库，再删除缓存的方案(先更库→后删存)**。理由如下：
>
> 1 先删除缓存值再更新数据库，有可能导致请求因缓存缺失而访问数据库，给数据库带来压力导致打满mysql。
>
> 2 如果业务应用中读取数据库和写缓存的时间不好估算，那么，延迟双删中的等待时间就不好设置。
>
> 多补充一句：如果**使用先更新数据库，再删除缓存的方案**
>
> | 如果业务层要求必须读取一致性的数据，那么我们就需要在更新数据库时，先在Redis缓存客户端暂停并发读请求，等数据库更新完、缓存值删除后，再读取数据，从而保证数据一致性，这是理论可以达到的效果，但实际，不推荐，因为真实生产环境中，分布式下很难做到实时一致性，一般都是最终一致性，请大家参考。 |
> | --- |

#### 一图总结
> | 策略 | 高并发多线程条件下 | 问题 | 现象 | 解决方案 |
> | --- | --- | --- | --- | --- |
> | 先删除redis缓存，再更新mysql | 无 | 缓存删除成功但数据库更新失败 | Java程序从数据库中读到旧值 | 再次更新数据库，重试 |
> |  | 有 | 缓存删除成功但数据库更新中......有并发读请求 | 并发请求从数据库读到旧值并回写到redis，导致后续都是从redis读取到旧值 | 延迟双删 |
> | **先更新mysql，再删除redis缓存** | 无 | 数据库更新成功，但缓存删除失败 | Java程序从redis中读到旧值 | 再次删除缓存，重试 |
> |  | 有 | 数据库更新成功但缓存删除中......有并发读请求 | 并发请求从缓存读到旧值 | 等待redis删除完成，这段时间有数据不一致，短暂存在。 |

