# 程序员 AI 画图方法笔记

> 来源：鱼皮 · AI 画图教程  
> 整理自字幕转记 `哔哩哔哩_字幕转记_1216_2142.docx`

---

## 1. 开场：这些图都是 AI 画的

架构图、流程图、思维导图是程序员日常刚需。传统手动画复杂架构图可能要几小时；用 AI 往往几分钟就能出专业图。

![AI 生成的架构图示例](notes-assets/ai-draw/ad-01.jpeg)

![AI 生成的数据大屏示例](notes-assets/ai-draw/ad-33.jpeg)

---

## 2. AI 画图的本质

> 让 AI 生成**绘图工具能理解的文本/代码**，再导入对应工具渲染。

发挥的是：**AI 的创意 + 工具的渲染能力**。建议用对话式 AI 搭配合适的绘图引擎。

![工具与模型搭配建议](notes-assets/ai-draw/ad-03.jpeg)

---

## 3. 五大类方法

### 一、文本绘图（最推荐日常用）

用简短描述让 AI 生成绘图 DSL，再渲染成图。主流包括 **Mermaid**、**PlantUML** 等。

![文本绘图介绍](notes-assets/ai-draw/ad-04.jpeg)

**典型流程：** 提示词 → AI 生成代码 → 粘贴到 Mermaid / PlantUML 渲染环境（语雀、编辑器插件、在线站点等）。

![登录流程图示例](notes-assets/ai-draw/ad-06.jpeg)

不满意就改文本，自动重新渲染。还可生成时序图、架构图等：

![时序图 / 架构图效果](notes-assets/ai-draw/ad-07.jpeg)

四种文本绘图工具对比（Mermaid / PlantUML / Flowchart / Graphviz）：

![四种文本绘图工具对比表](notes-assets/ai-draw/ad-08.jpeg)

**推荐选择：**

- 日常 → **Mermaid**
- 专业 UML → **PlantUML**
- 复杂拓扑 → **Graphviz**

---

### 二、网页绘图（更自由、可交互）

本质是用 **HTML / CSS / JS**「开发一张图」，用浏览器渲染，可做交互和动画。

![网页绘图介绍](notes-assets/ai-draw/ad-09.jpeg)

| 方向 | 说明 |
|------|------|
| 原生网页 | 直接用前端三件套画图 |
| **ECharts 等可视化库** | 数据大屏、图表看板 |
| 产品原型 | 快速出可点击原型，验证想法 |
| **SVG** | 矢量、无损缩放；适合图标、插画、技术示意图 |
| **Canvas** | 像素级绘制、性能好、动画丰富；适合海报、仪表盘 |

![产品原型示例](notes-assets/ai-draw/ad-10.jpeg)

![SVG 系统图示例](notes-assets/ai-draw/ad-13.jpeg)

![Canvas 海报 / 仪表板](notes-assets/ai-draw/ad-15.jpeg)

---

### 三、思维导图

用 AI 快速生成结构清晰的思维导图，并导出为常见软件可打开的格式（如 XMind、Markdown）。

![思维导图示例](notes-assets/ai-draw/ad-16.jpeg)

适合：学习路线梳理、知识整理、工作拆解。

---

### 四、专业绘图工具（AI + draw.io）

把 AI 和 **draw.io（diagrams.net）** 结合：自由度高、模板/图形库丰富，可导出图片、PDF、网页等。

![draw.io 介绍](notes-assets/ai-draw/ad-17.jpeg)

**流程：** 提示词生成 draw.io 代码 → 粘贴导入 → 微调排版。

![学习路线图 / 架构图效果](notes-assets/ai-draw/ad-18.jpeg)

**注意：** AI 有时会排版错乱，需要人工调整。按图的类型和复杂度选型更稳妥。

---

### 五、趣味 / 创意绘图

适合整活：用 **Emoji**、**ASCII 字符画** 等拼图。

![Emoji / 趣味绘图示例](notes-assets/ai-draw/ad-19.jpeg)

---

## 4. 三个实用技巧

### 技巧一：提供示例图让 AI 模仿

看到好图想做同款：截图发给 AI，让它仿照生成（尤其适合 draw.io）。

![参考图模仿示意](notes-assets/ai-draw/ad-21.jpeg)

![仿照生成结果对比](notes-assets/ai-draw/ad-22.jpeg)

### 技巧二：截图 + 红圈标注，精准修改

对局部不满意：截图 → 在问题处画红圈 → 说明怎么改。

![标注修改示意](notes-assets/ai-draw/ad-25.jpeg)

![对话中说明修改点](notes-assets/ai-draw/ad-27.jpeg)

代价：往往要整图重生成，可能多轮调整。

### 技巧三：配置专业「技法」预设

效果高度依赖提示词。可在 **Cursor Rules**（或同类系统提示）里加「专业架构图绘制规范」，对话时按需启用。

![配置 Rules](notes-assets/ai-draw/ad-30.jpeg)

![按规则生成的效果](notes-assets/ai-draw/ad-31.jpeg)

### 补充：组合生成

不确定哪种 DSL 最好时，可让 AI **同时输出多种绘图代码**再挑选。了解即可：更慢、成本更高。

---

## 5. 选型速查

| 需求 | 优先方案 |
|------|----------|
| 日常流程 / 时序 / 简单架构 | Mermaid |
| UML / 复杂交互 | PlantUML |
| 复杂拓扑 | Graphviz |
| 数据大屏 / 交互演示 | 网页 + ECharts / Canvas |
| 图标 / 矢量素材 | SVG |
| 学习路线 / 知识梳理 | 思维导图（Markdown / XMind） |
| 高度自定义、可精细拖拽 | AI + draw.io |
| 整活 | Emoji / 字符画 |

---

## 6. 一句话小结

> AI 画图 = 生成可渲染代码 + 选对工具；日常优先 Mermaid，复杂交互用网页，精细排版用 draw.io，再用示例图、标注修改和规则预设把效果稳住。
