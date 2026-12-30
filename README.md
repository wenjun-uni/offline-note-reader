# 最强大脑 · 离线阅读器

![Offline Note Reader](showcase/cover.svg)

[English](README.en.md) · [架构、开发与路线图](DEVELOPMENT.md) · [自动测试](https://github.com/wenjun-uni/offline-note-reader/actions/workflows/checks.yml) · **[在线演示](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/offline-note-reader/)** · [发布版本](https://github.com/wenjun-uni/offline-note-reader/releases)

把一组笔记生成可搜索的静态阅读页。原知识库工作台里的阅读、目录导航和多关键词检索逻辑都保留在本地。四篇演示短文专门为公开版编写。

![Offline Note Reader · 示例画面](showcase/preview.png)

## 打开和检索

下载源码后保留文件夹结构，直接打开 `index.html`。搜索“本周”后按 Enter 跳到首个结果，按 Esc 清空搜索。页面地址中的片段可定位到具体文章。手机上用“目录”展开列表。

## 添加自己的文章

1. 按照 `notes.json` 填写分组、标题、摘要和正文段落。每篇的 `id` 要唯一，以小写 a 开头，后接英文字母、数字、短横线或下划线。
2. 在根目录运行 `python3 build.py`，需要 Python 3.10 或更新版本，无额外依赖。
3. 刷新页面，核对目录、搜索结果和新文章的链接。

构建器会覆盖 `index.html`，将正文转义后嵌入页面。仓库未带私人笔记、历史备份、第三方全文或 Obsidian 私有链接。请在私有副本中使用个人文章，生成的 HTML 同样含有完整正文。

## 相关项目

[Speaking Lab](https://github.com/wenjun-uni/speaking-lab) · [BuildLens New Tab](https://github.com/wenjun-uni/buildlens-new-tab) · [作品目录](https://github.com/wenjun-uni/wenjun-uni)

## 许可范围

本项目的原创代码采用 [MIT 许可](LICENSE)。上游代码、第三方数据、素材和商标分别遵循原有条款。
