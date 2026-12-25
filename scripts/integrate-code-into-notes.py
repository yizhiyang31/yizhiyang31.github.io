#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Integrate 2课上代码 teaching examples into the PPT-derived Markdown notes."""

import os
import re

ROOT = r"E:\yizhiyang\yizhiyang31.github.io"
CODE_DIR = os.path.join(ROOT, "2课上代码")
NOTES_DIR = os.path.join(ROOT, "docs", "posts", "frontend", "html-css-ppt")
CODE_ROOT_LABEL = "2课上代码"

# Ordered rules: (note filename, PPT page, [relative path or directory prefix])
# The first matching rule assigns a code file; every code file must be matched once.
RULES = [
    # ---------- 01 HTML 基础 ----------
    ("01HTML基础.md", 9, [
        "date0727页面书写/02页面开发的流程.html",
        "date0719HTML基础/06案例前端开发.html",
    ]),
    ("01HTML基础.md", 21, [
        "date0719HTML基础/01认识基本结构.html",
        "date0719HTML基础/02利用插件修改注释的颜色.html",
        "date0719HTML基础/03语法.html",
    ]),
    ("01HTML基础.md", 23, [
        "date0719HTML基础/04段落和标题.html",
        "date0719HTML基础/05加粗倾斜删除上下标水平线和强制换行.html",
        "date0719HTML基础/07文本修饰案例.html",
        "date0720HTML标签和CSS基础/08综合案例.html",
    ]),
    ("01HTML基础.md", 24, [
        "date0719HTML基础/08无序列表.html",
        "date0719HTML基础/09有序列表.html",
        "date0719HTML基础/010自定义列表.html",
        "date0720HTML标签和CSS基础/01作业.html",
    ]),
    ("01HTML基础.md", 25, [
        "date0720HTML标签和CSS基础/02图片.html",
        "date0720HTML标签和CSS基础/04图片的补充.html",
    ]),
    ("01HTML基础.md", 27, [
        "date0720HTML标签和CSS基础/03图片引入之相对路径.html",
        "date0720HTML标签和CSS基础/H52201-A班/",
        "date0720HTML标签和CSS基础/咨询室/",
        "date0727页面书写/01路径的细节.html",
    ]),
    ("01HTML基础.md", 28, [
        "date0720HTML标签和CSS基础/05超链接跳转.html",
    ]),
    ("01HTML基础.md", 29, [
        "date0720HTML标签和CSS基础/06div和span.html",
        "date0727页面书写/扣丁课堂/index.html",
        "date0727页面书写/扣丁课堂/index.css",
    ]),
    ("01HTML基础.md", 31, [
        "date0720HTML标签和CSS基础/07特殊字符.html",
    ]),

    # ---------- 02 表单和 CSS 基础 ----------
    ("02表单和CSS基础.md", 4, [
        "date0720HTML标签和CSS基础/09表单收集数据.html",
    ]),
    ("02表单和CSS基础.md", 8, [
        "date0720HTML标签和CSS基础/010css的引入之行内样式.html",
        "date0720HTML标签和CSS基础/014出塞案例.html",
    ]),
    ("02表单和CSS基础.md", 9, [
        "date0720HTML标签和CSS基础/011css的引入方式之内部样式.html",
        "date0720HTML标签和CSS基础/015简介案例.html",
    ]),
    ("02表单和CSS基础.md", 12, [
        "date0720HTML标签和CSS基础/012css的引入方式之外部样式.html",
        "date0720HTML标签和CSS基础/demo.css",
    ]),
    ("02表单和CSS基础.md", 16, [
        "date0721CSS选择器和属性/01作业.html",
        "date0721CSS选择器和属性/02class选择器.html",
        "date0721CSS选择器和属性/03id选择器.html",
        "date0721CSS选择器和属性/04通配符.html",
        "date0721CSS选择器和属性/05群组选择器.html",
        "date0721CSS选择器和属性/06案例1.html",
        "date0721CSS选择器和属性/07案例2.html",
        "date0721CSS选择器和属性/08案例3.html",
    ]),
    ("02表单和CSS基础.md", 18, [
        "date0721CSS选择器和属性/09后代选择器.html",
        "date0721CSS选择器和属性/010案例4.html",
        "date0721CSS选择器和属性/011相邻兄弟和通用兄弟选择器.html",
        "date0721CSS选择器和属性/012案例5.html",
    ]),
    ("02表单和CSS基础.md", 19, [
        "date0720HTML标签和CSS基础/013样式表的优先级.html",
    ]),
    ("02表单和CSS基础.md", 20, [
        "date0726综合案例书写/02权重.html",
    ]),

    # ---------- 03 盒子模型和浮动 ----------
    ("03盒子模型和浮动.md", 3, [
        "date0721CSS选择器和属性/013浮动.html",
    ]),
    ("03盒子模型和浮动.md", 15, [
        "date0722CSS清除浮动和盒子模型/01清除浮动.html",
        "date0722CSS清除浮动和盒子模型/02聊天案例.html",
    ]),
    ("03盒子模型和浮动.md", 17, [
        "date0722CSS清除浮动和盒子模型/03盒子模型.html",
        "date0722CSS清除浮动和盒子模型/04内间距.html",
        "date0722CSS清除浮动和盒子模型/06案例色块搭建.html",
        "date0722CSS清除浮动和盒子模型/07扣丁色块完整搭建.html",
        "date0722CSS清除浮动和盒子模型/扣丁.css",
    ]),
    ("03盒子模型和浮动.md", 21, [
        "date0722CSS清除浮动和盒子模型/05外间距.html",
        "date0722CSS清除浮动和盒子模型/08margin的上下重叠问题.html",
    ]),
    ("03盒子模型和浮动.md", 30, [
        "date0722CSS清除浮动和盒子模型/09边框属性.html",
    ]),
    ("03盒子模型和浮动.md", 32, [
        "date0725CSS怪异盒子和文本背景相关属性/01怪异盒子.html",
    ]),

    # ---------- 04 核心属性 ----------
    ("04核心属性.md", 3, [
        "date0725CSS怪异盒子和文本背景相关属性/02文本相关的属性.html",
        "date0725CSS怪异盒子和文本背景相关属性/文本相关.css",
    ]),
    ("04核心属性.md", 4, [
        "date0725CSS怪异盒子和文本背景相关属性/03文本相关的属性.html",
        "date0725CSS怪异盒子和文本背景相关属性/文本相关的.css",
    ]),
    ("04核心属性.md", 5, [
        "date0725CSS怪异盒子和文本背景相关属性/04千锋简介.html",
        "date0725CSS怪异盒子和文本背景相关属性/05健康页面案例.html",
        "date0725CSS怪异盒子和文本背景相关属性/06红英案例.html",
    ]),
    ("04核心属性.md", 7, [
        "date0725CSS怪异盒子和文本背景相关属性/08背景相关的属性.html",
        "date0725CSS怪异盒子和文本背景相关属性/09背景图的依附设置.html",
        "date0726综合案例书写/03视觉差案例.html",
        "date0726综合案例书写/04列表和背景图案例.html",
        "date0726综合案例书写/05片库.html",
    ]),
    ("04核心属性.md", 9, [
        "date0725CSS怪异盒子和文本背景相关属性/07列表相关属性.html",
    ]),
    ("04核心属性.md", 10, [
        "date0726综合案例书写/01CSS的继承.html",
    ]),

    # ---------- 05 元素类型和文本溢出 ----------
    ("05元素类型和文本溢出.md", 4, [
        "date0728文本溢出和元素类型/01单行文本溢出显示省略号.html",
        "date0728文本溢出和元素类型/04显示省略号的属性.html",
        "date0728文本溢出和元素类型/05多行文本溢出显示省略号.html",
    ]),
    ("05元素类型和文本溢出.md", 5, [
        "date0728文本溢出和元素类型/02溢出属性.html",
        "date0728文本溢出和元素类型/03空白空间的处理.html",
        "date0728文本溢出和元素类型/09隐藏.html",
    ]),
    ("05元素类型和文本溢出.md", 7, [
        "date0728文本溢出和元素类型/06元素类型的判断.html",
        "date0728文本溢出和元素类型/07元素类型各自的注意点.html",
    ]),
    ("05元素类型和文本溢出.md", 9, [
        "date0728文本溢出和元素类型/08元素类型的转换属性.html",
        "date0728文本溢出和元素类型/013水平居中.html",
        "date0728文本溢出和元素类型/014分页效果.html",
    ]),
    ("05元素类型和文本溢出.md", 10, [
        "date0728文本溢出和元素类型/010动态伪类选择器.html",
        "date0728文本溢出和元素类型/011显示隐藏和鼠标悬停.html",
        "date0728文本溢出和元素类型/012中英文切换的案例.html",
    ]),

    # ---------- 06 定位锚点透明 ----------
    ("06定位锚点透明.md", 4, [
        "date0729垂直居中和定位/06定位的静态值.html",
        "date0729垂直居中和定位/07绝对定位.html",
        "date0729垂直居中和定位/08固定定位.html",
        "date0729垂直居中和定位/09相对于窗口水平垂直居中.html",
        "date0729垂直居中和定位/010百度新闻的弹窗.html",
        "date0729垂直居中和定位/011京东注册的弹窗.html",
        "date0729垂直居中和定位/012B站的案例.html",
        "date0801定位锚点和透明和自适应/01相对定位.html",
        "date0801定位锚点和透明和自适应/02粘性定位.html",
    ]),
    ("06定位锚点透明.md", 5, [
        "date0801定位锚点和透明和自适应/03包含块.html",
        "date0729垂直居中和定位/01垂直对齐.html",
        "date0729垂直居中和定位/02解决img距离下面缝隙的问题.html",
        "date0729垂直居中和定位/03水平垂直居中案例.html",
        "date0729垂直居中和定位/04当当案例.html",
        "date0729垂直居中和定位/05当当网.html",
    ]),
    ("06定位锚点透明.md", 7, [
        "date0801定位锚点和透明和自适应/05锚点.html",
        "date0801定位锚点和透明和自适应/06锚点案例.html",
    ]),

    # ---------- 07 宽高自适应 ----------
    ("07宽高自适应.md", 6, [
        "date0803BFC和浏览器兼容和精灵图/05左边固定右边自适应的两栏布局.html",
        "date0803BFC和浏览器兼容和精灵图/06左右宽度固定中间自适应的三栏.html",
        "date0801定位锚点和透明和自适应/010案例1.html",
        "date0801定位锚点和透明和自适应/011后台管理系统的布局.html",
        "date0801定位锚点和透明和自适应/04工商银行的.html",
        "date0801定位锚点和透明和自适应/demo.css",
        "date0801定位锚点和透明和自适应/后台管理系统页面/",
    ]),
    ("07宽高自适应.md", 8, [
        "date0801定位锚点和透明和自适应/09高度用百分比.html",
    ]),
    ("07宽高自适应.md", 9, [
        "date0801定位锚点和透明和自适应/07高度不写造成的高度塌陷.html",
    ]),
    ("07宽高自适应.md", 11, [
        "date0801定位锚点和透明和自适应/08伪对象选择器.html",
    ]),

    # ---------- 08 表格表单 BFC ----------
    ("08表格表单BFC.md", 4, [
        "date0802表格和表单/01创建表格.html",
        "date0802表格和表单/02简历表格.html",
    ]),
    ("08表格表单BFC.md", 5, [
        "date0802表格和表单/03表格补充.html",
        "date0802表格和表单/04表格分组案例.html",
    ]),
    ("08表格表单BFC.md", 6, [
        "date0802表格和表单/05表格自带的display值.html",
        "date0802表格和表单/06表格相关的css属性.html",
    ]),
    ("08表格表单BFC.md", 7, [
        "date0802表格和表单/07日历表格案例.html",
    ]),
    ("08表格表单BFC.md", 8, [
        "date0802表格和表单/08宫字格.html",
    ]),
    ("08表格表单BFC.md", 12, [
        "date0802表格和表单/09表单相关的标签.html",
        "date0802表格和表单/010表单相关的type属性值.html",
        "date0802表格和表单/011UI状态伪类选择器.html",
        "date0802表格和表单/012按钮的样式.html",
        "date0802表格和表单/013按钮的样式修改.html",
    ]),
    ("08表格表单BFC.md", 16, [
        "date0803BFC和浏览器兼容和精灵图/02BFC的概念.html",
        "date0803BFC和浏览器兼容和精灵图/03BFC的特性1.html",
    ]),
    ("08表格表单BFC.md", 18, [
        "date0803BFC和浏览器兼容和精灵图/04BFC的特性2.html",
        "date0803BFC和浏览器兼容和精灵图/07BFC的特性3.html",
    ]),
    ("08表格表单BFC.md", 19, [
        "date0803BFC和浏览器兼容和精灵图/01作业.html",
        "date0803BFC和浏览器兼容和精灵图/08BFC的特性5.html",
    ]),

    # ---------- 09 图片整合和浏览器兼容 ----------
    ("09图片整合和浏览器兼容.md", 8, [
        "date0803BFC和浏览器兼容和精灵图/09图片相关的兼容.html",
        "date0803BFC和浏览器兼容和精灵图/010表单相关的兼容.html",
        "date0803BFC和浏览器兼容和精灵图/011鼠标指针样式的兼容.html",
        "date0803BFC和浏览器兼容和精灵图/012其他的兼容.html",
    ]),
    ("09图片整合和浏览器兼容.md", 11, [
        "date0803BFC和浏览器兼容和精灵图/013精灵图的使用之背景图写法.html",
        "date0803BFC和浏览器兼容和精灵图/014精灵图的使用之图片写法.html",
        "date0803BFC和浏览器兼容和精灵图/015背景图大小.html",
        "date0803BFC和浏览器兼容和精灵图/016精灵图的使用.html",
    ]),

    # ---------- 10 H5 标签和表单 ----------
    ("10H5标签和表单.md", 7, [
        "date0804H5新增加的标签和CSS3属性/01H5新增加的标签.html",
    ]),
    ("10H5标签和表单.md", 9, [
        "date0804H5新增加的标签和CSS3属性/02视频标签.html",
    ]),
    ("10H5标签和表单.md", 11, [
        "date0804H5新增加的标签和CSS3属性/03音频标签.html",
    ]),
    ("10H5标签和表单.md", 13, [
        "date0804H5新增加的标签和CSS3属性/04表单新增加的type属性值.html",
    ]),
    ("10H5标签和表单.md", 16, [
        "date0804H5新增加的标签和CSS3属性/05表单新增加的属性.html",
    ]),
    ("10H5标签和表单.md", 18, [
        "date0804H5新增加的标签和CSS3属性/06表单新增加的标签.html",
    ]),

    # ---------- 11 CSS3 的其他属性和选择器 ----------
    ("11CSS3的其他属性和选择器.md", 3, [
        "date0805CSS3属性和选择器/09CSS3属性选择器的使用.html",
        "date0806伪类选择器和弹性盒子/06所有的选择器.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 5, [
        "date0806伪类选择器和弹性盒子/01child结尾的选择器.html",
        "date0806伪类选择器和弹性盒子/02type结尾的选择器.html",
        "date0806伪类选择器和弹性盒子/03其他的结构伪类.html",
        "date0806伪类选择器和弹性盒子/04否定伪类.html",
        "date0806伪类选择器和弹性盒子/05目标伪类选择器.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 10, [
        "date0804H5新增加的标签和CSS3属性/07阴影属性.html",
        "date0805CSS3属性和选择器/01盒子阴影.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 12, [
        "date0805CSS3属性和选择器/02圆角之切正圆效果.html",
        "date0805CSS3属性和选择器/03圆角之切椭圆效果.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 14, [
        "date0804H5新增加的标签和CSS3属性/08不规则文本的处理.html",
        "date0804H5新增加的标签和CSS3属性/09英文大小写转换.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 18, [
        "date0805CSS3属性和选择器/07线性渐变.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 21, [
        "date0805CSS3属性和选择器/08径向渐变.html",
    ]),
    ("11CSS3的其他属性和选择器.md", 27, [
        "date0805CSS3属性和选择器/04字体图标使用方法1.html",
        "date0805CSS3属性和选择器/05字体图标的引入.html",
        "date0805CSS3属性和选择器/06字体图标的引入.html",
        "date0805CSS3属性和选择器/iconfont.css",
    ]),

    # ---------- 12 弹性盒子和响应式 ----------
    ("12弹性盒子和响应式.md", 7, [
        "date0806伪类选择器和弹性盒子/07设置为弹性布局.html",
        "date0806伪类选择器和弹性盒子/08改变弹性盒子的主轴.html",
        "date0806伪类选择器和弹性盒子/09折换效果.html",
        "date0806伪类选择器和弹性盒子/010简写.html",
    ]),
    ("12弹性盒子和响应式.md", 8, [
        "date0806伪类选择器和弹性盒子/011设置主轴的对齐方式.html",
        "date0806伪类选择器和弹性盒子/012alignitems的设置侧轴的效果.html",
        "date0806伪类选择器和弹性盒子/013aligncontent的设置侧轴的效果.html",
    ]),
    ("12弹性盒子和响应式.md", 11, [
        "date0806伪类选择器和弹性盒子/014添加在子元素上的属性.html",
    ]),
    ("12弹性盒子和响应式.md", 16, [
        "date0809响应式多列和过渡/01媒体查询的写法.html",
        "date0809响应式多列和过渡/02媒体查询的写法.html",
        "date0809响应式多列和过渡/03响应式的案例.html",
        "date0809响应式多列和过渡/css/",
    ]),
    ("12弹性盒子和响应式.md", 18, [
        "date0809响应式多列和过渡/04多列布局.html",
        "date0809响应式多列和过渡/05页面书写.html",
        "date0809响应式多列和过渡/海淀驾校/",
    ]),

    # ---------- 13 移动端书写的准备工作 ----------
    ("13移动端书写的准备工作.md", 2, [
        "date0808移动端页面开发/03相关单位.html",
        "date0808移动端页面开发/05问题解决.html",
    ]),
    ("13移动端书写的准备工作.md", 8, [
        "date0808移动端页面开发/04rem单位书写.html",
        "date0808移动端页面开发/06vw单位书写.html",
    ]),
    ("13移动端书写的准备工作.md", 9, [
        "date0808移动端页面开发/01水平垂直居中.html",
        "date0808移动端页面开发/02网页.html",
    ]),
    ("13移动端书写的准备工作.md", 13, [
        "date0808移动端页面开发/07头尾固定.html",
    ]),
    ("13移动端书写的准备工作.md", 15, [
        "date0808移动端页面开发/拉勾网用像素写的/",
        "date0808移动端页面开发/海淀驾校用vw写的/",
        "date0808移动端页面开发/穷游网用rem书写/",
    ]),

    # ---------- 14 过渡和动画和转换 ----------
    ("14过渡和动画和转换.md", 3, [
        "date0809响应式多列和过渡/06过渡.html",
        "date0809响应式多列和过渡/07过渡案例1.html",
        "date0809响应式多列和过渡/08过渡案例2.html",
        "date0809响应式多列和过渡/09苹果按钮.html",
    ]),
    ("14过渡和动画和转换.md", 5, [
        "date0810动画和转换/01滚动条.html",
        "date0810动画和转换/02模糊度.html",
        "date0810动画和转换/03动画.html",
        "date0810动画和转换/04动画的简写.html",
    ]),
    ("14过渡和动画和转换.md", 7, [
        "date0810动画和转换/05css3动画制作轮播图.html",
        "date0810动画和转换/06宽度全屏的轮播图.html",
    ]),
    ("14过渡和动画和转换.md", 12, [
        "date0810动画和转换/07平移.html",
        "date0810动画和转换/08平移案例.html",
        "date0810动画和转换/09旋转.html",
    ]),

    # ---------- 15 CSS3 的 3D 设置和动画 ----------
    ("15CSS3的3D设置和动画.md", 2, [
        "date0811转换和3D/",
    ]),

    # ---------- 16 Grid 布局 ----------
    ("16grid布局.md", 9, [
        "date0812网格布局/01文字字号变小.html",
        "date0812网格布局/02设置为网格布局.html",
        "date0812网格布局/03设置网格的列宽和行高.html",
        "date0812网格布局/04设置网格的行和列间距.html",
    ]),
    ("16grid布局.md", 10, [
        "date0812网格布局/05设置子元素在网格里面的对齐方式.html",
        "date0812网格布局/06设置整个网格在容器里面的对齐方式.html",
        "date0812网格布局/09自己的对齐设置.html",
    ]),
    ("16grid布局.md", 11, [
        "date0812网格布局/07划分区域且移动子元素的位置.html",
        "date0812网格布局/08直接用线移动或者合并.html",
    ]),
    ("16grid布局.md", 13, [
        "date0812网格布局/010百度热点案例.html",
        "date0812网格布局/011北京钛和照明的案例.html",
        "date0812网格布局/012透明度变化的案例.html",
        "date0812网格布局/013央视网的案例.html",
    ]),
]

BOILERPLATE = {
    "<!DOCTYPE html>", "<html lang=\"en\">", "<html>", "</html>",
    "<head>", "</head>", "<body>", "</body>",
    "<meta charset=\"UTF-8\">",
    "<meta http-equiv=\"X-UA-Compatible\" content=\"IE=edge\">",
    "<title>Document</title>",
}
VIEWPORT = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'


def read_code(rel):
    path = os.path.join(CODE_DIR, *rel.split("/"))
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return raw.decode(enc).replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError("utf-8", raw, 0, 1, "cannot decode " + rel)


def clean_snippet(text, rel, keep_viewport=False):
    """Strip HTML page boilerplate while keeping all teaching markup and comments."""
    lines = []
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped in BOILERPLATE:
            continue
        if stripped == VIEWPORT and not keep_viewport:
            continue
        lines.append(line.rstrip())
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    # Remove the uniform indentation inherited from <body>/<style> wrappers.
    indents = [len(l) - len(l.lstrip(" ")) for l in lines if l.strip()]
    common = min(indents) if indents else 0
    if common >= 2:
        lines = [l[common:] if l.strip() else "" for l in lines]
    body = "\n".join(lines)
    # Ensure every snippet carries at least one explanatory comment.
    if "<!--" not in body and "/*" not in body:
        title = os.path.splitext(os.path.basename(rel))[0]
        comment = f"<!-- 示例：{title} -->" if rel.lower().endswith(".html") else f"/* 示例：{title} */"
        body = comment + "\n" + body
    return body


def code_block(body, lang):
    fence = "````" if "```" in body else "```"
    return f"{fence}{lang}\n{body}\n{fence}"


def label_for(rel):
    return os.path.splitext(os.path.basename(rel))[0]


def build_assignment():
    """Return {rel_path: (note, page)} and assert full, unique coverage."""
    all_files = sorted(
        os.path.relpath(os.path.join(d, f), CODE_DIR).replace("\\", "/")
        for d, _, fs in os.walk(CODE_DIR)
        for f in fs
        if f.lower().endswith((".html", ".css"))
    )
    assign = {}
    for note, page, prefixes in RULES:
        for prefix in prefixes:
            matches = [p for p in all_files if p.startswith(prefix)]
            if not matches:
                raise ValueError(f"No code files match rule {prefix} ({note} p{page})")
            for p in matches:
                if p in assign:
                    raise ValueError(f"Duplicate rule match for {p}: {assign[p]} vs {(note, page)}")
                assign[p] = (note, page)
    missing = [p for p in all_files if p not in assign]
    if missing:
        raise ValueError("Unmapped code files: " + ", ".join(missing))
    return assign


def render_example(rel, note, page):
    lang = "css" if rel.lower().endswith(".css") else "html"
    keep_viewport = note.startswith("13") or (note.startswith("12") and page >= 13)
    body = clean_snippet(read_code(rel), rel, keep_viewport=keep_viewport)
    source = f"{CODE_ROOT_LABEL}/{rel}"
    kind = "配套样式" if lang == "css" else "代码示例"
    return f"**{kind}：{label_for(rel)}**（来源：`{source}`）\n\n{code_block(body, lang)}"


def insert_into_note(note, examples_by_page):
    path = os.path.join(NOTES_DIR, note)
    text = open(path, encoding="utf-8").read()
    # Strip any previously integrated code sections so re-runs are idempotent.
    text = re.sub(
        r"\n*<!-- 课上代码示例开始 -->[\s\S]*?<!-- 课上代码示例结束 -->\n*",
        "\n",
        text,
    )
    # Split into page sections while preserving markers.
    parts = re.split(r"(<!-- PPT 第 \d+ 页 -->)", text)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        marker = parts[i]
        body = parts[i + 1]
        page = int(re.search(r"(\d+)", marker).group(1))
        examples = examples_by_page.get(page, [])
        if examples:
            section = (
                "<!-- 课上代码示例开始 -->\n\n"
                + "\n\n".join(examples)
                + "\n\n<!-- 课上代码示例结束 -->"
            )
            # Append before the consolidated branding line, if present.
            m = re.search(r"\n\n(\*Qian Feng Education[^\n]*\*)\s*$", body)
            if m:
                body = body[:m.start()] + "\n\n" + section + "\n\n" + m.group(1) + "\n"
            else:
                body = body.rstrip() + "\n\n" + section + "\n"
        out.append(marker)
        out.append(body)
    result = "".join(out)
    # Keep a blank line before consolidated branding watermarks.
    result = re.sub(r"\n{1,2}(\*Qian Feng Education[^\n]*\*)", r"\n\n\1", result)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(result)


def update_readme(assign):
    path = os.path.join(NOTES_DIR, "README.md")
    text = open(path, encoding="utf-8").read()
    text = re.split(r"\n## 笔记与课上代码对应关系", text)[0].rstrip() + "\n"
    by_note = {}
    for rel, (note, page) in assign.items():
        folder = rel.split("/")[0]
        by_note.setdefault(note, {"count": 0, "folders": [], "pages": set()})
        by_note[note]["count"] += 1
        if folder not in by_note[note]["folders"]:
            by_note[note]["folders"].append(folder)
        by_note[note]["pages"].add(page)

    lines = [
        "",
        "## 笔记与课上代码对应关系",
        "",
        "各笔记中嵌入的课上代码示例均标注了来源路径（相对项目根目录，如 `2课上代码/date0719HTML基础/04段落和标题.html`），便于回查原始文件与维护。",
        "",
        "| 笔记 | 对应课上代码目录 | 代码示例数 | 嵌入页码 |",
        "| --- | --- | ---: | --- |",
    ]
    for note in sorted(by_note):
        info = by_note[note]
        title = note[:-3]
        folders = "、".join(f"`{CODE_ROOT_LABEL}/{d}`" for d in info["folders"])
        pages = "、".join(f"第 {p} 页" for p in sorted(info["pages"]))
        lines.append(f"| [{title}](./{note}) | {folders} | {info['count']} | {pages} |")
    lines.append("")
    lines.append("> 说明：每个知识点均按 PPT 原页顺序嵌入对应的课上代码；HTML 示例已去掉重复的页面骨架样板，完整源码请按标注的来源路径查阅。")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n".join(lines))


def integrate_all():
    assign = build_assignment()
    by_note = {}
    for rel, (note, page) in assign.items():
        by_note.setdefault(note, {}).setdefault(page, []).append(rel)
    for note, pages in sorted(by_note.items()):
        rendered = {
            page: [render_example(rel, note, page) for rel in sorted(rels)]
            for page, rels in pages.items()
        }
        insert_into_note(note, rendered)
        print(f"{note}: {sum(len(v) for v in pages.values())} examples across {len(pages)} slides")
    update_readme(assign)
    print(f"TOTAL: {len(assign)} code examples integrated into {len(by_note)} notes")


if __name__ == "__main__":
    integrate_all()
