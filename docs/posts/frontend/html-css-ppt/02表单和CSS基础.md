---
title: 02 表单和 CSS 基础
excerpt: 尚硅谷《表单和 CSS 基础》PPT 课件完整 Markdown 版，共 21 页、4 张配图，按原页面顺序编排。
author: yizhiyang
date: 2026-12-25
category:
  - 前端
tag:
  - CSS
  - 表单
  - 学习笔记
  - 课件
---

# 02 表单和 CSS 基础

本页按 PPT 原页顺序编排，完整保留课件文字、标题层级、列表、表格与 4 张配图。

<!-- more -->

<!-- PPT 第 1 页 -->

## 表单和CSS基础

<!-- PPT 第 2 页 -->

1. HTML表单？
1. 什么是CSS？
1. CSS的引入方式？
1. CSS的语法？
1. CSS的选择器？
1. 选择器的权重？

<!-- PPT 第 3 页 -->

## HTML表单

什么是表单？

表单在网页中主要负责数据采集功能

![第 3 页配图 1](./images/02-forms-and-css-basic/p03_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 4 页 -->

## 表单的创建

```html
<form method=“get或者post” action=“向何处发送表单数据”>
</form>
```

<!-- 创建表单 -->

```html
<input type=“” placeholder=“” name=“” value=“”/>
```

  1. 属性 type 定义输入框的类型
    1. 文本框 type="**text**“ 密码框 type=“**password**“

```html
提交框 type=“ submit“ 和 <button>提交按钮</button> 一样
```

    1. 按钮框 type=“**button**“ 单纯的按钮
    1. 重置框 type=“**reset**”清空的效果
  1. 属性 placeholder 描述输入字段预期值的简短的提示信息。兼容到IE8以上
  1. 属性 name 必须设置，否则在提交表单时，用户在其中输入的数据不会被发送给服务器
  1. 属性 **value 值**

<!– 输入框 -->

<!-- 课上代码示例开始 -->

**代码示例：09表单收集数据**（来源：`2课上代码/date0720HTML标签和CSS基础/09表单收集数据.html`）

```html
<form action="https://www.baidu.com/" method="post">
  <!-- 表单的name添加不是为了给用户看的,是为了在最终提交的时候告诉浏览器是谁提交了数据 -->
  <!-- 对于文本框内的value中的数据,在默认的时候很少里面写内容,都是在记住密码之后才有 -->
  文本框:<input type="text" placeholder="QQ号/邮箱/手机号" name="nr" value="">
  密码框<input type="password" placeholder="请输入密码" name="mm" value="">
  提交按钮:<input type="submit" name="denglu" value="登录">
  <button>提交</button>
  单纯按钮 <input type="button" value="下一步" name="nt">
  重置按钮<input type="reset" value="清空购物车" name="re">
</form>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 5 页 -->

## Get和Post的区别

**Form当中method的post和get的区别？**

\1. get是从服务器上获取数据，post是向服务器传送数据。

\2. get是把参数数据队列加到提交表单的ACTION属性所指的URL中，值和表单内各个字段一一对应，在URL中可以看到。post是通过HTTP post机制，将表单内各个字段与其内容放置在HTML HEADER内一起传送到ACTION属性所指的URL地址。用户看不到这个过程。

\3. 对于get方式，服务器端用Request.QueryString获取变量的值，对于post方式，服务器端用Request.Form获取提交的数据。

\4. get传送的数据量较小，不能大于2KB。post传送的数据量较大，一般被默认为不受限制。但理论上，IIS4（Internet Information Service 互联网信息服务）中最大量为80KB，IIS5中为100KB

\5. get安全性非常低，post安全性较高。但是执行效率却比Post方法好。

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 6 页 -->

## 什么是CSS

英文全名：cascading style sheet **层叠样式表**

WEB标准中的表现标准语言,表现标准语言在网页中主要对网页信息的显示进行控制，

简单说就是**如何修饰网页信息的显示样式**。

目前推荐遵循的是W3C发布的CSS3.0.

用来表现XHTML或者XML等样式文件的计算机语言。

1998年5月21日由w3C正式推出的css2.0

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 7 页 -->

## 样式表的创建

**行内样式**

**内部样式**

**外部样式**

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 8 页 -->

## 行内样式的创建

缺点:1.结构样式没有分离 不利于后期维护 2.样式不能重复使用(推荐不使用)

![第 8 页配图 1](./images/02-forms-and-css-basic/p08_img1.png)

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：010css的引入之行内样式**（来源：`2课上代码/date0720HTML标签和CSS基础/010css的引入之行内样式.html`）

```html
<!-- 行内/内嵌/嵌入式/内联样式 -->
<!-- 背景颜色  background-color:颜色值; -->
<!-- 背景颜色  background-color:颜色值可以是单词,比如红色  red; -->
<!-- 背景颜色  background-color:颜色值可以rgb(数字,数字,数字),r  red  红色 g  green绿色 b  blue 蓝色 取值范围是0-255; -->
<!-- 背景颜色  background-color:颜色值可以是16进制表示  #某某  #fff白色  #000黑色; -->
<p style="width: 200px; height:100px;background-color: red;">文本内容</p>
<p style="width: 200px; height:100px;background-color: blue;">文本内容</p>
<p style="width: 200px; height:100px;background-color: rgb(221, 255, 0);">文本内容</p>
<p style="width: 200px; height:100px;background-color: #aa0;">文本内容</p>
<p>段落1</p>
```

**代码示例：014出塞案例**（来源：`2课上代码/date0720HTML标签和CSS基础/014出塞案例.html`）

```html
<!-- 文本大小 font-size  字体颜色  color -->
<h3 style="width: 200px; height:80px;background-color:green;font-size:50px; color: pink;">出塞</h3>
<p style="font-size: 30px; color:red;">秦时明月汉时关,</p>
<p style="font-size: 30px; color:blue;">万里长征人未还</p>
<p style="font-size: 30px; color:pink;">但使龙城飞将在</p>
<p style="font-size: 30px; color:orange;">不教胡马度阴山</p>
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 9 页 -->

## 内部样式的创建

![第 9 页配图 1](./images/02-forms-and-css-basic/p09_img1.png)

优点:

1、结构样式分离 好维护

2、样式重用

缺点:

只能在一个页面中使用css样式

适合案例书写

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：011css的引入方式之内部样式**（来源：`2课上代码/date0720HTML标签和CSS基础/011css的引入方式之内部样式.html`）

```html
<!-- 书写内部样式的时候,按照书写代码需要把style放在头部的原因是因为希望浏览器加载的时候,先加载css备用,然后到加载html的时候,直接就把相关的css样式给显示出来(类似人做事儿的时候,先准备再做,效率会提高) -->
<!-- 第2步:找装修公司 style-->
<style type="text/css">
  /* 第3步:书写装修的过程 */
  p{
    width: 200px;
    height: 200px;
    background-color: red;
  }
</style>
<!-- 第1步:盖房子 -->
<p>段落1</p>
<p>段落2</p>
<p>段落3</p>
在html里面的注释符号是<!--  -->
在css里面的注释符号是/**/
他们的快捷键都是ctrl+/
```

**代码示例：015简介案例**（来源：`2课上代码/date0720HTML标签和CSS基础/015简介案例.html`）

```html
<!-- 示例：015简介案例 -->
<style>
  h2{
    width: 300px;
    height: 80px;
    background-color: purple;
    color: red;
    font-size: 50px;
  }
  p{
    width: 500px;
    height: 300px;
    background-color: orange;
    font-size: 18px;
  }
  i{
    color: red;
  }
  sup{
    color: blue;
  }
</style>
<h2>千锋教育</h2>
<p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>千锋教育千锋教育千</i>锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育<sup>[1]</sup></p>
<h2 style="font-size: 30px;">企业简介</h2>
<p>&ensp;&ensp;&ensp;&ensp;千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育</p>
<h2 style="font-size: 30px;">企业愿景</h2>
<p style="height: 100px; background-color:skyblue;">千锋教育千锋教育千</p>
<h2 style="font-size: 30px;">企业使命</h2>
<p style="height: 100px; background-color:skyblue;">千锋教育千锋教育千</p>
<h2 style="font-size: 30px;">企业价值观</h2>
<p style="height: 100px; background-color:skyblue;">千锋教育千锋教育千</p>
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 10 页 -->

## CSS的语法

选择器（选择符）

属性：属性值； 属性：属性值；

{ }

要定义样式的对象

声明

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 11 页 -->

## CSS语法注意点

1）每个CSS样式由两部分组成，即选择符和声明，声明又分为属性和属性值；

2）属性必须放在花括号中，属性与属性值用冒号连接。

3）每条声明用分号结束。

4）当一个属性有多个属性值的时候，属性值与属性值不分先后顺序,用空格隔开。

5）在书写样式过程中，空格、换行等操作不影响属性显示。

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 12 页 -->

## 外部样式的创建

![第 12 页配图 1](./images/02-forms-and-css-basic/p12_img1.png)

优点:

1.结构化样式分离,好维护

2.样式重用 多个页面使用

适合整站开发和长页面的书写

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：012css的引入方式之外部样式**（来源：`2课上代码/date0720HTML标签和CSS基础/012css的引入方式之外部样式.html`）

```html
  <!-- 第3步:就是把html文件和css文件产生关联(给装修公司付钱) -->
  <!-- 方法1:通过link链接 -->
  <link rel="stylesheet" href="demo.css" type="text/css">
  <!-- link可以链接小图标 显示在浏览器顶部的位置 -->
  <!-- <link rel="icon" href="孟鹤堂.png"> -->
  <!-- 方法2: -->
  <!-- <style>
    @import url(demo.css);
  </style> -->
  <!-- 第1步:先盖房子 -->
  <p>房子1</p>
  <p>房子2</p>
  <p>房子3</p>
<!--
  问?如果对于同一个对象,用了内部/外部/行内3个方法去修饰样式解析结果是什么?为什么?
 -->
```

**配套样式：demo**（来源：`2课上代码/date0720HTML标签和CSS基础/demo.css`）

```css
/* 第2步:找装修公司也就是创建一个新的css文件,且在css文件里面装修就可 */
p{
  width: 200px;
  height: 200px;
  background-color: blue;
}
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 13 页 -->

### Link和import的区别

扩展知识点：link和import之间的区别？

1. 差别1：本质的差别：link属于XHTML标签，而@import完全是CSS提供的一种方式。
1. 差别2：加载顺序的差别：当一个页面被加载的时候（就是被浏览者浏览的时候），link引用的CSS会同时被加载，而@import引用的CSS会等到页面全部被下载完再被加载。所以有时候浏览@import加载CSS的页面时开始会没有样式（就是闪烁），网速慢的时候还挺明显。
1. 差别3：兼容性的差别：@import是CSS2.1提出的，所以老的浏览器不支持，@import只有在IE5以上的才能识别，而link标签无此问题。
1. 差别4：使用dom(document o bject model文档对象模型 )控制样式时的差别：当使用javascript控制dom去改变样式的时候，只能使用link标签，因为@import不是dom可以控制的.

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 14 页 -->

## 选择器的分类

为什么要用选择器？

要使用CSS对HTML页面中的元素实现**一对一，一对多或者多对一**的控制，这就需要用到CSS选择器

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 15 页 -->

## 选择器的分类

选择器整体分为5大类：

基本选择器、层次选择器、伪类选择器、属性选择器、伪对象（伪元素）选择器

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 16 页 -->

## 基本选择器

1. 类型选择器(标签选择器) 以文档对象html中的标签作为选择符
  1. 什么时候用？ 想改变某个元素的默认样式时或者统一文档某个元素的显示效果时
  1. 语法？ 标签{属性：属性值；} 例如：div{width：200px；}
1. Class选择器(类选择器)
  1. 什么时候用？ 想要区分某个标签的时，比如想要区分2个div。
  1. 语法？`<标签 class=“box”>``</div>`  .Class名字{属性：属性值；} 例如：.box{width：300px；}
  1. Class可以给多个属性值，多个属性值之间用空格隔开。例如：`<div class=“box a1 a3”>``</div>`
1. ID选择器
  1. 什么时候用？想要区分某个标签的时，比如想要区分2个div。
  1. 语法？ `<标签 id=“box1”>``</div>` #ID名字{ 属性：属性值；} 例如：#box1{width:200px;}
  1. 注意点：ID有唯一性，属性值只能是1个。

<!-- 课上代码示例开始 -->

**代码示例：01作业**（来源：`2课上代码/date0721CSS选择器和属性/01作业.html`）

```html
<!-- 示例：01作业 -->
<u>我是单纯的下划线</u>
<a href="">我是超链接跳转</a>
```

**代码示例：02class选择器**（来源：`2课上代码/date0721CSS选择器和属性/02class选择器.html`）

```html
<style>
  .three {
    width: 300px;
    height: 100px;
    background-color: orange;
  }

  .H52201-B {
    color: blue;
    background-color: yellowgreen;
  }

  .Java {
    width: 900px;
    height: 300px;
    background-color: red;
  }
  .p2{
    font-size: 50px;
  }
  .H52201-A {
    font-size: 80px;
    color: pink;
  }
</style>

<!-- class选择器,用来区分标签的 -->
<!-- 第1步:给具体的标签进行区分,代码就是class="名字" -->
<p class="H52201-A four">段落1</p>
<p class="H52201-B three p2">段落2</p>
<p class="Java">段落3</p>
<!-- !注意点 class里面的名字不能是数字开头的,如果用符号可以用-或者_ ,其他符号不行-->
```

**代码示例：03id选择器**（来源：`2课上代码/date0721CSS选择器和属性/03id选择器.html`）

```html
<style>
  #H52201-B{
    font-size: 80px;
    color: blue;
  }
  .p2{
    color: red;
  }
</style>

<!-- id选择器,用来区分标签的 -->
<!-- 第1步:给具体的标签进行区分,代码就是id="名字" -->
<p id="H52201-A">段落1</p>
<p id="H52201-B" class="p2">段落2</p>
<p id="H52201-B">段落3</p>
<!-- !注意点 ID的属性值只能给1个,但是可以重复利用,不能数字开头-->
```

**代码示例：04通配符**（来源：`2课上代码/date0721CSS选择器和属性/04通配符.html`）

```html
<style>
  /* 通配符 让所有的标签执行该样式,通常用来清除间距 */
  *{
    margin: 0;/*外间距*/
    padding: 0;/*内间距*/
  }
</style>
<p>段落1</p>
<p>段落2</p>
<h3>文本标题3</h3>
<h3>文本标题3</h3>
<ul>
  <li>无序列表</li>
  <li>无序列表</li>
  <li>无序列表</li>
</ul>
<ol>
  <li>有序列表</li>
  <li>有序列表</li>
  <li>有序列表</li>
</ol>
```

**代码示例：05群组选择器**（来源：`2课上代码/date0721CSS选择器和属性/05群组选择器.html`）

```html
<style>
  /* 用群组的目的是为了简化代码量 */
  div,p,h3,.li2{
    font-size: 30px;
  }
  div,.li2,.text3{
    color: red;
  }
  p{
    color: blue;
  }
  h3{
    color: pink;
  }
</style>
<div>盒子1</div>
<p>段落1</p>
<p>段落2</p>
<h3>文本标题3</h3>
<h3 class="text3">文本标题3</h3>
<ol>
  <li>有序列表</li>
  <li class="li2">有序列表</li>
  <li>有序列表</li>
</ol>
```

**代码示例：06案例1**（来源：`2课上代码/date0721CSS选择器和属性/06案例1.html`）

```html
<!-- 示例：06案例1 -->
<style>
  div{
    font-size: 18px;
    color: red;
  }
  p{
    font-size: 22px;
    color: blue;
  }
  h2{
    font-size: 30px;
    color: pink;
  }
</style>
<div>我是div1</div>
<div>我是div2</div>
<div>我是div3</div>
<p>我是段落1</p>
<p>我是段落2</p>
<p>我是段落3</p>
<h4>我是标题4</h4>
<h2>我是标题2</h2>
```

**代码示例：07案例2**（来源：`2课上代码/date0721CSS选择器和属性/07案例2.html`）

```html
<style>
  /* 方法1:区分用class选择器 */
  /* .box1{
    font-size: 18px;
    color: red;
  }
  .text3{
    font-size: 22px;
    color: blue;
  }
  h2{
    font-size: 30px;
    color: pink;
  } */
  /* 方法2:区分用id选择器 */
  #box1{
    font-size: 18px;
    color: red;
  }
  #text3{
    font-size: 22px;
    color: blue;
  }
  h2{
    font-size: 30px;
    color: pink;
  }
</style>
<!-- <div class="box1">我是div1</div>
<div>我是div2</div>
<div>我是div3</div>
<p>我是段落1</p>
<p>我是段落2</p>
<p class="text3">我是段落3</p>
<h4>我是标题4</h4>
<h2>我是标题2</h2> -->

<div id="box1">我是div1</div>
<div>我是div2</div>
<div>我是div3</div>
<p>我是段落1</p>
<p>我是段落2</p>
<p id="text3">我是段落3</p>
<h4>我是标题4</h4>
<h2>我是标题2</h2>
```

**代码示例：08案例3**（来源：`2课上代码/date0721CSS选择器和属性/08案例3.html`）

```html
<style>
  *{
    margin: 0;/*清除外间距*/
    padding: 0; /*清除内间距*/
  }
  h3{
    width: 300px;
    height: 100px;
    background-color: purple;
    font-size: 20px;
    color: skyblue;
  }
  .one{
    font-size: 50px;
  }
  .text1{
    background-color: orange;
    font-size: 18px;
  }
  i{
    color: red;
  }
  .text2{
    height: 80px;
    background-color: skyblue;
  }
  /* 简化400的宽度方法1,用群组选择器 */
  /* .text1,.text2{
    width: 400px;
  } */
  /* 简化400的宽度方法2:使用多个class名字的方法 */
  .w400{
    width: 400px;
  }
</style>
<h3 class="one">千锋教育</h3>
<p class="text1 w400">&ensp;&ensp;&ensp;&ensp;<i>千锋教育千锋教育千锋</i>教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育千锋教育<sup><a href="">[1]</a></sup></p>
<h3>企业简介</h3>
<p class="text1 w400">企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介</p>
<h3>企业愿景</h3>
<p class="text2 w400">企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介</p>
<h3>企业使命</h3>
<p class="text2 w400">企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介</p>
<h3>企业价值观</h3>
<p class="text2 w400">企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介企业简介</p>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 17 页 -->

## 基本选择器

\4. 通配符

  1. 什么时候用？ 想让所有的标签同时改变样式的时候
  1. 语法？ *{属性：属性值；} 例如： *{margin:0;padding:0;} 清除所有标签自带的间距

\5. 群组选择器

  1. 什么时候用？ 当几个元素样式属性一样时，可以共同调用一个声明，元素之间用逗号分隔。
  1. 语法？ 选择器1，选择器2，选择器3{属性：属性值；} 例如： .box,p,#a2{width：300px；}
  1. 好处：需要使用相同样式的地方只需要书写一次，可以减少代码量，改善CSS代码的结构，提高网页的性能

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 18 页 -->

## 层次选择器

\1. 后代选择器(包含选择器)

  1. 什么时候用？ 想要改变某个父元素下面**所有的后代**元素(包括儿子,孙子,重孙子.....)的时候
  1. 语法？ 父元素 子元素{} 例如 div p{} .box .a1{}

\2. 子选择器

  1. 什么时候用？ 想要改变某个父元素下面**所有的儿子**元素的时候。
  1. 语法？ 父元素>子元素{} 例如 ul>li{} .box>p{}

\3. 相邻兄弟选择器

  1. 什么时候用？ 想要改变某个元素**后面紧挨着的**元素的时候。
  1. 语法？ 某某1+某某2{} 例如 div+p{}

\4. 通用兄弟选择器

  1. 什么时候用？ 想要改变某个元素后面所有的元素的时候。
  1. 语法？ 某某1~某某2{} 例如 div~p{}

<!-- 课上代码示例开始 -->

**代码示例：010案例4**（来源：`2课上代码/date0721CSS选择器和属性/010案例4.html`）

```html
  <style>
    /* 需求1: 想要p8和p9变 */
    /* .box>div>div>p{
      width: 200px;
      height: 200px;
      background-color: red;
    } */
    /* .aa>div>p{
      width: 200px;
      height: 200px;
      background-color: red;
    } */
    /* .box div div p{
      width: 200px;
      height: 200px;
      background-color: red;
    } */
    /* 需求2:让p9变黄色 */
    #t9{
      background-color: yellow;
    }
    .aa div p{
      width: 200px;
      height: 200px;
      background-color: red;
    }

  </style>
  <div class="box">
    <p>段落1</p>
    <p class="t2">段落2</p>
    <div>
        <p>段落3</p>
        <p>段落4</p>
    </div>
    <div class="aa">
        <p>段落5</p>
        <p>段落6</p>
        <p>段落7</p>
        <div>
            <p>段落8</p>
            <p id="t9">段落9</p>
        </div>
    </div>
</div>
```

**代码示例：011相邻兄弟和通用兄弟选择器**（来源：`2课上代码/date0721CSS选择器和属性/011相邻兄弟和通用兄弟选择器.html`）

```html
<style>
  /* 相邻兄弟,会选择到box后面紧挨着的p */
  /* .box+p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */

  /* 通用兄弟,会选择到box后面所有的p */

  /* .box~p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */
  /* 需求:想要p5自己变 */
  .box~div+p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  }
</style>
<p>000</p>
<div class="box">盒子1</div>
<p>111</p>
<p>222</p>
<p>333</p>
<div>
  <p>44444</p>
</div>
<p>5555</p>
```

**代码示例：012案例5**（来源：`2课上代码/date0721CSS选择器和属性/012案例5.html`）

```html
  <style>
    /* .t2+div>p+p{
      width: 200px;
      height: 200px;
      background-color: yellow;
    } */
    /* .t2+div p+p{
      width: 200px;
      height: 200px;
      background-color: yellow;
    } */
    /* .aa>p{
      width: 200px;
      height: 200px;
      background-color: yellow;
    } */
    /* .aa>p+p+p{
      width: 200px;
      height: 200px;
      background-color: yellow;
    } */
    .box>p+p{
      background-color: blue;
    }
    .t2{
      width: 200px;
      height: 200px;
      background-color: yellow;
    }
  </style>
  <div class="box">
    <p>段落1</p>
    <p class="t2">段落2</p>
    <div>
        <p>段落3</p>
        <p>段落4</p>
    </div>
    <div class="aa">
        <p>段落5</p>
        <p>段落6</p>
        <p>段落7</p>
        <div>
            <p>段落8</p>
            <p id="t9">段落9</p>
        </div>
    </div>
</div>
```

**代码示例：09后代选择器**（来源：`2课上代码/date0721CSS选择器和属性/09后代选择器.html`）

```html
<style>
  /* 后代选择器(包含选择器),选择到的是box下面的所有后代p */
  /* .box p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */
  /* 选择到的是box的后代div的后代p */
  /* .box div p {
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */
  /* 需求:选择到p3 */
  /* .p3{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */
  /* .box2 p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */

  /* 子选择器  (儿子)  选择到box里面的所有儿子p*/
  /* .box>p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */
  /* .box>div>p{
    width: 200px;
    height: 200px;
    background-color: yellow;
  } */
</style>

<div class="box">
  <p>0000</p>
  <div>
    <p>11111</p>
    <p>22222</p>
  </div>
  <div class="box2">
    <p>333</p>
  </div>
  <p>444</p>
</div>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 19 页 -->

## CSS的层叠性

**CSS层叠性是指CSS样式在针对同一元素配置同一属性时，依据层叠规则（权重）来处理冲突，选择应用权重高的CSS选择器所指定的属性，一般也被描述为权重高的覆盖权重低的，因此也称作层叠。**

解析规则1：当不同选择符的样式设置有冲突的时候，高权重选择 符的样式会覆盖低权重选择符的样式

解析规则2：相同权重的选择符，样式遵循就近原则：哪个选择符最后定义，就采用哪个选择符样式。

<!-- 课上代码示例开始 -->

**代码示例：013样式表的优先级**（来源：`2课上代码/date0720HTML标签和CSS基础/013样式表的优先级.html`）

```html
  <link rel="stylesheet" href="demo.css">
  <style>
    p{
      width: 50px;
      height: 50px;
      background-color: green;
    }
  </style>
  <!-- <p style="width: 100px;height:100px; background-color:red;">段落</p> -->
  <p>段落</p>
<!--
  结果1:如果给同一个对象书写了3个样式表的样式,解析结果是行内的样式
    原因:是因为此时行内样式的权重是1000,其他样式表对应的p权重是1,根据高权重覆盖低权重的规则,所以1000的样式最终显示
  结果2:内部和外部样式的解析结果看书写顺序,可以站在标签的角度看谁书写的css距离标签近就解析谁的(就近原则)或者只看css代码,那么就是后面书写的css代码覆盖前面的(后来者居上)
    原因:是因为内部{}前面是p权重是1,外部中{}前面也是p,权重依然是1 1=1,权重相同的,所以解析规则就按照就近原则(后来者居上),从目前的代码书写上看,内部样式距离标签<p></p>近,所以最终解析的是内部样式

  以上的解析结果原因就跟权重有关系
  权重:简单理解就是衡量一段代码在浏览器中占比的参考值,类似人的体重
  权重有固定值的,行内样式(内联样式)权重是1000  像直接写p或者div{}的权重值是0001
  css解析的时候,会根据权重进行解析,如果权重相同,那么就是就近原则;
  如果权重不相同就是高权重的样式覆盖低权重的样式(高踩低)
 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 20 页 -->

## 权重

| 个数 | 种类 | 权重，CSS中用四位数字表示权重，权重的表达方式如：0，0，0，0 |
| --- | --- | --- |
| 1 | 类型(元素)选择器 | 0001 |
| 2 | Class选择器（类选择器） | 0010 |
| 3 | id选择器 | 0100 |
| 4 | 伪类选择符 | 0010 |
| 5 | 包含选择符 | 为包含选择符的权重之和 |
| 6 | 属性选择符 | 0010 |
| 7 | 伪元素选择符 | 0001 |
| 8 | 内联样式 | 1000 |

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：02权重**（来源：`2课上代码/date0726综合案例书写/02权重.html`）

```html
  <style>
    *{
      color: pink;
    }
    div{
      color: skyblue;
    }
    p{
      color: orange;
    }
    a{
      color: orange;
    }
    #t1{
      color: purple;
    }
    .text{
      color: green !important;
      /* color: green; */
      background-color: yellow;
    }
  </style>
  <div>
    <p style="color: red;background-color: deeppink;" id="t1" class="text">我是段落</p>
    <a href="" style="color: red;" id="t1" class="text">超链接</a>
  </div>
<!--
  权重的排序
    !important>行内样式1000>id选择器100>class选择器的10>类型选择器1>通配符0>自带样式的权重>继承样式的权重
    最大的权重是添加了!important  语法  某某{属性:属性值 !important;}
 -->
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 21 页 -->

## 谢谢您的观看
