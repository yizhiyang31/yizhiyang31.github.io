---
title: 01 HTML 基础
excerpt: 尚硅谷《HTML 基础》PPT 课件完整 Markdown 版，共 32 页、17 张配图，按原页面顺序编排。
author: yizhiyang
date: 2026-12-25
category:
  - 前端
tag:
  - HTML
  - 学习笔记
  - 课件
---

# 01 HTML 基础

本页按 PPT 原页顺序编排，完整保留课件文字、标题层级、列表、表格与 17 张配图。

<!-- more -->

<!-- PPT 第 1 页 -->

## HTML相关基础

<!-- PPT 第 2 页 -->

1. 什么是HTML5？
1. HTML5能做什么？
1. 项目开发流程？
1. 网页的组成部分？
1. 开发工具（编辑器）？
1. HTML理论基础？
1. HTML相关标签？

<!-- PPT 第 3 页 -->

1. **什么是HTML5？**
1. HTML5能做什么？
1. 项目开发流程？
1. 网页的组成部分？
1. 开发工具（编辑器）？
1. HTML理论基础？
1. HTML相关标签？

<!-- PPT 第 4 页 -->

## HTML5的概念

01、H5是HTML的第**5**个版本

02、H5是一门技术**总称**

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 5 页 -->

1. 什么是HTML5？
1. **HTML5能做什么？**
1. 项目开发流程？
1. 网页的组成部分？
1. 开发工具（编辑器）？
1. HTML理论基础？
1. HTML相关标签？

<!-- PPT 第 6 页 -->

## H5能做什么

**1.网页开发（用的最多的，只要是浏览器能看到的，都需要用到前端）**

2.小程序，公众号（微信，支付宝，头条等好多都用前端语言进行开发）

3.Hybrid App(混合应用开发，手机应用 例如，支付宝，淘宝等)

4.Native App(原生应用开发，例如React Native 等框架的开发）

5.桌面应用开发（电脑软件）

6.游戏开发（例如，微信小游戏，其实好多游戏都可以用前端语言进行编写）

7.后端开发（前端学到的nodejs可以实现后端的开发）

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 7 页 -->

## 网站建站流程

![第 7 页配图 1](./images/01-html-basic/p07_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 8 页 -->

1. 什么是HTML5？
1. HTML5能做什么？
1. **项目开发流程？**
1. 网页的组成部分？
1. 开发工具（编辑器）？
1. HTML理论基础？
1. HTML相关标签？

<!-- PPT 第 9 页 -->

## 项目开发流程

产品经理 ---确定需求，产出PRD（Product Requirement Document 产品需求文档）、原型图

UI设计 --- 根据产品设计效果，产出效果图、标注图（markman或sketch）

前端开发---根据效果图、需求转换成相关代码

后端开发---数据处理，产出接口文档

测试---性能测试、安全性测试等

<!-- 课上代码示例开始 -->

**代码示例：06案例前端开发**（来源：`2课上代码/date0719HTML基础/06案例前端开发.html`）

```html
<!-- 示例：06案例前端开发 -->
<h1>前端开发</h1>
<h2>发展历程</h2>
<p>前端技术的发展是互联网自身发展变化的一个缩影。前端技术指通过浏览器到用户端计算机的统称，存贮于服务器端的统称为后端技术。前端开发主要职能就是把网站的界面更好地呈现给用户。</p>
<p>以前会Photoshop和Dreamweaver就可以制作网页，随着网站开发难度加大、开发方式多样，网页制作更接近传统的网站后台开发，网页制作更多被称为Web前端开发。前端技术包括4个部分：前端美工、浏览器兼容、CSS、HTML“传统”技术与Adobe AIR、Google Gears,以及概念性较强的交互式设计，艺术性较强的视觉设计等。等</p>
<h2>核心技术</h2>
<h3>HTML</h3>
<p>掌握HTML是网页的核心，是一种制作万维网页面的标准语言，是万维网浏览器使用的一种语言，它消除了不同计算机之间信息交流的障碍。因此，它是网络上应用最为广泛的语言，也是构成网页文档的主要语言，学好HTML是成为Web开发人员的基本条件。</p>
<h3>CSS</h3>
<p>学好CSS是网页外观的重要一点，CSS可以帮助把网页外观做得更加美观。</p>
<h3>JavaScript</h3>
<p>学习JavaScript的基本语法，以及如何使用JavaScript编程将会提高开发人员的个人技能。</p>
<h2>性能优化</h2>
<p>尽量减少HTTP请求 (Make Fewer HTTP Requests)</p>
<p>尽量减少HTTP请求 (Make Fewer HTTP Requests)</p>
<p>尽量减少HTTP请求 (Make Fewer HTTP Requests)</p>
<p>尽量减少HTTP请求 (Make Fewer HTTP Requests)</p>
<p>尽量减少HTTP请求 (Make Fewer HTTP Requests)</p>
<p>尽量减少HTTP请求 (Make Fewer HTTP Requests)</p>
```

**代码示例：02页面开发的流程**（来源：`2课上代码/date0727页面书写/02页面开发的流程.html`）

```html
<!--
  页面书写的流程
  1:收集素材(工作中是UI给的/学习阶段 去官网扒图  自己切图(PS 切图))
  2:实战开发
    先创建相关的站点(也就是文件夹   css文件夹  图片文件夹) 文件 html文件 css文件 图片文件
      用户打开网页看到的第一个页面统一名字叫做index(首页)
    正式按照设计图进行开发
    先分析布局
    再书写相关代码
      先宽高背景颜色(是因为看的比较清晰)
      再添加浮动(前提是需要横着排列)
      再添加间距设置(margin 或者 padding)
      最终是调试网页内容的样式(文字大小  颜色  加粗 背景图相关的等)
      以上就是从大到小  从左往右
 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 10 页 -->

1. 什么是HTML5？
1. HTML5能做什么？
1. 项目开发流程？
1. **网页的组成部分？**
1. 开发工具（编辑器）？
1. HTML理论基础？
1. HTML相关标签？

<!-- PPT 第 11 页 -->

![第 11 页配图 1](./images/01-html-basic/p11_img1.jpeg)

![第 11 页配图 2](./images/01-html-basic/p11_img2.png)

<!-- PPT 第 12 页 -->

WEB（网页）的组成部分

HTML结构

CSS 表现

JS 行为

**W3C**制定了结构HTML的语法、标准

**W3C**制定了表现CSS

的语法、标准

**ECMA**制定了行为标准

(DOM，ECMAScript)

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 13 页 -->

### HTML、HTML5

**HTML、HTML5**

**1、HTML** 指的是超文本标记语言 (Hyper Text Markup Language) www万维网的描述性语言。

**2、HTML5**指的是HTML的第五次重大修改（第5个版本）(HTML5 是 W3C 与 WHATWG 合作的结果)，H5网络标准统一，可以跨平台，多设备使用，语义化比较强

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 14 页 -->

## HTML发展历史

![第 14 页配图 1](./images/01-html-basic/p14_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 15 页 -->

## 组织机构解析

（1）W3C( World Wide Web Consortium )**万维网联盟**，创建于1994年是Web技术领域最具权威和影响力的国际中立性技术标准机构。 **W3C (制定了结构(xhtml、xml)和表现(css)的标准，非赢利性的。)**

（2）ECMA(European Computer Manufactures Association) **欧洲电脑场商联合会**。 ECMA制定了行为(DOM(文档对象模型)，ECMAScript)标准

（3）**WHATWG网页超文本应用技术工作小组**是： 一个以推动网络HTML 5 标准为目的而成立的组织。在2004年，由Opera、Mozilla基金会和苹果这些浏览器厂商组成。

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 16 页 -->

1. 什么是HTML5？
1. HTML5能做什么？
1. 项目开发流程？
1. 网页的组成部分？
1. **开发工具（编辑器）？**
1. HTML理论基础？
1. HTML相关标签？

<!-- PPT 第 17 页 -->

## 网页开发工具

![第 17 页配图 1](./images/01-html-basic/p17_img1.png)

![第 17 页配图 2](./images/01-html-basic/p17_img2.png)

![第 17 页配图 3](./images/01-html-basic/p17_img3.png)

![第 17 页配图 4](./images/01-html-basic/p17_img4.png)

![第 17 页配图 5](./images/01-html-basic/p17_img5.png)

![第 17 页配图 6](./images/01-html-basic/p17_img6.png)

![第 17 页配图 7](./images/01-html-basic/p17_img7.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 18 页 -->

## 文件的命名规范

1. 文件命名规则：用**英文**，不建议使用中文
1. 名称全部用**小写**英文字母、数字、下划线_或者-的组合，其中不得包含汉字、空格和特殊字 符；**必须以英文字母开头**。

3、命名的时候最好使用语义化比较强的英文

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 19 页 -->

1. 什么是HTML5？
1. HTML5能做什么？
1. 项目开发流程？
1. 网页的组成部分？
1. 开发工具（编辑器）？
1. **HTML理论基础？**
1. HTML相关标签？

<!-- PPT 第 20 页 -->

### HTML、HTML5

**HTML、HTML5**

**1、HTML** 指的是超文本标记语言 (Hyper Text Markup Language) www万维网的描述性语言。

**2、HTML5**指的是HTML的第五次重大修改（第5个版本）(HTML5 是 W3C 与 WHATWG 合作的结果)，H5网络标准统一，可以跨平台，多设备使用，语义化比较强

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 21 页 -->

## HTML的语法

1、常规标记、双标记

```html
<标记 属性=“属性值” 属性=“属性值”>文字内容</标记>
```

2、空标记、单标记

```html
<标记 属性=“属性值” 属性=“属性值” />
```

<!-- 课上代码示例开始 -->

**代码示例：01认识基本结构**（来源：`2课上代码/date0719HTML基础/01认识基本结构.html`）

```html
<!-- document  文档  type  类型 是html 超文本标记语言 -->
<!-- 类似人的自我介绍,先告诉浏览器这个是什么?浏览器知道之后就可以按照对应的标准去解析了 -->
 <!-- 声明当前的html的语言类型是英语  -->
  <!-- 头部 -->
  <!-- 初始   字符集  utf-8   假如没有这几句话,那么就在浏览器解析的时候容易出现乱码 -->
  <!-- 初始设置 在浏览器访问页面的时候解析浏览器如果是IE,那么按照edge的浏览器的规则解析 -->
  <!-- 初始设置视口,只要是针对移动端的研发,对于PC端的浏览器无效 -->
  <title>百度一下,你就知道</title>
  <!-- 标题,网页的标题 -->
  网页的主体,网页中所有显示的内容都要写在这里
  注释,在html文件里面符号是<!-- -->
  快捷键 ctrl+/  注释掉的文本内容,
  浏览器不解析,这个是给开发人员看的
```

**代码示例：02利用插件修改注释的颜色**（来源：`2课上代码/date0719HTML基础/02利用插件修改注释的颜色.html`）

```html
<!-- 默认的注释颜色 ctrl+/ -->
<!-- 需要先安装一个Better Comments 的插件 -->
<!-- !在基础上,添加一个!此时注释的颜色,是红色 -->
<!-- ?在基础上,添加一个?此时注释的颜色,是蓝色 -->
<!-- *在基础上,添加一个*此时注释的颜色,是浅绿色 -->
<!-- todo在基础上,添加一个todo此时注释的颜色,是橘色 -->
<!-- //在基础上,添加一个//此时注释的颜色,是黑色的删除注释 -->
```

**代码示例：03语法**（来源：`2课上代码/date0719HTML基础/03语法.html`）

```html
<!--
  html语法
  双标记(常规标记)
    <标记></标记>
    <标记  属性="属性值"  属性="属性值"></标记>
  说明: /不能丢失  ""可以写可以不写,也可以是''  标记和属性中间敲空格  属性和属性是不分先后顺序的
  单标记(空标记)
    <标记>
    <标记 属性="属性值"/>
    说明: /可以写可以不写
 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 22 页 -->

1. 什么是HTML5？
1. HTML5能做什么？
1. 项目开发流程？
1. 网页的组成部分？
1. 开发工具（编辑器）？
1. HTML理论基础？
1. **HTML相关标签？**

<!-- PPT 第 23 页 -->

## HTML常用标签

| 个数 | 含义 | 语法书写和语法 |  |  |
| --- | --- | --- | --- | --- |
| 1 | 文本标题 | `<h1>`文章或者重点标题`</h1>` `<h2>`大模块的标题`</h2>` `<h3>`小模块的标题`</h3>` | `<h4>`标题H4`</h4>` `<h5>`标题H5`</h5>` `<h6>`标题H6`</h6>` |  |
| 2 | 段落 | `<p>`段落文本内容`</p>` |  |  |
| 3 | 加粗 | `<b>`加粗的内容`</b>` | `<strong>`加粗的内容`</strong>` |  |
| 4 | 倾斜 | `<i>`倾斜的内容`</i>` | `<em>`倾斜的内容`</em>` |  |
| 5 | 删除线 | `<del>``</del>` `<s>``</s>` | 下划线 | `<u>``</u>` |
| 6 | 上标 | `<sup>``</sup>` | 下标 | `<sub>``</sub>` |
| 7 | 强制换行 | `<br>` | 水平线 | `<hr>` |

<!-- 课上代码示例开始 -->

**代码示例：04段落和标题**（来源：`2课上代码/date0719HTML基础/04段落和标题.html`）

```html
默认的文本
<!-- 文本标题 特点:标题默认是竖着排列的,其次文字的字号是从大到小的且加粗的-->
<h1>一篇文章的标题</h1>
<h1>一见·走进这个社区，读懂总书记的深深牵挂</h1>
<h2>大模块的标题</h2>
<h2>贵阳新闻</h2>
<h3>小模块的标题</h3>
<h3>新闻图片</h3>
<h4>标题4</h4>
<h5>标题5</h5>
<h6>标题6</h6>

<!-- 段落  默认是竖着排列的,且垂直上有缝隙,同时文本是没有加粗的-->
<p>“都有。汉族、维吾尔族、哈萨克吾尔族、哈萨克吾尔族、哈萨克吾尔族、哈萨克吾尔族、哈萨克族、回族、塔塔尔族……都是熟人，一起唠唠嗑、走走路、唱唱歌，还跳广场舞，都好得很。”
</p>
<p>“都有。汉族、维吾尔族、哈萨克族、回族、塔塔尔族……都是熟人，一起唠唠嗑、走走路、唱唱歌，还跳广场舞，都好得很。”
</p>
<p>“都有。汉族、维吾尔族、哈萨克族、回族、塔塔尔族……都是熟人，一起唠唠嗑、走走路、唱唱歌，还跳广场舞，都好得很。”
</p>
```

**代码示例：05加粗倾斜删除上下标水平线和强制换行**（来源：`2课上代码/date0719HTML基础/05加粗倾斜删除上下标水平线和强制换行.html`）

```html
<!-- 加粗 -->
我是默认的
<b>我是加粗的</b>
<strong>好巧,<br>我也变胖了</strong>
<!-- 相同点:从视觉上看都是实现了加粗,不同点 b是bold 单纯的加粗意思 strong是有加粗的效果,其次有强壮,强调的意思,所以如果运营上需要突出这句话就用strong,如果仅仅是单纯的视觉加粗就用b -->
<!-- 倾斜 -->
<i>单纯的倾斜</i>
<em>视觉有倾斜,其次对于搜索引擎也有重点强调的意思</em>
<!-- 删除线 -->
<del>删除线,对于对于搜索引擎也有重点删除的意思</del>
<s>删除线</s>
<!-- 上标 -->
消息<sup>99+</sup>
2<sup>3</sup>
<!-- 下标 -->
H<sub>2</sub>
<!-- !以上所有的标签写出来之后的效果默认都是横着排列的 -->
<!-- 强制换行 -->
<br>
强<br>制<br>换<br>行<br>
<!-- 水平线 默认是双线,不同颜色的-->
<hr>
```

**代码示例：07文本修饰案例**（来源：`2课上代码/date0719HTML基础/07文本修饰案例.html`）

```html
<!-- 示例：07文本修饰案例 -->
<p>7月12日，<b>千锋教育</b>与<strong>中国教育在线</strong>签署了就业桥平台战略合作协议。</p>
<p>中国教育在线副总编、中教智网（北京）信息技术有限公司董事长、总经理董巍及其项目组相关人员与千锋教育CMO、院校合作部负责人顾巍及团队成员<i><b>出席签约仪式</b></i>，围绕<b><i>“融合共创赋能产业人才”</i></b>这一主题，双方代表就<u>合作模式、未来发展</u>等内容进行了友好交流并签署了战略合作协议、授牌，签约仪式在千锋教育总部举行。</p>
<p>不知道大家是否经常看到，超市商品售价要写<u>24.98</u>元而不是<s>25元</s>?这种心理定价策略就是<b>尾数定价策略</b>，研究数据表明，尾数定价策略更容易起到“欺骗”顾客的效果，相差无几的价格，却会让消费者认为24.99元真便宜，25元真贵。<i>罗格斯商学院营销学教授罗伯特·辛德勒（Robert Schindler）</i>曾对尾数定价心理营销做了一个研究。<u>他发现小数点后以.99结尾和以00结尾的两种价格，商品销售量影响差异巨大，很显然，1美分也可以制造很大的差距</u>。所以，<strong>尾数定价法其实是一种心理营销策略。</strong></p>
```

**代码示例：08综合案例**（来源：`2课上代码/date0720HTML标签和CSS基础/08综合案例.html`）

```html
<hr>
<h2>图片新闻<span>PHOTOS</span><img src="海报.png" width="20" height="20"></h2>
<hr>
<!-- 写法1 -->
<dl>
  <a href="http://www.news.cn/photo/2022-07/09/c_1128818948.htm" target="_blank">
    <dt>
      <img src="孟鹤堂.png" width="200" height="100">
    </dt>
    <dd>云南罗平：油菜花开</dd>
  </a>
</dl>
<!-- 写法2 -->
<div>
  <a href="https://photo.cctv.com/2022/07/09/PHOASXdnrVYwTHyMdGVsPK8j220709.shtml?spm=C35449.P80754075394.S41437.105#N6MAb4KZZCdQ220709_1" target="_blank">
    <img src="孟鹤堂.png" width="200" height="100">
    <p>云南罗平：油菜花开</p>
  </a>
</div>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 24 页 -->

## HTML常用标签

| 无序列表 | 有序列表 | 自定义列表 |
| --- | --- | --- |
| `<ul type=“circle空心圆/disc实心圆/square方形”>` `<li>`无序列表`</li>` `<li>`无序列表`</li>` `</ul>` | `<ol type=”A” start=”4”>` `<li>`有序列表`</li>` `<li>`有序列表`</li>` `</ol>` type类型 start 开始 | `<dl>` `<dt>`可以是文字也可以图`</dt>` `<dd>`相关文字`</dd>` `</dl>` |

![第 24 页配图 1](./images/01-html-basic/p24_img1.png)

![第 24 页配图 2](./images/01-html-basic/p24_img2.png)

![第 24 页配图 3](./images/01-html-basic/p24_img3.png)

<!-- 课上代码示例开始 -->

**代码示例：010自定义列表**（来源：`2课上代码/date0719HTML基础/010自定义列表.html`）

```html
<!-- 自定义列表的特点:上下是有关联的 -->
<!-- 自定义列表 形态1:上图下字 -->
<dl>
  <dt>这里是一个图片</dt>
  <dd>这个图片展示的是某个国际组织</dd>
</dl>
<!-- 自定义列表 形态2:都是文字 -->
<dl>
  <dt>什么是html?</dt>
  <dd>HTML是超文本标记语言</dd>
  <dd>HTMl是用来搭建网页结构的</dd>
</dl>
<!-- 规范上:自定义列表里面dt只有1个,dd可以有多个 -->
```

**代码示例：08无序列表**（来源：`2课上代码/date0719HTML基础/08无序列表.html`）

```html
<!-- 无序列表 默认符号是实心圆-->
<ul>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
</ul>
<!-- type  类型 square 方形 -->
<ul type="square">
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
</ul>
<!-- type  类型 circle 空心圆 -->
<ul type="circle">
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
</ul>
<!-- type  类型 disc 实心圆 -->
<ul type="disc">
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
</ul>
<!-- type  类型 none 没有 -->
<!-- none这个属性值是有兼容问题,IE低版本或者其他浏览器低版本是不认识的 -->
<ul type="none">
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
</ul>
<!-- 无序列表的双层嵌套 -->
<ul>
  <li>
    小吃类
    <ul>
      <li>煮粉干</li>
      <li>煮粉干</li>
      <li>煮粉干</li>
    </ul>
  </li>
  <li>卤味类</li>
  <li>套餐类</li>
  <li>炖罐类</li>
</ul>

<ul>
  <li>小吃类</li>
  <ul>
    <li>煮粉干</li>
    <li>煮粉干</li>
    <li>煮粉干</li>
  </ul>
  <li>卤味类</li>
  <li>套餐类</li>
  <li>炖罐类</li>
</ul>
```

**代码示例：09有序列表**（来源：`2课上代码/date0719HTML基础/09有序列表.html`）

```html
<!-- 有序列表,默认的符号是数字1,2,3,4.... -->
<ol>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
<ol start="6">
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
<!-- type 类型  A  a  I  i start 定义开始的位置属性值是数字 -->
<ol type="A" start="5">
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
<ol type="a">
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
<ol type="I">
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
<ol type="i">
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
```

**代码示例：01作业**（来源：`2课上代码/date0720HTML标签和CSS基础/01作业.html`）

```html
<!-- type="none"只能无序列表用,有序不能用 -->
<ol type="none">
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 25 页 -->

## HTML常用标签

### 9、插入图片

```html
<img src=“图片路径” title=“鼠标悬停上去之后的提示信息” alt=“图片不显示之后的提示信息"/>
```

<!-- 课上代码示例开始 -->

**代码示例：02图片**（来源：`2课上代码/date0720HTML标签和CSS基础/02图片.html`）

```html
<!-- <img src="书写想要显示的目标图片的地址"> -->
<!-- 路径写法1:绝对路径,仅做了解 -->
<img src="D:\1预习资料\第1周\day02HTML基础\demo\pic2.jpg">
```

**代码示例：04图片的补充**（来源：`2课上代码/date0720HTML标签和CSS基础/04图片的补充.html`）

```html
<!--
  <img src="书写目标图片" alt="图片丢失之后的提示信息" width="宽度"  height="高度" title="鼠标悬停给的提示信息">
-->
<!-- 宽度和高度的单位px可以不写 -->
<img src="海报.png" alt="包头站相声专常演出海报" height="200px">
<img src="孟鹤堂.png" title="这个人是孟鹤堂" alt="这里的图片所要展示的人是孟鹤堂" height="200px">
<!-- alt作用1:图片不展示之后的提示信息作用2:用来提高搜索引擎对于图片的识别 -->
<img src="../郭德纲.png" height="200px" width="100px">
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 26 页 -->

## 绝对路径

路径分类：绝对路径、相对路径

1、绝对路径

绝对路径是指文件在硬盘上真正存在的路径。例如“bg.jpg”这个图片是存放在硬盘的“E:\book\网页布局代码\第2章”目录下，那么 “bg.jpg”这个图片的绝对路径就是“E:\book\网页布\代码\第2章\bg.jpg"。

注意：绝对路径在实际的开发过程中很少去使用，如果使用“E:\book\网页布\代码\第2章\bg.jpg”来指定背景图片的位置，在自己的计算机上 浏览可能会一切正常，但是上传到Web服务器上浏览就很有可能不会显示图片了，绝对路径可以使用“\”或“/”字符作为目录的分隔字符

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 27 页 -->

## 相对路径

2、相对路径

相对路径，就是相对于自己的目标文件位置。

  1)当当前文件与目标文件在同一目录下，直接书写目标文件的文件名+扩展名；

```html
<img src="pic4.gif" />
```

  2)当当前文件与目标文件所处的文件夹在同一目录下，写法如下：

  - 文件夹名/目标文件全称+扩展名； `<img src="img/pic.png“/>`

  3)当当前文件所处的文件夹和目标文件在同一目录下，写法如下：

  - ../目标文件文件名+扩展名；`<img src="../小可爱.png" />`

<!-- 课上代码示例开始 -->

**代码示例：03图片引入之相对路径**（来源：`2课上代码/date0720HTML标签和CSS基础/03图片引入之相对路径.html`）

```html
<!-- 此时的html就是我们老师码小花 -->
<!-- 需求:码小花要找到敖建 -->
<!-- 从当前的目录来看,码小花这个当前文件和目标文件敖建都在一个大的文件夹里面,所以码小花想要找到敖建,只需要喊名字就可以了 -->
<!-- 当当前文件和目标文件在同一目录的情况下,直接如下面的写法 -->
<img src="敖建.jpeg">
<!-- 当图片量比较大的时候,需要新建一个文件夹存放该图片,也就是此时图片被放在了一个文件夹里面 -->
<!-- 需求:码小花想要找到李勇老师 -->
<!-- 从当前的目录结构看,想要找到目标李勇老师,需要先找到A班,才可以找到李勇老师 -->
<!-- 注意点:/不能丢失,可以简单理解成一个分割符号 -->
<img src="H52201-A班/李勇老师.jpeg">
```

**代码示例：陈老师**（来源：`2课上代码/date0720HTML标签和CSS基础/H52201-A班/陈老师.html`）

```html
<!-- 需求:陈老师来找敖建 -->
<!-- 从现在的目录结构看,陈老师在A班,敖建在外面,陈老师想要找到敖建,需要先从A班出来,然后才可以找到敖建 -->
<!-- 在代码里面出门用../ -->
<img src="../敖建.jpeg">
```

**代码示例：冉雨飞老师**（来源：`2课上代码/date0720HTML标签和CSS基础/咨询室/冉雨飞老师.html`）

```html
<!-- 需求1:冉雨飞老师要找郭麒麟 -->
<img src="郭麒麟.png">
<!-- 需求2:冉雨飞老师要找于谦 -->
<img src="../H52201-A班/于谦.png">
<!-- 需求3:冉雨飞老师要找敖建 -->
<img src="../敖建.jpeg">
<!-- 需求4:冉雨飞老师要找孟鹤堂 -->
<img src="../孟鹤堂.png">
<!-- 需求5:冉雨飞老师要找郭德纲 -->
<img src="../../郭德纲.png">
<!-- 需求6:冉雨飞老师要找张云雷 -->
<img src="../../date0719HTML基础/张云雷.png">

<!-- 冉雨飞老师,想要找桌面上阎鹤祥用相对路径可以写出来吗?为什么可以或者不可以? -->
<!-- 结果:肯定不行,因为跨盘是不可以的 -->
<!--  想要找D盘里面阎鹤祥用相对路径可以写出来吗-->
<img src="../../../阎鹤祥.png">
<!-- 没有跨盘,在服务器端访问的时候依然不行是因为服务端访问的时候,直接进入的是站点 -->
<!-- !相对路径注意点:图片不能跨盘存储,其次图片必须在站点里面 -->
```

**代码示例：程莎老师**（来源：`2课上代码/date0720HTML标签和CSS基础/咨询室/程莎老师.html`）

```html
<!-- 需求1:莎莎老师想要找到郭德纲 -->
<!-- 过程:莎莎老师需要先从咨询室出来,然后再从0720出来,最后才可以找到郭德纲 -->
<img src="../../郭德纲.png">
<!-- 需求2:莎莎老师,要找到李勇老师 -->
<!-- 过程：莎莎老师需要先从咨询室出来，然后找到A班，最终就可以找到李勇老师 -->
<img src="../H52201-A班/李勇老师.jpeg">
<!-- 需求3: 莎莎老师找张云雷 -->
<!-- 过程:莎莎老师先从咨询室出来,再从0720出来,再找到0719,最后就可以找到张云雷 -->
<img src="../../date0719HTML基础/张云雷.png">
```

**代码示例：01路径的细节**（来源：`2课上代码/date0727页面书写/01路径的细节.html`）

```html
  <style>
    *{
      margin: 0;
      padding: 0;
    }
    .box{
      width: 300px;
      height: 300px;
      border: 2px solid blue;
      margin: 20px;
    }
    .box p{
      float: left;
      width: 100px;
      height: 100px;
      background-color: yellow;
    }
    .box div{
      float: left;
      background-color: orange;
      width: 200px;
    }
  </style>
  <div class="box">
    <p></p>
    <div>12问内容12问内容12问内容12问内容</div>
  </div>
<!--
  路径书写的时候
  / 返回根目录(站点)
  ./ 返回当前目录
  ../ 返回上一级
 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 28 页 -->

## HTML常用标签

超链接

```html
<a href=“路径” title=“鼠标悬停上去之后的提示信息” target=“规定在何处打开文档">内容</a>
```

Target属性：规定在何处打开文档。

1. target=“_self“ 默认值
1. target=“_blank“ 新窗口打开

<!-- 课上代码示例开始 -->

**代码示例：05超链接跳转**（来源：`2课上代码/date0720HTML标签和CSS基础/05超链接跳转.html`）

```html
<!-- 页面跳转 -->
<!-- <a href="书写跳转的目的地">中间书写触发的对象,可以是文字或者是图片</a> -->
<!-- <a href="http://www.baidu.com">点我跳转到百度</a> -->
<!-- <a href="https://www.baidu.com">点我跳转到百度</a> -->
<a href="02图片.html">点我跳转到02图片页面</a>
<a href="04图片的补充.html">点我跳转到04</a>
<a href="../date0719HTML基础/010自定义列表.html" target="_blank">点我跳转到0719里面的自定义列表</a>
<a href="03图片引入之相对路径.html" title="这个链接指向的是03网页" target="_self">点我跳转到03页面</a>

<!-- 需求1:点击孟鹤堂这个图片跳转到09有序列表 -->
<a href="../date0719HTML基础/09有序列表.html" title="这个是a的title">
  <img src="孟鹤堂.png" title="这个是img的title">
</a>
<!-- 需求2:点击郭德纲这个图片跳转到海报这个图片 -->
<a href="海报.png">
  <img src="../郭德纲.png">
</a>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 29 页 -->

## HTML常用标签

div标签，没有具体含义，用来划分页面的区域，类似生活中看到的警戒线。

![第 29 页配图 1](./images/01-html-basic/p29_img1.png)

<!-- 课上代码示例开始 -->

**代码示例：06div和span**（来源：`2课上代码/date0720HTML标签和CSS基础/06div和span.html`）

```html
<!-- 默认是竖着排列的,其他的样式需要结合css -->
<div>我是左边的</div>
<div>我是中间的</div>
<div>我是右边的</div>
<!-- 默认是横着排列的,其他的样式需要结合css -->
<span>文本内容</span>
<span>文本内容</span>
```

**配套样式：index**（来源：`2课上代码/date0727页面书写/扣丁课堂/index.css`）

```css
*{
  margin: 0;
  padding: 0;
}
/* 去除所有a的下划线 */
a{
  text-decoration: none;
}
/* 去除所有列表的符号 */
li{
  list-style: none;
}
/* 解决所有图片距离下面的3像素缝隙问题 */
img{
  display: block;
}
/* 给所有的标题去除加粗 */
h1,h2,h3,h4,h5,h6{
  font-weight: normal;
}
/* 因为设计图中所有的文字中字号大小为12px的特别多,又因为字号大小属性可以继承,所以选择给最大的body添加字号大小这样下面所有的遇见12不用再写了 */
body{
  font-size: 12px;
}
/* 版心居中的代码 ,版心类名放在这里,谁需要就调用该class名字*/
.w1101{
  width: 1101px;
  margin: 0 auto;
}
/* 头部的css */
.header{
  height: 100px;
}
.header img{
  float: left;
  margin-top: 26px;
}
.header form{
  float: right;
  margin-top: 26px;
}
.header form input{
  width: 223px;
  height: 48px;
  border: 1px solid #e0e0e0;
  float: left;
  padding-left: 10px;
  padding-right: 10px;
  /* 去除点击input之后的黑色边框 */
  outline:none;
}
.header form button{
  width: 50px;
  height: 50px;
  float: right;
  border: 1px solid #e0e0e0;
  border-left: 0px;
  background: url(images/search.jpg) no-repeat center center;
}
/* 浏览器解析按钮和输入框的时候会识别回车为水平之间的缝隙,解决方法添加浮动,都添加 */
/* 按钮默认是一个怪异盒子的解析模式,所以添加了边框之后没有吧盒子撑大 */

/* 导航的样式 */
.nav{
  height: 59px;
  background-color: #313131;
}
.nav ul{
  height: 59px;
}
.nav ul li{
  float: left;
  width: 119px;
  height: 59px;
  border-left: 1px solid #4b4b4b;
  text-align: center;
  line-height: 59px;
}
.nav .one{
  border-left: 0px;
  padding-left: 10px;
}
.nav a{
  color: #f6f9f8;
}

/* 大图的样式*/
.banner img{
  width: 100%;
}

/* 动态新闻模型 */
.newsbox{
  height: 250px;
  margin-bottom: 30px;
}
.news{
  width: 487px;
  height: 250px;
  float: left;
  margin-right: 25px;
}
.news h3{
  font-size: 17px;
  color: #272727;
  margin-top: 37px;
  line-height: 1;
  margin-bottom: 23px;
}
.news ul{
  line-height: 24px;
}
.news li{
  background: url(images/icon.jpg) no-repeat left center;
  padding-left: 18px;
}
.news a{
  color: #32313a;
}
.news span{
  float: right;
  color: #292842;
}

.about{
  width: 349px;
  height: 250px;
  background-color: #f5f5f5;
  float: left;
  padding: 37px 42px 0 26px;
  box-sizing: border-box;
}
.about h3{
  font-size: 16px;
  color: #212121;
  line-height: 1;
  margin-bottom: 24px;
}
.about p{
  line-height: 24px;
  color: #9d9d9d;
}
.about h3+p{
  margin-bottom: 17px;
  color: #5d5d5d;
}

.person{
  width: 240px;
  height: 250px;
  background: #fbfbfb url(images/flower.jpg) no-repeat right 129px;
  float: left;
  padding: 38px 34px 0 26px;
  box-sizing: border-box;
}
.person h3{
  font-size: 18px;
  color: #545454;
  line-height: 1;
}
.person p{
  line-height: 24px;
  margin-top: 19px;
  color: #7e7e7e;
  margin-bottom: 52px;
}

/* 就业信息模块 */
.job{
  height: 288px;
  background: #f5f5f5;
  overflow: hidden;
}
.job>div{
  width: 1054px;
  height: 197px;
  background-color: white;
  margin: 47px auto 0;
  padding: 20px 35px 0 20px;
  box-sizing: border-box;
}
.job img{
  float: left;
}
.job>div>div{
  width: 693px;
  float: right;
}
.job h3{
  font-size: 18px;
  color: #3f4442;
  line-height: 1;
  margin-top: 5px;
  letter-spacing: 4px;
  margin-bottom: 23px;
}
.job h3+p{
  color: #524e48;
  line-height: 1;
}
.job h3+p span{
  color: #29ad43;
  margin-left: 20px;
  margin-right: 44px;
}
.job h3+p a{
  color: #524e48;
}
.job p+p{
  line-height: 24px;
  margin-top: 19px;
  color: #9f9a94;
  text-align: justify;
}

/* 面授名师标题 */
.title{
  height: 77px;
  border-bottom: 1px solid #dcdcdc;
  margin-bottom: 14px;
}
.title h2{
  float: left;
  font-size: 22px;
  line-height: 1;
  margin-top: 36px;
  margin-left: 4px;
  color: #3b332b;
}
.title a{
  float: right;
  font-size: 16px;
  color: #ed4819;
  line-height: 1;
  margin-top: 39px;
}

/* 名师列表 */
.list{
  width: 1118px;
  height: 290px;
  margin: 0 auto 30px;
}
.list div{
  width: 262px;
  height: 290px;
  background-color: #eff4f5;
  float: left;
  margin: 0 8.5px;
}
.list img{
  margin: 18px auto 16px;
}
.list h3{
  text-align: center;
  line-height: 1;
  color: #2a272b;
  font-size: 15px;
}
.list h4{
  line-height: 1;
  text-align: center;
  width: 142px;
  height: 26px;
  background-color: #5da5ed;
  margin: 10px auto 15px;
  line-height: 26px;
  color: #ebeaff;
}
.list p{
  margin: 0 14px;
  padding: 10px 3px 0px;
  border-top: 1px solid #d5dadb;
  line-height: 24px;
  color: #5c6064;
}

/* 网页的尾部 */
.footer{
  height: 129px;
  background: #101c23;
  line-height: 24px;
  color: #9a9c91;
  text-align: center;
  padding-top: 39px;
  box-sizing: border-box;
}
```

**代码示例：index**（来源：`2课上代码/date0727页面书写/扣丁课堂/index.html`）

```html
<link rel="stylesheet" href="index.css">
<!-- 网页的头部 -->
<div class="header w1101">
  <img src="images/logo.jpg">
  <form>
    <input type="text" placeholder="请输入关键词">
    <button></button>
  </form>
</div>
<!-- 导航 -->
<div class="nav">
  <ul class="w1101">
    <li class="one"><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
    <li><a href="">考试认证</a></li>
  </ul>
</div>
<!-- 大图 -->
<div class="banner">
  <img src="images/banner.jpg">
</div>
<!-- 动态新闻模型 -->
<div class="newsbox w1101">
  <div class="news">
    <h3>动态新闻</h3>
    <ul>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
      <li><a href="">动态新闻内容相似</a><span>2020-07-27</span></li>
    </ul>
  </div>
  <div class="about">
    <h3>关于我们</h3>
    <p>关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们关于我们</p>
    <p>关于我们关于我我们关于我们关于我们关于我们关于我们关于我们</p>
  </div>
  <div class="person">
    <h3>人才招聘</h3>
    <p>人才招聘人才招聘人人才招聘人才招聘人才招聘人才招聘</p>
    <img src="images/more.jpg">
  </div>
</div>
<!-- 就业信息模块 -->
<div class="job">
  <div>
    <img src="images/jobpic.jpg">
    <div>
      <h3>HTML5大前端开发</h3>
      <p>月薪:<span>10-15K</span><a href="">查看就业情况</a></p>
      <p>HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发HTML5大前端开发</p>
    </div>
  </div>
</div>
<!-- 面授名师标题 -->
<div class="title w1101">
  <h2>面授名师</h2>
  <a href="">数十位专家数十位专家数十位专家数十位专家&gt;&gt;</a>
</div>
<!-- 面授名师的列表 -->
<div class="list">
  <div>
    <img src="images/teacher.jpg">
    <h3>王老师</h3>
    <h4>原中科院计算所专家</h4>
    <p>原中科院计算所专家原中科,院计算所专家原中科院计算所专家原中科院计算所专家原中科院计算所专家原计算所专家</p>
  </div>
  <div>
    <img src="images/teacher.jpg">
    <h3>王老师</h3>
    <h4>原中科院计算所专家</h4>
    <p>原中科院计算所专家原中科,院计算所专家原中科院计算所专家原中科院计算所专家原中科院计算所专家原计算所专家</p>
  </div>
  <div>
    <img src="images/teacher.jpg">
    <h3>王老师</h3>
    <h4>原中科院计算所专家</h4>
    <p>原中科院计算所专家原中科,院计算所专家原中科院计算所专家原中科院计算所专家原中科院计算所专家原计算所专家</p>
  </div>
  <div>
    <img src="images/teacher.jpg">
    <h3>王老师</h3>
    <h4>原中科院计算所专家</h4>
    <p>原中科院计算所专家原中科,院计算所专家原中科院计算所专家原中科院计算所专家原中科院计算所专家原计算所专家</p>
  </div>
</div>
<!-- 尾部版权 -->
<div class="footer">
  <p>北京千锋互联科技有限公司&ensp;&ensp;北京市海淀区北京极乐空间</p>
  <p>京ICP备案的讲课放假的&ensp;&ensp; Copyright&copy;2013-2019</p>
</div>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 30 页 -->

## HTML常用标签

![第 30 页配图 1](./images/01-html-basic/p30_img1.png)

span标签，

`<span>``</span>`没有具体含义,当与 CSS 一同使用时，元素可用于为部分文本设置样式属性

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 31 页 -->

## HTML特殊字符

![第 31 页配图 1](./images/01-html-basic/p31_img1.png)

<!-- 课上代码示例开始 -->

**代码示例：07特殊字符**（来源：`2课上代码/date0720HTML标签和CSS基础/07特殊字符.html`）

```html
<!-- 示例：07特殊字符 -->
&lt;
&gt;
&trade;
&copy;
文&nbsp;字叫做半角空格
文&ensp;字叫做全角空格
&quot;
&amp;
&reg;
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 32 页 -->

## 谢谢您的观看
