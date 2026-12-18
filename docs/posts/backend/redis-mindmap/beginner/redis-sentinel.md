# Redis哨兵(sentinel)

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis哨兵(sentinel)

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### 吹哨人巡查监控后台master主机是否故障，如果故障了根据投票数自动<br>将某一个从库转换为新主库，继续对外服务

### 作用
> 哨兵的作用：
>
> 1、监控redis运行状态，包括master和slave
>
> 2、当master down机，能自动将slave切换成新master
>
> ![示意图](../images/8f0fa19b9ff0bf69.png)<br>图片文字（OCR）：SehtineI nodes Maih 0 Seeondary repl 记 。 n Seeondary

#### 俗称，无人值守运维

### 官网理论

#### https://redis.io/docs/manual/sentinel/

## 能干嘛
> ![示意图](../images/a88cfcf48d436f3d.png)<br>图片文字（OCR）：This is the full list Of Sentinel capabilities at a macroscopic level (i.e. the big picture)• Monitoring. entinel constantly checks if your master and replica instances are working as expected. Notification Sentinel can notify the system administrator, or other computer programs, via an API, that something is wrong with one Of the monitored RediS instances. Automatic failover. If a master is not working as expected, Sentinel can start a failover process where a replica is promoted tO master, the other additional replicas are reconfigured tO use the new master, and the applications 」 sing the Redis server are informed about the new address tO use when connecting. Configuration provider. Sentinel acts as a source Of authority for clients service discovery: clients connect ℃ Sentinels in order tO ask for the address Of the current Redis master responsible for a given service. If a failover OCCL 」 rs, Sentinels will report the new address.

### 主从监控

#### 监控主从redis库运行是否正常

### 消息通知

#### 哨兵可以将故障转移的结果发送给客户端

### 故障转移

#### 如果Master异常，则会进行主从切换，<br>将其中一个Slave作为新Master

### 配置中心

#### 客户端通过连接哨兵来获得当前Redis服务的主节点地址

## 怎么玩(案例演示实战步骤)

### Redis Sentinel架构，前提说明
> ![示意图](../images/1a1f5adbd58ee64b.png)<br>图片文字（OCR）：Sentine11 CI ient Sentine1 集 群 Sent ine12 Redi s 主 从 复 制 Master Sentine13 S1ave1 Slave2

#### 3个哨兵

- 自动监控和维护集群，不存放数据，只是吹哨人

#### 1主2从

- 用于数据读取和存放

### 案例步骤，不服就干

#### /myredis目录下新建或者拷贝sentinel.conf文件，名字绝不能错

#### 先看看/opt目录下默认的sentinel.conf文件的内容
> ![示意图](../images/d3e5d0c2a426aebe.png)<br>图片文字（OCR）：0 t redis- 7 ． 0 ． 0 [ r00 @zzyy 总 用 量 344 2 七 32 BUGS 16 ： 50 2 七 32 279 4 月 283 4 月 285 4 月 2 七 3 2 七 32 pwd re IS- 7 ． ． 0 ] # ll rw- rw- r- rw- rw- r- rw- rw- r- rw- rw- r- rw- rw- r- drwxrwxr- X rw- rw- r- rw- rw- r- rw- rw- r- rw- rw- r- rw- r- 一 r- rw- rw- r- _ r-WXrWXr- X _ r-WXrWXr- X _ r-WXrWXr- X _ r-WXrWXr- X rw- rw- r- rw- rw- r- 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt r00 rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt 27744 4 月 4 月 51 5026 4 月 4 月 34 4 月 1 7 6 月 2 月 11 151 6888 4 22435 4 月 6 月 106547 4 月 106547 1578 4 月 1695 4 月 13924 4 月 27 27 27 27 27 1 27 27 27 27 9 2 27 27 27 27 27 27 21 ： 32 00 一 RELEASENOTES 2 七 32 CONDUCT 21 ： 32 CONTRIBUTING 2 七 32 COPYING 40 deps 15 ： 2 七 32 INSTALL 2 七 32 Makefile 2 七 32 MANI FESTO 2 七 32 README. md redis6379. conf redis. conf runtest 七 32 runtest- cluster ： 32 runtest- moduleapi 21 ． 2 runtest- sentinel 2 七 sentinel. conf

#### 重点参数项说明

- bind

  - 服务监听地址，用于客户端连接，默认本机地址

- daemonize

  - 是否以后台daemon方式运行

- protected-mode

  - 安全保护模式

- port

  - 端口

- logfile

  - 日志文件路径

- pidfile

  - pid文件路径

- dir

  - 工作目录

- sentinel monitor &lt;master-name> &lt;ip> &lt;redis-port> &lt;quorum>

  - 设置要监控的master服务器

  - quorum表示最少有几个哨兵认可客观下线，<br>同意故障迁移的法定票数。
    > 行尾最后的quorum代表什么意思呢？quorum：确认客观下线的最少的哨兵数量
    >
    > ![示意图](../images/39dce096df2eb0cf.png)<br>图片文字（OCR）：sentinel monitor &lt;master- name> &lt;iP> < redis- port> &lt;quorum> # Tells Sentinel to monito # （ 0bjectively Down) state only if at least &lt;quorum> sentinels agre # Note that whatever is the 0D0 N quorum, a Sentinel will requi re tO # be elected by the majority Of the known Sentinels in order tO a failover, SO no failover can be performed in minority. # Replicas a re auto- discovered, SO you don' t need tO specify replicas in # any way. Sentinel itself will rewrite this configuration file adding # the replicas using additional configuration options. # AISO note that the configuration file is rewritten when a replica is promoted tO master. # Note: master name should not include special characters 0 r spaces. # The valid charset is A- z 0 一 9 and the three characters
    >
    > 我们知道，网络是不可靠的，有时候一个sentinel会因为网络堵塞而误以为一个master redis已经死掉了，在sentinel集群环境下需要多个sentinel互相沟通来确认某个master是否真的死了，quorum这个参数是进行客观下线的一个依据，意思是至少有quorum个sentinel认为这个master有故障，才会对这个master进行下线以及故障转移。因为有的时候，某个sentinel节点可能因为自身网络原因，导致无法连接master，而此时master并没有出现故障，所以，这就需要多个sentinel都一致认为该master有问题，才可以进行下一步操作，这就保证了公平性和高可用。

- sentinel auth-pass &lt;master-name> &lt;password>

  - master设置了密码，连接master服务的密码

- 其它
  > sentinel down-after-milliseconds &lt;master-name> &lt;milliseconds>：
  >
  > 指定多少毫秒之后，主节点没有应答哨兵，此时哨兵主观上认为主节点下线
  >
  > sentinel parallel-syncs &lt;master-name> &lt;nums>：
  >
  > 表示允许并行同步的slave个数，当Master挂了后，哨兵会选出新的Master，此时，剩余的slave会向新的master发起同步数据
  >
  > sentinel failover-timeout &lt;master-name> &lt;milliseconds>：
  >
  > 故障转移的超时时间，进行故障转移时，如果超过设置的毫秒，表示故障转移失败
  >
  > sentinel notification-script &lt;master-name> &lt;script-path> ：
  >
  > 配置当某一事件发生时所需要执行的脚本
  >
  > sentinel client-reconfig-script &lt;master-name> &lt;script-path>：
  >
  > 客户端重新配置主节点参数脚本

#### 本次案例哨兵sentinel文件通用配置

- 由于机器硬件关系，我们的3个哨兵都同时配置进192.168.111.169同一台机器

- sentinel26379.conf
  > | bind 0.0.0.0daemonize yesprotected-mode noport 26379logfile "/myredis/sentinel26379.log"pidfile /var/run/redis-sentinel26379.piddir /myredissentinel monitor mymaster 192.168.111.169 6379 2sentinel auth-pass mymaster 111111 |
  > | --- |

- sentinel26380.conf
  > | bind 0.0.0.0daemonize yesprotected-mode noport 26380logfile "/myredis/sentinel26380.log"pidfile /var/run/redis-sentinel26380.piddir "/myredis"sentinel monitor mymaster 192.168.111.169 6379 2sentinel auth-pass mymaster 111111 |
  > | --- |

- sentinel26381.conf
  > | bind 0.0.0.0daemonize yesprotected-mode noport 26381logfile "/myredis/sentinel26381.log"pidfile /var/run/redis-sentinel26381.piddir "/myredis"sentinel monitor mymaster 192.168.111.169 6379 2sentinel auth-pass mymaster 111111 |
  > | --- |

- 请看一眼sentinel26379.conf、sentinel26380.conf、sentinel26381.conf我们自己填写的内容
  > ![示意图](../images/bcbdfa931df87bce.png)<br>图片文字（OCR）：bind 0 ． 0 ． 0 ． 0 daemonize yes protected- mode no port 26379 logfile "/myredis/sentine126379. log" pidfile /var/run/redis- sentine126379. pid dir /myredis sentinel monitor mymaster 192 ． 168 ． 111 ． 169 6379 2 gentinel auth- pass mymaster 111111![示意图](../images/3f3c436978ed8c7b.png)<br>图片文字（OCR）：bind 0 ． 0 ． 0 ． 0 daemonize yes protected- mode no port 26380 logfile "/myredis/sentine126380. log" pidfile /var/run/redis- sentine126380. pid dir "/myredis" sentinel monitor mymaster 192 ． 168 ． 111 ． 169 6379 2 sentinel auth- paSS mymaster 111111
  >
  > <br>
  >
  > ![示意图](../images/694ea5aab3f6f1d0.png)<br>图片文字（OCR）：bind 0 ． 0 ． 0 ． 0 daemonize yes protected- mode no port 26381 logfile "/myredis/sentine126381. log" pidfile /var/run/redis- sentine126381. pid dir "/myredis" sentinel monitor mymaster 192 ． 168 ． 111 ． 169 6379 2 sentinel auth- paSS mymaster 111111

- master主机配置文件说明
  > <br>
  >
  > ![示意图](../images/a36320ab6b3420a6.png)<br>图片文字（OCR）：[ rootazyy myredis] # pwd /myredis [ rootazyy myredis] # ll 总 用 量 120 drwxr- xr- X 10 ： 35 10 ： 37 10 ： 43 1 1 1 1 rOOt r00 rOOt rOOt rOOt rOOt r00 rOOt rOOt rOOt 146 231 233 233 6 月 7 月 7 月 7 月 26 1 1 1 22 ： 45 a endonl dir re 1 S 。 COn sentine126379. conf sentine126380. conf sentine126381. conf

#### 先启动一主二从3个redis实例，测试正常的主从复制

- 架构说明
  > ![示意图](../images/e842aaa632a39ba2.png)<br>图片文字（OCR）：19205 & 111 ． 16 纩 《 5 彐 79 redis 19205 & 111 ． 17 差 · 5 彐 80 19205 & 111 ． 17 · 5 彐 81
  >
  > | 1 | 169机器上新建redis6379.conf配置文件，由于要配合本次案例，请设置masterauth项访问密码为111111，不然后续可能报错master_link_status:down |
  > | --- | --- |
  > | 2 | 172机器上新建redis6380.conf配置文件，设置好replicaof &lt;masterip> &lt;masterport> |
  > | 3 | 173机器上新建redis6381.conf配置文件，设置好replicaof &lt;masterip> &lt;masterport> |

- 请看一眼redis6379.conf、redis6380.conf、redis6381.conf<br>我们自己填写主从复制相关内容

  - 主机6379
    > ![示意图](../images/824a1687292ab199.png)<br>图片文字（OCR）：replicaof &lt;masterip> &lt;masterport> 527 528 # If the master is password protected （ using the " requirepass" configuration 529 # directive below) it is possible tO tell the replica tO authenticate before 530 # starting the replication synchronization process, otherwise the master will 531 refuse the replica request. 532 533 # masterauth &lt;master- password> 534 masterauth " 111111 " 535
    >
    > 6379后续可能会变成从机，需要设置访问新主机的密码， 请设置masterauth项访问密码为111111，
    >
    > 不然后续可能报错master_link_status:down

  - 6380
    > ![示意图](../images/2119531e13af2b89.png)<br>图片文字（OCR）：526 # # replicaof &lt;masterip> &lt;masterport> 527 replicaof 192 ． 168 ． 111 ． 169 6370 528 529 530 # If the master is password protected （ using the " requirepass" configuration # directive below) it is possible tO tell the replica tO authenticate before 531 # starting the replication synchronization process, otherwise the master will 532 # refuse the replica request. 533 534 # # masterauth &lt;master- password> 535 masterauth " 111111 " 536 537
    >
    > <br>
    >
    > 具体IP地址和密码根据你本地真实情况，酌情修改

  - 6381
    > ![示意图](../images/e496970d768fe829.png)<br>图片文字（OCR）：replicaof &lt;masterip> &lt;masterport> 526 replicaof 192 ． 168 ． 111 ． 169 6379 527 528 # If the master is password protected （ using the " requirepass" configuration 529 # directive below) it is possible tO tell the replica tO authenticate before 530 # starting the replication synchronization process, otherwise the master will 531 refuse the replica request. 532 533 # masterauth &lt;master- password> 534 masterauth " 111111 " 535
    >
    > <br>
    >
    > 具体IP地址和密码根据你本地真实情况，酌情修改

- 3台不同的虚拟机实例，启动三部真实机器实例并连接

  - redis-cli -a 111111 -p 6379

  - redis-cli -a 111111 -p 6380

  - redis-cli -a 111111 -p 6381

- 具体查看当堂动手案例配置并观察文件内容

#### ===========以下是哨兵内容部分=====================

#### 再启动3个哨兵，完成监控

- redis-sentinel sentinel26379.conf --sentinel

- redis-sentinel sentinel26380.conf --sentinel

- redis-sentinel sentinel26381.conf --sentinel

#### 启动3个哨兵监控后再测试一次主从复制

- 岁月静好一切OK
  > ![示意图](../images/93cf4a03d448302e.png)<br>图片文字（OCR）：[ rootazyy myredis] # [ rootazyy myredis] # [ rootazyy myredis] # [ rootazyy myredis] # rOOt rOOt rOOt rOOt rOOt rOOt 00 ： 00 ： [ rootazyy myredis] # re IS- sen 1ne sen 1ne 26379 ． COn redis- sentinel sentine126380. conf redis- sentinel sentine126381. conf [ rootazyy myredis] # PS _ efl g rep redis 4123 1 4134 3255 4709 4721 4733 1 1 1 0 0 2 0 0 0 11 ． 1 七 1 七 1 七 1 七 · 01 37 37 37 0 01 pts/O 0 0 0 38 pts/l 00 ： 00 ： 05 00 ： 00 ： 00 00 ： 00 ： 00 00 ： 00 ： 00 00 ： 00 ： 00 _ sen 1ne _ sentinel _ sentinel redis- server 0 ． 0 ． 0 ． 0 ： 6379 redis- cli 一 a 111111 一 p 6379 redis- sentinel 0 ． 0 ． 0 ． 0 ： 26379 redis- sentinel 0 ． 0 ． 0 ． 0 ： 26380 redis- sentinel 0 ． 0 ． 0 ． 0 ： 26381 [ sentinel] [ sentinel] [ sentinel] 4753 4155 1 七 00 g rep _ COIor=autO redis
  >
  > ![示意图](../images/3f6a9f46f3f54abc.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > set k2 V2 127 ． 0 ． 0 ． 七 6379 > 1n 0 rep 1cat10n # Replication role: master connected slaves: 2 sIaveO: ip ： 192 ． 168 ． 111 ． 172 ， po rt ： 6380 ， tate=online, offset ： 28129 ， Iag=O slavel: ip ： 192 ． 168 ． 111 ． 173 ， po rt ： 6381 ， tate=online, offset ： 28129 ， Iag=O master failover state: no- failover ma S er_rep 1 master_replid2: a a 59fd32147e5e9df55 C master_ repl_offset: 28274 second_ repl_offset: _ 1 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 1 repl_backlog_histlen: 28274 0 127 ． 0 ． 0 ． 七 6379 >

#### 原有的master挂了

- 我们自己手动关闭6379服务器，模拟master挂了
  > <br>
  >
  > ![示意图](../images/e6f94b82ad424247.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > set k2 V2 OK 127 ． 0 ． 0 ． 1 ： 6379 > infO replication # Replication role: master connected slaves: 2 sIaveO: ip ： 192 ． 168 ． 111 ． 172 ， po rt ： 6380 ， state=online, offset ： 28129 ， Iag=O slavel: ip ： 192 ． 168 ． 111 ． 173 ， po rt ： 6381 ， state=online, offset ： 28129 ， Iag=O master failover state: no- failover master_ replid: 56b837bd409988C209a76ab59fd32147e5e9df55 master_replid2: master_ repl_offset: 28274 second_ repl_offset: _ 1 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 1 127 ． 0 ． 0 ． 七 6379 > shutdown （ 1 ． 05S ）

- 问题思考　![主题图片](../images/c7b66393ec7e950a.png)

  - 两台从机数据是否OK

  - 是否会从剩下的2台机器上选出新的master

  - 之前down机的master机器重启回来，<br>谁将会是新老大？会不会双master冲突？

- 揭晓答案　![主题图片](../images/e3d79dd245308ced.png)

  - 数据OK

    - 两个小问题
      > ![示意图](../images/74f403a9671fbcf1.png)<br>图片文字（OCR）：27 · 0 0 ． 1 ： 6379 > infO replication Error: Serve r closed the connectlon n 0 connec e ） not connected> get kl
      >
      > <br>
      >
      > <br>
      >
      > ![示意图](../images/1d872680882f4077.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6380 > get k2 " V2" E r ro r: Broken pipe " V2"

    - 6380
      > ![示意图](../images/b34856275c48effa.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6380 > get k2 " V2" E r ro r: Broken pipe " V2" 127 ． 0 ． 0 ． 1 ： 6380 > infO replication # Replication slave master host: 192 ． 168 ． 111 ． 173 master_po rt: 6381 master link status: u ma S er_ a S _10_secon s_ago: 0 master_sync_ln_p rog ress: 0 slave read_repl_offset: 181129 slave_ repl_offset: 181129 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: 945e10Ce4149893b324913d0C5286b4937422472 master_ repIid2: 56b837bd409988C209a76ab59fd32147e5e9df55 master_ repl_offset: 181129

    - 6381
      > ![示意图](../images/fbf79804944fc4b6.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6380 > get k2 " V2" r: Broken e not connecte > get 2 " V2" 127 ． 0 ． 0 ． 1 ： 6380 > infO replication # Replication slave master host: 192 ． 168 ． 111 ． 173 master_po rt: 6381 master link_status: up master last iO seconds_ago: 0 master_sync_ln_p rog ress: 0 slave read_repl_offset: 181129 slave_ repl_offset: 181129 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: 945e10Ce4149893b324913d0C5286b4937422472 master_ repIid2: 56b837bd409988C209a76ab59fd32147e5e9df55 master_ repl_offset: 181129

    - 了解 Broken Pipe
      > | 认识broken pipe | pipe是管道的意思，管道里面是数据流，通常是从文件或网络套接字读取的数据。当该管道从另一端突然关闭时，会发生数据突然中断，即是broken，对于socket来说，可能是网络被拔出或另一端的进程崩溃 |
      > | --- | --- |
      > | 解决问题 | 其实当该异常产生的时候，对于服务端来说，并没有多少影响。因为可能是某个客户端突然中止了进程导致了该错误 |
      > | 总结 Broken Pipe | 这个异常是客户端读取超时关闭了连接,这时候服务器端再向客户端已经断开的连接写数据时就发生了broken pipe异常！ |
      > |  |  |
      >
      > ![示意图](../images/a7acb1a5c4cc8841.png)<br>图片文字（OCR）：brOken pi 的 意 思 - 一 从 t （ p 的 些 次 手 来 讲 ， 远 端 已 经 发 沃 FIN 往“生一@羌的 = 雪 玺 避 因 型 一 垦 ！ 一 如 果 你 续 往 管 遜 圭 与 一 第 一 产 你 会 收 到 一 个 沅 端 发 T 号 ， 如 果 你 继 原 里 writ 皂 数 。 操 作 系 统 就 会 给 你 发 详 50 巳 《 的 信 号 。 葑 且 将 e 仃 no 首 roken i e 32 果 你 没 对 S ℃ 剀 PE 进 行 处 理 ， 那 么 程 序 会 中 断 遐 出 · 一 般 情 况 下 ， 可 以 用 ， 99 ！ 跬 虔 5 匹 」 忽 略 这 个 庭 号 、 样 的 话 程 礻 不 会 退 出 。 但 是 “ 会 返 回 一 1 艿 且 将 rno 首 为 Broken pipe 2 ） 。 broken pipe 只 会 比 现 在 往 已 经 关 管 道 藪 据 的 情 况 0 在 收 到 对 纛 的 RST 序 号 后 第 一 次 写 不 会 出 现 broke pipe, 而 是 “ ite 返 回 一 1 。 这 时 候 止 确 的 做 法 应 该 是 不 端 也 close 个 管 。 如 果 继 续 writ 巳 那 么 就 会 出 现 个 却

  - 投票新选

    - sentinel26379.log 
      > ![示意图](../images/f2e8f213e7b6b027.png)<br>图片文字（OCR）：47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 4 47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 4 47 囗 g ： X 47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 7 47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 7 47 囗 g ： X 47 囗 g ： X I I ： 37 ： 51 ． 744 I g 2 ． 15 ． I I I ． 15 47 囗 g ： X I I ： 37 ： 51 ． 745 47 囗 g ： X I I ： 3 7 ： 5 4 ． 5 4 I g 2 ． 15 ． I I I ． 15 47 囗 g ： X 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 14 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 2 4 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 2 4 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 3 囗 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 3 囗 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 日 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 日 7 I I I ： 54 ： 24 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 51 47 囗 g ： X I I ： 4 日 ： 5 5 ． 3 囗 I I 2 ． 15 ． I I I ． 17 3 Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 SentineI ID iS 2s32 囗 〔 囗 d5e 彐 囗 b37 〔 55315s2 囗 al e41 囗 e2 4-mOnltOr I g 2 ． 15 日 ． I I I ． 15 g 3 7 g quorum 2 I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 Sentinel n ew configu ration saved on disk I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 柒 柒 Sentinel n ew configu ration saved on disk +sentinel g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 2 4 f 囗 Sentinel n ew configu ration saved on disk +sentinel sentinel 囗 〔 d55dfb521 f31 bd3 囗 3 彐 afd 囗 gaedbc 〔 34 Sentinel new configuration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g 3 7 g Sentinel n ew configuration saved on disk +nel+-epoch Sentinel n ew configuration saved on disk +vote—for—leader g 囗 bb3177dS7 囗 2 日 772b235 日 444efcd4 囗 7 囗 24 囗 554 1 + 0d0 诩 n I g 2 ． 15 日 ． I I I ． 15 g 3 7 g #quorum 3 / 2 Next failover delay: I will not start a failover before Fri Jul +config-update—from sentinel g 囗 bb3177 7 囗 2 日 772b235 日 444efcd 4 囗 7 囗 2 4 f 囗 +switch-master mymaster I g 2 ． 15 日 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 17 3 3 日 I 2 3 日 囗 2 3 日 I 2 囗 2 2 3 7 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g Sentinel n ew configu ration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 日 囗 3 7 g 3 7 g mymaster mymaster I g 2 ． 15 ． I I I ． 15 2 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g 3 日 I 3 日 I 3 日 I

    - sentinel26380.log 
      > ![示意图](../images/2f6af525f12708dc.png)<br>图片文字（OCR）：4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X [ root@zzyy myredis ] tail 一 f sent I I ： 3 7 ： 4 g ． 7 41 I I ： 3 7 ： 4 g ． 7 41 I I ： 3 7 ： 4 g ． 7 4 2 I I ： 3 7 ： 4 g ． 7 4 4 I I ： 3 7 ： 4 g ． 7 4 4 I I ： 3 7 ： 4 g ． 7 4 I I ： 37 ： 51 ． 43 日 I g 2 ． 15 ． I I I ． 15 I I ： 37 ： 51 ． 44 日 I I ： 3 7 ： 5 4 ． 5 4 I g 2 ． 15 ． I I I ． 15 I I ： 4 日 ： 2 3 ． g 5 I I ： 4 日 ： 2 4 ． 囗 I 囗 I I ： 4 日 ： 2 4 ． 囗 I 囗 I I ： 4 日 ： 2 4 ． 囗 I 囗 I I ： 4 日 ： 2 4 ． 囗 15 I I ： 4 日 ： 2 4 ． 囗 15 I I ： 4 日 ： 2 4 ． 囗 2 g I I ： 4 日 ： 2 4 ． 囗 3 囗 I I ： 4 日 ： 2 4 ． 囗 g 2 I I ： 4 日 ： 2 4 ． 囗 g 3 I I ： 4 日 ： 2 4 ． 14 5 I I ： 4 日 ： 2 4 ． 14 5 I I ： 4 日 ： 2 4 ． 2 3 囗 I I ： 4 日 ： 2 5 ． 15 g I I ： 4 日 ： 2 5 ． 15 g I I ： 4 日 ： 2 5 ． 15 g I I ： 4 日 ： 2 5 ． 2 4 3 I I ： 4 日 ： 2 ． I g 2 Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 Sentinel ID is g 囗 bb3177 7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24f 囗 554 I g 2 ． 15 日 ． I I I ． 15 g 3 7 g quorum 2 4-mOnl 0 maS mymaS I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 Sentinel n ew configu ration saved on disk I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 柒 Sentinel n ew configu ration saved on disk 2s32 囗 〔 f 囗 d5 eSOba7 aI 2 囗 51 e41 囗 e2 Sentinel n ew configu ration saved on disk +sentinel sentinel 囗 〔 d55dfb521 f31 bd3 囗 3 彐 afd 囗 gaedbc 〔 34 Sentinel new configuration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g 3 7 g + 0d0 诩 n I g 2 ． 15 日 ． I I I ． 15 g 3 7 g # quorum 2 / 2 +nel+-epoch +t ry- failover master mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g Sentinel n ew configu ration saved on disk +vote—for—leader g 囗 bb3177dS7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24 囗 554 1 2 3 7 g 2 3 日 I 3 7 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g 花 囗 〔 d55dfb521 f31 bd3 囗 3 fdBOS aedbcc voted for g 囗 bb3177dS7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24 囗 554 1 2s32 囗 〔 f 囗 d5e 彐 囗 ba7 〔 55a15s2 囗 al e41 囗 e2 voted for g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 24f 囗 554 1 +elected- leader master mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g +failover-state—select-slave master mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g +selected-slave slave I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster +failover- state—wait- promotion slave I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster Sentinel n ew configu ration saved on disk +promoted- slave slave I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 7 g reconf— I g 2 ． 15 ． I I I ． 15 g 3 7 g reconf— I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g 一 0d0 诩 n I g 2 ． 15 ． I I I ． 15 g 3 7 g
      >
      > ![示意图](../images/65668ebe6aa40c65.png)<br>图片文字（OCR）：4 7 21 ： X I I ： 4 日 ： 2 ． I g 3 4 7 21 ： X I I ： 4 日 ： 2 ． I g 3 4 7 21 ： X I I ： 4 日 ： 2 ． 2 g 2 4 7 21 ： X I I ： 4 日 ： 2 ． 2 g 3 4 7 21 ： X I I ： 4 日 ： 2 ． 2 g 3 I 2 ． 15 ． I I I ． 17 3 4 7 21 ： X I I ： 4 日 ： 2 ． 2 g 3 I 2 ． 15 ． I I I ． 17 3 4 7 21 ： X I I ： 4 日 ： 2 ． 3 囗 囗 4 7 21 ： X I I ： 4 日 ： 5 ． 3 囗 5 I 2 ． 15 ． I I I ． 17 3 Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster 4-faiIOVer— I g 2 ． 15 ． I I I ． 15 g 3 7 g +switch-master mymaster I g 2 ． 15 日 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 17 3 3 日 I 柒 Sentinel n ew +SdOWn I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g COnfigU I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 日 囗 3 7 g 3 7 g mymaster mymaster mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 7 g 3 日 I 3 日 I 3 日 I

    - sentinel26381.log 
      > ![示意图](../images/ee8d4d666658116a.png)<br>图片文字（OCR）：4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 0 [ root@zzyy myredis ] tail 一 f sentine12a3B1. I I ： 3 7 ： 5 2 ． 51 囗 I I ： 3 7 ： 5 2 ． 51 囗 I I ： 3 7 ： 5 2 ． 51 囗 I I ： 3 7 ： 5 2 ． 513 I I ： 3 7 ： 5 2 ． 513 I I ： 3 7 ： 5 2 ． 515 I I ： 3 7 ： 5 3 ． 4 4 3 I g 2 ． 15 ． I I I ． 15 I I ： 3 7 ： 5 3 ． 7 5 2 I g 2 ． 15 ． I I I ． 15 I I ： 3 7 ： 5 3 ． 7 5 I I ： 4 日 ： 2 3 ． g 囗 囗 I I ： 4 日 ： 2 4 ． 囗 2 4 I I ： 4 日 ： 2 4 ． 囗 2 4 I I ： 4 日 ： 2 4 ． 囗 2 g I I ： 4 日 ： 2 4 ． 囗 2 g I I ： 4 日 ： 2 4 ． g 5 5 I I ： 4 日 ： 2 4 ． g 5 I I I ： 54 ： 24 I I ： 4 日 ： 2 5 ． 2 4 3 I I ： 4 日 ： 2 5 ． 2 4 3 I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 I I ： 4 日 ： 2 5 ． 2 51 I I ： 4 日 ： 5 5 ． 3 囗 3 I 2 ． 15 ． I I I ． 17 3 Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 Sentinel ID is 囗 〔 d55dfb521 f31 bd3 囗 3 彐 af 囗 gaedb 〔 〔 4-mOnl 0 maS mymaS qUOrUm I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 3 日 囗 Sentinel n ew configu ration saved on disk I g 2 ． 15 日 ． I I I ． 17 3 ： 3 日 I I g 2 ． 15 日 ． I I I ． 17 3 3 日 I Sentinel n ew configu ration saved on disk mymaster I g 2 ． 15 ． I I I ． 15 mymaster I g 2 ． 15 ． I I I ． 15 柒 2s32 囗 〔 f 囗 d5 eSOba7 aI 2 囗 51 e41 囗 e2 Sentinel n ew configu ration saved on disk +sentinel sentinel g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 2 4 f 囗 Sentinel new configuration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g 3 7 g Sentinel n ew configuration saved on disk +nel+-epoch Sentinel n ew configu ration saved on disk +vote—for—leader g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 24f 囗 554 1 + 0d0 诩 n I g 2 ． 15 日 ． I I I ． 15 g 3 7 g #quorum 3 / 2 Next failover delay: I will not start a failover before Fri Jul +config-update—from sentinel g 囗 bb3177 7 囗 2 日 772b235 日 444efcd4 囗 7 囗 24 554 +switch-master mymaster I g 2 ． 15 日 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 17 3 3 日 I 2 3 7 g 2 3 日 囗 2 囗 2 2 3 7 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g Sentinel n ew configu ration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 日 囗 3 7 g 3 7 g mymaster mymaster mymaster I g 2 ． 15 ． I I I ． 15 2 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 g 3 日 I 3 日 I 3 日 I

  - 谁是master，限本次案例

    - 6381被选为新master，上位成功
      > ![示意图](../images/dd1910229a7a074b.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > intO replication # Re lication role: master onnected slaves: 1 sIaveO: i = 192 ． 168 ． 111 ． 172 po rt ： 6380 ， state=online, offset ： 654851 ， Iag=1 master failover state: no- failover master_ replid: 945e10Ce4149893b324913d0C5286b4937422472 master_ repIid2: 56b837bd409988C209a76ab59fd32147e5e9df55 master_ repl_offset: 654996 second_ repl_offset: 132659 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 43 repl_backlog_histlen: 654954 127 ． 0 ． 0 ． 1 ： 6381 > set k3 newMaste r6381 OK 127 ． 0 ． 0 ． 1 ： 6381 > get k3 " newMaste r6381 " 127 ． 0 ． 0 ． 七 6381 > infO replication # Re lication role: master connected slaves: 2 sIaveO: ip ： 192 ． 168 ． 111 ． 172 ， po rt ： 6380 ， state=online, offset ： 686590 ， Iag=1 slavel: i = 192 ． 168 ． 111 ． 169 ， po rt ： 6379 ， state=online, offset ： 686735 ， Iag=1
      >
      > ------------------------
      >
      > <br>

    - 以前的6379从master降级变成了slave
      > <br>
      >
      > ![示意图](../images/d18c5476a5ba70af.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > shutdown （ 1 ． 05S ） not connected> quit [ rootazyy myredis] # redis- server /myredis/redis6379. conf [ rootazyy myredis] # redis- cli 一 a 111111 - 6379 USin a assword With 一 u' option on the command line interface may not be safe. Wa rnln 127 ． 0 ． 0 ． 七 6379 > get k3 E r: Ser\Jer connection 3 no connec e > ge nil 127 ． 0 ． 0 ． 七 6379 > get 3 " newMaste r6381 > 1n 0 rep 1Ca 10n # Replication slave master host: 192 ． 168 ． 111 ． 173 master_po rt: 6381 master link status: u master last iO seconds_ago: 1 master_sync_ln_p rog ress: 0 slave read_repl_offset: 664990 slave_ repl_offset: 664990 slave_priority: 100 slave read_only: 1

    - 6380还是slave，只不过换了个新老大6381(6379变6381)，6380还是slave

#### 对比配置文件

- vim sentinel26379.conf

- 老master，vim redis6379.conf

- 新master，vim redis6381.conf

- 结论

  - 文件的内容，在运行期间会被sentinel动态进行更改

  - Master-Slave切换后，master_redis.conf、slave_redis.conf和sentinel.conf的内容都会发生改变，<br>即master_redis.conf中会多一行slaveof的配置，sentinel.conf的监控目标会随之调换

### 其它备注

#### 生产都是不同机房不同服务器，很少出现3个哨兵全挂掉的情况

#### 可以同时监控多个master，一行一个

## 哨兵运行流程和选举原理

### 当一个主从配置中的master失效之后，sentinel可以选举出一个新的master<br>用于自动接替原master的工作，主从配置中的其他redis服务器自动指向新的master同步数据。<br>一般建议sentinel采取奇数台，防止某一台sentinel无法连接到master导致误切换

### 运行流程，故障切换

#### 三个哨兵监控一主二从，正常运行中......
> ![示意图](../images/7b5abe55c938d1c0.png)<br>图片文字（OCR）：Sentine11 CI ient Sentine1 集 群 Sent ine12 Redi s 主 从 复 制 Master Sentine13 S1ave1 Slave2

#### SDown主观下线(Subjectively Down)

- SDOWN(主观不可用)是单个sentinel自己主观上检测到的关于master的状态，从sentinel的角度来看，<br>如果发送了PING心跳后，在一定时间内没有收到合法的回复，就达到了SDOWN的条件。

- sentinel配置文件中的down-after-milliseconds设置了判断主观下线的时间长度

- 说明
  > 所谓主观下线（Subjectively Down， 简称 SDOWN）指的是单个Sentinel实例对服务器做出的下线判断，即单个sentinel认为某个服务下线（有可能是接收不到订阅，之间的网络不通等等原因）。主观下线就是说如果服务器在[sentinel down-after-milliseconds]给定的毫秒数之内没有回应PING命令或者返回一个错误消息， 那么这个Sentinel会主观的(单方面的)认为这个master不可以用了，o(╥﹏╥)o
  >
  > ![示意图](../images/e605f53260cf5cb1.png)<br>图片文字（OCR）：sentinel down- after- milliseconds &lt;master- name> &lt;miIIisecondS> 106 107 # Number Of milliseconds the master （ 0 r any attached replica 0 r sentinel) should 108 # be unreachable （ as in, not acceptable reply tO PING, continuously, for the 109 specified period) in order tO consider it in S_DOWN state （ Subjectively 110 111 # Down) 生 土 配 置 文 件 se i nel.conf 默 认 值 112 13 # Default i s 30 seconds. sentinel down- after- milliseconds mymaster 30000 114 115
  >
  > sentinel down-after-milliseconds &lt;masterName> &lt;timeout>
  >
  > 表示master被当前sentinel实例认定为失效的间隔时间，这个配置其实就是进行主观下线的一个依据
  >
  > master在多长时间内一直没有给Sentine返回有效信息，则认定该master主观下线。也就是说如果多久没联系上redis-servevr，认为这个redis-server进入到失效（SDOWN）状态。

#### ODown客观下线(Objectively Down)

- ODOWN需要一定数量的sentinel，多个哨兵达成一致意见才能认为一个master客观上已经宕掉

- 说明
  > 四个参数含义：
  >
  > masterName是对某个master+slave组合的一个区分标识(一套sentinel可以监听多组master+slave这样的组合)
  >
  > ![示意图](../images/265a7c180e1affd9.png)<br>图片文字（OCR）：sentinel monitor &lt;master- name &lt;iP> redis- port> &lt;quorum> 56 57 58 # Tells Sentinel to monitor this master, and to consider it in 0 DOWN # （ 0bjectively Down) state only if at least &lt;quorum> sentinels agree. 59 # Note that whatever is the 0D0 N quorum, a Sentinel will requi re tO 61 # be elected by the majority Of the known Sentinels in order tO 62 a failover, SO no failover can be performed in minority. 63 # Replicas a re auto- discovered, SO you don' t need tO specify replicas in 65 # any way. Sentinel itself will rewrite this configuration file adding 66 # the replicas using additional configuration options. 67 # AISO note that the configuration file is rewritten when a 68 replica is promoted tO master. 69 70 # # Note: master name should not include special characters 0 r spaces. 71 72 # The valid charset is A- z 0 一 9 and the th ree characters sentinel monitor mymaster 127 ． 0 ． 0 ． 1 6379 2 73
  >
  > **quorum这个参数是进行客观下线的一个依据**，法定人数/法定票数
  >
  > 意思是至少有quorum个sentinel认为这个master有故障才会对这个master进行下线以及故障转移。因为有的时候，某个sentinel节点可能因为自身网络原因导致无法连接master，而此时master并没有出现故障，所以这就需要多个sentinel都一致认为该master有问题，才可以进行下一步操作，这就保证了公平性和高可用。

#### 选举出领导者哨兵(哨兵中选出兵王)
> <br>
>
> ![示意图](../images/2662bf1c5ee39b65.png)<br>图片文字（OCR）：# sentinel monitor &lt;master- name> &lt;iP> < redis- port> &lt;quorum> # （ 0bjectively Down 〕 state only if at least &lt;quorum> sentinels agree. # Note that whatever i s require tO # be elected bv the maioritv Of the known Sentinels in order tO start failover, SO no failover can be performed in minority. # Replicas a re auto- discovered, SO you don' t need tO specify replicas in # any way. Sentinel itself will rewrite this configuration file adding # the replicas using additional configuration options. # AISO note that the configuration file is rewritten when a replica is promoted tO master. # Note: master name should not include special characters 0 r spaces. # The valid charset is A- z 0 一 9 and the th ree characters sentinel monitor mymaster 127 ． 0 ． 0 ． 1 6379 2 # sentinel auth- paSS &lt;master- name> &lt;password>

- 当主节点被判断客观下线以后，各个哨兵节点会进行协商，<br>先选举出一个领导者哨兵节点（兵王）并由该领导者节点，<br>也即被选举出的兵王进行failover（故障迁移）

  - 三哨兵日志文件2次解读分析

    - sentinel26379.log 
      > ![示意图](../images/f2e8f213e7b6b027.png)<br>图片文字（OCR）：47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 4 47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 4 47 囗 g ： X 47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 7 47 囗 g ： X I I ： 3 7 ： 4 5 ． 2 g 7 47 囗 g ： X 47 囗 g ： X I I ： 37 ： 51 ． 744 I g 2 ． 15 ． I I I ． 15 47 囗 g ： X I I ： 37 ： 51 ． 745 47 囗 g ： X I I ： 3 7 ： 5 4 ． 5 4 I g 2 ． 15 ． I I I ． 15 47 囗 g ： X 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 14 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 2 4 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 2 4 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 3 囗 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 3 囗 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 日 47 囗 g ： X I I ： 4 日 ： 2 4 ． 囗 日 7 I I I ： 54 ： 24 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 47 囗 g ： X I I ： 4 日 ： 2 5 ． 2 51 47 囗 g ： X I I ： 4 日 ： 5 5 ． 3 囗 I I 2 ． 15 ． I I I ． 17 3 Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 SentineI ID iS 2s32 囗 〔 囗 d5e 彐 囗 b37 〔 55315s2 囗 al e41 囗 e2 4-mOnltOr I g 2 ． 15 日 ． I I I ． 15 g 3 7 g quorum 2 I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 Sentinel n ew configu ration saved on disk I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 柒 柒 Sentinel n ew configu ration saved on disk +sentinel g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 2 4 f 囗 Sentinel n ew configu ration saved on disk +sentinel sentinel 囗 〔 d55dfb521 f31 bd3 囗 3 彐 afd 囗 gaedbc 〔 34 Sentinel new configuration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g 3 7 g Sentinel n ew configuration saved on disk +nel+-epoch Sentinel n ew configuration saved on disk +vote—for—leader g 囗 bb3177dS7 囗 2 日 772b235 日 444efcd4 囗 7 囗 24 囗 554 1 + 0d0 诩 n I g 2 ． 15 日 ． I I I ． 15 g 3 7 g #quorum 3 / 2 Next failover delay: I will not start a failover before Fri Jul +config-update—from sentinel g 囗 bb3177 7 囗 2 日 772b235 日 444efcd 4 囗 7 囗 2 4 f 囗 +switch-master mymaster I g 2 ． 15 日 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 17 3 3 日 I 2 3 日 囗 2 3 日 I 2 囗 2 2 3 7 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g Sentinel n ew configu ration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 日 囗 3 7 g 3 7 g mymaster mymaster I g 2 ． 15 ． I I I ． 15 2 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g 3 日 I 3 日 I 3 日 I

    - sentinel26380.log 
      > ![示意图](../images/f4bde5648be07d04.png)<br>图片文字（OCR）：4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X 4 7 21 ： X [ root@zzyy myredis ] tail 一 f sent I I ： 3 7 ： 4 g ． 7 41 I I ： 3 7 ： 4 g ． 7 41 I I ： 3 7 ： 4 g ． 7 4 2 I I ： 3 7 ： 4 g ． 7 4 4 I I ： 3 7 ： 4 g ． 7 4 4 I I ： 3 7 ： 4 g ． 7 4 I I ： 37 ： 51 ． 43 日 I g 2 ． 15 ． I I I ． 15 I I ： 37 ： 51 ． 44 日 I I ： 3 7 ： 5 4 ． 5 4 I g 2 ． 15 ． I I I ． 15 I I ： 4 日 ： 2 3 ． g 5 I I ： 4 日 ： 2 4 ． 囗 I 囗 I I ： 4 日 ： 2 4 ． 囗 I 囗 I I ： 4 日 ： 2 4 ． 囗 I 囗 I I ： 4 日 ： 2 4 ． 囗 15 I I ： 4 日 ： 2 4 ． 囗 15 I I ： 4 日 ： 2 4 ． 囗 2 g I I ： 4 日 ： 2 4 ． 囗 3 囗 I I ： 4 日 ： 2 4 ． 囗 g 2 I I ： 4 日 ： 2 4 ． 囗 g 3 I I ： 4 日 ： 2 4 ． 14 5 I I ： 4 日 ： 2 4 ． 14 5 I I ： 4 日 ： 2 4 ． 2 3 囗 I I ： 4 日 ： 2 5 ． 15 g I I ： 4 日 ： 2 5 ． 15 g I I ： 4 日 ： 2 5 ． 15 g I I ： 4 日 ： 2 5 ． 2 4 3 I I ： 4 日 ： 2 ． I g 2 Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 Sentinel ID is g 囗 bb3177 7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24f 囗 554 I g 2 ． 15 日 ． I I I ． 15 g 3 7 g quorum 2 4-mOnl 0 maS mymaS I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 Sentinel n ew configu ration saved on disk I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 柒 Sentinel n ew configu ration saved on disk 2s32 囗 〔 f 囗 d5 eSOba7 aI 2 囗 51 e41 囗 e2 Sentinel n ew configu ration saved on disk +sentinel sentinel 囗 〔 d55dfb521 f31 bd3 囗 3 彐 afd 囗 gaedbc 〔 34 Sentinel new configuration saved on disk +SdOV/n I g 2 ． 15 ． I I I ． 15 g 3 7 g + 0d0 诩 n I g 2 ． 15 日 ． I I I ． 15 g 3 7 g # quorum 2 / 2 +nel+-epoch +try- failover master mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g Sentinel n ew configu ration saved on disk +vote—for—leader g 囗 bb3177dS7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24 囗 554 1 2 3 7 g 2 3 日 I 3 7 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g 花 囗 〔 d55dfb521 f31 bd3 囗 3 fdBOS aedbcc voted for g 囗 bb3177dS7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24 囗 554 1 2s32 囗 〔 f 囗 d5e 彐 囗 b37 〔 55315s2 囗 al e41 囗 e2 voted for g 囗 bb3177dS7 囗 2 日 772b235 日 444ef 〔 d4 囗 7 囗 24f 囗 554 1 maS mymaS +failover-state—select-slave master mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g +selected-slave slave I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster +failover- state—wait- promotion slave I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster Sentinel n ew configu ration saved on disk +promoted- slave slave I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 173 ： 3 日 I I g 2 ． 15 日 ． I I I ． 173 3 日 I mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 7 g reconf— I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 172 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 172 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g 一 0d0 诩 I g 2 ． 15 ． I I I ． 15 g 3 7 g![示意图](../images/dee4a8a29b62211c.png)<br>图片文字（OCR）：4721 ： X 4721 ： X 4721 ： X 2 # 4721 ： X 4721 ： X 4721 ： X 4721 ： X 4721 ： X 0 Jul Jul Jul Jul Jul Jul Jul JuI 2022 2022 2022 2022 2022 2022 2022 2022 11 ： 48 ： 25 11 ： 48 ： 25 11 ： 48 ： 25 11 ： 48 ： 25 11 ： 48 ： 25 11 ： 48 ： 25 11 ： 48 ： 25 11 ： 48 ． 55 ． 2S ． 2S ． 3 囗 +slave— reconf— inprog I S 2 ． 10 ． 111 ． 172 ： 038 囗 132 ． +slave— reconf—done slave 1 S 2 ． 158 ． 111 ． 172 ： 5380 S 2 ． 10 +fallover— end master m ster 1 S2 ． 153 ． 111 ． 10s + S 诩 工 〔 master mymaster 1 S2 ． 153 ． 1 10s +slave slave 1 S 2 ． 108 ． 11 ． 17 2 ： 5380 132 ． 10 ． 111 ． +slave slave 1 S 2 ． 108 ． 11 ． 10 g ： 537s 132 ． 15 ． 111 ． n 〔 10n SaV IS + SdO 汀 》 slave 1 S 2 ． 108 ． 11 ． 10 g ： 537s 132 ． 10 ． 111 ． 172 6380 囵 mymaster 1s2 111 ． 172 038 囗 0 mymaster 158 ． 111 ． 16S 537s ． 111 ． 153 03 7 3 37s 1 2 ． 108 ． 111 ． 5381 72 03 囗 0 mymaster 3 03 7 S 0 ． 111 ． 153 037 S 0 mymaster 132 ． 15 ． 111 132 ． 15 ． 111 132 ． 15 ． 111 132 ． 1 173 173 0 173 03 日 I

    - sentinel26381.log 
      > ![示意图](../images/ee8d4d666658116a.png)<br>图片文字（OCR）：4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 4733 ： X 0 [ root@zzyy myredis ] tail 一 f sentine12a3B1. I I ： 3 7 ： 5 2 ． 51 囗 I I ： 3 7 ： 5 2 ． 51 囗 I I ： 3 7 ： 5 2 ． 51 囗 I I ： 3 7 ： 5 2 ． 513 I I ： 3 7 ： 5 2 ． 513 I I ： 3 7 ： 5 2 ． 515 I I ： 3 7 ： 5 3 ． 4 4 3 I g 2 ． 15 ． I I I ． 15 I I ： 3 7 ： 5 3 ． 7 5 2 I g 2 ． 15 ． I I I ． 15 I I ： 3 7 ： 5 3 ． 7 5 I I ： 4 日 ： 2 3 ． g 囗 囗 I I ： 4 日 ： 2 4 ． 囗 2 4 I I ： 4 日 ： 2 4 ． 囗 2 4 I I ： 4 日 ： 2 4 ． 囗 2 g I I ： 4 日 ： 2 4 ． 囗 2 g I I ： 4 日 ： 2 4 ． g 5 5 I I ： 4 日 ： 2 4 ． g 5 I I I ： 54 ： 24 I I ： 4 日 ： 2 5 ． 2 4 3 I I ： 4 日 ： 2 5 ． 2 4 3 I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 I I ： 4 日 ： 2 5 ． 2 4 3 I 2 ． 15 ． I I I ． 17 3 I I ： 4 日 ： 2 5 ． 2 51 I I ： 4 日 ： 5 5 ． 3 囗 3 I 2 ． 15 ． I I I ． 17 3 Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul Jul 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 2 囗 2 2 Sentinel ID is 囗 〔 d55dfb521 f31 bd3 囗 3 彐 af 囗 gaedb 〔 〔 4-mOnl 0 maS mymaS qUOrUm I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 3 日 囗 Sentinel n ew configu ration saved on disk I g 2 ． 15 日 ． I I I ． 17 3 ： 3 日 I I g 2 ． 15 日 ． I I I ． 17 3 3 日 I Sentinel n ew configu ration saved on disk mymaster I g 2 ． 15 ． I I I ． 15 mymaster I g 2 ． 15 ． I I I ． 15 柒 2s32 囗 〔 f 囗 d5 eSOba7 aI 2 囗 51 e41 囗 e2 Sentinel n ew configu ration saved on disk +sentinel sentinel g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 2 4 f 囗 Sentinel new configuration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g 3 7 g Sentinel n ew configuration saved on disk +nel+-epoch Sentinel n ew configu ration saved on disk +vote—for—leader g 囗 bb3177dS7 囗 2 日 772b235 日 444 efcd 4 囗 7 囗 24f 囗 554 1 + 0d0 诩 n I g 2 ． 15 日 ． I I I ． 15 g 3 7 g #quorum 3 / 2 Next failover delay: I will not start a failover before Fri Jul +config-update—from sentinel g 囗 bb3177 7 囗 2 日 772b235 日 444efcd4 囗 7 囗 24 554 +switch-master mymaster I g 2 ． 15 日 ． I I I ． 15 g 3 7 g I g 2 ． 15 ． I I I ． 17 3 3 日 I 2 3 7 g 2 3 日 囗 2 囗 2 2 3 7 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g mymaster I g 2 ． 15 ． I I I ． 15 g 3 7 g I g 2 ． 15 日 ． I I I ． 17 2 ： 3 日 囗 I g 2 ． 15 日 ． I I I ． 17 2 I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g Sentinel n ew configu ration saved on disk +SdOWn I g 2 ． 15 ． I I I ． 15 g ： 3 7 g I g 2 ． 15 ． I I I ． 15 g 3 日 囗 3 7 g 3 7 g mymaster mymaster mymaster I g 2 ． 15 ． I I I ． 15 2 3 日 囗 mymaster I g 2 ． 15 ． I I I ． 15 g 3 日 I 3 日 I 3 日 I

- 哨兵领导者，兵王如何选出来的？

  - Raft算法
    > ![示意图](../images/511bc7181614a222.png)<br>图片文字（OCR）：Sentinel 1 Sentinel 2 Sentinel 3 收 到 2 ： S “ 副 2 、 收 到 1 地 ： 'ti 仳 0 收 到 0 票 选 举 senti 《 1 举 sent 《 《 1 选 举 5 “ ti 《 1
    >
    > 监视该主节点的所有哨兵都有可能被选为领导者，选举使用的算法是Raft算法；Raft算法的基本思路**是先到先得**：
    >
    > 即在一轮选举中，哨兵A向B发送成为领导者的申请，如果B没有同意过其他哨兵，则会同意A成为领导者

#### 由兵王开始推动故障切换流程并选出一个新master

- 3步骤

  - 新主登基

    - 某个Slave被选中成为新Master

    - 选出新master的规则，剩余slave节点健康前提下
      > ![示意图](../images/122414da4d0d2016.png)<br>图片文字（OCR）：priority 高 new master 样 replication offset 大 new master 样 Run ID 最 new master

      - redis.conf文件中，优先级slave-priority或者replica-priority最高的从节点(数字越小优先级越高 )
        > <br>
        >
        > ![示意图](../images/930d43a9ed995317.png)<br>图片文字（OCR）：# The replica priority is an integer number published by Redis in the INFO # output. lt is used by Redis Sentinel in order tO select a replica tO promote # intO a master if the master is no longer working correctly. # A replica with a IOW priority number is considered better for promotion, SO # for instance if there a re three replicas with priority 10 ， 100 ， 25 Sentinel # will pick the one with priority 10 ， that is the lowest. # However a special priority Of 0 marks the replica as not able tO perform the role Of master, SO a replica with priority Of 0 will never be selected by # Redis Sentinel for promotion. # By default the priority is 100 ． replica- priority 100

      - 复制偏移位置offset最大的从节点

      - 最小Run ID的从节点

        - 字典顺序，ASCII码

  - 群臣俯首

    - 一朝天子一朝臣，换个码头重新拜

    - 执行slaveof no one命令让选出来的从节点成为新的主节点，并通过slaveof命令让其他节点成为其从节点

    - Sentinel leader会对选举出的新master执行slaveof no one操作，将其提升为master节点

    - Sentinel leader向其它slave发送命令，让剩余的slave成为新的master节点的slave

  - 旧主拜服

    - 老master回来也认怂

    - 将之前已下线的老master设置为新选出的新master的从节点，当老master重新上线后，它会成为新master的从节点

    - Sentinel leader会让原来的master降级为slave并恢复正常工作。

- 小总结
  > ![示意图](../images/9cce7e4ee260447b.png)<br>图片文字（OCR）：R dis 圭 从 扁 过 辶 一 ． 》 故 障 恢 复 新 主 登 基 从 下 线 主 服 务 的 所 有 从 服 务 里 面 挑 选 一 个 从 服 务 ， 将 其 转 成 主 服 务 选 择 条 件 依 次 为 ： 1 、 选 择 优 先 级 靠 前 的 2 、 选 择 偏 移 量 最 大 的 3 、 选 择 runid 最 小 的 从 服 务 群 仆 俯 首 挑 选 出 新 的 主 服 务 之 后 ， sentinel 向 原 主 服 务 从 服 务 发 送 slaveof 新 主 服 务 的 命 令 ， 复 制 新 master 旧 主 俯 首 当 已 下 线 的 服 务 重 新 线 时 ， sentinel 会 向 其 发 送 \ 吧 of 命 令 ， 让 其 成 为 新 主 的 从 优 先 级 在 redis.conf 中 slave-priority 100 偏 移 量 是 指 获 得 原 主 数 据 最 多 的 每 个 redis 实 例 启 动 后 都 会 随 机 生 成 一 个 40 位 的 runid

  - 上述的failover操作均由sentinel自己独自完成，完全无需人工干预。

## 哨兵使用建议

### 哨兵节点的数量应为多个，哨兵本身应该集群，保证高可用

### 哨兵节点的数量应该是奇数

### 各个哨兵节点的配置应一致

### 如果哨兵节点部署在Docker等容器里面，尤其要注意端口的正确映射

### 哨兵集群+主从复制，并不能保证数据零丢失

#### 承上启下引出集群

