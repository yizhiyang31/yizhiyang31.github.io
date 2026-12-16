# Redis安装配置

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / beginner / Redis安装配置

> [返回总目录](../README.md) · [返回分支](README.md)


## 自己购买云服务器

### 自己购买阿里云、青牛云、腾讯云或华为云服务器，<br>自带CentoOS或者Ubuntu环境，直接开干

## VMWare本地虚拟机

### VMWare虚拟机的安装，不讲解，默认懂

### 如何查看自己的linux是32位还是64位
> <br>
>
> ![示意图](../images/9be36f5d83196454.png)<br>图片文字（OCR）：件 (E) 绗 (E) 香 U 终 端 O 标 (@) 帮 助 、 ] # getconf LONG BIT 32 1 、 00t@cloud 、 ] #
>
> <br>
>
> getconf LONG_BIT
>
> 返回是多少就是几位

## Redis的安装

### 小白同学注意，日常用什么系统安装redis？
> ![示意图](../images/799abb6ef20744b4.png)<br>图片文字（OCR）：redis https://redis.io/docs/about/ GET STARTED COMMANDS RESOURCES COMMUNITY SUPPORT 苤 K Download Documentatlon About WhO's using Redis? GOVernance Release cycle Sponsors L ℃ Redis iS written in A | C and works on most POSIX systems like Linux, *BSD, and Mac OS X, without external dependencies. ux and OS × are the tWO operating systems where Redis is developed and tested the most and we recommend using Linux for deployment. edis may work in Solaris-derived systems like SmartOS, but support is best e 0 厂 t. There is no official support for Windows builds. WhO's using Redis? Select list Of organizations running Redis in prodL 」 ction

#### 由于企业里面做Redis开发，99%都是Linux版的运用和安装，<br>几乎不会涉及到Windows版，上一步的讲解只是为了知识的完整性，<br>Windows版不作为重点，同学可以下去自己玩，企业实战就认一个版：Linux

### Windows版安装　![图标](../images/f17b7ef14e8efcba.png) 标记：自定义图标、自定义图标图片1
> Window 下安装
>
> 下载地址：https://github.com/dmajkic/redis/downloads
>
> 下载到的Redis支持32bit和64bit。根据自己实际情况选择，将64bit的内容cp到自定义盘符安装目录取名redis。 如 C:\reids
>
> 打开一个cmd窗口 使用cd命令切换目录到 C:\redis 运行 redis-server.exe redis.conf 。
>
> 如果想方便的话，可以把redis的路径加到系统的环境变量里，这样就省得再输路径了，后面的那个redis.conf可以省略，
>
> 如果省略，会启用默认的。输入之后，会显示如下界面：
>
> ![示意图](../images/194db822a947ded6.png)<br>图片文字（OCR）：： \'IHDO'S\syst e03 \ c ， 0 [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] [ 746 8 ] 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep *ep $ep 14 ： 3 6 ： 13 14 ： 3 6 ： 13 14 ： 3 6 ： 13 14 ： 3 6 ： 14 14 ： 3 6 ： 14 14 ： 3 6 ： 2 14 ： 3 6 ： 2 14 ： 3 6 ： 2 5 14 ： 3 6 ： 2 5 14 ： 3 6 ： 31 14 ： 3 6 ： 31 14 ： 3 6 ： 3 6 14 ： 3 6 ： 3 6 14 ： 3 6 ： 42 14 ： 3 6 ： 42 14 ： 3 6 ： 47 14 ： 3 6 ： 47 14 ： 3 6 ： 5 2 14 ： 3 6 ： 5 2 14 ： 3 6 ： 5 8 14 ： 3 6 ： 5 8 14 ： 3 7 ： 3 14 ： 3 7 ： 3 8 e e •• e 0 n 2 ． 4 ． DB loaded ro m d is ： s e c 0 n ds he S e e iS n 0 锄 t 0 accept DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- DB 色 ： 1 keys （ 色 u 01at 1e 冫 in 4 色 c I ie n t s c 0 n n e c t e d （ 色 slaues)- s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes s Io t s H ． 6 72 8 6 色 hytes
>
> 这时候另启一个cmd窗口，原来的不要关闭，不然就无法访问服务端了。
>
> 切换到redis目录下运行 redis-cli.exe -h 127.0.0.1 -p 6379 。
>
> 设置键值对 set myKey abc
>
> 取出键值对 get myKey
>
> ![示意图](../images/9c467768facf326d.png)<br>图片文字（OCR）：： \'IHDO'S\syst e•3 芊 \ c ， ： 、 e d is h•e d is —c 11 ． e xe —h 12 7 ． 色 ． 色 ． 1 12 7 ． ． ． ： 6 3 79 冫 12 7 ． ． ． ： 6 3 79 〉 s e t m e ahc 12 7 ． ． ． ： 6 3 79 〉 get m e 12 7 ． ． ． ： 6 3 79 冫 —p 6 3 79 0

### Linux版安装　![图标](../images/238ea0d3ee4b2167.png) 标记：自定义图标、自定义图标图片1

#### Linux环境安装Redis必须先具备gcc编译环境

- 什么是gcc
  > gcc是linux下的一个编译程序，是C程序的编译工具。
  >
  > GCC(GNU Compiler Collection) 是 GNU(GNU's Not Unix) 计划提供的编译器家族，它能够支持 C, C++, Objective-C, Fortran, Java 和 Ada 等等程序设计语言前端，同时能够运行在 x86, x86-64, IA-64, PowerPC, SPARC和Alpha 等等几乎目前所有的硬件平台上。鉴于这些特征，以及 GCC 编译代码的高效性，使得 GCC 成为绝大多数自由软件开发编译的首选工具。虽然对于程序员们来说，编译器只是一个工具，除了开发和维护人员，很少有人关注编译器的发展，但是 GCC 的影响力是如此之大，它的性能提升甚至有望改善所有的自由软件的运行效率，同时它的内部结构的变化也体现出现代编译器发展的新特征。

- 查看

  -  gcc -v

- 安装

  - 安装redis之前需要具备c++库环境

  -  yum -y install gcc-c++

  - 命令案例
    > <br>
    >
    > ![示意图](../images/1202aaa7298ea890.png)<br>图片文字（OCR）：[ rootazyy redis- 7 ． 0 ． 0 ] # um install cc- C++ 已 加 载 插 件 ： fastestmirror, angpac S Loading mi r ro r speeds from cached hostfile * base: mirrors. aliyun. COm * ext ras: ftp. sjtu. edu. cn * updates: ftp. sjtu. edu. cn 软 件 包 gcc- C++- 4 ． 8 ． 5 一 44 ． e17. × 86 一 64 已 安 装 并 且 是 最 新 版 本 无 须 任 何 处 理 [ rootazyy redis- 7 ． 0 ． 0 ] # gcc 一 V 使 用 内 建 specso COLLECT_GCC=gcc COLLECT_LT0_WRAPPER=/usr/libexec/gcc/x86_64- redhat- linux/4. 8 ． 5/lto- wrapper 目 标 ： × 86 一 64 一 redhat- linux 配 置 为 ： 一 /configure 一 prefix=/usr 一 mandir=/usr/share/man _ infodir=/usr/share/info _ _ with- bugurl=http: //bug _ enable- bootstrap _ enable- shared _ enable- threads=posix 一 enable- checking=release 一 with- system- zlib 一 ena 巳 libunwind- exceptions _ enable- gnu- unique- object _ enable- linker- build- id 一 with- linker- hash- style=gnu Obj- C++, java, fortran, ada, go ， ltO _ enable- plugin _ enable- initfini- array 一 disable- libgcj 一 with- isl=/builddir 150702 / Obj 一 × 86 一 64 一 redhat- linux/isl- install _ _ with- cloog=/builddir/build/BUILD/gcc- 4 ． 8 ． 5 一 20150702 / Obj 一 × 86 一 64 一 r _ enable- gnu- indirect- function 一 with- tune=generic 一 with- arch_32=x86- 64 一 build=x86 64 一 redhat- linux 线 程 模 型 ： posix gcc 版 本 4 ． 8 ． 5 20150623 （ Red Hat 4 ． 8 ． 5 一 44 ） （ GCC) [ rootazyy redis- 7 ． 0 ． 0 ] #

#### 版本选择

- 查看自己redis版本的命令

  - （无标题主题）　![主题图片](../images/22fb79d10e02630a.png)

- 安全Bug按照官网提示，升级成为6.0.8及以上
  > <br>
  >
  > ![示意图](../images/1e9f2bb87d38615c.png)<br>图片文字（OCR）：不 过 ， 就 在 前 两 天 ， Redis 突 然 发 布 了 紧 急 版 本 6 ． 0 ． 8 ， 之 前 称 6 ℃ ． 7 被 称 作 最 后 一 个 5 版 丕 ， 但 Redis 团 队 表 示 6n8 版 丕 升 级 迫 切 性 等 级 为 高 ： 亻 壬 何 将 Redis 5 7 与 SentineI 或 CONFIG REWRITE 令 配 台 便 用 的 人 都 会 受 到 影 响 ， 应 尽 快 升 级 。 Redis News ． [RELEASEJ RediS 毳 0 ． 8 iS out Upgrade urgency: HIGH for V6 ． 0 ． 7 Sentinal and/or ． CONFIG REWRITE 过 invoking deployment... https://t.CO/NXOmejVptj taS COmp et y Agra an: ttps ： 仫 ． 〔 0 ／ IJIW MLxr #typo · @yossigottlieb @（h小《翮 :%s/Debian/Ubuntu/ ． lssues/PRs are welcome: https://t.CO/OlgMXxTk4P Ref: https.Wt.co/X238bgaRgt()1 months 0 尾 issue closed - w 昀 · 0 [NEW] Official Redis 07 and beyond) can be installed on Debian (and deriviatives) with ， sudO add•apt• repository... https://t.co/Mmimq6bSce 官 方 公 https://groups•google.com/g/r.. 主 要 的 问 题 可 以 参 考 官 方 给 出 的 详 细 解 笞 https://github.com/redis/redi.. 从 官 方 给 出 的 信 息 来 看 ， 亻 古 计 是 出 现 了 乩 g 体 更 新 的 内 容 如 下 。

- 目前建议都需要升级到6.0.8版本以上

- 本次我们用Redis7.0

#### Redis7安装步骤

- 下载获得redis-7.0.0.tar.gz后将它放入我们的Linux目录/opt
  > **下载命令：**
  >
  > | wget https://download.redis.io/releases/redis-7.0.0.tar.gz |
  > | --- |
  >
  > <br>
  >
  > ![示意图](../images/cbffb4c0305c5b28.png)<br>图片文字（OCR）：[ root@zzyy opt] # pwd /OPt [ root@zzyy opt] # w et htt s ： download. red i s ． iO releases redis- 7 ． 0 ． 0 ． tar. Z https: //download. redis. i0/reIeases/redis- 7 ． 0 ． 0 ． tar. g z - 2022 一 06 一 01 14 ： 58 ： 49 一 - 正 在 解 析 主 机 download. red i s ． iO （ download. red i s ． (O) ， 45 ． 60 ． 125 ． 1 正 在 连 接 download. red i s ． 10 （ download. redis. (O) 》 45 ． 60 ． 125 ． 叫 ： 443 ． 一 已 连 接 已 发 出 HTT P 请 求 ， 正 在 等 待 回 应 ． 一 200 OK 长 度 ： 2943054 （ 2 ． (M) [ application,/octet- stream] 正 在 保 存 至 100 = 2022 一 06 一 01 [ root@zzyy [ root@zzyy “ redis- 7 ． 0 ． 0 ． tar. gz" = > ] 2 ， 943 ， 054 已 保 存 “ redis- 7 ． 0 ． 0 ． tar. gz" [ 2943054 / 2943054 ] ） 14 ： 59 ： 14 （ 117 KB/ s ） opt] # I s 一 I redis- 7 ． 0 ． 0 ． tar. z 4 月 27 21 ： 46 redis- 7 ． 0 ． 0 ． tar. g Z 1 root root 2943054 0 opt] # 97 ． 5KB/ s 用 时 25S

- /opt目录下解压redis

  -  tar -zxvf redis-7.0.0.tar.gz

  - 解压后
    > <br>
    >
    > ![示意图](../images/c64e1465795d3737.png)<br>图片文字（OCR）：[ root@zzyy d rWX rWX r- X [ root@zzyy opt] # I s 一 ld re* 462 4 月 1 root root 1 root root 2943054 4 月 opt] # 27 21 ： 32 redis- 7 ． 0 ． 0 27 21 ： 46 redis- 7 ． 0 ． 0 ． tar. g Z

- 进入目录

  -  cd redis-7.0.0

- 在redis-7.0.0目录下执行make命令
  > ![示意图](../images/4cff0f85896240a8.png)<br>图片文字（OCR）：opt/redis- 7 ． 0 ． 0 [ root@zzyy re IS- 7 ． 0 ． 0 ] # I s 00 一 RELEASENOTES runtest- cluster BUGS CONDUCT [ root@zzyy [ root@zzyy 0 ． 0 ] # pwd CONTRIBUTING COPYING deps 一 7 ． 0 ． 0 ] # make Makefile MANIFESTO README. md redis. conf runtest runtest- moduleapi runtest SECURITY. md sentinel. conf S r C tests TLS. md utils redis redis & & make install
  >
  > ![示意图](../images/65d6f91e21278547.png)<br>图片文字（OCR）：Hint: I t' s a good idea tO r u n INSTALL INSTALL INSTALL 》 make test' make[ 1 ] ： 离 开 目 录 “ /opt/redis- 7 ． 0 ． O/src" 0 [ root@zzyy redis- 7 ． 0 ． 0 ] #

- 查看默认安装目录：usr/local/bin

  - Linux下的/usr/local类似我们windows系统的C:\Program Files

  - 看装完后查看
    > <br>
    >
    > <br>
    >
    > ![示意图](../images/73006fdea2c13596.png)<br>图片文字（OCR）：[ root@zzyy bin] # cd /usr/local/bin pwd usr/local/bin I s 一 I ZYY 1 n ] # 总 用 量 33908 15 ： 41 15 ： 41 15 ： 41 15 ： 41 15 ： 41 redis- S e r V e r 15 ： 41 - rWX r- X r- X ． - rWX r- X r- X rWX rWX rWX rWX rWX rWX - rWX r- X r- X rWX rWX rWX - rWX r- X r- X [ root@zzyy 1 1 1 1 1 1 1 rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt rOOt 12737304 5199304 12 12 5412040 12 11350840 11 月 6 月 6 月 6 月 6 月 6 月 6 月 29 1 1 1 1 1 1 d 0 c ke r 2021 redis redis - C 0 m 0 S e - benchmark 一 > redis- S e r V e r 一 > redis- S e r V e r - cli 一 > redis- S e r V e r 0 bin] #

    - redis-benchmark:性能测试工具，服务启动后运行该命令，看看自己本子性能如何

    - redis-check-aof：修复有问题的AOF文件，rdb和aof后面讲

    - redis-check-dump：修复有问题的dump.rdb文件

    - redis-cli：客户端，操作入口

    - redis-sentinel：redis集群使用

    - redis-server：Redis服务器启动命令

- 将默认的redis.conf拷贝到自己定义好的一个路径下，比如/myredis
  > <br>
  >
  > ![示意图](../images/d706c9b53dc3f1bc.png)<br>图片文字（OCR）：， 0 ． 0 ] # pwd 0 t/redis- 7 ． 0 ． 0 [ root@zzyy redis- 7 ． 0 ． 0 ] # I s 00 一 RELEASENOTES CONTRIBUTING COPYING deps BUGS CONDUCT [ root@zzyy [ root@zzyy [ root@zzyy [ root@zzyy [ root@zzyy [ root@zzyy 总 用 量 108 [ root@zzyy INSTALL Makefile MANIFESTO README. md red i S ． C 0 n f runtest runtest- cluster runtest- moduleapi runtest- sentinel redis redis redis redis redis redis - 7 ． 0 ． 0 ] # I s 一 I /myredis,/ 1 root root 106547 6 月 1 15 ： 54 redis. conf redis- 7 ． 0 ． 0 ] #

- 修改/myredis目录下redis.conf配置文件做初始化设置
  > redis.conf配置文件，改完后确保生效，记得重启，记得重启
  >
  > 1 默认daemonize no              改为  daemonize yes
  >
  > 2 默认protected-mode  yes    改为  protected-mode no
  >
  > 3 默认bind 127.0.0.1             改为  直接注释掉(默认bind 127.0.0.1只能本机访问)或改成本机IP地址，否则影响远程IP连接
  >
  > 4 添加redis密码                      改为 requirepass 你自己设置的密码
  >
  > ![示意图](../images/5dfa061f7341341e.png)<br>图片文字（OCR）：# By default Redi s does not run a S a daemon. Use ， yes' if yo u need it # Note that Redis will write a pid file in /var/run,/redis pid when daemonized. daemonize yes
  >
  > ![示意图](../images/a8887057e325e662.png)<br>图片文字（OCR）：#bind 12 7 ． 上 上 1 Protected mode is a layer Of security protection, in 0 r d e r t 0 avoid that Redis instances left open 0 n the internet a r e accessed and exploited When protected mode is 0 n and if 1 〕 Th e S e r V e r is not binding explicitly t 0 a set directive. 2 〕 NO password is configured S r V r accepts connections from IPv4 and IPv6 loopback addresses 12 7 ． 1 and sockets By default protected mode is enabled. You s h 0 u 1 d Of addresses using the connecting from the and from Unix domain disable it only if YOLI a r V n a r exp rotected- S u r e you want clients from other hosts t 0 connect t 0 Redis n 0 authentication iS configured, n 0 r a specific Of I C I y I S using h directive. mode n 0
  >
  > ![示意图](../images/39431f8a9278e89d.png)<br>图片文字（OCR）：1033 # The requirepass i s not compatible with aclfile option and the ACL LOAD 1034 # command ， these wiII C a u S e requirepass tO be ignored. 1035 # 1036 re u i re a S S 111111

- 启动服务

  - /usr/local/bin目录下运行redis-server，启用/myredis目录下的redis.conf文件

- 连接服务

  - redis-cli连接和"乒乓球"
    > <br>
    >
    > ![示意图](../images/dbffc2fc24633608.png)<br>图片文字（OCR）：127 ． 0 ． 0 ． 1 ： 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > 一 OK 127 ． 0 ． 0 ． 1 ： 6379 > ping PONG 127 ． 0 ． 0 ． 1 ： 6379 > quit [ root@zzyy myredis] # [ root@zzyy myredis] # redis- cli Warning: Using a passwor WI 127 ． 0 ． 0 ． 1 ： 6379 > ping PONG 0 [ root@zzyy myredis] # redis- s e r v e r /m red i S/ red i s ． c 0 n f [ root@zzyy myredis] # [ root@zzyy myredis] # 一 e r ro r) NOAUTH Authentication re u i red ． 127 ． 0 ． 0 ． 1 ： 6379 > 一 a 111111 option 0 n the command line interface may not be safe.

  - 备注说明
    > Warning: Using a password with '-a' or '-u' option on the command line interface may not be safe.
    >
    > 我看着不爽，怎么办？
    >
    > warning 这串输出并不是普通输出，
    >
    > shell的标准输出包含两种：
    >
    > 1（标准输出）
    >
    > 2（标准错误）我们的命令，即包含1也包含2，2即是我们想要去除的提示。
    >
    > 解决办法将标准错误去除即可，追加2>/dev/null，将标准错误丢弃即可，就没有烦人的警告了。
    >
    > ![示意图](../images/f74f007c81d36cd7.png)<br>图片文字（OCR）：[ rootazyy opt] # redis- cli 127 ． 0 ． 0 ． 七 6379 > 127 ． 0 ． 0 ． 1 ： 6379 > P1ng PONG 0 127 ． 0 ． 0 ． 1 ： 6379 > _ a 111111 一 p 6379 2>/dev/nul

    - 如果你不配置Requirepass 就不用密码这一步麻烦

- 大家知道Redis端口为啥是6379么？
  > ![示意图](../images/b922596de9035d5d.png)<br>图片文字（OCR）：分 词 GHI PQRS ABC JKL TUV 空 格 DEF MNO WXYZ
  >
  > ![示意图](../images/d5e66cb9e92b979f.png)<br>图片文字（OCR）：Appendix: hOW tO remember the Redis po number TOday on Twitter | saw a tweet related tO the ability tO remember the Redis po number. There is a trick ， the Redis port number ， 6379 ， is MERZ at the phone keyboard. ls it a coincidence that it sounds not random enough? ActuaIIy not ； ） | selected 6379 because Of M ERZ, and not the other way around.
  >
  > | Redis的默认端口是6379，是由手机键盘字母MERZ的位置决定的。MERZ在Antirez的朋友圈语言中是"愚蠢和傻B"的代名词，它源于意大利广告女郎Alessia Merz在电视节目上说了一堆愚蠢的话，redis之父对她有"特殊"印象，就给她弄成端口号了 |
  > | --- |

- 永远的helloworld

- 关闭

  - 单实例关闭：redis-cli -a 111111 shutdown

  - 多实例关闭，指定端口关闭:redis-cli -p 6379 shutdown

#### Redis7卸载步骤

- 考虑到部分同学本机已经有redis，但不是redis7，想卸载重装

- 停止redis-server 服务
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/08a9fd9361d0194a.png)<br>图片文字（OCR）：[ root@zzyy [ root@zzyy [ root@zzyy rOOt rOOt [ root@zzyy [ root@zzyy [ root@zzyy [ root@zzyy rOOt [ root@zzyy opt] # redis- s e r v e r /myredis/redis7. conf opt] # 2965 1 0 14 ： 51 ？ 2991 2730 0 14 ： 51 pts/O opt] # opt] # redis- cli shutdown opt] # 3034 2730 0 14 ： 52 pts/O opt] # 00 ： 00 ： 00 redis- S e r V e r * ： 6379 00 ： 00 ： 00 grep 00 ： 00 ： 00 grep - color=auto redis - color=auto redis

- 删除/usr/local/lib目录下与redis相关的文件
  > | ls -l /usr/local/bin/redis-* |
  > | --- |
  > | rm -rf /usr/local/bin/redis-* |
  >
  > <br>
  >
  > <br>
  >
  > ![示意图](../images/5f9082797938e415.png)<br>图片文字（OCR）：[ root@zzyy - rWX r- X r- X rWX rWX rWX rWX rWX rWX - rWX r- X r- X rWX rWX rWX - rWX r- X r- X [ root@zzyy [ root@zzyy [ root@zzyy [ root@zzyy bin] # I s 一 I 1 root root 1 root root 1 root root 1 root root 1 root root 1 root root bin] # u S r bin redis- * 5199288 5 月 12 5 月 12 5 月 5412016 5 月 12 5 月 11350824 5 月 19 18 ： 35 19 18 ： 35 19 18 ： 35 19 18 ： 35 19 18 ： 35 19 18 ： 35 /usr/local/bin/redis- benchmark 一 > redis- S e r V e r 一 > redis- S e r V e r /usr/local/bin/redis- cli 一 > redis- S e r V e r /usr/local/bin/redis - S e r V e r bin] # rm - rf /usr/local/bin/redis- * bin] # I s ： 无 法 访 问 /usr/local/bin/redis- * ： 没 有 那 个 文 件 或 目 录 0 [ root@zzyy bin] #

### docker版的redis安装配置参考

#### https://www.bilibili.com/video/BV1gr4y1U7CY?p=39&vd_source=f3f60f7acbef49d38b97c4d660d439fc

