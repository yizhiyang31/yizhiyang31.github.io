---
title: Vue2 基础（课件与笔记）
excerpt: 尚硅谷 Vue2 基础课件与配套笔记的完整 Markdown 转换版，涵盖 Vue 核心、组件化、脚手架、ajax、Vuex、vue-router 与 UI 组件库。
author: yizhiyang
date: 2026-11-30
category:
  - 前端
tag:
  - JavaScript
  - Vue
  - Vue2
---

# Vue2 基础（课件与笔记）

<img src="./images/vue2-header.png" alt="尚硅谷" width="260" />

尚硅谷前端研究院 · 让天下没有难学的技术

本页按 PDF 原页顺序编排，以 HTML 注释标记页码，完整还原课件与笔记的文字、标题层级、列表、代码与截图。

<!-- more -->

<!-- PDF 第 1 页 -->

## Vue 技术栈(全家桶)

尚硅谷前端研究院

## 第 1 章：Vue 核心

### 1.1. Vue 简介

#### 1.1.1. 官网

1. 英文官网: https://vuejs.org/

2. 中文官网: https://cn.vuejs.org/

#### 1.1.2. 介绍与描述

1. 动态构建用户界面的渐进式JavaScript 框架

2. 作者:尤雨溪

#### 1.1.3. Vue 的特点

1. 遵循MVVM 模式

2. 编码简洁, 体积小, 运行效率高, 适合移动/PC 端开发


<!-- PDF 第 2 页 -->

3. 它本身只关注UI, 也可以引入其它第三方库开发项目

#### 1.1.4. 与其它JS 框架的关联

1. 借鉴Angular 的模板和数据绑定技术

2. 借鉴React 的组件化和虚拟DOM 技术

#### 1.1.5. Vue 周边库

1. vue-cli:vue 脚手架

2. vue-resource

3. axios

4. vue-router: 路由

5. vuex: 状态管理

6. element-ui: 基于vue 的UI 组件库(PC 端)

……


<!-- PDF 第 3 页 -->

### 1.2. 初识Vue

![第 3 页截图](./images/vue2/vue2_p03_img1.png)

### 1.3. 模板语法

#### 1.3.1. 效果

![第 3 页截图](./images/vue2/vue2_p03_img2.png)

#### 1.3.2. 模板的理解

html 中包含了一些JS 语法代码，语法分为两种，分别为：

1. 插值语法（双大括号表达式）

2. 指令（以v-开头）


<!-- PDF 第 4 页 -->

#### 1.3.3. 插值语法

1. 功能:用于解析标签体内容

2. 语法:{{xxx}} ，xxxx 会作为js 表达式解析

#### 1.3.4. 指令语法

1. 功能:解析标签属性、解析标签体内容、绑定事件

2. 举例：v-bind:href = 'xxxx' ，xxxx 会作为js 表达式被解析

3. 说明：Vue 中有有很多的指令，此处只是用v-bind 举个例子

### 1.4. 数据绑定

#### 1.4.1. 效果

![第 4 页截图](./images/vue2/vue2_p04_img1.png)


<!-- PDF 第 5 页 -->

#### 1.4.2. 单向数据绑定

1. 语法：v-bind:href ="xxx" 或简写为:href

2. 特点：数据只能从data 流向页面

#### 1.4.3. 双向数据绑定

1. 语法：v-mode:value="xxx" 或简写为v-model="xxx"

2. 特点：数据不仅能从data 流向页面，还能从页面流向data

### 1.5. MVVM 模型

1. M：模型(Model) ：对应data 中的数据

2. V：视图(View) ：模板

3. VM：视图模型(ViewModel)：Vue 实例对象

![第 5 页截图](./images/vue2/vue2_p05_img1.png)


<!-- PDF 第 6 页 -->

### 1.6. 事件处理

#### 1.6.1. 效果

![第 6 页截图](./images/vue2/vue2_p06_img1.png)

#### 1.6.2. 绑定监听

1. v-on:xxx="fun"

2. @xxx="fun"

3. @xxx="fun(参数)"

4. 默认事件形参: event

5. 隐含属性对象: $event

#### 1.6.3. 事件修饰符

1. .prevent : 阻止事件的默认行为event.preventDefault()

2. .stop :停止事件冒泡event.stopPropagation()


<!-- PDF 第 7 页 -->

#### 1.6.4. 按键修饰符

1. keycode : 操作的是某个keycode 值的键

2. .keyName :操作的某个按键名的键(少部分)

### 1.7. 计算属性与监视

#### 1.7.1. 效果

![第 7 页截图](./images/vue2/vue2_p07_img1.png)

#### 1.7.2. 计算属性-computed

1. 要显示的数据不存在，要通过计算得来。

2. 在computed 对象中定义计算属性。

3. 在页面中使用{{方法名}}来显示计算的结果。


<!-- PDF 第 8 页 -->

#### 1.7.3. 监视属性-watch

![第 8 页截图](./images/vue2/vue2_p08_img1.png)

1. 通过通过vm 对象的$watch()或watch 配置来监视指定的属性

2. 当属性变化时, 回调函数自动调用, 在函数内部进行计算

### 1.8. class 与style 绑定

#### 1.8.1. 理解

1. 在应用界面中, 某个(些)元素的样式是变化的

2. class/style 绑定就是专门用来实现动态样式效果的技术

#### 1.8.2. class 绑定

1. :class='xxx'

2. 表达式是字符串: 'classA'

3. 表达式是对象: {classA:isA, classB: isB}


<!-- PDF 第 9 页 -->

4. 表达式是数组: ['classA', 'classB']

#### 1.8.3. style 绑定

1. :style="{ color:activeColor,fontSize: fontSize + 'px' }"

2. 其中activeColor/fontSize 是data 属性

### 1.9. 条件渲染

#### 1.9.1. 条件渲染指令

1. v-if 与v-else

2. v-show

#### 1.9.2. 比较v-if 与v-show

1. 如果需要频繁切换v-show 较好

2. 当条件不成立时, v-if 的所有子节点不会解析(项目中使用)


<!-- PDF 第 10 页 -->

### 1.10. 列表渲染

#### 1.10.1. 效果

![第 10 页截图](./images/vue2/vue2_p10_img1.png)

![第 10 页截图](./images/vue2/vue2_p10_img2.png)

![第 10 页截图](./images/vue2/vue2_p10_img3.png)

#### 1.10.2. 列表显示指令

遍历数组: v-for / index

遍历对象: v-for / key


<!-- PDF 第 11 页 -->

### 1.11. 收集表单数据

![第 11 页截图](./images/vue2/vue2_p11_img1.png)

### 1.12. 过滤器

#### 1.12.1. 效果

![第 11 页截图](./images/vue2/vue2_p11_img2.png)


<!-- PDF 第 12 页 -->

#### 1.12.2. 理解过滤器

1. 功能:对要显示的数据进行特定格式化后再显示

2. 注意:并没有改变原本的数据, 是产生新的对应的数据

### 1.13. 内置指令与自定义指令

#### 1.13.1. 常用内置指令

1. v-text : 更新元素的textContent

2. v-html : 更新元素的innerHTML

3. v-if : 如果为true, 当前标签才会输出到页面

4. v-else: 如果为false, 当前标签才会输出到页面

5. v-show : 通过控制display 样式来控制显示/隐藏

6. v-for :遍历数组/对象

7. v-on :绑定事件监听, 一般简写为@

8. v-bind : 绑定解析表达式, 可以省略v-bind

9. v-model : 双向数据绑定

10. v-cloak :防止闪现, 与css 配合:[v-cloak] { display: none }


<!-- PDF 第 13 页 -->

#### 1.13.2. 自定义指令

1. 注册全局指令

Vue.directive('my-directive', function(el, binding){

el.innerHTML = binding.value.toupperCase()

})

2. 注册局部指令

directives : {

'my-directive' : {

bind (el, binding) {

el.innerHTML = binding.value.toupperCase()

}

}

}

1) 使用指令

v-my-directive='xxx'

### 1.14. Vue 实例生命周期

#### 1.14.1. 效果

![第 13 页截图](./images/vue2/vue2_p13_img1.png)


<!-- PDF 第 14 页 -->

#### 1.14.2. 生命周期流程图

![第 14 页截图](./images/vue2/vue2_p14_img1.png)

#### 1.14.3. vue 生命周期分析

1) 初始化显示

* beforeCreate()

* created()

* beforeMount()

* mounted()

2) 更新状态: this.xxx = value

* beforeUpdate()

* updated()


<!-- PDF 第 15 页 -->

3) 销毁vue 实例: vm.$destory()

* beforeDestory()

* destoryed()

#### 1.14.4. 常用的生命周期方法

1. mounted(): 发送ajax 请求,启动定时器等异步任务

2. beforeDestory(): 做收尾工作, 如: 清除定时器

## 第 2 章：Vue 组件化编程

### 2.1模块与组件、模块化与组件化

#### 2.1.1. 模块

1. 理解: 向外提供特定功能的js 程序, 一般就是一个js 文件

2. 为什么:js 文件很多很复杂

3. 作用: 复用js, 简化js 的编写, 提高js 运行效率

#### 2.1.2. 组件

1. 理解:用来实现局部(特定)功能效果的代码集合(html/css/js/image…..)

2. 为什么: 一个界面的功能很复杂


<!-- PDF 第 16 页 -->

3. 作用:复用编码, 简化项目编码,提高运行效率

#### 2.1.3. 模块化

当应用中的js 都以模块来编写的,那这个应用就是一个模块化的应用。

#### 2.1.4. 组件化

当应用中的功能都是多组件的方式来编写的, 那这个应用就是一个组件化的应用,。

### 2.2.非单文件组件

1. 模板编写没有提示

2. 没有构建过程, 无法将ES6 转换成ES5

3. 不支持组件的CSS

4. 真正开发中几乎不用

### 2.3.单文件组件

#### 2.3.1. 一个.vue 文件的组成(3 个部分)

1. 模板页面

`<template>`

页面模板

`</template>`


<!-- PDF 第 17 页 -->

2. JS 模块对象

`<script>`

export default{

data() {return {}},

methods: {},

computed: {},

components: {}

}

`</script>`

3. 样式

`<style>`

样式定义

`</style>`

#### 2.3.2. 基本使用

1. 引入组件

2. 映射成标签

3. 使用组件标签


<!-- PDF 第 18 页 -->

## 第 3 章：使用Vue 脚手架

### 3.1初始化脚手架

#### 3.1.1说明

1. Vue 脚手架是Vue 官方提供的标准化开发工具（开发平台）。

2. 最新的版本是4.x。

3. 文档: https://cli.vuejs.org/zh/。

### 3.1.2 具体步骤

第一步（仅第一次执行）：全局安装@vue/cli。

npm install -g @vue/cli

第二步：切换到你要创建项目的目录，然后使用命令创建项目

vue create xxxx

第三步：启动项目

npm run serve

备注：

1. 如出现下载缓慢请配置npm 淘宝镜像：npmconfigsetregistry

https://registry.npm.taobao.org


<!-- PDF 第 19 页 -->

2. Vue 脚手架隐藏了所有webpack 相关的配置，若想查看具体的webpakc 配置，

请执行：vue inspect > output.js

#### 3.1.3模板项目的结构

##### ├──node_modules

##### ├──public

##### │├──favicon.ico: 页签图标

##### │└──index.html: 主页面

##### ├──src

##### │├──assets:存放静态资源

##### ││└──logo.png

##### ││──component: 存放组件

##### ││└──HelloWorld.vue

##### ││──App.vue: 汇总所有组件

##### ││──main.js:入口文件

##### ├──.gitignore: git 版本管制忽略的配置

##### ├──babel.config.js:babel 的配置文件

##### ├──package.json: 应用包配置文件

##### ├──README.md:应用描述文件

##### ├──package-lock.json：包版本控制文件


<!-- PDF 第 20 页 -->

## 笔记

### 脚手架文件结构

```text
├── node_modules
├── public
│   ├── favicon.ico: 页签图标
│   └── index.html: 主页面
├── src
│   ├── assets: 存放静态资源
│   │   └── logo.png
│   │── component: 存放组件
│   │   └── HelloWorld.vue
│   │── App.vue: 汇总所有组件
│   │── main.js: 入口文件
├── .gitignore: git版本管制忽略的配置
├── babel.config.js: babel的配置文件
├── package.json: 应用包配置文件
├── README.md: 应用描述文件
├── package-lock.json：包版本控制文件
```

### 关于不同版本的Vue

1. vue.js与vue.runtime.xxx.js的区别：

1. vue.js是完整版的Vue，包含：核心功能 + 模板解析器。

2. vue.runtime.xxx.js是运行版的Vue，只包含：核心功能；没有模板解析器。

2. 因为vue.runtime.xxx.js没有模板解析器，所以不能使用template这个配置项，需要使用render函

数接收到的createElement函数去指定具体内容。

### vue.config.js配置文件

1. 使用vue inspect > output.js可以查看到Vue脚手架的默认配置。

2. 使用vue.config.js可以对脚手架进行个性化定制，详情见：https://cli.vuejs.org/zh

### ref属性

1. 被用来给元素或子组件注册引用信息（id的替代者）

2. 应用在html标签上获取的是真实DOM元素，应用在组件标签上是组件实例对象（vc）

3. 使用方式：

1. 打标识：`<h1 ref="xxx">`.....`</h1>`或`<School ref="xxx">``</School>`

2. 获取：this.$refs.xxx

### props配置项

1. 功能：让组件接收外部传过来的数据

2. 传递数据：`<Demo name="xxx"/>`

3. 接收数据：


<!-- PDF 第 21 页 -->

### 3.2 ref 与props

### ref

1. 作用：用于给节点打标识

2. 读取方式：this.$refs.xxxxxx

### props

1. 作用：用于父组件给子组件传递数据

2. 读取方式一: 只指定名称

props: ['name', 'age', 'setName']

3. 读取方式二: 指定名称和类型

props: {

name: String,

age: Number,

setNmae: Function

}

4. 读取方式三: 指定名称/类型/必要性/默认值

props: {

name: {type: String, required: true, default:xxx},

}

### 3.3混入

1. Vue 插件是一个包含install 方法的对象


<!-- PDF 第 22 页 -->

1. 第一种方式（只接收）：props:['name']

2. 第二种方式（限制类型）：props:{name:String}

3. 第三种方式（限制类型、限制必要性、指定默认值）：

```js
props:{
name:{
type:String, //类型
required:true, //必要性
default:'老王'//默认值
    }
}
```

备注：props是只读的，Vue底层会监测你对props的修改，如果进行了修改，就会发出警

告，若业务需求确实需要修改，那么请复制props的内容到data中一份，然后去修改data中的

数据。

### mixin(混入)

1. 功能：可以把多个组件共用的配置提取成一个混入对象

2. 使用方式：

第一步定义混合：

```js
{
    data(){....},
    methods:{....}
    ....
}
```

第二步使用混入：

全局混入：`Vue.mixin(xxx)`

局部混入：`mixins:['xxx']`

### 插件

1. 功能：用于增强Vue

2. 本质：包含install方法的一个对象，install的第一个参数是Vue，第二个以后的参数是插件使用者传

递的数据。

3. 定义插件：

```js
对象.install=function (Vue, options) {
// 1. 添加全局过滤器
Vue.filter(....)
// 2. 添加全局指令
Vue.directive(....)
// 3. 配置全局混入(合)
Vue.mixin(....)
// 4. 添加实例方法
```


<!-- PDF 第 23 页 -->

2. 通过install 方法给Vue 或Vue 实例添加方法,定义全局指令等

### 3.4插件

1. Vue 插件是一个包含install 方法的对象

2. 通过install 方法给Vue 或Vue 实例添加方法,定义全局指令等

### 3.5Todo-list 案例

![第 23 页截图](./images/vue2/vue2_p23_img1.png)

#### 组件化编码流程（通用）

1.实现静态组件：抽取组件，使用组件实现静态页面效果

2.展示动态数据：

2.1. 数据的类型、名称是什么？

2.2. 数据保存在哪个组件？

3.交互——从绑定事件监听开始


<!-- PDF 第 24 页 -->

```js
Vue.prototype.$myMethod=function () {...}
Vue.prototype.$myProperty=xxxx
}
```

4. 使用插件：Vue.use()

### scoped样式

1. 作用：让样式在局部生效，防止冲突。

2. 写法：`<style scoped>`

### 总结TodoList案例

1. 组件化编码流程：

(1).拆分静态组件：组件要按照功能点拆分，命名不要与html元素冲突。

(2).实现动态组件：考虑好数据的存放位置，数据是一个组件在用，还是一些组件在用：

1).一个组件在用：放在组件自身即可。

2). 一些组件在用：放在他们共同的父组件上（状态提升）。

(3).实现交互：从绑定事件开始。

2. props适用于：

(1).父组件 ==> 子组件通信

(2).子组件 ==> 父组件通信（要求父先给子一个函数）

3. 使用v-model时要切记：v-model绑定的值不能是props传过来的值，因为props是不可以修改的！

4. props传过来的若是对象类型的值，修改对象中的属性时Vue不会报错，但不推荐这样做。

### webStorage

1. 存储内容大小一般支持5MB左右（不同浏览器可能还不一样）

2. 浏览器端通过 Window.sessionStorage 和 Window.localStorage 属性来实现本地存储机制。

3. 相关API：

1. xxxxxStorage.setItem('key', 'value');

该方法接受一个键和值作为参数，会把键值对添加到存储中，如果键名存在，则更新其对

应的值。

2. xxxxxStorage.getItem('person');

该方法接受一个键名作为参数，返回键名对应的值。

3. xxxxxStorage.removeItem('key');

该方法接受一个键名作为参数，并把该键名从存储中删除。

4. xxxxxStorage.clear()

该方法会清空存储中的所有数据。

4. 备注：

1. SessionStorage存储的内容会随着浏览器窗口关闭而消失。

2. LocalStorage存储的内容，需要手动清除才会消失。

3. xxxxxStorage.getItem(xxx) 如果xxx对应的value获取不到，那么getItem的返回值是

null。


<!-- PDF 第 25 页 -->

### 3.6Vue 中的自定义事件

#### 绑定事件监听

``<Header @addTodo="addTodo"/>``

或者

``<Header ref="header"/>``

`this.$refs.header.$on('addTodo',this.addTodo)`

#### 触发事件

`this.$emit('addTodo',todo)`

### 3.7全局事件总线

#### 3.7.1 理解

1. Vue 原型对象上包含事件处理的方法

1) $on(eventName, listener): 绑定自定义事件监听

2) $emit(eventName, data): 分发自定义事件

3) $off(eventName): 解绑自定义事件监听

4) $once(eventName, listener): 绑定事件监听,但只能处理一次

2. 所有组件实例对象的原型对象的原型对象就是Vue 的原型对象


<!-- PDF 第 26 页 -->

4. JSON.parse(null) 的结果依然是null。

### 组件的自定义事件

1. 一种组件间通信的方式，适用于：子组件 ===> 父组件

2. 使用场景：A是父组件，B是子组件，B想给A传数据，那么就要在A中给B绑定自定义事件（事件的

回调在A中）。

3. 绑定自定义事件：

1. 第一种方式，在父组件中：`<Demo @atguigu="test"/>`或`<Demo v-

```js
on:atguigu="test"/>
```

2. 第二种方式，在父组件中：

```js
<Demoref="demo"/>
......
mounted(){
this.$refs.xxx.$on('atguigu',this.test)
}
```

3. 若想让自定义事件只能触发一次，可以使用once 修饰符，或$once 方法。

4. 触发自定义事件：this.$emit('atguigu',数据)

5. 解绑自定义事件this.$off('atguigu')

6. 组件上也可以绑定原生DOM事件，需要使用native 修饰符。

7. 注意：通过this.$refs.xxx.$on('atguigu',回调) 绑定自定义事件时，回调要么配置在

methods中，要么用箭头函数，否则this指向会出问题！

### 全局事件总线（GlobalEventBus）

1. 一种组件间通信的方式，适用于任意组件间通信。

2. 安装全局事件总线：

```js
newVue({
......
beforeCreate() {
Vue.prototype.$bus=this//安装全局事件总线，$bus就是当前应用的vm
    },
......
})
```

3. 使用事件总线：

1. 接收数据：A组件想接收数据，则在A组件中给$bus绑定自定义事件，事件的回调留在A组件自

身。


<!-- PDF 第 27 页 -->

1) 所有组件对象都能看到Vue 原型对象上的属性和方法

2) Vue.prototype.$bus = new Vue(), 所有的组件对象都能看到$bus 这个属性

对象

3. 全局事件总线

1) 包含事件处理相关方法的对象(只有一个)

2) 所有的组件都可以得到

#### 3.7.2 指定事件总线对象

`newVue({`

`beforeCreate(){//`尽量早的执行挂载全局事件总线对象的操作

`Vue.prototype.$globalEventBus=this`

`},`

`}).$mount('#root')`

#### 3.7.3 绑定事件

`this.$globalEventBus.$on('deleteTodo',this.deleteTodo)`

#### 3.7.4 分发事件

`this.$globalEventBus.$emit('deleteTodo',this.index)`

#### 3.7.5 解绑事件

`this.$globalEventBus.$off('deleteTodo')`


<!-- PDF 第 28 页 -->

### 3.8消息订阅与发布

#### 3.8.1理解

1. 这种方式的思想与全局事件总线很相似

2. 它包含以下操作:

(1)订阅消息--对应绑定事件监听

(2)发布消息--分发事件

(3)取消消息订阅--解绑事件监听

3. 需要引入一个消息订阅与发布的第三方实现库: PubSubJS

#### 3.8.2使用PubSubJS

1. 在线文档: https://github.com/mroderick/PubSubJS

2. 下载: npm install -S pubsub-js

3. 相关语法

(1)import PubSub from 'pubsub-js'//引入

(2)PubSub.subscribe(‘msgName’, functon(msgName, data){ })

(3)PubSub.publish(‘msgName’, data): 发布消息, 触发订阅的回调函数调用

(4)PubSub.unsubscribe(token): 取消消息的订阅


<!-- PDF 第 29 页 -->

```js
methods(){
demo(data){......}
}
......
mounted() {
this.$bus.$on('xxxx',this.demo)
}
```

2. 提供数据：this.$bus.$emit('xxxx',数据)

4. 最好在beforeDestroy钩子中，用$off去解绑当前组件所用到的事件。

### 消息订阅与发布（pubsub）

1. 一种组件间通信的方式，适用于任意组件间通信。

2. 使用步骤：

1. 安装pubsub：npm i pubsub-js

2. 引入: import pubsub from 'pubsub-js'

3. 接收数据：A组件想接收数据，则在A组件中订阅消息，订阅的回调留在A组件自身。

```js
methods(){
demo(data){......}
}
......
mounted() {
this.pid=pubsub.subscribe('xxx',this.demo) //订阅消息
}
```

4. 提供数据：pubsub.publish('xxx',数据)

5. 最好在beforeDestroy钩子中，用PubSub.unsubscribe(pid) 去取消订阅。

### nextTick

1. 语法：this.$nextTick(回调函数)

2. 作用：在下一次 DOM 更新结束后执行其指定的回调。

3. 什么时候用：当改变数据后，要基于更新后的新DOM进行某些操作时，要在nextTick所指定的回调

函数中执行。

### Vue封装的过度与动画

1. 作用：在插入、更新或移除 DOM元素时，在合适的时候给元素添加样式类名。

2. 图示：

3. 写法：

1. 准备好样式：

元素进入的样式：

1. v-enter：进入的起点

2. v-enter-active：进入过程中

3. v-enter-to：进入的终点

元素离开的样式：


<!-- PDF 第 30 页 -->

### 3.9过度与动画

#### 3.9.1效果

![第 30 页截图](./images/vue2/vue2_p30_img1.png)

#### 3.9.2vue 动画的理解

1. 操作css 的trasition 或animation

2. vue 会给目标元素添加/移除特定的class

3. 过渡的相关类名：

1. xxx-enter-active: 指定显示的transition

2. xxx-leave-active: 指定隐藏的transition

3. xxx-enter/xxx-leave-to: 指定隐藏时的样式


<!-- PDF 第 31 页 -->

1. v-leave：离开的起点

2. v-leave-active：离开过程中

3. v-leave-to：离开的终点

2. 使用`<transition>` 包裹要过度的元素，并配置name属性：

```js
<transitionname="hello">
<h1v-show="isShow">你好啊！</h1>
</transition>
```

3. 备注：若有多个元素需要过度，则需要使用：`<transition-group>` ，且每个元素都要指定

`key` 值。

### vue脚手架配置代理

#### 方法一

在vue.config.js中添加如下配置：

```js
devServer:{
proxy:"http://localhost:5000"
}
```

说明：

1. 优点：配置简单，请求资源时直接发给前端（8080）即可。

2. 缺点：不能配置多个代理，不能灵活的控制请求是否走代理。

3. 工作方式：若按照上述配置代理，当请求了前端不存在的资源时，那么该请求会转发给服务器（优

先匹配前端资源）

#### 方法二

编写vue.config.js配置具体代理规则：

```js
module.exports= {
devServer: {
proxy: {
'/api1': {// 匹配所有以 '/api1'开头的请求路径
target: 'http://localhost:5000',// 代理目标的基础路径
changeOrigin: true,
pathRewrite: {'^/api1': ''}
      },
'/api2': {// 匹配所有以 '/api2'开头的请求路径
target: 'http://localhost:5001',// 代理目标的基础路径
changeOrigin: true,
pathRewrite: {'^/api2': ''}
      }
    }
  }
}
/*
   changeOrigin设置为true时，服务器收到的请求头中的host为：localhost:5000
   changeOrigin设置为false时，服务器收到的请求头中的host为：localhost:8080
```


<!-- PDF 第 32 页 -->

![第 32 页截图](./images/vue2/vue2_p32_img1.png)

#### 3.9.3基本过渡动画的编码

1. 在目标元素外包裹`<transition name="xxx">`

2. 定义class 样式

a)指定过渡样式: transition

b)指定隐藏时的样式: opacity/其它

## 第 4 章：Vue 中的 ajax

### 4.1解决开发环境Ajax 跨域问题

使用代理服务器


<!-- PDF 第 33 页 -->

### 4.2 github 用户搜索案例

### 4.2.1 效果

![第 33 页截图](./images/vue2/vue2_p33_img1.png)

### 4.2.2 接口地址

https://api.github.com/search/users?q=xxx

### 4.3vue 项目中常用的2 个Ajax 库

#### 4.3.1 axios

通用的Ajax 请求库, 官方推荐，使用广泛

#### 4.3.2 vue-resource

vue 插件库, vue1.x 使用广泛，官方已不维护。


<!-- PDF 第 34 页 -->

### 4.4slot 插槽

#### 4.4.1 效果

效果一（不使用插槽）：

![第 34 页截图](./images/vue2/vue2_p34_img1.png)

效果二（默认插槽）：

![第 34 页截图](./images/vue2/vue2_p34_img2.png)

效果三（具名插槽）：

![第 34 页截图](./images/vue2/vue2_p34_img3.png)

效果三（作用域插槽）：


<!-- PDF 第 35 页 -->

![第 35 页截图](./images/vue2/vue2_p35_img1.png)

#### 4.4.1 理解

父组件向子组件传递带数据的标签，当一个组件有不确定的结构时, 就需要使用

slot 技术，注意：插槽内容是在父组件中编译后, 再传递给子组件的。

#### 4.4.2 分类

1. 默认插槽

2. 命名插槽

3. 作用域插槽


<!-- PDF 第 36 页 -->

```js
   changeOrigin默认值为true
*/
```

说明：

1. 优点：可以配置多个代理，且可以灵活的控制请求是否走代理。

2. 缺点：配置略微繁琐，请求资源时必须加前缀。

### 插槽

1. 作用：让父组件可以向子组件指定位置插入html结构，也是一种组件间通信的方式，适用于父组件

===> 子组件。

2. 分类：默认插槽、具名插槽、作用域插槽

3. 使用方式：

1. 默认插槽：

```html
父组件中：
<Category>
<div>html结构1</div>
</Category>
子组件中：
<template>
<div>
<!-- 定义插槽 -->
<slot>插槽默认内容...</slot>
</div>
</template>
```

2. 具名插槽：

```html
父组件中：
<Category>
<templateslot="center">
<div>html结构1</div>
</template>
<templatev-slot:footer>
<div>html结构2</div>
</template>
</Category>
子组件中：
<template>
<div>
<!-- 定义插槽 -->
<slotname="center">插槽默认内容...</slot>
<slotname="footer">插槽默认内容...</slot>
</div>
</template>
```

3. 作用域插槽：

1. 理解：数据在组件的自身，但根据数据生成的结构需要组件的使用者来决定。（games

数据在Category组件中，但使用数据所遍历出来的结构由App组件决定）


<!-- PDF 第 37 页 -->

## 第 5 章：vuex

### 5.1理解vuex

#### 5.1.1 vuex 是什么

1. 概念：专门在Vue 中实现集中式状态（数据）管理的一个Vue 插件，对vue 应

用中多个组件的共享状态进行集中式的管理（读/写），也是一种组件间通信的方

式，且适用于任意组件间通信。

2. Github 地址: https://github.com/vuejs/vuex

#### 5.1.2 什么时候使用Vuex

1. 多个组件依赖于同一状态

2. 来自不同组件的行为需要变更同一状态

#### 5.1.3 案例

![第 37 页截图](./images/vue2/vue2_p37_img1.png)


<!-- PDF 第 38 页 -->

#### 5.1.4 Vuex 工作原理图

![第 38 页截图](./images/vue2/vue2_p38_img1.png)

### 5.2vuex 核心概念和API

### 5.2.1 state

1. vuex 管理的状态对象

2. 它应该是唯一的

3. 示例代码：

![第 38 页截图](./images/vue2/vue2_p38_img2.png)

### 5.2.2 actions

1. 值为一个对象，包含多个响应用户动作的回调函数

2. 通过commit( )来触发mutation 中函数的调用, 间接更新state


<!-- PDF 第 39 页 -->

3. 如何触发actions 中的回调？

在组件中使用:`$store.dispatch('`对应的`action` 回调名`')` 触发

4. 可以包含异步代码（定时器, ajax 等等）

5. 示例代码：

![第 39 页截图](./images/vue2/vue2_p39_img1.png)

### 5.2.3 mutations

1. 值是一个对象，包含多个直接更新state 的方法

2. 谁能调用mutations 中的方法？如何调用？

在action 中使用：`commit('`对应的`mutations` 方法名`')`触发

3. mutations 中方法的特点：不能写异步代码、只能单纯的操作state

4. 示例代码：

![第 39 页截图](./images/vue2/vue2_p39_img2.png)

### 5.2.4 getters

1. 值为一个对象，包含多个用于返回数据的函数

2. 如何使用？——`$store.getters.xxx`

3. 示例代码：


<!-- PDF 第 40 页 -->

2. 具体编码：

```html
父组件中：
<Category>
<templatescope="scopeData">
<!-- 生成的是ul列表 -->
<ul>
<liv-for="g in scopeData.games":key="g">{{g}}
</li>
</ul>
</template>
</Category>
<Category>
<templateslot-scope="scopeData">
<!-- 生成的是h4标题 -->
<h4v-for="g in scopeData.games":key="g">{{g}}</h4>
</template>
</Category>
子组件中：
<template>
<div>
<slot:games="games"></slot>
</div>
</template>
<script>
exportdefault {
name:'Category',
props:['title'],
//数据在子组件自身
data() {
return {
games:['红色警戒','穿越火线','劲舞团','超级玛丽']
                    }
                },
            }
</script>
```

### Vuex

#### 1.概念

在Vue中实现集中式状态（数据）管理的一个Vue插件，对vue应用中多个组件的共享状态进行

集中式的管理（读/写），也是一种组件间通信的方式，且适用于任意组件间通信。


<!-- PDF 第 41 页 -->

#### 2.何时使用？

多个组件需要共享数据时

#### 3.搭建vuex环境

1. 创建文件：src/store/index.js

```js
//引入Vue核心库
importVuefrom'vue'
//引入Vuex
importVuexfrom'vuex'
//应用Vuex插件
Vue.use(Vuex)
//准备actions对象——响应组件中用户的动作
constactions= {}
//准备mutations对象——修改state中的数据
constmutations= {}
//准备state对象——保存具体的数据
conststate= {}
//创建并暴露store
exportdefaultnewVuex.Store({
actions,
mutations,
state
})
```

2. 在main.js 中创建vm时传入store 配置项

```js
......
//引入store
importstorefrom'./store'
......
//创建vm
newVue({
el:'#app',
render: h=>h(App),
store
})
```

#### 4.基本使用

1. 初始化数据、配置actions 、配置mutations ，操作文件store.js

```js
//引入Vue核心库
importVuefrom'vue'
//引入Vuex
importVuexfrom'vuex'
//引用Vuex
Vue.use(Vuex)
```


<!-- PDF 第 42 页 -->

```js
constactions= {
//响应组件中加的动作
jia(context,value){
// console.log('actions中的jia被调用了',miniStore,value)
context.commit('JIA',value)
    },
}
constmutations= {
//执行加
JIA(state,value){
// console.log('mutations中的JIA被调用了',state,value)
state.sum+=value
    }
}
//初始化数据
conststate= {
sum:0
}
//创建并暴露store
exportdefaultnewVuex.Store({
actions,
mutations,
state,
})
```

2. 组件中读取vuex中的数据：$store.state.sum

3. 组件中修改vuex中的数据：$store.dispatch('action中的方法名',数据)或

```js
$store.commit('mutations中的方法名',数据)
```

备注：若没有网络请求或其他业务逻辑，组件中也可以越过actions，即不写`dispatch` ，直

接编写`commit`

#### 5.getters的使用

1. 概念：当state中的数据需要经过加工后再使用时，可以使用getters加工。

2. 在store.js 中追加getters 配置

```js
......
constgetters= {
bigSum(state){
returnstate.sum*10
    }
}
//创建并暴露store
exportdefaultnewVuex.Store({
......
getters
})
```


<!-- PDF 第 43 页 -->

3. 组件中读取数据：$store.getters.bigSum

#### 6.四个map方法的使用

1. mapState方法：用于帮助我们映射state 中的数据为计算属性

```js
computed: {
//借助mapState生成计算属性：sum、school、subject（对象写法）
...mapState({sum:'sum',school:'school',subject:'subject'}),
//借助mapState生成计算属性：sum、school、subject（数组写法）
...mapState(['sum','school','subject']),
},
```

2. mapGetters方法：用于帮助我们映射getters 中的数据为计算属性

```js
computed: {
//借助mapGetters生成计算属性：bigSum（对象写法）
...mapGetters({bigSum:'bigSum'}),
//借助mapGetters生成计算属性：bigSum（数组写法）
...mapGetters(['bigSum'])
},
```

3. mapActions方法：用于帮助我们生成与actions 对话的方法，即：包含$store.dispatch(xxx)

的函数

```js
methods:{
//靠mapActions生成：incrementOdd、incrementWait（对象形式）
...mapActions({incrementOdd:'jiaOdd',incrementWait:'jiaWait'})
//靠mapActions生成：incrementOdd、incrementWait（数组形式）
...mapActions(['jiaOdd','jiaWait'])
}
```

4. mapMutations方法：用于帮助我们生成与mutations 对话的方法，即：包含

`$store.commit(xxx)` 的函数

```js
methods:{
//靠mapActions生成：increment、decrement（对象形式）
...mapMutations({increment:'JIA',decrement:'JIAN'}),
//靠mapMutations生成：JIA、JIAN（对象形式）
...mapMutations(['JIA','JIAN']),
}
```

备注：mapActions与mapMutations使用时，若需要传递参数需要：在模板中绑定事件时传递好

参数，否则参数是事件对象。


<!-- PDF 第 44 页 -->

#### 7.模块化+命名空间

1. 目的：让代码更好维护，让多种数据分类更加明确。

2. 修改store.js

```js
constcountAbout= {
namespaced:true,//开启命名空间
state:{x:1},
mutations: { ... },
actions: { ... },
getters: {
bigSum(state){
returnstate.sum*10
    }
  }
}
constpersonAbout= {
namespaced:true,//开启命名空间
state:{ ... },
mutations: { ... },
actions: { ... }
}
conststore=newVuex.Store({
modules: {
countAbout,
personAbout
  }
})
```

3. 开启命名空间后，组件中读取state数据：

```js
//方式一：自己直接读取
this.$store.state.personAbout.list
//方式二：借助mapState读取：
...mapState('countAbout',['sum','school','subject']),
```

4. 开启命名空间后，组件中读取getters数据：

```js
//方式一：自己直接读取
this.$store.getters['personAbout/firstPersonName']
//方式二：借助mapGetters读取：
...mapGetters('countAbout',['bigSum'])
```

5. 开启命名空间后，组件中调用dispatch

```js
//方式一：自己直接dispatch
this.$store.dispatch('personAbout/addPersonWang',person)
//方式二：借助mapActions：
...mapActions('countAbout',{incrementOdd:'jiaOdd',incrementWait:'jiaWait'})
```

6. 开启命名空间后，组件中调用commit


<!-- PDF 第 45 页 -->

![第 45 页截图](./images/vue2/vue2_p45_img1.png)

### 5.2.5 modules

1. 包含多个module

2. 一个module 是一个store 的配置对象

3. 与一个组件（包含有共享数据）对应

## 第 6 章：vue-router

### 6.1 相关理解

#### 6.1.1 vue-router 的理解

vue 的一个插件库，专门用来实现SPA 应用

#### 6.1.2 对SPA 应用的理解

1. 单页Web 应用（singlepage web application，SPA）。

2. 整个应用只有一个完整的页面。

3. 点击页面中的导航链接不会刷新页面，只会做页面的局部更新。

4. 数据需要通过ajax 请求获取。


<!-- PDF 第 46 页 -->

#### 6.1.3 路由的理解

1. 什么是路由?

1. 一个路由就是一组映射关系（key - value）

2. key 为路径,value 可能是function 或component

2. 路由分类

1. 后端路由：

1) 理解：value 是function, 用于处理客户端提交的请求。

2) 工作过程：服务器接收到一个请求时, 根据请求路径找到匹配的函数

来处理请求, 返回响应数据。

2. 前端路由：

1) 理解：value 是component，用于展示页面内容。

2) 工作过程：当浏览器的路径改变时, 对应的组件就会显示。


<!-- PDF 第 47 页 -->

### 6.2 基本路由

#### 6.2.1 效果

![第 47 页截图](./images/vue2/vue2_p47_img1.png)

#### 6.2.2 总结: 编写使用路由的3 步

1. 定义路由组件

2. 注册路由

3. 使用路由


<!-- PDF 第 48 页 -->

### 6.3 嵌套（多级）路由

![第 48 页截图](./images/vue2/vue2_p48_img1.png)

### 6.4 路由传参

![第 48 页截图](./images/vue2/vue2_p48_img2.png)


<!-- PDF 第 49 页 -->

### 6.5 编程式路由导航

![第 49 页截图](./images/vue2/vue2_p49_img1.png)

##### 相关API：

1. this.$router.push(path): 相当于点击路由链接(可以返回到当前路由界面)

2. this.$router.replace(path): 用新路由替换当前路由(不可以返回到当前路由界面)

3. this.$router.back(): 请求(返回)上一个记录路由

4. this.$router.go(-1): 请求(返回)上一个记录路由

5. this.$router.go(1): 请求下一个记录路由


<!-- PDF 第 50 页 -->

```js
//方式一：自己直接commit
this.$store.commit('personAbout/ADD_PERSON',person)
//方式二：借助mapMutations：
...mapMutations('countAbout',{increment:'JIA',decrement:'JIAN'}),
```

### 路由

1. 理解：一个路由（route）就是一组映射关系（key - value），多个路由需要路由器（router）进

行管理。

2. 前端路由：key是路径，value是组件。

#### 1.基本使用

1. 安装vue-router，命令：npm i vue-router

2. 应用插件：Vue.use(VueRouter)

3. 编写router配置项:

```js
//引入VueRouter
importVueRouterfrom'vue-router'
//引入Luyou 组件
importAboutfrom'../components/About'
importHomefrom'../components/Home'
//创建router实例对象，去管理一组一组的路由规则
constrouter=newVueRouter({
routes:[
        {
path:'/about',
component:About
        },
        {
path:'/home',
component:Home
        }
    ]
})
//暴露router
exportdefaultrouter
```

4. 实现切换（active-class可配置高亮样式）

```js
<router-linkactive-class="active"to="/about">About</router-link>
```

5. 指定展示位置

```js
<router-view></router-view>
```


<!-- PDF 第 51 页 -->

#### 2.几个注意点

1. 路由组件通常存放在pages 文件夹，一般组件通常存放在components 文件夹。

2. 通过切换，“隐藏”了的路由组件，默认是被销毁掉的，需要的时候再去挂载。

3. 每个组件都有自己的$route 属性，里面存储着自己的路由信息。

4. 整个应用只有一个router，可以通过组件的$router 属性获取到。

#### 3.多级路由（多级路由）

1. 配置路由规则，使用children配置项：

```js
routes:[
    {
path:'/about',
component:About,
    },
    {
path:'/home',
component:Home,
children:[ //通过children配置子级路由
            {
path:'news', //此处一定不要写：/news
component:News
            },
            {
path:'message',//此处一定不要写：/message
component:Message
            }
        ]
    }
]
```

2. 跳转（要写完整路径）：

```js
<router-linkto="/home/news">News</router-link>
```

#### 4.路由的query参数

1. 传递参数


<!-- PDF 第 52 页 -->

```html
<!-- 跳转并携带query参数，to的字符串写法 -->
<router-link:to="/home/message/detail?id=666&title=你好">跳转</router-link>
<!-- 跳转并携带query参数，to的对象写法 -->
<router-link
:to="{
path:'/home/message/detail',
query:{
id:666,
title:'你好'
}
}"
>跳转</router-link>
```

2. 接收参数：

```js
$route.query.id
$route.query.title
```

#### 5.命名路由

1. 作用：可以简化路由的跳转。

2. 如何使用

1. 给路由命名：

```js
{
path:'/demo',
component:Demo,
children:[
        {
path:'test',
component:Test,
children:[
                {
name:'hello'//给路由命名
path:'welcome',
component:Hello,
                }
            ]
        }
    ]
}
```

2. 简化跳转：

```html
<!--简化前，需要写完整的路径 -->
<router-linkto="/demo/test/welcome">跳转</router-link>
<!--简化后，直接通过名字跳转 -->
<router-link:to="{name:'hello'}">跳转</router-link>
<!--简化写法配合传递参数 -->
<router-link
```


<!-- PDF 第 53 页 -->

```js
:to="{
name:'hello',
query:{
id:666,
title:'你好'
}
}"
>跳转</router-link>
```

#### 6.路由的params参数

1. 配置路由，声明接收params参数

```js
{
path:'/home',
component:Home,
children:[
        {
path:'news',
component:News
        },
        {
component:Message,
children:[
                {
name:'xiangqing',
path:'detail/:id/:title', //使用占位符声明接收params参数
component:Detail
                }
            ]
        }
    ]
}
```

2. 传递参数

```html
<!-- 跳转并携带params参数，to的字符串写法 -->
<router-link:to="/home/message/detail/666/你好">跳转</router-link>
<!-- 跳转并携带params参数，to的对象写法 -->
<router-link
:to="{
name:'xiangqing',
params:{
id:666,
title:'你好'
}
}"
>跳转</router-link>
```

特别注意：路由携带params参数时，若使用to的对象写法，则不能使用path配置项，必须使

用name配置！

3. 接收参数：


<!-- PDF 第 54 页 -->

```js
$route.params.id
$route.params.title
```

#### 7.路由的props配置

作用：让路由组件更方便的收到参数

```js
{
name:'xiangqing',
path:'detail/:id',
component:Detail,
//第一种写法：props值为对象，该对象中所有的key-value的组合最终都会通过props传给Detail组
件
// props:{a:900}
//第二种写法：props值为布尔值，布尔值为true，则把路由收到的所有params参数通过props传给
Detail组件
// props:true
//第三种写法：props值为函数，该函数返回的对象中每一组key-value都会通过props传给Detail组
件
props(route){
return {
id:route.query.id,
title:route.query.title
        }
    }
}
```

8. `<router-link>` 的replace属性

1. 作用：控制路由跳转时操作浏览器历史记录的模式

2. 浏览器的历史记录有两种写入方式：分别为push 和replace ，push 是追加历史记录，replace

是替换当前记录。路由跳转时候默认为`push`

3. 如何开启replace 模式：`<router-link replace .......>`News`</router-link>`

#### 9.编程式路由导航

1. 作用：不借助`<router-link>` 实现路由跳转，让路由跳转更加灵活

2. 具体编码：

```js
//$router的两个API
this.$router.push({
name:'xiangqing',
params:{
id:xxx,
title:xxx
        }
})
this.$router.replace({
```


<!-- PDF 第 55 页 -->

```js
name:'xiangqing',
params:{
id:xxx,
title:xxx
        }
})
this.$router.forward() //前进
this.$router.back() //后退
this.$router.go() //可前进也可后退
```

#### 10.缓存路由组件

1. 作用：让不展示的路由组件保持挂载，不被销毁。

2. 具体编码：

```js
<keep-aliveinclude="News">
<router-view></router-view>
</keep-alive>
```

#### 11.两个新的生命周期钩子

1. 作用：路由组件所独有的两个钩子，用于捕获路由组件的激活状态。

2. 具体名字：

1. activated 路由组件被激活时触发。

2. deactivated 路由组件失活时触发。

#### 12.路由守卫

1. 作用：对路由进行权限控制

2. 分类：全局守卫、独享守卫、组件内守卫

3. 全局守卫:

```js
//全局前置守卫：初始化时执行、每次路由切换前执行
router.beforeEach((to,from,next)=>{
console.log('beforeEach',to,from)
if(to.meta.isAuth){ //判断当前路由是否需要进行权限控制
if(localStorage.getItem('school') ==='atguigu'){ //权限控制的具体规则
next() //放行
        }else{
alert('暂无权限查看')
// next({name:'guanyu'})
        }
    }else{
next() //放行
    }
})
//全局后置守卫：初始化时执行、每次路由切换后执行
router.afterEach((to,from)=>{
console.log('afterEach',to,from)
if(to.meta.title){
```


<!-- PDF 第 56 页 -->

```js
document.title=to.meta.title//修改网页的title
    }else{
document.title='vue_test'
    }
})
```

4. 独享守卫:

```js
beforeEnter(to,from,next){
console.log('beforeEnter',to,from)
if(to.meta.isAuth){ //判断当前路由是否需要进行权限控制
if(localStorage.getItem('school') ==='atguigu'){
next()
        }else{
alert('暂无权限查看')
// next({name:'guanyu'})
        }
    }else{
next()
    }
}
```

5. 组件内守卫：

```js
//进入守卫：通过路由规则，进入该组件时被调用
beforeRouteEnter (to, from, next) {
},
//离开守卫：通过路由规则，离开该组件时被调用
beforeRouteLeave (to, from, next) {
}
```

#### 13.路由器的两种工作模式

1. 对于一个url来说，什么是hash值？—— #及其后面的内容就是hash值。

2. hash值不会包含在 HTTP 请求中，即：hash值不会带给服务器。

3. hash模式：

1. 地址中永远带着#号，不美观。

2. 若以后将地址通过第三方手机app分享，若app校验严格，则地址会被标记为不合法。

3. 兼容性较好。

4. history模式：

1. 地址干净，美观。

2. 兼容性和hash模式相比略差。

3. 应用部署上线时需要后端人员支持，解决刷新页面服务端404的问题。


<!-- PDF 第 57 页 -->

## 第 7 章：Vue UI 组件库

### 7.1 移动端常用UI 组件库

1. Vanthttps://youzan.github.io/vant

2. Cube UIhttps://didi.github.io/cube-ui

3. Mint UIhttp://mint-ui.github.io

### 7.2 PC 端常用UI 组件库

1. Element UIhttps://element.eleme.cn

2. IView UIhttps://www.iviewui.com