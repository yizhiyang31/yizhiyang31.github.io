# -*- coding: utf-8 -*-
"""将《尚硅谷大模型技术之 NLP》PDF 按章节转换为博客 Markdown。

规则：
- 用 PDF 书签还原章/节/小节标题层级，按原页顺序输出 9 篇章节文章；
- 保留每页页码标记、页眉与宣传行，交界页按章标题拆分；
- 代码行按带底色的矩形区域识别，并保留缩进；
- 多列表格按 PDF 绘制的竖线识别，支持跨页续表；
- 图片（含公式图）按出现位置提取到 images/，重复图片复用同一文件；
- 页眉 logo 不重复提取，正文中的配图/公式图全部保留。
"""
import io
import os
import re
import shutil

import pdfplumber
import pypdfium2 as pdfium
from PIL import Image
from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_PATH = os.path.join(ROOT, "大模型技术之NLP1.0.3.pdf")
OUT_DIR = os.path.join(ROOT, "docs", "posts", "ai", "nlp")
IMG_DIR = os.path.join(OUT_DIR, "images")
IMG_REL = "./images"

AUTHOR = "yizhiyang"
DATE = "2026-12-12"
CATEGORY = "人工智能"
TAGS = ["NLP", "大模型", "学习笔记"]

CHAPTERS = [
    {
        "slug": "01-nlp-intro",
        "title": "第 1 章 NLP 导论",
        "excerpt": "自然语言处理的定义、常见任务与文本转换等导论内容。",
    },
    {
        "slug": "02-environment-setup",
        "title": "第 2 章 环境准备",
        "excerpt": "Conda 环境创建、PyTorch 与常用依赖安装。",
    },
    {
        "slug": "03-text-representation",
        "title": "第 3 章 文本表示",
        "excerpt": "文本表示、分词、词表构建与常见分词工具。",
    },
    {
        "slug": "04-sequential-models",
        "title": "第 4 章 传统序列模型",
        "excerpt": "RNN、LSTM、GRU 等传统序列模型、API 参数与案例实操。",
    },
    {
        "slug": "05-seq2seq",
        "title": "第 5 章 Seq2Seq 模型",
        "excerpt": "Seq2Seq 的模型结构、编码器、解码器与案例实现。",
    },
    {
        "slug": "06-attention",
        "title": "第 6 章 Attention 机制",
        "excerpt": "Attention 机制的工作原理、评分函数与中英翻译案例。",
    },
    {
        "slug": "07-transformer",
        "title": "第 7 章 Transformer 模型",
        "excerpt": "Transformer 的整体结构、自注意力、位置编码与翻译案例。",
    },
    {
        "slug": "08-pretrained-models",
        "title": "第 8 章 预训练模型",
        "excerpt": "预训练模型概述、分类、主流模型与文本分类案例。",
    },
    {
        "slug": "09-appendix",
        "title": "第 9 章 附录",
        "excerpt": "NLTK、TensorBoard 等附录资料。",
    },
]

CODE_FONTS = ("Consolas", "Courier")
HEADER_MARK = "尚硅谷大模型技术之nlp"
FOOTER_MARK = "更多java大数据前端python人工智能资料下载"


def norm(s):
    s = s.replace("\xa0", " ").replace("\uf0d8", "")
    return re.sub(r"[\s.。:：,，()（）\-—–]+", "", s).lower()


def clean_text(s):
    s = s.replace("\xa0", " ").replace("\x00", "")
    s = "".join(ch for ch in s if not (0xD800 <= ord(ch) <= 0xDFFF))
    s = re.sub(r"\s*\uf0d8\s*", "- ", s)
    return s.strip()


def escape_angle(s):
    return s.replace("<", "&lt;").replace(">", "&gt;")


def guess_lang(code):
    head = code.strip()
    if re.search(r"<\/?[a-zA-Z-]+[\s>]", head):
        return "xml"
    if re.search(r"^\s*[.#a-zA-Z][\w-]*\s*\{", head, re.M) and "function" not in head:
        return "css"
    if re.search(r"^\s*\{?\s*\"[\w-]+\"\s*:", head, re.M) or head.startswith("{") or head.startswith("["):
        return "json"
    if re.search(r"\b(def |import |from |class |with |print\(|torch\.|plt\.|np\.|pd\.)", head):
        return "python"
    if re.search(r"^\s*(npm|pip|pip3|node|yarn|pnpm|cd|git|mkdir|nvidia-smi)\b", head, re.M):
        return "bash"
    return ""


def has_code_font(segs):
    return any(any(f in s["font"] for f in CODE_FONTS) for s in segs)


def is_bold_seg(s):
    return "Bold" in s["font"] or "Black" in s["font"]


def flatten_outline(reader):
    items = []

    def walk(nodes, level):
        for node in nodes or []:
            if isinstance(node, list):
                walk(node, level + 1)
                continue
            try:
                page = reader.get_destination_page_number(node) + 1
            except Exception:
                continue
            title = str(node.title).strip()
            top = None
            try:
                top = float(node.top)
            except Exception:
                try:
                    top = float(node.get("/Top"))
                except Exception:
                    pass
            items.append(
                {
                    "level": level,
                    "title": title,
                    "norm": norm(title),
                    "page": page,
                    "top": top,
                }
            )

    walk(reader.outline, 1)
    return items


def collect_rows(page):
    rows = []
    for ln in page.extract_text_lines(x_tolerance=1.5, y_tolerance=3):
        segs = []
        parts = []
        prev_x1 = None
        for ch in sorted(ln["chars"], key=lambda c: c["x0"]):
            t = ch["text"].replace("\xa0", " ")
            if not t.strip() and t != " ":
                continue
            if (
                t.strip()
                and prev_x1 is not None
                and ch["x0"] - prev_x1 > 1.5
                and (not parts or not parts[-1].endswith(" "))
            ):
                parts.append(" ")
            parts.append(t)
            prev_x1 = ch["x1"] if prev_x1 is None else max(prev_x1, ch["x1"])
            segs.append(
                {
                    "text": t,
                    "font": ch["fontname"],
                    "size": round(ch["size"], 1),
                    "x0": ch["x0"],
                    "x1": ch["x1"],
                    "bold": is_bold_seg({"font": ch["fontname"]}),
                }
            )
        if not segs:
            continue
        text = "".join(parts)
        if not text.strip():
            continue
        rows.append(
            {
                "top": ln["top"],
                "bottom": ln["bottom"],
                "y": (ln["top"] + ln["bottom"]) / 2,
                "x0": ln["x0"],
                "x1": ln["x1"],
                "text": text,
                "segs": segs,
            }
        )
    return rows


def is_header(row):
    if row["top"] >= 80:
        return False
    raw = row["text"].strip()
    if raw and all(ch in "—–―-" for ch in raw):
        return True
    n = norm(row["text"])
    return HEADER_MARK in n


def is_footer(row):
    n = norm(row["text"])
    return FOOTER_MARK in n and "尚硅谷官网" in n


def is_code_row(row, code_rects):
    cy = row["y"]
    if any(r["top"] - 1 <= cy <= r["bottom"] + 1 for r in code_rects):
        return True
    return has_code_font(row["segs"]) and row["x0"] <= 95


def inline_md(row):
    # 字体级别的加粗在 WPS 导出的 PDF 中被拆成大量单字片段，
    # 直接输出视觉行文本可避免 **字**字** 的伪加粗噪声。
    return escape_angle(clean_text(row["text"]))


def table_rows(table):
    rows = []
    for row in table.extract():
        cells = []
        for cell in row:
            c = "" if cell is None else str(cell)
            c = escape_angle(c.replace("\r", " "))
            c = c.replace("\n", "<br>").replace("|", "\\|")
            cells.append(c.strip())
        if any(cells):
            rows.append(cells)
    return rows


def render_table(rows):
    if not rows:
        return []
    width = max(len(r) for r in rows)
    if width < 2:
        return []
    out = []
    header = rows[0] + [""] * (width - len(rows[0]))
    out.append("| " + " | ".join(header) + " |")
    out.append("| " + " | ".join(["---"] * width) + " |")
    for row in rows[1:]:
        row = row + [""] * (width - len(row))
        out.append("| " + " | ".join(row) + " |")
    out.append("")
    return out


def looks_like_header_row(row):
    return len(row) >= 2 and all(len(c) <= 12 for c in row if c)


def save_image(data, name):
    ext = "jpg"
    try:
        img = Image.open(io.BytesIO(data))
        fmt = (img.format or "").upper()
        if fmt == "PNG":
            ext = "png"
        elif fmt in ("JPEG", "JPG"):
            ext = "jpg"
        elif fmt:
            ext = fmt.lower()
            if ext not in ("png", "jpg", "jpeg", "gif", "webp"):
                ext = "png"
    except Exception:
        ext = "bin"
    filename = os.path.splitext(name)[0] + "." + ext
    path = os.path.join(IMG_DIR, filename)
    if not os.path.exists(path):
        with open(path, "wb") as fh:
            fh.write(data)
    return filename


def is_math_row(row):
    return any("CambriaMath" in s["font"] for s in row["segs"])


def math_groups(rows):
    groups = []
    current = []
    for row in rows:
        if is_math_row(row):
            if current and row["top"] - current[-1]["bottom"] > 22:
                groups.append(current)
                current = []
            current.append(row)
        elif current:
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups


def render_formula(doc, pageno, group, counter):
    page = doc[pageno - 1]
    width, height = page.get_size()
    x0 = max(0.0, min(r["x0"] for r in group) - 8)
    x1 = min(width, max(r["x1"] for r in group) + 8)
    top = max(0.0, min(r["top"] for r in group) - 8)
    bottom = min(height, max(r["bottom"] for r in group) + 8)
    crop = (x0, height - bottom, width - x1, top)
    bitmap = page.render(scale=3, crop=crop)
    counter[0] += 1
    name = f"nlp_p{pageno}_formula{counter[0]}.png"
    bitmap.to_pil().save(os.path.join(IMG_DIR, name))
    return {"y": top, "name": name}


def page_images(page, seen, counter):
    out = []
    for info in page.images:
        name = str(info.get("name") or "")
        x0, top = float(info["x0"]), float(info["top"])
        w = float(info["width"])
        # 每页顶部的小 logo 是页眉图片，正文用文字 blockquote 保留
        if top < 70 and w < 80:
            continue
        try:
            data = info["stream"].get_data()
        except Exception:
            continue
        if name in seen:
            filename = seen[name]
        else:
            counter[0] += 1
            filename = save_image(data, f"nlp_p{page.page_number}_img{counter[0]}")
            seen[name] = filename
        out.append({"y": top, "name": filename})
    return out


def find_split(rows, title_norm, expected_top, page_height):
    candidates = [r for r in rows if norm(r["text"]) == title_norm]
    if not candidates:
        return None
    if expected_top is None:
        return candidates[0]
    expected_y = page_height - expected_top
    return min(candidates, key=lambda r: abs(r["y"] - expected_y))


def convert():
    reader = PdfReader(PDF_PATH)
    page_count = len(reader.pages)
    outline = flatten_outline(reader)

    level1 = [it for it in outline if it["level"] == 1]
    if len(level1) != len(CHAPTERS):
        raise RuntimeError(f"书签章数 {len(level1)} 与预期 {len(CHAPTERS)} 不一致")

    ranges = []
    for i, item in enumerate(level1):
        start = item["page"]
        end = level1[i + 1]["page"] if i + 1 < len(level1) else page_count
        ranges.append((start, end, item))

    if os.path.isdir(IMG_DIR):
        shutil.rmtree(IMG_DIR)
    os.makedirs(IMG_DIR, exist_ok=True)

    seen_images = {}
    image_counter = [0]
    formula_counter = [0]
    pdfdoc = pdfium.PdfDocument(PDF_PATH)

    with pdfplumber.open(PDF_PATH) as pdf:
        for idx, (chapter, (start, end, chapter_item)) in enumerate(zip(CHAPTERS, ranges)):
            used_headings = set()
            pending_header = None
            md = [
                "---",
                f"title: {chapter['title']}",
                f"excerpt: {chapter['excerpt']}",
                f"author: {AUTHOR}",
                f"date: {DATE}",
                "category:",
                f"  - {CATEGORY}",
                "tag:",
            ]
            md += [f"  - {t}" for t in TAGS]
            md += ["---", "", f"# {chapter['title']}", "", chapter["excerpt"], "", "<!-- more -->", ""]

            code_buf = []
            last_code_x1 = 0.0

            def flush_code():
                nonlocal code_buf, last_code_x1
                while code_buf and not code_buf[0].strip():
                    code_buf.pop(0)
                while code_buf and not code_buf[-1].strip():
                    code_buf.pop()
                if code_buf:
                    lang = guess_lang("\n".join(code_buf))
                    md.append("```" + lang)
                    md.extend(code_buf)
                    md.append("```")
                    md.append("")
                code_buf = []
                last_code_x1 = 0.0

            def flush_table():
                nonlocal pending_header
                if pending_header:
                    md.extend(render_table([pending_header]))
                    md.append("")
                    pending_header = None

            def handle_table(rows):
                nonlocal pending_header
                rows = [r for r in rows if any(c for c in r)]
                if not rows:
                    return
                if pending_header:
                    if rows and [norm(c) for c in rows[0]] == [norm(c) for c in pending_header]:
                        rows = rows[1:]
                    rows = [pending_header] + rows
                    pending_header = None
                if len(rows) == 1 and looks_like_header_row(rows[0]):
                    pending_header = rows[0]
                    return
                md.extend(render_table(rows))

            for pno in range(start - 1, min(end, page_count)):
                page = pdf.pages[pno]
                pageno = pno + 1
                rows = collect_rows(page)
                code_rects = [
                    r
                    for r in page.rects
                    if r["width"] > 300 and 9 < r["height"] < 30 and r["x0"] <= 95
                ]
                images = page_images(page, seen_images, image_counter)
                tables = [
                    t for t in page.find_tables() if max((len(r) for r in t.extract()), default=0) >= 2
                ]

                lo_y = hi_y = None
                if idx > 0 and pageno == start:
                    split = find_split(
                        rows, chapter_item["norm"], chapter_item["top"], page.height
                    )
                    if split:
                        lo_y = split["y"]
                if idx + 1 < len(ranges) and pageno == end:
                    nxt = ranges[idx + 1][2]
                    split = find_split(rows, nxt["norm"], nxt["top"], page.height)
                    if split:
                        hi_y = split["y"]

                def in_range(obj_y):
                    return (lo_y is None or obj_y >= lo_y - 0.5) and (
                        hi_y is None or obj_y < hi_y - 0.5
                    )

                rows = [r for r in rows if in_range(r["y"])]
                images = [im for im in images if in_range(im["y"])]
                tables = [t for t in tables if in_range((t.bbox[1] + t.bbox[3]) / 2)]
                formula_groups = [g for g in math_groups(rows) if in_range(g[0]["y"])]
                formulas = [
                    render_formula(pdfdoc, pageno, g, formula_counter)
                    for g in formula_groups
                ]
                math_row_ids = {id(r) for g in formula_groups for r in g}

                flush_code()
                md.append(f"<!-- PDF 第 {pageno} 页 -->")
                md.append("")
                header_lines = [clean_text(r["text"]) for r in rows if is_header(r)]
                footer_lines = [clean_text(r["text"]) for r in rows if is_footer(r)]
                for line in header_lines + footer_lines:
                    md.append("> " + line + "  ")
                if header_lines or footer_lines:
                    md.append("")

                table_zones = [t.bbox for t in tables]
                events = []
                for t in tables:
                    events.append((t.bbox[1], -1, "table", t))
                for im in images:
                    events.append((im["y"], 0, "image", im))
                for f in formulas:
                    events.append((f["y"], 0, "formula", f))
                for r in rows:
                    if is_header(r) or is_footer(r) or id(r) in math_row_ids:
                        continue
                    events.append((r["y"], 1, "row", r))
                events.sort(key=lambda e: (e[0], e[1]))

                for _, _, kind, obj in events:
                    if kind == "table":
                        flush_code()
                        handle_table(table_rows(obj))
                        continue

                    if kind == "image":
                        flush_code()
                        md.append(f"![第 {pageno} 页配图]({IMG_REL}/{obj['name']})")
                        md.append("")
                        continue

                    if kind == "formula":
                        flush_code()
                        md.append(f"![第 {pageno} 页公式]({IMG_REL}/{obj['name']})")
                        md.append("")
                        continue

                    row = obj
                    if any(z[1] - 1 <= row["y"] <= z[3] + 1 for z in table_zones):
                        continue

                    heading = None
                    nt = norm(row["text"])
                    if nt:
                        for item in outline:
                            if item["level"] < 2 or item["norm"] != nt:
                                continue
                            key = (item["level"], item["norm"], item["page"], item["top"])
                            if key in used_headings:
                                continue
                            if not (item["page"] - 1 <= pageno <= item["page"] + 1):
                                continue
                            if item["top"] is not None:
                                expected = page.height - item["top"]
                                if abs(row["y"] - expected) > 45:
                                    continue
                            heading = item
                            used_headings.add(key)
                            break

                    if heading:
                        flush_code()
                        md.append("")
                        md.append(
                            "#" * heading["level"] + " " + escape_angle(clean_text(row["text"]))
                        )
                        md.append("")
                        continue

                    if is_code_row(row, code_rects):
                        indent = max(0, int(round((row["x0"] - 90) / 5.5)))
                        line = " " * min(indent, 12) + clean_text(row["text"])
                        if (
                            code_buf
                            and last_code_x1 > 480
                            and row["x0"] <= 92
                            and len(line.strip()) <= 12
                            and not line.strip().startswith(("#", "//", "/"))
                        ):
                            code_buf[-1] += line.strip()
                        else:
                            code_buf.append(line.rstrip())
                        last_code_x1 = row["x1"]
                        continue

                    flush_code()
                    text = inline_md(row)
                    if not text:
                        continue
                    big_bold = any(s["bold"] and s["size"] >= 12 for s in row["segs"])
                    if big_bold:
                        md.append("**" + text + "**  ")
                    else:
                        md.append(text + "  ")

                flush_code()

            flush_table()

            # 压缩连续空行，保留一个空行作为分隔
            out = []
            for line in md:
                if line == "" and out and out[-1] == "":
                    continue
                out.append(line)
            text = "\n".join(out).rstrip() + "\n"
            path = os.path.join(OUT_DIR, chapter["slug"] + ".md")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {os.path.relpath(path, ROOT)}: {len(text)} chars")

    pdfdoc.close()


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    convert()
