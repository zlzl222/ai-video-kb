#!/usr/bin/env bash
# 把本地知识库的文字层同步到 GitHub。
# 用法：./sync.sh ["可选提交说明"]
set -euo pipefail
cd "$(dirname "$0")"

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || {
  echo "这里还不是 git 仓库：先 git init 并关联远程。" >&2
  exit 1
}

git add -A

if git diff --cached --quiet; then
  echo "没有改动，跳过提交。"
  exit 0
fi

msg="${1:-sync: $(date '+%Y-%m-%d %H:%M')}"
git commit -m "$msg"
git push origin HEAD

echo "已同步：$msg"
