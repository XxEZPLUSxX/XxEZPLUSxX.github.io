#!/usr/bin/env python3
"""把当前目录直接部署到 GitHub 仓库（通过 GitHub Contents API），无需安装 git。

用法:
    $env:GITHUB_TOKEN = "ghp_xxx"   # Windows PowerShell
    python deploy.py

也可以运行 python deploy.py 后按提示输入 Token，Token 不会被写入文件。
"""

import base64
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

OWNER = "XxEZPLUSxX"
REPO = "EZPLUS-s-homepage"
BRANCH = "main"
API = "https://api.github.com"
SKIP_DIRS = {".git", "__pycache__", "_site", ".jekyll-cache"}
SKIP_FILES = {".DS_Store", "Thumbs.db"}


def api(method, path, token, payload=None):
    url = API + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "ezplus-blog-deploy")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8")
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            info = json.loads(body)
        except ValueError:
            info = {"message": body}
        return e.code, info


def collect_files(root):
    result = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name in SKIP_FILES:
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            result.append((rel, full))
    return sorted(result)


def upload_file(rel, full, token, message):
    encoded_path = urllib.parse.quote(rel, safe="/")
    path = "/repos/{}/{}/contents/{}".format(OWNER, REPO, encoded_path)
    status, existing = api("GET", path + "?ref=" + BRANCH, token)
    sha = existing.get("sha") if status == 200 else None
    if status not in (200, 404):
        raise RuntimeError("检查 {} 失败: {} {}".format(rel, status, existing.get("message")))

    with open(full, "rb") as f:
        content = base64.b64encode(f.read()).decode("ascii")

    payload = {
        "message": message,
        "content": content,
        "branch": BRANCH,
    }
    if sha:
        payload["sha"] = sha
    status, result = api("PUT", path, token, payload)
    if status not in (200, 201):
        raise RuntimeError("上传 {} 失败: {} {}".format(rel, status, result.get("message")))
    print("  ✓ {}".format(rel))


def setup_pages(token):
    path = "/repos/{}/{}/pages".format(OWNER, REPO)
    status, info = api("GET", path, token)
    if status == 200:
        print("GitHub Pages 已配置：{}".format(info.get("html_url", info.get("url"))))
        return
    payload = {
        "build_type": "jekyll",
        "source": {"branch": BRANCH, "path": "/"},
    }
    status, info = api("POST", path, token, payload)
    if status in (200, 201):
        print("GitHub Pages 已开启：{}".format(info.get("html_url", "")))
    else:
        print("自动开启 Pages 未成功（{}: {}），请在仓库 Settings → Pages 手动选择 branch: {} / root".format(
            status, info.get("message"), BRANCH))


def main():
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("请输入有 repo 权限的 GitHub Personal Access Token（输入内容不会显示）：")
        token = getpass.getpass("Token: ").strip()
    if not token:
        print("未输入 Token，已退出。")
        sys.exit(1)

    root = os.path.dirname(os.path.abspath(__file__))
    files = collect_files(root)
    print("即将上传 {} 个文件到 {}/{} ({} 分支)…".format(len(files), OWNER, REPO, BRANCH))
    for rel, full in files:
        upload_file(rel, full, token, "Update blog: {}".format(rel))
    setup_pages(token)
    print("\n完成！站点地址：https://xxezplusxx.github.io/{}/".format(REPO))
    print("若页面尚未更新，请等待约 1 分钟（首次部署可能需要几分钟）。")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("\n部署失败：{}".format(exc))
        sys.exit(1)
