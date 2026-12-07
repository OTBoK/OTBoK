#!/usr/bin/env python3
"""Convert the OTBoK pmwiki pages into Markdown pages for Jekyll.

Inputs (made by tools/fetch.sh):
  source/pmwiki/<Group>.<Name>.pmwiki  wiki source, used for titles and the home page
  source/html/<Group>.<Name>.html      the page as pmwiki displayed it, used for the body

Outputs:
  index.md                             the home page (A-Z index)
  pages/<Name>.md                      pages from the Main group  -> /<Name>/
  pages/<Group>/<Name>.md              pages from other groups    -> /<Group>/<Name>/
  assets/images/wiki/*                 copies of every image the pages show
  source/conversion-report.md          things that need a person to look at

Run from the repo root:  .venv/bin/python tools/convert.py [--no-images]
"""

import html
import json
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag
from markdownify import MarkdownConverter

ROOT = Path(__file__).resolve().parent.parent
SRC_WIKI = ROOT / "source" / "pmwiki"
SRC_HTML = ROOT / "source" / "html"
OUT_PAGES = ROOT / "pages"
IMG_URL = "assets/images/wiki"          # relative to the site root
IMG_MAP_FILE = ROOT / "source" / "image-map.json"
REPORT = ROOT / "source" / "conversion-report.md"

SKIP_PAGES = {"Main.HomePage"}           # converted separately from its source

# Wiki leftovers deleted from the site in December 2026; never converted, and links
# to them become plain text. The OTIBoK group was an older draft of some Main pages.
LEFTOVER_PAGES = {"Main.Template", "Main.WikiSandbox", "Category.Category", "Category.GroupFooter"}
LEFTOVER_GROUPS = {"OTIBoK"}

# Pages edited by hand after the conversion. A re-run leaves their files alone;
# add a page here whenever you edit it, if you ever need to re-run this script.
HAND_EDITED = {
    "Main.AboutThisSite",
    # John Edwards links moved to the SOT and archived copies (December 2026)
    "Main.BrocadeMachine", "Main.EllipseChuck", "Main.EllipticalCuttingFrame",
    "Main.EpicycloidalCuttingFrame", "Main.EccentricCuttingFrame", "Main.ObliqueChuck",
    "Main.Reciprocrator", "Main.Undulator",
}
OLD_HOSTS = {"otbok.info", "www.otbok.info"}
IMAGE_EXT = re.compile(r"\.(jpe?g|png|gif|svg|webp)$", re.I)

report = {}                               # page -> list of notes


def note(page, msg):
    report.setdefault(page, [])
    if msg not in report[page]:
        report[page].append(msg)


# --------------------------------------------------------------------------
# Page names and URLs
# --------------------------------------------------------------------------

def all_pages():
    names = [l.strip() for l in (SRC_WIKI / "pages.txt").read_text().splitlines() if l.strip()]
    return [n for n in names
            if (SRC_HTML / f"{n}.html").exists()
            and n not in LEFTOVER_PAGES and n.split(".", 1)[0] not in LEFTOVER_GROUPS]


PAGES = []                                # filled in main()
PAGE_LOOKUP = {}                          # lower-case "group.name" -> "Group.Name"


def ascii_name(name):
    """Web addresses use plain letters: 'Guilloché' -> 'Guilloche'."""
    return unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()


def site_path(full):
    """'Main.CuttingFrame' -> 'CuttingFrame/', 'OTIBoK.Guilloché' -> 'OTIBoK/Guilloche/'."""
    group, name = full.split(".", 1)
    if full == "Main.HomePage":
        return ""
    name = ascii_name(name)
    return f"{name}/" if group == "Main" else f"{group}/{name}/"


def rel_prefix(full):
    """Path from a page back to the site root, e.g. '../' or '../../'."""
    depth = site_path(full).count("/")
    return "../" * depth


def wiki_target(href):
    """Return ('Group.Name', '#anchor') for a link into the old wiki, else None."""
    u = urllib.parse.urlparse(href)
    if u.netloc.lower() not in OLD_HOSTS:
        return None
    # Anything other than the wiki script is a file the old site serves (pictures, PDFs).
    if u.path not in ("", "/", "/index.php", "/pmwiki.php") and \
            not re.match(r"^/(index|pmwiki)\.php/", u.path):
        return None
    q = urllib.parse.parse_qs(u.query)
    n = (q.get("n") or [""])[0]
    if not n:
        if u.path in ("", "/", "/index.php", "/pmwiki.php"):
            n = "Main.HomePage"
        else:
            n = u.path.strip("/").replace("index.php/", "").replace("/", ".")
    n = n.replace("/", ".")
    if "." not in n:
        n = "Main." + n
    if "action" in q and q["action"] != ["browse"]:
        return ("__action__", "")
    return (n, ("#" + u.fragment) if u.fragment else "")


# --------------------------------------------------------------------------
# Images and other files copied into the repo
# --------------------------------------------------------------------------

# URL -> path under the site root, e.g. "assets/images/wiki/UCF.png" or "assets/files/Book.pdf"
image_map = json.loads(IMG_MAP_FILE.read_text()) if IMG_MAP_FILE.exists() else {}


def local_asset(url, page=None):
    """Map a picture or file URL to a local path, remembering it for download."""
    key = url.strip()
    if key in image_map:
        return image_map[key]
    base = urllib.parse.unquote(urllib.parse.urlparse(key).path.rsplit("/", 1)[-1])
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", base).strip("-") or "file"
    folder = IMG_URL if IMAGE_EXT.search(base) else "assets/files"
    taken = {v.lower() for v in image_map.values()}
    name, i = base, 2
    stem, dot, ext = base.rpartition(".")
    while f"{folder}/{name}".lower() in taken:
        name = f"{stem}-{i}.{ext}" if dot else f"{base}-{i}"
        i += 1
    image_map[key] = f"{folder}/{name}"
    return image_map[key]


def is_old_site_file(href):
    u = urllib.parse.urlparse(href)
    return u.netloc.lower() in OLD_HOSTS and wiki_target(href) is None and u.path not in ("", "/")


def download_images(only_missing=True):
    failed = []
    for url, path in sorted(image_map.items(), key=lambda kv: kv[1]):
        dest = ROOT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        if only_missing and dest.exists() and dest.stat().st_size > 0:
            continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "OTBoK-migration/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                dest.write_bytes(r.read())
        except Exception as e:  # noqa: BLE001 - report every failure, keep going
            failed.append((url, str(e)))
    return failed


# --------------------------------------------------------------------------
# HTML clean-up
# --------------------------------------------------------------------------

COLOR_RE = re.compile(r"color:\s*([a-z#0-9]+)", re.I)


def style_of(tag):
    return (tag.get("style") or "").lower()


def is_hidden(tag):
    return "display: none" in style_of(tag) or "display:none" in style_of(tag)


def text_of(tag):
    return re.sub(r"\s+", " ", tag.get_text(" ")).strip()


def convert_indented_lines(soup, root):
    """pmwiki's double indent (-->) renders as <dl><dd> holding one <div class=indent> per
    line. Make it a single indented block, one line per line, keeping blank lines between
    groups (pmwiki's vspace) - e.g. the worked formulas on Rosette Phaser Multiplier."""
    for dl in reversed(root.find_all("dl")):
        if dl.find("dt"):
            continue                       # a real definition list
        box = soup.new_tag("div")
        box["class"] = ["indent"]
        lines = []
        for dd in dl.find_all("dd", recursive=False):
            inner = dd.find_all("div", class_="indent", recursive=False)
            lines += inner if inner else [dd]
        first = True
        for line in lines:
            gap = line.find("div", class_="vspace") is not None
            for v in line.find_all("div", class_="vspace"):
                v.decompose()
            if not first:
                box.append(soup.new_tag("br"))
            first = False
            for child in list(line.contents):
                box.append(child.extract())
            if gap:
                box.append(soup.new_tag("br"))
        dl.replace_with(box)


def clean_tree(root, page):
    # 1. Hidden editor notes.
    for t in root.find_all(is_hidden):
        t.decompose()

    # 2. The standard footer table that every page repeats.
    for t in root.find_all("table"):
        if "Disclaimer" in t.get_text() and t.find("a", href=re.compile("AboutThisSite")):
            t.decompose()

    # 3. pmwiki spacer divs and classes.
    for t in root.find_all("div", class_="vspace"):
        t.decompose()
    for t in root.find_all(["p", "div"], class_="vspace"):
        t["class"] = [c for c in t["class"] if c != "vspace"] or None
        if t["class"] is None:
            del t["class"]

    # 4. Empty layout tables.
    for t in root.find_all("table"):
        if not text_of(t) and not t.find("img"):
            t.decompose()


def rewrite_links(root, page):
    prefix = rel_prefix(page)
    for a in root.find_all("a"):
        href = a.get("href")
        if not href:
            if a.get("id") or a.get("name"):
                continue                   # an anchor target, keep
            a.unwrap()
            continue
        classes = a.get("class") or []
        if "createlink" in classes:        # link to a page that never existed
            note(page, f"Link to missing wiki page removed: \"{text_of(a)}\"")
            a.unwrap()
            continue
        target = wiki_target(href)
        if target:
            name, anchor = target
            if name == "__action__":
                a.unwrap()
                continue
            real = PAGE_LOOKUP.get(name.lower())
            if not real:
                note(page, f"Link to \"{name}\" (not converted) left as plain text: \"{text_of(a)}\"")
                a.unwrap()
                continue
            new = prefix + site_path(real) + anchor
            if new == "":
                new = "./"
            a["href"] = new
        elif is_old_site_file(href):
            # Pictures and PDFs kept on otbok.info itself would vanish with the old site.
            a["href"] = prefix + local_asset(href, page)
        elif IMAGE_EXT.search(urllib.parse.urlparse(href).path) and a.find("img"):
            a["href"] = prefix + local_asset(href, page)
        for attr in ("class", "rel", "target"):
            if attr in a.attrs:
                del a[attr]
    for img in root.find_all("img"):
        src = img.get("src", "")
        if src:
            img["src"] = prefix + local_asset(src, page)


def fix_inline_styles(root, page):
    for span in root.find_all("span"):
        st = style_of(span)
        if not st:
            if not span.get("class"):
                span.unwrap()
            continue
        m = COLOR_RE.search(st)
        if "font-size: 83%" in st or "font-size:83%" in st:
            span.name = "small"
            del span["style"]
        elif m and m.group(1) in ("navy", "black"):
            span.unwrap()                  # headings were navy everywhere; CSS does that now
        elif m:
            span["class"] = [f"c-{m.group(1).lstrip('#')}"]
            del span["style"]
        elif re.fullmatch(r"\s*font-size:\s*\d+%;?\s*", st):
            span["style"] = st.strip().rstrip(";")   # larger text used for emphasis; keep it
            span["class"] = ["c-size"]
        else:
            note(page, f"Dropped inline style \"{st}\"")
            span.unwrap()
    # <ins> was pmwiki's underline. In bold it marks a label ("Note:", "The legal stuff:"),
    # which stays underlined; elsewhere it is mostly a book title, shown in italics.
    for ins in root.find_all("ins"):
        if ins.find_parent(re.compile("^h[1-6]$")):
            ins.unwrap()
        elif ins.find_parent(["strong", "b"]) or ins.find(["strong", "b"]):
            ins.name = "u"
        else:
            ins.name = "cite"


def shift_headings(root):
    """The page title becomes <h1>, so every wiki heading moves down a level."""
    for level in range(5, 0, -1):
        for h in root.find_all(f"h{level}"):
            h.name = f"h{level + 1}"


def drop_rules_before_headings(root):
    for hr in root.find_all("hr"):
        nxt = hr.find_next_sibling()
        if nxt is None or re.match(r"^h[1-6]$", nxt.name or ""):
            hr.decompose()


# --------------------------------------------------------------------------
# Figures and tables become raw HTML blocks inside the Markdown
# --------------------------------------------------------------------------

def frame_width(frame):
    img = frame.find("img")
    for source in (img.get("width") if img else None, frame.get("style", "")):
        if source:
            m = re.search(r"(\d+)\s*px", str(source)) or re.match(r"^(\d+)$", str(source))
            if m:
                return int(m.group(1))
    return None


def build_figure(soup, frame, page):
    classes = frame.get("class") or []
    st = style_of(frame)
    if "rfloat" in classes:
        pos = "right"
    elif "lfloat" in classes:
        pos = "left"
    elif "margin-left: auto" in st or "text-align: center" in st or "center" in classes:
        pos = "center"
    else:
        pos = "right" if frame.find_parent("table", attrs={"align": "right"}) else "center"
    width = frame_width(frame)
    fig = soup.new_tag("figure")
    fig["class"] = ["frame", pos]
    if width:
        fig["style"] = f"width: {width}px"
    img = frame.find("img")
    link = img.find_parent("a") if img else None
    caption = frame.find(class_="caption")
    if img is None:
        note(page, "Frame without an image kept as text")
        return None
    new_img = soup.new_tag("img", src=img["src"], loading="lazy")
    new_img["alt"] = text_of(caption) if caption else ""
    if link is not None and link.get("href"):
        a = soup.new_tag("a", href=link["href"])
        a.append(new_img)
        fig.append(a)
    else:
        fig.append(new_img)
    if caption is not None:
        cap = soup.new_tag("figcaption")
        for child in list(caption.contents):
            cap.append(child.extract())
        fig.append(cap)
    return fig


def convert_figures(soup, root, page):
    # pmwiki's %cframe% writes <div class='frame' style=... class='img imgcaption'>; the
    # parser keeps only the last class, so a sized imgcaption div with no inner frame is a frame.
    for div in root.find_all("div", class_="imgcaption"):
        if not div.find(class_="frame") and "width" in style_of(div):
            div["class"] = ["frame"]
    for frame in root.find_all(class_="frame"):
        if frame.find_parent("figure"):
            continue
        fig = build_figure(soup, frame, page)
        if fig is None:
            continue
        holder = frame.parent if (frame.parent and "imgcaption" in (frame.parent.get("class") or [])) else frame
        holder.replace_with(fig)
    for div in root.find_all("div", class_="imgcaption"):
        div.unwrap()
    # A plain <img> with no frame: give it a figure too, so it is sized sensibly.
    for img in root.find_all("img"):
        if img.find_parent("figure") or img.find_parent("table"):
            continue
        holder = img.find_parent("a") or img
        fig = soup.new_tag("figure")
        fig["class"] = ["frame", "center", "plain"]
        w = img.get("width")
        if w and re.match(r"^\d+(px)?$", w):
            fig["style"] = f"width: {int(re.sub('px', '', w))}px"
        holder.replace_with(fig)
        fig.append(holder)
        for attr in ("width", "height", "border"):
            if attr in img.attrs:
                del img[attr]
        img["loading"] = "lazy"


def only_figures(cell):
    clone = BeautifulSoup(str(cell), "html.parser")
    for f in clone.find_all("figure"):
        f.decompose()
    return not text_of(clone)


def convert_tables(soup, root, page):
    # Innermost tables first.
    for table in reversed(root.find_all("table")):
        if table.find_parent("table") and table.find_parent("table") is not table:
            pass
        rows = table.find_all("tr", recursive=False) or table.select(":scope > tbody > tr")
        cells = [c for r in rows for c in r.find_all(["td", "th"], recursive=False)]
        align = (table.get("align") or "").lower()

        # A table used only to stack pictures down one side -> a floated column.
        if cells and all(only_figures(c) for c in cells) and table.find("figure"):
            side = align if align in ("left", "right") else "center"
            stack = soup.new_tag("div")
            stack["class"] = ["figure-stack", side]
            w = re.search(r"(\d+)px", table.get("width", "") or "")
            if w:
                stack["style"] = f"width: {w.group(1)}px"
            for f in table.find_all("figure"):
                f["class"] = ["frame", "stacked"]
                if "style" in f.attrs:
                    del f["style"]
                stack.append(f.extract())
            table.replace_with(stack)
            continue

        # A one-cell table with a border is a framed box beside the text (e.g. a quotation).
        if len(cells) == 1 and (table.get("border") or "0") not in ("0", ""):
            box = soup.new_tag("aside")
            box["class"] = ["boxed", align if align in ("left", "right") else "center"]
            w = re.search(r"(\d+)px", table.get("width", "") or "")
            if w:
                box["style"] = f"width: {w.group(1)}px"
            for child in list(cells[0].contents):
                box.append(child.extract())
            table.replace_with(box)
            continue

        # A one-cell layout table -> just its contents.
        if len(cells) == 1:
            frag = cells[0]
            table.replace_with(*list(frag.contents))
            continue

        # Anything else stays a real table.
        bordered = (table.get("border") or "0") not in ("0", "")
        for t in [table] + table.find_all(["tr", "td", "th"]):
            keep = {k: v for k, v in t.attrs.items() if k in ("colspan", "rowspan")}
            if keep.get("colspan") == "999":
                keep["colspan"] = str(max(len(r.find_all(["td", "th"], recursive=False)) for r in rows) or 1)
            t.attrs = keep
        table["class"] = ["grid" if bordered else "layout"]
        note(page, f"Kept a {'bordered' if bordered else 'layout'} table ({len(rows)} rows) — check it reads well")


# --------------------------------------------------------------------------
# HTML -> Markdown
# --------------------------------------------------------------------------

class Converter(MarkdownConverter):
    pass


def to_markdown(html_text):
    return Converter(
        heading_style="ATX",
        bullets="*",
        strong_em_symbol="*",
        escape_underscores=True,
        escape_asterisks=True,
    ).convert(html_text)


RAW = "RAWHTMLBLOCK{:04d}"


def render_body(soup, root, page):
    """Turn the cleaned tree into Markdown, keeping figures, tables and some divs as HTML."""
    raw = []

    def stash(html_str):
        raw.append(html_str)
        return RAW.format(len(raw) - 1)

    # Coloured text and citations are inline HTML that Markdown has no syntax for.
    for el in root.find_all(["cite", "small", "big", "sup", "sub", "u"]):
        if el.find_parent(["figure", "table", "aside"]):
            continue
        el.replace_with(NavigableString(stash(str(el))))
    for el in root.find_all("span", class_=re.compile("^c-")):
        if el.find_parent(["figure", "table", "aside"]):
            continue
        el.replace_with(NavigableString(stash(str(el))))

    for el in root.find_all(["figure", "table", "aside"]):
        if el.find_parent(["figure", "table", "aside"]) or el.find_parent(class_="figure-stack"):
            continue
        token = stash(str(el))
        el.replace_with(BeautifulSoup(f"<p>{token}</p>", "html.parser"))
    for el in root.find_all("div", class_="figure-stack"):
        token = stash(str(el))
        el.replace_with(BeautifulSoup(f"<p>{token}</p>", "html.parser"))

    # Centred paragraphs and anchor targets stay as HTML.
    for p in root.find_all("p", style=re.compile("text-align: *center")):
        p.attrs = {"class": "center"}
        token = stash(str(p))
        p.replace_with(BeautifulSoup(f"<p>{token}</p>", "html.parser"))
    for a in root.find_all("a", id=True):
        if not a.get("href"):
            a.replace_with(NavigableString(stash(f'<a id="{html.escape(a["id"])}"></a>')))

    # Inside a bullet point the list already indents, and Markdown can't hold an HTML block
    # there, so an indented line becomes a plain paragraph within the bullet.
    for div in root.find_all("div", class_="indent"):
        if div.find_parent("li"):
            div.name = "p"
            del div["class"]

    # Indented blocks: inner Markdown inside an HTML div (kramdown markdown="1").
    for div in reversed(root.find_all("div", class_="indent")):
        inner = to_markdown(div.decode_contents()).strip()
        token = stash(f'<div class="indent" markdown="1">\n\n{inner}\n\n</div>')
        div.replace_with(BeautifulSoup(f"<p>{token}</p>", "html.parser"))

    md = to_markdown(root.decode_contents())
    # Blocks can contain other blocks' tokens, so repeat until none are left.
    token_re = re.compile(r"RAWHTMLBLOCK(\d{4})")
    for _ in range(10):
        md, n = token_re.subn(lambda m: raw[int(m.group(1))], md)
        if not n:
            break
    # A bold marker (''') the wiki author never closed shows up as literal quotes.
    if "'''" in md:
        note(page, "Removed a stray ''' (an unclosed bold marker in the wiki source)")
        md = md.replace("'''", "")
    # Tidy blank lines.
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    return md


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------

def split_camel(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name).replace("_", " ")


def wiki_title(full):
    src = SRC_WIKI / f"{full}.pmwiki"
    if src.exists():
        m = re.search(r"\(:title\s+(.+?)\s*:\)", src.read_text(errors="replace"))
        if m:
            return m.group(1).strip()
    return split_camel(full.split(".", 1)[1])


MONTHS = {m: i for i, m in enumerate(
    "January February March April May June July August September October November December".split(), 1)}


def last_modified(doc):
    foot = doc.find(id="wikifoot-lastmod")
    if not foot:
        return None
    m = re.search(r"on (\w+) (\d+), (\d{4})", foot.get_text())
    if not m or m.group(1) not in MONTHS:
        return None
    return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def front_matter(full, title, modified):
    lines = ["---", f"title: {yaml_str(title)}", f"permalink: /{site_path(full)}",
             f"pmwiki: {full}"]
    if modified:
        lines.append(f"last_modified: {modified}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def protect_liquid(md):
    if "{{" in md or "{%" in md:
        return "{% raw %}\n" + md + "{% endraw %}\n"
    return md


def page_file(full):
    """'Main.CuttingFrame' -> pages/CuttingFrame.md, 'Group.Name' -> pages/Group/Name.md."""
    group, name = full.split(".", 1)
    name = ascii_name(name)
    return OUT_PAGES / (f"{name}.md" if group == "Main" else f"{group}/{name}.md")


def convert_page(full):
    doc = BeautifulSoup((SRC_HTML / f"{full}.html").read_text(errors="replace"), "html.parser")
    root = doc.find(id="wikitext")
    if root is None:
        note(full, "No page text found — not converted")
        return None
    convert_indented_lines(doc, root)
    clean_tree(root, full)
    rewrite_links(root, full)
    fix_inline_styles(root, full)
    shift_headings(root)
    drop_rules_before_headings(root)
    convert_figures(doc, root, full)
    convert_tables(doc, root, full)
    body = render_body(doc, root, full)
    title = wiki_title(full)
    out = page_file(full)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(front_matter(full, title, last_modified(doc)) + protect_liquid(body))
    return out


# --------------------------------------------------------------------------
# Home page: an A-Z index, rebuilt from its wiki source
# --------------------------------------------------------------------------

LINK_RE = re.compile(r"\[\[([^\]]+?)\]\]")


def wiki_link_md(inner, page="Main.HomePage"):
    if "|" in inner:
        target, text = [s.strip() for s in inner.split("|", 1)]
    else:
        target = text = inner.strip()
    if target.startswith(("http://", "https://", "mailto:")):
        return f"[{text}]({target})"
    target, _, anchor = target.partition("#")
    # pmwiki page names: words joined, first letters capitalised, punctuation dropped.
    words = re.split(r"[\s_]+", target)
    pname = "".join(w[:1].upper() + w[1:] for w in words if w)
    pname = re.sub(r"[^\w.\-]", "", pname)   # pmwiki keeps letters (accents too), digits, hyphens
    full = pname if "." in pname else "Main." + pname
    real = PAGE_LOOKUP.get(full.lower())
    if not real:
        note(page, f"Index entry \"{text}\" points to missing page \"{full}\" — left as text")
        return text
    return f"[{text}]({site_path(real)}{'#' + anchor if anchor else ''})"


def inline_wiki(text, page="Main.HomePage"):
    text = LINK_RE.sub(lambda m: wiki_link_md(m.group(1), page), text)
    text = re.sub(r"'''(.+?)'''", r"**\1**", text)
    text = re.sub(r"''(.+?)''", r"*\1*", text)
    return text.strip()


def convert_home():
    src = (SRC_WIKI / "Main.HomePage.pmwiki").read_text(errors="replace")
    intro = []
    out = []
    seen_letter = False
    for line in src.splitlines():
        m = re.match(r"^\|\|\s*'''\[\++(\w)\++\]'''\s*\|\|", line)
        if m:
            if seen_letter:
                out.append("")
            out.append(f"## {m.group(1)}")
            out.append("")
            seen_letter = True
            continue
        m = re.match(r"^(\*+)\s*(.*)$", line)
        if m and seen_letter:
            depth = len(m.group(1)) - 1
            out.append("  " * depth + "* " + inline_wiki(m.group(2)))
            continue
        if not seen_letter and line.strip() and not line.startswith(("(:", "%", "----", "||")):
            intro.append(inline_wiki(line))
    body = "\n\n".join(intro) + "\n\n" + '<div class="az-index" markdown="1">\n\n' + "\n".join(out).strip() + "\n\n</div>\n"
    fm = "---\ntitle: \"Ornamental Turning Book of Knowledge\"\nlayout: home\npermalink: /\npmwiki: Main.HomePage\n---\n\n"
    (ROOT / "index.md").write_text(fm + body)


# --------------------------------------------------------------------------

def write_report():
    lines = ["# Conversion report", "",
             "Pages below have something a person should look at after the automatic conversion.", ""]
    for page in sorted(report):
        lines.append(f"## {page}")
        lines.append("")
        lines += [f"- {n}" for n in report[page]]
        lines.append("")
    REPORT.write_text("\n".join(lines))


def restore_original_links(urls):
    """Point pages back at the original address of any file that could not be copied."""
    if not urls:
        return
    swaps = {image_map[u]: html.escape(u, quote=True) for u in urls}
    for md_file in [ROOT / "index.md", *OUT_PAGES.rglob("*.md")]:
        text = md_file.read_text()
        new = re.sub(r'(?:\.\./)*(' + "|".join(re.escape(p) for p in swaps) + r')(?=["\)\s])',
                     lambda m: swaps[m.group(1)], text)
        if new != text:
            md_file.write_text(new)


def main():
    global PAGES, PAGE_LOOKUP
    PAGES = all_pages()
    PAGE_LOOKUP = {p.lower(): p for p in PAGES}
    converted = 0
    for full in PAGES:
        if full in SKIP_PAGES:
            continue
        if full in HAND_EDITED and page_file(full).exists():
            note(full, "Edited by hand since the conversion — left as it is")
            continue
        if convert_page(full):
            converted += 1
    convert_home()
    IMG_MAP_FILE.write_text(json.dumps(image_map, indent=1, sort_keys=True))
    failed = [] if "--no-images" in sys.argv else download_images()
    for url, err in failed:
        note("(images)", f"Could not download {url}: {err} — the page links to the original address instead")
    restore_original_links([url for url, _ in failed])
    write_report()
    print(f"pages: {converted + 1}, images referenced: {len(image_map)}, image failures: {len(failed)}")


if __name__ == "__main__":
    main()
