# Ornamental Turning Book of Knowledge (OTBoK)

The source for [otbok.info](https://otbok.info), a shared body of knowledge about ornamental
turning: rose engines, ornamental turning lathes, cutting frames, chucks, techniques and history.

The site was moved here from pmwiki in December 2026. GitHub Pages builds it with Jekyll every
time a change is pushed to `main`.

## Editing a page

Each page is a Markdown file in `pages/`. For example, `pages/CuttingFrame.md` is the page at
`/CuttingFrame/`. The block at the top of each file (the "front matter") holds the page title and
its address:

```yaml
---
title: "Cutting Frame"
permalink: /CuttingFrame/
pmwiki: Main.CuttingFrame      # its old wiki name, used to redirect old links
last_modified: 2026-03-29
---
```

Below that is ordinary Markdown. Pictures and tables carried over from the wiki are written as
HTML, which Markdown allows; copy an existing one when adding a new picture:

```html
<figure class="frame right" style="width: 300px">
  <a href="../assets/images/wiki/Example.jpg"><img src="../assets/images/wiki/Example.jpg" alt="What it shows"></a>
  <figcaption><strong>Caption</strong></figcaption>
</figure>
```

`right`, `left` or `center` sets where the picture sits. Links between pages are relative, such
as `[Chuck](../Chuck/)`, so they work both on otbok.info and on the GitHub preview address.

To add a page, create `pages/NewName.md` with a `title` and `permalink`, and add it to the A–Z
list in `index.md`.

## Layout

| Path | What it is |
| --- | --- |
| `index.md` | The home page, an A–Z index |
| `pages/` | Every other page |
| `assets/images/wiki/` | Pictures copied from the old wiki |
| `assets/css/site.css` | All styling |
| `assets/fonts/` | Sorts Mill Goudy, the site font (SIL Open Font License) |
| `_layouts/`, `_includes/` | The page frame, header and footer |
| `404.html` | "Not found" page; also redirects old `index.php?n=...` wiki links |
| `tools/` | The scripts used to convert the wiki |
| `source/` | The wiki pages as downloaded, kept for reference |

## Re-running the conversion

Only needed if the old wiki changes before it is switched off. This overwrites `pages/` and
`index.md`, so do it before hand-editing pages.

```sh
sh tools/fetch.sh
python3 -m venv .venv && .venv/bin/pip install beautifulsoup4 markdownify
.venv/bin/python tools/convert.py
```

`source/conversion-report.md` lists what the converter could not handle cleanly.
