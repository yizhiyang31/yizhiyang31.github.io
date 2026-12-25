import { fileURLToPath } from "node:url";
import { container } from "@mdit/plugin-container";
import { viteBundler } from "@vuepress/bundler-vite";
import { defineUserConfig } from "vuepress";
import { hopeTheme } from "vuepress-theme-hope";
import { booksStaticPlugin } from "./plugins/booksStatic";

const catalogTitles: Record<string, string> = {
  "/books/": "书籍",
  "/posts/": "文章",
  "/posts/backend/": "后端",
  "/posts/embedded/": "嵌入式",
  "/posts/embedded/c/": "C 语言基础",
  "/posts/embedded/electronics/": "电子元器件",
  "/posts/backend/golang/": "Golang基础",
  "/posts/backend/golang-core/": "Go语言核心编程",
  "/posts/backend/gin/": "Gin 框架",
  "/posts/backend/mysql/": "MySQL",
  "/posts/backend/mysql-advanced/": "MySQL 高级",
  "/posts/backend/go-zero/": "go-zero",
  "/posts/backend/goframe/": "GoFrame",
  "/posts/backend/dbx/": "DBX",
  "/posts/backend/java/": "Java 基础",
  "/posts/backend/linux/": "Linux 课程",
  "/posts/backend/redis-mindmap/": "Redis7 实战",
  "/posts/backend/redis-mindmap/beginner/": "零基础小白",
  "/posts/backend/redis-mindmap/advanced-topics/": "大厂高阶篇",
  "/posts/ai/": "人工智能",
  "/posts/ai/nlp/": "NLP",
  "/posts/ai/LangGraph/": "LangGraph",
  "/posts/ai/data-analysis/": "数据分析大模型笔记",
  "/posts/frontend/": "前端",
  "/posts/frontend/html-css-ppt/": "HTML + CSS 课件",
  "/posts/frontend/vue3/": "Vue3 学习笔记",
  "/posts/frontend/node/": "Node.js",
  "/posts/frontend/javascript-modularization/": "JavaScript 模块化规范",
  "/posts/frontend/promise/": "Promise 从入门到自定义",
  "/posts/frontend/react/": "React 全家桶",
  "/posts/frontend/react-router6/": "React Router 6 快速上手",
  "/posts/dataStructure/": "数据结构",
  "/posts/dataStructure/algorithm/": "算法",
  "/posts/dataStructure/designPattern/": "设计模式",
  "/posts/engineering/": "工程化",
  "/posts/engineering/git/": "Git",
  "/tools/": "工具",
};

const slugMap: Record<string, string> = {
  前端: "frontend",
  后端: "backend",
  VuePress: "vuepress",
  "Theme Hope": "theme-hope",
  工程化: "engineering",
  部署: "deploy",
  博客: "blog",
  JavaScript: "javascript",
  Promise: "promise",
  模块化: "modularization",
  CommonJS: "commonjs",
  AMD: "amd",
  CMD: "cmd",
  异步编程: "async",
  CSS: "css",
  响应式: "responsive",
  "Node.js": "nodejs",
  API: "api",
  MySQL: "mysql",
  数据库: "database",
  性能优化: "performance",
  HTTP: "http",
  Git: "git",
  GitHub: "github",
  "GitHub Actions": "github-actions",
  "GitHub Pages": "github-pages",
  "CI/CD": "ci-cd",
  "学习笔记": "notes",
  Go: "go",
  Gin: "gin",
  "go-zero": "go-zero",
  GoFrame: "goframe",
  "数据类型": "datatype",
  "并发": "concurrency",
  "泛型": "generics",
  webpack: "webpack",
  "前端工程化": "frontend-engineering",
  人工智能: "ai",
  大模型: "llm",
  NLP: "nlp",
  "C语言": "c",
  数据结构: "dataStructure",
  算法: "algorithm",
  设计模式: "designPattern",
  快速排序: "quick-sort",
  简单工厂: "simple-factory",
};

const slugify = (name: string): string =>
  slugMap[name] ?? name.replace(/\s+/g, "-").replace(/[:?*|\\/<>]/g, "").toLowerCase();

const displayNames: Record<string, string> = {};
Object.entries(slugMap).forEach(([name, slug]) => {
  displayNames[name] = name;
  displayNames[slug] = name;
});

const cArticles = [
  { text: "第 1 章 C 语言入门", link: "/posts/embedded/c/01-c-intro.html" },
  { text: "第 2 章 变量与进制", link: "/posts/embedded/c/04-variables-and-radix.html" },
  { text: "第 3 章 运算符与流程控制", link: "/posts/embedded/c/05-operators-and-flow.html" },
  { text: "第 4 章 数组", link: "/posts/embedded/c/06-arrays.html" },
  { text: "第 5 章 指针", link: "/posts/embedded/c/07-pointers.html" },
  { text: "第 6 章 函数", link: "/posts/embedded/c/08-functions.html" },
  { text: "第 7 章 结构体与共用体", link: "/posts/embedded/c/09-structs-and-unions.html" },
  { text: "第 8 章 C 语言常用函数", link: "/posts/embedded/c/10-common-functions.html" },
  { text: "第 9 章 文件操作", link: "/posts/embedded/c/11-file-operations.html" },
  { text: "附录 CLion 的使用", link: "/posts/embedded/c/02-clion.html" },
  { text: "附录 MinGW 的安装与配置", link: "/posts/embedded/c/03-mingw.html" },
];

const cSidebar = [
  {
    text: "C 语言基础",
    prefix: "/posts/embedded/c/",
    collapsible: true,
    children: cArticles,
  },
];

const electronicsArticles = [
  { text: "第 1 章 电学基础", link: "/posts/embedded/electronics/01-electricity-fundamentals.html" },
  { text: "第 2 章 常见电子元器件", link: "/posts/embedded/electronics/02-common-components.html" },
  { text: "第 3 章 半导体", link: "/posts/embedded/electronics/03-semiconductors.html" },
];

const electronicsSidebar = [
  {
    text: "电子元器件零基础入门",
    prefix: "/posts/embedded/electronics/",
    collapsible: true,
    children: electronicsArticles,
  },
];

// 嵌入式栏目的统一侧边栏：C 语言基础与电子元器件零基础入门两个平级分组
const embeddedSidebar = [...cSidebar, ...electronicsSidebar];

const algorithmArticles = [
  {
    text: "快速排序笔记",
    link: "/posts/dataStructure/algorithm/快速排序笔记.html",
  },
];

const designPatternArticles = [
  {
    text: "简单工厂模式笔记",
    link: "/posts/dataStructure/designPattern/简单工厂模式笔记.html",
  },
];

const dataStructureSidebar = [
  {
    text: "算法",
    prefix: "/posts/dataStructure/algorithm/",
    collapsible: true,
    children: algorithmArticles,
  },
  {
    text: "设计模式",
    prefix: "/posts/dataStructure/designPattern/",
    collapsible: true,
    children: designPatternArticles,
  },
];

const golangArticles = [
  { text: "Go 语言介绍与环境搭建", link: "/posts/backend/golang/01-go-intro-and-setup.html" },
  { text: "变量、常量与命名规范", link: "/posts/backend/golang/02-variables-and-constants.html" },
  { text: "基本数据类型", link: "/posts/backend/golang/03-basic-data-types.html" },
  { text: "类型转换与运算符", link: "/posts/backend/golang/04-type-conversion-and-operators.html" },
  { text: "流程控制", link: "/posts/backend/golang/05-control-flow.html" },
  { text: "数组", link: "/posts/backend/golang/06-arrays.html" },
  { text: "切片", link: "/posts/backend/golang/07-slices.html" },
  { text: "排序与 sort 包", link: "/posts/backend/golang/08-sort.html" },
  { text: "map 详解", link: "/posts/backend/golang/09-map.html" },
  { text: "指针", link: "/posts/backend/golang/10-pointer.html" },
  { text: "函数详解", link: "/posts/backend/golang/11-functions.html" },
  { text: "time 包与日期函数", link: "/posts/backend/golang/12-time.html" },
  { text: "结构体详解", link: "/posts/backend/golang/13-struct.html" },
  { text: "结构体与 JSON 相互转换", link: "/posts/backend/golang/14-json.html" },
  { text: "包管理与 go mod", link: "/posts/backend/golang/15-gomod-and-packages.html" },
  { text: "接口详解", link: "/posts/backend/golang/16-interface.html" },
  { text: "goroutine 与 channel 并发", link: "/posts/backend/golang/17-concurrency.html" },
  { text: "反射", link: "/posts/backend/golang/18-reflect.html" },
  { text: "文件与目录操作", link: "/posts/backend/golang/19-file-operations.html" },
  { text: "泛型", link: "/posts/backend/golang/20-generics.html" },
];

const golangCoreArticles = [
  { text: "第 1 章 GOLANG 开山篇", link: "/posts/backend/golang-core/01-golang-intro.html" },
  { text: "第 2 章 GOLANG 的概述", link: "/posts/backend/golang-core/02-golang-overview.html" },
  { text: "第 3 章 GOLANG 变量", link: "/posts/backend/golang-core/03-golang-variables.html" },
  { text: "第 4 章 运算符", link: "/posts/backend/golang-core/04-operators.html" },
  { text: "第 5 章 程序流程控制", link: "/posts/backend/golang-core/05-control-flow.html" },
  {
    text: "第 6 章 函数、包和错误处理",
    link: "/posts/backend/golang-core/06-functions-packages-errors.html",
  },
  { text: "第 7 章 数组与切片", link: "/posts/backend/golang-core/07-arrays-and-slices.html" },
  { text: "第 8 章 排序和查找", link: "/posts/backend/golang-core/08-sorting-and-searching.html" },
  { text: "第 9 章 MAP", link: "/posts/backend/golang-core/09-map.html" },
  { text: "第 10 章 面向对象编程(上)", link: "/posts/backend/golang-core/10-oop-part1.html" },
  { text: "第 11 章 面向对象编程(下)", link: "/posts/backend/golang-core/11-oop-part2.html" },
  {
    text: "第 12 章 项目1-家庭收支记账软件项目",
    link: "/posts/backend/golang-core/12-project-household-accounting.html",
  },
  {
    text: "第 13 章 项目2-客户信息关系系统",
    link: "/posts/backend/golang-core/13-project-customer-management.html",
  },
  { text: "第 14 章 文件操作", link: "/posts/backend/golang-core/14-file-operations.html" },
  { text: "第 15 章 单元测试", link: "/posts/backend/golang-core/15-unit-testing.html" },
  {
    text: "第 16 章 GOROUTINE 和 CHANNEL",
    link: "/posts/backend/golang-core/16-goroutine-and-channel.html",
  },
  { text: "第 17 章 反射", link: "/posts/backend/golang-core/17-reflection.html" },
  { text: "第 18 章 TCP 编程", link: "/posts/backend/golang-core/18-tcp-programming.html" },
  { text: "第 19 章 REDIS 的使用", link: "/posts/backend/golang-core/19-redis.html" },
  { text: "第 20 章 数据结构", link: "/posts/backend/golang-core/20-data-structures.html" },
];

const ginArticles = [
  { text: "介绍与环境搭建", link: "/posts/backend/gin/01-intro-and-setup.html" },
  { text: "路由详解", link: "/posts/backend/gin/02-routing.html" },
  { text: "HTML 模板渲染与静态文件", link: "/posts/backend/gin/03-template-and-static.html" },
  { text: "控制器与中间件", link: "/posts/backend/gin/04-controller-and-middleware.html" },
  { text: "文件上传与 Cookie/Session", link: "/posts/backend/gin/05-file-upload-and-cookie-session.html" },
  { text: "GORM 操作 MySQL", link: "/posts/backend/gin/06-gorm.html" },
  { text: "GORM 关联查询、事务与配置", link: "/posts/backend/gin/07-gorm-relations-and-config.html" },
];

const mysqlBasicArticles = [
  { text: "数据库概述", link: "/posts/backend/mysql/01-database-overview.html" },
  { text: "MySQL 环境搭建", link: "/posts/backend/mysql/02-mysql-setup.html" },
  { text: "基本的 SELECT 语句", link: "/posts/backend/mysql/03-basic-select.html" },
  { text: "运算符", link: "/posts/backend/mysql/04-operators.html" },
  { text: "排序与分页", link: "/posts/backend/mysql/05-sorting-and-paging.html" },
  { text: "多表查询", link: "/posts/backend/mysql/06-joins.html" },
  { text: "单行函数", link: "/posts/backend/mysql/07-single-row-functions.html" },
  { text: "聚合函数", link: "/posts/backend/mysql/08-aggregate-functions.html" },
  { text: "子查询", link: "/posts/backend/mysql/09-subqueries.html" },
  { text: "创建和管理表", link: "/posts/backend/mysql/10-create-and-manage-tables.html" },
  { text: "数据处理之增删改", link: "/posts/backend/mysql/11-dml.html" },
  { text: "MySQL 数据类型精讲", link: "/posts/backend/mysql/12-data-types.html" },
  { text: "约束", link: "/posts/backend/mysql/13-constraints.html" },
  { text: "视图", link: "/posts/backend/mysql/14-views.html" },
  { text: "存储过程与函数", link: "/posts/backend/mysql/15-stored-procedures-and-functions.html" },
  { text: "变量、流程控制与游标", link: "/posts/backend/mysql/16-variables-control-flow-cursors.html" },
  { text: "触发器", link: "/posts/backend/mysql/17-triggers.html" },
  { text: "MySQL 8 其它新特性", link: "/posts/backend/mysql/18-mysql8-new-features.html" },
];

const mysqlAdvancedArticles: { text: string; link: string }[] = [
  { text: "第01章 Linux下MySQL的安装与使用", link: "/posts/backend/mysql-advanced/01-linux-installation-and-usage.html" },
  { text: "第02章 MySQL的数据目录", link: "/posts/backend/mysql-advanced/02-mysql-data-directory.html" },
  { text: "第03章 用户与权限管理", link: "/posts/backend/mysql-advanced/03-users-and-privileges.html" },
  { text: "第04章 逻辑架构", link: "/posts/backend/mysql-advanced/04-logical-architecture.html" },
  { text: "第05章 存储引擎", link: "/posts/backend/mysql-advanced/05-storage-engines.html" },
  { text: "第06章 索引的数据结构", link: "/posts/backend/mysql-advanced/06-index-data-structures.html" },
  { text: "第07章 InnoDB数据存储结构", link: "/posts/backend/mysql-advanced/07-innodb-data-storage-structure.html" },
  { text: "第08章 索引的创建与设计原则", link: "/posts/backend/mysql-advanced/08-index-creation-and-design.html" },
  { text: "第09章 性能分析工具的使用", link: "/posts/backend/mysql-advanced/09-performance-analysis-tools.html" },
  { text: "第10章 索引优化与查询优化", link: "/posts/backend/mysql-advanced/10-index-optimization-and-query-optimization.html" },
  { text: "第11章 数据库的设计规范", link: "/posts/backend/mysql-advanced/11-database-design-norms.html" },
  { text: "第12章 数据库其它调优策略", link: "/posts/backend/mysql-advanced/12-other-database-tuning-strategies.html" },
  { text: "第13章 事务基础知识", link: "/posts/backend/mysql-advanced/13-transaction-fundamentals.html" },
  { text: "第14章 MySQL事务日志", link: "/posts/backend/mysql-advanced/14-mysql-transaction-logs.html" },
  { text: "第15章 锁", link: "/posts/backend/mysql-advanced/15-locks.html" },
  { text: "第16章 多版本并发控制", link: "/posts/backend/mysql-advanced/16-mvcc.html" },
  { text: "第17章 其它数据库日志", link: "/posts/backend/mysql-advanced/17-other-database-logs.html" },
  { text: "第18章 主从复制", link: "/posts/backend/mysql-advanced/18-master-slave-replication.html" },
  { text: "第19章 数据库备份与恢复", link: "/posts/backend/mysql-advanced/19-backup-and-recovery.html" },
];

const mysqlSidebar = {
  text: "MySQL",
  prefix: "/posts/backend/mysql/",
  collapsible: true,
  children: [
    {
      text: "基础",
      collapsible: true,
      children: mysqlBasicArticles,
    },
    {
      text: "高级",
      collapsible: true,
      children: mysqlAdvancedArticles,
    },
  ],
};

const goZeroArticles = [
  { text: "框架介绍与环境安装", link: "/posts/backend/go-zero/01-intro-and-setup.html" },
  { text: "项目创建与 API 语法", link: "/posts/backend/go-zero/02-project-and-api-syntax.html" },
  { text: "API 实战", link: "/posts/backend/go-zero/03-api-practice.html" },
  { text: "gRPC 微服务快速上手", link: "/posts/backend/go-zero/04-microservice.html" },
  { text: "集成 MySQL（sqlx）", link: "/posts/backend/go-zero/05-sqlx.html" },
  { text: "集成 GORM", link: "/posts/backend/go-zero/06-gorm.html" },
  { text: "关联查询、统一响应与 JWT", link: "/posts/backend/go-zero/07-relations-response-and-jwt.html" },
];

const goFrameArticles = [
  { text: "环境搭建与路由", link: "/posts/backend/goframe/01-setup-and-routing.html" },
  { text: "请求输入与响应输出", link: "/posts/backend/goframe/02-request-and-response.html" },
  { text: "数据库与 ORM", link: "/posts/backend/goframe/03-database.html" },
  { text: "模板引擎与静态资源", link: "/posts/backend/goframe/04-template-engine.html" },
  { text: "文件上传下载与数据校验", link: "/posts/backend/goframe/05-upload-and-validation.html" },
  { text: "Cookie、Session、JWT 与中间件", link: "/posts/backend/goframe/06-cookie-session-jwt-and-middleware.html" },
  { text: "常用组件、接口文档与构建打包", link: "/posts/backend/goframe/07-components-docs-and-build.html" },
  { text: "实战：图书管理 API", link: "/posts/backend/goframe/08-book-api-practice.html" },
];

const javaArticles = [
  { text: "第 1 章 Java 语言概述", link: "/posts/backend/java/01-java-overview.html" },
  { text: "第 2 章 变量与运算符", link: "/posts/backend/java/02-variables-operators.html" },
  { text: "第 3 章 流程控制语句", link: "/posts/backend/java/03-control-flow.html" },
  { text: "第 4 章 IntelliJ IDEA 常用快捷键一览表", link: "/posts/backend/java/04-idea-shortcuts.html" },
  { text: "第 4 章 IDEA 的安装与使用（上）", link: "/posts/backend/java/05-idea-setup-part1.html" },
  { text: "第 4 章 IDEA 的安装与使用（下）", link: "/posts/backend/java/06-idea-setup-part2.html" },
  { text: "第 5 章 数组", link: "/posts/backend/java/07-arrays.html" },
  { text: "第 7 章 面向对象编程（进阶）", link: "/posts/backend/java/08-oop-advanced.html" },
  { text: "第 8 章 面向对象编程（高级）", link: "/posts/backend/java/09-oop-advanced2.html" },
  { text: "第 9 章 异常处理", link: "/posts/backend/java/10-exception-handling.html" },
  { text: "第 10 章 多线程", link: "/posts/backend/java/11-multithreading.html" },
  { text: "第 11 章 常用类和基础 API", link: "/posts/backend/java/12-common-classes-api.html" },
  { text: "第 12 章 集合框架", link: "/posts/backend/java/13-collection-framework.html" },
  { text: "第 13 章 泛型", link: "/posts/backend/java/14-generics.html" },
  { text: "第 14 章 数据结构与集合源码", link: "/posts/backend/java/15-data-structures-collection-source.html" },
  { text: "第 15 章 File 类与 IO 流", link: "/posts/backend/java/16-file-and-io.html" },
  { text: "第 16 章 网络编程", link: "/posts/backend/java/17-network-programming.html" },
  { text: "第 17 章 反射机制", link: "/posts/backend/java/18-reflection.html" },
  { text: "第 18 章 JDK8-17 新特性（上）", link: "/posts/backend/java/19-jdk8-17-part1.html" },
  { text: "第 18 章 JDK8-17 新特性（下）", link: "/posts/backend/java/20-jdk8-17-part2.html" },
];

const javaSidebar = [
  {
    text: "Java 基础",
    prefix: "/posts/backend/java/",
    collapsible: true,
    children: javaArticles,
  },
];

const linuxArticles = [
  { text: "第 1 章 Linux 开山篇", link: "/posts/backend/linux/01-linux-intro.html" },
  { text: "第 2 章 基础篇 Linux 入门", link: "/posts/backend/linux/02-linux-basics.html" },
  { text: "第 3 章 基础篇 VM 和 Linux 系统(CentOS)安装", link: "/posts/backend/linux/03-vm-centos-install.html" },
  { text: "第 4 章 基础篇 Linux 的目录结构", link: "/posts/backend/linux/04-directory-structure.html" },
  { text: "第 5 章 实操篇远程登录 Linux 系统", link: "/posts/backend/linux/05-remote-login.html" },
  { text: "第 6 章 实操篇 vi 和 vim 编辑器", link: "/posts/backend/linux/06-vi-vim-editor.html" },
  { text: "第 7 章 实操篇开机、重启和用户登录注销", link: "/posts/backend/linux/07-shutdown-and-login.html" },
  { text: "第 8 章 实操篇用户管理", link: "/posts/backend/linux/08-user-management.html" },
  { text: "第 9 章 实操篇实用指令", link: "/posts/backend/linux/09-practical-commands.html" },
  { text: "第 10 章 实操篇组管理和权限管理", link: "/posts/backend/linux/10-group-permission.html" },
  { text: "第 11 章 实操篇 crond 任务调度", link: "/posts/backend/linux/11-crond-scheduling.html" },
  { text: "第 12 章 实操篇 Linux 磁盘分区、挂载", link: "/posts/backend/linux/12-disk-partition-mount.html" },
  { text: "第 13 章 实操篇网络配置", link: "/posts/backend/linux/13-network-configuration.html" },
  { text: "第 14 章 实操篇进程管理", link: "/posts/backend/linux/14-process-management.html" },
  { text: "第 15 章 实操篇 RPM 和 YUM", link: "/posts/backend/linux/15-rpm-and-yum.html" },
  { text: "第 16 章 JavaEE 定制篇搭建 JavaEE 环境", link: "/posts/backend/linux/16-javaee-environment.html" },
  { text: "第 17 章 大数据定制篇 Shell 编程", link: "/posts/backend/linux/17-shell-programming.html" },
  { text: "第 18 章 Python 定制篇开发平台 Ubuntu", link: "/posts/backend/linux/18-ubuntu-platform.html" },
  { text: "第 19 章 Python 定制篇 apt 软件管理和远程登录", link: "/posts/backend/linux/19-apt-and-remote-login.html" },
];

const linuxSidebar = [
  {
    text: "Linux 课程",
    prefix: "/posts/backend/linux/",
    collapsible: true,
    children: linuxArticles,
  },
];

const redisBeginnerArticles = [
  { text: "Redis入门概述", link: "/posts/backend/redis-mindmap/beginner/02-redis-introduction.html" },
  { text: "Redis安装配置", link: "/posts/backend/redis-mindmap/beginner/03-redis-installation-and-config.html" },
  { text: "Redis10大数据类型", link: "/posts/backend/redis-mindmap/beginner/04-redis-10-data-types.html" },
  { text: "Redis持久化", link: "/posts/backend/redis-mindmap/beginner/05-redis-persistence.html" },
  { text: "Redis事务", link: "/posts/backend/redis-mindmap/beginner/06-redis-transactions.html" },
  { text: "Redis管道", link: "/posts/backend/redis-mindmap/beginner/07-redis-pipeline.html" },
  { text: "Redis发布订阅", link: "/posts/backend/redis-mindmap/beginner/08-redis-pub-sub.html" },
  { text: "Redis复制(replica)", link: "/posts/backend/redis-mindmap/beginner/09-redis-replication.html" },
  { text: "Redis哨兵(sentinel)", link: "/posts/backend/redis-mindmap/beginner/10-redis-sentinel.html" },
  { text: "Redis集群(cluster)", link: "/posts/backend/redis-mindmap/beginner/11-redis-cluster.html" },
  { text: "SpringBoot集成Redis", link: "/posts/backend/redis-mindmap/beginner/12-spring-boot-integration.html" },
];

const redisAdvancedArticles = [
  { text: "Redis单线程 VS 多线程(入门篇)", link: "/posts/backend/redis-mindmap/advanced-topics/01-redis-single-vs-multi-thread.html" },
  { text: "BigKey", link: "/posts/backend/redis-mindmap/advanced-topics/02-BigKey.html" },
  { text: "缓存双写一致性之更新策略探讨", link: "/posts/backend/redis-mindmap/advanced-topics/03-cache-double-write-update-strategies.html" },
  { text: "Redis与MySQL数据双写一致性工程落地案例", link: "/posts/backend/redis-mindmap/advanced-topics/04-redis-mysql-double-write-consistency.html" },
  { text: "案例落地实战bitmap/hyperloglog/GEO", link: "/posts/backend/redis-mindmap/advanced-topics/05-bitmap-hyperloglog-geo.html" },
  { text: "布隆过滤器BloomFilter", link: "/posts/backend/redis-mindmap/advanced-topics/06-bloom-filter.html" },
  { text: "缓存预热+缓存雪崩+缓存击穿+缓存穿透", link: "/posts/backend/redis-mindmap/advanced-topics/07-cache-warmup-avalanche-breakdown-penetration.html" },
  { text: "手写Redis分布式锁", link: "/posts/backend/redis-mindmap/advanced-topics/08-redis-distributed-lock.html" },
  { text: "Redlock算法和底层源码分析", link: "/posts/backend/redis-mindmap/advanced-topics/09-redlock-algorithm-and-source-analysis.html" },
  { text: "Redis经典五大类型源码及底层实现", link: "/posts/backend/redis-mindmap/advanced-topics/10-redis-five-data-types-internals.html" },
  { text: "Redis为什么快?高性能设计之epoll和IO多路复用深度解析", link: "/posts/backend/redis-mindmap/advanced-topics/11-redis-high-performance-epoll-io-multiplexing.html" },
  { text: "终章の总结", link: "/posts/backend/redis-mindmap/advanced-topics/12-final-summary.html" },
];

const redisSidebar = {
  text: "Redis7 实战",
  prefix: "/posts/backend/redis-mindmap/",
  collapsible: true,
  children: [
    {
      text: "零基础小白",
      collapsible: true,
      children: redisBeginnerArticles,
    },
    {
      text: "大厂高阶篇",
      collapsible: true,
      children: redisAdvancedArticles,
    },
  ],
};

const nodeArticles = [
  { text: "Buffer（缓冲器）", link: "/posts/frontend/node/01-buffer.html" },
  { text: "fs 模块", link: "/posts/frontend/node/02-fs-module.html" },
  { text: "path 模块", link: "/posts/frontend/node/03-path-module.html" },
  { text: "HTTP 协议", link: "/posts/frontend/node/04-http-protocol.html" },
  { text: "Node.js 模块化", link: "/posts/frontend/node/05-nodejs-modularization.html" },
  { text: "包管理工具", link: "/posts/frontend/node/06-package-managers.html" },
  { text: "nvm", link: "/posts/frontend/node/07-nvm.html" },
  { text: "express 框架", link: "/posts/frontend/node/08-express-framework.html" },
  { text: "MongoDB", link: "/posts/frontend/node/09-mongodb.html" },
  { text: "接口", link: "/posts/frontend/node/10-api.html" },
  { text: "会话控制", link: "/posts/frontend/node/11-session-control.html" },
];

const backendSeriesSidebar = [
  {
    text: "Go语言核心编程",
    prefix: "/posts/backend/golang-core/",
    collapsible: true,
    children: golangCoreArticles,
  },
  { text: "Golang基础", prefix: "/posts/backend/golang/", collapsible: true, children: golangArticles },
  { text: "Gin 框架", prefix: "/posts/backend/gin/", collapsible: true, children: ginArticles },
  { text: "GoFrame", prefix: "/posts/backend/goframe/", collapsible: true, children: goFrameArticles },
  mysqlSidebar,
  { text: "go-zero", prefix: "/posts/backend/go-zero/", collapsible: true, children: goZeroArticles },
  ...javaSidebar,
  ...linuxSidebar,
  redisSidebar,
  { text: "DBX 最佳实践", link: "/posts/backend/dbx/dbx-best-practices.html" },
];

const pythonArticles = [
  { text: "第 1 章 必备基础知识", link: "/posts/ai/python/01-fundamentals.html" },
  { text: "第 2 章 初识 Python", link: "/posts/ai/python/02-first-python.html" },
  { text: "第 3 章 Python 核心基础", link: "/posts/ai/python/03-core-basics.html" },
  { text: "第 4 章 流程控制语句", link: "/posts/ai/python/04-control-flow.html" },
  { text: "第 5 章 函数入门", link: "/posts/ai/python/05-functions.html" },
  { text: "第 6 章 数据容器", link: "/posts/ai/python/06-data-containers.html" },
  { text: "第 7 章 面向对象", link: "/posts/ai/python/07-oop.html" },
  { text: "第 8 章 函数进阶", link: "/posts/ai/python/08-advanced-functions.html" },
  { text: "第 9 章 错误与异常", link: "/posts/ai/python/09-errors.html" },
  { text: "第 10 章 模块与包", link: "/posts/ai/python/10-modules.html" },
  { text: "第 11 章 迭代器 vs 生成器", link: "/posts/ai/python/11-iterators-generators.html" },
  { text: "第 12 章 文件操作", link: "/posts/ai/python/12-file-io.html" },
  { text: "第 13 章 进程与线程", link: "/posts/ai/python/13-process-thread.html" },
  { text: "第 14 章 协程", link: "/posts/ai/python/14-coroutine.html" },
];

// 各分组使用实际目录前缀，避免所有分组同时被判定为 active
const pythonSidebar = [
  {
    text: "Python 基础",
    prefix: "/posts/ai/python/",
    collapsible: true,
    expanded: false,
    children: pythonArticles,
  },
];

const nlpArticles = [
  { text: "第 1 章 NLP 导论", link: "/posts/ai/nlp/01-nlp-intro.html" },
  { text: "第 2 章 环境准备", link: "/posts/ai/nlp/02-environment-setup.html" },
  { text: "第 3 章 文本表示", link: "/posts/ai/nlp/03-text-representation.html" },
  { text: "第 4 章 传统序列模型", link: "/posts/ai/nlp/04-sequential-models.html" },
  { text: "第 5 章 Seq2Seq 模型", link: "/posts/ai/nlp/05-seq2seq.html" },
  { text: "第 6 章 Attention 机制", link: "/posts/ai/nlp/06-attention.html" },
  { text: "第 7 章 Transformer 模型", link: "/posts/ai/nlp/07-transformer.html" },
  { text: "第 8 章 预训练模型", link: "/posts/ai/nlp/08-pretrained-models.html" },
  { text: "第 9 章 附录", link: "/posts/ai/nlp/09-appendix.html" },
];

const nlpSidebar = [
  {
    text: "NLP",
    prefix: "/posts/ai/nlp/",
    collapsible: true,
    expanded: false,
    children: nlpArticles,
  },
];

const mathArticles = [
  { text: "第 1 章 高等数学", link: "/posts/ai/math/01-calculus.html" },
  { text: "第 2 章 线性代数", link: "/posts/ai/math/02-linear-algebra.html" },
  { text: "第 3 章 概率论", link: "/posts/ai/math/03-probability.html" },
];

const mathSidebar = [
  {
    text: "数学基础",
    prefix: "/posts/ai/math/",
    collapsible: true,
    expanded: false,
    children: mathArticles,
  },
];

const dlArticles = [
  { text: "第 1 章 深度学习概述", link: "/posts/ai/dl/01-deep-learning-overview.html" },
  { text: "第 2 章 神经网络基础", link: "/posts/ai/dl/02-neural-network-basics.html" },
  { text: "第 3 章 神经网络的学习", link: "/posts/ai/dl/03-neural-network-learning.html" },
  { text: "第 4 章 反向传播算法", link: "/posts/ai/dl/04-backpropagation.html" },
  { text: "第 5 章 学习的技巧", link: "/posts/ai/dl/05-learning-tricks.html" },
  { text: "第 6 章 PyTorch 简介", link: "/posts/ai/dl/06-pytorch-intro.html" },
  { text: "第 7 章 用 PyTorch 进行深度学习", link: "/posts/ai/dl/07-deep-learning-with-pytorch.html" },
  { text: "第 8 章 卷积神经网络", link: "/posts/ai/dl/08-convolutional-neural-network.html" },
  { text: "第 9 章 循环神经网络", link: "/posts/ai/dl/09-recurrent-neural-network.html" },
];

const dlSidebar = [
  {
    text: "深度学习",
    prefix: "/posts/ai/dl/",
    collapsible: true,
    expanded: false,
    children: dlArticles,
  },
];

const mlArticles = [
  { text: "第 1 章 机器学习概述", link: "/posts/ai/ml/01-machine-learning-overview.html" },
  { text: "第 2 章 机器学习基本理论", link: "/posts/ai/ml/02-machine-learning-foundations.html" },
  { text: "第 3 章 KNN 算法", link: "/posts/ai/ml/03-knn.html" },
  { text: "第 4 章 线性回归", link: "/posts/ai/ml/04-linear-regression.html" },
  { text: "第 5 章 逻辑回归", link: "/posts/ai/ml/05-logistic-regression.html" },
  { text: "第 6 章 感知机", link: "/posts/ai/ml/06-perceptron.html" },
  { text: "第 7 章 其他监督学习算法（了解）", link: "/posts/ai/ml/07-other-supervised-learning.html" },
  { text: "第 8 章 无监督学习", link: "/posts/ai/ml/08-unsupervised-learning.html" },
];

const mlSidebar = [
  {
    text: "机器学习",
    prefix: "/posts/ai/ml/",
    collapsible: true,
    expanded: false,
    children: mlArticles,
  },
];

const langChainArticles = [
  { text: "第01章：LangChain使用概述", link: "/posts/ai/langChain/01-LangChain使用概述.html" },
  { text: "第02章：LangChain使用之Model I/O", link: "/posts/ai/langChain/02-LangChain使用之Model IO.html" },
  { text: "第03章：LangChain使用之Chains", link: "/posts/ai/langChain/03-LangChain使用之Chains.html" },
  { text: "第04章：LangChain使用之Memory", link: "/posts/ai/langChain/04-LangChain使用之Memory.html" },
  { text: "第05章：LangChain使用之Tools", link: "/posts/ai/langChain/05-LangChain使用之Tools.html" },
  { text: "第06章：LangChain使用之Agents", link: "/posts/ai/langChain/06-LangChain使用之Agents.html" },
  { text: "第07章：LangChain使用之Retrieval", link: "/posts/ai/langChain/07-LangChain使用之Retrieval.html" },
];

const langChainSidebar = [
  {
    text: "LangChain",
    prefix: "/posts/ai/langChain/",
    collapsible: true,
    expanded: false,
    children: langChainArticles,
  },
];

const langChain2026Articles = [
  { text: "第01章：LangChain 1.2 概述", link: "/posts/ai/langChain(2026）/尚硅谷-01-LangChain概述.html" },
  { text: "第02章：模型的创建与调用", link: "/posts/ai/langChain(2026）/尚硅谷-02-模型的创建与调用.html" },
  { text: "第03章：LangSmith基本使用", link: "/posts/ai/langChain(2026）/尚硅谷-03-LangSmith的使用.html" },
  { text: "第04章：消息与提示词模板", link: "/posts/ai/langChain(2026）/尚硅谷-04-Message与提示词模板.html" },
  { text: "第05章：Tools", link: "/posts/ai/langChain(2026）/尚硅谷-05-Tools.html" },
  { text: "第06章：结构化输出(Structured Output)", link: "/posts/ai/langChain(2026）/尚硅谷-06-结构化输出.html" },
  { text: "第07章：智能体", link: "/posts/ai/langChain(2026）/尚硅谷-07-智能体.html" },
  { text: "第08章：中间件(Middleware)", link: "/posts/ai/langChain(2026）/尚硅谷-08-中间件.html" },
  { text: "第09章：上下文与记忆", link: "/posts/ai/langChain(2026）/尚硅谷-09-上下文与记忆.html" },
  { text: "第10章：RAG（Retrieval）", link: "/posts/ai/langChain(2026）/尚硅谷-10-RAG.html" },
];

const langChain2026Sidebar = [
  {
    text: "LangChain 1.2（2026）",
    prefix: "/posts/ai/langChain(2026）/",
    collapsible: true,
    expanded: false,
    children: langChain2026Articles,
  },
];

const langGraphArticles = [
  { text: "00. 环境配置", link: "/posts/ai/LangGraph/00-环境配置.html" },
  { text: "1. LangGraph总览", link: "/posts/ai/LangGraph/01-LangGraph基础入门.html" },
  { text: "4. 控制流", link: "/posts/ai/LangGraph/02-LangGraph控制流与节点执行.html" },
  { text: "6. 持久化机制和可恢复执行", link: "/posts/ai/LangGraph/03-LangGraph持久化与记忆管理.html" },
  { text: "8. 中断", link: "/posts/ai/LangGraph/04-LangGraph中断与工具与部署.html" },
  { text: "11. 流式执行", link: "/posts/ai/LangGraph/05-LangGraph高级特性.html" },
];

const langGraphSidebar = [
  {
    text: "LangGraph",
    prefix: "/posts/ai/LangGraph/",
    collapsible: true,
    expanded: false,
    children: langGraphArticles,
  },
];

const dataAnalysisArticles = [
  { text: "第 1 章 数据分析概述与环境搭建", link: "/posts/ai/data-analysis/01-overview-and-environment.html" },
  { text: "第 2 章 Numpy科学计算", link: "/posts/ai/data-analysis/02-numpy-scientific-computing.html" },
  { text: "第 3 章 Pandas数据分析", link: "/posts/ai/data-analysis/03-pandas-data-analysis.html" },
  { text: "第 4 章 数据可视化", link: "/posts/ai/data-analysis/04-data-visualization.html" },
];

const dataAnalysisSidebar = [
  {
    text: "数据分析大模型笔记",
    prefix: "/posts/ai/data-analysis/",
    collapsible: true,
    expanded: false,
    children: dataAnalysisArticles,
  },
];

const aiSidebar = [
  ...pythonSidebar,
  ...nlpSidebar,
  ...mathSidebar,
  ...dlSidebar,
  ...mlSidebar,
  ...langChainSidebar,
  ...langChain2026Sidebar,
  ...langGraphSidebar,
  ...dataAnalysisSidebar,
];

const vue3Articles = [
  { text: "1. Vue3 简介", link: "/posts/frontend/vue3/01-vue3-intro.html" },
  { text: "2. 创建 Vue3 工程", link: "/posts/frontend/vue3/02-create-vue3-project.html" },
  { text: "3. Vue3 核心语法", link: "/posts/frontend/vue3/03-core-syntax.html" },
  { text: "4. 路由", link: "/posts/frontend/vue3/04-router.html" },
  { text: "5. Pinia", link: "/posts/frontend/vue3/05-pinia.html" },
  { text: "6. 组件通信", link: "/posts/frontend/vue3/06-component-communication.html" },
  { text: "7. 其它 API", link: "/posts/frontend/vue3/07-other-apis.html" },
  { text: "8. Vue3 新组件", link: "/posts/frontend/vue3/08-new-components.html" },
];

const jsModuleArticles = [
  { text: "模块化概述与导入导出概念", link: "/posts/frontend/javascript-modularization/01-overview-and-concepts.html" },
  { text: "CommonJS 规范", link: "/posts/frontend/javascript-modularization/02-commonjs.html" },
  { text: "ES6 模块化规范", link: "/posts/frontend/javascript-modularization/03-es6-module.html" },
  { text: "AMD 与 CMD 模块化规范", link: "/posts/frontend/javascript-modularization/04-amd-and-cmd.html" },
  { text: "完整版（逐页）", link: "/posts/frontend/javascript-modularization/javascript-modularization-full.html" },
];

const jsModuleSidebar = [
  {
    text: "JavaScript 模块化规范",
    prefix: "/posts/frontend/javascript-modularization/",
    collapsible: true,
    children: jsModuleArticles,
  },
];

const promiseArticles = [
  { text: "第 1 章 准备", link: "/posts/frontend/promise/01-preparation.html" },
  { text: "第 2 章 Promise 的理解和使用", link: "/posts/frontend/promise/02-promise-understanding.html" },
  { text: "第 3 章 自定义 Promise", link: "/posts/frontend/promise/03-custom-promise.html" },
  { text: "第 4 章 async 与 await", link: "/posts/frontend/promise/04-async-await.html" },
  { text: "第 5 章 JS 异步之宏队列与微队列", link: "/posts/frontend/promise/05-event-loop.html" },
  { text: "第 6 章 Promise 相关面试题", link: "/posts/frontend/promise/06-interview-questions.html" },
  { text: "完整版（逐页）", link: "/posts/frontend/promise/promise-full.html" },
];

const promiseSidebar = [
  {
    text: "Promise 从入门到自定义",
    prefix: "/posts/frontend/promise/",
    collapsible: true,
    children: promiseArticles,
  },
];

const reactArticles = [
  { text: "第 1 章 React 入门", link: "/posts/frontend/react/01-react-introduction.html" },
  { text: "第 2 章 React 面向组件编程", link: "/posts/frontend/react/02-component-programming.html" },
  { text: "第 3 章 React 应用（基于 React 脚手架）", link: "/posts/frontend/react/03-react-scaffold.html" },
  { text: "第 4 章 React ajax", link: "/posts/frontend/react/04-react-ajax.html" },
  { text: "第 5 章 React 路由", link: "/posts/frontend/react/05-react-router.html" },
  { text: "第 6 章 React UI 组件库", link: "/posts/frontend/react/06-react-ui-libraries.html" },
  { text: "第 7 章 redux", link: "/posts/frontend/react/07-redux.html" },
  { text: "完整版（逐页）", link: "/posts/frontend/react/react-full.html" },
];

const reactSidebar = [
  {
    text: "React 全家桶",
    prefix: "/posts/frontend/react/",
    collapsible: true,
    children: reactArticles,
  },
];

const reactRouter6Articles = [
  { text: "1.概述", link: "/posts/frontend/react-router6/01-overview.html" },
  { text: "2.Component", link: "/posts/frontend/react-router6/02-components.html" },
  { text: "3.Hooks", link: "/posts/frontend/react-router6/03-hooks.html" },
  { text: "完整版（逐页）", link: "/posts/frontend/react-router6/react-router6-full.html" },
];

const reactRouter6Sidebar = [
  {
    text: "React Router 6 快速上手",
    prefix: "/posts/frontend/react-router6/",
    collapsible: true,
    children: reactRouter6Articles,
  },
];

const miniprogramArticles = [
  { text: "第 1 章 小程序基础知识", link: "/posts/frontend/miniprogram/01-basics.html" },
  { text: "第 2 章 小程序配置文件", link: "/posts/frontend/miniprogram/02-config-files.html" },
  { text: "第 3 章 常用样式和组件", link: "/posts/frontend/miniprogram/03-styles-and-components.html" },
  { text: "第 4 章 事件处理", link: "/posts/frontend/miniprogram/04-events.html" },
  { text: "第 5 章 模板语法", link: "/posts/frontend/miniprogram/05-template-syntax.html" },
  { text: "第 6 章 生命周期", link: "/posts/frontend/miniprogram/06-lifecycle.html" },
  { text: "第 7 章 微信原生 API", link: "/posts/frontend/miniprogram/07-native-api.html" },
  { text: "第 8 章 自定义组件", link: "/posts/frontend/miniprogram/08-custom-components.html" },
  { text: "第 9 章 npm 支持", link: "/posts/frontend/miniprogram/09-npm-support.html" },
  { text: "第 10 章 分包加载", link: "/posts/frontend/miniprogram/10-subpackages.html" },
  { text: "第 11 章 小程序开发能力", link: "/posts/frontend/miniprogram/11-capabilities.html" },
  { text: "第 12 章 框架接口 getApp", link: "/posts/frontend/miniprogram/12-getapp.html" },
  { text: "第 13 章 上线发布", link: "/posts/frontend/miniprogram/13-release.html" },
];

const miniprogramSidebar = [
  {
    text: "微信小程序",
    prefix: "/posts/frontend/miniprogram/",
    collapsible: true,
    children: miniprogramArticles,
  },
];

const htmlCssPptArticles = [
  { text: "课件总览", link: "/posts/frontend/html-css-ppt/" },
  { text: "01 HTML 基础", link: "/posts/frontend/html-css-ppt/01HTML基础.html" },
  { text: "02 表单和 CSS 基础", link: "/posts/frontend/html-css-ppt/02表单和CSS基础.html" },
  { text: "03 盒子模型和浮动", link: "/posts/frontend/html-css-ppt/03盒子模型和浮动.html" },
  { text: "04 核心属性", link: "/posts/frontend/html-css-ppt/04核心属性.html" },
  { text: "05 元素类型和文本溢出", link: "/posts/frontend/html-css-ppt/05元素类型和文本溢出.html" },
  { text: "06 定位、锚点和透明", link: "/posts/frontend/html-css-ppt/06定位锚点透明.html" },
  { text: "07 宽高自适应", link: "/posts/frontend/html-css-ppt/07宽高自适应.html" },
  { text: "08 表格、表单与 BFC", link: "/posts/frontend/html-css-ppt/08表格表单BFC.html" },
  { text: "09 图片整合和浏览器兼容", link: "/posts/frontend/html-css-ppt/09图片整合和浏览器兼容.html" },
  { text: "10 H5 标签和表单", link: "/posts/frontend/html-css-ppt/10H5标签和表单.html" },
  { text: "11 CSS3 的其他属性和选择器", link: "/posts/frontend/html-css-ppt/11CSS3的其他属性和选择器.html" },
  { text: "12 弹性盒子和响应式", link: "/posts/frontend/html-css-ppt/12弹性盒子和响应式.html" },
  { text: "13 移动端书写的准备工作", link: "/posts/frontend/html-css-ppt/13移动端书写的准备工作.html" },
  { text: "14 过渡、动画和转换", link: "/posts/frontend/html-css-ppt/14过渡和动画和转换.html" },
  { text: "15 CSS3 的 3D 设置和动画", link: "/posts/frontend/html-css-ppt/15CSS3的3D设置和动画.html" },
  { text: "16 Grid 布局", link: "/posts/frontend/html-css-ppt/16grid布局.html" },
];

const htmlCssPptSidebar = [
  {
    text: "HTML + CSS 课件",
    prefix: "/posts/frontend/html-css-ppt/",
    collapsible: true,
    children: htmlCssPptArticles,
  },
];

const frontendSidebar = [
  ...htmlCssPptSidebar,
  { text: "Vue3 学习笔记", prefix: "/posts/frontend/vue3/", collapsible: true, children: vue3Articles },
  { text: "Node.js", prefix: "/posts/frontend/node/", collapsible: true, children: nodeArticles },
  ...jsModuleSidebar,
  ...promiseSidebar,
  ...reactSidebar,
  ...reactRouter6Sidebar,
  ...miniprogramSidebar,
  { text: "AJAX 课程", link: "/posts/frontend/ajax-course/ajax-course.html" },
  { text: "Vue2 基础（课件与笔记）", link: "/posts/frontend/vue2-basic/vue2-basic.html" },
  {
    text: "Axios 从入门到源码分析",
    link: "/posts/frontend/axios-from-intro-to-source/axios-from-intro-to-source.html",
  },
  { text: "ECMAScript 6-11", link: "/posts/frontend/ecmascript-6-11/ecmascript-6-11.html" },
  { text: "一小时快速上手 Electron", link: "/posts/frontend/electron-quick-start/electron-quick-start.html" },
  { text: "TypeScript 极速梳理", link: "/posts/frontend/typescript-quick-review.html" },
  { text: "装饰器", link: "/posts/frontend/typescript-decorators.html" },
  { text: "webpack从入门到精通", link: "/posts/frontend/webpack-from-intro-to-mastery/webpack-from-intro-to-mastery.html" },
];

const backendCategorySidebar = [
  ...backendSeriesSidebar,
];

const vuepressArticles = [
  {
    text: "使用 VuePress Theme Hope 搭建技术博客",
    link: "/posts/engineering/vuepress-theme-hope-blog.html",
  },
];

const deployArticles = [
  {
    text: "用 GitHub Actions 自动部署静态站点",
    link: "/posts/engineering/github-pages-deploy.html",
  },
];

const gitArticles = [
  { text: "第 1 章 Git 操作", link: "/posts/engineering/git/01-git-operations.html" },
  { text: "第 2 章 代码风格", link: "/posts/engineering/git/02-code-style.html" },
  { text: "第 3 章 远程仓库", link: "/posts/engineering/git/03-remote-repository.html" },
];

const gitSidebar = [
  { text: "Git", prefix: "/posts/engineering/git/", collapsible: true, children: gitArticles },
];

const engineeringSidebar = [
  ...gitSidebar,
  { text: "VuePress", link: "/posts/engineering/vuepress-theme-hope-blog.html" },
  { text: "部署", link: "/posts/engineering/github-pages-deploy.html" },
  { text: "研发部培训", link: "/posts/engineering/rd-training-full.html" },
];

const engineeringCategorySidebar = [
  ...engineeringSidebar,
];

export default defineUserConfig({
  base: "/",
  lang: "zh-CN",
  title: "易只烊",
  description: "记录前端、后端开发中的技术学习、实践总结与问题复盘。",
  plugins: [
    {
      name: "highlight-container",
      extendsMarkdown: (md) => {
        const highlightColors = new Set([
          "brand",
          "pink",
          "blue",
          "green",
          "yellow",
          "orange",
          "gray",
        ]);

        md.use(container, {
          name: "highlight",
          openRenderer: (tokens, idx) => {
            const info = tokens[idx].info.trim().replace(/^highlight\s*/, "");
            const color = info.split(/\s+/)[0] || "brand";
            const variant = highlightColors.has(color) ? color : "brand";
            return `<div class="md-highlight md-highlight--${variant}">\n`;
          },
          closeRenderer: () => "</div>\n",
        });
      },
    },
  ],
  head: [
    ["link", { rel: "icon", href: "/favicon.svg", type: "image/svg+xml" }],
    ["meta", { name: "theme-color", content: "#2a69ed" }],
    ["link", { rel: "preconnect", href: "https://fonts.googleapis.com" }],
    [
      "link",
      { rel: "preconnect", href: "https://fonts.gstatic.com", crossorigin: "" },
    ],
    [
      "link",
      {
        rel: "stylesheet",
        href: "https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=JetBrains+Mono:wght@400;500;600&family=Noto+Sans+SC:wght@400;500;600;700&family=Noto+Serif+SC:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap",
      },
    ],
  ],
  bundler: viteBundler({
    viteOptions: {
      optimizeDeps: {
        include: ["mermaid", "dayjs"],
      },
      resolve: {
        alias: [
          {
            find: /^@theme-hope\/components\/blog\/InfoList(?:\.js)?$/,
            replacement: fileURLToPath(
              new URL("./components/SideInfoList.ts", import.meta.url),
            ),
          },
        ],
      },
      ssr: {
        noExternal: ["@vuepress/search-helper"],
      },
      plugins: [booksStaticPlugin()],
    },
  }),
  theme: hopeTheme({
    hostname: "https://yizhiyang31.github.io",
    author: {
      name: "yizhiyang",
      url: "https://github.com/yizhiyang31",
    },
    logo: "/logo.svg",
    favicon: "/favicon.svg",
    license: "MIT",
    repo: "yizhiyang31/yizhiyang31.github.io",
    docsBranch: "main",
    docsDir: "docs",
    editLink: false,
    sidebar: {
      "/books/": false,
      "/tools/": false,
      "/category/backend/": backendCategorySidebar,
      "/category/frontend/": frontendSidebar,
      "/category/engineering/": engineeringCategorySidebar,
      "/category/ai/": aiSidebar,
      "/category/dataStructure/": dataStructureSidebar,
      "/category/vuepress/": [
        {
          text: "VuePress",
          children: vuepressArticles,
        },
      ],
      "/category/deploy/": [
        {
          text: "部署",
          children: deployArticles,
        },
      ],
      "/category/": false,
      "/tag/": false,
      "/article/": false,
      "/star/": false,
      "/timeline/": false,
      "/posts/backend/": backendSeriesSidebar,
      "/posts/backend/redis-mindmap/": backendSeriesSidebar,
      "/posts/backend/redis-mindmap/beginner/": backendSeriesSidebar,
      "/posts/backend/redis-mindmap/advanced-topics/": backendSeriesSidebar,
      "/posts/embedded/": embeddedSidebar,
      "/posts/embedded/c/": embeddedSidebar,
      "/posts/embedded/electronics/": embeddedSidebar,
      "/posts/dataStructure/": dataStructureSidebar,
      "/posts/dataStructure/algorithm/": dataStructureSidebar,
      "/posts/dataStructure/designPattern/": dataStructureSidebar,
      "/posts/ai/": aiSidebar,
      "/posts/ai/nlp/": aiSidebar,
      "/posts/frontend/": frontendSidebar,
      "/posts/frontend/html-css-ppt/": htmlCssPptSidebar,
      "/posts/frontend/javascript-modularization/": jsModuleSidebar,
      "/posts/frontend/promise/": promiseSidebar,
      "/posts/frontend/react/": reactSidebar,
      "/posts/frontend/react-router6/": reactRouter6Sidebar,
      "/posts/engineering/git/": engineeringSidebar,
      "/posts/engineering/rd-training-full.html": engineeringSidebar,
      "/posts/engineering/github-pages-deploy.html": engineeringSidebar,
      "/posts/engineering/vuepress-theme-hope-blog.html": engineeringSidebar,
      "/posts/": [
        {
          text: "前端",
          link: "/category/frontend/",
          children: frontendSidebar,
        },
        {
          text: "工程化",
          link: "/category/engineering/",
          children: engineeringSidebar,
        },
        {
          text: "后端",
          link: "/category/backend/",
          children: backendSeriesSidebar,
        },
        {
          text: "人工智能",
          link: "/posts/ai/nlp/01-nlp-intro.html",
          children: [
            ...pythonArticles,
            ...nlpArticles,
            ...mathArticles,
            ...dlArticles,
            ...mlArticles,
            ...langChainArticles,
            ...langChain2026Articles,
            ...langGraphArticles,
          ],
        },
        {
          text: "数据结构",
          link: "/posts/dataStructure/algorithm/快速排序笔记.html",
          children: dataStructureSidebar,
        },
      ],
    },
    navbar: [
      { text: "首页", link: "/" },
      {
        text: "前端",
        link: "/posts/frontend/vue3/01-vue3-intro.html",
        activeMatch: "^/(category/frontend/|posts/frontend/)",
      },
      {
        text: "后端",
        link: "/posts/backend/golang-core/01-golang-intro.html",
        activeMatch: "^/(category/backend/|posts/backend/(golang|golang-core|gin|mysql-advanced|mysql|go-zero|goframe|dbx|redis-mindmap)/)",
      },
      {
        text: "嵌入式",
        link: "/posts/embedded/c/01-c-intro.html",
        activeMatch: "^/posts/embedded/",
      },
      {
        text: "数据结构",
        link: "/posts/dataStructure/algorithm/快速排序笔记.html",
        activeMatch: "^/(category/dataStructure/|posts/dataStructure/)",
      },
      {
        text: "AI",
        link: "/posts/ai/nlp/01-nlp-intro.html",
        activeMatch: "^/(category/ai/|posts/ai/)",
      },
      {
        text: "工程化",
        link: "/category/engineering/",
        activeMatch: "^/(category/(engineering|vuepress|deploy)/|posts/engineering/)",
      },
      { text: "书籍", link: "/books/" },
      { text: "工具", link: "/tools/" },
      { text: "归档", link: "/timeline/" },
    ],
    blog: {
      avatar: "/avatar.jpg",
      articleInfo: ["Author", "Date", "Category", "Tag", "ReadingTime", "Word"],
    },
    locales: {
      "/": {
        blogLocales: {
          article: "文章",
          articleList: "文章列表",
          category: "分类",
          tag: "标签",
          timeline: "归档",
          timelineTitle: "文章归档",
          all: "全部",
          intro: "简介",
          star: "精选",
          ...displayNames,
        },
        footer: "© 2026 yizhiyang · 用 Markdown 记录技术成长",
        metaLocales: {
          author: "作者",
          date: "写作日期",
          tag: "标签",
          category: "分类",
          readingTime: "预计阅读",
          words: "字数",
          toc: "本页目录",
          prev: "上一篇",
          next: "下一篇",
          editLink: "编辑此页",
        },
      },
    },
    markdown: {
      mermaid: true,
      math: true,
      // Inline attrs like {.img-border} stay enabled; dict dumps remain text.
      attrs: {
        allowed: ["id", "class", "style"],
        rule: ["inline", "fence", "heading", "table"],
      },
      highlighter: {
        type: "shiki",
        themes: {
          light: "github-light",
          dark: "github-dark",
        },
        langs: [
          "go",
          "ts",
          "js",
          "vue",
          "html",
          "css",
          "bash",
          "json",
          "sql",
          "http",
          "diff",
        ],
        lineNumbers: true,
      },
      codeTabs: true,
      tabs: true,
    },
    plugins: {
      catalog: {
        frontmatter: (path) => ({
          article: false,
          feed: false,
          sitemap: false,
          ...(catalogTitles[path]
            ? { title: catalogTitles[path], shortTitle: catalogTitles[path] }
            : {}),
          ...(path === "/posts/" ? { breadcrumbExclude: true } : {}),
        }),
      },
      blog: {
        slugify,
        excerptLength: 220,
      },
      git: {
        createdTime: false,
        updatedTime: false,
        contributors: false,
        changelog: false,
      },
      slimsearch: {
        indexContent: true,
        filter: (page) => page.frontmatter.article !== false,
        customFields: [
          {
            getter: (page) => (page.frontmatter.category as string[] | undefined) ?? [],
            formatter: "分类：$content",
          },
          {
            getter: (page) => (page.frontmatter.tag as string[] | undefined) ?? [],
            formatter: "标签：$content",
          },
        ],
        locales: {
          "/": {
            placeholder: "搜索文章（Ctrl/Cmd + K）",
            search: "搜索",
            clear: "清空",
            remove: "移除",
            searching: "搜索中...",
            cancel: "取消",
            defaultTitle: "搜索",
            select: "选择",
            navigate: "导航",
            autocomplete: "自动补全",
            exit: "关闭",
            loading: "加载中",
            queryHistory: "搜索历史",
            resultHistory: "访问历史",
            emptyHistory: "暂无历史记录",
            emptyResult: "没有找到相关内容",
          },
        },
      },
    },
  }, { custom: true }),
});
