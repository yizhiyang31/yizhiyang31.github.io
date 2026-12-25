---
title: 08 表格、表单与 BFC
excerpt: 尚硅谷《表格、表单与 BFC》PPT 课件完整 Markdown 版，共 20 页、6 张配图，按原页面顺序编排。
author: yizhiyang
date: 2026-12-25
category:
  - 前端
tag:
  - 表单
  - BFC
  - 学习笔记
  - 课件
---

# 08 表格、表单与 BFC

本页按 PPT 原页顺序编排，完整保留课件文字、标题层级、列表、表格与 6 张配图。

<!-- more -->

<!-- PPT 第 1 页 -->

## 表格表单BFC

<!-- PPT 第 2 页 -->

1. 表格相关的
1. 表单相关的
1. BFC概念和应用

<!-- PPT 第 3 页 -->

1. **表格相关的**
1. 表单相关的
1. BFC概念和应用

<!-- PPT 第 4 页 -->

## HTML常用标签

数据表格的创建

![第 4 页配图 1](./images/08-tables-forms-bfc/p04_img1.png)

<!-- 课上代码示例开始 -->

**代码示例：01创建表格**（来源：`2课上代码/date0802表格和表单/01创建表格.html`）

```html
  <table width="300" height="200" border="5" bordercolor="blue" align="center" valign="bottom" cellspacing="20" cellpadding="30">
    <tr>
      <td>1111s删掉就电视剧弗兰克第三方加快速度</td>
      <td>2</td>
    </tr>
    <tr>
      <td>3</td>
      <td>4</td>
    </tr>
  </table>
<!-- 宽度  高度 边框 边框颜色  水平对齐 垂直对齐 背景颜色都可以 -->
<!-- table支持的比较多,但是valign不支持 -->
<!-- tr支持的相对比较多,但是width border  bordercolor不行 -->
<!-- td支持的相对比较多,但是border  bordercolor不行 -->
  <table width="300" height="200" border="2" bgcolor="pink">
    <tr width="300" height="200" border="2" bordercolor="blue" align="center" valign="bottom" bgcolor="green">
      <td>1</td>
      <td>2</td>
    </tr>
    <tr>
      <td>3</td>
      <td>4</td>
    </tr>
  </table>
  <br>
  <!-- 表格即使设置了width和height,默认也是固定不了的,后面结合css属性可以固定宽度,但是高度还是固定不了 -->
  <table width="300" height="200" border="2" bgcolor="pink">
    <tr>
      <td width="50" height="50" border="5" bordercolor="green" align="center" valign="bottom" bgcolor="skyblue">11111111wenb文件了框架都是</td>
      <td>2</td>
    </tr>
    <tr>
      <td>3</td>
      <td>4</td>
    </tr>
  </table>

<br>
<!-- 需求:想要1和2进行合并,叫做合并列,合并了2列 -->
  <table width="300" height="300" border="3">
    <tr>
      <td colspan="2">1</td>
      <!-- <td>2</td> -->
    </tr>
    <tr>
      <td>3</td>
      <td>4</td>
    </tr>
  </table>
<br>
  <!-- 需求:想要1和3进行合并,叫做合并行,合并了2行 -->
  <table width="300" height="300" border="3">
    <tr>
      <td rowspan="2">1</td>
      <td>2</td>
    </tr>
    <tr>
      <!-- <td>3</td> -->
      <td>4</td>
    </tr>
  </table>
```

**代码示例：02简历表格**（来源：`2课上代码/date0802表格和表单/02简历表格.html`）

```html
<style>
  table{
    table-layout: fixed;
  }
</style>
<table width="800" height="400" border="2" cellspacing="0">
  <tr align="center">
    <td colspan="7">个人简历</td>
    <!-- <td>2</td>
    <td>3</td>
    <td>4</td>
    <td>5</td>
    <td>6</td>
    <td>7</td> -->
  </tr>
  <tr align="center">
    <td>姓名</td>
    <td></td>
    <td>性别</td>
    <td></td>
    <td>年龄</td>
    <td></td>
    <td rowspan="4" width="100"></td>
  </tr>
  <tr align="center">
    <td>学历</td>
    <td></td>
    <td>籍贯</td>
    <td colspan="3"></td>
    <!-- <td>5</td>
    <td>6</td> -->
    <!-- <td>7</td> -->
  </tr>
  <tr align="center">
    <td>电话</td>
    <td></td>
    <td>政治面貌</td>
    <td colspan="3">4</td>
    <!-- <td>5</td>
    <td>6</td> -->
    <!-- <td>7</td> -->
  </tr>
  <tr align="center">
    <td>毕业院校</td>
    <td colspan="5">2</td>
    <!-- <td>3</td>
    <td>4</td>
    <td>5</td>
    <td>6</td> -->
    <!-- <td>7</td> -->
  </tr>
  <tr align="center">
    <td>求职意向</td>
    <td colspan="6">2</td>
    <!-- <td>3</td>
    <td>4</td>
    <td>5</td>
    <td>6</td>
    <td>7</td> -->
  </tr>
</table>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 5 页 -->

## HTML常用标签

数据表格的创建

![第 5 页配图 1](./images/08-tables-forms-bfc/p05_img1.png)

<!-- 课上代码示例开始 -->

**代码示例：03表格补充**（来源：`2课上代码/date0802表格和表单/03表格补充.html`）

```html
<style>
  thead{
    border-bottom: 3px solid black;
  }
  tfoot{
    border-top: 5px solid gray;
  }
  .line2{
    border-left: 5px solid black;
    border-right: 10px solid skyblue;
  }
</style>

<!-- 打一个8行8列 -->
<!-- table>tr*8>td*8 -->
<!-- table>tr*8>td{12}*8 -->
<!-- table>tr*8>td{$}*18  -->
<!-- $是从1开始的数列  {里面书写内容} -->
<!-- div+p -->
<!-- div>ul>li+p -->
<!-- div.box -->
<!-- div.box>p{问问吧$}*9 -->

<table width="800" height="400" rules="groups">
  <!-- 表格标题 -->
  <caption>这个一个表格,在整个表格外面添加的标题</caption>
  <!-- 列分组之colgroup 表示把单元格分成了4组,第1组是1列,第2组是3列 第3组是2 最后一组是2列 -->
  <colgroup span="1" bgcolor="green"></colgroup>
  <colgroup span="3" bgcolor="red" class="line2"></colgroup>
  <colgroup span="2" bgcolor="deeppink"></colgroup>
  <colgroup span="2" bgcolor="blue"></colgroup>
  <!-- 列分组之col 表示把单元格分成了4组,第1组是1列,第2组是3列 第3组是2 最后一组是2列 -->
  <!-- <col span="1" bgcolor="green">
  <col span="3" bgcolor="red">
  <col span="2" bgcolor="deeppink">
  <col span="2" bgcolor="blue">  -->
  <thead>
    <tr>
      <th>th是存放在tr里面的,跟td一个道理</th>
      <th>2</th>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
  </thead>

  <tbody >
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
    <tr>
      <td>1</td>
      <td>2</td>
      <td>3</td>
      <td>4</td>
      <td>5</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
    </tr>
  </tfoot>
</table>
```

**代码示例：04表格分组案例**（来源：`2课上代码/date0802表格和表单/04表格分组案例.html`）

```html
<style>
  caption {
    background: skyblue;
    color: white;
  }
  .line2{
    background-color: blue;
    border-left: 4px solid white;
    border-right: 8px solid white;
  }
  .line1{
    background-color: pink;
    width: 100px;
  }
</style>

<!-- table>tr*5>td{$}*4 -->
<table rules="groups">
  <caption>通讯录</caption>
  <colgroup class="line1"></colgroup>
  <colgroup span="2" class="line2"></colgroup>
  <colgroup class="line1"></colgroup>
  <thead>
    <tr>
      <th>姓名</th>
      <th>电话</th>
      <th>邮编</th>
      <th>传真</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>JIm</td>
      <td>289080989</td>
      <td>JIM</td>
      <td>4Beijing</td>
    </tr>
    <tr>
      <td>JIm</td>
      <td>289080989</td>
      <td>JIM</td>
      <td>4Beijing</td>
    </tr>
    <tr>
      <td>JIm</td>
      <td>289080989</td>
      <td>JIM</td>
      <td>4Beijing</td>
    </tr>
    <tr>
      <td>JIm</td>
      <td>289080989</td>
      <td>JIM</td>
      <td>4Beijing</td>
    </tr>
  </tbody>
</table>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 6 页 -->

## HTML常用标签

表格相关属性：

1. 宽度 width
1. 高度 height
1. 边框 border
1. 边框颜色 bordercolor
1. 背景颜色 bgcolor
1. 文字水平对齐 align=“left或right或center”
1. 文字垂直对齐 valign=“top或middle或bottom";
1. cellspacing="单元格与单元格之间的间距“ 必须给table
1. cellpadding="单元格与内容之间的空隙" 必须给table

10、合并单元格属性：

colspan=“所要合并的单元格的列数”**合并列**;必须给td

rowspan=“所要合并单元格的行数”**合并行**; 必须给td

合并之后需要把多余的单元格删除

<!-- 课上代码示例开始 -->

**代码示例：05表格自带的display值**（来源：`2课上代码/date0802表格和表单/05表格自带的display值.html`）

```html
  <table>
    <caption></caption>
    <thead></thead>
    <tbody></tbody>
    <tfoot></tfoot>
    <col>
    <colgroup></colgroup>
    <tr>
      <td>1</td>
      <th>2</th>
    </tr>
  </table>

<!--
  display有18个左右
    display:none;  隐藏
    display:block; 转换为块元素
    display:inline; 转换为行内元素
    display:inline-block; 转换为行内块元素
    display:list-item;  li标签默认的值

    display:table;  table标签默认的值
    display:table-cell;  tr和th标签默认的值
    display:table-caption;  caption标签默认的值
    display:table-column; col标签默认的值
    display:table-column-group; colgroup标签默认的值
    display:table-row;  tr标签默认的值
    display:table-row-group;  tbody标签默认的值
    display:table-header-group; thead标签默认的值
    display:table-footer-group; tfoot标签默认的值

    CSS3的弹性盒子
      display:flex
      display:inline-flex
      display:-webkit-box; 旧版弹性盒子
    CSS3的网格布局
      display:inline-grid
      display:grid
 -->
```

**代码示例：06表格相关的css属性**（来源：`2课上代码/date0802表格和表单/06表格相关的css属性.html`）

```html
<style>
  *{
    margin: 0;
    padding: 0;
  }
  table{
    width: 500px;
    height: 300px;
    border: 3px solid blue;
    /* 清除单元格和单元格之间间距 */
    /* border-spacing: 20px; */
    /* 合并相邻单元格的边框 */
    /* border-collapse: collapse; */
    /* 单元格内容为空的时候隐藏 */
    /* empty-cells: hide; */
    /* 固定单元格的宽度 */
    table-layout: fixed;
  }
  td{
    border: 1px solid red;
  }
</style>
<table>
  <tr>
    <td>1111</td>
    <td></td>
    <td>胜多负少的3胜多负少的3胜多负少的3</td>
    <td>4</td>
    <td>5水电费</td>
  </tr>
  <tr>
    <td>1</td>
    <td>2</td>
    <td></td>
    <td>4</td>
    <td>5</td>
  </tr>
  <tr>
    <td>1</td>
    <td>2</td>
    <td>3</td>
    <td></td>
    <td>5</td>
  </tr>
  <tr>
    <td>1</td>
    <td>2</td>
    <td>3</td>
    <td>4</td>
    <td>5</td>
  </tr>
  <tr>
    <td>1</td>
    <td>2</td>
    <td>3</td>
    <td>4</td>
    <td>5</td>
  </tr>
</table>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 7 页 -->

## 表格合并列

### Colspan=“所要合并的单元格的列数” 必须给td。

![第 7 页配图 1](./images/08-tables-forms-bfc/p07_img1.png)

![第 7 页配图 2](./images/08-tables-forms-bfc/p07_img2.png)

### Colspan=“2”

<!-- 课上代码示例开始 -->

**代码示例：07日历表格案例**（来源：`2课上代码/date0802表格和表单/07日历表格案例.html`）

```html
<!-- 示例：07日历表格案例 -->
<style>
  table{
    width: 300px;
    height: 300px;
    border: 5px solid gray;
    padding: 20px;
    empty-cells: hide;
  }
  td{
    background-color: skyblue;
  }
</style>
<table>
  <tr>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
  </tr>
  <tr>
    <td>&nbsp;</td>
    <td></td>
    <td>&nbsp;</td>
  </tr>
  <tr>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
  </tr>
</table>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 8 页 -->

## 表格合并行

### Rowspan=“所要合并的单元格的行数” 必须给td。

![第 8 页配图 1](./images/08-tables-forms-bfc/p08_img1.png)

![第 8 页配图 2](./images/08-tables-forms-bfc/p08_img2.png)

### Rowspan=“5”

<!-- 课上代码示例开始 -->

**代码示例：08宫字格**（来源：`2课上代码/date0802表格和表单/08宫字格.html`）

```html
<style>
  /* table{
    width: 300px;
    height: 100px;
    border-spacing: 20px;
  }
  td{
    border: 1px solid gray;
  } */

  /* table{
    width: 300px;
    height: 100px;
    border-spacing: 0px;
  }
  td{
    border-bottom: 1px solid gray;
  } */

  table{
    width: 300px;
    height: 100px;
    border-spacing: 0px;
    border-collapse: collapse;
  }
  td{
    border: 1px solid gray;
  }

</style>
<table>
  <tr>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
  </tr>
  <tr>
    <td>&nbsp;</td>
    <td></td>
    <td>&nbsp;</td>
  </tr>
  <tr>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
    <td>&nbsp;</td>
  </tr>
</table>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 9 页 -->

| 表格相关的HTML标签和属性 |  |  |  |
| --- | --- | --- | --- |
| 个数 | 用法 | 意义 | 说明 |
| 1 | 表格标题 | `<caption>`标题内容`</caption>` |  |
| 2 | 表格列分组 | `<colgroup span="数字">``</colgroup>` `<col span="数字" />` 如果用rules添加组分割线的话，列分组必须用colgroup | col和colgroup元素会根据从左到右的顺序依次对数据表格进行分组 span属性显示指定相邻几列组成一组，span属性值默认为1 |
| 3 | 表格行分组 | `<thead>``</thead>` 表头 `<tbody>``</tbody>` 表体 `<tfoot>``</tfoot>` 表尾 |  |
| 4 | 添加组分隔线 | rules="groups/rows/cols/all/none" | 必须给table标签添加属性 |

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 10 页 -->

| 表格相关的CSS属性 |  |  |  |
| --- | --- | --- | --- |
| 个数 | 用法 | 意义 | 说明 |
| 1 | border-spacing:20px; | 单元格间距 | 单元格间距(该属性必须给table添加) 表示单元格边框之间的距离， 不可取负值 |
| 2 | border-collapse:separate/collapse; | 合并相邻单元格边框 | 合并相邻单元格边框 (该属性必须给table添加) separate(边框分开)默认值； collapse(边框合并) |
| 3 | empty-cells:show/hide; | 无内容时单元格的设置 | 定义当单元格无内容时，是否显示该单元格的边框区域；show：显示 ；hide：隐藏； |
| 4 | table-layout:auto/fixed; | 是否固定单元格的宽度 | fixed：固定宽，没有定义时则宽度会平均分配，高度则会随内容变化 |

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 11 页 -->

1. 表格相关的
1. **表单相关的**
1. BFC概念和应用

<!-- PPT 第 12 页 -->

## 表单内容回顾

回顾：

表单的作用：用来收集用户的信息的;

表单的组成：

1. 表单域： `<form name="" method="get/post" action="">``</form>`
1. 表单控件 ： `<input type="text" value=""/>`
1. 提示信息

<!-- 课上代码示例开始 -->

**代码示例：010表单相关的type属性值**（来源：`2课上代码/date0802表格和表单/010表单相关的type属性值.html`）

```html
<form>
  <!-- multiple 多文件上传 -->
  上传文件: <input type="file" multiple name="wj">
  <br>
  隐藏输入框:  <input type="hidden">
  <br>
  单选框:
  性别:
  <input type="radio" name="sex" value="男">男
  <input type="radio" name="sex"  checked value="女">女
  <br>
  婚姻状态:
  <input type="radio" name="marry" checked value="未婚">未婚
  <input type="radio" name="marry" value="已婚">已婚
  <input type="radio" name="marry" value="离异">离异
  <br>
  多选框
  爱好:
  <input type="checkbox" name="like" value="吃饭">吃饭
  <input type="checkbox" name="like" value="睡觉" checked>睡觉
  <input type="checkbox" name="like" value="打游戏" disabled>打游戏
  <input type="checkbox" name="like" value="敲代码">敲代码
  <br>
  <button>提交</button>
</form>
```

**代码示例：011UI状态伪类选择器**（来源：`2课上代码/date0802表格和表单/011UI状态伪类选择器.html`）

```html
  <style>
    /* 修改可以用的表单元素的样式 */
    input:enabled{
      width: 100px;
      height: 50px;
    }
    input:disabled{
      width: 200px;
      height: 100px;
    }
    /* 主要是给单选和多选按钮的 */
    input:checked{
      width: 300px;
      height: 300px;
    }
  </style>
  <form>
    文本框<input type="text">
    <br>
    密码框<input type="password" disabled>
    <br>
    单选按钮
    <input type="radio" name="sex" disabled>男
    <input type="radio" name="sex">女
    <input type="radio" name="sex">女
    <br>
    多选按钮
    <input type="checkbox">吃饭
    <input type="checkbox">睡觉
    <input type="checkbox">敲代码
  </form>
<!--
  CSS3新选择器  UI状态伪类,主要就是修饰按钮的样式的
  :enabled{}  修改表单可以用的样式
  :disabled{}  修改表单不可以用的样式
  :checked{}  修改选中之后的样式

  以上伪类选择器主要用于表单,其他标签不可以用,权重是0010
 -->
```

**代码示例：012按钮的样式**（来源：`2课上代码/date0802表格和表单/012按钮的样式.html`）

```html
<style>
  /* 默认的时候单选和多选按钮的样式只能修改宽高,其他的不行,所以得先把默认的样式给清除掉,然后再添加新的 */
  /* input{
    清除按钮自己带的样式
    appearance: none;
    width: 20px;
    height: 20px;
    border: 2px solid blue;
    background-color: yellow;
  }
  input:checked{
    border: 2px solid red;
    background-color: black;
  } */

  .cb{
    appearance: none;
    width: 64px;
    height: 64px;
    background: #2d2d2d;
  }
  .cb:hover{
    border: 2px solid #ef6b13;
  }
  .cb:checked{
    background: url(icon.png) no-repeat center center;
  }

  .iPhone{
    appearance: none;
    width: 100px;
    height: 40px;
    background: gray;
  }
  .iPhone::before{
    content: "";
    width: 40px;
    height: 40px;
    display: block;
    background-color: red;
  }
  .iPhone:checked{
    background: green;
  }
  /* 点击上多选按钮的时候,让红色块添加一个外左间距 */
  .iPhone:checked::before{
    margin-left: 60px;
  }


</style>
<form>
  苹果的开关按钮
  <input type="checkbox" class="iPhone">
  <br>
  小米的按钮
  <input type="checkbox" class="cb">已经同意该协议
  <!-- 单选按钮
  <input type="radio" name="sex" disabled>男
  <input type="radio" name="sex">女
  <input type="radio" name="sex">女
  <br>
  多选按钮
  <input type="checkbox">吃饭
  <input type="checkbox">睡觉
  <input type="checkbox">敲代码 -->
</form>
```

**代码示例：013按钮的样式修改**（来源：`2课上代码/date0802表格和表单/013按钮的样式修改.html`）

```html
<style>
  /* 通过label和input的绑定修改label的样式,用户看到的是label的样式,实际input已经隐藏了 */
  label{
    width: 50px;
    height: 50px;
    border: 2px solid red;
    display: block;
    background-color: yellow;
  }
  /* 点击按钮的时候让后面的兄弟label变样式 */
  .cb:checked+label{
    border: 2px solid black;
    background-color: green;
  }
  .cb{
    display: none;
  }
</style>
<form>
  <!-- input按钮配合label使用 -->
  <input type="checkbox" id="aa" class="cb">
  <label for="aa"></label>
</form>
```

**代码示例：09表单相关的标签**（来源：`2课上代码/date0802表格和表单/09表单相关的标签.html`）

```html
<style>
  /* *{
    margin: 0;
    padding: 0;
  } */

  fieldset{
    /* border: 3px solid red; */
    border: 0px;
    border-top: 3px solid red;
  }
  .le1{
    background-color: blue;
    width: 200px;
    height: 50px;
    text-align: center;
    line-height: 50px;
  }
  .le2{
    background-color: blue;
    padding: 20px 100px;
  }

  textarea{
    resize: none;
    /* 取消文本域自己可以缩放的效果 */
    outline: none;
    /* width: 300px;
    height: 100px; */
  }
</style>
<!-- 表单字段级 -->
<form>
  <!-- <fieldset>
    <fieldset></fieldset>
  </fieldset> -->
  <fieldset>
    <legend class="le1">字段级标题</legend>
    <fieldset>
      <legend class="le2">第三方</legend>
    </fieldset>
  </fieldset>

  <!-- 提示信息的标签 -->
  <input type="text" id="tt"><label for="tt">您的账户有问题</label>
  <br>
  <input type="password" id="pw"><label for="pw">您的密码错误</label>

  <br>
  <!-- 下拉菜单 -->
  选择您所在的城市
  <select name="city">
    <option>贵阳</option>
    <option>上海</option>
    <option>重庆</option>
    <option>成都</option>
  </select>
  <br>

  <!-- 文本域 -->
  <textarea name="con" rows="5" cols="30"></textarea>
  <br>
  <button>提交</button>
</form>
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 13 页 -->

| 表单相关的 |  |  |
| --- | --- | --- |
| 个数 | 标签和属性 | 说明 |
| 1 | `<fieldset>``</fieldset>` | fieldset表单字段集，相当于一个方框，fieldset元素可以嵌套，在其内部可以在设置多个fieldset对象 |
| 2 | `<legend>``</legend>` | 字段级标题 |
| 3 | `<label for="box">``</label>` | label 提示信息标签 for="绑定控件id名" |
| 4 | `<input type="file"/>` | 上传文件框 multiple="multiple" multiple属性可实现多选 |
| 5 | `<input type="hidden"/>` | 隐藏字段对于用户来说通常是不可见的，通常会存储一个默认值，通过js来修改 |
| 6 | `<input type="radio" name=”sex”/>` | type="radio"单选按钮 单选按钮里的name属性必须写，同一组单选按钮的name属性值必须一样。 |

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 14 页 -->

| 表单相关的 |  |  |
| --- | --- | --- |
| 个数 | 标签和属性 | 说明 |
| 7 | `<input type="checkbox" name="like" disabled="disabled" checked="checked"/>` | type="checkbox" 多选按钮 name可加可不加 checked="checked"(选中) disabled="disabled"禁用 |
| 8 | `<select>` `<option>`北京`</option>` `<option>`上海`</option>` `</select>` | 下拉菜单 |
| 9 | `<textarea cols="40" rows="5">`文本域`</textarea>` | 文本域 cols="字符宽度" rows="行数" |

*北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 15 页 -->

1. 表格相关的
1. 表单相关的
1. **BFC概念和应用**

<!-- PPT 第 16 页 -->

## BFC的概念

BFC 即 Block Formatting Contexts (块级格式化上下文)，通俗一点来讲，可以把 BFC 理解为一个封闭的大箱子，箱子内部的元素无论如何翻江倒海，都不会影响到外部。

<!-- 课上代码示例开始 -->

**代码示例：02BFC的概念**（来源：`2课上代码/date0803BFC和浏览器兼容和精灵图/02BFC的概念.html`）

```html
<!--
  BFC就是一个综艺节目就是乘风破浪的姐姐
    BFC想要成为的前提条件得是块元素
      想要成功进去到BFC里面,还需要一些其他条件
      1:添加浮动,除了none这个值
      2:可以添加overflow,除了visible这个值
      3:display的属性值是inline-block  table-cell  table-caption flex  inline-flex
      4:position的值是绝对或者是固定才可以
      5: html本身就是一个BFC



  乘风破浪的姐姐
    前提条件是得是一个姐姐(30+)
          还得是明星
          还得是德才兼备的明星
          还得是自带一些热度的
          还的有.....
    参与到这个节目之后
      好处
        再次有新的流量
        有新的代言
        有一些新的其他收入
        ....
      坏处
        也会暴露一些缺点
        ...

 -->
```

**代码示例：03BFC的特性1**（来源：`2课上代码/date0803BFC和浏览器兼容和精灵图/03BFC的特性1.html`）

```html
  <style>
    *{
      margin: 0;
      padding: 0;
    }
    .box1{
      width: 200px;
      height: 100px;
      background: yellow;
      margin-bottom: 50px;
    }
    .box2{
      width: 300px;
      height: 50px;
      background: blue;
      margin-top: 30px;
    }
    .fuqin{
      /* overflow: hidden; */
      /* float: left; */
      /* display: inline-block; */
      position: absolute;
    }
  </style>
  <div class="box1">1</div>
  <div class="fuqin">
    <div class="box2">2</div>
  </div>

<!--
  Box垂直方向的距离由margin决定，属于同一个BFC的两个相邻box的margin会发生重叠（应用：防止marin重叠）
  从目前的代码来看,2个并列的div上下间距重叠了,原因是因为2个div都在html里面,而此时的结构中html是BFC,在BFC中有一个特点,属于同一个BFC的两个相邻box的margin会发生重叠,此时的box1和box2刚好都是属于html这个BFC,所以会发现重叠

  解决方法:让box1和box2在不同的BFC里面就不会发生重叠
    代码操作,给下面的添加一个父元素且添加overflow:hidden;
    原因是因为 此时box1属于html里面,html是一个bfc,box2属于fuqin里面,fuqin添加了overflow:hidden,成为了bfc
    也就是box1和box2此时处于不同的bfc里面,所以就不会发生重叠


    块元素是仅能参与考核而已,但是块元素不一定就是BFC,得看当前块元素的css代码
 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 17 页 -->

## BFC的触发条件

1. 根元素 html默认就是一个BFC
1. float的值不为none 单纯的div不是BFC，如果添加了浮动就是BFC
1. overflow的值不为visible 单纯的div不是BFC，如果添加了overflow：hidden等就是BFC
1. display的值为 inline-block/ table-cell/ table-caption/ flex/ inline-flex
1. position的值为absolute或fixed

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*

<!-- PPT 第 18 页 -->

## BFC的特性及应用

1. Box垂直方向的距离由margin决定，属于同一个BFC的两个相邻box的margin会发生重叠（应用：防止marin重叠）
1. BFC的区域不会与float box发生重叠（应用：自适应两栏布局）
1. 计算BFC的高度时，浮动元素也参与计算（应用：清除内部浮动）

<!-- 课上代码示例开始 -->

**代码示例：04BFC的特性2**（来源：`2课上代码/date0803BFC和浏览器兼容和精灵图/04BFC的特性2.html`）

```html
  <style>
    *{
      margin: 0;
      padding: 0;
    }
    .box1{
      width: 100px;
      height: 100px;
      background-color: red;
      float: left;
    }
    .box2{
      width: 300px;
      height: 300px;
      background: blue;
      /* float: left; */
      /* overflow: hidden; */
      /* display: inline-block; */
      display: flex;
      /* position: absolute; */
    }
  </style>
  <div class="box1">1</div>
  <div class="box2">2</div>
<!--
  BFC的区域不会与float box发生重叠
  在盒子1添加了浮动,盒子2没有添加浮动的时候,盒子1飘起来不占位,下面的盒子2会上去,此时的1和2发生了重叠
  但是当给盒子添加了浮动之后,1和2就不重叠了,原因是因为盒子1是浮动盒子,盒子2此时就是BFC, BFC的区域不会与float box发生重叠
  以上原理解释了为啥多个盒子同时浮动之后会横着排列
  同时可以应用该原理书写左右不重叠的2栏布局,后台管理系统刚好用的就是2栏布局

 -->
```

**代码示例：07BFC的特性3**（来源：`2课上代码/date0803BFC和浏览器兼容和精灵图/07BFC的特性3.html`）

```html
  <style>
    *{
      margin: 0;
      padding: 0;
    }
    ul{
      border: 2px solid blue;
      overflow: hidden;
      /* overflow: auto; */
      /* overflow: scroll; */
      /* float: left; */
      /* display: inline-block; */
      /* display: flex; */
      /* display: inline-flex; */
      /* position: absolute; */
      /* position: fixed; */
      /* display: table-caption; */
      /* display: table-cell; */
    }
    li{
      list-style: none;
      float: left;
      height: 100px;
      background-color: pink;
    }
  </style>
  <ul>
    <li>无序列表</li>
    <li>无序列表</li>
    <li>无序列表</li>
  </ul>
<!--
  计算BFC的高度时，浮动元素也参与计算（应用：清除内部浮动）
  给ul添加了overflow:hidden之后,ul就变成了BFC,在计算BFC的高度时，浮动元素也参与计算

 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 19 页 -->

## BFC的特性

4、BFC内部的Box会在垂直方向，一个接一个的放置。

5、每个元素的margin box的左边会与包含块border box的左边相接触（对于从左到右的格式化，否则相反），即使存在浮动也会如此。

6、BFC就是页面上的一个独立容器，容器里面的元素不会影响到外面的元素

<!-- 课上代码示例开始 -->

**代码示例：01作业**（来源：`2课上代码/date0803BFC和浏览器兼容和精灵图/01作业.html`）

```html
<!-- 示例：01作业 -->
<style>
  *{
    margin: 0;
    padding: 0;
  }
  fieldset{
    width: 400px;
    margin: 30px;
    border: 0px;
    border-top: 2px solid green;
  }
  legend{
    margin-left: 10px;
    font-size: 14px;
  }
  p{
    overflow: hidden;
    margin-top: 5px;
    margin-bottom: 8px;
  }
  .rl{
    appearance: none;
    width: 30px;
    height: 30px;
    border: 1px solid blue;
    float: left;
  }
  p span{
    float: left;
    line-height: 30px;
  }
  .srl1{
    margin-left: 20px;
  }
  .srl2{
    margin-left: 40px;
  }
</style>
<form>
 <fieldset>
  <legend>你喜欢这个表单吗?</legend>
  <p>
    <span class="srl1"><input type="radio" name="like" class="rl">喜欢</span>
    <span class="srl2"><input type="radio" name="like" class="rl">不喜欢</span>
  </p>
 </fieldset>
 <fieldset>
  <legend>你喜欢什么运动吗?</legend>
  <p>
    <span class="srl1"><input type="checkbox" name="like" class="rl">喜欢</span>
    <span class="srl2"><input type="checkbox" name="like" class="rl">不喜欢</span>
  </p>
 </fieldset>
</form>
```

**代码示例：08BFC的特性5**（来源：`2课上代码/date0803BFC和浏览器兼容和精灵图/08BFC的特性5.html`）

```html
  <style>
    *{
      margin: 0;
      padding: 0;
    }
    div{
      position: relative;
      width: 200px;
      height: 200px;
      background-color: yellow;
      border-right: 5px solid green;
      float: right;
    }
    p{
      position: absolute;
      background-color: blue;
      width: 100px;
      height: 100px;
      margin-right: 20px;
      right: 0px;
      float: right;
    }
  </style>
  <div>
    <p>段落</p>
  </div>
<!--
  5、每个元素的margin box的左边会与包含块border box的左边相接触（对于从左到右的格式化，否则相反），即使存在浮动也会如此。

 -->
```

<!-- 课上代码示例结束 -->

*Qian Feng Education · 北京千锋互联科技有限公司 · Qian Feng Education*
<!-- PPT 第 20 页 -->

## 谢谢您的观看
