# Redis持久化

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis持久化

> [返回总目录](../README.md) · [返回分支](README.md)


## 总体介绍

### 官网地址
https://redis.io/docs/manual/persistence/

<br>

![示意图](./images/ch05-001.png)

#### https://redis.io/docs/manual/persistence/

### 为什么需要持久化

## 持化双雄

### 一图
![示意图](./images/ch05-002.png)

### RDB（Redis DataBase）

#### 官网介绍
![示意图](./images/ch05-003.png)

RDB（Redis 数据库）：RDB 持久性以指定的时间间隔执行数据集的时间点快照。

<br>

#### 是什么

- 在指定的时间间隔，执行数据集的时间点快照
  <br>
  
  <br>
  
  实现类似照片记录效果的方式，就是把某一时刻的数据和状态以文件的形式写到磁盘上，也就是
  
  快照。这样一来即使故障宕机，快照文件也不会丢失，数据的可靠性也就得到了保证。
  
  这个快照文件就称为RDB文件(dump.rdb)，其中，RDB就是Redis DataBase的缩写。

#### 能干嘛

- 在指定的时间间隔内将内存中的数据集快照写入磁盘，<br>也就是行话讲的Snapshot内存快照，它恢复时再将硬盘<br>快照文件直接读回到内存里

- 一锅端

  - Redis的数据都在内存中，保存备份时它执行的是全量快照，<br>也就是说，把内存中的所有数据都记录到磁盘中，一锅端

- Rdb保存的是dump.rdb文件

#### 案例演示

- 需求说明
  ![示意图](./images/ch05-004.png)
  
  RDB保存到磁盘的文件叫dump.rdb

- 配置文件(6 VS 7)

  - Redis6.0.16以下
    ![示意图](./images/ch05-005.png)
    ![示意图](./images/ch05-006.png)

  - Redis6.2以及Redis-7.0.0
    <br>
    
    ![示意图](./images/ch05-007.png)

- 操作步骤

  - 自动触发

    - Redis7版本，按照redis.conf里配置的save &lt;seconds> &lt;changes>
      <br>
      
      ![示意图](./images/ch05-008.png)

    - 本次案例5秒2次修改
      <br>
      
      ![示意图](./images/ch05-009.png)

    - 修改dump文件保存路径
      默认
      
      ![示意图](./images/ch05-010.png)
      
      自定义修改的路径且可以进入redis里用CONFIG GET dir获取目录
      
      ![示意图](./images/ch05-011.png)
      ![示意图](./images/ch05-012.png)

    - 修改dump文件名称
      ![示意图](./images/ch05-013.png)

    - 触发备份

      - 第1种情况　![图标](./images/ch05-014.png) 标记：自定义图标、自定义图标图片1
        <br>
        
        ![示意图](./images/ch05-015.png)

      - 第2种情况　![图标](./images/ch05-016.png) 标记：自定义图标、自定义图标图片1
        <br>
        
        ![示意图](./images/ch05-017.png)

    - 如何恢复

      - 将备份文件 (dump.rdb) 移动到 redis 安装目录并启动服务即可

      - 备份成功后故意用flushdb清空redis，看看是否可以恢复数据　![图标](./images/ch05-018.png) 标记：自定义图标、自定义图标图片1
        ![示意图](./images/ch05-019.png)

        - 结论

          - 执行flushall/flushdb命令也会产生dump.rdb文件，但里面是空的，无意义

      - 物理恢复，一定服务和备份分机隔离　![图标](./images/ch03-006.png) 标记：自定义图标、自定义图标图片1
        ![示意图](./images/ch05-020.png)
        
        备注：不可以把备份文件dump.rdb和生产redis服务器放在同一台机器，必须分开各自存储，
        
        以防生产机物理损坏后备份文件也挂了。

  - 手动触发

    - save和bgsave

      - Redis提供了两个命令来⽣成RDB⽂件，<br>分别是save和bgsave
        <br>
        
        ![示意图](./images/ch05-021.png)

      - Save

        - 在主程序中执⾏会阻塞当前redis服务器，直到持久化工作完成<br>执行save命令期间，Redis不能处理其他命令，线上禁止使用

        - 案例
          ![示意图](./images/ch05-022.png)
          
          ![示意图](./images/ch05-023.png)

      - BGSAVE(默认)

        - Redis会在后台异步进行快照操作，不阻塞<br>快照同时还可以响应客户端请求,该触发方式<br>会fork一个子进程由子进程复制持久化过程

        - 官网说明
          ![示意图](./images/ch05-024.png)

        - Redis会使用bgsave对当前内存中的所有数据做快照，<br>这个操作是子进程在后台完成的，这就允许主进程同时可以修改数据。

        - fork是什么？

          - 各位熟悉的
            <br>
            
            ![示意图](./images/ch05-025.png)

          - 操作系统角度
            - 在Linux程序中，fork()会产生一个和父进程完全相同的子进程，但子进程在此后多会exec系统调用，出于效率考虑，尽量避免膨胀。

        - 案例
          ![示意图](./images/ch05-026.png)
          
          <br>
          
          ![示意图](./images/ch05-027.png)

        - LASTSAVE

          - 可以通过lastsave命令获取最后一次成功执行快照的时间

          - 案例
            ![示意图](./images/ch05-028.png)
            
            <br>
            
            <br>
            
            ![示意图](./images/ch05-029.png)

#### 优势

- 官网说明
  ![示意图](./images/ch05-030.png)
  
  ![示意图](./images/ch05-031.png)

- 小总结

  - 适合大规模的数据恢复

  - 按照业务定时备份

  - 对数据完整性和一致性要求不高

  - RDB 文件在内存中的加载速度要比 AOF 快得多

#### 劣势

- 官网说明
  ![示意图](./images/ch05-032.png)
  
  ![示意图](./images/ch05-033.png)

- 小总结

  - 在一定间隔时间做一次备份，所以如果redis意外down掉的话，就<br>会丢失从当前至最近一次快照期间的数据，快照之间的数据会丢失

  - 内存数据的全量同步，如果数据量太大会导致I/0严重影响服务器性能

  - RDB依赖于主进程的fork，在更大的数据集中，这可能会导致服务请求的瞬间延迟。<br>fork的时候内存中的数据被克隆了一份，大致2倍的膨胀性，需要考虑

- 数据丢失案例

  - 正常录入数据
    ![示意图](./images/ch05-034.png)

  - kill -9故意模拟意外down机
    <br>
    
    ![示意图](./images/ch05-035.png)

  - redis重启恢复，查看数据是否丢失
    <br>
    
    ![示意图](./images/ch05-036.png)

#### 如何检查修复dump.rdb文件
<br>

![示意图](./images/ch05-037.png)

#### 哪些情况会触发RDB快照

- 配置文件中默认的快照配置

- 手动save/bgsave命令

- 执行flushall/flushdb命令也会产生dump.rdb文件，但里面是空的，无意义

- 执行shutdown且没有设置开启AOF持久化

- 主从复制时，主节点自动触发

#### 如何禁用快照

- 动态所有停止RDB保存规则的方法：redis-cli config set save ""

- 快照禁用
  <br>
  
  ![示意图](./images/ch05-038.png)

#### RDB优化配置项详解

- 配置文件SNAPSHOTTING模块

  - save &lt;seconds> &lt;changes>

  - dbfilename

  - dir

  - stop-writes-on-bgsave-error
    <br>
    
    ![示意图](./images/ch05-039.png)
    
    <br>
    
    默认yes如果配置成no，表示你不在乎数据不一致或者有其他的手段发现和控制这种不一致，那么在快照写入失败时，也能确保redis继续接受新的写请求

  - rdbcompression
    ![示意图](./images/ch05-040.png)
    
    默认yes
    对于存储到磁盘中的快照，可以设置是否进行压缩存储。如果是的话，redis会采用LZF算法进行压缩。<br>如果你不想消耗CPU来进行压缩的话，可以设置为关闭此功能

  - rdbchecksum
    <br>
    
    ![示意图](./images/ch05-041.png)
    
    <br>
    
    默认yes
    在存储快照后，还可以让redis使用CRC64算法来进行数据校验，但是这样做会增加大约10%的性能消耗，如果希望获取到最大的性能提升，可以关闭此功能

  - rdb-del-sync-files
    <br>
    
    ![示意图](./images/ch05-042.png)
    
    <br>
    
    rdb-del-sync-files：在没有持久性的情况下删除复制中使用的RDB文件启用。默认情况下no，此选项是禁用的。

#### 小总结
![示意图](./images/ch05-043.png)

### AOF（Append Only File）

#### 官网介绍
![示意图](./images/ch05-044.png)

#### 是什么

- 以日志的形式来记录每个写操作，将Redis执行过的所有写指令记录下来(读操作不记录)，<br>只许追加文件但不可以改写文件，redis启动之初会读取该文件重新构建数据，换言之，redis<br>重启的话就根据日志文件的内容将写指令从前到后执行一次以完成数据的恢复工作

- 默认情况下，redis是没有开启AOF(append only file)的。<br>开启AOF功能需要设置配置：appendonly yes 

#### 能干嘛
<br>

![示意图](./images/ch05-045.png)

#### Aof保存的是appendonly.aof文件

#### AOF持久化工作流程
![示意图](./images/ch05-046.png)

| 1 | Client作为命令的来源，会有多个源头以及源源不断的请求命令。 |
| --- | --- |
| 2 | 在这些命令到达Redis Server 以后并不是直接写入AOF文件，会将其这些命令先放入AOF缓存中进行保存。这里的AOF缓冲区实际上是内存中的一片区域，存在的目的是当这些命令达到一定量以后再写入磁盘，避免频繁的磁盘IO操作。 |
| 3 | AOF缓冲会根据AOF缓冲区***同步文件的三种写回策略***将命令写入磁盘上的AOF文件。 |
| 4 | 随着写入AOF内容的增加为避免文件膨胀，会根据规则进行命令的合并(又称***AOF重写)***，从而起到AOF文件压缩的目的。 |
| 5 | 当Redis Server 服务器重启的时候会从AOF文件载入数据。 |

#### AOF缓冲区三种写回策略

- 三种写回策略
  ![示意图](./images/ch05-047.png)

  - Always

    - 同步写回，每个写命令执行完立刻同步地将日志写回磁盘

  - everysec

    - 每秒写回，每个写命令执行完，只是先把日志写到AOF文件的内存缓冲区，每隔1秒把缓冲区中的内容写入磁盘

  - no

    - 操作系统控制的写回，每个写命令执行完，只是先把日志写到AOF文件的内存缓冲区，由操作系统<br>决定何时将缓冲区内容写回磁盘

- 三种写回策略小总结update
  <br>
  
  ![示意图](./images/ch05-048.png)

#### 案例演示和说明<br>AOF配置/启动/修复/恢复

- 配置文件说明(6 VS 7)

  - 如何开启aof
    ![示意图](./images/ch05-049.png)
    
    ![示意图](./images/ch05-050.png)

  - 使用默认写回策略，每秒钟

    - （无标题主题）　![主题图片](./images/ch05-051.png)

  - aof文件-保存路径

    - redis6

      - AOF保存文件的位置和RDB保存文件的位置一样，<br>都是通过redis.conf配置文件的 dir 配置

      - 官网文档
        ![示意图](./images/ch05-052.png)

    - redis7之后最新
      <br>
      
      ![示意图](./images/ch05-053.png)

      - 最终路径
        ![示意图](./images/ch05-054.png)
        
        dir + appenddirname

  - aof文件-保存名称

    - redis6
      <br>
      
      ![示意图](./images/ch05-055.png)

      - 有且仅有一个

    - Redis7.0 Multi Part AOF的设计

      - 官网说明
        ![示意图](./images/ch05-056.png)

      - 从1到3
        ![示意图](./images/ch05-057.png)
        
        ![示意图](./images/ch05-058.png)

        - base基本文件

        - incr增量文件

        - manifest清单文件

      - Redis7.0config 中对应的配置项
        ![示意图](./images/ch05-059.png)

- 正常恢复

  - 启动：设置Yes

    - 修改默认的appendonly no，改为yes

  - 写操作继续，生成aof文件到指定的目录
    ![示意图](./images/ch05-060.png)

  - 恢复1：重启redis然后重新加载，结果OK

  - 恢复2

    - 写入数据进redis，然后flushdb+shutdown服务器

    - 新生成了dump和aof

    - 备份新生成的aof.bak，然后删除dump/aof再看恢复
      <br>
      
      ![示意图](./images/ch05-061.png)

    - 重启redis然后重新加载试试？？？
      <br>
      
      ![示意图](./images/ch05-062.png)

    - 停止服务器，拿出我们的备份修改后再重新启动服务器看看
      ![示意图](./images/ch05-063.png)
      
      ![示意图](./images/ch05-064.png)

- 异常恢复

  - 故意乱写正常的AOF文件，<br>模拟网络闪断文件写error
    vim /myredis/appendonlydir/appendonly.aof.1.incr.aof
    
    ![示意图](./images/ch05-065.png)

  - 重启 Redis 之后就会进行 AOF 文件的载入，发现启动都不行，o(╥﹏╥)o
    <br>
    
    ![示意图](./images/ch05-066.png)

  - 异常修复命令：redis-check-aof --fix 进行修复
    <br>
    
    ![示意图](./images/ch05-067.png)
    
    <br>
    
    redis-check-aof --fix 进行修复

  - 重新OK
    <br>
    
    ![示意图](./images/ch05-068.png)

#### 优势
![示意图](./images/ch05-069.png)

![示意图](./images/ch05-070.png)

- 更好的保护数据不丢失 、性能高、可做紧急恢复

#### 劣势
![示意图](./images/ch05-071.png)

![示意图](./images/ch05-072.png)

- 相同数据集的数据而言aof文件要远大于rdb文件，恢复速度慢于rdb

- aof运行效率要慢于rdb,每秒同步策略效率较好，不同步效率和rdb相同

#### AOF重写机制

- 是什么
  由于AOF持久化是Redis不断将写命令记录到 AOF 文件中，随着Redis不断的进行，AOF 的文件会越来越大，
  
  文件越大，占用服务器内存越大以及 AOF 恢复要求时间越长。
  
  <br>
  
  为了解决这个问题，Redis新增了重写机制，当AOF文件的大小超过所设定的峰值时，Redis就会**自动**启动AOF文件的内容压缩，
  
  只保留可以恢复数据的最小指令集
  
  或者
  
  可以手动使用命令 bgrewriteaof 来重新。

  - 官网
    ![示意图](./images/ch05-073.png)
    
    ![示意图](./images/ch05-074.png)

  - 一句话

    - 启动AOF文件的内容压缩，只保留可以恢复数据的最小指令集。

- 触发机制

  - 官网默认配置
    ![示意图](./images/ch05-075.png)
    
    注意 ，同时满足，且的关系才会触发
    
    1 根据上次重写后的aof大小，判断当前aof大小是不是增长了1倍
    
    2 重写时满足的文件大小
    
    <br>

  - 自动触发

    - 满足配置文件中的选项后，Redis会记录上次重写时的AOF大小，<br>默认配置是当AOF文件大小是上次rewrite后大小的一倍且文件大于64M时

  - 手动触发

    - 客户端向服务器发送bgrewriteaof命令

- 案例说明

  - 需求说明
    启动AOF文件的内容压缩，只保留可以恢复数据的最小指令集。
    
    **举个例子：**比如有个key
    
    一开始你  set k1 v1
    
    然后改成  set k1 v2
    
    最后改成  set k1 v3
    
    如果不重写，那么这3条语句都在aof文件中，内容占空间不说启动的时候都要执行一遍，共计3条命令；
    
    但是，我们实际效果只需要set k1 v3这一条，所以，
    
    开启重写后，只需要保存set k1 v3就可以了只需要保留最后一次修改值，相当于给aof文件瘦身减肥，性能更好。
    
    AOF重写不仅降低了文件的占用空间，同时更小的AOF也可以更快地被Redis加载。

  - 需求验证

    - 启动AOF文件的内容压缩，只保留可以恢复数据的最小指令集。

  - 步骤

    - 前期配置准备

      - 开启aof

        - （无标题主题）　![主题图片](./images/ch05-076.png)

      - 重写峰值修改为1k
        <br>
        
        ![示意图](./images/ch05-077.png)

      - 关闭混合，设置为no
        <br>
        
        ![示意图](./images/ch05-078.png)

      - 删除之前的全部aof和rdb，清除干扰项

    - 自动触发案例01

      - 完成上述正确配置，重启redis服务器，<br>执行set k1 v1查看aof文件是否正常
        ![示意图](./images/ch05-079.png)
        
        <br>
        
        ![示意图](./images/ch05-080.png)

      - 查看三大配置文件

        - 复习配置项
          ![示意图](./images/ch05-059.png)

        - 本次操作
          ![示意图](./images/ch05-081.png)

      - k1不停1111111暴涨
        ![示意图](./images/ch05-082.png)

      - 重写触发
        ![示意图](./images/ch05-083.png)

    - 手动触发案例02

      - 客户端向服务器发送bgrewriteaof命令
        ![示意图](./images/ch05-084.png)

    - 结论
      <br>
      
      ![示意图](./images/ch05-085.png)

- 重写原理
  <br>
  
  1：在重写开始前，redis会创建一个“重写子进程”，这个子进程会读取现有的AOF文件，并将其包含的指令进行分析压缩并写入到一个临时文件中。
  
  <br>
  
  2：与此同时，主进程会将新接收到的写指令一边累积到内存缓冲区中，一边继续写入到原有的AOF文件中，这样做是保证原有的AOF文件的可用性，避免在重写过程中出现意外。
  
  <br>
  
  3：当“重写子进程”完成重写工作后，它会给父进程发一个信号，父进程收到信号后就会将内存中缓存的写指令追加到新AOF文件中
  
  <br>
  
  4：当追加结束后，redis就会用新AOF文件来代替旧AOF文件，之后再有新的写指令，就都会追加到新的AOF文件中
  
  <br>
  
  5：重写aof文件的操作，并没有读取旧的aof文件，而是将整个内存中的数据库内容用命令的方式重写了一个新的aof文件，这点和快照有点类似

#### AOF优化配置项详解

- 配置文件APPEND ONLY MODE模块
  ![示意图](./images/ch05-086.png)

#### 小总结
![示意图](./images/ch05-087.png)

## RDB-AOF混合持久化

### 官网建议
![示意图](./images/ch05-088.png)

### rdb vs aof

#### 问题

- 可否共存？

- 如果共存听谁的？

#### 官网文档
<br>

![示意图](./images/ch05-089.png)

#### 数据恢复顺序和加载流程
![示意图](./images/ch05-090.png)

![示意图](./images/ch05-091.png)

### 你怎么选？用那个？

#### RDB持久化方式能够在指定的时间间隔能对你的数据进行快照存储

#### AOF持久化方式记录每次对服务器写的操作,当服务器重启的时候会重新执行这些<br>命令来恢复原始的数据,AOF命令以redis协议追加保存每次写的操作到文件末尾.

### 同时开启两种持久化方式

#### 在这种情况下,当redis重启的时候会优先载入AOF文件来恢复原始的数据,<br>因为在通常情况下AOF文件保存的数据集要比RDB文件保存的数据集要完整.

#### RDB的数据不实时，同时使用两者时服务器重启也只会找AOF文件。那要不要只使用AOF呢？<br>作者建议不要，因为RDB更适合用于备份数据库(AOF在不断变化不好备份)，留着rdb作为一个万一的手段。

### 推荐方式

#### RDB+AOF混合方式
结合了RDB和AOF的优点，既能快速加载又能避免丢失过多的数据。

![示意图](./images/ch05-092.png)

1 开启混合方式设置

设置aof-use-rdb-preamble的值为 yes   yes表示开启，设置为no表示禁用

2 RDB+AOF的混合方式---------> 结论：RDB镜像做全量持久化，AOF做增量持久化

先使用RDB进行快照存储，然后使用AOF持久化记录所有的写操作，当重写策略满足或手动触发重写的时候，将最新的数据存储为新的RDB记录。这样的话，重启服务的时候会从RDB和AOF两部分恢复数据，既保证了数据完整性，又提高了恢复数据的性能。简单来说：混合持久化方式产生的文件一部分是RDB格式，一部分是AOF格式。**----》AOF包括了RDB头部+AOF混写**

![示意图](./images/ch05-093.png)

## 纯缓存模式

### 同时关闭RDB+AOF

#### save ""

- 禁用rdb

- 禁用rdb持久化模式下，我们仍然可以使用命令save、bgsave生成rdb文件

#### appendonly no

- 禁用aof

- 禁用aof持久化模式下，我们仍然可以使用命令bgrewriteaof生成aof文件

