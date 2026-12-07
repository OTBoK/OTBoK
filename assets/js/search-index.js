---
layout: null
---
{%- comment -%}
  The search index, made by Jekyll each time the site is built, so it always matches
  the pages. For every page: u = address, t = title, h = [id, heading] for each section
  heading, x = the page's text. Read by assets/js/site.js.
{%- endcomment -%}
window.OTBOK_SEARCH = [
{%- assign first = true -%}
{%- for p in site.pages -%}
{%- if p.pmwiki and p.title and p.layout != 'home' -%}
{%- assign html = p.content | markdownify -%}
{%- assign marked = html | replace: '<h3 id="', '<h2 id="' | replace: '<h4 id="', '<h2 id="' -%}
{%- assign chunks = marked | split: '<h2 id="' -%}
{%- unless first %},{% endunless -%}
{%- assign first = false %}
{"u":{{ p.url | relative_url | jsonify }},"t":{{ p.title | jsonify }},"h":[
{%- for chunk in chunks offset: 1 -%}
{%- assign hid = chunk | split: '"' | first -%}
{%- assign rest = chunk | remove_first: hid | remove_first: '">' -%}
{%- assign htext = rest | split: '</h' | first | strip_html | strip -%}
{%- unless forloop.first %},{% endunless -%}
[{{ hid | jsonify }},{{ htext | jsonify }}]
{%- endfor -%}
],"x":{{ html | replace: '<', ' <' | strip_html | normalize_whitespace | jsonify }}}
{%- endif -%}
{%- endfor %}
];
