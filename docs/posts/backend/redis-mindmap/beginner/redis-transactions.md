# Redis事务

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis事务

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### 官网
> ![示意图](../images/9e7c77a152f0676d.png)<br>图片文字（OCR）：redis ATION irted ,tratlon ide caching ratlOn GET STARTED COMMANDS RESOURCES COMMUNITY Download Transactions HOW transactions 、 in iS Of i 3 Si centarad around the commands MIJ L T I ， EXEC ， DISCARD and WATCH 思 Redis Transactions make tWO lm portant gua rantees: All the commands in a transaction a ra serial ized and axacuted sequentially. A req uest sant by another client will nevar be sarved in the middle of the exacution of a Red is Transaction. This guarantees that the commands a ra executed as a single isolated Tha EXEC command triggers the execution of all tha commands in the transaction, SO if a client loses the connection to the server in the context of a transaction before calling the EXEC command no n e of the operations a performed, i nstead if the EXEC comma nd is callad, 引 《 tha operations a re performed. Whan using the append-only file Redis makes su re tO use a single writa(2) syscall tO write the transaction on disk. However if the Red is server crashes 0 r is killed by the system admin istrator in SO m e ha rd way it is possible that only a partial number Of operations a re rag istared ． Red is will detect this condition at restart, and will exit with a n e rro Using tha redis-check-aof tOOl it is possible tO fix the append only 0 that will mo \ the pa rtial tra nsaction SO that the sa rve r ca n start again.

#### https://redis.io/docs/manual/transactions/

### 可以一次执行多个命令，本质是一组命令的集合。一个事务中的<br>所有命令都会序列化，按顺序地串行化执行而不会被其它命令插入，不许加塞

## 能干嘛

### 一个队列中，一次性、顺序性、排他性的执行一系列命令

## Redis事务 VS 数据库事务
> <br>
>
> | 1 单独的隔离操作 | Redis的事务仅仅是保证事务里的操作会被连续独占的执行，redis命令执行是单线程架构，在执行完事务内所有指令前是不可能再去同时执行其他客户端的请求的 |
> | --- | --- |
> | 2 没有隔离级别的概念 | 因为事务提交前任何指令都不会被实际执行，也就不存在”事务内的查询要看到事务里的更新，在事务外查询不能看到”这种问题了 |
> | 3不保证原子性 | Redis的事务不保证原子性，也就是不保证所有指令同时成功或同时失败，只有决定是否开始执行全部指令的能力，没有执行到一半进行回滚的能力 |
> | 4 排它性 | Redis会保证一个事务内的命令依次执行，而不会被其它命令插入 |

## 怎么玩
> ![示意图](../images/a701566f287f3e6f.png)<br>图片文字（OCR）：Usage Redis Transaction enterad using the 閡 」 LTI command. The command always raplies with 0 〖 · At this point tha 」 se r can issue multiple commands. lnstead Of executing these commands, Redis will queue them. 众 目 the commands are executed onca EXEC is called. Calling DISCARO instead will flush the transaction queue and will axit tha transaction. Tha following axampla incremants keys foo and 0 r omic 引 ly ． ） INC R f00 0 」 三 」 ED ） INC 03r 0 」 三 」 ED ） EXEC 的 ()n 的 1 的 《 飞 nt 已 已 的 1 AS iS abOVe, EXEC Of iS Of COmmand in Same COmmandS Were When a Redis connection is in the context Of a MULTI request, 引 《 commands will r 巳 卩 ly with the string 0 」 ELJED (sent s a Status 舵 ply from the point of view of the Redis protocol). queued command is simply scheduled for axecution whan EXEC is called.

### 常用命令
> <br>
>
> <br>
>
> ![示意图](../images/aff6277d2c18fd5a.png)<br>图片文字（OCR）：Redis 0 卩 寺 下 列 匕 了 redis 事 务 的 惬 关 命 号 命 令 及 俪 述 2 4 5 DISCARD 取 消 事 务 ， 敢 行 事 块 内 的 所 有 命 0 ． EXEC 行 所 苒 事 块 内 的 品 0 MLILTI 际 记 一 ^ 事 务 块 的 开 洁 ． UNWATCH 取 消 WATCH 命 0 的 所 有 key 的 监 視 。 WATCH key [key 一 ] 监 视 一 个 （ 或 多 个 冫 key 。 如 果 在 事 务 引 行 之 前 这 个 （ 这 些 ） key 耳 他 命 0 所 改 动 。 那 么 事 务 将 褊 0 断 ：

### case1：正常执行
> ![示意图](../images/4fb9df4122df7ddb.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > MULTI 127 ． 0 ． 0 ． 七 6379 （ (X) > se QUEUED 七 6379 （ (X) > lpush list 1 2 3 127 ． 0 ． 0 ． QUEUED 七 6379 （ (X) > set k2 V2 127 ． 0 ． 0 ． QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > INCR count QUEUED 127 ． 0 ． 0 ． 七 6379 （ ） > 1 ） OK 2 ） （ lnteger) 3 3 ） OK 4 lnte e r 1 127 ． 0 ． 0 ． 七 6379 >

#### MULTI

#### EXEC

### Case2：放弃事务
> 案例演示：
>
> ![示意图](../images/6fb564bea13bcc27.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > MULTI OK 127 ． 0 ． 0 ． 七 6379 （ (X) > 1 ： 6379 （ (X) > set k1 VI 127 ． 0 ． 0 ． QUEUED 1 ： 6379 （ (X) > set k2 v22 127 ． 0 ． 0 ． QUEUED 1 ： 6379 （ (X) > set k3 v33 127 ． 0 ． 0 ． QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > DISCARD OK 127 ． 0 ． 0 ． 1 ： 6379 >
>
> 官网说明：
>
> ![示意图](../images/3dea6c39b8cbdef3.png)<br>图片文字（OCR）：Discarding the command queue DISCARD Can in tO thiS C8Se, n 0 COmmandS state Of the connection is restored t 0 normal. ） SET f00 」 ） INC R f00 0 」 三 」 ED ） OISCARO ） GET f00

#### MULTI

#### DISCARD

### Case3：全体连坐
> ![示意图](../images/5ff3af9b5399a009.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > " list" 1 ） " COUnt" 2 ） " k2" 3 ） " k1" 4 〕 127 ． 0 ． 0 ． 1 ： 6379 > OK 127 ． 0 ． 0 ． 七 6379 keys MULTI 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > set 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > set 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > INC 127 ． 0 ． 0 ． 七 6379 （ (X) > set QUEUED QUEUED e r ro r （ error) 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． " 22 " k1 1111 k2 2222 COUnt k3 ERR wron numb Of a r uments for 一 个 语 法 出 腊 ， 全 体 连 坐 。 如 果 任 何 一 个 命 语 法 有 腊 ， Redis 会 百 接 回 腊 误 ， 所 有 的 命 都 不 会 执 行 故 意 写 腊 ， 语 法 译 不 通 过 ' set' command 127 ． 0 ． 0 ． 七 6379 （ (X) > EX C EXECABORT T ra action discarded because of revious errors. 七 6379 > get k 七 6379 > get k2 佰 没 有 变 化 ， 乍 用

#### 官网说明
> <br>
>
> ![示意图](../images/dc0af497e7f48c6e.png)<br>图片文字（OCR）：Errors inside a transaction iS tO tWO Of 巳 r rorS ： com mand may fail tO be queued, S 0 there may be 3 n error before EXEC is called. 下 or instance the command may be syntactically wrong (wrong number Of arguments, wrong command name, ...), 0 r there may be some critical condition like n out Of memory condition ()f the server ] S configured tO 彐 n 泯 0 「 EXEC iS 引 nC 巳 We n operation against 3 key with the wrong value 〔 i calling list operation against 3 string value).

### Case4：冤头债主
> ![示意图](../images/48f89ae6b78e9b9a.png)<br>图片文字（OCR）：1 ） 2 ） " k2" 3 ） " k1" 4 〕 OK 127 ． 0 ． 0 ． 七 6379 （ (X) > QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > 1 ） OK · 6379 > keys * 127 ． 0 ． 0 ． 1 ． " list" " COUnt" 127 ． 0 ． 0 ． 1 ： 6379 > MULTI set k1 abc get k1 set email zzyybs@L26. COm INCR emal get C nt E C 前 則 语 法 都 没 腊 ， 译 通 过 ： 执 行 exe 报 腊 ： 冤 有 头 ， 债 有 主 对 的 执 行 腊 的 停 2 ） 5 〕 " abc" e r ro r 127 ． 0 ． 0 ． 1 ： 6379 > ERR value iS not an inte e r 0 r out Of ran e 0

#### 官网说明
> ![示意图](../images/7f4088e27815b608.png)<br>图片文字（OCR）：Errors happening after EXEC instaad a ra not handled i n a special way: all tha other COmmandS 月 扫 if SOme dl_lring This is mo re clear 0 n the protocol 尾 v 引 ． 貊 the following exam ple one command will fail when axacuted evan if the syntax is right: TrYIng 127 · 2 · 2 到 1 到 Connected tO ． SET b 匚 +QUEUEO +QUEUEO ERR Op 已 「 已 t on against 已 key holding the wrong kind of 耵 a1u EXEC returnad tWO element bulk string reply where 0 n e is a n OK code and the othar a n ERR reply. lt's L 」 p tO tha cliant library tO find a sensible way tO provide the e 0 ℃ r tO the L 」 sa 0 lt's im portant tO note that eve n when a command fails, all the other commands in the queue are processed _ Redis will not stop tha processing 0 《 comma nds.

#### 补充
> Redis不提供事务回滚的功能，开发者必须在事务执行出错后，自行恢复数据库状态
>
> <br>
>
> ![示意图](../images/6825012ff2cce3d3.png)<br>图片文字（OCR）：What about rollbacks? Red is does not SL 」 pport rollbacks 0 《 transactions since supporting ℃ 目 backs would have a significant impact 0 n the simplicity and performa nce 0 《 Redis.

#### 注意和传统数据库事务区别，不一定要么一起成功要么一起失败

### Case5：watch监控

#### Redis使用Watch来提供乐观锁定，类似于CAS(Check-and-Set)

- 悲观锁
  > 悲观锁(Pessimistic Lock), 顾名思义，就是很悲观，每次去拿数据的时候都认为别人会修改，所以每次在拿数据的时候都会上锁，这样别人想拿这个数据就会block直到它拿到锁。

- 乐观锁
  > 乐观锁(Optimistic Lock), 顾名思义，就是很乐观，每次去拿数据的时候都认为别人不会修改，所以不会上锁，但是在更新的时候会判断一下在此期间别人有没有去更新这个数据。
  >
  > 乐观锁策略:提交版本必须   大于   记录当前版本才能执行更新

- CAS
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/f8ff8f93083a0e26.png)<br>图片文字（OCR）：Optimistic locking using check-and- set 《 T 儲 is used tO provide a check-and-set (CAS) behavior to Redis transactions. T 儲 ad keys a 旧 monitored in order tO detect cha nges against them. If at least one watched kay is mod ified before the EXEC comma nd, the whole tra nsaction aborts, and EXEC returns a Null reply tO notify that tha transaction failed.

#### watch

- 初始化k1和balance两个key,先监控再开启multi，<br>保证两key变动在同一个事务内
  > ![示意图](../images/0962b60cd4d2384f.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > " abc" 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 > OK 127 ． 0 ． 0 ． 七 6379 OK 127 ． 0 ． 0 ． get k1 get balance WATCH balance MULTI 七 6379 （ (X) > set k1 abc2 QUEUED 七 6379 （ (X) > set balance 110 127 ． 0 ． 0 ． QUEUED 七 6379 （ (X) > get k1 127 ． 0 ． 0 ． QUEUED 七 6379 （ (X) > get balance 127 ． 0 ． 0 ． QUEUED 127 ． 0 ． 0 ． 七 6379 （ (X) > EXEC 1 ） OK 2 ） OK 3 ） "abc2" 4 ） " 110 " 127 ． 0 ． 0 ． 1 ： 6379 > cllentl c11ent2

- 有加塞篡改
  > **watch命令是一种乐观锁的实现，Redis在修改的时候会检测数据是否被更改，如果更改了，则执行失败**
  >
  > **第一个窗口蓝色框第5步执行结果返回为空，也就是相当于是失败，笔记见最下面官网说明**
  >
  > ![示意图](../images/f1051189f6ab9b56.png)<br>图片文字（OCR）：OK OK QUEUED OUEUED 27 ． 0 ． 0 ． 七 6379 （ (X) > nil 七 6379 > get 127 ． 0 ． 0 ． " 120 " 文 件 （ F 〕 编 辑 罔 查 看 搜 索 （ s 〕 终 端 0 〕 127 ． 0 ． 0 ． 七 6379 watch balance 127 ． 0 ． 0 ． 七 6379 MU LTI 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > 127 ． 0 ． 0 ． 1 ： 6379 > 帮 助 （ H 〕 client2 帮 助 （ H 〕 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 27 ． 0 ． 0 ． 七 6379 > set 27 ． 0 ． 0 ． 1 ： 6379 > get 120 " 127 ． 0 ． 0 ． 七 6379 > 搜 索 （ s 〕 终 端 (T) balance 120 balance set k1 abc3 get set balance EXEC balance 监 控 了 key, 如 果 key 被 修 改 了 ， 后 面 一 个 事 务 的 执 行 失 效
  >
  > ![示意图](../images/aa09773276d8fb8a.png)<br>图片文字（OCR）：Optimistic locking using check-and- set 《 T 儲 is used tO provide a check-and-set (CAS) behavior to Redis transactions. T 儲 ad keys a 旧 monitored in order tO detect cha nges against them. If at least one watched kay is mod ified before the EXEC comma nd, the whole tra nsaction aborts, and EXEC returns a Null reply tO notify that tha transaction failed.

####  unwatch
> ![示意图](../images/b82caae2e913c1ac.png)<br>图片文字（OCR）：文 件 （ F 〕 编 辑 罔 查 看 v 127 ． 0 ． 0 ． 七 6379 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 七 6379 > 搜 索 S 终 端 T 〕 2 client2 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 balance 200 balance OK OK get balance UNWATCH MULTI 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 127 ． 0 ． 0 ． 七 6379 > set OK 127 ． 0 ． 0 ． 1 ： 6379 > get " 200 " 127 ． 0 ． 0 ． 七 6379 > 1 ： 6379 （ (X) > set balance 300 QUEUED 1 ： 6379 （ (X) > get balance 127 ． 0 ． 0 ． QUEUED 127 ． 0 ． 0 ． 1 ： 6379 （ (X) > EXEC 1 ） OK 2 " 300 "

#### 小结

- 一旦执行了exec之前加的监控锁都会被取消掉了

- 当客户端连接丢失的时候(比如退出链接)，所有东西都会被取消监视

## 小总结

### 开启：以MULTI开始一个事务

### 入队：将多个命令入队到事务中，接到这些命令并不会立即执行，<br>而是放到等待执行的事务队列里面

### 执行：由EXEC命令触发事务

