# Redis与MySQL数据双写一致性工程落地案例

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / Redis与MySQL数据双写一致性工程落地案例

> [返回总目录](../README.md) · [返回分支](README.md)


## 复习+面试题
> <br>
>
> ![示意图](./images/ch04-001.png)

### 采用双检加锁策略
> 多个线程同时去查询数据库的这条数据，那么我们可以在第一个查询数据的请求上使用一个 互斥锁来锁住它。
>
> 其他的线程走到这一步拿不到锁就等着，等第一个线程查询到了数据，然后做缓存。
>
> 后面的线程进来发现已经有缓存了，就直接走缓存。
>
> ![示意图](./images/ch03-002.png)

## canal

### 是什么
> <br>
>
> canal [kə'næl]，中文翻译为 水道/管道/沟渠/运河，主要用途是用于 MySQL 数据库增量日志数据的订阅、消费和解析，是阿里巴巴开发并开源的，采用Java语言开发；
>
> <br>
>
> 历史背景是早期阿里巴巴因为杭州和美国双机房部署，存在跨机房数据同步的业务需求，实现方式主要是基于业务 trigger（触发器） 获取增量变更。从2010年开始，阿里巴巴逐步尝试采用解析数据库日志获取增量变更进行同步，由此衍生出了canal项目；

#### 官网地址

- https://github.com/alibaba/canal/wiki

#### 一句话

- canal [kə'næl]，译意为水道/管道/沟渠，主要用途是基于 MySQL 数据库增量日志解析，提供增量数据订阅和消费

### 能干嘛

#### 数据库镜像

#### 数据库实时备份

#### 索引构建和实时维护(拆分异构索引、倒排索引等)

#### 业务 cache 刷新

#### 带业务逻辑的增量数据处理

### 去哪下

#### https://github.com/alibaba/canal/releases/tag/canal-1.1.6

## 工作原理，面试回答

### 传统MySQL主从复制工作原理
> ![示意图](./images/ch04-002.png)
>
> MySQL的主从复制将经过如下步骤：
>
> 1、当 master 主服务器上的数据发生改变时，则将其改变写入二进制事件日志文件中；
>
> 2、salve 从服务器会在一定时间间隔内对 master 主服务器上的二进制日志进行探测，探测其是否发生过改变，
>
> 如果探测到 master 主服务器的二进制事件日志发生了改变，则开始一个 I/O Thread 请求 master 二进制事件日志；
>
> 3、同时 master 主服务器为每个 I/O Thread 启动一个dump  Thread，用于向其发送二进制事件日志；
>
> 4、slave 从服务器将接收到的二进制事件日志保存至自己本地的中继日志文件中；
>
> 5、salve 从服务器将启动 SQL Thread 从中继日志中读取二进制日志，在本地重放，使得其数据和主服务器保持一致；
>
> 6、最后 I/O Thread 和 SQL Thread 将进入睡眠状态，等待下一次被唤醒；

### canal工作原理
> ![示意图](./images/ch04-003.png)
>
> ![示意图](./images/ch04-004.png)

## mysql-canal-redis双写一致性Coding

### java案例，来源出处

#### https://github.com/alibaba/canal/wiki/ClientExample

### mysql

#### 查看mysql版本

- SELECT VERSION();

- mysql5.7.28

#### 当前的主机二进制日志

- show master status;

#### 查看SHOW VARIABLES LIKE 'log_bin';
> SHOW VARIABLES LIKE 'log_bin';
>
> <br>
>
> ![示意图](./images/ch04-005.png)

#### 开启 MySQL的binlog写入功能

- D:\devSoft\mysql\mysql5.7.28目录下打开

  - 最好提前备份

  - my.ini
    > mysql
    >
    > | log-bin=mysql-bin #开启 binlogbinlog-format=ROW #选择 ROW 模式server_id=1    #配置MySQL replaction需要定义，不要和canal的 slaveId重复 |
    > | --- |
    >
    > | ROW模式 除了记录sql语句之外，还会记录每个字段的变化情况，能够清楚的记录每行数据的变化历史，但会占用较多的空间。STATEMENT模式只记录了sql语句，但是没有记录上下文信息，在进行数据恢复的时候可能会导致数据的丢失情况；MIX模式比较灵活的记录，理论上说当遇到了表结构变更的时候，就会记录为statement模式。当遇到了数据更新或者删除情况下就会变为row模式； |
    > | --- |
    >
    > ![示意图](./images/ch04-006.png)
    >
    > window        my.ini
    >
    > linux             my.cnf
    >
    > <br>

#### 重启mysql

#### 再次查看SHOW VARIABLES LIKE 'log_bin';
> <br>
>
> ![示意图](./images/ch04-007.png)

#### 授权canal连接MySQL账号

- mysql默认的用户在mysql库的user表里
  > SELECT * FROM mysql.`user`
  >
  > <br>
  >
  > <br>
  >
  > ![示意图](./images/ch04-008.png)

- 默认没有canal账户，此处新建+授权
  > | DROP USER IF EXISTS 'canal'@'%';CREATE USER 'canal'@'%' IDENTIFIED BY 'canal';  GRANT ALL PRIVILEGES ON *.* TO 'canal'@'%' IDENTIFIED BY 'canal';  FLUSH PRIVILEGES; SELECT * FROM mysql.user; |
  > | --- |
  >
  > ![示意图](./images/ch04-009.png)

### canal服务端

#### 下载

- https://github.com/alibaba/canal/releases/tag/canal-1.1.6

- 下载Linux版本：canal.deployer-1.1.6.tar.gz
  > ![示意图](./images/ch04-010.png)
  >
  > 注意发布时间+版本，2022.8.11后发布的才用

#### 解压

- 解压后整体放入/mycanal路径下
  > ![示意图](./images/ch04-011.png)

#### 配置

- 修改/mycanal/conf/example路径下instance.properties文件
  > ![示意图](./images/ch04-012.png)

- instance.properties

  - 换成自己的mysql主机master的IP地址
    > <br>
    >
    > ![示意图](./images/ch04-013.png)

  - 换成自己的在mysql新建的canal账户
    > ![示意图](./images/ch04-014.png)

#### 启动

- /opt/mycanal/bin路径下执行

  - ./startup.sh

#### 查看

- 判断canal是否启动成功

  - 查看 server 日志
    > ![示意图](./images/ch04-015.png)

  - 查看 样例example 的日志
    > ![示意图](./images/ch04-016.png)

### canal客户端(Java编写业务程序)

#### SQL脚本
> 1 随便选个数据库，以你自己为主，本例bigdata，按照下面建表
>
> CREATE TABLE `t_user` (
>
> `id` bigint(20) NOT NULL AUTO_INCREMENT,
>
> `userName` varchar(100) NOT NULL,
>
> PRIMARY KEY (`id`)
>
> ) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4

#### 建module

- canal_demo02

#### 改POM
> *&lt;?***xml version****="1.0"****encoding****="UTF-8"***?><br>*<**project****xmlns****="http://maven.apache.org/POM/4.0.0"****xmlns:****xsi****="http://www.w3.org/2001/XMLSchema-instance"<br>****xsi****:schemaLocation****="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd"**><br>    <**modelVersion**>4.0.0</**modelVersion**><br><br>    <**groupId**>com.atguigu.canal</**groupId**><br>    <**artifactId**>canal_demo02</**artifactId**><br>    <**version**>1.0-SNAPSHOT</**version**><br><br>    <**parent**><br>        <**groupId**>org.springframework.boot</**groupId**><br>        <**artifactId**>spring-boot-starter-parent</**artifactId**><br>        <**version**>2.5.14</**version**><br>        <**relativePath**/><br>    </**parent**><br><br>    <**properties**><br>        <**project.build.sourceEncoding**>UTF-8</**project.build.sourceEncoding**><br>        <**maven.compiler.source**>1.8</**maven.compiler.source**><br>        <**maven.compiler.target**>1.8</**maven.compiler.target**><br>        <**junit.version**>4.12</**junit.version**><br>        <**log4j.version**>1.2.17</**log4j.version**><br>        <**lombok.version**>1.16.18</**lombok.version**><br>        <**mysql.version**>5.1.47</**mysql.version**><br>        <**druid.version**>1.1.16</**druid.version**><br>        <**mapper.version**>4.1.5</**mapper.version**><br>        <**mybatis.spring.boot.version**>1.3.0</**mybatis.spring.boot.version**><br>    </**properties**><br><br>    <**dependencies**><br>        *&lt;!--canal--><br>*<**dependency**><br>            <**groupId**>com.alibaba.otter</**groupId**><br>            <**artifactId**>canal.client</**artifactId**><br>            <**version**>1.1.0</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**通用依赖模块**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-web</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-actuator</**artifactId**><br>        </**dependency**><br>        *&lt;!--swagger2--><br>*<**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger2</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>io.springfox</**groupId**><br>            <**artifactId**>springfox-swagger-ui</**artifactId**><br>            <**version**>2.9.2</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**与**Redis**整合依赖**--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-data-redis</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.apache.commons</**groupId**><br>            <**artifactId**>commons-pool2</**artifactId**><br>        </**dependency**><br>        *&lt;!--SpringBoot**与**AOP--><br>*<**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-aop</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.aspectj</**groupId**><br>            <**artifactId**>aspectjweaver</**artifactId**><br>        </**dependency**><br>        *&lt;!--Mysql**数据库驱动**--><br>*<**dependency**><br>            <**groupId**>mysql</**groupId**><br>            <**artifactId**>mysql-connector-java</**artifactId**><br>            <**version**>5.1.47</**version**><br>        </**dependency**><br>        *&lt;!--SpringBoot**集成**druid**连接池**--><br>*<**dependency**><br>            <**groupId**>com.alibaba</**groupId**><br>            <**artifactId**>druid-spring-boot-starter</**artifactId**><br>            <**version**>1.1.10</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>com.alibaba</**groupId**><br>            <**artifactId**>druid</**artifactId**><br>            <**version**>${druid.version}</**version**><br>        </**dependency**><br>        *&lt;!--mybatis**和**springboot**整合**--><br>*<**dependency**><br>            <**groupId**>org.mybatis.spring.boot</**groupId**><br>            <**artifactId**>mybatis-spring-boot-starter</**artifactId**><br>            <**version**>${mybatis.spring.boot.version}</**version**><br>        </**dependency**><br>        *&lt;!--**通用基础配置**junit/devtools/test/log4j/lombok/hutool--><br>        &lt;!--hutool--><br>*<**dependency**><br>            <**groupId**>cn.hutool</**groupId**><br>            <**artifactId**>hutool-all</**artifactId**><br>            <**version**>5.2.3</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>junit</**groupId**><br>            <**artifactId**>junit</**artifactId**><br>            <**version**>${junit.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-starter-test</**artifactId**><br>            <**scope**>test</**scope**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>log4j</**groupId**><br>            <**artifactId**>log4j</**artifactId**><br>            <**version**>${log4j.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.projectlombok</**groupId**><br>            <**artifactId**>lombok</**artifactId**><br>            <**version**>${lombok.version}</**version**><br>            <**optional**>true</**optional**><br>        </**dependency**><br>        *&lt;!--persistence--><br>*<**dependency**><br>            <**groupId**>javax.persistence</**groupId**><br>            <**artifactId**>persistence-api</**artifactId**><br>            <**version**>1.0.2</**version**><br>        </**dependency**><br>        *&lt;!--**通用**Mapper--><br>*<**dependency**><br>            <**groupId**>tk.mybatis</**groupId**><br>            <**artifactId**>mapper</**artifactId**><br>            <**version**>${mapper.version}</**version**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>org.springframework.boot</**groupId**><br>            <**artifactId**>spring-boot-autoconfigure</**artifactId**><br>        </**dependency**><br>        <**dependency**><br>            <**groupId**>redis.clients</**groupId**><br>            <**artifactId**>jedis</**artifactId**><br>            <**version**>3.8.0</**version**><br>        </**dependency**><br>    </**dependencies**><br><br>    <**build**><br>        <**plugins**><br>            <**plugin**><br>                <**groupId**>org.springframework.boot</**groupId**><br>                <**artifactId**>spring-boot-maven-plugin</**artifactId**><br>            </**plugin**><br>        </**plugins**><br>    </**build**><br><br></**project**>

#### 写YML
> **server.port**=**5555<br><br>***# ========================alibaba.druid=====================<br>***spring.datasource.type**=**com.alibaba.druid.pool.DruidDataSource<br>****spring.datasource.driver-class-name**=**com.mysql.jdbc.Driver<br>****spring.datasource.url**=**jdbc:mysql://localhost:3306/****bigdata****?useUnicode=true&characterEncoding=utf-8&useSSL=false<br>****spring.datasource.username**=**root<br>****spring.datasource.password**=**123456<br>****spring.datasource.druid.test-while-idle**=**false**

#### 主启动
> **package**com.atguigu.canal;<br><br>**import**com.alibaba.druid.spring.boot.autoconfigure.DruidDataSourceAutoConfigure;<br>**import**org.springframework.boot.SpringApplication;<br>**import**org.springframework.boot.autoconfigure.SpringBootApplication;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-07-27 11:48<br> */<br>*@SpringBootApplication<br>**public class**CanalDemo02App<br>{
>
> //本例不要启动CanalDemo02App实例<br>}

#### 业务类

- RedisUtils
  > **package**com.atguigu.canal.util;<br><br>**import**redis.clients.jedis.Jedis;<br>**import**redis.clients.jedis.JedisPool;<br>**import**redis.clients.jedis.JedisPoolConfig;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-22 12:42<br> */<br>***public class**RedisUtils<br>{<br>    **public static final**String  ***REDIS_IP_ADDR***= **"192.168.111.185"**;<br>    **public static final**String  ***REDIS_pwd***= **"111111"**;<br>    **public static**JedisPool *jedisPool*;<br><br>    **static**{<br>        JedisPoolConfig jedisPoolConfig=**new**JedisPoolConfig();<br>        jedisPoolConfig.setMaxTotal(20);<br>        jedisPoolConfig.setMaxIdle(10);<br>        *jedisPool*=**new**JedisPool(jedisPoolConfig,***REDIS_IP_ADDR***,6379,10000,***REDIS_pwd***);<br>    }<br><br>    **public static**Jedis getJedis() **throws**Exception {<br>        **if**(**null**!=*jedisPool*){<br>            **return***jedisPool*.getResource();<br>        }<br>        **throw new**Exception(**"Jedispool is not ok"**);<br>    }<br><br>}<br><br>

- RedisCanalClientExample
  > **package**com.atguigu.canal.biz;<br><br>**import**com.alibaba.fastjson.JSONObject;<br>**import**com.alibaba.otter.canal.client.CanalConnector;<br>**import**com.alibaba.otter.canal.client.CanalConnectors;<br>**import**com.alibaba.otter.canal.protocol.CanalEntry.*;<br>**import**com.alibaba.otter.canal.protocol.Message;<br>**import**com.atguigu.canal.util.RedisUtils;<br>**import**redis.clients.jedis.Jedis;<br>**import**java.net.InetSocketAddress;<br>**import**java.util.List;<br>**import**java.util.UUID;<br>**import**java.util.concurrent.TimeUnit;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2022-12-22 12:43<br> */<br>***public class**RedisCanalClientExample<br>{<br>    **public static final**Integer ***_60SECONDS***= 60;<br>    **public static final**String  ***REDIS_IP_ADDR***= **"192.168.111.185"**;<br><br>    **private static void**redisInsert(List&lt;Column> columns)<br>    {<br>        JSONObject jsonObject = **new**JSONObject();<br>        **for**(Column column : columns)<br>        {<br>            System.***out***.println(column.getName() + **" : "**+ column.getValue() + **"    update="**+ column.getUpdated());<br>            jsonObject.put(column.getName(),column.getValue());<br>        }<br>        **if**(columns.size() > 0)<br>        {<br>            **try**(Jedis jedis = RedisUtils.*getJedis*())<br>            {<br>                jedis.set(columns.get(0).getValue(),jsonObject.toJSONString());<br>            }**catch**(Exception e){<br>                e.printStackTrace();<br>            }<br>        }<br>    }<br><br><br>    **private static void**redisDelete(List&lt;Column> columns)<br>    {<br>        JSONObject jsonObject = **new**JSONObject();<br>        **for**(Column column : columns)<br>        {<br>            jsonObject.put(column.getName(),column.getValue());<br>        }<br>        **if**(columns.size() > 0)<br>        {<br>            **try**(Jedis jedis = RedisUtils.*getJedis*())<br>            {<br>                jedis.del(columns.get(0).getValue());<br>            }**catch**(Exception e){<br>                e.printStackTrace();<br>            }<br>        }<br>    }<br><br>    **private static void**redisUpdate(List&lt;Column> columns)<br>    {<br>        JSONObject jsonObject = **new**JSONObject();<br>        **for**(Column column : columns)<br>        {<br>            System.***out***.println(column.getName() + **" : "**+ column.getValue() + **"    update="**+ column.getUpdated());<br>            jsonObject.put(column.getName(),column.getValue());<br>        }<br>        **if**(columns.size() > 0)<br>        {<br>            **try**(Jedis jedis = RedisUtils.*getJedis*())<br>            {<br>                jedis.set(columns.get(0).getValue(),jsonObject.toJSONString());<br>                System.***out***.println(**"---------update after: "**+jedis.get(columns.get(0).getValue()));<br>            }**catch**(Exception e){<br>                e.printStackTrace();<br>            }<br>        }<br>    }<br><br>    **public static void**printEntry(List&lt;Entry> entrys) {<br>        **for**(Entry entry : entrys) {<br>            **if**(entry.getEntryType() == EntryType.***TRANSACTIONBEGIN***|| entry.getEntryType() == EntryType.***TRANSACTIONEND***) {<br>                **continue**;<br>            }<br><br>            RowChange rowChage = **null**;<br>            **try**{<br>                *//**获取变更的**row**数据<br>*rowChage = RowChange.*parseFrom*(entry.getStoreValue());<br>            } **catch**(Exception e) {<br>                **throw new**RuntimeException(**"ERROR ## parser of eromanga-event has an error,data:"**+ entry.toString(),e);<br>            }<br>            *//**获取变动类型<br>*EventType eventType = rowChage.getEventType();<br>            System.***out***.println(String.*format*(**"================&gt; binlog[%s:%s] , name[%s,%s] , eventType : %s"**,<br>                    entry.getHeader().getLogfileName(), entry.getHeader().getLogfileOffset(),<br>                    entry.getHeader().getSchemaName(), entry.getHeader().getTableName(), eventType));<br><br>            **for**(RowData rowData : rowChage.getRowDatasList()) {<br>                **if**(eventType == EventType.***INSERT***) {<br>                    *redisInsert*(rowData.getAfterColumnsList());<br>                } **else if**(eventType == EventType.***DELETE***) {<br>                    *redisDelete*(rowData.getBeforeColumnsList());<br>                } **else**{*//EventType.UPDATE<br>**redisUpdate*(rowData.getAfterColumnsList());<br>                }<br>            }<br>        }<br>    }<br><br><br>    **public static void**main(String[] args)<br>    {<br>        System.***out***.println(**"---------O(∩_∩)O****哈哈****~ initCanal() main****方法****-----------"**);<br><br>        *//=================================<br>        //**创建链接**canal**服务端<br>*CanalConnector connector = CanalConnectors.*newSingleConnector*(**new**InetSocketAddress(***REDIS_IP_ADDR***,<br>                11111), **"example"**, **""**, **""**);<br>        **int**batchSize = 1000;<br>        *//**空闲空转计数器<br>***int**emptyCount = 0;<br>        System.***out***.println(**"---------------------canal init OK****，开始监听****mysql****变化****------"**);<br>        **try**{<br>            connector.connect();<br>            *//connector.subscribe(".*\\..*");<br>*connector.subscribe(**"bigdata.t_user"**);<br>            connector.rollback();<br>            **int**totalEmptyCount = 10 * ***_60SECONDS***;<br>            **while**(emptyCount < totalEmptyCount) {<br>                System.***out***.println(**"****我是****canal****，每秒一次正在监听****:"**+ UUID.*randomUUID*().toString());<br>                Message message = connector.getWithoutAck(batchSize); *//**获取指定数量的数据<br>***long**batchId = message.getId();<br>                **int**size = message.getEntries().size();<br>                **if**(batchId == -1 || size == 0) {<br>                    emptyCount++;<br>                    **try**{ TimeUnit.***SECONDS***.sleep(1); } **catch**(InterruptedException e) { e.printStackTrace(); }<br>                } **else**{<br>                    *//**计数器重新置零<br>*emptyCount = 0;<br>                    *printEntry*(message.getEntries());<br>                }<br>                connector.ack(batchId); *//**提交确认<br>**// connector.rollback(batchId); //**处理失败**,**回滚数据<br>*}<br>            System.***out***.println(**"****已经监听了****"**+totalEmptyCount+**"****秒，无任何消息，请重启重试****......"**);<br>        } **finally**{<br>            connector.disconnect();<br>        }<br>    }<br>}

- 题外话

  - java程序下connector.subscribe配置的过滤正则
    > ![示意图](./images/ch04-017.png)

  - 关闭资源代码简写

    - try-with-resources释放资源
      > ![示意图](./images/ch04-018.png)

