# EZPLUS's Home

个人博客，基于 **GitHub Pages + Jekyll**，无需安装任何依赖，也不需要手动维护文章列表：只要往 `_posts/` 里放 Markdown 文件，首页就会自动显示。

- 线上地址：https://xxezplusxx.github.io/EZPLUS-s-homepage/
- 仓库地址：https://github.com/XxEZPLUSxX/EZPLUS-s-homepage

## 目录结构

```text
├── _config.yml          # 站点标题、首页简介、头像、社交链接
├── _layouts/            # 页面模板（一般不用改）
├── _posts/              # 文章都放这里
├── about.md             # 「关于我」页面
├── index.html           # 首页（自动列出所有文章）
├── assets/
│   ├── style.css        # 配色与排版
│   └── main.js          # 主题切换、标签筛选、文章目录
├── deploy.py            # 一键部署脚本（可选，无需安装 git）
└── 404.html             # 404 页面
```

## 写新文章

在 `_posts/` 下新建文件，文件名格式 `YYYY-MM-DD-英文标题.md`，例如 `2026-12-31-my-post.md`：

```markdown
---
layout: post
title: "文章标题"
date: 2026-12-31 20:00:00 +0800
tags: [技术, 笔记]
---

正文从这里开始，支持标准 Markdown 和代码块。
```

推送到 `main` 分支后，等待约 1 分钟，首页就会自动出现这篇文章。

## 修改个人介绍

- 首页简介 / 站点名 / 头像 / GitHub 链接：编辑 `_config.yml` 中的 `title` 和 `author` 部分
- 「关于我」页面：编辑 `about.md`

## 部署上线

### 方式 A：用 deploy.py（这台电脑没装 git，推荐）

1. 按下面「如何获取 GitHub Token」生成 Token（勾选 `repo` 权限，或 Fine-grained token 给本仓库 `Contents: Read and write`、`Administration: Read and write`）。
2. 在本目录打开 PowerShell，运行：

```powershell
$env:GITHUB_TOKEN = "粘贴你的Token"
python deploy.py
```

脚本会把本目录文件上传到仓库的 `main` 分支，并自动开启 GitHub Pages。Token 只存在当前终端会话里，不会写入任何文件。

### 方式 B：用 git / GitHub Desktop

把本目录的文件复制到仓库克隆目录，提交并推送到 `main`；然后在 GitHub 仓库 **Settings → Pages → Build and deployment** 中选择 Source: `Deploy from a branch`，Branch: `main`，文件夹 `/ (root)`，保存。

### 如何获取 GitHub Token

1. 打开 https://github.com/settings/tokens
2. 点击 **Generate new token → Generate new token (classic)**
3. Note 填 `blog-deploy`，Expiration 选一个合适的期限（如 90 days 或 No expiration）
4. 勾选 **`repo`**（完整控制私有/公开仓库）；如果还需要脚本自动开启 Pages，再勾选 **`admin:repo_hook`** 与 **`workflow`**（或直接在 Fine-grained token 中给本仓库 `Contents` 和 `Administration` 的读写权限）
5. 点击 **Generate token**，**立刻复制**那串以 `ghp_` 开头的字符（离开页面后就看不到了）
6. 粘贴给我，或自己填进 `$env:GITHUB_TOKEN` 运行 `deploy.py`

> 注意：Token 等同于密码，不要发给别人或提交到仓库里。用完后可以在同一页面 Revoke。

## 自定义域名（可选）

如果需要自己的域名，在仓库根目录新建 `CNAME` 文件写入域名，并在域名服务商添加指向 `xxezplusxx.github.io` 的 CNAME 记录，然后在 Settings → Pages 填入域名并勾选 Enforce HTTPS。
