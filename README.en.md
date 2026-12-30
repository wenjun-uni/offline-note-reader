# Offline note reader

![Offline Note Reader](showcase/cover.svg)

[简体中文](README.md) · [Architecture & roadmap · 中文](DEVELOPMENT.md) · [Checks](https://github.com/wenjun-uni/offline-note-reader/actions/workflows/checks.yml) · **[Try it online](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/offline-note-reader/)** · [Releases](https://github.com/wenjun-uni/offline-note-reader/releases)

Generate a searchable static notebook from grouped JSON articles. Four original sample notes make it possible to try the reader immediately.

![Offline Note Reader · Sample session](showcase/preview.png)

## Read and search

Open `index.html` in a browser with the downloaded folder intact. Search for **本周** and press Enter to open the first result. Esc clears the search. The URL fragment links to an article. On a phone, use **目录** to open the contents.

## Add an article

Use Python 3.10 or later. No extra dependencies are required.

1. In a private copy, add an entry to `notes.json` with an ID, group, title, summary and body paragraphs.
2. Start each unique ID with lowercase `a` followed by one or more ASCII letters, digits, hyphens or underscores.
3. Run `python3 build.py` and refresh the page. Check the new group, search results and direct article link.

The builder replaces `index.html` and embeds all article text as escaped HTML. Protect the generated page just as carefully as the source notes. Keep private writing out of public repositories.

## Related projects

[Speaking Lab](https://github.com/wenjun-uni/speaking-lab) · [BuildLens New Tab](https://github.com/wenjun-uni/buildlens-new-tab) · [All projects](https://github.com/wenjun-uni/wenjun-uni)

## License

[MIT](LICENSE) applies to the original code contributed here. Upstream code, third-party data, assets and trademarks retain their own terms.
