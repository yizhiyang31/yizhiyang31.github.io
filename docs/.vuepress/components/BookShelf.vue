<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch } from "vue";
import { withBase } from "vuepress/client";
import bookFiles from "../books-data.json";

type TabKey =
  | "all"
  | "javascript"
  | "css"
  | "framework"
  | "backend"
  | "database"
  | "network"
  | "algorithm"
  | "other";

interface Book {
  id: string;
  title: string;
  subtitle: string;
  category: string;
  level: string;
  description: string;
  file: string;
  size: string;
  coverLabel: string;
  coverTitle: string;
  coverEdition: string;
  coverTheme: "blue" | "amber" | "rose" | "teal" | "violet";
  tab: TabKey;
}

const baseTabs: { key: TabKey; label: string }[] = [
  { key: "all", label: "全部" },
  { key: "javascript", label: "JavaScript" },
  { key: "css", label: "CSS" },
  { key: "framework", label: "框架" },
  { key: "backend", label: "后端" },
  { key: "database", label: "数据库" },
  { key: "network", label: "网络" },
  { key: "algorithm", label: "算法" },
];

const catalog: Book[] = [
  {
    id: "javascript-advanced-guide-4",
    title: "JavaScript 高级程序设计（第 4 版）",
    subtitle: "Professional JavaScript for Web Developers, 4th Edition",
    category: "前端 · JavaScript",
    level: "经典进阶",
    description:
      "从语言基础、DOM 与 BOM，到异步编程、模块化与企业级应用开发，系统梳理 JavaScript 的核心知识体系。",
    file: "/books/javascript-advanced-guide-4.pdf",
    size: "13.7 MB",
    coverLabel: "JS",
    coverTitle: "JAVASCRIPT",
    coverEdition: "4th Edition",
    coverTheme: "blue",
    tab: "javascript",
  },
  {
    id: "you-dont-know-js-1",
    title: "你不知道的 JavaScript（上卷）",
    subtitle: "You Don't Know JS: Up & Going · Scope & Closures",
    category: "前端 · JavaScript",
    level: "基础进阶",
    description:
      "从语言基础与函数作用域讲起，系统梳理作用域链、闭包与模块化，是理解 JavaScript 运行机制的第一站。",
    file: "/books/you-dont-know-js-vol-1.pdf",
    size: "10.2 MB",
    coverLabel: "JS",
    coverTitle: "YOU DON'T KNOW JS",
    coverEdition: "上卷",
    coverTheme: "amber",
    tab: "javascript",
  },
  {
    id: "you-dont-know-js-2",
    title: "你不知道的 JavaScript（中卷）",
    subtitle: "You Don't Know JS: this & Object Prototypes · Types & Grammar",
    category: "前端 · JavaScript",
    level: "核心进阶",
    description:
      "深入 this 绑定规则、对象与原型链，以及类型转换和语法细节，完整还原 JavaScript 的对象模型。",
    file: "/books/you-dont-know-js-vol-2.pdf",
    size: "35.0 MB",
    coverLabel: "JS",
    coverTitle: "YOU DON'T KNOW JS",
    coverEdition: "中卷",
    coverTheme: "blue",
    tab: "javascript",
  },
  {
    id: "you-dont-know-js-3",
    title: "你不知道的 JavaScript（下卷）",
    subtitle: "You Don't Know JS: Async & Performance · ES6 & Beyond",
    category: "前端 · JavaScript",
    level: "深入异步",
    description:
      "讲解回调、Promise、生成器等异步编程模型，并覆盖 ES6 及之后的新特性与性能实践。",
    file: "/books/you-dont-know-js-vol-3.pdf",
    size: "8.3 MB",
    coverLabel: "JS",
    coverTitle: "YOU DON'T KNOW JS",
    coverEdition: "下卷",
    coverTheme: "violet",
    tab: "javascript",
  },
  {
    id: "javascript-the-good-parts",
    title: "JavaScript 语言精粹（修订版）",
    subtitle: "JavaScript: The Good Parts",
    category: "前端 · JavaScript",
    level: "精炼提升",
    description:
      "聚焦 JavaScript 中可靠、优雅的语言子集，讲清函数、对象、原型、闭包与继承，帮你避开语言糟粕，写出更干净的代码。",
    file: "/books/javascript-the-good-parts.pdf",
    size: "10.0 MB",
    coverLabel: "JS",
    coverTitle: "THE GOOD PARTS",
    coverEdition: "修订版",
    coverTheme: "amber",
    tab: "javascript",
  },
  {
    id: "javascript-design-patterns-practice",
    title: "JavaScript 设计模式与开发实践",
    subtitle: "JavaScript Design Patterns",
    category: "前端 · JavaScript",
    level: "模式实践",
    description:
      "由曾探编写，结合前端真实场景讲解单例、策略、代理、观察者等常用设计模式的实现与取舍，是写出可维护、可扩展代码的必修课。",
    file: "/books/javascript-design-patterns-and-practice.pdf",
    size: "8.1 MB",
    coverLabel: "JS",
    coverTitle: "DESIGN PATTERNS",
    coverEdition: "曾探",
    coverTheme: "blue",
    tab: "javascript",
  },
  {
    id: "css-world",
    title: "CSS 世界",
    subtitle: "CSS World",
    category: "前端 · CSS",
    level: "进阶",
    description:
      "从流、盒模型、选择器讲到定位、层叠与布局，结合大量实战案例讲透 CSS 的底层原理与实现细节。",
    file: "/books/css-world.pdf",
    size: "42.6 MB",
    coverLabel: "CSS",
    coverTitle: "CSS WORLD",
    coverEdition: "张鑫旭",
    coverTheme: "teal",
    tab: "css",
  },
  {
    id: "css-secrets",
    title: "CSS 揭秘",
    subtitle: "CSS Secrets",
    category: "前端 · CSS",
    level: "进阶",
    description:
      "用 47 个实战技巧讲解背景与边框、形状、视觉效果、字体排印、布局、过渡与动画，展示 CSS 的高阶用法。",
    file: "/books/css-secrets.pdf",
    size: "39.3 MB",
    coverLabel: "CSS",
    coverTitle: "CSS SECRETS",
    coverEdition: "Lea Verou",
    coverTheme: "rose",
    tab: "css",
  },
  {
    id: "vue-design-implementation",
    title: "Vue.js 设计与实现",
    subtitle: "Vue.js Design & Implementation",
    category: "前端 · Vue",
    level: "源码进阶",
    description:
      "霍春阳所著，逐层拆解 Vue 3 的响应式系统、渲染器、编译器与组件实现，把框架源码的设计思路讲成一条清晰的推导线。",
    file: "/books/vuejs-design-and-implementation.pdf",
    size: "20.3 MB",
    coverLabel: "VUE",
    coverTitle: "VUE.JS",
    coverEdition: "设计与实现",
    coverTheme: "teal",
    tab: "framework",
  },
  {
    id: "vue-in-depth",
    title: "深入浅出 Vue.js",
    subtitle: "Vue.js In Depth",
    category: "前端 · Vue",
    level: "原理剖析",
    description:
      "刘博文所著，从变化侦测、虚拟 DOM 讲到模板编译与组件机制，系统剖析 Vue 2 的内部运行原理，适合想读懂框架实现的人。",
    file: "/books/vuejs-in-depth.pdf",
    size: "2.4 MB",
    coverLabel: "VUE",
    coverTitle: "VUE.JS",
    coverEdition: "深入浅出",
    coverTheme: "rose",
    tab: "framework",
  },
  {
    id: "gin-framework-tutorial",
    title: "Gin 框架教程（第 4 版）",
    subtitle: "Gin Framework Tutorial",
    category: "后端 · Gin",
    level: "框架实战",
    description:
      "围绕 Gin 框架讲解路由、中间件、参数绑定、GORM 操作 MySQL 等核心能力，快速构建 Go Web 应用与 RESTful API。",
    file: "/books/gin-framework-tutorial.pdf",
    size: "1.3 MB",
    coverLabel: "GIN",
    coverTitle: "GIN FRAMEWORK",
    coverEdition: "4th Edition",
    coverTheme: "teal",
    tab: "backend",
  },
  {
    id: "go-zero-practice",
    title: "go-zero 入门实战",
    subtitle: "go-zero Microservice Practice",
    category: "后端 · go-zero",
    level: "微服务",
    description:
      "从项目创建与 API 语法入手，逐步掌握 go-zero 的 API 实战、gRPC 微服务、数据库集成与 JWT 鉴权等落地实践。",
    file: "/books/go-zero-practice.pdf",
    size: "6.8 MB",
    coverLabel: "go-zero",
    coverTitle: "GO-ZERO",
    coverEdition: "B站实战",
    coverTheme: "violet",
    tab: "backend",
  },
  {
    id: "illustrated-http",
    title: "图解 HTTP（彩色版）",
    subtitle: "图解 HTTP",
    category: "网络 · HTTP",
    level: "入门首选",
    description:
      "用大量图解讲清 HTTP 报文结构、请求方法、状态码、连接管理，以及 HTTPS、认证与缓存机制，是网络入门最轻快的一本。",
    file: "/books/illustrated-http.pdf",
    size: "13.1 MB",
    coverLabel: "HTTP",
    coverTitle: "图解 HTTP",
    coverEdition: "彩色版",
    coverTheme: "amber",
    tab: "network",
  },
  {
    id: "http-definitive-guide",
    title: "HTTP 权威指南",
    subtitle: "HTTP: The Definitive Guide",
    category: "网络 · HTTP",
    level: "深度工具书",
    description:
      "HTTP 协议的完整参考手册，覆盖报文语法、连接与缓存、代理与网关、认证及 Web 安全，适合系统补全网络知识时查阅。",
    file: "/books/http-the-definitive-guide.pdf",
    size: "25.2 MB",
    coverLabel: "HTTP",
    coverTitle: "THE DEFINITIVE GUIDE",
    coverEdition: "O'Reilly",
    coverTheme: "violet",
    tab: "network",
  },
  {
    id: "node-in-action",
    title: "深入浅出 Node.js",
    subtitle: "Node.js In Depth",
    category: "后端 · Node.js",
    level: "原理进阶",
    description:
      "朴灵所著，从模块机制、异步 I/O、事件循环讲到内存控制与工程化实践，理解 Node 运行时与现代前端工程化的底层基础。",
    file: "/books/nodejs-in-depth.pdf",
    size: "5.8 MB",
    coverLabel: "NODE",
    coverTitle: "NODE.JS",
    coverEdition: "深入浅出",
    coverTheme: "teal",
    tab: "backend",
  },
  {
    id: "js-data-structures-algorithms",
    title: "学习 JavaScript 数据结构与算法（第 3 版）",
    subtitle: "Learning JavaScript Data Structures and Algorithms",
    category: "算法 · 数据结构",
    level: "面试必备",
    description:
      "用 JavaScript 实现数组、栈、队列、链表、树、图等数据结构，以及排序与搜索算法，配套前端面试常见的算法训练。",
    file: "/books/learning-javascript-data-structures-and-algorithms-3rd.pdf",
    size: "13.6 MB",
    coverLabel: "ALGO",
    coverTitle: "ALGORITHMS",
    coverEdition: "3rd Edition",
    coverTheme: "blue",
    tab: "algorithm",
  },
  {
    id: "linux-command-quick-reference-2nd",
    title: "Linux 指令范例速查手册（第 2 版）",
    subtitle: "Linux Command Quick Reference, 2nd Edition",
    category: "后端 · Linux",
    level: "速查手册",
    description:
      "按命令与使用场景整理 Linux 常用指令，配合大量范例说明参数与用法，适合日常运维查阅和快速上手。",
    file: "/books/linux-command-quick-reference-2nd.pdf",
    size: "213.0 MB",
    coverLabel: "LINUX",
    coverTitle: "COMMAND REFERENCE",
    coverEdition: "2nd Edition",
    coverTheme: "amber",
    tab: "backend",
  },
  {
    id: "linux-command-line-shell-scripting-3rd",
    title: "Linux 命令行与 shell 脚本编程大全（第 3 版）",
    subtitle: "Linux Command Line and Shell Scripting Bible, 3rd Edition",
    category: "后端 · Linux",
    level: "脚本进阶",
    description:
      "系统讲解 Linux 命令行、Shell 脚本语法与文本处理，覆盖变量、流程控制、函数、sed 与 awk 等实用主题。",
    file: "/books/linux-command-line-and-shell-scripting-3rd.pdf",
    size: "21.0 MB",
    coverLabel: "LINUX",
    coverTitle: "SHELL SCRIPTING",
    coverEdition: "3rd Edition",
    coverTheme: "teal",
    tab: "backend",
  },
];

const fallbackBook = (file: string, size: string): Book => {
  const name = file.replace(/\.pdf$/i, "");
  return {
    id: name,
    title: name,
    subtitle: file,
    category: "未分类",
    level: "PDF",
    description: "来自 books 目录的 PDF 书籍。",
    file: `/books/${file}`,
    size,
    coverLabel: name.slice(0, 8).toUpperCase(),
    coverTitle: name.toUpperCase(),
    coverEdition: "PDF",
    coverTheme: "blue",
    tab: "other",
  };
};

const books = computed<Book[]>(() =>
  bookFiles.map(({ file, size }) => {
    const known = catalog.find((book) => book.file === `/books/${file}`);
    return known ? { ...known, size } : fallbackBook(file, size);
  }),
);

const tabs = computed(() =>
  books.value.some((book) => book.tab === "other")
    ? [...baseTabs, { key: "other" as TabKey, label: "其他" }]
    : baseTabs,
);

const activeTab = ref<TabKey>("all");
const previewBook = ref<Book | null>(null);
const previewVisible = computed({
  get: () => previewBook.value !== null,
  set: (visible: boolean) => {
    if (!visible) previewBook.value = null;
  },
});

const keyword = ref("");
const searchInput = ref<HTMLInputElement | null>(null);
const normalizedKeyword = computed(() => keyword.value.trim().toLowerCase());
const isSearching = computed(() => normalizedKeyword.value.length > 0);

const matchesKeyword = (book: Book): boolean =>
  !normalizedKeyword.value ||
  [book.title, book.subtitle, book.description, book.category, book.level, book.file].some((field) =>
    field.toLowerCase().includes(normalizedKeyword.value),
  );

const matchingBooks = computed(() => books.value.filter(matchesKeyword));

const countBooks = (tabKey: TabKey): number =>
  tabKey === "all"
    ? matchingBooks.value.length
    : matchingBooks.value.filter((book) => book.tab === tabKey).length;

const tabsWithMatches = computed(() =>
  tabs.value.filter((tab) => countBooks(tab.key) > 0).map((tab) => tab.label),
);

const visibleBooks = computed(() =>
  activeTab.value === "all"
    ? matchingBooks.value
    : matchingBooks.value.filter((book) => book.tab === activeTab.value),
);

const clearSearch = (): void => {
  keyword.value = "";
  searchInput.value?.focus({ preventScroll: true });
};

const onSearchKeydown = (event: KeyboardEvent): void => {
  if (event.key !== "Escape") return;
  clearSearch();
  (event.target as HTMLInputElement).blur();
};

const currentTabLabel = computed(
  () => tabs.value.find((tab) => tab.key === activeTab.value)?.label ?? "",
);

const resolveUrl = (file: string) => withBase(file);

const openPreview = (book: Book) => {
  previewBook.value = book;
};

const closePreview = () => {
  previewBook.value = null;
};

const onKeydown = (event: KeyboardEvent) => {
  if (event.key === "Escape") closePreview();
};

let previousOverflow = "";
let pageContainer: HTMLElement | null = null;

watch(previewVisible, (visible) => {
  if (typeof document === "undefined") return;

  if (visible) {
    previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
  } else {
    document.body.style.overflow = previousOverflow;
  }
});

onMounted(() => {
  window.addEventListener("keydown", onKeydown);
  pageContainer = document.querySelector<HTMLElement>(".theme-container");
  pageContainer?.classList.add("books-page");
});

onBeforeUnmount(() => {
  window.removeEventListener("keydown", onKeydown);
  pageContainer?.classList.remove("books-page");
  if (typeof document !== "undefined") {
    document.body.style.overflow = previousOverflow;
  }
});
</script>

<template>
  <div class="book-shelf">
    <header class="book-shelf__header">
      <span class="book-shelf__eyebrow">BOOKSHELF · 书架</span>
      <h1 class="book-shelf__title">书籍</h1>
      <p class="book-shelf__intro">
        收藏正在阅读与反复查阅的书，支持在页面内直接预览。
      </p>
    </header>

    <div class="book-shelf__search">
      <div class="book-shelf__search-field">
        <svg class="book-shelf__search-icon" viewBox="0 0 24 24" aria-hidden="true">
          <circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.8" />
          <path d="m16.5 16.5 4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" />
        </svg>
        <input ref="searchInput" v-model="keyword" class="book-shelf__search-input" type="search"
          placeholder="搜索书名、简介或分类，如 CSS、HTTP、算法" aria-label="按关键词搜索书籍"
          @keydown="onSearchKeydown" />
        <button v-if="keyword.length > 0" class="book-shelf__search-clear" type="button"
          aria-label="清空搜索关键词" title="清空" @pointerdown.prevent @click="clearSearch">
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M6 6L18 18M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2"
              stroke-linecap="round" />
          </svg>
        </button>
      </div>
    </div>

    <p v-if="isSearching" class="book-shelf__search-summary" role="status" aria-live="polite">
      在「{{ currentTabLabel }}」中找到 {{ visibleBooks.length }} 本匹配书籍
      <template v-if="tabsWithMatches.length > 1">
        ，其他分类也有匹配：{{ tabsWithMatches.filter((label) => label !== currentTabLabel).join("、") }}
      </template>
    </p>

    <div class="book-shelf__tabs" role="tablist" aria-label="书籍分类">
      <button v-for="tab in tabs" :key="tab.key" class="book-shelf__tab" :class="{ 'is-active': activeTab === tab.key }"
        type="button" role="tab" :aria-selected="activeTab === tab.key" @click="activeTab = tab.key">
        {{ tab.label }}
        <span class="book-shelf__tab-count">
          {{ countBooks(tab.key) }}
        </span>
      </button>
    </div>

    <div v-if="visibleBooks.length" class="book-shelf__grid" role="tabpanel" :aria-label="currentTabLabel">
      <article v-for="book in visibleBooks" :key="book.id" class="book-card">
        <button class="book-card__cover" :class="`book-card__cover--${book.coverTheme}`" type="button"
          :aria-label="`预览 ${book.title}`" @click="openPreview(book)">
          <span class="book-card__spine"></span>
          <span class="book-card__cover-label">{{ book.coverLabel }}</span>
          <span class="book-card__cover-title">{{ book.coverTitle }}</span>
          <span class="book-card__cover-edition">{{ book.coverEdition }}</span>
          <span class="book-card__cover-glow"></span>
        </button>

        <div class="book-card__body">
          <div class="book-card__tags">
            <span class="book-card__tag">{{ book.category }}</span>
            <span class="book-card__level">{{ book.level }}</span>
          </div>
          <h2 class="book-card__title">{{ book.title }}</h2>
          <p class="book-card__subtitle">{{ book.subtitle }}</p>
          <p class="book-card__description">{{ book.description }}</p>
          <div class="book-card__footer">
            <span class="book-card__meta">PDF · {{ book.size }}</span>
            <div class="book-card__actions">
              <a class="book-card__action book-card__action--ghost" :href="resolveUrl(book.file)" target="_blank"
                rel="noopener noreferrer">
                新标签打开
              </a>
              <button class="book-card__action book-card__action--primary" type="button" @click="openPreview(book)">
                在线预览
              </button>
            </div>
          </div>
        </div>
      </article>
    </div>

    <div v-else class="book-shelf__empty" role="status">
      <template v-if="isSearching">
        <h2>没有找到匹配的书籍</h2>
        <p>没有书名、简介或分类包含「{{ keyword.trim() }}」的书籍，换个关键词或切换分类试试。</p>
      </template>
      <template v-else>
        <h2>暂无书籍</h2>
        <p>当前分类下还没有可预览的书籍。</p>
      </template>
    </div>

    <Teleport to="body">
      <Transition name="book-preview">
        <div v-if="previewBook" class="book-preview" role="dialog" aria-modal="true"
          :aria-label="`${previewBook.title} 预览`" @click.self="closePreview">
          <div class="book-preview__panel">
            <header class="book-preview__header">
              <div class="book-preview__heading">
                <span class="book-preview__badge">PREVIEW</span>
                <h2>{{ previewBook.title }}</h2>
              </div>
              <button class="book-preview__close" type="button" aria-label="关闭预览" @click="closePreview">
                <svg viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2"
                    stroke-linecap="round" />
                </svg>
              </button>
            </header>

            <div class="book-preview__viewer">
              <iframe :key="previewBook.id" :src="resolveUrl(previewBook.file)" :title="`${previewBook.title} PDF 预览`"
                frameborder="0" />
            </div>

            <footer class="book-preview__footer">
              <p>若浏览器未显示内嵌 PDF，可在新标签中打开或下载后阅读。</p>
              <div class="book-preview__actions">
                <a :href="resolveUrl(previewBook.file)" target="_blank" rel="noopener noreferrer">
                  新标签打开
                </a>
                <a :href="resolveUrl(previewBook.file)" download>
                  下载 PDF
                </a>
              </div>
            </footer>
          </div>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<style scoped>
.book-shelf {
  --book-radius: 16px;
  --book-border: 1px solid rgba(15, 23, 42, 0.08);
  --book-shadow: 0 10px 32px -20px rgba(15, 23, 42, 0.35);

  max-width: 1080px;
  margin: 0 auto;
  padding: 2.5rem 0 4rem;
  font-family: var(--font-ui);
}

.book-shelf__eyebrow {
  display: inline-block;
  margin-bottom: 0.65rem;
  color: var(--vp-c-brand-1);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.18em;
  text-transform: uppercase;
}

.book-shelf__title {
  margin: 0;
  font-family: var(--font-display);
  font-size: clamp(2rem, 1.6rem + 1.5vw, 2.75rem);
  font-weight: 700;
  line-height: 1.15;
}

.book-shelf__intro {
  max-width: 34rem;
  margin: 0.75rem 0 0;
  color: var(--vp-c-text-2, var(--vp-c-text));
  font-size: 0.95rem;
  line-height: 1.75;
}

.book-shelf__tabs {
  display: flex;
  gap: 0.35rem;
  margin: 2rem 0 1.5rem;
  padding: 0.3rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  background: var(--vp-c-bg-soft);
  width: fit-content;
}

.book-shelf__tab {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  min-height: 2.1rem;
  padding: 0 1rem;
  border: 0;
  border-radius: 999px;
  background: transparent;
  color: var(--vp-c-text-2, var(--vp-c-text));
  cursor: pointer;
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 600;
  letter-spacing: 0.02em;
  transition:
    background-color 0.2s ease,
    color 0.2s ease,
    box-shadow 0.2s ease;
}

.book-shelf__tab:hover {
  color: var(--vp-c-brand-1);
}

.book-shelf__tab.is-active {
  background: linear-gradient(135deg, var(--vp-c-brand-1), var(--vp-c-brand-2));
  box-shadow: 0 6px 14px -8px rgba(42, 105, 237, 0.9);
  color: #fff;
}

.book-shelf__tab-count {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 1.25rem;
  height: 1.25rem;
  padding: 0 0.3rem;
  border-radius: 999px;
  background: rgba(15, 23, 42, 0.06);
  font-size: 0.7rem;
  font-variant-numeric: tabular-nums;
}

.book-shelf__tab.is-active .book-shelf__tab-count {
  background: rgba(255, 255, 255, 0.25);
}

.book-shelf__search {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin: 1.75rem 0 0;
}

.book-shelf__search-field {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  width: min(26rem, 100%);
  padding: 0 0.85rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  background: var(--vp-c-bg-soft);
  transition:
    border-color 0.2s ease,
    box-shadow 0.2s ease;
}

.book-shelf__search-field:focus-within {
  border-color: var(--vp-c-brand-1);
  box-shadow: 0 0 0 3px var(--vp-c-brand-soft);
}

.book-shelf__search-icon {
  flex: none;
  width: 1rem;
  height: 1rem;
  color: var(--vp-c-text-3, var(--vp-c-text-2));
}

.book-shelf__search-input {
  width: 100%;
  min-width: 0;
  padding: 0.6rem 0;
  border: 0;
  background: transparent;
  color: var(--vp-c-text-1, var(--vp-c-text));
  font-family: inherit;
  font-size: 0.9rem;
  outline: none;
}

.book-shelf__search-input::placeholder {
  color: var(--vp-c-text-3, var(--vp-c-text-2));
}

.book-shelf__search-input::-webkit-search-cancel-button {
  display: none;
}

.book-shelf__search-clear {
  display: inline-flex;
  flex: none;
  align-items: center;
  justify-content: center;
  width: 2rem;
  height: 2rem;
  margin: -0.25rem -0.4rem -0.25rem 0;
  padding: 0;
  border: 0;
  border-radius: 999px;
  background: transparent;
  color: var(--vp-c-text-3, var(--vp-c-text-2));
  cursor: pointer;
  touch-action: manipulation;
  -webkit-tap-highlight-color: transparent;
  transition:
    background-color 0.2s ease,
    color 0.2s ease,
    transform 0.15s ease;
}

.book-shelf__search-clear svg {
  width: 0.9rem;
  height: 0.9rem;
}

.book-shelf__search-clear:focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: 1px;
}

@media (hover: hover) {
  .book-shelf__search-clear:hover {
    background: var(--vp-c-brand-soft);
    color: var(--vp-c-brand-1);
  }
}

.book-shelf__search-clear:active {
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
  transform: scale(0.9);
}

.book-shelf__search-summary {
  margin: 0.7rem 0 0;
  color: var(--vp-c-text-2, var(--vp-c-text));
  font-size: 0.85rem;
  line-height: 1.7;
}

.book-shelf__empty {
  padding: 3rem 1.5rem;
  border: 1px dashed var(--vp-c-divider);
  border-radius: var(--book-radius);
  background: var(--vp-c-bg-soft);
  text-align: center;
}

.book-shelf__empty h2 {
  margin: 0 0 0.5rem;
  font-size: 1.1rem;
}

.book-shelf__empty p {
  margin: 0;
  color: var(--vp-c-text-2, var(--vp-c-text));
  font-size: 0.9rem;
}

.book-shelf__grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 0.7rem;
}

.book-card {
  display: grid;
  grid-template-columns: 120px minmax(0, 1fr);
  overflow: hidden;
  border: var(--book-border);
  border-radius: 10px;
  background: var(--card-bg, var(--vp-c-bg-elv));
  box-shadow: var(--book-shadow);
  transition:
    transform 0.22s ease,
    border-color 0.22s ease,
    box-shadow 0.22s ease;
}

.book-card:hover {
  transform: translateY(-2px);
  border-color: rgba(42, 105, 237, 0.35);
  box-shadow: 0 16px 36px -22px rgba(42, 105, 237, 0.65);
}

.book-card__cover {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 160px;
  padding: 0.75rem 0.5rem;
  border: 0;
  background: linear-gradient(150deg, #1e3a8a, #2a69ed 55%, #60a5fa);
  color: #fff;
  cursor: pointer;
  overflow: hidden;
  text-align: center;
}

.book-card__cover--blue {
  background: linear-gradient(150deg, #1e3a8a, #2a69ed 55%, #60a5fa);
}

.book-card__cover--amber {
  background: linear-gradient(150deg, #7c2d12, #ea580c 55%, #fbbf24);
}

.book-card__cover--teal {
  background: linear-gradient(150deg, #134e4a, #0d9488 55%, #5eead4);
}

.book-card__cover--rose {
  background: linear-gradient(150deg, #831843, #db2777 55%, #f9a8d4);
}

.book-card__cover--violet {
  background: linear-gradient(150deg, #4c1d95, #7c3aed 55%, #c4b5fd);
}

.book-card__spine {
  position: absolute;
  inset-block: 0;
  inset-inline-start: 0;
  width: 8px;
  background: rgba(8, 20, 56, 0.45);
  box-shadow: inset -3px 0 6px rgba(0, 0, 0, 0.2);
}

.book-card__cover-label {
  font-family: var(--font-display);
  font-size: 2.4rem;
  font-weight: 700;
  letter-spacing: -0.06em;
  line-height: 1;
  text-shadow: 0 6px 18px rgba(8, 20, 56, 0.35);
}

.book-card__cover-title {
  margin-top: 0.5rem;
  font-size: 0.56rem;
  font-weight: 600;
  letter-spacing: 0.22em;
}

.book-card__cover-edition {
  margin-top: 0.2rem;
  color: rgba(255, 255, 255, 0.78);
  font-size: 0.52rem;
  letter-spacing: 0.12em;
}

.book-card__cover-glow {
  position: absolute;
  right: -25px;
  bottom: -35px;
  width: 115px;
  height: 115px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.12);
  filter: blur(6px);
}

.book-card__body {
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  padding: 0.85rem 1rem;
}

.book-card__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.3rem;
}

.book-card__tag,
.book-card__level {
  padding: 0.1rem 0.45rem;
  border-radius: 999px;
  font-size: 0.62rem;
  font-weight: 600;
  letter-spacing: 0.04em;
}

.book-card__tag {
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
}

.book-card__level {
  background: rgba(15, 23, 42, 0.06);
  color: var(--vp-c-text-2, var(--vp-c-text));
}

.book-card__title {
  margin: 0.05rem 0 0;
  font-family: var(--font-heading);
  font-size: 1rem;
  font-weight: 700;
  line-height: 1.35;
}

.book-card__subtitle {
  margin: 0;
  color: var(--vp-c-text-2, var(--vp-c-text));
  font-size: 0.68rem;
  font-style: italic;
  line-height: 1.5;
}

.book-card__description {
  margin: 0.15rem 0 0;
  color: var(--vp-c-text-2, var(--vp-c-text));
  font-size: 0.78rem;
  line-height: 1.5;
}

.book-card__footer {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-top: auto;
  padding-top: 0.5rem;
}

.book-card__meta {
  color: var(--vp-c-text-2, var(--vp-c-text));
  font-size: 0.66rem;
  font-variant-numeric: tabular-nums;
}

.book-card__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
}

.book-card__action {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 1.7rem;
  padding: 0 0.65rem;
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 7px;
  font-family: inherit;
  font-size: 0.72rem;
  font-weight: 600;
  text-decoration: none;
  transition:
    background-color 0.2s ease,
    color 0.2s ease,
    transform 0.2s ease;
}

.book-card__action:hover {
  transform: translateY(-1px);
  text-decoration: none;
}

.book-card__action--ghost {
  background: transparent;
  color: var(--vp-c-brand-1);
}

.book-card__action--ghost:hover {
  background: var(--vp-c-brand-soft);
}

.book-card__action--primary {
  border-color: var(--vp-c-brand-1);
  background: var(--vp-c-brand-1);
  color: #fff;
  cursor: pointer;
}

.book-card__action--primary:hover {
  background: var(--vp-c-brand-2);
}

.book-preview {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
  background: rgba(8, 15, 30, 0.72);
  backdrop-filter: blur(6px);
}

.book-preview__panel {
  display: flex;
  flex-direction: column;
  width: min(1100px, 100%);
  height: min(860px, 92vh);
  overflow: hidden;
  border: 1px solid rgba(148, 163, 184, 0.25);
  border-radius: 16px;
  background: var(--vp-c-bg);
  box-shadow: 0 30px 80px -30px rgba(0, 0, 0, 0.7);
}

.book-preview__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1rem 1.25rem;
  border-bottom: 1px solid var(--vp-c-divider);
}

.book-preview__heading {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  min-width: 0;
}

.book-preview__badge {
  flex-shrink: 0;
  padding: 0.2rem 0.5rem;
  border-radius: 6px;
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.12em;
}

.book-preview__heading h2 {
  overflow: hidden;
  margin: 0;
  font-family: var(--font-heading);
  font-size: 1rem;
  font-weight: 600;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.book-preview__close {
  display: inline-flex;
  flex-shrink: 0;
  align-items: center;
  justify-content: center;
  width: 2rem;
  height: 2rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  background: var(--vp-c-bg-soft);
  color: var(--vp-c-text-2, var(--vp-c-text));
  cursor: pointer;
  transition:
    color 0.2s ease,
    background-color 0.2s ease;
}

.book-preview__close:hover {
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
}

.book-preview__close svg {
  width: 1rem;
  height: 1rem;
}

.book-preview__viewer {
  flex: 1;
  min-height: 0;
  background: #52565e;
}

.book-preview__viewer iframe {
  display: block;
  width: 100%;
  height: 100%;
  border: 0;
}

.book-preview__footer {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.75rem 1.25rem;
  border-top: 1px solid var(--vp-c-divider);
  font-size: 0.75rem;
}

.book-preview__footer p {
  margin: 0;
  color: var(--vp-c-text-2, var(--vp-c-text));
}

.book-preview__actions {
  display: flex;
  gap: 0.75rem;
}

.book-preview__actions a {
  color: var(--vp-c-brand-1);
  font-weight: 600;
  text-decoration: none;
}

.book-preview__actions a:hover {
  text-decoration: underline;
}

.book-preview-enter-active,
.book-preview-leave-active {
  transition: opacity 0.2s ease;
}

.book-preview-enter-from,
.book-preview-leave-to {
  opacity: 0;
}

:global([data-theme="dark"]) .book-card__level,
:global([data-theme="dark"]) .book-shelf__tab-count {
  background: rgba(148, 163, 184, 0.14);
}

@media (max-width: 719px) {
  .book-shelf {
    padding: 1.5rem 0 3rem;
  }

  .book-shelf__search {
    flex-wrap: wrap;
  }

  .book-shelf__search-field {
    width: 100%;
  }

  .book-card {
    grid-template-columns: 1fr;
  }

  .book-card__cover {
    min-height: 115px;
  }

  .book-card__cover-label {
    font-size: 2rem;
  }

  .book-card__body {
    padding: 0.85rem;
  }

  .book-preview {
    padding: 0.5rem;
  }

  .book-preview__panel {
    height: 96vh;
    border-radius: 12px;
  }

  .book-preview__footer {
    justify-content: center;
    text-align: center;
  }
}
</style>
