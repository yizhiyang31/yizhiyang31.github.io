# Redis复制(replica)

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis复制(replica)

> [返回总目录](../README.md) · [返回分支](README.md)


## 是什么

### 官网地址
> ![示意图](./images/ch09-001.png)
>
> ![示意图](./images/ch09-002.png)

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
> ![示意图](./images/ch09-003.png)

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
> ![示意图](./images/ch09-004.png)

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
  > ![示意图](./images/ch09-005.png)

- 注释掉bind 127.0.0.1
  > ![示意图](./images/ch09-006.png)

- protected-mode no
  > ![示意图](./images/ch09-007.png)

- 指定端口
  > ![示意图](./images/ch09-008.png)

- 指定当前工作目录，dir
  > ![示意图](./images/ch09-009.png)

- pid文件名字,pidfile
  > ![示意图](./images/ch09-010.png)

- log文件名字,logfile
  > ![示意图](./images/ch09-011.png)

- requirepass
  > ![示意图](./images/ch09-012.png)

- dump.rdb名字
  > ![示意图](./images/ch09-013.png)

- aof文件,appendfilename
  > ![示意图](./images/ch09-014.png)
  >
  > 本步骤可选，非必须
  >
  > ![示意图](./images/ch09-015.png)

- 从机访问主机的通行密码masterauth，必须
  > ![示意图](./images/ch09-016.png)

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
      > ![示意图](./images/ch09-017.png)

    - 配置从机6381
      > <br>
      >
      > ![示意图](./images/ch09-018.png)

  - 先master后两台slave依次启动
    > ![示意图](./images/ch09-019.png)
    >
    > ![示意图](./images/ch09-020.png)
    >
    > ![示意图](./images/ch09-021.png)

  - 主从关系查看

    - 日志

      - 主机日志
        > vim 6379.log
        >
        > ![示意图](./images/ch09-022.png)

      - 备机日志
        > ![示意图](./images/ch09-023.png)![示意图](./images/ch09-024.png)

    - 命令

      - info replication命令查看 
        > ![示意图](./images/ch09-025.png)
        >
        > ![示意图](./images/ch09-026.png)![示意图](./images/ch09-027.png)

- 主从问题演示

  - 从机可以执行写命令吗？ 
    > <br>
    >
    > <br>
    >
    > ![示意图](./images/ch09-028.png)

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
    > ![示意图](./images/ch09-029.png)
    >
    > ![示意图](./images/ch09-030.png)![示意图](./images/ch09-031.png)

  - 主机shutdown后，重启后主从关系还在吗？从机还能否顺利复制？
    > 青山依旧在
    >
    > ![示意图](./images/ch09-032.png)
    >
    > ![示意图](./images/ch09-033.png)![示意图](./images/ch09-034.png)

  - 某台从机down后，master继续，从机重启后它能跟上大部队吗？

- 方案2：命令操作手动指定

  - 从机停机去掉配置文件中的配置项，<br>3台目前都是主机状态，各不从属
    > ![示意图](./images/ch09-035.png)

  - 3台master
    > ![示意图](./images/ch09-035.png)
    >
    > ![示意图](./images/ch09-036.png)![示意图](./images/ch09-037.png)

  - 预设的从机上执行命令

    - slaveof 主库IP 主库端口

    - 效果
      > ![示意图](./images/ch09-038.png)
      >
      > <br>
      >
      > <br>
      >
      > ![示意图](./images/ch09-039.png)

  - 用命令使用的话，2台从机重启后，关系还在吗？
    > ![示意图](./images/ch09-040.png)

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
> ![示意图](./images/ch09-041.png)

### 进入平稳，增量复制

#### Master继续将新的所有收集到的修改命令自动依次传给slave,完成同步

### 从机下线，重连续传

#### master会检查backlog里面的offset，master和slave都会保存一个复制的offset还有一个masterId，<br>offset是保存在backlog中的。Master只会把已经复制的offset后面的数据复制给Slave，类似断点续传

## 复制的缺点

### 复制延时，信号衰减
> 由于所有的写操作都是先在Master上操作，然后同步更新到Slave上，所以从Master同步到Slave机器有一定的延迟，当系统很繁忙的时候，延迟问题会更加严重，Slave机器数量的增加也会使这个问题更加严重。
>
> ![示意图](./images/ch09-042.png)

### master挂了如何办？

#### 默认情况下，不会在slave节点中自动重选一个master

#### 那每次都要人工干预？

- 无人值守安装变成刚需

