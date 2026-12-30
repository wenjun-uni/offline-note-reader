"""Render local, trusted note data to static HTML without remote resources."""
from html import escape
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
notes = json.loads((root / 'notes.json').read_text(encoding='utf-8'))
groups, ids, cards, shortcuts = {}, set(), [], []
for note in notes:
    slug = note['id']
    if not re.fullmatch(r'a[A-Za-z0-9_-]+', slug) or slug in ids:
        raise ValueError(f'Invalid or duplicate ID: {slug}')
    ids.add(slug)
    group, title, summary = (escape(note[key]) for key in ('group', 'title', 'summary'))
    link = f'<a href="#{slug}">{title}</a>'
    groups.setdefault(group, []).append(link)
    shortcuts.append(link)
    body = ''.join(f'<p>{escape(p)}</p>' for p in note['body'])
    cards.append(f'''<article id="{slug}" aria-labelledby="title-{slug}">
    <div class="by"><b>{group}</b><span>本地文库</span></div>
    <h1 id="title-{slug}">{title}</h1><p class="summary">{summary}</p>
    <div class="prose">{body}</div></article>''')
if not cards:
    raise ValueError('At least one note is required')
toc = ''.join(f'<section class="group"><h2><span>{i:02d}</span>{g}</h2>{"".join(links)}</section>'
              for i, (g, links) in enumerate(groups.items(), 1))
page = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>最强大脑 · 本地阅读器</title><link rel="stylesheet" href="reader.css"></head>
<body><header><div class="top"><div class="brand"><span class="logo" aria-hidden="true"><i></i><i></i><i></i></span>
<strong>最强大脑</strong><span class="sub">离线阅读器</span></div></div></header>
<div class="shell"><aside id="side"><div id="filter"><button id="menu" aria-controls="toc" aria-expanded="false">目录</button>
<input type="search" id="q" placeholder="搜索全文" aria-label="搜索文章标题和全文" autocomplete="off">
<div id="count" aria-live="polite">{len(notes)} 篇</div></div>
<nav id="toc" aria-label="阅读目录">{toc}<p id="empty" hidden>没有匹配文章。请换个关键词。</p></nav></aside>
<main><div class="fast">{''.join(shortcuts[:4])}</div>{''.join(cards)}</main></div>
<script src="reader.js"></script></body></html>'''
(root / 'index.html').write_text(page, encoding='utf-8')
