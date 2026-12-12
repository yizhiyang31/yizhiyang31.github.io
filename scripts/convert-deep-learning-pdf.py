# -*- coding: utf-8 -*-
"""将《尚硅谷大模型技术之深度学习》PDF 按章节转换为博客 Markdown。

规则：
- 用 PDF 书签还原章/节/小节标题层级，按原页顺序输出 9 篇章节文章；
- 保留每页页码标记、页眉与宣传行，交界页按章标题拆分；
- 代码行按带底色的矩形区域识别，并保留缩进；
- 多列表格按 PDF 绘制的竖线识别，含公式的单元格单独渲染为图片嵌入表格；
- 公式行按原样渲染为图片，避免 CambriaMath 字形映射丢失；
- 图片按出现位置提取到 images/dl/，重复图片复用同一文件。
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
PDF_PATH = os.path.join(ROOT, "大模型技术之深度学习1.3.0.pdf")
OUT_DIR = os.path.join(ROOT, "docs", "posts", "ai")
IMG_DIR = os.path.join(OUT_DIR, "images", "dl")
IMG_REL = "./images/dl"

AUTHOR = "yizhiyang"
DATE = "2026-12-12"
CATEGORY = "人工智能"
TAGS = ["深度学习", "PyTorch", "学习笔记"]

CHAPTERS = [
    {
        "slug": "01-deep-learning-overview",
        "title": "第 1 章 深度学习概述",
        "excerpt": "深度学习的基本概念、发展历程与典型应用。",
    },
    {
        "slug": "02-neural-network-basics",
        "title": "第 2 章 神经网络基础",
        "excerpt": "神经元、感知机、激活函数与神经网络的前向传播。",
    },
    {
        "slug": "03-neural-network-learning",
        "title": "第 3 章 神经网络的学习",
        "excerpt": "损失函数、梯度下降、数值微分与学习率等训练基础。",
    },
    {
        "slug": "04-backpropagation",
        "title": "第 4 章 反向传播算法",
        "excerpt": "计算图、链式法则与各层反向传播的实现。",
    },
    {
        "slug": "05-learning-tricks",
        "title": "第 5 章 学习的技巧",
        "excerpt": "参数初始化、正则化、批归一化与学习率衰减等训练技巧。",
    },
    {
        "slug": "06-pytorch-intro",
        "title": "第 6 章 PyTorch 简介",
        "excerpt": "PyTorch 环境、张量基础、自动求导与模型构建。",
    },
    {
        "slug": "07-deep-learning-with-pytorch",
        "title": "第 7 章 用 PyTorch 进行深度学习",
        "excerpt": "用 PyTorch 实现数据集、模型、训练与评估的完整流程。",
    },
    {
        "slug": "08-convolutional-neural-network",
        "title": "第 8 章 卷积神经网络",
        "excerpt": "卷积层、池化层与经典卷积网络结构。",
    },
    {
        "slug": "09-recurrent-neural-network",
        "title": "第 9 章 循环神经网络",
        "excerpt": "循环神经网络、LSTM 与序列建模实践。",
    },
]

CODE_FONTS = ("Consolas", "Courier")
HEADER_MARK = "尚硅谷大模型技术之深度学习"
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


def table_rows(table, cell_images=None):
    cell_images = cell_images or {}
    rows = []
    for ri, row in enumerate(table.extract()):
        cells = []
        for ci, cell in enumerate(row):
            image = cell_images.get((ri, ci))
            if image:
                c = f"![单元格公式]({IMG_REL}/{image})"
            else:
                c = "" if cell is None else str(cell)
                c = escape_angle(c.replace("\r", " "))
                c = c.replace("\n", "<br>").replace("|", "\\|")
                c = c.strip()
            cells.append(c)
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


def decode_surrogates(s):
    return s.encode("utf-16", "surrogatepass").decode("utf-16", "ignore")


def is_subsequence(a, b):
    it = iter(b)
    return all(ch in it for ch in a)


def pypdf_math_row_ids(reader_page, rows):
    """补检 pdfplumber 完全丢失字形的数学行。"""
    found = set()
    for line in (reader_page.extract_text() or "").splitlines():
        if not any(0xD800 <= ord(ch) <= 0xDFFF for ch in line):
            continue
        full = norm(decode_surrogates(line))
        for row in rows:
            key = norm(row["text"])
            if len(key) >= 6 and is_subsequence(key, full) and len(full) > len(key):
                found.add(id(row))
    return found


def math_groups(rows, extra_ids=None):
    extra_ids = extra_ids or set()
    groups = []
    current = []
    for row in rows:
        if is_math_row(row) or id(row) in extra_ids:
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


def render_bbox(doc, pageno, bbox, counter, prefix="formula", pad=8):
    page = doc[pageno - 1]
    width, height = page.get_size()
    x0, top, x1, bottom = bbox
    x0 = max(0.0, x0 - pad)
    x1 = min(width, x1 + pad)
    top = max(0.0, top - pad)
    bottom = min(height, bottom + pad)
    crop = (x0, height - bottom, width - x1, top)
    bitmap = page.render(scale=3, crop=crop)
    counter[0] += 1
    name = f"dl_p{pageno}_{prefix}{counter[0]}.png"
    bitmap.to_pil().save(os.path.join(IMG_DIR, name))
    return {"y": top, "name": name}


def render_formula(doc, pageno, group, counter):
    bbox = (
        min(r["x0"] for r in group),
        min(r["top"] for r in group),
        max(r["x1"] for r in group),
        max(r["bottom"] for r in group),
    )
    return render_bbox(doc, pageno, bbox, counter, "formula")


def math_cell_images(doc, page, table, pageno, counter):
    """渲染表格中含 CambriaMath 字形的单元格，返回 {(行, 列): 图片文件名}。"""
    images = {}
    chars = page.chars
    for ri, row in enumerate(table.rows):
        for ci, col in enumerate(table.columns):
            x0, y0, x1, y1 = col.bbox[0], row.bbox[1], col.bbox[2], row.bbox[3]
            if not any(
                "CambriaMath" in ch["fontname"]
                and x0 <= ch["x0"] <= x1
                and y0 <= ch["top"] <= y1
                for ch in chars
            ):
                continue
            images[(ri, ci)] = render_bbox(
                doc, pageno, (x0, y0, x1, y1), counter, "cell", pad=1
            )["name"]
    return images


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
            filename = save_image(data, f"dl_p{page.page_number}_img{counter[0]}")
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
                table_zones = [t.bbox for t in tables]
                table_cell_images = {
                    id(t): math_cell_images(pdfdoc, page, t, pageno, formula_counter)
                    for t in tables
                }
                extra_math_ids = pypdf_math_row_ids(reader.pages[pno], rows)
                text_rows = [
                    r
                    for r in rows
                    if not any(z[1] - 1 <= r["y"] <= z[3] + 1 for z in table_zones)
                ]
                formula_groups = [
                    g
                    for g in math_groups(text_rows, extra_math_ids)
                    if in_range(g[0]["y"])
                ]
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
                        handle_table(table_rows(obj, table_cell_images.get(id(obj), {})))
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
