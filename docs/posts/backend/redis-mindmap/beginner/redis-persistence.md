# Redis持久化

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis持久化

> [返回总目录](../README.md) · [返回分支](README.md)


## 总体介绍

### 官网地址
> https://redis.io/docs/manual/persistence/
>
> <br>
>
> ![示意图](../images/9a30c32a52b45ce1.png)<br>图片文字（OCR）：redis DOCLJMENTATION About Getting started Clients Libraries To 引 5 Modules Manual Administration CLI Client-side caching Config u ration GET STARTED DOCS COMMANDS RESOURCES COMMUNITY Downloa Redis persistence HOW Redis writes 03 tO disk (append-only files, snapshots, etc 〕 Persistence refers tO the writing Of data tO durable storage, such a S a SOI id-state disk (SSD). Red is itself provides a range 0 《 persistence options: RDB (Redis Da 怡 base): The RD rsistence performs point-in-time snapshots Of your dataset at specified intervals. AOF (Append OnIy File): Th persistence logs every write operation received by p ayed again at server startup, reconstructing the original dataset. Comma nds are logged using the sa m 已 format s the Redis protocol itself, in 3 n append-only fashion. Redis is able tO rewrite the log in the background when it gets t00 NO perslstence If y00 wish, you can disable persistence completely, if you want your data tO just exist as long as the server is running. RDB AOF: 性 is possible t0 combine both AOF and RD8 in the sa m e insta nce. Notice that, i n this case, when Redis restarts the AOF file will be used to reconstruct the original dataset since it is guaranteed to be the most complete.

#### https://redis.io/docs/manual/persistence/

### 为什么需要持久化

## 持化双雄

### 一图
> ![示意图](../images/9a094527e5490252.png)<br>图片文字（OCR）：～ 卩 ' ahd/orao$ caded 畿 剋 00 到

### RDB（Redis DataBase）

#### 官网介绍
> ![示意图](../images/60cad9d2ca43a8fd.png)<br>图片文字（OCR）：Redis persistence HOW Redis writes 03 tO disk (append-only files, snapshots, etc 〕 Persistence refers tO the writing Of data tO durable storage, such a S a SOI id-state disk (SSD). Red is itself provides a range 0 《 persistence options: RDB (Redis Da 怡 base): The RD8 persistence performs point-in-time snapshots 0f YOUr dataset at s ified intervals.
>
> RDB（Redis 数据库）：RDB 持久性以指定的时间间隔执行数据集的时间点快照。
>
> <br>

#### 是什么

- 在指定的时间间隔，执行数据集的时间点快照
  > <br>
  >
  > <br>
  >
  > 实现类似照片记录效果的方式，就是把某一时刻的数据和状态以文件的形式写到磁盘上，也就是
  >
  > 快照。这样一来即使故障宕机，快照文件也不会丢失，数据的可靠性也就得到了保证。
  >
  > 这个快照文件就称为RDB文件(dump.rdb)，其中，RDB就是Redis DataBase的缩写。

#### 能干嘛

- 在指定的时间间隔内将内存中的数据集快照写入磁盘，<br>也就是行话讲的Snapshot内存快照，它恢复时再将硬盘<br>快照文件直接读回到内存里

- 一锅端

  - Redis的数据都在内存中，保存备份时它执行的是全量快照，<br>也就是说，把内存中的所有数据都记录到磁盘中，一锅端

- Rdb保存的是dump.rdb文件

#### 案例演示

- 需求说明
  > ![示意图](../images/4687c2656d8d4a6c.png)<br>图片文字（OCR）：内 存 中 的 数 据 对 象 RDB rdbSave rdbLoad 磁 盘 中 的 RDB 文 件
  >
  > RDB保存到磁盘的文件叫dump.rdb

- 配置文件(6 VS 7)

  - Redis6.0.16以下
    > ![示意图](../images/438007403f72de2b.png)<br>图片文字（OCR）：自 动 触 发 ， Redis7 的 配 罟 情 况 在 Redis. conf 配 置 文 件 中 的 SNAPSHOTT ING 下 配 置 save 参 数 ， 来 触 发 Redis 的 RDB 持 久 化 条 件 ， 比 如 “ save m n ” ： 表 示 m 秒 内 数 据 集 存 在 n 次 修 改 时 ， 自 动 触 发 bgsave save save save 900 1 ： 每 隔 900s (15min) ， 如 果 有 超 过 I 个 key 发 生 了 变 化 ， 就 写 一 份 新 的 RDB 文 件 300 10 ： 每 隔 300s (5min) ， 如 果 有 超 过 10 个 key 发 生 了 变 化 ， 就 写 一 份 新 的 RDB 文 件 60 10000 ： 每 隔 60s(1min), 如 果 有 超 过 10000 个 key 发 生 了 变 化 ， 就 写 一 份 新 的 RDB 文 件![示意图](../images/3a1c8bf2f2294ad5.png)<br>图片文字（OCR）：285 286 287 288 289 290 291 292 293 294 295 296 297 298 299 309 301 302 303 394 395 396 397 398 399 319 311 312 SNAPSHOTTING # Save the DB on disk: save &lt;seconds> &lt;changes> WiII save the DB if both the given number Of seconds and the given number Of write operations against the DB occurred. ln the example below the behaviot 、 wi11 be t0 save ： after 999 S e C （ 15 min ） if at least 1 key changed after 399 S e C （ 5 min ） if at least 19 keys changed after 69 S e C if at least 19999 keys changed Note: you C a n disable saving completely by commenting out all "save' lines. It is aISO possible tO remove all the previously configured save points by adding a save dit 、 ective 阗 计 h a single empty string 引 、 gument like in the following example ： save 999 1 save 399 19 save 69 19999 # By default Redis will stop accepting writes if RDB snapshots a re enabled # （ at least one save point ） and the latest background save failed ．

  - Redis6.2以及Redis-7.0.0
    > <br>
    >
    > ![示意图](../images/0e74c14dd3b98dc9.png)<br>图片文字（OCR）：411 412 413 414 415 416 417 418 419 420 421 422 423 424 425 426 427 428 429 430 431 432 433 434 435 436 437 438 439 SNAPSHOTTING # Save the DB to disk. save &lt;seconds> &lt;changes> [&lt;seconds> &lt;changes> Redis will save the DB if the given number Of seconds elapsed and 计 surpassed the given number Of write operations against the DB ． # Snapshotting C a n be completely disabled 阗 计 h a single empty string 引 、 gument a S in following example ． UnIess specified otherwise, by default Redis will save the DB ： * After 3699 seconds ()n hour) if at least 1 change wa S performed * After 399 seconds （ 5 minutes) if at least 199 changes we re performed * After 69 seconds if at least 19999 changes we re performed # You C a n set these explicitly by uncommenting the following line ． save 3699 1 399 199 69 19999 By default Redis will stop accepting writes if RDB snapshots a re enabled （ at least one save point ） and the latest background save failed ． # This will make the u S e r a 引 、 e （ in a hat 、 d way) that data is not persisting # on disk properly, otherwise chances 引 、 e that no one will notice and some # disaster will happen.

- 操作步骤

  - 自动触发

    - Redis7版本，按照redis.conf里配置的save &lt;seconds> &lt;changes>
      > <br>
      >
      > ![示意图](../images/7cffda6b98bebb05.png)<br>图片文字（OCR）：411 412 413 414 415 416 417 418 419 420 421 422 423 424 425 426 427 428 429 430 431 432 433 434 435 436 437 438 439 SNAPSHOTTING # Save the DB to disk. save &lt;seconds> &lt;changes> [&lt;seconds> &lt;changes> Redis will save the DB if the given number Of seconds elapsed and 计 surpassed the given number Of write operations against the DB ． # Snapshotting C a n be completely disabled 阗 计 h a single empty string 引 、 gument a S in following example ． UnIess specified otherwise, by default Redis will save the DB ： * After 3699 seconds ()n hour) if at least 1 change wa S performed * After 399 seconds （ 5 minutes) if at least 199 changes we re performed * After 69 seconds if at least 19999 changes we re performed # You C a n set these explicitly by uncommenting the following line ． save 3699 1 399 199 69 19999 By default Redis will stop accepting writes if RDB snapshots a re enabled （ at least one save point ） and the latest background save failed ． # This will make the u S e r a 引 、 e （ in a hat 、 d way) that data is not persisting # on disk properly, otherwise chances 引 、 e that no one will notice and some # disaster will happen.

    - 本次案例5秒2次修改
      > <br>
      >
      > ![示意图](../images/cbdfb42a6ad96fb2.png)<br>图片文字（OCR）：415 416 417 419 420 # 421 422 423 # 424 425 # 426 427 428 # 429 # 430 # 431 432 # 434 414 # Save the DB to save &lt;secondS> 418 # Redis will sav # surpassed the disk. &lt;Changes> [ &lt;secondS> &lt;Changes> the DB if the given number Of seconds elapsed and it iven number Of write operations against the DB. # Snapshotting an be completely disabled with a single empty string argument # as in follow• g example: save # Unless spec fied otherwise, by default Redis will save the DB: * After 3 00 seconds （ an hour) if at least 1 change was performed * After * After You can S save 5 2 0 seconds （ 5 minutes) if at least 100 changes we re performed seconds if at least 10000 changes we re performed these explicitly by uncommenting the following line. 100 60 10000

    - 修改dump文件保存路径
      > 默认
      >
      > ![示意图](../images/766f95365df1c498.png)<br>图片文字（OCR）：# The working directory. # The DB will be written inside this directory, with the filename specified above using the ' dbfilename' configuration di rective. # The Append Only File will alSO be created inside this directory. # NOte that you must specify a directory here ， not a file name. dir
      >
      > 自定义修改的路径且可以进入redis里用CONFIG GET dir获取目录
      >
      > ![示意图](../images/4d44b4adb7b7c5cf.png)<br>图片文字（OCR）：# The working directory. 497 498 # # The DB will be written inside this directory, with the filename specified 499 # above using the ' dbfilename' configuration directive. 500 501 # # The Append Only File will alSO be c reated inside this directory. 502 503 # 504 0 e a you mu S specl y a lrec 0 ry ere, no a 1 e name. dir /m redis/dum files 505 506 507 508![示意图](../images/aec5fda07118ec05.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > set k1 127 ． 0 ． 0 ． 1 ： 6379 > set k2 1 ： 6379 > config 127 ． 0 ． 0 ． "dir" 1 ） " /myredis/dum files" 2 ） 127 ． 0 ． 0 ． 七 6379 > VI V2 get dir

    - 修改dump文件名称
      > ![示意图](../images/e985d8ddd16cd6bc.png)<br>图片文字（OCR）：481 # The filename where tO dump the DB 482 dbfilename dump6379. rdb

    - 触发备份

      - 第1种情况　![图标](../images/ec0161979ba4d8d9.png) 标记：自定义图标、自定义图标图片1
        > <br>
        >
        > ![示意图](../images/10eec6d058a783e5.png)<br>图片文字（OCR）：文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > [ rootazyy dumpfiles] # root@zzyy:/myredis 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 1 VI k2 V2 root@zzyy:/myredis/dumpfiles 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 [ rootazyy dumpfiles] # pwd /myredis/dumpfiles OK OK set set 总 用 量 0 总 用 量 4 rw- r- 一 r- [ rootazyy dumpfiles] # ll [ rootazyy dumpfiles] # ll 1 root root 107 6 月 3 11 ： 59 dump6379. rdb

      - 第2种情况　![图标](../images/b400f53338a22560.png) 标记：自定义图标、自定义图标图片1
        > <br>
        >
        > ![示意图](../images/6bb181e29abb1ca5.png)<br>图片文字（OCR）：root@zzyy:/myredis root@zzyy:/myredis/dumpfiles 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 文 件 （ F 〕 编 辑 罔 查 看 v [ rootazyy dumpfiles] # get dir [ rootazyy dumpfiles] # 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 127 ． 0 ． 0 ． 1 ： 6379 > 搜 索 S 终 端 (T) 帮 助 （ H 〕 127 ． 0 ． 0 ． 七 6379 > set 127 ． 0 ． 0 ． 七 6379 > set k1 k2 VI V2 V3 [ rootazyy dumpfiles] # ll 1 root root 107 6 月 1 root root 107 6 月 127 ． 0 ． 0 ． 1 ： 6379 > config " /myredis/dumpfiles" set k3 总 用 量 4 rw- r- 一 r- [ rootazyy 总 用 量 4 rw- r- 一 r- [ rootaz 3 11 ： 59 dump6379. rdb 3 1 七 59 dump6379. rdb dumpfiles] # ll 先 还 没 4 ， 文 件 无 变 化 1 root root 121 6 月 3 12 ： 14 dump6379. rdb 故 意 停 留 使 得 4 间 隔 超 过 5 秒 se 4 V4 文 件 变 大 4 存 储 成 功

    - 如何恢复

      - 将备份文件 (dump.rdb) 移动到 redis 安装目录并启动服务即可

      - 备份成功后故意用flushdb清空redis，看看是否可以恢复数据　![图标](../images/a2fbea7c1e4948d5.png) 标记：自定义图标、自定义图标图片1
        > ![示意图](../images/8c87ad06464f594f.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > OK root@zzyy:/myredis 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 27 ． 0 ． 0 ． 七 6379 > eys * [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # root@zzyy:/myredis/dumpfiles 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 [ rootazyy dumpfiles] # pwd /myredis/dumpfiles ushdb 执 行 后 獸 认 自 动 生 成 rdb 文 件 127 ． 0 ． 0 ． 七 6379 > shutdown not connected> qu1 [ rootazyy myredis] # redis- server /myredis/redis7. conf [ rootazyy myredis] # redis- cli 一 a 111111 Warning: Using a password with 一 u' option on the and line interface ma not be safe. 27 ． 0 ． 0 ． 七 6379 > keys * empty array) comm [ rootazyy dumpfiles] # ll 总 用 量 4 1 root root 121 6 rw- r- 一 r- dumpfiles] # mv um 6379 ． r [ rootazyy 总 用 量 4 1 root root 121 6 月 3 12 ： 14 dump6379. rdb_ba k rw- r- 一 r- [ rootazyy dumpfiles] # ll 总 用 量 8 1 root root 88 6 rw- r- 一 r- 1 root root 121 6 月 3 12 ： 14 ump6379 ． r rw- r- 一 r-

        - 结论

          - 执行flushall/flushdb命令也会产生dump.rdb文件，但里面是空的，无意义

      - 物理恢复，一定服务和备份分机隔离　![图标](../images/238ea0d3ee4b2167.png) 标记：自定义图标、自定义图标图片1
        > ![示意图](../images/413f58f44dac4781.png)<br>图片文字（OCR）：root@zzyy:/myredis 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 [ rootazyy myredis] # redis- server /myredis/redis7. conf [ rootazyy myredis] # redis- cli 一 a 111111 Warning: Using a password with 一 u' option on the and line interface may not be safe. [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # root@zzyy:/myredis/dumpfiles 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 comm 总 用 量 8 rw- r- 一 r- rw- r- 一 r- 总 用 量 4 rw- r- 一 r- [ rootazyy dumpfiles] # ll 1 root root 1 root root [ rootazyy dumpfiles] # ll 1 root root 88 6 月 3 12 ： 25 dump6379. rdb 3 12 ： 14 dum 6379 ． rdb bak 21 6 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > keys * ump6379 ． r rm 2 [ rootazyy dumpfiles] # mv dump6379. rdb_bak dump6379. rdb 1 ） 2 ） 3 ） 4 〕 " k2" " k3" " k1" " k4" 121 6 月 3 12 ： 14 dump6379. rdb
        >
        > 备注：不可以把备份文件dump.rdb和生产redis服务器放在同一台机器，必须分开各自存储，
        >
        > 以防生产机物理损坏后备份文件也挂了。

  - 手动触发

    - save和bgsave

      - Redis提供了两个命令来⽣成RDB⽂件，<br>分别是save和bgsave
        > <br>
        >
        > ![示意图](../images/495c02ffefe12df2.png)<br>图片文字（OCR）：Snapsh0tting default Red is saves snapshots of the dataset on disk, i n a binary file called dump.rdb 。 You can config ure Red is to have it sa ve the dataset eve N seconds if there 3 re at least M changes in the dataset 0 r you ca n manually c 引 《 the SAVE 0 r BGSAVE 000 〕 m 引 〕 ds ． For example, this configu ration will make Red is automa ically dum the dataset tO diskevery 60 seconds if at least 1000 keys changed ： 53 耵 已 59 1 处 This strategy is known as snapshotting. HOW it works Whenever Redis needs tO dump the dataset tO disk, this is what ha ppens: Redis forks. We now have a child and a parent process. The child sta rts tO write the dataset tO a tem porary RD8 巳 When the child is done writing the n ew RD3 file, 仕 replaces the old on 巳 This method allows Redis to benefit from copy-on-write sema ntics.

      - Save

        - 在主程序中执⾏会阻塞当前redis服务器，直到持久化工作完成<br>执行save命令期间，Redis不能处理其他命令，线上禁止使用

        - 案例
          > ![示意图](../images/8569672cb92fbbef.png)<br>图片文字（OCR）：阻 塞 dump Red1S RDB 临 时 文 件
          >
          > ![示意图](../images/ac50031112459928.png)<br>图片文字（OCR）：文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 （ T 127 ． 0 ． 0 ． 1 ： 6379 > [ rootazyy dumpfiles] 帮 助 （ H 127 ． 0 ． 0 ． 七 6379 set k1 VI OK 127 ． 0 ． 0 ． 七 6379 SAVE OK 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 0 〕 [ rootazyy dumpfiles] # pwd /myredis/dumpfiles [ rootazyy dumpfiles] # ll [ rootazyy dumpfiles] # ll ump 1 e S 1 rOOt r00 总 用 量 0 r00 ZYY 总 用 量 4 rw- r- 一 r- 100 6 月 帮 助 （ H 〕 3 15 ： 11 dump6379. rdb

      - BGSAVE(默认)

        - Redis会在后台异步进行快照操作，不阻塞<br>快照同时还可以响应客户端请求,该触发方式<br>会fork一个子进程由子进程复制持久化过程

        - 官网说明
          > ![示意图](../images/4d4d4c8c3dfa5eed.png)<br>图片文字（OCR）：BGSAVE Available since 1 ． 0 ． 0 ， Save the DB in background. The OK code is immediately returned. Redis forks, the parent conti nL 」 es tO serve the clients, the child saves the DB on dlSk then exits. A client may be able to check if the operation succeeded using the CASTSAVE command. Please refer tO the persistence docu mentation for detailed information. Return value Simple string reply

        - Redis会使用bgsave对当前内存中的所有数据做快照，<br>这个操作是子进程在后台完成的，这就允许主进程同时可以修改数据。

        - fork是什么？

          - 各位熟悉的
            > <br>
            >
            > ![示意图](../images/64b32173758339f4.png)<br>图片文字（OCR）：Search orjump t0.. 唧 Pull requests lssues 目 zzyybs ／ atguigu_spirngcloud2020 PubIic Marketplace Projects Explore Wiki Security 丝 Go to file 欠 Pin lnsights Add file 〈 0 Unwatch 46 Settings Fork 625 Star 888 〈 > Code @ lssues 3 § ， master ！ 〕 Pull requests 1 1 branch 0 0 tags A 《 Code . About 第 2 季 当 堂 代 码 20203

          - 操作系统角度
            > - 在Linux程序中，fork()会产生一个和父进程完全相同的子进程，但子进程在此后多会exec系统调用，出于效率考虑，尽量避免膨胀。

        - 案例
          > ![示意图](../images/98e64d5b9419959d.png)<br>图片文字（OCR）：bgsave fork() fast bgsave successfully dump RDB 临 时 文 件 RDBZ 件
          >
          > <br>
          >
          > ![示意图](../images/f099c30ff8bb1fef.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 七 6379 > （ em t a r ra 〕 127 ． 0 ． 0 ． 七 6379 > [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # keys * Se BGSAVE Background savin started [ rootazyy dumpfiles] # pwd /myredis/dumpfiles [ rootazyy dumpfiles] # ll ump 1 eS 1 root root 0 用 量 0 r00 ZYY 总 用 量 4 rw- r- 一 r- 00 6 月 3 15 ： 16 dump6379. rdb

        - LASTSAVE

          - 可以通过lastsave命令获取最后一次成功执行快照的时间

          - 案例
            > ![示意图](../images/6d1092656855110e.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 、 LASTSAVE （ integer) 1668604512 127 ． 0 ． 0 ． 1 ： 6379 > 0 redis 侧 获 得 肘 间 戳
            >
            > <br>
            >
            > <br>
            >
            > ![示意图](../images/b6ac3c94c9e62f19.png)<br>图片文字（OCR）：[ rootazyy myredis] # date 一 d @1668604512 2022 年 11 月 16 日 星 期 三 2 七 15 ： 12 CST [ rootazyy myredis] # LinuxfI*

#### 优势

- 官网说明
  > ![示意图](../images/a98db0cfb4290d52.png)<br>图片文字（OCR）：RDB advantages RD3 is 3 very compact single-file point-in-time representation Of your Redis data. RDB files 3 re perfect for backups. For instance you may want tO archive y00 r RD8 fi les every hour for the latest 24 hours, and t0 save a n RD8 snapshot every day for 30 days. This allows y00 tO easily restore different versions of the data set in case Of disasters. RD3 is very good for disaster recovery, being 3 single com pact file that ca n be transferred tO far data centers, 0 r onto Amazon S3 (possibly encrypted). RD3 maximizes Redis performances since the only work the Redis parent process needs t0 d0 in order t0 persist is forki ng 3 child that will do the rest. The parent process will never perform disk I/0 0 r alike. RD3 allows faster restarts with big datasets compared to AOF. On replicas, RDB supports partial resynchronizations after restarts and failovers.
  >
  > ![示意图](../images/3e7f9d5786c1f0e0.png)<br>图片文字（OCR）：· RD3E Redis 数 庭 的 一 个 紧 的 单 文 时 间 表 示 。 RD8 文 件 非 总 适 合 备 份 。 例 如 ， 您 可 能 希 望 在 近 的 24 小 时 内 每 小 时 0 栏 一 次 RDB 文 件 ， 并 在 30 天 内 每 天 保 存 一 个 RD8 快 照 。 汶 便 您 可 以 在 发 生 寅 难 时 轻 松 预 复 不 同 版 丕 的 数 据 隼 。 · RD3 非 适 台 难 预 复 ， 它 是 一 个 可 以 传 到 远 程 数 中 心 或 Amazon S3 （ 可 能 已 加 密 ） 的 压 缩 文 件 。 RD3 大 限 地 提 高 了 Redis 的 性 能 ， 因 为 Redis 父 进 程 为 了 持 久 化 而 要 做 的 唯 一 工 作 就 是 派 生 一 个 将 元 成 所 有 其 厼 工 作 的 子 进 程 。 父 进 程 永 远 不 会 执 行 磁 尉 〕 或 类 似 作 。 与 AOF 相 比 ， RD3 允 许 用 大 数 庭 隼 更 快 地 重 在 副 丕 上 ， RD3 支 持 重 和 故 转 移 后 的 部 分 重 新 同 步 。

- 小总结

  - 适合大规模的数据恢复

  - 按照业务定时备份

  - 对数据完整性和一致性要求不高

  - RDB 文件在内存中的加载速度要比 AOF 快得多

#### 劣势

- 官网说明
  > ![示意图](../images/d393a504855cb412.png)<br>图片文字（OCR）：RDB disadvantages RD3 is NOT good if y00 need t0 minimize the chance of data loss in case Redis stops working (for 已 mp after power outage). Y00 can configure different sa 虻 00 ts where 3 n RDB is produced 00r instance after at least five minutes and 100 writes agai nst the data set, you can have multiple save points). However you'll 0s0 引 ] y create a n RD8 snapshot every five minutes or more, SO in case of Redis stopping working without a correct shutdown for any reason you should be prepared tO lose the latest minutes of data. RD3 needs tO fork() often in 0 已 r tO persist 0 n disk using child process. fork() can be time consuming if the dataset is big, nd may result in Redis stopping serving clients for some milliseconds or even for one second if the dataset is very big and the CPIJ performance is not g reat. AOF 引 SO needs tO fork() but less freq uently and you can tune how often y00 want tO rewrite your logs without ny trade-off on durability.
  >
  > ![示意图](../images/f8c856b7723e6e83.png)<br>图片文字（OCR）：RDB 的 缺 点 如 果 您 栾 要 在 Redis 停 止 工 作 时 鉸 口 断 电 后 ） 将 数 庭 丢 失 的 可 能 性 降 到 低 那 么 RD3# 不 好 。 您 可 以 配 置 生 成 R [ 旧 的 不 同 存 甲 （ 例 如 ， 在 对 数 庭 至 少 5 分 0 次 写 入 之 后 ， 您 可 以 有 多 个 俣 存 点 〕 。 但 是 您 通 总 - 每 五 分 钟 或 更 长 时 间 创 建 一 次 RD3tAkk, 因 此 ， 如 果 Redis 由 于 任 何 原 因 在 没 正 关 闭 的 情 况 下 停 止 工 作 ， 您 应 该 准 备 好 丢 失 新 分 钟 的 数 据 。 · RD3 要 经 fork0 以 便 便 子 进 程 在 磁 上 持 久 化 。 如 果 数 庭 隼 很 大 fork() 可 能 会 很 耗 时 ， 并 且 如 果 数 据 隼 很 大 并 且 CPIJ 性 能 不 是 很 好 可 能 会 致 Redis 停 止 为 客 户 端 务 几 秒 甚 至 一 秒 钟 。 AOF 也 要 f 。 rk() 但 频 率 较 低 您 可 以 诓 整 要 重 写 日 志 的 频 率 而 不 要 对 持 久 性 进 行 任 何 权 衡 。

- 小总结

  - 在一定间隔时间做一次备份，所以如果redis意外down掉的话，就<br>会丢失从当前至最近一次快照期间的数据，快照之间的数据会丢失

  - 内存数据的全量同步，如果数据量太大会导致I/0严重影响服务器性能

  - RDB依赖于主进程的fork，在更大的数据集中，这可能会导致服务请求的瞬间延迟。<br>fork的时候内存中的数据被克隆了一份，大致2倍的膨胀性，需要考虑

- 数据丢失案例

  - 正常录入数据
    > ![示意图](../images/8b812f69120a10f1.png)<br>图片文字（OCR）：绢 辑 E 查 看 \ ' 7 ． 0 ． 0 ． 1 ： 637g > set 7 ． 0 ． 0 ． 1 ： 637g > set 终 (T) k1 vl k2 v2 帮 助 同 k 彐 完 成 后 ， 准 k4 ， üredis% 文 件 〔 F 〕 耸 （ E 〕 查 看 (V) 择 索 终 端 0 〕 帮 助 〔 H 〕 [ rootazyy dumpfiles]# pwd m redis dum files [ rootazyy dumpfiles]# [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # 127 ． 0 ． 0 ． 1 ： 637g > 127 ． 0 ． 0 ． 1 ： 637g > ： 亠 午 127 ． 0 ． 0 ． 1 ： 637g set k3 V3 0 ． 1 ： 637g > keys * 127 ． 0 ． > qu1 器 意 外 d 。 w 刷 L “ [ root@zz myredis]# redis- server /myredis/redis7. conf [ root@zzy myredis]# redis- cli 一 a 111111 Warning: U ． ng a password with ' 一 a' or ' 一 u' option on the and line in erface ma not be safe. 7 ． 0 ． 0 ． 1 ： 6 9> get k3 nil) 一 CO 贈 ] 用 量 0 [ r00 @ZZYY 用 量 4 用 量 4 用 量 4 [ root@zzyy dumpfiles] # ll ump 1 es]# [ root@zzyy dumpfiles] # ll 1 root root [ root@zzyy dumpfiles] # ll 1 root root 1 root root 107 6 月 07 6 月 107 6 月 3 14 ： 41 dump6379. rdb 3 14 ： 41 dump6379. rdb 3 14 ： 41 du 叩 637g ． rdb 127 ． 0 ． "V2" 0 ． 1 ： 637g > get k2

  - kill -9故意模拟意外down机
    > <br>
    >
    > ![示意图](../images/352457a67c8ccc99.png)<br>图片文字（OCR）：rOOt 5726 rOOt 5737 [ rootazyy 、 ] # [ rootazyy 、 ] # [ rootazyy 、 ] # kill [ rootazyy 、 ] # [ rootazy [ rootazyy 、 ] # PS _ efl g rep redisl g rep 一 V g rep 1 0 14 ： 41 ？ 37 0 14 ： 41 ptS/O 一 9 5726 00 ： 00 ： 00 redis- server * ： 6379 00 ： 00 ： 00 redis- cli 一 a 111111

  - redis重启恢复，查看数据是否丢失
    > <br>
    >
    > ![示意图](../images/7774fa83b35610ad.png)<br>图片文字（OCR）：root@zzyy:/myredis 搜 索 s 终 端 (T) 帮 助 （ H 〕 root@zzyy:/myredis/dumpfiles 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 文 件 F 127 ． 0 ． 0 ． [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # [ rootazyy dumpfiles] # 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 七 6379 > 编 辑 E 查 看 v 27 ． 0 ． 0 ． 1 ： 6379 > set 27 ． 0 ． 0 ． 七 6379 > set k1 VI k2 V2 [ rootazyy dumpfiles] # pwd m redis dum files [ rootazyy dumpfiles] # ll 1 ） 2 ） 一 午 127 ． 0 ． 0 ． 七 6379 set k3 V3 七 6379 > keys * 完 成 后 ， 准 番 4 ， 突 然 redis 服 务 器 意 外 d 。 w 儿 “ > qu1 " k2" " k3" [ rootazyy myredis] # re IS- server my re IS re IS [ rootazyy myredis] # redis- cli 一 a 111111 生 COn [ r00 @zzyy 总 用 量 4 rw- r- 一 r- 总 用 量 4 rw- r- 一 r- 总 用 量 4 rw- r- 一 r- ump 1 es] # [ rootazyy dumpfiles] # ll 1 root root [ rootazyy dumpfiles] # ll 1 root root 1 root root 107 6 月 07 6 月 107 6 月 3 14 ： 41 dump6379. rdb 3 14 ： 41 dump6379. rdb 3 14 ： 41 dump6379. rdb Wa rnlng: （ nil) " V2" Using a password with _ u' option on comm get get get k3 k1 k2 e safe. 失 了 ， rdb 缺 点 证 明

#### 如何检查修复dump.rdb文件
> <br>
>
> ![示意图](../images/806accbbdee78872.png)<br>图片文字（OCR）：[ rootazyy dumpfiles] # ls 一 I /usr/local/bin 总 用 量 33908 15 ： 41 15 ： 41 15 ： 41 15 ： 41 15 ： 41 _ rwxr- xr- X. _ rwxr- xr- X rWX rWX rWX rWX rWX rWX _ rwxr- xr- X rWX rWX rWX _ rwxr- xr- X 1 root root 12737304 11 月 29 2021 docker 1 root root 5199304 6 月 1 root root 1 root root 12 6 月 12 6 月 1 root root 5412040 6 月 1 1 1 1 1 1 15 ： 41 redis- benchmark re 1 S- C 1 1 root root 12 6 月 _ compose 一 > redi S- server 一 > re ] ． S- server 一 > redis- server 1 root root 11350840 6 [ rootazyy dumpfiles] # re 1 S- C e C 一 r um redis- 6379 ． r [ offset 0 ] [ offset 26 ] [ offset 40 ] [ offset 52 ] [ offset 67 ] [ offset 79 ] [ offset 81 ] [ offset Checking RD 1 e ump6379 ． r AUX FIELD redis- ve r AUX FIELD redis- bits = ' 64 ' AUX FIELD ctlme ' 1654238489 ' AUX FIELD used- mem ' 956464 ' AUX FIELD aof- base Selecting DB ID 0 107 ] Checksum OK [ offset 107 ] \ 0 / RDB looks OK! \ 0 / [ infO] 2 keys read [ infO] 0 expires [ info] 0 already expi red [ rootazyy dumpfiles] #

#### 哪些情况会触发RDB快照

- 配置文件中默认的快照配置

- 手动save/bgsave命令

- 执行flushall/flushdb命令也会产生dump.rdb文件，但里面是空的，无意义

- 执行shutdown且没有设置开启AOF持久化

- 主从复制时，主节点自动触发

#### 如何禁用快照

- 动态所有停止RDB保存规则的方法：redis-cli config set save ""

- 快照禁用
  > <br>
  >
  > ![示意图](../images/a17a3b92eb5387c8.png)<br>图片文字（OCR）：SNAPSHOTTING the DB to disk. &lt;seconds> &lt;changes> [&lt;seconds> &lt;changes> Redis will save the DB if the given number Of seconds elapsed and 计 surpassed the given number Of write operations against the DB ． # Snapshotting C a n be completely disabled with a single empty string 引 、 gument a S in following example ： # UnIess specified otherwise, by default Redis will save the DB ： * After 3699 seconds ()n hour) if at least 1 change wa S performed * After 399 seconds （ 5 minutes) if at least 199 changes we re performed * After 69 seconds if at least 19999 changes we re performed save 3699 1 these explicitly by uncommenting the following line ． 399 199 69 19999

#### RDB优化配置项详解

- 配置文件SNAPSHOTTING模块

  - save &lt;seconds> &lt;changes>

  - dbfilename

  - dir

  - stop-writes-on-bgsave-error
    > <br>
    >
    > ![示意图](../images/8ab2ac16fa51a4c1.png)<br>图片文字（OCR）：# By default Redis will stop accepting writes if RDB snapshots a re enabled 436 # （ at least one save point) and the latest background save failed. 437 # This will ma ke the u S e r awa re （ in a hard way) that data is not persisting 438 # on disk properly, otherwise chances a re that no one will notice and some 439 # disaster will happen. 440 441 # # If the background saving process will start working again Redis will 442 # automatically allow writes again. 443 # However if you have setup your proper monitoring Of the Redis server 445 # and persistence, you may want tO disable this feature SO that Redis will 446 # continue tO work as usual even if there a re problems with disk, 447 ermissions and SO forth. 448 StOP- wrltes- on- gsave- e r ro r yes 449
    >
    > <br>
    >
    > | 默认yes如果配置成no，表示你不在乎数据不一致或者有其他的手段发现和控制这种不一致，那么在快照写入失败时，也能确保redis继续接受新的写请求 |
    > | --- |

  - rdbcompression
    > ![示意图](../images/341f6185ef9c6d7c.png)<br>图片文字（OCR）：# Compress string objects using LZF when dump 。 rdb databases? 451 # By default compression is enabled as it' S almost always a win. 452 # If you want tO save some CPU in the saving child set it tO ' no' but 453 454 # the dataset will likely be bigger if you have compressible values 0 r keys. rdbcompression yes 455 456
    >
    > | 默认yes |
    > | --- |
    > | 对于存储到磁盘中的快照，可以设置是否进行压缩存储。如果是的话，redis会采用LZF算法进行压缩。<br>如果你不想消耗CPU来进行压缩的话，可以设置为关闭此功能 |

  - rdbchecksum
    > <br>
    >
    > ![示意图](../images/315c19672d5a4ebc.png)<br>图片文字（OCR）：# Since version 5 of RDB a CRC64 checksum is placed at the end of the file. 457 # This ma ke s the format mo re resistant tO corruption but there is a performance 458 # hit tO pay （ around 10 ％ ） when saving and loading RDB files, SO you can disable it 459 for maximum performances. 460 461 # 462 # RDB files created with checksum disabled have a checksum of zero that will # tell the loading code tO skip the check. 463 rdbchecksum yes 464
    >
    > <br>
    >
    > | 默认yes |
    > | --- |
    > | 在存储快照后，还可以让redis使用CRC64算法来进行数据校验，但是这样做会增加大约10%的性能消耗，如果希望获取到最大的性能提升，可以关闭此功能 |

  - rdb-del-sync-files
    > <br>
    >
    > ![示意图](../images/20d5288c65b4522c.png)<br>图片文字（OCR）：# Remove RDB files used by replication in instances without persistence 484 # enabled. By default this option is disabled, however there a re environments 485 # where for regulations 0 r other security concerns, RDB files persisted on 486 # d i s k by masters in order tO feed replicas, 0 r stored on d i s k by replicas 487 # in order tO load them for the initial synchronization, should be deleted 488 # ASAP. Note that this option ONLY WORKS in instances that have bOth AOF 489 # and RDB persistence disabled, otherwise is completely ignored. 490 491 # # An alternative （ and sometimes better) way tO obtain the same effect is 492 # tO use diskless replication on bOth master and replicas instances. However 493 # in the case Of replicas, diskless is not always an option. 494 rdb- del- sync- files no 495 496 # The working directory. 497 498 #
    >
    > <br>
    >
    > rdb-del-sync-files：在没有持久性的情况下删除复制中使用的RDB文件启用。默认情况下no，此选项是禁用的。

#### 小总结
> ![示意图](../images/fbc2909732055c7d.png)<br>图片文字（OCR）：RDB rdbSave rdbLoad 内 存 中 的 数 据 对 象 RDB 是 一 个 非 常 紧 凑 的 文 件 RDB 在 保 存 RDB 文 件 时 父 进 程 唯 一 需 要 做 的 就 是 fork 出 一 个 子 进 程 ， 接 下 来 的 工 作 全 部 由 子 进 程 来 做 ， 父 进 程 不 需 要 再 做 其 他 ℃ 操 作 ， 所 以 RDB 持 久 化 方 式 可 以 最 大 化 redis 的 性 能 与 AOF 相 比 ， 在 恢 复 大 的 数 据 集 的 时 候 ， RDB 方 式 会 更 快 一 些 ． 磁 盘 中 的 RDB 文 件 数 据 丢 失 风 险 大 RDB 需 要 经 常 fork 子 进 程 来 保 存 数 据 集 到 硬 盘 上 ， 当 数 据 集 比 较 大 的 时 候 ， fork 的 过 程 是 非 常 耗 时 的 ， 可 能 会 导 致 Redis 在 一 些 毫 秒 级 不 能 相 应 客 户 端 请 求

### AOF（Append Only File）

#### 官网介绍
> ![示意图](../images/b6f3187cb2d2d175.png)<br>图片文字（OCR）：Redis persistence HOW Redis writes 03 tO disk (append-only files, snapshots, etc 〕 Persistence refers tO the writing Of data tO durable storage, such a S a SOI id-state disk (SSD). Red is itself provides a range 0 《 persistence options: RDB (Redis Data base): The RD8 persistence performs point-in-time snapshots Of your dataset at s ified intervals. AOF (Append OnIy File): The AOF persistence logs every write operation received by the server, that will be played again at server startup, reconstructing the original dataset. Comma nds are logged using the sa m 已 format s the Redis protocol itself, in 3 n append-only fashion. Redis is able tO rewrite the log in the background when it gets t00 big. NO persistence: If y00 wish, you can disable persistence completely, if you want your data tO just exist as long as the server is running. RDB AOF: 性 is possible t0 combine both AOF and RD8 in the sa m e insta nce. Notice that, i n this case, when Redis restarts the AOF file will be used to reconstruct the original dataset since it is guaranteed to be the most complete.

#### 是什么

- 以日志的形式来记录每个写操作，将Redis执行过的所有写指令记录下来(读操作不记录)，<br>只许追加文件但不可以改写文件，redis启动之初会读取该文件重新构建数据，换言之，redis<br>重启的话就根据日志文件的内容将写指令从前到后执行一次以完成数据的恢复工作

- 默认情况下，redis是没有开启AOF(append only file)的。<br>开启AOF功能需要设置配置：appendonly yes 

#### 能干嘛
> <br>
>
> ![示意图](../images/b8bbbb71fc7e10f1.png)<br>图片文字（OCR）：Append-onIy file Snapshotting is not very durable. If your computer running Redis stops, your power line fails, or you accidentally kill 一 g your instance, the latest data written to Redis will be lost. While this may not be a big deal for some applications, there a re use cases for full durability, and in these cases Redis snapshotting alone is not a viable option. The append-only fi/e is a n alternative, fully-durable strategy for Redis. lt became available in 1 ． 1 ． You ca n tu rn 0 n the AOF in your config uration file: appendonly yes From now on, every time Redis receives a command that changes the dataset g. SET ） it will append it to the AOF. When you restart Redis it will re-play the AOF to b 冚 》 d the state. Si nce Redis 7 ℃ ℃ ， Redis uses a multi part AOF mechanism. That the original single AOF file is split intO base file ()t most on 引 and incremental files (there may be mo than one). The base file represents a n initial (RDB 0 r AOF format) sna pshot of the data present when the AOF is rewritten. The incremental files contai ns incremental changes since the last base AO F file was created. All these files a re put in a separate di rectory and are tracked by a manifest

#### Aof保存的是appendonly.aof文件

#### AOF持久化工作流程
> ![示意图](../images/c57f2e776c4ef88e.png)<br>图片文字（OCR）：2 redis 5 3 AOF* 存 区 AOF 文 件 4
>
> | 1 | Client作为命令的来源，会有多个源头以及源源不断的请求命令。 |
> | --- | --- |
> | 2 | 在这些命令到达Redis Server 以后并不是直接写入AOF文件，会将其这些命令先放入AOF缓存中进行保存。这里的AOF缓冲区实际上是内存中的一片区域，存在的目的是当这些命令达到一定量以后再写入磁盘，避免频繁的磁盘IO操作。 |
> | 3 | AOF缓冲会根据AOF缓冲区***同步文件的三种写回策略***将命令写入磁盘上的AOF文件。 |
> | 4 | 随着写入AOF内容的增加为避免文件膨胀，会根据规则进行命令的合并(又称***AOF重写)***，从而起到AOF文件压缩的目的。 |
> | 5 | 当Redis Server 服务器重启的时候会从AOF文件载入数据。 |

#### AOF缓冲区三种写回策略

- 三种写回策略
  > ![示意图](../images/545d3ec5e03c9ea6.png)<br>图片文字（OCR）：# Redis supports th ree different modes: # no: don' t fsync, just let the OS flush the data when it wants. Faster. # always: fsync after eve ry write tO the append only log. SIOW, Safest. everysec: fsync only one time eve ry second. Compromise. The default i s "ever s e c " a S that' S usually the right compromise between ata sa ety. lt' S up tO you tO understand if you can relax this tO spee an # "no" that will let the operating system flush the output buffer when # it wants, for better performances （ but if you can live with the idea Of # some data loss consider the default persistence mode that' S snapshotting) ， # 0 r on the contrary, use "always" that' S ve ry slow but a bit safer than eve rysec. # 凹 0 re details please check the following article: # http: //antire 乙 com/post/redis- persistence- demystified. html If unsure ， use "everysec" # appendfsync always appendfsync eve rysec # appendfsync no

  - Always

    - 同步写回，每个写命令执行完立刻同步地将日志写回磁盘

  - everysec

    - 每秒写回，每个写命令执行完，只是先把日志写到AOF文件的内存缓冲区，每隔1秒把缓冲区中的内容写入磁盘

  - no

    - 操作系统控制的写回，每个写命令执行完，只是先把日志写到AOF文件的内存缓冲区，由操作系统<br>决定何时将缓冲区内容写回磁盘

- 三种写回策略小总结update
  > <br>
  >
  > ![示意图](../images/2bcd03514e605087.png)<br>图片文字（OCR）：配 置 项 AIways Everysec No 写 回 时 机 同 步 写 回 每 秒 写 回 操 作 系 统 控 制 的 写 回 优 点 可 靠 性 高 ， 数 据 基 本 不 丢 失 性 能 适 中 性 能 好 缺 点 每 个 写 命 令 都 要 落 盘 ， 性 能 影 响 较 大 宕 机 时 丢 失 1 秒 内 的 数 据 宕 机 时 丢 失 数 据 较 多

#### 案例演示和说明<br>AOF配置/启动/修复/恢复

- 配置文件说明(6 VS 7)

  - 如何开启aof
    > ![示意图](../images/c30b168e81be4d25.png)<br>图片文字（OCR）：Append-onIy file Snapshotting is not very durable. If your computer running Redis stops, your power line fails, or you accidentally kill 一 g your instance, the latest data written to Redis will be lost. While this may not be a big deal for some applications, there a re use cases for full durability, and in these cases Redis snapshotting alone is not a viable option. The append-only 巳 is a n alternative, fully-durable strategy for Redis. lt became available in 1 ． 1 ． You ca n tu rn 0 n the AOF in your config uration file: appendonly yes From now on, every time Redis receives a command that changes the dataset (e.g. SET ） it will append it to the AOF. When you restart Redis it will re-play the AOF to rebuild the state.
    >
    > ![示意图](../images/33658fac96ea4c22.png)<br>图片文字（OCR）：1362 # By default Redis asynchronously dumps the dataset on disk. This mode is 1363 # good enough in many applications, but an issue with the Redis process 0 r 1364 # a power outage may result intO a few minutes Of writes lost （ depending on 1365 # the configured save points) 1366 1367 # The Append 0nly File is an alternative persistence mode that provides 1368 # much better durability. For instance using the default data fsync policy 1369 # （ see later in the config file) Redis can lose just one second Of writes in a 1370 dramatic event a server power outage, 0 r a single write if something 1371 # wrong with the Redis process itself happens, but the operating system is 1372 # still running correctly. 1373 1374 # # AOF and RDB persistence can be enabled at the same time without problems. 1375 # If the AO F is enabled on startup Redis will load the AOF, that is the file 1376 # with the better durability guarantees. 1377 1378 # # Please check https: //redis. io/topics/persistence for mo re information. 1379 1380 1381 1382 1383 appendonly no 獸 认 是 n 。 关 闭 ， 设 为 yes 就 打 开 a 。 久 化 支 持 # The base name Of the append only f

  - 使用默认写回策略，每秒钟

    - （无标题主题）　![主题图片](../images/f21c2a4ad949ccd5.png)

  - aof文件-保存路径

    - redis6

      - AOF保存文件的位置和RDB保存文件的位置一样，<br>都是通过redis.conf配置文件的 dir 配置

      - 官网文档
        > ![示意图](../images/ab211df90823ed62.png)<br>图片文字（OCR）：# The working directory. # The DB will be written inside this directory, with the filename specified # above using the ' dbfilename' configuration directive. # The Append Only File will alSO be created inside this directory. # NOte that you must specify a directory he re, not a file name. dir /my redig

    - redis7之后最新
      > <br>
      >
      > ![示意图](../images/855b2cb68be8fec8.png)<br>图片文字（OCR）：1410 1411 1412 1413 1414 1415 # FO r convenience, Redis stores all persistent append- only files in a dedicated # directory. The name Of the directory is determined by the appenddirname # configuration parameter. appenddirname "appendonlydir"

      - 最终路径
        > ![示意图](../images/2c559a1e555fc259.png)<br>图片文字（OCR）：497 498 # 499 500 501 # 502 503 # 504 # dir m redis dum files 505 d r /myredis 506 # The working directory. # The DB will be written inside this directory, with the filename specified # above using the ' dbfilename' configuration directive. # The Append Only File will alSO be c reated inside this directory. # NOte that ou must S ecify a directory he re, not a file name. 以 前 只 有 rdb 1409 # r convenience, Redis stores all persistent append- only files in a dedicated 1410 # d rectory. The name Of the directory is determined by the appenddirname 1411 # CO figuration parameter. 1412 1413 en lrname " a en on
        >
        > dir + appenddirname

  - aof文件-保存名称

    - redis6
      > <br>
      >
      > ![示意图](../images/866fc2ddf5a878fb.png)<br>图片文字（OCR）：1255 1257 1258 1269 1261 1262 1263 1264 1265 # The name of the append only file (default: appendfilename "appendonly ． aof" “ appendonly 。 ） # The fsync （ ） call tells the Operating System tO actually write data on disk instead Of waiting for more data in the output buffer. Some OS will really flush # data on disk, some other OS will just try tO dO it ASAP ． Redis supports three different modes:

      - 有且仅有一个

    - Redis7.0 Multi Part AOF的设计

      - 官网说明
        > ![示意图](../images/c44df9d33af3cd28.png)<br>图片文字（OCR）：Append-onIy file Snapshotting is not very durable. If your computer running Redis stops, your power line fails, or you accidentally kill 一 g your instance, the latest data written to Redis will be lost. While this may not be a big deal for some applications, there a re use cases for full durability, and in these cases Redis snapshotting alone is not a viable option. The append-only fi/e is a n alternative, fully-durable strategy for Redis. lt became available in 1 ． 1 ． You ca n tu rn 0 n the AOF in your config uration file: appendonly yes From now on, every time Redis receives a command that changes the dataset (e.g. SET ） it will append it to the AOF. When you restart Redis it will re-play the AOF to b 冚 》 d the state. Si nce Redis 7 ℃ ℃ ， Redis u se s a multi part AOF mechanism. That the original single AOF file SP lt lntO 3 S 》 mOSt 0 巳 》 eS base file represents a n initial (RDB 0 r AOF format) sna pshot of the data present when the AOF is rewritten. The incremental files contai ns incremental changes since the last base AO F file was created. All these files a re put in a separate di rectory and are tracked by a manifest

      - 从1到3
        > ![示意图](../images/44b7ca269c4bb860.png)<br>图片文字（OCR）：The base name Of the append only file. Redis 7 and n 汜 r u S e a set Of append- only files tO persist the dataset and changes applied tO it. There are tWO basic types Of files in u S 巳 8ase files 诩 hi 〔 h are a snapshot representing the complete state of the dataset at the time the file s created. 8ase files 〔 a n be either in the form Of RD8 〔 bina ry serialized 〕 0 r AOF (textual commands 〕 ． lncremental files 诩 h 主 〔 h contain additional commands that were applied tO the dataset following the previous file. ln addition ， manifest files are used to t rack the files and the order in which they were 〔 reated and should be applied. Append- only file names are created by Redis following a specific pattern. The file n a me S prefix is based on the appendfilename parameter ， followed by additional information about the sequence and type. For example ， if appendfilename set tO appendonly. aof ， the following file names could be derived ． appendonly. aof.l. base. rdb 3 s 3 base file. appendonly. aof. 1. in 〔 r. aof ， appendonly. aof. 乙 incr. aof as incremental files appendonly. 30f ． manifest 3 s 3 manifest file. :ppendfilename appendonly. aof'
        >
        > ![示意图](../images/8162b3dbcf07dd7f.png)<br>图片文字（OCR）：MP · AO 阝 实 现 方 案 概 述 顾 名 思 义 ， M P 一 旮 OF 就 是 将 原 来 的 个 AO F 文 亻 牛 扌 斥 分 砹 多 个 AO F 文 。 GMP-AOF 中 ， 我 们 将 AOF 分 为 一 种 类 型 分 别 为 ： · BASE. 表 示 基 础 A00 它 一 般 三 子 进 程 湮 过 写 产 生 ， 该 文 亻 牛 巅 多 只 有 一 个 。 · INCR: 表 亍 增 AOF ， 它 一 般 在 AO F RW 开 始 行 时 被 创 建 ， 该 文 亻 牛 可 能 存 在 多 个 。 · HISTORY: 示 历 史 AOF ， Z±BASE 和 INCR 〕 F 变 化 而 来 每 次 AOFR 轟 功 完 成 时 ， 本 次 AOFRW 之 前 对 应 的 B A S E 和 ] N C R AOF 都 将 变 为 H ] STOR HISTOR 、 ' 类 型 的 AOF 被 R is 茎 动 删 除 。 为 了 管 理 这 些 AOF 文 亻 牛 ， 我 们 引 入 了 一 个 man 爬 st 〔 清 望 ） 文 亻 牛 来 跟 踪 管 畦 些 AOF 。 同 时 ， 为 了 于 AOF 备 份 和 拷 贝 ， 我 们 将 所 有 的 粼 〕 F 文 亻 牛 和 mani st 文 件 放 入 一 个 獯 的 文 亻 牛 吕 景 中 ， 目景 名 æappenddirnameädN (Redis 7 ． 0 新 增 配 置 项 ） 决 定 。

        - base基本文件

        - incr增量文件

        - manifest清单文件

      - Redis7.0config 中对应的配置项
        > ![示意图](../images/d1216f6536ffda64.png)<br>图片文字（OCR）：1 2 3 4 5 6 7 8 9 19 appendfilename "appendonly. aof" appenddirnane "appendonlydir" ／ / ． 有 下 的 “ f 艾 ， 牛 亨 在 1. 基 本 文 件 appendonly 2 ． 增 量 文 件 appendonly appendonly 清 单 文 件 appendonly aof 1 ． base ． rdb aof 1 ． incr aof aof 2 ． incr aof aof manifest

- 正常恢复

  - 启动：设置Yes

    - 修改默认的appendonly no，改为yes

  - 写操作继续，生成aof文件到指定的目录
    > ![示意图](../images/5ca4bb2f9f589205.png)<br>图片文字（OCR）：root@zzyy:/myredis root@zzyy:/myredis/appendonlydir 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 [ rootazyy myredis] # redis- cli 一 a 111111 Warning: Using a password with on th 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > [ rootazyy myredis] # 127 ． 0 ． 0 ． 1 ： 6379 > optlon e command OK OK line interface may not be safe. set k1 v1 set k2 v2 0 redis 总 用 量 且 2 drwxr- xr- X rw- r- 一 r- rw- r- 一 r- 总 用 量 12 rw- r- 一 r- rw- r- 一 r- rw- r- 一 r- myredis] # pwd [ rootazyy myredis] # ll 1 root root 146 6 月 1 root root 107 6 月 1 root root 106593 6 月 亠 2 4 16 ： 24 appendonlydir 4 16 ： 24 dum 6379 ． rdb 4 15 ： 49 re 1S7. COn [ rootazyy myredis] # cd appendonlydir/ [ rootazyy appendonly 1 r [ rootazyy appendonlydir] # ll 1 root root 88 6 月 1 root root 81 6 月 1 root root 88 6 月 [ rootazyy appendonlydir] # [ rootazyy appendonlydir] # 囗 4 16 ： 2 4 16 ： 2 4 16 ： 2 appendonly. aof. 1 ． base. rdb appendonly. aof. 1 ． incr. aof appendonly. aof. manifest

  - 恢复1：重启redis然后重新加载，结果OK

  - 恢复2

    - 写入数据进redis，然后flushdb+shutdown服务器

    - 新生成了dump和aof

    - 备份新生成的aof.bak，然后删除dump/aof再看恢复
      > <br>
      >
      > ![示意图](../images/f10145beecb78b15.png)<br>图片文字（OCR）：[ rootazyy myredis] # pwd /myredis [ rootazyy myredis] # ll 总 用 量 且 2 drwxr- xr- X 146 6 月 4 16 ： 24 appendonlydir 1 root root 107 6 月 4 16 ： 30 dump6379. rdb 1 root root rw- r- 一 r- 1 root ro rw- r- 一 r- [ rootazyy myredis] # CP _ r appendonlydir appendonlydir_bak [ rootazyy myredis] # 总 用 量 且 2 drwxr- xr- X 146 6 月 4 16 ： 24 appendonlydir 1 root root drwxr- xr- X 146 6 月 4 16 ： 39 appendonlydir_bak 1 root root 107 6 月 4 16 ： 30 dump6379. rdb 1 root root rw- r- 一 r- redis7. conf 1 root ro rw- r- 一 r- [ rootazyy myredis] # rm _ rf appendonlydir [ rootazyy myredis] # [ rootazyy myredis] # ll 总 用 量 且 2 drwxr- xr- X 1 root root 1 root root rw- r- 一 r- rw- r- 一 r- [ rootazyy myredis] [ rootazyy myredis] 146 6 月 107 6 月 4 16 ： 39 appendonlydir_bak 4 16 ： 30 dump6379. rdb 4 15 ： 49 redis7. conf 1 root root 106593 6 rm 一 f dump6379. rdb

    - 重启redis然后重新加载试试？？？
      > <br>
      >
      > ![示意图](../images/c301000ee2bf37f6.png)<br>图片文字（OCR）：[ rootazyy myredis] # redis- server /myredis/redis7. conf [ rootazyy myredis] # redis- cli 一 a 111111 Warning: Using a password with 一 u' option on the command line interface may not be safe. 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > keys * （ empty array) 127 ． 0 ． 0 ． 七 6379 > get k1 （ nil) 0 127 ． 0 ． 0 ． 1 ： 6379 >

    - 停止服务器，拿出我们的备份修改后再重新启动服务器看看
      > ![示意图](../images/2513dcf204dba2bf.png)<br>图片文字（OCR）：总 用 量 108 drwxr- xr- X rw- r- 一 r- [ rootazyy myredis] # [ rootazyy myredis] # ll 总 用 量 108 drwxr- xr- X 1 root root 146 6 月 1 root root 106593 6 月 rw- r- 一 r- [ rootazyy myredis] # [ rootazyy myredis] # ll 146 6 月 4 16 ： 39 appendonlydir_bak 1 root root 1 root ro [ rootazyy myredis] # mv appendonlydir_bak appendonlydir 4 16 ： 39 appendonlydir 4 15 ： 49 redis7. conf
      >
      > ![示意图](../images/41a3f88799ddf658.png)<br>图片文字（OCR）：Wa rnlng: [ rootazyy myredis] # redis- server /myredis/redis7. conf [ rootazyy myredis] # redis- cli 一 a 127 ． 0 ． 0 ． 127 ． 0 ． 0 ． 七 6379 > Using a password with 七 6379 > keys * 111111 一 u' option on the command line interface may not be safe. 1 ） 2 " k1" " k2"

- 异常恢复

  - 故意乱写正常的AOF文件，<br>模拟网络闪断文件写error
    > vim /myredis/appendonlydir/appendonly.aof.1.incr.aof
    >
    > ![示意图](../images/07982f245fd8f8f3.png)<br>图片文字（OCR）：$ 2 k1 $ 2 $ 3 set k2 V2 * 5 $ 5 lpush list 09230nomaIjczxouOjp02 emlajdsopasjfdkjlkahahahahahaha. xixixixixiix, hello world, kkk

  - 重启 Redis 之后就会进行 AOF 文件的载入，发现启动都不行，o(╥﹏╥)o
    > <br>
    >
    > ![示意图](../images/d6e023392040b15c.png)<br>图片文字（OCR）：[ rootazyy myredis] # [ rootazyy myredis] # Could not connect to not connected> not connected> lsof Could not connect to not connected> redis Redis _ server redis- CIi 一 a /my redis/ redis7. conf 111111 at 127 ． 0 ． 0 ． 七 6379 ： _ 1: 6379 Redis at 127 ． 0 ． 0 ． 七 6379 ： erface may not be safe. Connection refused Connection refused

  - 异常修复命令：redis-check-aof --fix 进行修复
    > <br>
    >
    > ![示意图](../images/3a4cd595650e47d9.png)<br>图片文字（OCR）：[ rootazyy bin] # redis- check- aof _ fix /myredis/appendonlydir/appendonly. aof* Usa 巳 redis- check- aof _ fix 一 truncate- to- timestam timestam &lt;file. manifest file. aof> [ rootazyy bin] # [ rootazyy bin] # Start checking Old- Style AO F AOF /myredis/appendonlydir/appendonly. aof. 1 ． incr. aof format e r ro r AOF analyzed: filename=/myredis/appendonlydir/appendonly. aof. 1 ． incr. aof, size=283, Ok 一 up 一 tO ： 237 ， ok_up_to_line=57, diff=46 This will shrink the AOF /myredis/appendonlydir/appendonly. aof. 1 ． incr. aof from 283 bytes, with 46 bytes, tO 237 bytes Successfull truncated AO F myredis/appendonlydir/appendonly. aof. 1 ． incr. aof [ rootazyy bin] #
    >
    > <br>
    >
    > redis-check-aof --fix 进行修复

  - 重新OK
    > <br>
    >
    > ![示意图](../images/f33cb67546f9fa53.png)<br>图片文字（OCR）：[ rootazyy bin] # [ rootazyy bin] # Warn1ng: US1ng a 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 七 6379 > " k2" 2 ） " list" 3 ） 127 ． 0 ． 0 ． 七 6379 > redis- server /my redis/ redis7. conf redis- cli 一 a 111111 password with 一 u' option on the command line interface may not be safe.

#### 优势
> ![示意图](../images/907d2213a58a4fd3.png)<br>图片文字（OCR）：AOF advantages Using AOF Redis is much m ore du rable: you can have different fsync policies: no fsync at all, fsync every second, fsync at every q uery. With the default policy Of fsync every second, write performance is still great. fsync is performed using 3 background thread and the main th read will try hard tO perform writes when no fsync is in prog reSS, SO y00 can only lose on 已 second worth of writes. The AOF log is a n append-only log, SO there re no seeks, nor corruption problems if there is 3 power outage. Even if the 《 og ends with 3 n half-written command for some reason (disk full or other reasons) the redis-check-aof t00 《 is ab to fix it easily. Redis is able tO automatically rewrite the AOF in background when it gets t00 big. The rewrite is completely safe 3 S while Redis continues appending tO the 0 尾 file completely new one is produced with the minimal set Of operations needed tO create the current data set, and once this second file is ready Redis switches the tWO and starts appending tO the new one. AOF contains 3 log of 日 the operations one after the other i n 3 n easy tO understand and parse format. Y00 can even easily export 3 n AOF file. For instance eve n if you've accidentally flushed everything using the FLUSHALL command, as long as no rewrite Of the log was performed in the meantime, y00 can still save y00 r data set just by stopping the server, removing the latest command, and restarting Redis again.
>
> ![示意图](../images/241a3b71153142a1.png)<br>图片文字（OCR）：AOF 优 势 便 AOF R is 持 久 ： 您 可 以 不 同 的 fsync*%: 根 丕 不 fsyncs 每 秒 fsync 、 每 次 查 词 时 fsync. 便 每 秒 fsync 的 默 认 策 略 ， 写 入 性 能 仍 然 很 。 fsync 是 便 后 台 线 程 执 行 的 ， 当 没 有 fsync 正 在 进 行 主 线 程 将 努 力 行 写 入 ， 因 此 您 只 能 丢 失 一 秒 钟 的 写 入 。 · AOF 日 志 是 一 个 反 附 加 日 志 ， 因 此 不 会 出 现 寻 道 问 题 ， 也 不 会 在 断 电 时 出 现 损 坏 问 题 。 便 于 某 种 原 因 〔 磁 尉 已 满 或 耳 他 原 因 〕 日 志 以 写 一 半 的 命 令 结 尾 ， 工 具 也 能 够 轻 松 0 复 它 。 当 AOF 变 得 太 大 时 ， Redis 能 够 在 后 台 自 动 重 写 AOF. 重 写 是 完 全 全 的 因 为 当 Redis 继 续 附 加 到 旧 文 件 时 ， 会 便 总 创 建 当 前 数 据 集 所 的 少 作 隼 生 成 一 个 全 新 的 文 件 ， 一 旦 第 一 个 文 件 准 备 就 绪 ， Redis 就 会 切 嵝 两 者 并 开 始 附 加 到 新 的 那 一 个 · AOF 以 易 于 理 解 和 解 析 的 格 式 依 次 包 含 所 有 作 的 日 志 。 您 甚 至 可 以 轻 松 导 出 A （ 〕 F 文 僻 。 例 如 ， 便 您 不 小 心 便 总 该 FLIJS LL 命 令 刷 新 了 所 有 内 容 ， 只 要 在 此 间 淦 有 行 日 志 重 写 仍 然 可 以 通 过 停 止 版 务 器 删 除 新 命 令 卉 新 动 Redis 来 保 存 您 的 数 庭 隼 ．

- 更好的保护数据不丢失 、性能高、可做紧急恢复

#### 劣势
> ![示意图](../images/7319ec64538a59c3.png)<br>图片文字（OCR）：AOF disadvantages AOF files are usually bigger than the equivalent RDB files for the sa m e dataset. AOF can be slower than RDB depending 0 n the exact fsync policy. ln general with fsync set t0 every second performance is still very high, and with fsync disabled it should be exactly 3 s fast s RD3 even under high ad ． Still RD3 is ab t0 provide mo guarantees about the maximum latency even in the case Of huge write 《 03d ．
>
> ![示意图](../images/176072db26d5d00f.png)<br>图片文字（OCR）：AOF 缺 点 · AOF 文 件 通 总 比 相 同 数 据 隼 的 等 效 RD3 文 件 大 。 根 据 确 切 的 fsync* 略 ， A( 〕 F可能 比 RDB't*. 一 般 来 说 ， Efsync 设 为 每 性 能 仍 然 非 常 高 ， 并 且 在 禁 fsync 的 况 下 ， 即 便 在 高 负 载 下 它 也 应 该 与 RD8— 样 快。 便 在 巨 大 的 写 ． 入 負 载 的 情 况 下 ， RD 仍 然 能 够 提 供 关 于 大 延 迟 的 更 多 证 。

- 相同数据集的数据而言aof文件要远大于rdb文件，恢复速度慢于rdb

- aof运行效率要慢于rdb,每秒同步策略效率较好，不同步效率和rdb相同

#### AOF重写机制

- 是什么
  > 由于AOF持久化是Redis不断将写命令记录到 AOF 文件中，随着Redis不断的进行，AOF 的文件会越来越大，
  >
  > 文件越大，占用服务器内存越大以及 AOF 恢复要求时间越长。
  >
  > <br>
  >
  > 为了解决这个问题，Redis新增了重写机制，当AOF文件的大小超过所设定的峰值时，Redis就会**自动**启动AOF文件的内容压缩，
  >
  > 只保留可以恢复数据的最小指令集
  >
  > 或者
  >
  > 可以手动使用命令 bgrewriteaof 来重新。

  - 官网
    > ![示意图](../images/8c743325e80755ff.png)<br>图片文字（OCR）：Si nce Redis 7 ℃ ℃ ， Redis u se s a multi part AOF mechanism. That the original single AOF file is split intO base file ()t most on 引 and incremental files (there may be mo than one). The base file represents a n initial (RDB 0 r AOF format) sna pshot of the data present when the AOF is rewritten. The incremental files contai ns incremental changes since the last base AO F file was created. All these files a re put in a separate directory and are tracked by a manifest Log rewriting The AOF gets bigger and bigger as write operations are performed. For example, if you are incrementing a counter 100 times, you'll end u p with a single key in your dataset containing the final “ 地 but 100 entries i n your AOF. 99 of those entries are not needed t0 rebu ild the The rewrite is completely safe. While Redis continues appending tO the 0 》 d 川 0 a completely new one is produced with the minimal set Of operations needed tO create the current data set, and once this second file is ready Redis switches the tWO and sta rts appending tO the neVV
    >
    > ![示意图](../images/f91394c6d45f7909.png)<br>图片文字（OCR）：SO Red is SL 」 pports a n interesting featL 」 re: it is able tO rebuild the AOF in the backg rou nd without interru pting service tO clients. Whenever you BGREWRITEAOF ， Redis WiII write the shortest seq uence Of commands needed tO rebuild the current dataset in memory. 什 you're using the AOF with Red is 2 ． 2 you'll need tO r u n BGREWRITEAOF from time to ti me. Si nce Redis 2 ． 4 is able tO trigger 《 og rewriting automatically (see the exa mple configuration file for information). Si nce Redis 7 ℃ ℃ ， when a n AOF rewrite is scheduled, The Redis parent process opens a new incremental AOF file to continue writing. The child process executes the rewrite logic and generates a new base AOF. Redis will use a temporary manifest file tO track the newly generated base file and incremental file. When they a re ready, Redis will perform a n atomic replacement operation tO make this temporary manifest file take effect. 貊 order tO avoid the problem of creating many incremental files in case Of repeated failures and retries of a n AOF rewrite, Redis introd uces a n AOF rewrite limiting mechanism tO e n su re that failed AOF SlOWer SlOVVer

  - 一句话

    - 启动AOF文件的内容压缩，只保留可以恢复数据的最小指令集。

- 触发机制

  - 官网默认配置
    > ![示意图](../images/35cd7e2ca519d580.png)<br>图片文字（OCR）：# Automatic rewrite Of the append only file. # Redis is able tO automatically rewrite the log file implicitly calling # BGREWRITEAOF when the AOF log size g rows by the specified percentage. # This is how it works: Redis remembers the size of the AOF file after the # latest rewrite （ if no rewrite has happened since the restart, the size Of # the AOF at startup is used) ． ThiS base Size iS compared tO current size. If current Size iS # bigger than the specified percentage, the rewrite is triggered. AISO # you need tO specify a minimal size for the AOF file tO be rewritten, this # is useful tO avoid rewriting the AOF file even if the percentage increase # is reached but it is still pretty small. # Specify a percentage Of zero in order tO disable the automatic AOF rewrite feature. utO- aof- rew rite- percentage 100 utO- aof- rew rite- min- Size 64mb
    >
    > 注意 ，同时满足，且的关系才会触发
    >
    > 1 根据上次重写后的aof大小，判断当前aof大小是不是增长了1倍
    >
    > 2 重写时满足的文件大小
    >
    > <br>

  - 自动触发

    - 满足配置文件中的选项后，Redis会记录上次重写时的AOF大小，<br>默认配置是当AOF文件大小是上次rewrite后大小的一倍且文件大于64M时

  - 手动触发

    - 客户端向服务器发送bgrewriteaof命令

- 案例说明

  - 需求说明
    > 启动AOF文件的内容压缩，只保留可以恢复数据的最小指令集。
    >
    > **举个例子：**比如有个key
    >
    > 一开始你  set k1 v1
    >
    > 然后改成  set k1 v2
    >
    > 最后改成  set k1 v3
    >
    > 如果不重写，那么这3条语句都在aof文件中，内容占空间不说启动的时候都要执行一遍，共计3条命令；
    >
    > 但是，我们实际效果只需要set k1 v3这一条，所以，
    >
    > 开启重写后，只需要保存set k1 v3就可以了只需要保留最后一次修改值，相当于给aof文件瘦身减肥，性能更好。
    >
    > AOF重写不仅降低了文件的占用空间，同时更小的AOF也可以更快地被Redis加载。

  - 需求验证

    - 启动AOF文件的内容压缩，只保留可以恢复数据的最小指令集。

  - 步骤

    - 前期配置准备

      - 开启aof

        - （无标题主题）　![主题图片](../images/03aca0a411bba19a.png)

      - 重写峰值修改为1k
        > <br>
        >
        > ![示意图](../images/f9e4f22ffd1b4dfc.png)<br>图片文字（OCR）：autO- aof- rew rite- min- Size

      - 关闭混合，设置为no
        > <br>
        >
        > ![示意图](../images/6854fef8867d60ec.png)<br>图片文字（OCR）：# Redis can create append- only base files in either RDB 0 r AOF formats. Using # the RDB format is always faster and mo re efficient, and disabling it is only # supported for backward compatibilitv DurDOSes. aof- use- rdb- preamble no 嘞 - 一 獸 认 yes ， 改 为 n 。

      - 删除之前的全部aof和rdb，清除干扰项

    - 自动触发案例01

      - 完成上述正确配置，重启redis服务器，<br>执行set k1 v1查看aof文件是否正常
        > ![示意图](../images/52714444ea583c9e.png)<br>图片文字（OCR）：[ rootazyy myredis] # [ rootazyy myredis] # 127 ． 0 ． 0 ． 七 6379 > keys （ empty array) redis _ server redis- CIi 一 a /myredis/ redis7. conf 111111 一 u' option on the 127 ． 0 ． 0 ． 1 ： 6379 > set k1 VI
        >
        > <br>
        >
        > ![示意图](../images/04cdad1f68ecdfd3.png)<br>图片文字（OCR）：# pwd /myredis/appendonlydir ZYY appen on y 1 r] # ll r00 总 用 量 8 1 root root 0 11 月 rw- r- 一 r- 1 root root 52 11 月 rw- r- 一 r- 1 root root 88 11 月 rw- r- 一 r- [ rootazyy appendonlydir] # 17 10 ： 23 appendonly. aof. 1 ． base. aof 17 10 ： 23 appendonly. aof. 1 ． incr. aof 17 10 ： 23 appendonly. aof. manifest

      - 查看三大配置文件

        - 复习配置项
          > ![示意图](../images/d1216f6536ffda64.png)<br>图片文字（OCR）：1 2 3 4 5 6 7 8 9 19 appendfilename "appendonly. aof" appenddirnane "appendonlydir" ／ / ． 有 下 的 “ f 艾 ， 牛 亨 在 1. 基 本 文 件 appendonly 2 ． 增 量 文 件 appendonly appendonly 清 单 文 件 appendonly aof 1 ． base ． rdb aof 1 ． incr aof aof 2 ． incr aof aof manifest

        - 本次操作
          > ![示意图](../images/cfc93978bfe6724a.png)<br>图片文字（OCR）：_ rw- r- 一 r- 一 1 root root 0 11 月 17 10 ： 23 appendonly. aof. 1 ． base. aof rw- r- 一 r- 一 1 root root 52 11 月 17 10 ： 23 appendonly. aof. 1 ． incr. aof rw- r- 一 r- 一 1 root root 88 11 月 17 10 ： 23 appendonly. aof. manifest [ rootazyy appendonlydir] # [ rootazyy appendonlydir] # 一 file appendonly. aof. 1 ． base. aof seq 1 type b file appendonly. aof. 1 ． incr. aof seq 1 type i [ rootazyy appendonlydir] # [ rootazyy appendonlydir] # cat appendonly. aof. 1 ． incr. aof $ 6 SELECT 0 * 3 $ 3 set k1 [ rootazyy appendonlydir] # cat appendonly. aof. 1 ． base. aof [ rootazyy appendonlydir] #

      - k1不停1111111暴涨
        > ![示意图](../images/10c686ebe0d85517.png)<br>图片文字（OCR）：root@》 z 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 root@zzyy:/myredis/appendonlydir 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 OK OK OK OK set set set set k1 k1 k1 k1 11111111111111111111111111111111111111111111 [ rootazyy 总 用 量 8 11111111111111111111111111111111111111111111 _ rw- r- _ r- rw- r- 一 r- 11111111111111111111111111111111111111111111 _ rw- r- _ r- 11111111111111111111111111111111111111111111 总 用 量 8 appendonlydir] # ll 1 root root 1 root root 52 11 1 root root 88 11 月 对 同 一 个 ， 不 停 的 重 叟 佰 11111 文 件 悒 悒 变 大 ， 到 佰 后 启 动 重 写 机 制 [ rootazyy appendonlydir] 1 root root rw- r- 一 r- 1 root root 348 rw- r- 一 r- 1 root root 88 rw- r- 一 r- [ rootazyy appendonlydir] # ll 11 月 11 0 17 10 ： 23 a endonl ． aof. 1 ． incr. aof 17 10 ： 23 appendonly. aof. manifest 17 10 ： 27 a endonl ． aof. 1 ． incr. aof 17 10 ： 23 appen on y. ao manl es

      - 重写触发
        > ![示意图](../images/dd6c4a1c79707ca5.png)<br>图片文字（OCR）：rw- r- 一 r- rw- r- 一 r- rw- r- 一 r- 总 用 量 12 36 appendonly. aof. 2 ． base. aof rw- r- 一 r- rw- r- 一 r- $ 6 SELECT SET $ 2 k1 $ 46 1 root root 0 11 月 1 root root 940 11 月 1 root root 88 11 月 [ rootazyy appendonlydir] # [ rootazyy appendonlydir] # ll 1 root root 97 11 月 1 root root 171 11 月 1 root root 88 11 月 [ rootazyy appen on y 1 r] # 17 17 17 17 17 17 10 ： 10 ： 10 ： 10 ： 10 ： 23 appendonly. 35 appendonly. aof. 23 appendonly. 36 appendonly. aof. 10 ： 36 a endonl ． aof ao ao ． 1 ． ase. ao 生 incr. aof an1 eS 2 ． incr. aof 。 manifest cat appen on y. ao ． 2 ． ase. ao 1111111111111111111111111111111111111111111111 [ rootazyy appen on y 1 r] # cat appen on y. ao ． 2 ． lncr. ao

    - 手动触发案例02

      - 客户端向服务器发送bgrewriteaof命令
        > ![示意图](../images/6437d340440c43ec.png)<br>图片文字（OCR）：root@zzyy:/myredis/appendonlydir 文 件 （ F 〕 编 辑 罔 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 〕 127 ． 0 ． 0 ． 七 6379 > set k3 V3 127 ． 0 ． 0 ． 七 6379 > bgrewriteaof 36 appendonly. aof. 2 ． base. aof Back round a end onl file rewritin started 127 ． 0 ． 0 ． 七 6379 > 文 件 （ F 〕 编 辑 （ E 〕 查 看 （ v 〕 搜 索 （ s 〕 终 端 (T) 帮 助 （ H 总 用 量 12 rw- r- 一 r- rw- r- 一 r- rw- r- 一 r- 总 用 量 12 rw- r- 一 r- rw- r- 一 r- rw- r- 一 r- 总 用 量 8 rw- r- 一 r- rw- r- 一 r- rw- r- 一 r- [ rootazyy appendonlydir] # ll 1 root root 97 1 root root 171 1 root root 88 [ rootazyy appendonlydir] # ll 1 root root 97 1 root root 200 1 root root 88 [ rootazyy appendonlydir] # ll 1 root root 126 1 root root 0 1 root root 88 [ rootazyy appendonlydir] # 11 月 11 月 11 月 11 11 11 月 11 11 月 11 月 0 17 17 17 17 17 17 17 17 17 36 appendonly. aof. 36 appendonly. aof 10 ： 36 a endonl ． aof. 2 ． base. aof 10 ： 39 a endonl ． aof. 36 appendonly. aof 10 ： 41 a endonl ． aof. 3 ． base. aof 10 ： 41 a endonl ． aof 41 appen on Y• 10 ： 10 ： 10 ： 10 ： 10 ： ao 2 ． incr. aof 。 manifest 2 ． incr. aof 。 manifest 3 ． incr. aof 。 manl est

    - 结论
      > <br>
      >
      > ![示意图](../images/cd6d9011c2ba1399.png)<br>图片文字（OCR）：也 就 是 说 AOF 文 件 重 写 并 不 是 对 原 文 件 进 行 重 新 整 理 ， 而 是 直 接 i 又 服 务 器 现 有 的 键 亻 酮 寸 ， 然 后 用 一 条 命 令 去 代 替 之 前 记 录 这 个 键 值 对 的 多 条 命 令 ， 生 成 一 个 新 的 文 件 后 去 替 换 原 来 的 AOF 文 件 。 AOF 文 《 牛 重 写 鞅 发 机 制 ： 通 过 redis.conf 置 文 牛 中 的 auto-aof-rewrite-pet ℃ entage ： 默 认 值 为 1 開 ， 以汲@L」 t0 30f 一 rewrite min-size: 64mb 配 凿 也 就 疋 说 默 讠 人 Redis 会 记 录 上 次 写 时 的 AOF 大 小 ， 默 认 配 置 是 当 AOF 文 件 大 小 是 上 次 rewrite 后 大 小 的 一 倍 且 文 件 大 于 64M 时 触 发

- 重写原理
  > <br>
  >
  > 1：在重写开始前，redis会创建一个“重写子进程”，这个子进程会读取现有的AOF文件，并将其包含的指令进行分析压缩并写入到一个临时文件中。
  >
  > <br>
  >
  > 2：与此同时，主进程会将新接收到的写指令一边累积到内存缓冲区中，一边继续写入到原有的AOF文件中，这样做是保证原有的AOF文件的可用性，避免在重写过程中出现意外。
  >
  > <br>
  >
  > 3：当“重写子进程”完成重写工作后，它会给父进程发一个信号，父进程收到信号后就会将内存中缓存的写指令追加到新AOF文件中
  >
  > <br>
  >
  > 4：当追加结束后，redis就会用新AOF文件来代替旧AOF文件，之后再有新的写指令，就都会追加到新的AOF文件中
  >
  > <br>
  >
  > 5：重写aof文件的操作，并没有读取旧的aof文件，而是将整个内存中的数据库内容用命令的方式重写了一个新的aof文件，这点和快照有点类似

#### AOF优化配置项详解

- 配置文件APPEND ONLY MODE模块
  > ![示意图](../images/c31f3b39ac854896.png)<br>图片文字（OCR）：配 置 指 令 appendonly appendfilename appendfsync no-appendfsync-on-rewrite auto-aof-rewrite- percentage auto-aof-rewrite-min-size 配 含 义 是 否 开 启 aof 文 件 名 称 同 步 方 式 aof 重 写 期 间 是 否 同 步 重 写 触 发 配 置 、 文 件 重 与 策 略 配 置 示 例 appendonly yes appendfilename appendonly.aof" everysec/always/no no-appendfsync-on-rewrite no auto-aof-rewrite-percentage 100 auto-aof-rewrite-mi n-size 64mb

#### 小总结
> ![示意图](../images/03f3bfa53e344da6.png)<br>图片文字（OCR）：命 今 请 求 客 户 端 AOF 服 务 器 网 络 协 议 格 式 的 命 令 内 容 AOF 文 件 AOF 文 件 时 一 个 只 进 行 追 加 的 日 志 文 件 Redis 可 以 在 AOF 文 件 体 积 变 得 过 大 时 ， 自 动 地 在 后 台 对 AOF 进 行 重 厶 OF 文 件 有 序 地 保 存 了 对 数 据 库 执 行 的 所 有 与 入 操 作 ， 这 些 写 人 操 作 以 Redis 协 议 的 格 式 保 存 ， 因 此 AOF 文 件 的 内 容 非 常 容 易 被 人 读 懂 ， 对 文 件 进 行 分 析 也 很 轻 松 对 于 相 同 的 数 据 集 来 说 ， AOF 文 件 的 体 积 通 常 要 大 于 RDB 文 件 的 体 积 根 据 所 使 用 的 fsync 策 略 ， AOF 的 速 度 可 能 会 慢 于 RDB

## RDB-AOF混合持久化

### 官网建议
> ![示意图](../images/8a0546e82e453fd2.png)<br>图片文字（OCR）：O k, so what should 丨 use? The general indicatio ou should use both ersistence methods is if 0 u wanta de ree of data safety comparable tO what POStg reSQL ca n provide you. If you ca re a lOt about your data, but still ca n 《 ive with a few min utes of data loss i n case Of disasters, you can simply use RD3 alone. There a re many users using AOF alone, but we discourage it since tO have a n RDB sna pshOt from time tO time is a great idea for dOing database backups, for faster restarts, and in the event Of bugs i n the AOF engine. The following sections will illustrate a few m ore details a bout the tWO persistence models.

### rdb vs aof

#### 问题

- 可否共存？

- 如果共存听谁的？

#### 官网文档
> <br>
>
> ![示意图](../images/842d9f57004dfd75.png)<br>图片文字（OCR）：1361 1362 # By default Redis asynchronously dumps the dataset on disk. This mode is 1363 # good enough in many applications, but an issue with the Redis process 0 r 1364 # a power outage may result intO a few minutes Of writes lost （ depending on 1365 # the configured save points) 1366 1367 # The Append 0nly File is an alternative persistence mode that provides 1368 # much better durability. FO r instance using the default data fsync policy 1369 # （ see later in the config file) Redis can lose just one second Of writes in a 1370 dramatic event like a server power outage, 0 r a single write if something 1371 # wrong with the Redis process itself happens, but the operating system is 1372 # still running correctly. 1373 1374 # # AO F and RDB persistence can be enabled at the same time without problems. 1375 # If the AO F is enabled on startup Redis will load the AOF, that is the file 1376 # with the better durabilit ua rantees. 1377 1378 # # Please check https: //redis. io/topics/persistence for mo re information. 1379 1380 appendonly yes 1381 1382 # The base name Of the append only file. 1383

#### 数据恢复顺序和加载流程
> ![示意图](../images/579ca2e1b3964b57.png)<br>图片文字（OCR）：在 同 时 开 启 rdb 和 aof 持 久 化 时 ， 重 启 时 只 会 加 载 aof 文 件 ， 不 会 加 载 rdb 文 件
>
> ![示意图](../images/59acc94d1e349476.png)<br>图片文字（OCR）：载 AOF 文 亻 牛 redis 存 ZAOF 载 R B 启 动 成 功 启 动 荚 在 RDa

### 你怎么选？用那个？

#### RDB持久化方式能够在指定的时间间隔能对你的数据进行快照存储

#### AOF持久化方式记录每次对服务器写的操作,当服务器重启的时候会重新执行这些<br>命令来恢复原始的数据,AOF命令以redis协议追加保存每次写的操作到文件末尾.

### 同时开启两种持久化方式

#### 在这种情况下,当redis重启的时候会优先载入AOF文件来恢复原始的数据,<br>因为在通常情况下AOF文件保存的数据集要比RDB文件保存的数据集要完整.

#### RDB的数据不实时，同时使用两者时服务器重启也只会找AOF文件。那要不要只使用AOF呢？<br>作者建议不要，因为RDB更适合用于备份数据库(AOF在不断变化不好备份)，留着rdb作为一个万一的手段。

### 推荐方式

#### RDB+AOF混合方式
> 结合了RDB和AOF的优点，既能快速加载又能避免丢失过多的数据。
>
> ![示意图](../images/87eb213a68ff9a05.png)
>
> 1 开启混合方式设置
>
> 设置aof-use-rdb-preamble的值为 yes   yes表示开启，设置为no表示禁用
>
> 2 RDB+AOF的混合方式---------> 结论：RDB镜像做全量持久化，AOF做增量持久化
>
> 先使用RDB进行快照存储，然后使用AOF持久化记录所有的写操作，当重写策略满足或手动触发重写的时候，将最新的数据存储为新的RDB记录。这样的话，重启服务的时候会从RDB和AOF两部分恢复数据，既保证了数据完整性，又提高了恢复数据的性能。简单来说：混合持久化方式产生的文件一部分是RDB格式，一部分是AOF格式。**----》AOF包括了RDB头部+AOF混写**
>
> ![示意图](../images/e605f16a8b40e45a.png)<br>图片文字（OCR）：前 置 ： 之 须 开 AOF appendonly.aof RDB 格 式 AOF 格 式 开 始 持 久 化 的 ， 增 暈 AOF

## 纯缓存模式

### 同时关闭RDB+AOF

#### save ""

- 禁用rdb

- 禁用rdb持久化模式下，我们仍然可以使用命令save、bgsave生成rdb文件

#### appendonly no

- 禁用aof

- 禁用aof持久化模式下，我们仍然可以使用命令bgrewriteaof生成aof文件

