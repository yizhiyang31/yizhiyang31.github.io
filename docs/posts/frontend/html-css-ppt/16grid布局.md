---
title: 16 Grid 布局
excerpt: 尚硅谷《Grid 布局》PPT 课件完整 Markdown 版，共 15 页、4 张配图，按原页面顺序编排。
author: yizhiyang
date: 2026-12-25
category:
  - 前端
tag:
  - CSS Grid
  - 学习笔记
  - 课件
---

# 16 Grid 布局

本页按 PPT 原页顺序编排，完整保留课件文字、标题层级、列表、表格与 4 张配图。

<!-- more -->

<!-- PPT 第 1 页 -->

**CSS3的grid布局**

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 2 页 -->

### CSS3的grid布局

网格布局（Grid）它将网页划分成一个个网格，可以任意组合不同的网格，做出各种各样的布局

![第 2 页配图 1](./images/16-grid-layout/p02_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 3 页 -->

grid布局的相关概念

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 4 页 -->

### grid布局的相关概念

1. 采用网格布局的区域，称为"容器"（container）。
1. 容器内部采用网格定位的子元素，称为"项目"（item）。
1. 注意：项目只能是容器的**顶层子**元素，不包含项目的子元素。Grid 布局只对项目生效。

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 5 页 -->

### grid布局中的行和列

1. 容器里面的水平区域称为"行"（row），垂直区域称为"列"（column）。

![第 5 页配图 1](./images/16-grid-layout/p05_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 6 页 -->

### grid布局中的单元格

\2. 行和列的交叉区域，称为"单元格"（cell）。正常情况下，n行和m列会产生n x m个单元格。比如，3行3列会产生9个单元格。

![第 6 页配图 1](./images/16-grid-layout/p06_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 7 页 -->

### grid布局中的网格线

3.划分网格的线，称为"网格线"（grid line）。水平网格线划分出行，垂直网格线划分出列。

正常情况下，n行有n + 1根水平网格线，m列有m + 1根垂直网格线，比如三行就有四根水平网格线。

右图是一个 4 x 4 的网格，共有5根水平网格线和5根垂直网格线

![第 7 页配图 1](./images/16-grid-layout/p07_img1.png)

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 8 页 -->

Grid布局中添加在容器（父元素）上的属性

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 9 页 -->

1、display：grid； display：inline-grid；指定一个容器采用网格布局

2、grid-template-columns 属性 设置每列的列宽,参数的个数决定是几列

A、grid-template-columns: 100px 100px 100px;

B、grid-template-columns: repeat(3, 33.33% 200px 300px);

repeat()接受两个参数，第一个参数是重复的次数（上例是3），第二个参数是所要重复的值。

C、grid-template-columns: 1fr 1fr; fr关键字（fraction 的缩写，意为"片段"）

3、grid-template-rows属性 定义每一行的行高

4、grid-gap属性是grid-column-gap和grid-row-gap的合并简写，设置行和列间距

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：01文字字号变小**（来源：`2课上代码/date0812网格布局/01文字字号变小.html`）

```html
<style>
  div{
    background-color: red;
    font-size: 12px;
    height: 300px;
    width: 300px;
  }
  div span{
    background-color: yellow;
    /* transform: scaleX(0.5);
    transform-origin: left; */
    /* transform: scaleY(0.5);
    transform-origin: top; */
    transform: scale(0.5);
    transform-origin: left top;
    display: block;
  }
</style>
<div>
  <span>文字内容是6px</span>
</div>
```

**代码示例：02设置为网格布局**（来源：`2课上代码/date0812网格布局/02设置为网格布局.html`）

```html
  <style>
    *{
      margin: 0;
      padding: 0;
    }
    ul{
      width: 300px;
      height: 300px;
      border: 3px solid blue;
      margin: 30px;
      list-style: none;
    }
    li{
      background-color: red;
    }

    ul:nth-of-type(1){
      display: grid;
    }
    ul:nth-of-type(2){
      display: inline-grid;
    }
    ul:nth-of-type(2) li{
      font-size: 80px;
    }
    ul:nth-of-type(3){
      display: inline-grid;
    }
  </style>
  <ul>
    <li>1</li>
    <li>2</li>
    <li>3</li>
    <li>4</li>
    <li>5</li>
    <li>6</li>
    <li>7</li>
    <li>8</li>
    <li>9</li>
  </ul>
  <ul>
    <li>1</li>
    <li>2</li>
    <li>3</li>
    <li>4</li>
    <li>5</li>
    <li>6</li>
    <li>7</li>
    <li>8</li>
    <li>9</li>
  </ul>
  <ul>
    <li>1</li>
    <li>2</li>
    <li>3</li>
    <li>4</li>
    <li>5</li>
    <li>6</li>
    <li>7</li>
    <li>8</li>
    <li>9</li>
  </ul>
  <ul>
    <li>1</li>
    <li>2</li>
    <li>3</li>
    <li>4</li>
    <li>5</li>
    <li>6</li>
    <li>7</li>
    <li>8</li>
    <li>9</li>
  </ul>

<!--
  设置为网格布局之后,
  1:里面所有的子元素高度和宽度被拉伸撑满显示了,且子元素竖着排列
  2:此时布局上是已经存在网格线的
  3:如果子元素设置了宽度和高度大于父元素的时候不会被压缩,正常显示
 -->
```

**代码示例：03设置网格的列宽和行高**（来源：`2课上代码/date0812网格布局/03设置网格的列宽和行高.html`）

```html
<style>
  *{
    margin: 0;
    padding: 0;
  }
  ul{
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }
  li{
    background-color: red;
    /* width: 20px; */
    /* height: 50px; */
  }

  ul:nth-of-type(1){
    display: grid;
    /* 设置列宽,设置的效果不是子元素li的,而是当前的网格的列宽,只是默认的时候子元素是拉伸撑满的,所以看到此时的li也是跟网格列宽一样 */
    /* grid-template-columns: 50px 100px 50px 200px; */
    /* grid-template-columns: repeat(2,100px 20px); */
    /* grid-template-columns: repeat(1,100px 20px); */
    /* grid-template-columns: repeat(3,100px 20px 50px); */
    /* grid-template-columns: repeat(3,100px 20px 50px 90px); */
    /* grid-template-columns: 2fr 1fr 0.5fr; */
    /* grid-template-columns: 2fr 1fr 3fr; */
    /* 此时设置的行高是网格的行高 */
    /* grid-template-rows: 50px 100px 400px; */
    /* grid-template-rows: repeat(4,60px 80px 100px); */
    /* grid-template-rows: repeat(3,1fr); */
    /* 说明: 如果是列宽用单位fr,那么表示的意思就是等分整体的宽度 */
    /* 说明: 如果是行高用单位fr,得先看此时设置的行里面是否有多余的子元素,如果有多余的,那么fr就是等分剩余的空间的,如果没有那么fr等分是整体的高度的 */

    /* grid-template-columns: 100px 100px 100px;
    grid-template-rows: 100px 100px 100px; */
    grid-template-columns: repeat(3,1fr);
    grid-template-rows: repeat(3,1fr);
  }
  ul:nth-of-type(1) li{
    width: 50px;
    height: 50px;
  }
</style>
<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
</ul>
```

**代码示例：04设置网格的行和列间距**（来源：`2课上代码/date0812网格布局/04设置网格的行和列间距.html`）

```html
<style>
  *{
    margin: 0;
    padding: 0;
  }
  ul{
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }
  li{
    background-color: red;
  }

  ul:nth-of-type(1){
    display: grid;
    grid-template-columns: repeat(3,1fr);
    grid-template-rows: repeat(3,1fr);
    /* 设置行间距 */
    /* grid-row-gap: 20px; */
    /* 设置列间距 */
    /* grid-column-gap: 10px; */
    /* 简写 第1个参数是行间距 第2个参数是列间距*/
    /* grid-gap: 10px 20px; */
  }

</style>
<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
</ul>
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 10 页 -->

5、place-items：place-items属性是align-items属性和justify-items属性的合并简写形式，设置单元格内容在水平垂直的对齐方式。

justify-items/align-items: start | end | center | stretch;

6、place-content属性是align-content属性和justify-content属性的合并简写形式。设置整个内容区域在容器里面的水平和垂直位置。

place-content: `<align-content>` `<justify-content>`。

justify-content/align-content: start | end | center | stretch | space-around | space-between | space-evenly;

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：05设置子元素在网格里面的对齐方式**（来源：`2课上代码/date0812网格布局/05设置子元素在网格里面的对齐方式.html`）

```html
<style>
  *{
    margin: 0;
    padding: 0;
  }
  ul{
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }
  li{
    background-color: red;
    /* width: 50px;
    height: 50px; */
  }

  ul:nth-of-type(1){
    display: grid;
    grid-template-columns: repeat(3,1fr);
    grid-template-rows: repeat(3,1fr);
    /* 设置子元素在网格里面的水平对齐方式 */
    /* justify-items: stretch;  默认值 拉伸 */
    /* justify-items: start;  水平靠左对齐 */
    /* justify-items: end;  水平靠右对齐 */
    /* justify-items: center; 水平居中对齐 */
    /* 设置子元素再网格里面的垂直对齐方式 */
    /* align-items: stretch;  默认值,高度是拉伸的 */
    /* align-items: start; 垂直靠上对齐 */
    /* align-items: end; 垂直靠下对齐 */
    /* align-items: center; 垂直居中对齐 */
    /* align-items: flex-end; */
    /* 简写 第1个参数是垂直的 第2个参数是水平的 */
    place-items: center start;
  }

</style>
<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
</ul>
```

**代码示例：06设置整个网格在容器里面的对齐方式**（来源：`2课上代码/date0812网格布局/06设置整个网格在容器里面的对齐方式.html`）

```html
<style>
  *{
    margin: 0;
    padding: 0;
  }
  ul{
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }
  li{
    background-color: red;
    width: 50px;
    height: 50px;
  }

  ul:nth-of-type(1){
    /* 设置为网格布局 */
    display: grid;
    /* 设置网格的列宽 */
    grid-template-columns: repeat(3,80px);
    /* 设置网格的行高 */
    grid-template-rows: repeat(3,80px);
    /* 设置网格再容器里面水平的对齐方式 */
    /* justify-content: stretch; 默认值 默认宽度是拉伸撑满的 */
    /* justify-content: start; 网格整体在容器里面水平靠左对齐 */
    /* justify-content: end; 网格整体在容器里面水平靠右对齐 */
    /* justify-content: center; 网格整体在容器里面水平居中对齐 */
    /* justify-content: space-between; 网格整体在容器里面水平2端对齐 */
    /* justify-content: space-around; 网格整体在容器里面水平间距是1:2对齐 */
    /* justify-content: space-evenly; 网格整体在容器里面水平间距是1:1对齐 */
    /* 设置网格再容器里面垂直的对齐方式 */
    /* align-content: start;网格整体在容器里面垂直靠上对齐  */
    /* align-content: end;  */
    /* align-content: center;  */
    /* align-content: space-between;  */
    /* align-content: space-around;  */
    /* align-content: space-evenly;  */
    /* 简写 第1个参数是垂直的  第2个参数是水平的 */
    /* 设置网格在容器里面的对齐方式 */
    place-content: center space-between;
    /* 设置内容(也就是li)在网格里面的对齐方式 */
    place-items: center center;
  }

</style>
<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
</ul>
```

**代码示例：09自己的对齐设置**（来源：`2课上代码/date0812网格布局/09自己的对齐设置.html`）

```html
<style>
  * {
    margin: 0;
    padding: 0;
  }

  ul {
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }

  li {
    background-color: red;
  }

  ul:nth-of-type(1) {
    /* 设置为网格布局 */
    display: grid;
    /* 设置网格的列宽 */
    grid-template-columns: repeat(3, 100px);
    /* 设置网格的行高 */
    grid-template-rows: repeat(3, 100px);
  }
  li:nth-child(3){
    /* 自己水平对齐 */
    /* justify-self: stretch; */
    /* justify-self: start; */
    /* justify-self: end; */
    /* justify-self:center; */
    /* 自己的垂直对齐 */
    /* align-self: stretch; */
    /* align-self: start; */
    /* align-self: end; */
    /* align-self: center; */
    /* 简写 第1个参数是垂直的,第2个参数是水平的 */
    place-self: center end;
  }

</style>

<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
</ul>
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 11 页 -->

7、grid-template-areas 属性 网格布局允许指定"区域"（area）

```css
.container {
display: grid;
grid-template-columns: 100px 100px 100px;
grid-template-rows: 100px 100px 100px;
```

grid-template-areas:

'a b c'

'd e f'

'g h i';

```css
}
```

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：07划分区域且移动子元素的位置**（来源：`2课上代码/date0812网格布局/07划分区域且移动子元素的位置.html`）

```html
<style>
  * {
    margin: 0;
    padding: 0;
  }

  ul {
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }

  li {
    background-color: red;
  }

  ul:nth-of-type(1) {
    /* 设置为网格布局 */
    display: grid;
    /* 设置网格的列宽 */
    grid-template-columns: repeat(3, 100px);
    /* 设置网格的行高 */
    grid-template-rows: repeat(3, 100px);
    /* 给网格分划区域 */
    /* grid-template-areas:
      "a1 a1 a1"
      "a4 a5 a6"
      "a7 a8 a9"
    ; */
    /* 合并行 */
    /* grid-template-areas:
      "a1 a2 a3"
      "a1 a5 a6"
      "a1 a8 a9"
    ; */
    /* grid-template-areas:
      "a1 a1 a3"
      "a1 a1 a6"
      "a7 a8 a9"
    ; */

    grid-template-areas:
      "a1 a2 a3"
      "a4 a5 a5"
      "a7 a5 a5"
    ;
  }

  ul li:nth-of-type(5) {
    grid-area: a5;
  }

  /* ul li:nth-of-type(1){
    grid-area: a1;
  } */

  /* 合并行 */
  /* ul li:nth-of-type(1){
    grid-area: a1;
  } */
  /* 合并列 */
  /* ul li:nth-of-type(1){
    grid-area: a1;
  } */
  /* 移动位置 */
  /* ul li:nth-of-type(2){
    grid-area: a9;
  }
  ul li:nth-of-type(3){
    grid-area: a6;
  }
  ul li:nth-of-type(9){
    grid-area: a3;
  }
  ul li:nth-of-type(6){
    grid-area: a1;
  } */
</style>

<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <!-- <li>6</li> -->
  <li>7</li>
  <!-- <li>8</li> -->
  <!-- <li>9</li> -->
</ul>
```

**代码示例：08直接用线移动或者合并**（来源：`2课上代码/date0812网格布局/08直接用线移动或者合并.html`）

```html
<style>
  * {
    margin: 0;
    padding: 0;
  }

  ul {
    width: 300px;
    height: 300px;
    border: 3px solid blue;
    margin: 30px;
    list-style: none;
  }

  li {
    background-color: red;
  }

  ul:nth-of-type(1) {
    /* 设置为网格布局 */
    display: grid;
    /* 设置网格的列宽 */
    grid-template-columns: repeat(3, 100px);
    /* 设置网格的行高 */
    grid-template-rows: repeat(3, 100px);
  }
  /* 合并 */
  /* li:nth-of-type(1){
    grid-area:1/1/2/4;
  } */
  /* li:nth-child(1){
    grid-area:1/1/3/3 ;
  } */
  /* li:nth-child(5){
    grid-area: 2/2/4/4;
  } */
  /* 移动位置 */
  li:nth-of-type(2){
    grid-area:3/2/4/3;
  }
  li:nth-of-type(6){
    grid-area:1/3/2/4;
  }
  li:nth-of-type(9){
    grid-area:2/2/3/3;
  }


</style>

<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
</ul>
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 12 页 -->

Grid项目属性(添加在子级元素上的)

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 13 页 -->

1、grid-area属性指定项目放在哪一个区域

```css
grid-area:a1;或者
grid-area: <row-start> / <column-start> / <row-end> / <column-end>;
```

2、place-self 设置项目自己的对齐方式

place-self是align-self和justify-self的简写

place-self：start | end | center | stretch；

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- 课上代码示例开始 -->

**代码示例：010百度热点案例**（来源：`2课上代码/date0812网格布局/010百度热点案例.html`）

```html
<!-- 示例：010百度热点案例 -->
<style>
  *{
    margin: 0;
    padding: 0;
  }
  .bigbox{
    width: 600px;
    height: 800px;
    border: 3px solid red;
    margin: 20px auto;
    display: grid;
    grid-template-columns: repeat(3,1fr);
    grid-template-rows: repeat(4,1fr);
    grid-gap: 5px 5px;
    grid-template-areas:
    "a1  a2  a2"
    "a3  a2  a2"
    "a4  a4  a5"
    "a6  a7  a7"
    ;
  }
  .bigbox div{
    background: blue;
  }
  .bigbox div:nth-child(1){grid-area: a1;}
  .bigbox div:nth-child(2){grid-area: a2;}
  .bigbox div:nth-child(3){grid-area: a3;}
  .bigbox div:nth-child(4){grid-area: a4;}
  .bigbox div:nth-child(5){grid-area: a5;}
  .bigbox div:nth-child(6){grid-area: a6;}
  .bigbox div:nth-child(7){grid-area: a7;}
</style>
<div class="bigbox">
  <div>1</div>
  <div>2</div>
  <div>3</div>
  <div>4</div>
  <div>5</div>
  <div>6</div>
  <div>7</div>
</div>
```

**代码示例：011北京钛和照明的案例**（来源：`2课上代码/date0812网格布局/011北京钛和照明的案例.html`）

```html
<!-- 示例：011北京钛和照明的案例 -->
<style>
  *{
    margin: 0;
    padding: 0;
  }
  .bigbox{
    width: 730px;
    height: 310px;
    border: 3px solid red;
    margin: 20px auto;
    display: grid;
    grid-template-columns: 200px 50px  250px 200px;
    grid-template-rows: 150px 150px;
    grid-gap: 10px 10px;
    grid-template-areas:
      "a1  a1  a2  a3"
      "a4  a5  a5  a3"
    ;
  }
  .bigbox div{
    background-color: blue;
  }
  .bigbox div:nth-child(1){grid-area: a1;}
  .bigbox div:nth-child(2){grid-area: a2;}
  .bigbox div:nth-child(3){grid-area: a3;}
  .bigbox div:nth-child(4){grid-area: a4;}
  .bigbox div:nth-child(5){grid-area: a5;}
</style>
<div class="bigbox">
  <div>1</div>
  <div>2</div>
  <div>3</div>
  <div>4</div>
  <div>5</div>
</div>
```

**代码示例：012透明度变化的案例**（来源：`2课上代码/date0812网格布局/012透明度变化的案例.html`）

```html
<!-- 示例：012透明度变化的案例 -->
<style>
  * {
    margin: 0;
    padding: 0;
  }

  body {
    background-color: black;
  }

  .bigbox {
    width: 1002px;
    height: 500px;
    margin: 30px auto;
    color: white;
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    grid-template-rows: repeat(3, 1fr);
    grid-gap: 2px 2px;
    grid-template-areas:
      "a1 a1 a1 a1 a2 a2"
      "a1 a1 a1 a1 a3 a3"
      "a4 a4 a5 a6 a3 a3"
    ;
  }
  .bigbox div {
    background-color: blue;
    transition: 0.4s ;
  }
  .bigbox div:nth-child(1) {grid-area: a1;}
  .bigbox div:nth-child(2) {grid-area: a2;}
  .bigbox div:nth-child(3) {grid-area: a3;}
  .bigbox div:nth-child(4) {grid-area: a4;}
  .bigbox div:nth-child(5) {grid-area: a5;}
  .bigbox div:nth-child(6) {grid-area: a6;}
  .bigbox img {
    width: 100%;
    height: 100%;
  }
  .bigbox:hover div{
    opacity: 0.5;
  }
  .bigbox div:hover{
    opacity: 1;
  }
</style>

<div class="bigbox">
  <div>
    <img src="images/a1.png">
  </div>
  <div>
    <img src="images/a5.png">
  </div>
  <div>
    <img src="images/a6.png">
  </div>
  <div>
    <img src="images/a2.png">
  </div>
  <div>
    <img src="images/a3.png">
  </div>
  <div>
    <img src="images/a4.png">
  </div>
</div>
```

**代码示例：013央视网的案例**（来源：`2课上代码/date0812网格布局/013央视网的案例.html`）

```html
<!-- 示例：013央视网的案例 -->
<style>
  *{
    margin: 0;
    padding: 0;
  }
  .bigbox{
    width: 1300px;
    height: 400px;
    border: 4px solid red;
    margin: 40px auto;
    display: grid;
    grid-template-columns: repeat(13,1fr);
    grid-template-rows: repeat(4,1fr);
    grid-gap: 5px 5px;
  }
  .bigbox div{
    background-color: blue;
  }
  .bigbox div:nth-child(1){
    grid-area:1/10/2/12 ;
  }
  .bigbox div:nth-child(2){
    grid-area:1/12/3/14;
  }
  .bigbox div:nth-child(3){
    grid-area:2/1/3/3;
  }
  .bigbox div:nth-child(4){
    grid-area:2/6/4/9;
  }
  .bigbox div:nth-child(5){
    grid-area:3/1/5/3;
  }
  .bigbox div:nth-child(6){
    grid-area:4/12/5/14;
  }
</style>
<div class="bigbox">
  <div>1</div>
  <div>2</div>
  <div>3</div>
  <div>4</div>
  <div>5</div>
  <div>6</div>
  <div>7</div>
  <div>8</div>
  <div>9</div>
  <div>10</div>
  <div>11</div>
  <div>12</div>
  <div>13</div>
  <div>14</div>
  <div>15</div>
  <div>16</div>
  <div>17</div>
  <div>18</div>
  <div>19</div>
  <div>20</div>
  <div>21</div>
  <div>22</div>
  <div>23</div>
  <div>24</div>
  <div>25</div>
  <div>26</div>
  <div>27</div>
  <div>28</div>
  <div>29</div>
  <div>30</div>
  <div>31</div>
  <div>32</div>
  <div>33</div>
  <div>34</div>
  <div>35</div>
  <div>36</div>
  <div>37</div>
  <div>38</div>
</div>
```

<!-- 课上代码示例结束 -->
<!-- PPT 第 14 页 -->

### grid和弹性布局的区别

Flex 布局是轴线布局，只能指定"项目"针对轴线的位置，可以看作是一维布局。

Grid 布局则是将容器划分成"行"和"列"，产生单元格，然后指定"项目所在"的单元格，可以看作是二维布局。Grid 布局远比 Flex 布局强大。

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 15 页 -->

## 谢谢您的观看
