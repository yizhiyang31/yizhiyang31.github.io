---
title: Cursor 接入 stylewx MCP（公众号排版）笔记
excerpt: 在 Cursor 中配置 stylewx MCP：拿到微信 AppID/AppSecret、写入 mcp.json、排查启动失败与一直连接中。
author: yizhiyang
date: 2026-12-17
category:
  - 人工智能
tag:
  - Cursor
  - MCP
  - stylewx
  - 微信公众号
  - 学习笔记
---

# Cursor 接入 stylewx MCP（公众号排版）

stylewx 是面向 Agent 的微信公众号排版 MCP：把 Markdown 排成可发布的公众号稿，并可发到草稿箱。本文记录在 Cursor 中的完整配置过程与踩坑。

> 文中截图已对 **公众号名称、AppID、AppSecret、邮箱、原始 ID** 等敏感信息做马赛克处理。请勿把真实密钥提交到 Git 或发到公开聊天。

---

## 1. 它能做什么

- 品牌 / 主题 / 富组件 / 排版预览 / 发布草稿（约 28 个 MCP 工具）
- 只负责排版与发布草稿，不负责写正文
- 可选本地 Web 编辑器（HTTP 模式）做人工微调

典型对话示例：

- 「用 stylewx 把这篇 Markdown 排成公众号文章」
- 「列出主题，选一个适合技术文的，预览后发草稿箱」

---

## 2. 在 Cursor 里加 MCP

配置文件一般在用户目录：`~/.cursor/mcp.json`（Windows 即 `%USERPROFILE%\.cursor\mcp.json`）。

推荐最终写法（本机已全局安装包后，用 `node` 直连，避免 `npx` 卡住）：

```json
{
  "mcpServers": {
    "stylewx": {
      "type": "stdio",
      "command": "C:\\Program Files\\nodejs\\node.exe",
      "args": [
        "C:\\Program Files\\nodejs\\node_modules\\@stylewx\\mcp-server\\dist\\index.js"
      ],
      "env": {
        "WECHAT_APP_ID": "你的AppID",
        "WECHAT_APP_SECRET": "你的AppSecret"
      }
    }
  }
}
```

说明：

| 项 | 说明 |
| --- | --- |
| 仅排版预览 | 可不配 `WECHAT_*` |
| 发布草稿 | 必须配 `WECHAT_APP_ID` / `WECHAT_APP_SECRET`，并配置 API IP 白名单 |
| 首次安装 | `npm install -g @stylewx/mcp-server`，Node.js ≥ 20 |

改完后在 **Cursor Settings → MCP** 中 Reload `stylewx`。

---

## 3. 如何找到 AppID / AppSecret

### 3.1 不要停在「账号设置」

公众平台 **设置与开发 → 账号设置** 只有公开资料。这里的 `gh_…` 是原始 ID / 微信号，**不是** AppID，也看不到 AppSecret。

![账号设置页没有密钥](./images/01-account-settings.png)

### 3.2 「开发接口管理」已迁移

点 **开发接口管理** 会看到迁移通知：自 2025-12-01 起，开发管理迁到 **微信开发者平台**。

![开发接口管理迁移通知](./images/02-dev-api-migrated.png)

### 3.3 去微信开发者平台拿密钥

1. 打开 [https://developers.weixin.qq.com/platform/](https://developers.weixin.qq.com/platform/)
2. 用**管理员或开发者**微信扫码登录（仅运营者权限不够）
3. **我的业务 → 公众号/服务号** → 选中账号 → **基础信息**
4. 复制 **AppID**
5. 在 **开发密钥** 里点 **启用**，按提示验证后拿到 **AppSecret**（只显示一次，立刻另存）
6. 同一区域配置 **API IP 白名单**（本机公网 IP）

![开发者平台基础信息与开发密钥入口](./images/03-developer-platform-basic.png)

启用成功后会出现弹窗，平台提示密钥不再储存/展示：

![启用 AppSecret 弹窗（敏感信息已马赛克）](./images/04-enable-appsecret.png)

个人主体需完成管理员实名；非个人主体通常需微信认证，否则可能无法启用 AppSecret。

---

## 4. 踩坑记录

### 4.1 `npx @stylewx/mcp-server` 启动失败

报错类似：`could not determine executable to run` / `Server exited during startup`。

![Cursor MCP 启动失败](./images/05-mcp-startup-error.png)

原因：包有两个 bin（`stylewx` / `stylewx-mcp`），裸跑包名时 npx 无法选定入口。

可选修复：

```json
"args": ["-y", "-p", "@stylewx/mcp-server", "stylewx-mcp"]
```

更稳妥：全局安装后用本文第 2 节的 `node` + `dist/index.js` 绝对路径。

### 4.2 一直显示 Connecting…

![MCP 一直连接中](./images/06-mcp-connecting.png)

常见原因是 `npx` 首次拉包过慢或卡住。改为本机绝对路径直连后，通常可在秒级就绪。

### 4.3 发布接口 40164

调用微信 API 时 IP 不在白名单。到开发者平台 **基础信息 → 开发密钥 → API IP 白名单** 添加当前公网 IP。

---

## 5. 使用方式速览

在 Agent 对话里直接说需求即可，常见工作流：

```
brand_list / brand_apply（可选）
  → list_themes / tweak_theme
  → list_components
  → 写 Markdown + ::: 富组件
  → render_preview / review_article
  → publish_draft（需凭据 + IP 白名单）
```

富组件示例：

```markdown
:::cover{title="文章标题" subtitle="副标题" author="作者"}
:::

正文……

:::end-card{title="感谢阅读"}
:::
```

可选本地编辑器（与 Cursor 的 stdio MCP 可并存）：

```bash
npx -y -p @stylewx/mcp-server stylewx-mcp --transport http --port 3777
```

浏览器打开：http://localhost:3777/editor

---

## 6. 安全清单

- [ ] AppSecret 只放本地 `mcp.json` 的 `env`，不入库、不截图明文
- [ ] 若密钥曾出现在聊天/截图，到开发者平台 **重置** 并更新本地配置
- [ ] 发布前确认 IP 白名单
- [ ] 未认证账号能力可能受限，以微信后台实际权限为准

---

## 参考

- stylewx 仓库：[https://github.com/wjunhere/stylewx](https://github.com/wjunhere/stylewx)
- 微信开发者平台：[https://developers.weixin.qq.com/platform/](https://developers.weixin.qq.com/platform/)
- 公众号开发管理迁移说明：[https://developers.weixin.qq.com/doc/subscription/guide/dev/migration.html](https://developers.weixin.qq.com/doc/subscription/guide/dev/migration.html)
