# Redis为什么快?高性能设计之epoll和IO多路复用深度解析

> 所属：Redis7实战 beginner到高阶 讲师：尚硅谷周阳 2023.1V3.1 / advanced-topics / Redis为什么快?高性能设计之epoll和IO多路复用深度解析

> [返回总目录](../README.md) · [返回分支](README.md)


## before

### 多路复用要解决的问题
> 并发多客户端连接，在多路复用之前最简单和典型的方案：同步阻塞网络IO模型
>
> 这种模式的特点就是用一个进程来处理一个网络连接(一个用户请求)，比如一段典型的示例代码如下。
>
> 直接调用 recv 函数从一个 socket 上读取数据。
>
> int main()
>
> {
>
> ...
>
> recv(sock, ...) //从用户角度来看非常简单，一个recv一用，要接收的数据就到我们手里了。
>
> }
>
> 我们来总结一下这种方式：
>
> 优点就是这种方式非常容易让人理解，写起代码来非常的自然，符合人的直线型思维。
>
> 缺点就是性能差，每个用户请求到来都得占用一个进程来处理，来一个请求就要分配一个进程跟进处理，
>
> 类似一个学生配一个老师，一位患者配一个医生，可能吗？进程是一个很笨重的东西。一台服务器上创建不了多少个进程。

### 结论
> 进程在 Linux 上是一个开销不小的家伙，先不说创建，光是上下文切换一次就得几个微秒。所以为了高效地对海量用户提供服务，必须要让一个进程能同时处理很多个 tcp 连接才行。现在假设一个进程保持了 10000 条连接，那么如何发现哪条连接上有数据可读了、哪条连接可写了 ？
>
> 我们当然可以采用循环遍历的方式来发现 IO 事件，但这种方式太低级了。
>
> <br>
>
> 我们希望有一种更高效的机制，在很多连接中的某条上有 IO 事件发生的时候直接快速把它找出来。
>
> <br>
>
> 其实这个事情 Linux 操作系统已经替我们都做好了，它就是我们所熟知的 IO 多路复用机制。
>
> 这里的复用指的就是对进程的复用

## I/O多路复用模型

### 是什么

#### I/O ：网络 I/O

#### 多路：多个客户端连接（连接就是套接字描述符，即 socket 或者 channel），指的是多条 TCP 连接

#### 复用：用一个进程来处理多条的连接，使用单进程就能够实现同时处理多个客户端的连接

#### 一句话:

- 实现了用一个进程来处理大量的用户连接

- IO多路复用类似一个规范和接口，落地实现

  - 可以分select->poll->epoll三个阶段来描述。

- 动画演示

### Redis单线程如何处理那么多并发客户端连接，为什么单线程，为什么快
> Redis的IO多路复用
>
> Redis利用epoll来实现IO多路复用，将连接信息和事件放到队列中，一次放到文件事件分派器，事件分派器将事件分发给事件处理器。
>
> ![示意图](../images/a1475053e562a529.png)<br>图片文字（OCR）：scoket scoket t keyvalu scoket get k 定 AE READABL AE READABL AE WRITABLE AE READABL ℃ 多 路 用 (epoll) Redis 事 件 sl s2 事 件 派 发 器 连 接 应 答 处 理 器 命 今 请 求 处 理 器 命 令 回 复 处 理 器
>
> | Redis 是跑在单线程中的，所有的操作都是按照顺序线性执行的，但是由于读写操作等待用户输入或输出都是阻塞的，所以 I/O 操作在一般情况下往往不能直接返回，这会导致某一文件的 I/O 阻塞导致整个进程无法对其它客户提供服务，而 I/O 多路复用就是为了解决这个问题而出现 所谓 I/O 多路复用机制，就是说通过一种机制，可以监视多个描述符，一旦某个描述符就绪（一般是读就绪或写就绪），能够通知程序进行相应的读写操作。这种机制的使用需要 select 、 poll 、 epoll 来配合。多个连接共用一个阻塞对象，应用程序只需要在一个阻塞对象上等待，无需阻塞等待所有连接。当某条连接有新的数据可以处理时，操作系统通知应用程序，线程从阻塞状态返回，开始进行业务处理。 Redis 服务采用 Reactor 的方式来实现文件事件处理器（每一个网络连接其实都对应一个文件描述符） Redis基于Reactor模式开发了网络事件处理器，这个处理器被称为文件事件处理器。它的组成结构为4部分：多个套接字、IO多路复用程序、文件事件分派器、事件处理器。因为文件事件分派器队列的消费是单线程的，所以Redis才叫单线程模型 |
> | --- |

### 参考《Redis 设计与实现》
> ![示意图](../images/28b6e5faec57013b.png)<br>图片文字（OCR）：12 ． 1 文 件 事 件 Red is 基 于 Rea （ tor 模 式 开 发 了 自 己 的 网 络 事 件 处 理 器 ： 这 个 处 理 器 被 称 为 文 件 事 亻 牛 处 理 器 (file event hand ler) 」 文 件 事 件 处 理 器 使 ，电?é砻垂@也] （ 。 。 ltiplexing ） 程 序 来 同 时 监 听 多 个 套 接 字 ， 并 根 据 套 接 字 目 前 执 行 的 任 务 来 为 套 接 字 关 联 不 同 的 事 件 处 理 器 。 」 当 被 监 听 的 套 接 字 准 备 好 执 行 连 接 应 答 (accept) 、 读 取 （ read ） 、 写 入 (write) 、 关 闭 (close) 等 操 亻 乍 时 ， 与 操 亻 乍 相 对 应 的 文 件 事 件 就 会 产 生 ， 这 时 文 件 事 件 处 理 器 就 会 调 用 套 接字之国罖宓@@壅0处@唑卜处理这些事 件 · 虽 然 文 件 事 件 处 理 器 以 单 线 程 方 式 运 行 ， 但 通 过 使 用 丨 ／ O 多 路 复 用 程 序 来 监 听 多 个 套 接 字 ， 文 件 事 件 处 理 器 既 实 现 高 性 能 的 网 络 通 信 模 型 又 可 以 很 好 地 与 Red is 服 务 器 中 其 他 同 样 以 单 线 程 方 式 运 行 的 模 块 进 行 对 接 《 这 保 持 了 Red is 内 螂@@] 设 计 的 简 单 性 。

#### 结论
> | 从Redis6开始，将网络数据读写、请求协议解析通过多个IO线程的来处理 ，对于真正的命令执行来说，仍然使用单线程操作，一举两得，便宜占尽！！！ o(￣▽￣)ｄ |
> | --- |
>
> ![示意图](../images/7020fc816e747f80.png)<br>图片文字（OCR）：Redis 6 ℃ 多 纟 戋 不 呈 鱼 和 熊 掌 兼 得 多 个 ℃ 线 程 解 决 网 络 ℃ 问 题 多 线 程 红 利 单 个 工 作 纟 呈 保 证 线 程 安 全 高 性 能 单 线 程 红 利

### 从吃米线开始，读读read...

#### 从吃米线开始，读读read...
> 上午开会，错过了公司食堂的饭点， 中午就和公司的首席架构师一起去楼下的米线店去吃米线。我们到了一看，果然很多人在排队。
>
> 架构师马上发话了：嚯，请求排队啊！你看这位收银点菜的，像不像nginx的反向代理？只收请求，不处理，把请求都发给后厨去处理。
>
> 我们交了钱，拿着号离开了点餐收银台，找了个座位坐下等餐。
>
> 架构师：你看，这就是异步处理，我们下了单就可以离开等待，米线做好了会通过小喇叭“回调”我们去取餐；
>
> 如果同步处理，我们就得在收银台站着等餐，后面的请求无法处理，客户等不及肯定会离开了。
>
> 接下里架构师盯着手中的纸质号牌。
>
> 架构师：你看，这个纸质号牌在后厨“服务器”那里也有，这不就是表示会话的ID吗？
>
> 有了它就可以把大家给区分开，就不会把我的排骨米线送给别人了。过了一会， 排队的人越来越多，已经有人表示不满了，可是收银员已经满头大汗，忙到极致了。
>
> 架构师：你看他这个系统缺乏弹性扩容， 现在这么多人，应该增加收银台，可以没有其他收银设备，老板再着急也没用。
>
> 老板看到在收银这里帮不了忙，后厨的订单也累积得越来越多， 赶紧跑到后厨亲自去做米线去了。
>
> 架构师又发话了：幸亏这个系统的后台有并行处理能力，可以随意地增加资源来处理请求（做米线）。
>
> 我说：他就这点儿资源了，除了老板没人再会做米线了。
>
> 不知不觉，我们等了20分钟， 但是米线还没上来。
>
> 架构师：你看，系统的处理能力达到极限，超时了吧。
>
> 这时候收银台前排队的人已经不多了，但是还有很多人在等米线。
>
> 老板跑过来让这个打扫卫生的去收银，让收银小妹也到后厨帮忙。打扫卫生的做收银也磕磕绊绊的，没有原来的小妹灵活。
>
> 架构师：这就叫服务降级，为了保证米线的服务，把别的服务都给关闭了。
>
> 又过了20分钟，后厨的厨师叫道：237号， 您点的排骨米线没有排骨了，能换成番茄的吗？
>
> 架构师低声对我说：瞧瞧， 人太多， 系统异常了。然后他站了起来：不行，系统得进行补偿操作：退费。
>
> 说完，他拉着我，饿着肚子，头也不回地走了。

#### 同步

- 调用者要一直等待调用结果的通知后才能进行后续的执行，<br>现在就要，我可以等，等出结果为止

#### 异步

- 指被调用方先返回应答让调用者先回去，<br>然后再计算调用结果，计算完最终结果后再通知并返回给调用方

- 异步调用要想获得结果一般通过回调

#### 同步与异步的理解

- 同步、异步的讨论对象是被调用者(服务提供者)，重点在于获得调用结果的消息通知方式上

#### 阻塞

- 调用方一直在等待而且别的事情什么都不做，当前进/线程会被挂起，啥都不干

#### 非阻塞

- 调用在发出去后，调用方先去忙别的事情，不会阻塞当前进/线程，而会立即返回

#### 阻塞与非阻塞的理解

- 阻塞、非阻塞的讨论对象是调用者(服务请求者)，重点在于等消息时候的行为，调用者是否能干其它事

#### 总结

- 4种组合方式

  - 同步阻塞：服务员说快到你了，先别离开我后台看一眼马上通知你。<br>客户在海底捞火锅前台干等着，啥都不干。

  - 同步非阻塞：服务员说快到你了，先别离开。<br>客户在海底捞火锅前台边刷抖音边等着叫号

  - 异步阻塞：服务员说还要再等等，你先去逛逛，一会儿通知你。<br>客户怕过号在海底捞火锅前台拿着排号小票啥都不干，一直等着店员通知

  - 异步非阻塞：服务员说还要再等等，你先去逛逛，一会儿通知你。<br>拿着排号小票+刷着抖音，等着店员通知

### Unix网络编程中的五种IO模型

#### Blocking IO - 阻塞IO

#### NoneBlocking IO - 非阻塞IO

#### IO multiplexing - IO多路复用

#### signal driven IO - 信号驱动IO

- 面试无关，暂不讲解

#### asynchronous IO - 异步IO

- 面试无关，暂不讲解

### Java验证

#### 背景

- 一个redisServer+2个Client

#### BIO
> | 当用户进程调用了recvfrom这个系统调用，kernel就开始了IO的第一个阶段：准备数据（对于网络IO来说，很多时候数据在一开始还没有到达。比如，还没有收到一个完整的UDP包。这个时候kernel就要等待足够的数据到来）。这个过程需要等待，也就是说数据被拷贝到操作系统内核的缓冲区中是需要一个过程的。而在用户进程这边，整个进程会被阻塞（当然，是进程自己选择的阻塞）。当kernel一直等到数据准备好了，它就会将数据从kernel中拷贝到用户内存，然后kernel返回结果，用户进程才解除block的状态，重新运行起来。所以，**BIO的特点就是在IO执行的两个阶段都被block了。** |
> | --- |
>
> ![示意图](../images/5cc09392c779ff68.png)<br>图片文字（OCR）：recvfrom() 0 本 i 司 条 缺 少 述 图 ， 补 充 相 关 内 夻 i 司 条 更 ， 还 能 抉 涑 升 ， 紧 来 吧 ！ 本 用 于 从 （ 已 连 接 ） 上 接 牧 据 ， 捕 获 据 发 送 湃 的 地 址 。 中 文 名 recvfrom() 接 收 一 个 訕 掘 # 1 呆 存 源 她 量 支 持 协 议 socket IJDP/TCP
>
> ![示意图](../images/6efb1cef20d8eb0e.png)<br>图片文字（OCR）：应 用 程 序 进 程 阻 塞 于 recvfrom 的 调 用 处 理 数 报 < - 内 核 数 报 准 备 好 开 始 复 制 数 啹 报 返 回 成 功 指 示 - 复 制 完 成 沮 塞 式 《 / 0 模 型 等 待 数 据 内 核 醒 程 将 数 据 从 内 核 制 到 用 户 空 间 等 待 期 闾 ， 应 用 程 序 让 出 CPtJ, 进 入 箐 待 队 列

- 先演示accept

  - accept监听

  - code案例

    - RedisServer
      > **package**com.zzyy.study.iomultiplex.one;<br><br>**import**java.io.IOException;<br>**import**java.net.ServerSocket;<br>**import**java.net.Socket;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-06 10:14<br> */<br>***public class**RedisServer<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        **byte**[] bytes = **new byte**[1024];<br><br>        ServerSocket serverSocket = **new**ServerSocket(6379);<br><br>        **while**(**true**)<br>        {<br>            System.***out***.println(**"-----111****等待连接****"**);<br>            Socket socket = serverSocket.accept();<br>            System.***out***.println(**"-----222****成功连接****"**);<br>        }<br>    }<br>}<br><br>

    - RedisClient01
      > **package**com.zzyy.study.iomultiplex.one;<br><br>**import**java.io.IOException;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-06 10:20<br> */<br>***public class**RedisClient01<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        System.***out***.println(**"------RedisClient01 start"**);<br>        Socket socket = **new**Socket(**"127.0.0.1"**, 6379);<br>    }<br>}<br><br>

    - RedisClient02
      > **package**com.zzyy.study.iomultiplex.one;<br><br>**import**java.io.IOException;<br>**import**java.net.Socket;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-06 10:20<br> */<br>***public class**RedisClient02<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        System.***out***.println(**"------RedisClient02 start"**);<br>        Socket socket = **new**Socket(**"127.0.0.1"**, 6379);<br>    }<br>}<br>

- 再演示read

  - read读取

  - code案例

    - 1

      - 先启动RedisServerBIO，再启动RedisClient01验证后再启动2号客户端

      - RedisServerBIO
        > <br>
        >
        > **package**com.zzyy.study.iomultiplex.bio;<br><br>**import**java.io.IOException;<br>**import**java.io.InputStream;<br>**import**java.net.ServerSocket;<br>**import**java.net.Socket;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-08 15:14<br> */<br>***public class**RedisServerBIO<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br><br>        ServerSocket serverSocket = **new**ServerSocket(6379);<br><br>        **while**(**true**)<br>        {<br>            System.***out***.println(**"-----111****等待连接****"**);<br>            Socket socket = serverSocket.accept();*//**阻塞**1 ,**等待客户端连接<br>*System.***out***.println(**"-----222****成功连接****"**);<br><br>            InputStream inputStream = socket.getInputStream();<br>            **int**length = -1;<br>            **byte**[] bytes = **new byte**[1024];<br>            System.***out***.println(**"-----333****等待读取****"**);<br>            **while**((length = inputStream.read(bytes)) != -1)*//**阻塞**2 ,**等待客户端发送数据<br>*{<br>                System.***out***.println(**"-----444****成功读取****"**+**new**String(bytes,0,length));<br>                System.***out***.println(**"===================="**);<br>                System.***out***.println();<br>            }<br>            inputStream.close();<br>            socket.close();<br>        }<br>    }<br>}<br><br>

      - RedisClient01
        > <br>
        >
        > **package**com.zzyy.study.iomultiplex.bio;<br><br>**import**java.io.IOException;<br>**import**java.io.OutputStream;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-08 15:21<br> */<br>***public class**RedisClient01<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        Socket socket = **new**Socket(**"127.0.0.1"**,6379);<br>        OutputStream outputStream = socket.getOutputStream();<br><br>        *//socket.getOutputStream().write("RedisClient01".getBytes());<br><br>***while**(**true**)<br>        {<br>            Scanner scanner = **new**Scanner(System.***in***);<br>            String string = scanner.next();<br>            **if**(string.equalsIgnoreCase(**"quit"**)) {<br>                **break**;<br>            }<br>            socket.getOutputStream().write(string.getBytes());<br>            System.***out***.println(**"------input quit keyword to finish......"**);<br>        }<br>        outputStream.close();<br>        socket.close();<br>    }<br>}<br><br>

      - RedisClient02
        > <br>
        >
        > **package**com.zzyy.study.iomultiplex.bio;<br><br>**import**java.io.IOException;<br>**import**java.io.OutputStream;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-08 15:21<br> */<br>***public class**RedisClient02<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        Socket socket = **new**Socket(**"127.0.0.1"**,6379);<br>        OutputStream outputStream = socket.getOutputStream();<br><br>        *//socket.getOutputStream().write("RedisClient01".getBytes());<br><br>***while**(**true**)<br>        {<br>            Scanner scanner = **new**Scanner(System.***in***);<br>            String string = scanner.next();<br>            **if**(string.equalsIgnoreCase(**"quit"**)) {<br>                **break**;<br>            }<br>            socket.getOutputStream().write(string.getBytes());<br>            System.***out***.println(**"------input quit keyword to finish......"**);<br>        }<br>        outputStream.close();<br>        socket.close();<br>    }<br>}<br><br>

      - 存在的问题
        > 上面的模型存在很大的问题，如果客户端与服务端建立了连接，
        >
        > 如果这个连接的客户端迟迟不发数据，程就会一直堵塞在read()方法上，这样其他客户端也不能进行连接，
        >
        > 也就是一次只能处理一个客户端，对客户很不友好
        >
        > 知道问题所在了，请问如何解决？？

    - 2

      - 多线程模式
        > 利用多线程
        >
        > 只要连接了一个socket，操作系统分配一个线程来处理，这样read()方法堵塞在每个具体线程上而不堵塞主线程，
        >
        > 就能操作多个socket了，哪个线程中的socket有数据，就读哪个socket，各取所需，灵活统一。
        >
        > 程序服务端只负责监听是否有客户端连接，使用 accept() 阻塞
        >
        > 客户端1连接服务端，就开辟一个线程（thread1）来执行 read() 方法，程序服务端继续监听
        >
        > 客户端2连接服务端，也开辟一个线程（thread2）来执行 read() 方法，程序服务端继续监听
        >
        > 客户端3连接服务端，也开辟一个线程（thread3）来执行 read() 方法，程序服务端继续监听
        >
        > 。。。。。。
        >
        > 任何一个线程上的socket有数据发送过来，read()就能立马读到，cpu就能进行处理。

        - （无标题主题）　![主题图片](../images/9136390b9bc93998.png)

      - RedisServerBIOMultiThread
        > **package**com.zzyy.study.iomultiplex.bio;<br><br>**import**java.io.IOException;<br>**import**java.io.InputStream;<br>**import**java.net.ServerSocket;<br>**import**java.net.Socket;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-08 16:13<br> *<br> */<br>***public class**RedisServerBIOMultiThread<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        ServerSocket serverSocket = **new**ServerSocket(6379);<br><br>        **while**(**true**)<br>        {<br>            *//System.out.println("-----111**等待连接**");<br>*Socket socket = serverSocket.accept();*//**阻塞**1 ,**等待客户端连接<br>**//System.out.println("-----222**成功连接**");<br><br>***new**Thread(() -> {<br>                **try**{<br>                    InputStream inputStream = socket.getInputStream();<br>                    **int**length = -1;<br>                    **byte**[] bytes = **new byte**[1024];<br>                    System.***out***.println(**"-----333****等待读取****"**);<br>                    **while**((length = inputStream.read(bytes)) != -1)*//**阻塞**2 ,**等待客户端发送数据<br>*{<br>                        System.***out***.println(**"-----444****成功读取****"**+**new**String(bytes,0,length));<br>                        System.***out***.println(**"===================="**);<br>                        System.***out***.println();<br>                    }<br>                    inputStream.close();<br>                    socket.close();<br>                } **catch**(IOException e) {<br>                    e.printStackTrace();<br>                }<br>            },Thread.*currentThread*().getName()).start();<br><br>            System.***out***.println(Thread.*currentThread*().getName());<br><br>        }<br>    }<br>}<br><br>

      - RedisClient01
        > <br>
        >
        > **package**com.zzyy.study.iomultiplex.bio;<br><br>**import**java.io.IOException;<br>**import**java.io.OutputStream;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-08 15:21<br> */<br>***public class**RedisClient01<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        Socket socket = **new**Socket(**"127.0.0.1"**,6379);<br>        OutputStream outputStream = socket.getOutputStream();<br><br>        *//socket.getOutputStream().write("RedisClient01".getBytes());<br><br>***while**(**true**)<br>        {<br>            Scanner scanner = **new**Scanner(System.***in***);<br>            String string = scanner.next();<br>            **if**(string.equalsIgnoreCase(**"quit"**)) {<br>                **break**;<br>            }<br>            socket.getOutputStream().write(string.getBytes());<br>            System.***out***.println(**"------input quit keyword to finish......"**);<br>        }<br>        outputStream.close();<br>        socket.close();<br>    }<br>}<br><br>

      - RedisClient02
        > <br>
        >
        > **package**com.zzyy.study.iomultiplex.bio;<br><br>**import**java.io.IOException;<br>**import**java.io.OutputStream;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-08 15:21<br> */<br>***public class**RedisClient02<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        Socket socket = **new**Socket(**"127.0.0.1"**,6379);<br>        OutputStream outputStream = socket.getOutputStream();<br><br>        *//socket.getOutputStream().write("RedisClient01".getBytes());<br><br>***while**(**true**)<br>        {<br>            Scanner scanner = **new**Scanner(System.***in***);<br>            String string = scanner.next();<br>            **if**(string.equalsIgnoreCase(**"quit"**)) {<br>                **break**;<br>            }<br>            socket.getOutputStream().write(string.getBytes());<br>            System.***out***.println(**"------input quit keyword to finish......"**);<br>        }<br>        outputStream.close();<br>        socket.close();<br>    }<br>}<br><br>

      - 存在的问题
        > 多线程模型
        >
        > 每来一个客户端，就要开辟一个线程，如果来1万个客户端，那就要开辟1万个线程。
        >
        > 在操作系统中用户态不能直接开辟线程，需要调用内核来创建的一个线程，
        >
        > 这其中还涉及到用户状态的切换（上下文的切换），十分耗资源。
        >
        > 知道问题所在了，请问如何解决？？

        - 解决
          > 第一个办法：使用线程池
          >
          > 这个在客户端连接少的情况下可以使用，但是用户量大的情况下，你不知道线程池要多大，太大了内存可能不够，也不可行。
          >
          > 第二个办法：NIO（非阻塞式IO）方式
          >
          > 因为read()方法堵塞了，所有要开辟多个线程，如果什么方法能使read()方法不堵塞，这样就不用开辟多个线程了，这就用到了另一个IO模型，NIO（非阻塞式IO）

  - 总结

    - tomcat7之前就是用BIO多线程来解决多连接

- 目前我们的两个痛点

  - 两个痛点

    - accept

    - read

    - 在阻塞式 I/O 模型中，应用程序在从调用 recvfrom 开始到它返回有数据报准备好这段时间是阻塞的，<br>recvfrom返回成功后，应用进程才能开始处理数据报。

  - 阻塞式IO小总结
    > ![示意图](../images/c98cb0fe8182b06e.png)<br>图片文字（OCR）：阻 塞 式 I/O 发 起 非 阻 塞 式 I/O I/O 复 用 信 号 驱 动 | ℃ 异 步 I/O 将 数 从 内 核 尥 制 到 用 户 空 间 处 理 两 个 阶 段 第 一 阶 段 处 理 不 同 ， 第 二 阶 段 处 理 相 同 （ 阻 塞 于 rec 。 m 调 用 〕 5 种 《 / 0 模 型 的 比 较

  - 思考

    - 每个线程分配一个连接，必然会产生多个，既然是多个socket链接必然需要放入进容器，纳入统一管理

#### NIO
> | 当用户进程发出read操作时，如果kernel中的数据还没有准备好，那么它并不会block用户进程，而是立刻返回一个error。从用户进程角度讲 ，它发起一个read操作后，并不需要等待，而是马上就得到了一个结果。用户进程判断结果是一个error时，它就知道数据还没有准备好，于是它可以再次发送read操作。一旦kernel中的数据准备好了，并且又再次收到了用户进程的system call，那么它马上就将数据拷贝到了用户内存，然后返回。**所以，NIO特点是用户进程需要不断的主动询问内核数据准备好了吗？一句话，用轮询替代阻塞！** |
> | --- |
>
> ![示意图](../images/f2ef1573c8c8aa56.png)<br>图片文字（OCR）：进 程 反 调 田 recvfrom* 待 返 回 成 功 指 示 应 用 程 序 系 统 啁 用 EWOULDBLOCK 系 统 调 田 EWOULDBLOCK 系 统 啁 用 EWOULDBLOCK 系 统 调 用 返 回 功 指 示 处 理 数 庭 报 < - 菲 阻 塞 式 | / 0 模 型 虍 不 断 用 r “ 00m 轮 直 是 台 有 赦 报 甾 好 ． 轮 涧 崩 回 凸 用 C 以 J 数 庭 报 准 备 好 始 制 数 庭 报 核 制 到 用 户 空 间

- 先把面试回答拿下
  > 在NIO模式中，一切都是非阻塞的：
  >
  > accept()方法是非阻塞的，如果没有客户端连接，就返回无连接标识
  >
  > read()方法是非阻塞的，如果read()方法读取不到数据就返回空闲中标识，如果读取到数据时只阻塞read()方法读数据的时间
  >
  > 在NIO模式中，只有一个线程：
  >
  > 当一个客户端与服务端进行连接，这个socket就会加入到一个数组中，隔一段时间遍历一次，
  >
  > 看这个socket的read()方法能否读到数据，这样一个线程就能处理多个客户端的连接和读取了

- code案例

  - 上述以前的socket是阻塞的，另外开发一套API
    > <br>
    >
    > ![示意图](../images/4da7ba57e8cbbf34.png)<br>图片文字（OCR）：」 3u3 n 《 囗 」 3M3 niO Ch an n e 」 3M3 n i 0 C03 「 S 引 」 3M3 n i 0 」 niO 蒯 e 」 niO 蒯 3 ib 凵 怩 」 n 虍 蒯 sgi AsynchronousChannelGroup AsynchronousFiIeChannel AsynchronousSe 「 花「s0Ck引C03nn引 AsynchronousSocketChannel Ch an n els 日 atag 阉 mChann 引 FiI eCh an n 引 FiIeChanneLMapMOde FiI e LO ck MembershipKey Pipe Si n kCh an n 引 Pi SO 凵 rce Ch an n 引 SeI e ctabl e Ch an n 引 SelectionKey SeI e cto 「 Se 「 花「s0Ck引C03nn引 SocketChanneI Class SelectableChannel 」 ava-lang OöJect 」 ava_niO_cnannelS_SPi jaVa_nlO_Cnannel AII lmplemented lnterfaces ： 2103 ， 嵐 匕 02103 Direct Known SubcIasses ： östractlnterruptiölecnannel SelectaöleCnannel 1 ， Ch nn 1 Interruptib1eChanne1 址 匕 r c 匕 5 1 c 匕 bI Ch n 1 p 飞 止 过 c bs 亡 r c 匕 c1 巴 X 匕 巴 应 匕 C 匕 ln 匕 巴 mp1 巴 m 巴 n 匕 Ch nn 1 p 匕 b1 巴 Ch nn 巴 1 Achannel 5 1 c 。 r ． № order to be used 、 selector ， an 0f class must first be registered the g met represents the channel's regstration 、 xith the selector. Once registered 、 xith a selector ， a channel registered until it deregistered. This involves deallo theselector.

    - ServerSocketChannel

  - RedisServerNIO
    > **package**com.zzyy.study.iomultiplex.nio;<br><br>**import**java.io.IOException;<br>**import**java.net.InetSocketAddress;<br>**import**java.nio.ByteBuffer;<br>**import**java.nio.channels.ServerSocketChannel;<br>**import**java.nio.channels.SocketChannel;<br>**import**java.util.ArrayList;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-06 11:40<br> */<br>***public class**RedisServerNIO<br>{<br>    **static**ArrayList&lt;SocketChannel> *socketList*= **new**ArrayList<>();<br>    **static**ByteBuffer *byteBuffer*= ByteBuffer.*allocate*(1024);<br><br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        System.***out***.println(**"---------RedisServerNIO****启动等待中****......"**);<br>        ServerSocketChannel serverSocket = ServerSocketChannel.*open*();<br>        serverSocket.bind(**new**InetSocketAddress(**"127.0.0.1"**,6379));<br>        serverSocket.configureBlocking(**false**);*//**设置为非阻塞模式<br><br>***while**(**true**)<br>        {<br>            **for**(SocketChannel element : *socketList*)<br>            {<br>                **int**read = element.read(*byteBuffer*);<br>                **if**(read > 0)<br>                {<br>                    System.***out***.println(**"-----****读取数据****: "**+read);<br>                    *byteBuffer*.flip();<br>                    **byte**[] bytes = **new byte**[read];<br>                    *byteBuffer*.get(bytes);<br>                    System.***out***.println(**new**String(bytes));<br>                    *byteBuffer*.clear();<br>                }<br>            }<br><br>            SocketChannel socketChannel = serverSocket.accept();<br>            **if**(socketChannel != **null**)<br>            {<br>                System.***out***.println(**"-----****成功连接****: "**);<br>                socketChannel.configureBlocking(**false**);*//**设置为非阻塞模式<br>**socketList*.add(socketChannel);<br>                System.***out***.println(**"-----socketList size: "**+*socketList*.size());<br>            }<br>        }<br>    }<br>}<br><br>

  - RedisClient01
    > **package**com.zzyy.study.iomultiplex.nio;<br><br>**import**java.io.IOException;<br>**import**java.io.OutputStream;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-06 10:20<br> */<br>***public class**RedisClient01<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        System.***out***.println(**"------RedisClient01 start"**);<br>        Socket socket = **new**Socket(**"127.0.0.1"**,6379);<br>        OutputStream outputStream = socket.getOutputStream();<br>        **while**(**true**)<br>        {<br>            Scanner scanner = **new**Scanner(System.***in***);<br>            String string = scanner.next();<br>            **if**(string.equalsIgnoreCase(**"quit"**)) {<br>                **break**;<br>            }<br>            socket.getOutputStream().write(string.getBytes());<br>            System.***out***.println(**"------input quit keyword to finish......"**);<br>        }<br>        outputStream.close();<br>        socket.close();<br>    }<br>}<br><br>

  - RedisClient02
    > **package**com.zzyy.study.iomultiplex.nio;<br><br>**import**java.io.IOException;<br>**import**java.io.OutputStream;<br>**import**java.net.Socket;<br>**import**java.util.Scanner;<br><br>*/**<br> *****@auther****zzyy<br> *****@create****2020-12-06 10:2asds7<br> */<br>***public class**RedisClient02<br>{<br>    **public static void**main(String[] args) **throws**IOException<br>    {<br>        System.***out***.println(**"------RedisClient02 start"**);<br><br><br>        Socket socket = **new**Socket(**"127.0.0.1"**,6379);<br>        OutputStream outputStream = socket.getOutputStream();<br><br>        **while**(**true**)<br>        {<br>            Scanner scanner = **new**Scanner(System.***in***);<br>            String string = scanner.next();<br>            **if**(string.equalsIgnoreCase(**"quit"**)) {<br>                **break**;<br>            }<br>            socket.getOutputStream().write(string.getBytes());<br>            System.***out***.println(**"------input quit keyword to finish......"**);<br>        }<br>        outputStream.close();<br>        socket.close();<br>    }<br>}<br><br>

- 存在的问题和优缺点
  > NIO成功的解决了BIO需要开启多线程的问题，NIO中一个线程就能解决多个socket，但是还存在2个问题。
  >
  > **问题一：**
  >
  > 这个模型在客户端少的时候十分好用，但是客户端如果很多，
  >
  > 比如有1万个客户端进行连接，那么每次循环就要遍历1万个socket，如果一万个socket中只有10个socket有数据，也会遍历一万个socket，就会做很多无用功，每次遍历遇到 read 返回 -1 时仍然是一次浪费资源的系统调用。
  >
  > **问题二：**
  >
  > 而且这个遍历过程是在用户态进行的，用户态判断socket是否有数据还是调用内核的read()方法实现的，这就涉及到用户态和内核态的切换，每遍历一个就要切换一次，开销很大因为这些问题的存在。
  >
  > 优点：不会阻塞在内核的等待数据过程，每次发起的 I/O 请求可以立即返回，不用阻塞等待，实时性较好。
  >
  > 缺点：轮询将会不断地询问内核，这将占用大量的 CPU 时间，系统资源利用率较低，所以一般 Web 服务器不使用这种 I/O 模型。
  >
  > 结论：让Linux内核搞定上述需求，我们将一批文件描述符通过一次系统调用传给内核由内核层去遍历，才能真正解决这个问题。IO多路复用应运而生，也即将上述工作直接放进Linux内核，不再两态转换而是直接从内核获得结果，**因为内核是非阻塞的。**

  - 问题升级：

    - 如何用单线程处理大量的链接？

  - 非阻塞式IO小总结
    > ![示意图](../images/63e3814d6027e4bd.png)<br>图片文字（OCR）：阻 塞 式 I/O 非 阻 塞 式 I/O 检 查 检 查 检 查 阻 塞 I/O 复 用 信 号 驱 动 | ℃ 异 步 I/O 处 理 两 个 阶 段 将 数 从 内 核 尥 制 到 用 户 空 间 第 一 阶 段 处 理 不 同 ， 第 二 阶 段 处 理 相 同 （ 阻 塞 于 rec 。 m 调 用 〕 5 种 《 / 0 模 型 的 比 较

#### IO Multiplexing（IO多路复用）

- 是什么

  - 词牌
    > <br>
    >
    > ![示意图](../images/4f4f8540f80ac117.png)<br>图片文字（OCR）：BaidäN 首 页 秒 丬 董 百 科 特 色 百 科 多 路 复 厍 用 户 进 入 词 纟 收 藏 242 》 1 多 路 复 用 或 计 算 枳 网 络 系 统 中 ， 的 带 富 或 往 往 会 大 于 传 输 单 一 信 号 的 求 ， 为 了 有 效 地 利 用 个 同 时 传 输 多 路 信 号 ， 这 就 罡 所 诣 的 多 路 复 用 技 术 （ M 酣 0 “ ing ） 。 采 用 多 路 复 用 技 术 能 把 多 个 信 号 组 含 起 来 在 一 条 上 进 行 传 输 ， 在 远 距 离 传 输 时 可 大 大 壭 省 的 安 装 和 维 护 。 频 分 多 路 复 用 FDM (Frequency Division M 酣 ip xing ） 和 时 分 多 路 复 ,*TDM (Time Division M 酣 ip xing ） 罡 两 种 品 常 用 的 多 复 用 技 术 。 中 文 名 外 文 名 多 路 用 Multiplexing 用 字 科 籁 分 、 频 分 、 时 分 、 码 分 多 路 用

  - 模型
    > I/O多路复用在英文中其实叫 I/O multiplexing
    >
    > ![示意图](../images/33eea88f306ad7ad.png)
    >
    > 多个Socket复用一根网线这个功能是在内核＋驱动层实现的
    >
    > I/O multiplexing 这里面的 multiplexing 指的其实是在单个线程通过记录跟踪每一个Sock(I/O流)的状态来同时管理多个I/O流. 目的是尽量多的提高服务器的吞吐能力。
    >
    > ![示意图](../images/35f8f6c0746de3ca.png)<br>图片文字（OCR）：Time division multiplexing [ n 地 足
    >
    > 大家都用过nginx，nginx使用epoll接收请求，ngnix会有很多链接进来， epoll会把他们都监视起来，然后像拨开关一样，谁有数据就拨向谁，然后调用相应的代码处理。redis类似同理

  - FileDescriptor
    > 文件描述符（File descriptor）是计算机科学中的一个术语，是一个用于表述指向文件的引用的抽象化概念。文件描述符在形式上是一个非负整数。实际上，它是一个索引值，指向内核为每一个进程所维护的该进程打开文件的记录表。当程序打开一个现有文件或者创建一个新文件时，内核向进程返回一个文件描述符。在程序设计中，一些涉及底层的程序编写往往会围绕着文件描述符展开。但是文件描述符这一概念往往只适用于UNIX、Linux这样的操作系统。
    >
    > ![示意图](../images/a710f3f95bc5a4ef.png)<br>图片文字（OCR）：率 lnstances Of the fi[e descr 、 讠 亡 引 、 c 饭 IS s S e rve as an opaque hand[e 率 亡 0 the under 、 [ying machine-spectfic structure representing an 0 n fi[e, an 0 n socket, 率 u S {@L FiLeInputStream 率 舁 〕 >A [ 讠 ca 亡 讠 巧 s h 0 u [ d no 亡 @g_u_tt_g_c pavani Dtwanj1 @5_@n_C_g JDKI · 9 0 S 0 rC 0 Sink Of bytes. a fi[e descr 、 亡 引 、 is 亡 0 0 、 eate a {@《也n々 Fi [ eOutputStream} 亡 0 contain 讠 亡 ． create their own fi[e descr 、 亡 引 、 s ． public final class Fi1eDescr 、 iptor 、 int fd; private long handle; private private C10seab1e parent; L1st&lt;C10seab1e> otherparents; private boolean closed ； private

  - IO多路复用
    > | IO multiplexing就是我们说的select，poll，epoll，有些技术书籍也称这种IO方式为event driven IO事件驱动IO。就是通过一种机制，一个进程可以监视多个描述符，一旦某个描述符就绪（一般是读就绪或者写就绪），能够通知程序进行相应的读写操作。可以基于一个阻塞对象并同时在多个描述符上等待就绪，而不是使用多个线程(每个文件描述符一个线程，每次new一个线程)，这样可以大大节省系统资源。所以，I/O 多路复用的特点是通过一种机制一个进程能同时等待多个文件描述符而这些文件描述符（套接字描述符）其中的任意一个进入读就绪状态，select，poll，epoll等函数就可以返回。 |
    > | --- |
    >
    > ![示意图](../images/a65b0fc00625b23c.png)<br>图片文字（OCR）：应 用 程 序 系 統 涯 用 讲 程 受 阻 于 s 引 ect 调 总 。 等 待 可 能 多 个 套 接 字 孑 中 任 一 个 变 为 可 读 返 回 可 读 条 件 系 嶙 调 用 敢 诓 制 到 应 用 缓 冲 区 期 间 进 程 俐 不 丿 O 复 用 模 型 数 庭 报 准 备 好 0 制 完 成 “ ， 淵 用 胆 塞 与 多 等 待 数 嘱 个 文 碰 述 符 L, 等 待 有 麾 报 准 耳 梅 赦 庭 从 内 核 制 到 用 户 空 间

- 说人话
  > 模拟一个tcp服务器处理30个客户socket，一个监考老师监考多个学生，谁举手就应答谁。
  >
  > 假设你是一个监考老师，让30个学生解答一道竞赛考题，然后负责验收学生答卷，你有下面几个选择：
  >
  > 第一种选择：按顺序逐个验收，先验收A，然后是B，之后是C、D。。。这中间如果有一个学生卡住，全班都会被耽误,你用循环挨个处理socket，根本不具有并发能力。
  >
  > <br>
  >
  > 第二种选择：你创建30个分身线程，每个分身线程检查一个学生的答案是否正确。 这种类似于为每一个用户创建一个进程或者线程处理连接。
  >
  > <br>
  >
  > 第三种选择，你站在讲台上等，谁解答完谁举手。这时C、D举手，表示他们解答问题完毕，你下去依次检查C、D的答案，然后继续回到讲台上等。此时E、A又举手，然后去处理E和A。。。这种就是IO复用模型。Linux下的select、poll和epoll就是干这个的。
  >
  > 将用户socket对应的fd注册进epoll，然后epoll帮你监听哪些socket上有消息到达，这样就避免了大量的无用操作。此时的socket应该采用非阻塞模式。这样，整个过程只在调用select、poll、epoll这些调用的时候才会阻塞，收发客户消息是不会阻塞的，整个进程或者线程就被充分利用起来，这就是事件驱动，所谓的reactor反应模式。

- 能干嘛

  - Redis单线程如何处理那么多并发客户端连接，为什么单线程，为什么快
    > Redis的IO多路复用
    >
    > Redis利用epoll来实现IO多路复用，将连接信息和事件放到队列中，依次放到事件分派器，事件分派器将事件分发给事件处理器。
    >
    > ![示意图](../images/62d179ff64632e99.png)<br>图片文字（OCR）：凿 妾 应 答 处 理 器 事 件 派 发 器 t key scoket scoket scoket DABL 定 AE R AE READAB | 0 多 路 复 用 (epcll) AE WRIT BLE DABL Redis 队 列 SS s2
    >
    > | Redis 服务采用 Reactor 的方式来实现文件事件处理器（每一个网络连接其实都对应一个文件描述符） 所谓 I/O 多路复用机制，就是说通过一种机制，可以监视多个描述符，一旦某个描述符就绪（一般是读就绪或写就绪），能够通知程序进行相应的读写操作。这种机制的使用需要 select 、 poll 、 epoll 来配合。多个连接共用一个阻塞对象，应用程序只需要在一个阻塞对象上等待，无需阻塞等待所有连接。当某条连接有新的数据可以处理时，操作系统通知应用程序，线程从阻塞状态返回，开始进行业务处理。 |
    > | --- |
    > | 所谓 I/O 多路复用机制，就是说通过一种考试监考机制，一个老师可以监视多个考生，一旦某个考生举手想要交卷了，能够通知监考老师进行相应的收卷子或批改检查操作。所以这种机制需要调用班主任(select/poll/epoll)来配合。多个考生被同一个班主任监考，收完一个考试的卷子再处理其它人，无需等待所有考生，谁先举手就先响应谁，当又有考生举手要交卷，监考老师看到后从讲台走到考生位置，开始进行收卷处理。 |

  - Reactor设计模式

    - 是什么
      > 基于 I/O 复用模型：多个连接共用一个阻塞对象，应用程序只需要在一个阻塞对象上等待，无需阻塞等待所有连接。当某条连接有新的数据可以处理时，操作系统通知应用程序，线程从阻塞状态返回，开始进行业务处理。
      >
      > Reactor 模式，是指通过一个或多个输入同时传递给服务处理器的服务请求的事件驱动处理模式。服务端程序处理传入多路请求，并将它们同步分派给请求对应的处理线程，Reactor 模式也叫 Dispatcher 模式。即 I/O 多了复用统一监听事件，收到事件后分发(Dispatch 给某进程)，是编写高性能网络服务器的必备技术。===笔记最下方还有！
      >
      > ![示意图](../images/6a10512c99e50bec.png)<br>图片文字（OCR）：Client M(Event) 请 求 (Event) | Client *(Event) Client 应 用 程 序 ServiceHandler eventDispatch Reactor Dispatch Dis 处 理 线 程 EventHandler eventHandle 处 理 线 程 EventHandler eventHandle EventH andler eventHandle
      >
      > Reactor 模式中有 2 个关键组成：
      >
      > 1）Reactor：Reactor 在一个单独的线程中运行，负责监听和分发事件，分发给适当的处理程序来对 IO 事件做出反应。 它就像公司的电话接线员，它接听来自客户的电话并将线路转移到适当的联系人；
      >
      > 2）Handlers：处理程序执行 I/O 事件要完成的实际事件，类似于客户想要与之交谈的公司中的实际办理人。Reactor 通过调度适当的处理程序来响应 I/O 事件，处理程序执行非阻塞操作。

    - 每一个网络连接其实都对应一个文件描述符
      > <br>
      >
      > ![示意图](../images/d0b31cfa0a4d4db2.png)<br>图片文字（OCR）：。 00
      >
      > | Redis 服务采用 Reactor 的方式来实现文件事件处理器（每一个网络连接其实都对应一个文件描述符） Redis基于Reactor模式开发了网络事件处理器，这个处理器被称为文件事件处理器。它的组成结构为4部分：多个套接字、IO多路复用程序、文件事件分派器、事件处理器。因为文件事件分派器队列的消费是单线程的，所以Redis才叫单线程模型 |
      > | --- |

- select, poll, epoll 都是I/O多路复用的具体的实现

  - C语言struct结构体语法简介
    > ![示意图](../images/12d96cc3a80710bf.png)<br>图片文字（OCR）：定 义 结 构 六 了 违 叟 纭 》 0 您 必 须 底 甲 struct'ä, struct 语 钔 又 了 一 个 包 念 多 个 成 的 新 的 数 类 型 Struct type_name { member typel member namel, member type2 m 已 b 巴 「 name2, member type3 member name3, } object n 已 me S , struct 的 如 下 ： type name 结 类 型 的 称 ， member typel member namel 是 旀 惬 的 壹 量 义 比 如 inti; 者 float f; 者 其 他 有 效 的 壹 量 “ 又 的 昆 · 后 一 0 分 号 之 前 ， 您 可 以 唱 一 0 多 0 壹 量 是 可 的 ： 下 面 是 声 明 一 类 型 800ks ， 壹 量 六 book ： 300k5 t tle [ 52 ] ； autho 「 [ 52 ] ； subject[løø]; book d ； } b00
    >
    > ![示意图](../images/e1fb0cfe6a8d8523.png)<br>图片文字（OCR）：typedef 关 腱 字 下 面 是 一 种 管 望 的 义 纭 的 方 您 可 以 为 创 的 类 型 一 个 别 。 例 如 ： typedef } 800k5 「 300k5 t00 [ 52 ] ； sub 〕 已 匚 [ 122 ] ； 000k 1d ； 现 在 ， 您 可 以 直 底 甲 。 来 过 E 类 型 的 变 量 而 不 需 底 用 struct 关 字 ： 下 面 是 例 ： 300ks 800k1J 3D0k2 ；

  - select方法

    - Linux官网或者man
      > ![示意图](../images/0a13d2e240c6a55f.png)<br>图片文字（OCR）：select( int nfds, fd set fd set fd set struct *readfds ， *writefds ， *exceptfds ， timeval *timeout ） ； ／ / nfds ． 监 控 的 文 件 描 述 符 集 里 最 大 文 件 描 述 符 加 1 / / readfds: 监 控 有 读 数 据 到 达 文 件 描 述 符 集 合 ， 传 入 传 出 参 数 监 控 写 数 据 到 达 文 件 描 述 符 集 合 ， 传 入 传 出 参 数 / / writefds ： 监 控 异 常 发 生 达 文 件 描 述 符 集 合 ， 传 入 传 出 参 数 ／ / exceptfds ： / / timeout ： 定 时 阻 塞 监 控 时 间 ， 3 种 情 况 / / 1 NULL ， 永 远 等 下 去 等 待 固 定 时 间 ／ / 2 设 置 timeval. / / 3 ． 设 置 timeva 《 里 时 间 均 为 0 ， 检 查 描 述 字 后 立 即 返 回 ， 轮 询
      >
      > | select 函数监视的文件描述符分3类，分别是readfds、writefds和exceptfds，将用户传入的数组拷贝到内核空间 调用后select函数会阻塞，直到有描述符就绪（有数据 可读、可写、或者有except）或超时（timeout指定等待时间，如果立即返回设为null即可），函数返回。 当select函数返回后，可以通过遍历fdset，来找到就绪的描述符。 |
      > | --- |

      - https://man7.org/linux/man-pages/man2/select.2.html

      - select是第一个实现 (1983 左右在BSD里面实现)

    - 用户态我们自己写的java代码思想
      > ![示意图](../images/cab42cceb84f0472.png)<br>图片文字（OCR）：/ 艹 率 s “ 亡 真 它 是 炖 毋 产 专 劳 垒 d 007 每 一 ． 然 oc 亡 应 ， 安 愆 、 r 囗 y 巨 s 亡 吻 的 那 ' 个 丿 贝 了 内 茂 率 内 态 夹 孬 办 树 为 毋 丆 下 为 c 亡 走 00 为 之 走 专 毋 内 鋈 的 ， ， 所 考 贝 到 0 率 过 办 籽 的 ： 伢 小 孱 一 一 直 毋 户 态 桠 内 榄 切 蒺 了 h le (true) { for (socketchannel element SOC 々 e 亡 廴 讠 s 亡 ） { int r 、 ead element · 、 ead(byteBuffer) , 主f0 、 ead > 9 ） system.out.pr 、 intln( byteBuffer.f11P(); 一 读 取 数 据 ： 、 ead) ； byte[] bytes = new byte[r 、 ead]; byteBuffer.get(bytes); System.out.pr 、 lntln(new Str 、 ing(bytes)), byteBuffer.c1ear 、 (), socketchannel socketchannel if(socketchannel ！ = null) system.out.pr 、 lntln( ser 、 ver 、 socket · accept() , 一 成 功 连 接 ： " ） ； socketChanne1 · conflgur 、 eB10ck1ng(fa1se) ； soc 々 e 亡 廴 add(socketchannel); system.out.pr 、 lntln( -socketList size: +socketList.size()),

    - C语言代码
      > ![示意图](../images/e33379e40c2c117f.png)<br>图片文字（OCR）：分 析 s 引 e 〔 t 丕 数 的 执 行 流 程 。 s 引 e 〔 t 是 一 一 个 阻 丕 数 ， 当 没 有 数 庭 时 ， 会 一 直 阻 塞 在 s t 2 ． 当 有 数 庭 时 会 将 rset 中 对 应 的 那 一 位 置 为 1 3 ． s e 〔 t 丕 数 返 回 ， 不 再 阻 4 · 洹 历 文 僻 描 述 符 数 绢 ， 判 断 哪 个 忆 被 舀 位 了 & 读 取 数 届 ， 然 后 处 理
      >
      > ![示意图](../images/eed5553feda53b83.png)<br>图片文字（OCR）：sockfd = socket(AF_INET ， SOCK_STREAM memset (&add r ， ‰ si zeof (addr)); addr.sin—famtly = AF_INET; addr ， s i n—port = htons( 2000 ） ； addr. sin—addr. s—addr = INADDR—ANY ； bind(sockfd ， (struct sockaddr*)&addr listen (sockfd ， 5); for = 0 ； i<5; i++) 模 拟 5 个 客 户 端 连 接 ， sizeof(addr)); memset(&client ， 9 ， sizeof (client)); addrlen = sizeof(client); fdsCi] accept(sockfd ， (struct sockaddr*)&client ， &addrlen); if(fdsCi] > max) max = fds[i]; 找 到 一 个 最 大 的 文 亻 牛 庙 述 符
      >
      > ![示意图](../images/ebcd90eb6447714f.png)<br>图片文字（OCR）：while(l){ FD_ZER0(&rset); for (i = i< 5 ； i + + FD_SET(fdsCi] ， &rset); puts("round again' ） ； &rset 是 个 bitman. 里 5 个 立 偉 備 怵 符 分 别 是 0 ， 1, 乙 生 5 ， 7 ， 那 么 个 b 山 ap 为 01101101 select(max+l ， &rset ， NULL ， NULL ， NULL); if (FD-ISSET(fdsCi] ， &rset)){ memset(buffer ， MAXBUF); read(fdsCiJ ， buffer ， 卜 XBUF ） ； puts(buffer); ect0 是 一 个 系 统 调 用 ， 它 会 堵 塞 直 到 有 数 据 发 送 到 socket ， select 会 tB&rsetfÉ 应 的 位 首首 位 ， 但 并 不 会 返 回 哪 个 socket 有 数 据 用 户 态 只 要 谝 历 & rset ， 看 哪 一 位 被 首 位 了 ， 不 需 要 每 次 调 用 系 统 调 用 来 判 断 了 ， 效 率 有 很 大 提 升 ， 谝 历 到 被 置 位 的 文 亻 牛 庙 述 符 就 进 行 读 取

    - 优点
      > select 其实就是把NIO中用户态要遍历的fd数组(我们的每一个socket链接，安装进ArrayList里面的那个)拷贝到了内核态，让内核态来遍历，因为用户态判断socket是否有数据还是要调用内核态的，所有拷贝到内核态后，这样遍历判断的时候就不用一直用户态和内核态频繁切换了
      >
      > 从代码中可以看出，select系统调用后，返回了一个置位后的&rset，这样用户态只需进行很简单的二进制比较，就能很快知道哪些socket需要read数据，有效提高了效率
      >
      > ![示意图](../images/cbbcb07cf78ed4d7.png)<br>图片文字（OCR）：while(l){ FD_ZER0(&rset); for (i = i< 5 ； i + + FD_SET(fdsCi] ， &rset); puts("round again' ） ； &rset 是 个 bitman. 里 5 个 立 偉 備 怵 符 分 别 是 0 ， 1, 乙 生 5 ， 7 ， 那 么 个 b 山 ap 为 01101101 ect0 是 一 个 系 统 调 用 ， 它 会 堵 塞 直 到 有 数 据 发 送 到 select(max+l ， &rset ， NULL ， NULL ， NULL); socket, ect 会 把 & rset 相 应 的 位 首 首 位 ， 但 并 不 会 if (FD-ISSET(fdsCi] ， &rset)){ memset(buffer ， MAXBUF); read(fdsCi] ， buffer ， 卜 XBUF ） ； puts(buffer); 1 返 回 哪 个 socket 有 数 据 用 户 态 只 要 遍 历 & rset ， 看 哪 一 位 被 首 位 了 ， 不 需 要 每 次 调 用 系 统 调 用 来 判 断 了 ， 效 率 有 很 大 提 升 ， 遍 历 到 被 置 位 的 文 亻 牛 庙 述 符 就 进 行 读 取

    - 缺点
      > ![示意图](../images/69bba8dc2a39163a.png)<br>图片文字（OCR）：s 引 e 〔 t 丕 数 的 缺 点 1 ． bitmap 默 认 大 小 为 1024 ， 虽 然 可 以 整 但 还 是 有 限 0 的 2 ． rset 每 次 循 环 都 必 须 重 新 置 位 为 0 ， 不 可 重 复 便 厍 3 ． 尽 管 将 rset 从 厍 户 态 拷 贝 到 内 核 态 由 内 核 态 判 断 是 台 有 数 庭 ， 但 是 还 是 有 拷 贝 的 开 4 ． 当 有 数 庭 时 s 引 e 〔 t 就 会 返 回 ， 但 是 se 《 t 亟 数 并 不 知 道 哪 个 文 件 描 述 符 有 数 庭 了 ， 后 面 还 要 再 次 对 文 件 描 述 符 数 组 进 行 历 。 效 率 比 较 低
      >
      > 1、bitmap最大1024位，一个进程最多只能处理1024个客户端
      >
      > 2、&rset不可重用，每次socket有数据就相应的位会被置位
      >
      > 3、文件描述符数组拷贝到了内核态(只不过无系统调用切换上下文的开销。（内核层可优化为异步事件通知）)，仍然有开销。select 调用需要传入 fd 数组，需要拷贝一份到内核，高并发场景下这样的拷贝消耗的资源是惊人的。（可优化为不复制）
      >
      > 4、select并没有通知用户态哪一个socket有数据，仍然需要O(n)的遍历。select 仅仅返回可读文件描述符的个数，具体哪个可读还是要用户自己遍历。（可优化为只返回给用户就绪的文件描述符，无需用户做无效的遍历）
      >
      > 我们自己模拟写的是，RedisServerNIO.java,只不过将它内核化了。

    - select小结论
      > <br>
      >
      > select方式，既做到了一个线程处理多个客户端连接（文件描述符），又减少了系统调用的开销（多个文件描述符只有一次 select 的系统调用 + N次就绪状态的文件描述符的 read 系统调用

  - poll方法

    - Linux官网或者man
      > <br>
      >
      > ![示意图](../images/14184344f4439143.png)<br>图片文字（OCR）：int po ll(struct pollfd *fds ， nfds t nfds ， i nt timeout); struct pollfd { / * f 土 le descriptor * / int fd; / * requested events * / short events ； / * returned events * / S ；

      - https://man7.org/linux/man-pages/man2/poll.2.html

      - 1997年实现了poll

    - C语言代码
      > ![示意图](../images/a654977a78a5677e.png)<br>图片文字（OCR）：p 酬 的 执 行 流 程 ： 1 。 将 五 个 fd 方 户 态 拷 贝 到 内 核 态 2 ． po 日 为 阝 且 方 法 ， 执 行 p 引 》 方 法 ， 如 果 有 数 庭 会 将 fd 对 应 的 revents 置 为 POLLIN 3 ． p 引 》 方 法 返 回 4 ． 循 环 历 ， 查 找 哪 个 fd 被 置 位 为 POL 凵 N 了 5 ． 为 0 便 于 过 总 & 对 置 位 的 fd 进 行 读 取 和 处 理 解 决 的 问 题 ． 1 决 了 bitm 叩 大 小 限 制 2 ． 解 决 了 rset 不 可 重 用 的 情 况 后 面 由 于 二 者 原 理 相 同 ， 所 以 没 能 解 决
      >
      > ![示意图](../images/e5a27503a96d767f.png)<br>图片文字（OCR）：for (i=ø;i<5;i++) 模 拟 5 个 客 户 端 连 接 memset(&cli ent ， 9 ， sizeof (client)); addrlen = sizeof()l tent) ； pollfdsCi].fd = accept(sockfd ， (struct sockaddr* ） & （ 1 i ent ， pol I fds 巨 ] ． events = POLLIN; 汶 5 个 socket 只 关 系 读 事 件 sleep(l); while(l){ puts("round again"); struct pollfd { 讠 nt fd ； 文 件 庙 述 符 s events ； 关 系 的 事 件 ， 比 如 读 事 亻 牛 或 写 事 件 short revents ； 如 果 该 文 件 庙 述 符 有 事 亻 牛 发 生 首 1 &addrlen); poll(pollfds ， 5 ， 5Ø 0 ） ； p 酬 中 传 入 p 酬 fds 数 组 ， 交 给 内 核 判 断 是 否 有 事 件 发 生 ， 如 果 哪 个 发 生 事 件 则 revents 首 1 for(i=O;i<5;i++) { 遍 历 数 组 ， 找 到 哪 个 p 酬 fd 有 事 件 发 生 if （ po 且 fds 巨 ] ． revents & POLLIN){ pollfds[i] · revents = 0 ； 找 到 后 reventsMO memset(buffer ， 9 ， MAXBUF); read(pollfds[i] .fd ， buffer ， MAXBUF); 读 取 数 据 puts(buffer);

    - 优点
      > 1、poll使用pollfd数组来代替select中的bitmap，数组没有1024的限制，可以一次管理更多的client。它和 select 的主要区别就是，去掉了 select 只能监听 1024 个文件描述符的限制。
      >
      > 2、当pollfds数组中有事件发生，相应的revents置位为1，遍历的时候又置位回零，实现了pollfd数组的重用

    - 问题
      > <br>
      >
      > poll 解决了select缺点中的前两条，其本质原理还是select的方法，还存在select中原来的问题
      >
      > 1、pollfds数组拷贝到了内核态，仍然有开销
      >
      > 2、poll并没有通知用户态哪一个socket有数据，仍然需要O(n)的遍历

  - epoll方法

    - Linux官网或者man
      > ![示意图](../images/c01c40e4e714cc28.png)<br>图片文字（OCR）：土 nt epol 工 create(int size); 土 epoll ctl(int epfd, epfd ： 是 ep 一 〔 reate0 的 回 值 , 表 示 。 p 作 ． 三 个 宏 来 表 示 ： äQEPOLL_CTL_ADD, 胤 蜍 E 卩 0 LL CTL DEL, 改 E 卩 OLL CTL MODa 三 作 对 fd 的 监 听 int fd, fd ： 是 监 听 的 fd （ 文 件 描 i 〕 struct epoII event *event ） ； epoll event: 眚 诉 内 核 要 监 听 什 么 事 int epol 工 wait(int epfd, struct epo 11 event *events ， int t imeout ） ；![示意图](../images/218c34c6e6cb77dd.png)<br>图片文字（OCR）：st r u ct eP011 uint32 t epoll_data event { t data, / * 0 [ t v en ts * / / * Yser data variabLe * / //events 酽 以 走 以 下 刀 .• ： 表 示 对 应 的 文 件 描 述 符 可 以 读 （ 问 括 对 端 SO 巛 ET 正 常 关 闭 ） EPOLLIN ： 表 示 对 应 的 文 件 描 述 符 可 以 写 ， EPOL LOIJT
      >
      > ![示意图](../images/193518e52bf764e7.png)<br>图片文字（OCR）：印 引 膜 作 过 程 要 三 个 口 ， 分 别 如 下 int epoll_create(int size); / 7 一 个 。 酌 ， s 让 已 礻 个 听 一 夹 百 int epoll ctl(int epfd, int op, int fd, struct epoll event *event) int epoll wait(int epfd, struct Ep011 event ． events, int maxevents , int timeout) 」
      >
      > | int epoll_create(int size) | 参数size并不是限制了epoll所能监听的描述符最大个数，只是对内核初始分配内部数据结构的一个建议 |
      > | --- | --- |
      > | int epoll_ctl(int epfd, int op, int fd, struct epoll_event *event) | 见上图 |
      > | int epoll_wait(int epfd, struct epoll_event * events, int maxevents, int timeout) | 等待epfd上的io事件，最多返回maxevents个事件。参数events用来从内核得到事件的集合，maxevents告之内核这个events有多大。 |

      - https://man7.org/linux/man-pages/man7/epoll.7.html

      - 在2002年被大神 Davide Libenzi (戴维德·利本兹)发明出来了

    - 三步调用

      - epoll_create

        - 创建一个 epoll 句柄

          - （无标题主题）　![主题图片](../images/efd2b3223f261188.png)

      - epoll_ctl

        - 向内核添加、修改或删除要监控的文件描述符

          - （无标题主题）　![主题图片](../images/6be2c4411c64e10b.png)

      - epoll_wait

        - 类似发起了select() 调用

          - （无标题主题）　![主题图片](../images/a49ac352797429e9.png)

    - C语言代码
      > ![示意图](../images/980ce8feedd43bc9.png)<br>图片文字（OCR）：epoll 是 非 阝 且 蔗 的 是 非 阻 塞 的 ！ ！ ep 引 《 的 执 行 流 礻 呈 ． 1 ． 当 有 数 据 的 时 候 ， 会 把 相 应 的 文 僻 描 述 符 " 置 位 " 但 是 印 。 殳 有 reventfiF 位 ， 所 以 并 不 是 真 正 的 舀 位 。 汶 时 候 会 把 有 数 庭 的 文 件 描 述 符 放 到 队 首 。 2 ． 印 酬 会 返 回 有 数 据 的 文 僻 描 述 符 的 个 数 3 ． 根 据 返 回 的 个 数 读 取 前 N 个 文 亻 牛 描 述 符 茈 可 4 ． 读 取 处 理
      >
      > ![示意图](../images/6dae6101cbf9811d.png)<br>图片文字（OCR）：st ruct epol I —event eventsC5] ； int epfd = epol l—c reat e( 10 ） ． ， epoll create0 在 内 核 开 辟 一 块 内 存 空 间 ， 用 来 存 放 ep 酬 中 fd 的 数 据 结 构 for (i=Ø;i<5;i++) 模 拟 5 个 客 户 端 连 接 static struct epoll—event ev; memset(&cl i ent ， 0 ， si zeof (client)); addrlen = sizeof(client); ep 酬 中 fd 的 数 据 结 构 和 p 酬 中 的 差 不 多 ， 只 是 没 有 了 revents ev. ta ． fd = accept(sockfd ， (struct sockaddr*)&client ， &add rl (n) ； ev ． events = EPOLLIN; epoll-ctl(epfd ， EPOLL—CTL—ADD ， ev.data. fd ， &ev) ； epoll 引 0 把 每 一 个 socket 的 f 〔 据 结 构 放 到 ep 酬 create0 创 建 while(l){ puts(" round again"); n fds = epoll—wait(epfd ， events ， for(i=ø;i&lt;nfds; i++) { 遍 历 就 绪 链 表 ， memset(buffer ， 0 ， MAXBUF); read(events 巨 ] · data. fd ， puts(buffer); 的 内 存 空 间 中 5 ， 100 ） ； epoll wait0 阝 且 塞， 只 有 当 ep 酬 create0 中 创 建 的 内 存 空 间 中 的 fd 有 事 件 发 生 ， 才 会 把 汶 些 fd 放 入 就 绪 链 表 中 ， 返 回 就 绪 fd 的 ． 个 读 取 数 据 buffe r ， MAXBUF);

    - 结论
      > 多路复用快的原因在于，操作系统提供了这样的系统调用，使得原来的 while 循环里多次系统调用，
      >
      > 变成了一次系统调用 + 内核层遍历这些文件描述符。
      >
      > epoll是现在最先进的IO多路复用器，Redis、Nginx，linux中的Java NIO都使用的是epoll。
      >
      > 这里“多路”指的是多个网络连接，“复用”指的是复用同一个线程。
      >
      > 1、一个socket的生命周期中只有一次从用户态拷贝到内核态的过程，开销小
      >
      > 2、使用event事件通知机制，每次socket中有数据会主动通知内核，并加入到就绪链表中，不需要遍历所有的socket
      >
      > 在多路复用IO模型中，会有一个内核线程不断地去轮询多个 socket 的状态，只有当真正读写事件发送时，才真正调用实际的IO读写操作。因为在多路复用IO模型中，只需要使用一个线程就可以管理多个socket，系统不需要建立新的进程或者线程，也不必维护这些线程和进程，并且只有真正有读写事件进行时，才会使用IO资源，所以它大大减少来资源占用。多路I/O复用模型是利用 select、poll、epoll 可以同时监察多个流的 I/O 事件的能力，在空闲的时候，会把当前线程阻塞掉，当有一个或多个流有 I/O 事件时，就从阻塞态中唤醒，于是程序就会轮询一遍所有的流（epoll 是只轮询那些真正发出了事件的流），并且只依次顺序的处理就绪的流，这种做法就避免了大量的无用操作。 采用多路 I/O 复用技术可以让单个线程高效的处理多个连接请求（尽量减少网络 IO 的时间消耗），且 Redis 在内存中操作数据的速度非常快，也就是说内存内的操作不会成为影响Redis性能的瓶颈

  - 三个方法对比
    > ![示意图](../images/d1c2a1ecf9749f95.png)<br>图片文字（OCR）：大 接 数 嚴 大 支 文 生 还 筲 数 bitmap 1024 （ x8 司 2048 0b4 ） 一 般 有 大 ， 垠 制 綺 次 湄 总 艹 [ t ， 都 要 1 巴 fd 些 台 方 、 F 忑 拷 贝 到 丙 核 态 每 ； 欠 啁 用 都 行 线 性 历 ， 时 间 就 芒 为 O(n) epoll 回 啁 65535 fd 首 冫 欠 《 咼 用 ep 引 l_ct 《 贝 。 epo ait 不 考 贝 65535 匈 尺 《 到 用 p 。 上 蒜 要 吧 fd 些 台 从 F 态 贝 到 丙 核 态 每 ； 欠 啁 用 都 洪 行 纟 戋 性 历 ， 时 间 就 杂 度 为 O(n) 每 次 iJ 咼 用 事 件 咩 笋 二 方 匕 每 当 fd 就 绪 ， 系 统 注 的 回 啁 亟 就 会 褫 啁 用 ， 将 就 绪 fd 放 到 readyList 里 面， 时 间 杂 度 O(I ）

- 5 种 I/O 模型总结
  > 多路复用快的原因在于，操作系统提供了这样的系统调用，使得原来的 while 循环里多次系统调用，
  >
  > 变成了一次系统调用 + 内核层遍历这些文件描述符。
  >
  > | 所谓 I/O 多路复用机制，就是说通过一种机制，可以监视多个描述符，一旦某个描述符就绪（一般是读就绪或写就绪），能够通知程序进行相应的读写操作。这种机制的使用需要 select 、 poll 、 epoll 来配合。多个连接共用一个阻塞对象，应用程序只需要在一个阻塞对象上等待，无需阻塞等待所有连接。当某条连接有新的数据可以处理时，操作系统通知应用程序，线程从阻塞状态返回，开始进行业务处理； |
  > | --- |
  >
  > ![示意图](../images/15fcd998743fc317.png)<br>图片文字（OCR）：阻 塞 式 I/O 发 起 殂 塞 非 阻 塞 式 I/O 检 查 检 查 检 查 阻 塞 I/O 复 用 检 查 狷 塞 发 起 信 号 驱 动 | / 0 阻 塞 异 步 《 / O 发 起 处 理 两 个 阶 段 将 数 从 内 核 尥 制 到 用 户 空 间 第 一 阶 段 处 理 不 同 ， 第 二 阶 段 处 理 相 同 （ 阻 塞 于 rec 。 m 调 用 〕 5 种 《 / 0 模 型 的 比 较

- 为什么3个都保有
  > ![示意图](../images/e529da98068f12f2.png)<br>图片文字（OCR）：P 的 迄 u 毋 巳

