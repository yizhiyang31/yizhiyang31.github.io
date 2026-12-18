# Redis复制(replica)

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis复制(replica)

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### 官网地址
> ![示意图](../images/222193ea22365325.png)<br>图片文字（OCR）：redis )CLJMENTATION )OUt 2tting started ientS rarles ℃ 》 5 GET STARTED 丷 DOCS COMMANDS RESOURCES COMMUNITY Download Redis replication HOW Redis SL 」 pports high evailability 引 记 failover with 庵 0 ℃ et ℃ 0 At the base 0f Redis replication (excluding the high avai lability featL 」 res provided as a n additional layer by Redis CIL 」 ster or Redis Sentinel) there is a leader f 引 w 引 ． (master-replica) replication that iS simple tO u S e and configure. lt a110WS replica Red iS i nstances tO be exact copies Of master instances. The replica Will aL 」 tomatically reconnect tO the master every time the link brea kS, and Will attempt tO be a n exact copy Of it regardless Of What ha ppens tO the master.
>
> ![示意图](../images/a8f6f621a399c12a.png)<br>图片文字（OCR）：HA Database 0 0 Seeondary Maih replieation

#### https://redis.io/docs/management/replication/

### 一句话

#### 就是主从复制，master以写为主，Slave以读为主

#### 当master数据变化的时候，自动将新的数据异步同步到其它slave数据库

## 能干嘛

### 读写分离

### 容灾恢复

### 数据备份

### 水平扩容支撑高并发

## 怎么玩

### 配从(库)不配主(库)

### 权限细节，重要

#### master如果配置了requirepass参数，需要密码登陆

#### 那么slave就要配置masterauth来设置校验密码，<br>否则的话master会拒绝slave的访问请求
> ![示意图](../images/e97652ac2c444946.png)<br>图片文字（OCR）：530 531 532 533 535 536 # If the master is password protected （ using the " requirepass" configuration # directive below) it is possible tO tell the replica tO authenticate before # starting the replication synchronization process, otherwise the master will refuse the replica request. masterauth &lt;master- password> masterauth 111111

### 基本操作命令

#### info replication

- 可以查看复制节点的主从关系和配置信息

#### replicaof 主库IP 主库端口

- 一般写入进redis.conf配置文件内

#### slaveof 主库IP 主库端口

- 每次与master断开之后，都需要重新连接，除非你配置进redis.conf文件

- 在运行期间修改slave节点的信息，如果该数据库已经是某个主数据库的从数据库，<br>那么会停止和原主数据库的同步关系转而和新的主数据库同步，重新拜码头

#### slaveof no one

- 使当前数据库停止与其他数据库的同步，转成主数据库，自立为王

## 案例演示

### 架构说明

#### 一个Master两个Slave
> ![示意图](../images/c78615373bbbd4b8.png)<br>图片文字（OCR）：192 ． 168 的 1t169 master 637g redis 192068 111 ． 172 slave 6380 redis redis 1g2 1 111 ． 173 slave 6381

- 3台虚机，每台都安装redis

#### 拷贝多个redis.conf文件

- redis6379.conf

- redis6380.conf

- redis6381.conf

### 小口诀

#### 三边网络相互ping通且注意防火墙配置

#### 三大命令

- 主从复制

  - replicaof 主库IP 主库端口

  - 配从(库)不配主(库)

- 改换门庭

  - slaveof 新主库IP 新主库端口

- 自立为王

  - slaveof no one

### 修改配置文件细节操作

#### redis6379.conf为例，步骤

- 开启daemonize yes
  > ![示意图](../images/d6d8591a410a785a.png)<br>图片文字（OCR）：305 306 # By default Redis does not run a S a daemon. Use ' yes' if you need it. 307 # NOte that Redis will write a pid file in /var/run/redis. pid when daemonized. 308 # When Redis i s supervised by upstart 0 r systemd, this parameter has no impact. 309 aemonlze ye S

- 注释掉bind 127.0.0.1
  > ![示意图](../images/e2eadc7720e91812.png)<br>图片文字（OCR）：84 # You will alSO need tO set a password unless you explicitly disable protected 85 # mode. 87 # bind 127 ． 0 ． 0 ． 1 -

- protected-mode no
  > ![示意图](../images/95e1e9d966629be2.png)<br>图片文字（OCR）：108 # By default protected mode is enabled. You should disable it only if 109 # you a re sure you want clients from other hosts tO connect tO Redis tication iS configured. 111 protected- mode no

- 指定端口
  > ![示意图](../images/2b2962e30cbda222.png)<br>图片文字（OCR）：136 # Accept connections on the specified port, default is 6379 （ IANA # 815344 ） 137 # If port 0 is specified Redis will not listen on a TCP socket. 138 port 6379

- 指定当前工作目录，dir
  > ![示意图](../images/bc340a0406c6f6ab.png)<br>图片文字（OCR）：504 # NOte that you must specify a directory he re, not a file name. umpfiles 506 dir m redis 507

- pid文件名字,pidfile
  > ![示意图](../images/b0c417a8a3b13f89.png)<br>图片文字（OCR）：339 # Note that on modern Linux systems "/run/redis. pid" is mo re conforming 340 # and should be used instead. 341 1 1 e /var/run/re 1 S 一 6379 ． 1 342

- log文件名字,logfile
  > ![示意图](../images/eda11003b9335f46.png)<br>图片文字（OCR）：350 # Specify the log file name. AISO the empty string can be used tO force 351 # Redis tO log on the standard output. NOte that if you use standard 352 # output for logging but daemonize, logs will be sent tO /dev/null 353 354 logfile " /my redis/6379. log" 355

- requirepass
  > ![示意图](../images/def506f4c839a9b5.png)<br>图片文字（OCR）：1005 # The requi repass is not compatible with aclfile option and the ACL LOAD 1006 # command, these WiII cause requi repass tO be ignored. 1007 # 1008 requl repass 111111

- dump.rdb名字
  > ![示意图](../images/34671ba966c34df9.png)<br>图片文字（OCR）：481 # The filename where tO dump the DB 482 dbfilename dump6379. rdb

- aof文件,appendfilename
  > ![示意图](../images/beedb8d457f9af1d.png)<br>图片文字（OCR）：1349 1350 1351 1352 1353 # Please check https: //redis. io/topics/persistence for mo re information. äppendonly yes # The base name Of the append only file.
  >
  > 本步骤可选，非必须
  >
  > ![示意图](../images/747306f3f0a2d137.png)<br>图片文字（OCR）：1377 1378 appen 1 ename "appen on y. ao 1380 # FO r convenience, Redis stores all persistent append- only files in a dedicated # directory. The name Of the directory is determined by the appenddirname 1381 # configuration parameter. 1382 1383 1384 appenddirname "appendonlydir" 1385

- 从机访问主机的通行密码masterauth，必须
  > ![示意图](../images/26ec775558e26ba0.png)<br>图片文字（OCR）：526 # # replicaof &lt;masterip> &lt;masterpor > 527 replicaof 192 ． 168 ． 111 ． 183 6379 528 530 # If the master is password protected （ using the " requirepass" configuration # directive below) it is possible tO tell the replica tO authenticate before 531 # starting the replication synchronization process, otherwise the master will 532 # refuse the replica request. 533 # masterauth &lt;master- password> 535 masterauth " 111111 " 536 537

  - 从机需要配置，主机不用

### 常用3招

#### 一主二仆

- 方案1：配置文件固定写死

  - 配置文件执行

    - replicaof 主库IP 主库端口

  - 配从(库)不配主(库)

    - 配置从机6380
      > <br>
      >
      > ![示意图](../images/0c435ac75ebcb435.png)<br>图片文字（OCR）：replicaof &lt;masterip> &lt;masterport> 527 replicaof 192 ． 168 ． 111 ． 169 6379 528 529 # If the master is password protected （ using the " requirepass" configuration 530 # directive below) it is possible tO tell the replica tO authenticate before 531 starting the replication synchronization process, otherwise the master will 532 refuse the replica request. 533 534 # masterauth &lt;master- password> 535 masterauth 111111 536 537

    - 配置从机6381
      > <br>
      >
      > ![示意图](../images/9893998866ad7214.png)<br>图片文字（OCR）：replicaof &lt;masterip> &lt;masterport> 527 replicaof 192 ． 168 ． 111 ． 169 6379 528 529 # If the master is password protected （ using the " requirepass" configuration 530 # directive below) it is possible tO tell the replica tO authenticate before 531 starting the replication synchronization process, otherwise the master will 532 refuse the replica request. 533 534 # masterauth &lt;master- password> 535 masterauth 111111 536

  - 先master后两台slave依次启动
    > ![示意图](../images/4c7c19f1ff143692.png)<br>图片文字（OCR）：redis- server /myredis/redis6379. conf [ rootazyy redis- cli 一 a 111111 [ rootazyy Warn1ng: US1ng a passwor W1t 127 ． 0 ． 0 ． 七 6379 > keys * 1 ） " k1" 一 u' optlon on the command line interface may not be safe.
    >
    > ![示意图](../images/097c473ca91dec57.png)<br>图片文字（OCR）：Wa rnlng: 127 ． 0 ． 0 ． 1 ） " k1" 127 ． 0 ． 0 ． [ rootazyy myredis] # re 1 S- server /my re 1 S/ re 1 S6380 ． COn [ rootazyy myredis] # redis- cli 一 a 127 ． 0 ． 0 ． 七 6380 > 127 ． 0 ． 0 ． 1 ： 6380 > US1ng a passwor W1t 七 6380 > keys * 1 ： 6380 > get k1 111111 _ 6380 一 u' optlon on t e command line interface may not be safe.
    >
    > ![示意图](../images/10bde2fd87d48d14.png)<br>图片文字（OCR）：[ rootazyy myredis] # redis- server /myredis/redis6381. conf [ rootazyy myredis] # redis- cli 一 a 111111 _ 6381 一 u' optlon on t e command line interface may not be safe. Warn1ng: US1ng a passwor W1t 127 ． 0 ． 0 ． 七 6381 > 127 ． 0 ． 0 ． 七 6381 > keys * 1 ） " k1" 127 ． 0 ． 0 ． 1 ： 6381 > get k1

  - 主从关系查看

    - 日志

      - 主机日志
        > vim 6379.log
        >
        > ![示意图](../images/f2c3ea4bca8759c1.png)<br>图片文字（OCR）：4123 ： 凹 01 JuI 1 七 02 ： 13 ． 715 4123 ： 凹 01 JuI 1 七 02 ： 13 ． 715 4123 ： 凹 01 JuI 1 七 02 ： 13 ． 715 4123 ： 凹 01 JuI 1 七 02 ： 18 ． 291 4123 ： 凹 01 JuI 1 七 02 ： 18 ． 291 01 Jul 4135 ： C 4123 ： 凹 01 JuI 1 七 02 ： 18 ． 302 4123 ： 凹 01 JuI 4123 ： 凹 01 JuI 2022 2022 2022 2022 2022 2022 2022 2022 2022 Full resync requested by replica 192 ． 168 ． 111 ． 172 ： 6380 Replication backlog created, my new replication IDs a re Delay next BGSAVE for diskless SYNC Starting BGSAVE for SYNC with target: replicas sockets Background RDB transfer started by pid 4135 Fork Co for RDB: current 0 MB, peak 0 MB, average 0 MB ' 56b837bd409988C209a76ab59fd32147e5e9df55 ' 1 七 02 ： 18 ． 1 七 02 ： 18 ． 1 七 02 ： 18 ． 301 303 303 from slave to enable 4123 ： 凹 01 JuI 2022 1 七 02 ： 18 ． 303 4123 ： 凹 01 JuI 2022 1 七 02 ： 31 ． 881 4123 ： 凹 01 JuI 2022 1 七 02 ： 31 ． 881 4123 ： 凹 01 JuI 2022 1 七 02 ： 31 ． 881 4123 ： 凹 01 JuI 2022 1 七 02 ： 36 ． 631 4123 ： 凹 01 JuI 2022 1 七 02 ： 36 ． 632 4144 ： C 01 JuI 2022 1 七 02 ： 36 ． 636 4123 ： 凹 01 JuI 2022 1 七 02 ： 36 ． 636 4123 ： 凹 01 JuI 2022 1 七 02 ： 36 ． 650 4123 ： 凹 01 JuI 2022 1 七 02 ： 36 ． 650 from slave to enable 123 ： 凹 01 JuI 2022 11 ． · 02 ： 36 ． 650 # Diskless rdb transfer, done reading from pipe, 1 replicas still up. Background RDB transfer terminated with success St reamed RDB transfer with replica 192 ． 168 ． 111 ． 172 ： 6380 succeeded （ socket) 生 Synchronization with replica 192 ． 168 ． 111 ． 172 ： 6380 succeeded ep 1Ca a S S 0 r SynC ronlza 10n Full resync requested by replica 192 ． 168 ． 111 ． 173 ： 6381 Delay next BGSAVE for diskless SYNC Starting BGSAVE for SYNC with target: replicas sockets Background RDB transfer started by pid 4144 Fork Co for RDB: current 0 MB, peak 0 MB, average 0 MB # Diskless rdb transfer, done reading from pipe, 1 replicas still up. Background RDB transfer terminated with success Streamed RDB transfer with replica 192 ． 168 ． 111 ． 173 ： 6381 succeeded （ socket) 生 Synchronization with replica 192 ． 168 ． 111 ． 173 ： 6381 succeeded Waiting for REPLCON F ACK Waiting for REPLCON F ACK 31 ， 1 底 端

      - 备机日志
        > ![示意图](../images/faeaeea9be223dc7.png)<br>图片文字（OCR）：4562 ： S e able 4562 ： S 4562 ： S 4562 ： S 4562 ： S 4562 ： S 4562 ： S 4562 ： S 4562 ： S 4562 ： S 0 [ rootazyy myredis] # tail 一 f 6380 ． log 16 ： 42 ： 24 ． 712 16 ： 42 ： 24 ． 712 16 ： 42 ： 24 ． 712 16 ： 42 ： 24 ． 712 16 ： 42 ： 24 ． 713 16 ： 42 ： 24 ． 714 16 ： 42 ： 24 ． 714 16 ： 42 ： 24 ． 714 16 ： 42 ： 24 ． 715 27 tO 27 27 27 27 27 27 27 27 27 Jun 2022 16 ： synch ronize Jun Jun Jun Jun Jun Jun Jun Jun Jun 2022 2022 2022 2022 2022 2022 2022 2022 2022 42 ： 24 ． 712 * Before turning intO a replica, using my OWn master parameters tO synthesize a cached master: with the new master with just a partial transfer. Connect1n to MASTER 192 ． 168 ． 111 ． 169 ： 6379 SynC S a r e Non blocking connect for SYNC fi red the event. * Master replied to PING, replication can continue. 生 e3875d71fb201d2824474ad6167bf1CaC9 ： 16545 ） 。 SuccessfuI artial re S nchronization With master. # Master rep 1cat10n ID C ange tO a3ac91 28a a 1245d44728b44e105C7d7fe81be * MASTER < 一 > REPLICA sync: Master accepted a Partial Resynchronization. ![示意图](../images/741186155dd8e622.png)<br>图片文字（OCR）：[ rootazyy myredis] tail 一 f 6381 ． IO 4555 ： S e able 4555 ： S 4555 ： S 4555 ： S 4555 ： S 4555 ： S 4555 ： S 4555 ： S 4555 ： S 4555 ： S 0 27 tO 27 27 27 27 27 27 27 27 27 Jun 2022 1 synch ronize e 0 re turning intO a replica, using my OWn master parameters tO synthesize a cached master: with the new master with just a partial transfer. Jun Jun Jun Jun Jun Jun Jun Jun Jun 2022 2022 2022 2022 2022 2022 2022 2022 2022 16 ： 44 ： 40 ． 791 16 ： 44 ： 40 ． 791 16 ： 44 ： 40 ． 791 16 ： 44 ： 40 ． 792 16 ： 44 ： 40 ． 792 16 ： 44 ： 40 ． 793 16 ： 44 ： 40 ． 793 16 ： 44 ： 40 ． 793 16 ： 44 ： 40 ． 793 Read tO acce connections Connect1n to MASTER 192 ． 168 ． 111 ． 169 ： 6379 * MASTER < 一 > REPLICA sync starte Non blocking connect for SYNC fi red the event. * Master replied to PING, replication can continue. SuccessfuI artial re S nchronization With master. a S e r rep 1Ca 10n C ange 0 a aC 75d71fb201d2824474ad6167bf1CaC9 ： 16545 ） 。 728b44e105C7d7fe81be * MASTER < 一 > REPLICA sync: Master accepted a Partial Resynchronization.

    - 命令

      - info replication命令查看 
        > ![示意图](../images/04de09382c3698b1.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > infO replication Replication role: master connected slaves: 2 sIaveO: ip ： 192 ． 168 ． 111 ． 172 ， po rt ： 6380 ， tate=online, offset ： 17373 ， Iag=O slavel: ip ： 192 ． 168 ． 111 ． 173 ， po rt ： 6381 ， tate=online, offset ： 17373 ， Iag=O master_ replid: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repIid2: CCf99Ce3875d71fb201d2824474ad6167bf1CaC9 master_ repl_offset: 17373 second_ repl_offset: 16545 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 16545 repl_backlog_histlen: 829 0 127 ． 0 ． 0 ． 七 6379 >
        >
        > ![示意图](../images/87ed00623555640b.png)<br>图片文字（OCR）：27 ． 0 ． 0 ． 七 6380 > 1n 0 rep 1cat10n Replication slave aster host: 192 ． 168 ． 111 ． 169 aster ort: 6379 ma S er_ 1n _S a us: up master last iO seconds_ago: 8 master_sync_ln_p rog ress: 0 slave read_repl_offset: 17429 slave_ repl_offset: 17429 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repIid2: CCf99Ce3875d71fb201d2824474ad6167bf1CaC9 master_ repl_offset: 17429 second_ repl_offset: 16545 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 16545 repl_backlog_histlen: 885 127 ． 0 ． 0 ． 七 6380 >![示意图](../images/0895090695669505.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > infO replication Replication slave master host: 192 ． 168 ． 111 ． 169 master ort: 6379 master 1n _status: up master last iO seconds_ago: 1 master_sync_ln_p rog ress: 0 slave read_repl_offset: 17485 slave_ repl_offset: 17485 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repIid2: CCf99Ce3875d71fb201d2824474ad6167bf1CaC9 master_ repl_offset: 17485 second_ repl_offset: 16545 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 16545 repl_backlog_histlen: 941 127 ． 0 ． 0 ． 七 6381 >

- 主从问题演示

  - 从机可以执行写命令吗？ 
    > <br>
    >
    > <br>
    >
    > ![示意图](../images/b1dd6436aba94490.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > set k5 V555 (error 〕 READONLY You can' t write a ainst a read onl re lica.

  - 从机切入点问题
    > slave是从头开始复制还是从切入点开始复制?
    >
    > master启动，写到k3
    >
    > slave1跟着master同时启动，跟着写到k3
    >
    > slave2写到k3后才启动，那之前的是否也可以复制？
    >
    > | Y，首次一锅端，后续跟随，master写，slave跟 |
    > | --- |

  - 主机shutdown后，从机会上位吗？
    > 主机shutdown后情况如何？从机是上位还是原地待命
    >
    > | 从机不动，原地待命，从机数据可以正常使用；等待主机重启动归来 |
    > | --- |
    >
    > ![示意图](../images/84ef4137a0bda108.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > 1n 0 rep 1Ca 10n # Replication role: master connected slaves: 2 S aveO: IP ： 192 ． 168 ． 111 ． 172 ， po rt ： 6380 ， state=online, offset ： 18751 ， Iag=1 slavel: ip ： 192 ． 168 ． 111 ． 173 ， po rt ： 6381 ， state=online, offset ： 18751 ， Iag=1 master failover state: no- failover master_ replid: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repIid2: CCf99Ce3875d71fb201d2824474ad6167bf1CaC9 master_ repl_offset: 18751 second_ repl_offset: 16545 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 16545 127 ． 0 ． 0 ． 七 6379 > SHUTDOWN [ rootazyy myredis] #
    >
    > ![示意图](../images/73c501763253a838.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6380 > 1n 0 rep 1cat10n Replication slave master host: 192 ． 168 ． 111 ． 169 ma S er_por ： 6379 master link status: down master ast_10 secon s_ago: 一 1 master_sync_ln_p rog ress: 0 slave read_repl_offset: 18765 slave_ repl_offset: 18765 master down since seconds: 27 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repIid2: CCf99Ce3875d71fb201d2824474ad6167bf1CaC9 master_ repl_offset: 18765 second_ repl_offset: 16545 repl_backlog_ actlve: 1 repl_backlog_ slze: 1048576 repl_backlog_fi rst_byte_offset: 16545 repl backloq histlen: 2221![示意图](../images/64372615d0c5e5d4.png)<br>图片文字（OCR）：27 ． 0 ． 0 ． 七 6381 > infO replication Replication slave aster host: 192 ． 168 ． 111 ． 169 aster_po rt: 6379 aster link status: down ma S er_ a S _10_secon s_ago: 一 1 master_sync_ln_p rog ress: 0 slave read_repl_offset: 18765 slave_ repl_offset: 18765 master down since seconds: 203 slave_priority: 100 slave read_only: 1 replica announced: 1 connected slaves: 0 master failover state: no- failover master_ replid: a3aC91b28afad1245d44728b44e105C7d7fe81be master_replid2: master_ repl_offset: 18765 second_ repl_offset: _ 1 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 18444 repl_backlog_histlen: 322

  - 主机shutdown后，重启后主从关系还在吗？从机还能否顺利复制？
    > 青山依旧在
    >
    > ![示意图](../images/6ef9b9d9e453c6c2.png)<br>图片文字（OCR）：0 ． 0 ． 1 ： 6379 > keys * 127 ． " k4" 1 ） " k3" 2 ） " k1" 3 ） 127 ． 0 ． 0 ． 七 6379 > set k5 V5 > 1n 0 rep 1cat10n role: master connected slaves: 2 sIaveO: ip ： 192 ． 168 ． 111 ． 173 ， 0 rt ： 6381 ， state=online, offset ： 18831 ， Iag=O slavel: i = 192 ． 168 ． 111 ． 172 0 rt ： 6380 ， state=online, offset ： 18831 ， Iag=1 master failover state: no- failover master_ replid: f3e261C5Cea5e1880293963ed5870f987Ce6157b master_ repIid2: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repl_offset: 18831 second_ repl_offset: 18766 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 18766 repl_backlog_histlen: 66 127 ． 0 ． 0 ． 七 6379 >
    >
    > ![示意图](../images/61bef488069320fe.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6380 > infO replication # Replication slave master host: 192 ． 168 ． 111 ． 169 master link_status: up![示意图](../images/e7d57aa11c56201e.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6381 > get k5 27 ． 0 ． 0 ． 七 6381 > infO replication slave ort: 6379 master master master ma S e r master host: 192 ． 168 ． 111 ． 169 link status: up 10_secon s_ago: 5 a S 1n progress:O SynC

  - 某台从机down后，master继续，从机重启后它能跟上大部队吗？

- 方案2：命令操作手动指定

  - 从机停机去掉配置文件中的配置项，<br>3台目前都是主机状态，各不从属
    > ![示意图](../images/aff316bb2681e751.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > infO replication # Replication master connected 0 ma S e r a1 over S a e: no- a1 over master_ replid: f3e261C5Cea5e1880293963ed5870f987Ce6157b master_ repIid2: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repl_offset: 24557 second_ repl_offset: 18766 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 18766 repl_backlog_histlen: 5792 0 127 ． 0 ． 0 ． 七 6379 >

  - 3台master
    > ![示意图](../images/aff316bb2681e751.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > infO replication # Replication master connected 0 ma S e r a1 over S a e: no- a1 over master_ replid: f3e261C5Cea5e1880293963ed5870f987Ce6157b master_ repIid2: a3aC91b28afad1245d44728b44e105C7d7fe81be master_ repl_offset: 24557 second_ repl_offset: 18766 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 18766 repl_backlog_histlen: 5792 0 127 ． 0 ． 0 ． 七 6379 >
    >
    > ![示意图](../images/0b5bba367722f274.png)<br>图片文字（OCR）：[ rootazyy myredis] # vim redi S6380 ． conf [ rootazyy myredis] # redis- server /my redis/ redis6380. conf [ rootazyy myredis] # redis- cli 一 a 111111 一 p 6380 Warning: Using a password with 一 u' option on the command 127 ． 0 ． 0 ． 七 6380 > 127 ． 0 ． 0 ． 七 6380 > infO replication # Replication role: master connected 0 ma S e r a1 over S a e: no- a1 over master_ replid: 3d6C4f6e71f66f4f386de729eb8357fd806b7655 master_ repIid2: f3e261C5Cea5e1880293963ed5870f987Ce6157b master_ repl_offset: 24445 second_ repl_offset: 24446 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 24446 repl_backlog_histlen: 0 0 127 ． 0 ． 0 ． 七 6380 >![示意图](../images/7877af8c5e0bd72e.png)<br>图片文字（OCR）：[ rootazyy myredis] # redis- server /m [ rootazyy myredis] # redis- cli 一 a 11 Warning: Using a password with 127 ． 0 ． 0 ． 七 6381 > 127 ． 0 ． 0 ． 1 ： 6381 > infO replication # Replication role: master connected 0 ma S e r a1 over S a e: no- a1 over redis/ redi S6381 ． conf 11 _ p 6381 一 u' option on the command r master_ replid: 7b46ff931feb2a816Ca96e9498626772fdbedb5C master_ repIid2: f3e261C5Cea5e1880293963ed5870f987Ce6157b master_ repl_offset: 24557 second_ repl_offset: 24558 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 24558 repl_backlog_histlen: 0 0 127 ． 0 ． 0 ． 七 6381 >

  - 预设的从机上执行命令

    - slaveof 主库IP 主库端口

    - 效果
      > ![示意图](../images/db298584773ea558.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 6380 > SLAVEOF 192 ． 168 ． 111 ． 169 6379 OK 127 ． 0 ． 0 ． 1 ： 6380 > 生 0 ． 0 ． 1 ： 6380 > infO replication 127 slave master host: 192 ． 168 ． 111 ． 169 master_port ： 6379 master link status: u
      >
      > <br>
      >
      > <br>
      >
      > ![示意图](../images/ecc829748e64b6d3.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6381 > infO replication Replication slave master master master master master OSt: 192 ． 168 ． 111 ． 169 _port. · 6379 link status: up last _io_seconds_ago: 1 _sync_ln_p rogress: 0

  - 用命令使用的话，2台从机重启后，关系还在吗？
    > ![示意图](../images/ebcb00b4d108b17d.png)<br>图片文字（OCR）：[ rootazyy myredis] # [ rootazyy myredis] # 27 ． 0 ． 0 ． 七 6380 > infO Replication role: master redis- server redis- CIi 一 a replication /myredis/ redis6380. conf 111111 _ p 6380 一 u' option on the command line interface may not be safe. master failover state: no- failover master_ replid: dd6501f0a4789aCOC6616b4ba91a95ea2313194e master_ repIid2: f3e261C5Cea5e1880293963ed5870f987Ce6157b master_ repl_offset: 24823 second_ repl_offset: 24824 repl_backlog_active: 1 repl_backlog_size: 1048576 repl_backlog_fi rst_byte_offset: 24824 re I backlo histlen: 0 127 ． 0 ． 0 ． 七 6380 > set k1 6380 OK 127 ． 0 ． 0 ． 1 ： 6380 > get k1 " 6380 "

- 配置 VS 命令的区别，当堂试验讲解

  - 配置，持久稳定

  - 命令，当次生效

#### 薪火相传

- 上一个slave可以是下一个slave的master，slave同样可以接收其他<br>slaves的连接和同步请求，那么该slave作为了链条中下一个的master,<br>可以有效减轻主master的写压力

- 中途变更转向:会清除之前的数据，重新建立拷贝最新的

- slaveof 新主库IP 新主库端口

#### 反客为主

- SLAVEOF no one

  - 使当前数据库停止与其他数据库的同步，转成主数据库

## 复制原理和工作流程

### slave启动，同步初请

#### slave启动成功连接到master后会发送一个sync命令

#### slave首次全新连接master,一次完全同步（全量复制)将被自动执行，slave自身原有数据会被master数据覆盖清除

### 首次连接，全量复制

#### master节点收到sync命令后会开始在后台保存快照(即RDB持久化，主从复制时会触发RDB)，<br>同时收集所有接收到的用于修改数据集命令缓存起来，master节点执行RDB持久化完后，<br>master将rdb快照文件和所有缓存的命令发送到所有slave,以完成一次完全同步

#### 而slave服务在接收到数据库文件数据后，将其存盘并加载到内存中，从而完成复制初始化

### 心跳持续，保持通信

#### repl-ping-replica-period 10
> master发出PING包的周期，默认是10秒
>
> ![示意图](../images/c5ee18bc4fc05401.png)<br>图片文字（OCR）：# Master send PINGS tO its replicas in a predefined interval. lt' S possible tO 657 # change this interval with the repl_ping_replica_period option. The default 658 value iS 10 seconds. 659 660 # # iepl- ping- replica- period 10 661

### 进入平稳，增量复制

#### Master继续将新的所有收集到的修改命令自动依次传给slave,完成同步

### 从机下线，重连续传

#### master会检查backlog里面的offset，master和slave都会保存一个复制的offset还有一个masterId，<br>offset是保存在backlog中的。Master只会把已经复制的offset后面的数据复制给Slave，类似断点续传

## 复制的缺点

### 复制延时，信号衰减
> 由于所有的写操作都是先在Master上操作，然后同步更新到Slave上，所以从Master同步到Slave机器有一定的延迟，当系统很繁忙的时候，延迟问题会更加严重，Slave机器数量的增加也会使这个问题更加严重。
>
> ![示意图](../images/ed915dac6a011f8a.png)<br>图片文字（OCR）：从 Redis1e 从 Redis3v @些生 主 Redise 从 Redis20 中 些 下 从 Redis4• slave

### master挂了如何办？

#### 默认情况下，不会在slave节点中自动重选一个master

#### 那每次都要人工干预？

- 无人值守安装变成刚需

