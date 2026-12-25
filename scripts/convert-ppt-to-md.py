#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert PPT课件/*.pptx into VuePress Markdown pages with exported images."""

import os
import posixpath
import re
import shutil
import zipfile
from lxml import etree

ROOT = r"E:\yizhiyang\yizhiyang31.github.io"
PPT_DIR = os.path.join(ROOT, "PPT课件")
OUT_DIR = os.path.join(ROOT, "docs", "posts", "frontend", "html-css-ppt")
IMG_DIR = os.path.join(OUT_DIR, "images")
DATE = "2026-12-25"

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"a": A, "p": P, "r": R, "rel": REL}
R_EMBED = f"{{{R}}}embed"
R_ID = f"{{{R}}}id"

SLUGS = {
    "01HTML基础": "01-html-basic",
    "02表单和CSS基础": "02-forms-and-css-basic",
    "03盒子模型和浮动": "03-box-model-and-float",
    "04核心属性": "04-core-properties",
    "05元素类型和文本溢出": "05-element-types-and-overflow",
    "06定位锚点透明": "06-positioning-anchor-opacity",
    "07宽高自适应": "07-responsive-size",
    "08表格表单BFC": "08-tables-forms-bfc",
    "09图片整合和浏览器兼容": "09-sprites-and-compatibility",
    "10H5标签和表单": "10-h5-tags-and-forms",
    "11CSS3的其他属性和选择器": "11-css3-properties-and-selectors",
    "12弹性盒子和响应式": "12-flexbox-and-responsive",
    "13移动端书写的准备工作": "13-mobile-preparation",
    "14过渡和动画和转换": "14-transition-animation-transform",
    "15CSS3的3D设置和动画": "15-css3-3d-and-animation",
    "16grid布局": "16-grid-layout",
}

DISPLAY_TITLES = {
    "01HTML基础": "01 HTML 基础",
    "02表单和CSS基础": "02 表单和 CSS 基础",
    "03盒子模型和浮动": "03 盒子模型和浮动",
    "04核心属性": "04 核心属性",
    "05元素类型和文本溢出": "05 元素类型和文本溢出",
    "06定位锚点透明": "06 定位、锚点和透明",
    "07宽高自适应": "07 宽高自适应",
    "08表格表单BFC": "08 表格、表单与 BFC",
    "09图片整合和浏览器兼容": "09 图片整合和浏览器兼容",
    "10H5标签和表单": "10 H5 标签和表单",
    "11CSS3的其他属性和选择器": "11 CSS3 的其他属性和选择器",
    "12弹性盒子和响应式": "12 弹性盒子和响应式",
    "13移动端书写的准备工作": "13 移动端书写的准备工作",
    "14过渡和动画和转换": "14 过渡、动画和转换",
    "15CSS3的3D设置和动画": "15 CSS3 的 3D 设置和动画",
    "16grid布局": "16 Grid 布局",
}

BRANDING = {"Qian Feng Education", "北京千锋互联科技有限公司"}
NBSP = "\u00a0"
ZERO_WIDTH = re.compile(r"[\u200b-\u200f\ufeff]")
# Inline HTML-like tags that must not be interpreted as raw HTML by the renderer.
HTML_TAG_RE = re.compile(r"</?[A-Za-z\u4e00-\u9fff][\w\u4e00-\u9fff:.-]*(?:\s[^<>]*)?\s*/?>")
CODE_LINE_RE = re.compile(
    r"(</?[A-Za-z\u4e00-\u9fff][\w\u4e00-\u9fff:-]*(?:\s[^<>]*)?/?>"
    r"|^\s*[.#][A-Za-z_][\w.#\s,>:+\[\]=\"'-]*\{"
    r"|^\s*[A-Za-z-]+\s*:\s*[^;{]+\s*;"
    r"|^\s*[\w.#*>\s,:]+\{[^}]*\}"
    r"|^\s*(?:var|let|const|function|return|if|else|for|while|new|document\.|window\.|console\.|alert\()"
    r"|^\s*\};?\s*$)"
)
JS_RE = re.compile(r"\b(?:var|let|const|function|return|document\.|window\.|console\.|alert\(|=>)\b")
CSS_RE = re.compile(r"(?:^\s*[.#][\w.#\s,>:+\[\]=\"'-]*\{|[a-z-]+\s*:\s*[^;]+;|^\s*\})")
NUM_PREFIX_RE = re.compile(r"^\s*(?:\d+\s*[、.．)）]|[（(]\d+[）)]|[一二三四五六七八九十]+\s*、|\d{2}\s*、)")


def norm_zip_path(base, target):
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(base), target))


def get_slide_files(z):
    pres = etree.fromstring(z.read("ppt/presentation.xml"))
    rels = etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    rmap = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
    slides = []
    for sld in pres.findall(".//p:sldIdLst/p:sldId", NS):
        target = rmap.get(sld.get(R_ID))
        if target:
            slides.append(norm_zip_path("ppt/presentation.xml", target))
    if not slides:
        slides = sorted(
            (n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)),
            key=lambda n: int(re.search(r"(\d+)\.xml$", n).group(1)),
        )
    return slides


def get_rels(z, part):
    rels_path = posixpath.join(
        posixpath.dirname(part), "_rels", posixpath.basename(part) + ".rels"
    )
    if rels_path not in z.namelist():
        return {}
    root = etree.fromstring(z.read(rels_path))
    return {
        r.get("Id"): norm_zip_path(part, r.get("Target"))
        for r in root.findall("rel:Relationship", NS)
    }


def clean_text(s):
    s = s.replace(NBSP, " ").replace("\u3000", " ")
    s = ZERO_WIDTH.sub("", s)
    s = re.sub(r"[ \t]+", " ", s)
    return s.strip()


def run_text(run):
    """Normalize a run without discarding significant leading/trailing spaces."""
    t = run.find("a:t", NS)
    if t is None or t.text is None:
        return ""
    s = t.text.replace(NBSP, " ").replace("\u3000", " ")
    s = ZERO_WIDTH.sub("", s)
    return re.sub(r"[ \t]+", " ", s)


def paragraph_info(para):
    """Return dict describing one <a:p> paragraph."""
    ppr = para.find("a:pPr", NS)
    lvl = int(ppr.get("lvl", "0")) if ppr is not None else 0
    lvl = min(lvl, 4)
    bullet = None
    if ppr is not None:
        if ppr.find("a:buAutoNum", NS) is not None:
            bullet = "num"
        elif ppr.find("a:buChar", NS) is not None:
            bullet = "char"
        elif ppr.find("a:buNone", NS) is not None:
            bullet = "none"

    # Build inline-formatted text from runs, fields, breaks and tabs.
    parts = []
    max_size = 0
    for child in para:
        tag = etree.QName(child).localname
        if tag == "r":
            text = run_text(child)
            if not text:
                continue
            rpr = child.find("a:rPr", NS)
            if rpr is not None and rpr.get("sz"):
                try:
                    max_size = max(max_size, int(rpr.get("sz")))
                except ValueError:
                    pass
            parts.append((text, rpr))
        elif tag == "fld":
            text = run_text(child)
            if text:
                parts.append((text, None))
        elif tag == "br":
            parts.append(("\n", None))
        elif tag == "tab":
            parts.append((" ", None))

    # Merge adjacent runs with the same emphasis flags before wrapping.
    merged = []
    for text, rpr in parts:
        bold = rpr is not None and rpr.get("b") == "1"
        italic = rpr is not None and rpr.get("i") == "1"
        if merged and merged[-1][1] == bold and merged[-1][2] == italic and merged[-1][0] != "\n":
            merged[-1] = (merged[-1][0] + text, bold, italic)
        else:
            merged.append((text, bold, italic))

    out = []
    for text, bold, italic in merged:
        if text == "\n":
            out.append("\n")
            continue
        if bold and text.strip() and "*" not in text and "_" not in text:
            text = f"**{text}**"
        elif italic and text.strip() and "*" not in text and "_" not in text:
            text = f"*{text}*"
        out.append(text)
    text = "".join(out)
    # A trailing run of spaces before soft line breaks is noise.
    text = "\n".join(line.strip() for line in text.split("\n"))
    text = re.sub(r"\n{2,}", "\n", text).strip()
    bold = any(rpr is not None and rpr.get("b") == "1" for _, rpr in parts)
    return {"text": text, "level": lvl, "bullet": bullet, "size": max_size, "bold": bold}


def shape_xfrm(elem):
    xfrm = elem.find("p:spPr/a:xfrm", NS)
    if xfrm is None:
        xfrm = elem.find("p:grpSpPr/a:xfrm", NS)
    if xfrm is None:
        xfrm = elem.find("p:xfrm", NS)
    return xfrm


def box_for(xfrm, tf):
    if xfrm is None:
        return None
    off = xfrm.find("a:off", NS)
    ext = xfrm.find("a:ext", NS)
    if off is None or ext is None:
        return None
    ox, oy, sx, sy = tf
    x = ox + sx * int(off.get("x", "0"))
    y = oy + sy * int(off.get("y", "0"))
    w = sx * int(ext.get("cx", "0"))
    h = sy * int(ext.get("cy", "0"))
    return (x, y, w, h)


def child_transform(xfrm, tf):
    if xfrm is None:
        return tf
    off = xfrm.find("a:off", NS)
    ext = xfrm.find("a:ext", NS)
    ch_off = xfrm.find("a:chOff", NS)
    ch_ext = xfrm.find("a:chExt", NS)
    if None in (off, ext, ch_off, ch_ext):
        return tf
    ox, oy, sx, sy = tf
    gx, gy = int(off.get("x", "0")), int(off.get("y", "0"))
    gw, gh = int(ext.get("cx", "1")) or 1, int(ext.get("cy", "1")) or 1
    cx, cy = int(ch_off.get("x", "0")), int(ch_off.get("y", "0"))
    cw, ch = int(ch_ext.get("cx", "1")) or 1, int(ch_ext.get("cy", "1")) or 1
    return (
        ox + sx * (gx - cx * gw / cw),
        oy + sy * (gy - cy * gh / ch),
        sx * gw / cw,
        sy * gh / ch,
    )


def extract_table(gframe):
    tbl = gframe.find(".//a:tbl", NS)
    if tbl is None:
        return None
    rows = []
    for tr in tbl.findall("a:tr", NS):
        cells = []
        for tc in tr.findall("a:tc", NS):
            lines = []
            for para in tc.findall(".//a:p", NS):
                txt = clean_text("".join(para.xpath(".//a:t/text()", namespaces=NS)))
                if txt:
                    lines.append(txt)
            cells.append(" ".join(lines))
        if any(c.strip() for c in cells):
            rows.append(cells)
    if not rows:
        return None
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    # Drop columns that are blank in every row (artifacts of merged cells).
    keep = [c for c in range(width) if any(r[c].strip() for r in rows)]
    if not keep:
        return None
    return [[r[c] for c in keep] for r in rows]


def merge_single_char_paras(paras):
    """Join vertical text boxes whose characters are split into separate paragraphs."""
    out = []
    buf = []
    for p in paras:
        txt = plain_text(p["text"])
        if len(txt) == 1 and re.match(r"[\u4e00-\u9fff]", txt) and p["bullet"] is None and "\n" not in p["text"]:
            buf.append(p)
            continue
        if buf:
            if len(buf) >= 3:
                joined = dict(buf[0])
                joined["text"] = "".join(plain_text(x["text"]) for x in buf)
                out.append(joined)
            else:
                out.extend(buf)
            buf = []
        out.append(p)
    if buf:
        if len(buf) >= 3:
            joined = dict(buf[0])
            joined["text"] = "".join(plain_text(x["text"]) for x in buf)
            out.append(joined)
        else:
            out.extend(buf)
    return out


def collect_items(container, z, rmap, tf, items):
    if container is None:
        return
    for elem in container:
        tag = etree.QName(elem).localname
        if tag == "grpSp":
            xfrm = shape_xfrm(elem)
            collect_items(elem.find("p:spTree", NS), z, rmap, child_transform(xfrm, tf), items)
        elif tag in ("sp", "cxnSp"):
            paras = [paragraph_info(p) for p in elem.findall(".//a:p", NS)]
            paras = merge_single_char_paras([p for p in paras if p["text"]])
            if not paras:
                continue
            box = box_for(shape_xfrm(elem), tf)
            items.append({
                "kind": "text",
                "x": box[0] if box else 0,
                "y": box[1] if box else 0,
                "w": box[2] if box else 0,
                "h": box[3] if box else 0,
                "paras": paras,
                "size": max(p["size"] for p in paras),
                "bold": any(p["bold"] for p in paras),
            })
        elif tag == "pic":
            blip = elem.find(".//a:blip", NS)
            if blip is None:
                continue
            rid = blip.get(R_EMBED)
            target = rmap.get(rid) if rid else None
            if not target or target not in z.namelist():
                continue
            box = box_for(shape_xfrm(elem), tf)
            items.append({
                "kind": "image",
                "x": box[0] if box else 0,
                "y": box[1] if box else 0,
                "w": box[2] if box else 0,
                "h": box[3] if box else 0,
                "media": target,
            })
        elif tag == "graphicFrame":
            rows = extract_table(elem)
            if rows:
                box = box_for(elem.find("p:xfrm", NS), tf)
                items.append({
                    "kind": "table",
                    "x": box[0] if box else 0,
                    "y": box[1] if box else 0,
                    "w": box[2] if box else 0,
                    "h": box[3] if box else 0,
                    "rows": rows,
                })


def strip_emphasis(text):
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", text)


def plain_text(text):
    return strip_emphasis(text).strip()


def escape_prose(text):
    """Escape raw HTML-ish sequences and Markdown line-start constructs in prose."""
    out = []
    for line in text.split("\n"):
        # Wrap HTML-like snippets in inline code so VuePress does not eat them.
        line = HTML_TAG_RE.sub(
            lambda m: f"`{m.group(0)}`" if "`" not in m.group(0)
            else m.group(0).replace("<", "&lt;").replace(">", "&gt;"),
            line,
        )
        # Escape markdown structural characters at line start.
        line = re.sub(r"^(\s*)([#>*+-]|\d+[.)])(\s+)", lambda m: f"{m.group(1)}\\{m.group(2)}{m.group(3)}", line)
        out.append(line)
    return "\n".join(out)


def guess_code_lang(block):
    if JS_RE.search(block):
        return "js"
    if CSS_RE.search(block):
        return "css"
    if "<" in block and ">" in block:
        return "html"
    return "text"


def is_code_line(line):
    # Prose containing an inline tag (e.g. "<span></span>没有具体含义...") stays prose.
    residual = HTML_TAG_RE.sub("", line).strip()
    cjk = len(re.findall(r"[\u4e00-\u9fff]", residual))
    if cjk > 10 or re.search(r"[，。；：]", residual):
        return False
    return bool(CODE_LINE_RE.search(line)) or (
        "<" in line and ">" in line and bool(HTML_TAG_RE.search(line))
    )


def render_table(rows):
    def cell(text):
        text = text.replace("|", "\\|").replace("\n", "<br>")
        return escape_prose(text).replace("\n", "<br>")

    header = [cell(c) for c in rows[0]]
    out = ["| " + " | ".join(header) + " |"]
    out.append("| " + " | ".join("---" for _ in header) + " |")
    for row in rows[1:]:
        out.append("| " + " | ".join(cell(c) for c in row) + " |")
    return out


def join_lines(lines):
    """Keep list items contiguous while separating prose and code blocks."""
    out = ""
    prev_list = False
    for line in lines:
        is_list = bool(re.match(r"^\s*(?:[-*+]|\d+\.)\s", line))
        if out:
            out += "\n" if (is_list and prev_list) else "\n\n"
        out += line
        prev_list = is_list
    return out


def render_text_item(item, is_title=False):
    paras = item["paras"]
    if not paras:
        return ""

    lines = []

    if is_title:
        for p in paras:
            lines.append("## " + escape_prose(plain_text(p["text"])))
        return join_lines(lines)

    # Short standalone bold/numbered lines mirror subheadings in the slides.
    subheads = (
        2400 <= item["size"] <= 3600
        and len(paras) <= 4
        and all(
            len(plain_text(p["text"])) <= 30
            and not is_code_line(p["text"])
            and (p["bold"] or NUM_PREFIX_RE.match(plain_text(p["text"])))
            and p["bullet"] != "char"
            for p in paras
        )
    )
    if subheads:
        for p in paras:
            lines.append("### " + escape_prose(plain_text(p["text"])))
        return join_lines(lines)

    code_buf = []

    def flush_code():
        if code_buf:
            block = "\n".join(code_buf)
            lines.append(f"```{guess_code_lang(block)}\n{block}\n```")
            code_buf.clear()

    for p in paras:
        raw = plain_text(p["text"])
        lvl = p["level"]
        bullet = p["bullet"]
        numbered = bullet == "num"
        is_bullet = bullet == "char" or lvl > 0
        # Lines that are clearly code (HTML tags, CSS rules, JS) go into fenced blocks.
        if is_code_line(raw) and not (numbered and not HTML_TAG_RE.search(raw)):
            code_buf.append(raw.replace("**", "").replace("__", ""))
            continue
        flush_code()
        txt = escape_prose(p["text"])
        for s in txt.split("\n"):
            s = s.strip()
            if not s:
                continue
            num_prefix = bool(NUM_PREFIX_RE.match(s))
            indent = "  " * lvl
            if numbered and not num_prefix:
                lines.append(f"{indent}1. {s}")
            elif is_bullet and not s.startswith(("- ", "* ", "• ")) and not num_prefix:
                lines.append(f"{indent}- {s}")
            else:
                lines.append(f"{indent}{s}" if lvl else s)
    flush_code()
    return join_lines(lines)


def merge_vertical_text(items):
    """Combine stacked single-character decorative labels (e.g. 结/构/伪/类)."""
    merged = []
    for it in items:
        if (
            it["kind"] == "text"
            and len(it["paras"]) == 1
            and len(plain_text(it["paras"][0]["text"])) in (1, 2)
            and it["paras"][0]["bullet"] is None
            and merged
            and merged[-1]["kind"] == "text"
            and len(merged[-1]["paras"]) == 1
            and abs(merged[-1]["x"] - it["x"]) < 220000
            and 0 <= it["y"] - merged[-1]["y"] < 1500000
            and merged[-1]["paras"][0]["text"].replace("**", "").isalpha() is False
            and len(merged[-1]["paras"][0]["text"].replace("**", "")) <= 2
        ):
            prev = merged[-1]
            prev["paras"][0]["text"] = prev["paras"][0]["text"] + it["paras"][0]["text"]
            prev["size"] = max(prev["size"], it["size"])
            prev["bold"] = prev["bold"] or it["bold"]
        else:
            merged.append(it)
    return merged


def extract_slide(z, slide_path, slide_no, slide_h, out_subdir, slug):
    root = etree.fromstring(z.read(slide_path))
    rmap = get_rels(z, slide_path)

    items = []
    collect_items(root.find("p:cSld/p:spTree", NS), z, rmap, (0, 0, 1, 1), items)
    # Reading order: top-to-bottom, left-to-right within nearby rows.
    items.sort(key=lambda it: (round(it["y"] / 220000), it["x"], it["y"]))
    items = merge_vertical_text(items)

    # Collect recurring branding watermark text while preserving every occurrence.
    branding = []
    for it in items:
        if it["kind"] != "text":
            continue
        keep = []
        for p in it["paras"]:
            if plain_text(p["text"]) in BRANDING:
                branding.append(plain_text(p["text"]))
            else:
                keep.append(p)
        it["paras"] = keep
    items = [it for it in items if it["kind"] != "text" or it["paras"]]

    # Identify the slide's main title: top-band large text, excluding agenda lists.
    title_idx = None
    best = (-1, 10**18)
    for i, it in enumerate(items):
        if it["kind"] != "text" or it["y"] >= slide_h * 0.18 or it["size"] < 2800:
            continue
        if len(it["paras"]) >= 3 and sum(1 for p in it["paras"] if p["bullet"] == "num") >= 3:
            continue  # numbered agenda list, not a heading
        score = it["size"] + (1000 if it["bold"] else 0)
        if score > best[0] or (score == best[0] and it["y"] < best[1]):
            best = (score, it["y"])
            title_idx = i
    if title_idx is None:
        # Cover slides center their large title vertically.
        for i, it in enumerate(items):
            if it["kind"] == "text" and it["size"] >= 4800 and it["size"] > best[0]:
                best = (it["size"], it["y"])
                title_idx = i

    blocks = [f"<!-- PPT 第 {slide_no} 页 -->"]
    img_count = 0
    os.makedirs(out_subdir, exist_ok=True)

    for idx, it in enumerate(items):
        if it["kind"] == "text":
            body = render_text_item(it, is_title=(idx == title_idx))
            if body:
                blocks.append(body)
        elif it["kind"] == "table":
            blocks.append("\n".join(render_table(it["rows"])))
        elif it["kind"] == "image":
            img_count += 1
            src = it["media"]
            ext = posixpath.splitext(src)[1].lower() or ".png"
            filename = f"p{slide_no:02d}_img{img_count}{ext}"
            dest = os.path.join(out_subdir, filename)
            with z.open(src) as fin, open(dest, "wb") as fout:
                shutil.copyfileobj(fin, fout)
            rel_path = f"./images/{slug}/{filename}"
            blocks.append(f"![第 {slide_no} 页配图 {img_count}]({rel_path})")
    if branding:
        blocks.append("*" + " · ".join(escape_prose(b) for b in branding) + "*")
    return "\n\n".join(blocks), img_count


def tags_for(name):
    tags = []
    for key, tag in [
        ("HTML", "HTML"), ("CSS", "CSS"), ("H5", "HTML5"), ("grid", "CSS Grid"),
        ("弹性盒子", "Flexbox"), ("响应式", "响应式"), ("移动端", "移动端"),
        ("动画", "CSS 动画"), ("表单", "表单"), ("盒子模型", "盒子模型"),
        ("浏览器", "浏览器兼容"), ("BFC", "BFC"), ("定位", "CSS 定位"),
    ]:
        if key.lower() in name.lower() and tag not in tags:
            tags.append(tag)
    tags.extend(["学习笔记", "课件"])
    return tags


def main():
    if os.path.isdir(IMG_DIR):
        shutil.rmtree(IMG_DIR)
    os.makedirs(IMG_DIR, exist_ok=True)

    ppt_files = sorted(
        f for f in os.listdir(PPT_DIR) if f.lower().endswith(".pptx") and not f.startswith("~$")
    )
    catalog = []
    for ppt_name in ppt_files:
        base = os.path.splitext(ppt_name)[0]
        slug = SLUGS.get(base, re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-"))
        title = DISPLAY_TITLES.get(base, base)
        ppt_path = os.path.join(PPT_DIR, ppt_name)
        with zipfile.ZipFile(ppt_path) as z:
            slides = get_slide_files(z)
            pres_size = etree.fromstring(z.read("ppt/presentation.xml")).find("p:sldSz", NS)
            slide_h = int(pres_size.get("cy", "6858000")) if pres_size is not None else 6858000
            parts = []
            total_images = 0
            out_subdir = os.path.join(IMG_DIR, slug)
            for no, slide_path in enumerate(slides, 1):
                body, n_img = extract_slide(z, slide_path, no, slide_h, out_subdir, slug)
                parts.append(body)
                total_images += n_img
            tags = tags_for(base)
            excerpt = f"尚硅谷《{title.split(' ', 1)[-1]}》PPT 课件完整 Markdown 版，共 {len(slides)} 页、{total_images} 张配图，按原页面顺序编排。"
            doc = (
                "---\n"
                f"title: {title}\n"
                f"excerpt: {excerpt}\n"
                "author: yizhiyang\n"
                f"date: {DATE}\n"
                "category:\n"
                "  - 前端\n"
                "tag:\n"
                + "".join(f"  - {t}\n" for t in tags)
                + "---\n\n"
                f"# {title}\n\n"
                f"本页按 PPT 原页顺序编排，完整保留课件文字、标题层级、列表、表格与 {total_images} 张配图。\n\n"
                "<!-- more -->\n\n"
                + "\n\n".join(parts)
                + "\n"
            )
            md_path = os.path.join(OUT_DIR, f"{base}.md")
            with open(md_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(doc)
            catalog.append((base, title, len(slides), total_images))
            print(f"{base}.md — {len(slides)} slides, {total_images} images")

    lines = [
        "---",
        "title: HTML + CSS 课件",
        "excerpt: 尚硅谷 HTML / CSS 系列 PPT 课件与课上代码整合版，共 16 份笔记，按原页面顺序保留全部文字、配图与 246 个带来源标注的代码示例。",
        "article: false",
        "feed: false",
        "sitemap: false",
        "---",
        "",
        "# HTML + CSS 课件",
        "",
        "本目录将 `PPT课件` 下的 16 份 PPT 逐页转换为 Markdown，保留原有页面顺序、标题层级、列表与表格；所有配图导出至 `images/`，并在文档中使用相对路径引用；同时将 `2课上代码` 中的课上代码按知识点嵌入对应页面，并标注来源路径。",
        "",
    ]
    total_slides = sum(c[2] for c in catalog)
    total_imgs = sum(c[3] for c in catalog)
    lines.append(f"共 {len(catalog)} 份笔记、{total_slides} 页、{total_imgs} 张配图、246 个课上代码示例。")
    lines.append("")
    lines.append("| 序号 | 课件 | 页数 | 配图 |")
    lines.append("| --- | --- | ---: | ---: |")
    for base, title, n_slides, n_imgs in catalog:
        lines.append(f"| {base[:2]} | [{title}](./{base}.md) | {n_slides} | {n_imgs} |")
    lines.append("")
    with open(os.path.join(OUT_DIR, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print(f"TOTAL: {len(catalog)} docs, {total_slides} slides, {total_imgs} images")

    # Embed the corresponding classroom code examples into each note.
    import importlib.util
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "integrate-code-into-notes.py")
    spec = importlib.util.spec_from_file_location("integrate_code_into_notes", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.integrate_all()


if __name__ == "__main__":
    main()
