---
layout: post
title: "你好，世界：欢迎来到我的博客"
date: 2026-12-30 23:30:00 +0800
tags: [随笔, 建站]
---

欢迎来到 **EZPLUS's Home** 🎉

这是博客的第一篇文章，用来测试排版，也顺便记下以后怎么写文章。

## 如何发布新文章

只需要在仓库的 `_posts/` 目录里新建一个 Markdown 文件，命名格式为：

```text
YYYY-MM-DD-文章英文标题.md
```

例如 `2026-12-31-my-new-post.md`，在文件开头写上：

```yaml
---
layout: post
title: "我的新文章标题"
date: 2026-12-31 20:00:00 +0800
tags: [技术, 笔记]
---
```

保存并推送到 `main` 分支，等一两分钟，GitHub Pages 就会自动重新构建，**首页的文章列表会自动出现这篇新文章**，无需手动维护目录。

## 支持的 Markdown 写法

行内代码 `code`、粗体、斜体、[链接](https://github.com/XxEZPLUSxX)、引用：

> 写作最重要的不是工具，而是开始写下来。

代码块：

```python
def hello(name="EZPLUS"):
    print(f"Hello, {name}!")

hello()
```

列表：

- 第一点
- 第二点
- 第三点

图片也可以直接放相对路径，例如把图片上传到 `assets/images/` 后写 `![说明]({{ '/assets/images/xxx.png' | relative_url }})`。

## 个性化设置

| 想改什么 | 改哪里 |
| --- | --- |
| 站点标题、首页简介、头像、社交链接 | `_config.yml` |
| 「关于我」页面内容 | `about.md` |
| 页面配色和排版 | `assets/style.css` |
| 文章内容 | `_posts/` 里的 Markdown 文件 |

祝写作愉快 ✍️
