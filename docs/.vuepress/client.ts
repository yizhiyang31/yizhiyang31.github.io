import { Fragment, computed, defineComponent, h, onMounted, watch } from "vue";
import {
  Content,
  defineClientConfig,
  useFrontmatter,
  useRoute,
  useRouter,
} from "vuepress/client";
import MainLayout from "@theme-hope/components/base/MainLayout.js";
import DefaultNotFound from "@theme-hope/layouts/base/NotFound.js";
import SkipLink from "@theme-hope/components/base/SkipLink.js";
import ArticleList from "@theme-hope/components/blog/ArticleList.js";
import BloggerInfo from "@theme-hope/components/blog/BloggerInfo.js";
import CategoryPage from "@theme-hope/components/blog/CategoryPage.js";
import TagList from "@theme-hope/components/blog/TagList.js";
import { useTagMap } from "@theme-hope/composables/blog/useTagMap.js";
import DefaultBlogLayout from "@theme-hope/layouts/blog/Blog.js";
import BookShelf from "./components/BookShelf.vue";
import ToolShelf from "./components/ToolShelf.vue";

type BlogFrontmatter = {
  blog?: {
    type?: string;
    key?: string;
    name?: string;
  };
};

const sidebarDefaultArticles: Record<string, string> = {
  "/category/backend/": "/posts/backend/golang/01-go-intro-and-setup.html",
  "/category/engineering/": "/posts/engineering/git/01-git-operations.html",
  "/category/ai/": "/posts/ai/nlp/01-nlp-intro.html",
  "/category/dataStructure/": "/posts/dataStructure/algorithm/快速排序笔记.html",
};

const TagRootPage = defineComponent({
  name: "TagRootPage",
  setup(_props, { slots }) {
    const tagMap = useTagMap();

    const firstTagItems = computed(() => {
      const tags = Object.values(tagMap.value.map).sort(
        (a, b) => b.items.length - a.items.length,
      );

      return tags[0]?.items ?? [];
    });

    return () =>
      h(CategoryPage, null, {
        ...slots,
        default: () => [
          h(TagList),
          h(ArticleList, { items: firstTagItems.value }, slots),
        ],
      });
  },
});

const CategoryBlogLayout = defineComponent({
  name: "CategoryBlogLayout",
  setup(_props, { slots }) {
    const frontmatter = useFrontmatter<BlogFrontmatter>();
    const route = useRoute();
    const router = useRouter();

    const redirectToFirstArticle = () => {
      const target = sidebarDefaultArticles[route.path];

      if (target) void router.replace(target);
    };

    onMounted(() => {
      redirectToFirstArticle();
      watch(() => route.path, redirectToFirstArticle);
    });

    const isTagRoot = computed(() => {
      const blog = frontmatter.value.blog;

      return blog?.type === "category" && blog.key === "tag" && !blog.name;
    });

    return () => {
      if (frontmatter.value.blog?.type !== "category") {
        return h(DefaultBlogLayout, null, slots);
      }

      return h(Fragment, null, [
        h(SkipLink),
        h(
          MainLayout,
          {
            containerClass: "category-with-sidebar",
            noToc: true,
          },
          {
            ...slots,
            navScreenBottom: slots.navScreenBottom ?? (() => h(BloggerInfo)),
            default:
              slots.default ??
              (() =>
                isTagRoot.value
                  ? h(TagRootPage, null, slots)
                  : h(CategoryPage, null, slots)),
          },
        ),
      ]);
    };
  },
});

// VuePress 2 的 NotFound 布局不会自动渲染 404.md 正文，这里显式注入 Content
const CustomNotFound = defineComponent({
  name: "CustomNotFound",
  setup() {
    return () => h(DefaultNotFound, null, { default: () => h(Content) });
  },
});

export default defineClientConfig({
  enhance: ({ app }) => {
    app.component("BookShelf", BookShelf);
    app.component("ToolShelf", ToolShelf);
  },
  layouts: {
    Blog: CategoryBlogLayout,
    NotFound: CustomNotFound,
  },
});
