#!/usr/bin/env bash
# 把本地知识库的文字层同步到 GitHub。
# 用法：./sync.sh ["可选提交说明"]
# 环境变量：FORCE=1 跳过"批量删除"安全闸
set -euo pipefail
cd "$(dirname "$0")"

git rev-parse --is-inside-work-tree >/dev/null 2>&1 || {
  echo "这里还不是 git 仓库：先 git init 并关联远程。" >&2
  exit 1
}

# ── 安全闸 ─────────────────────────────────────────────
# 一次删掉超过 50 个已跟踪文件，多半不是本意（目录被移走、磁盘没挂上、误删）。
# 宁可这次不推，也不要让远程少掉一半内容。
deleted=$(git ls-files --deleted | wc -l | tr -d ' ')
if [ "$deleted" -gt 50 ] && [ "${FORCE:-0}" != "1" ]; then
  echo "已中止：有 $deleted 个已跟踪文件在本地消失。" >&2
  echo "确认是有意删除后，用 FORCE=1 ./sync.sh 重跑。" >&2
  exit 2
fi

git add -A

if git diff --cached --quiet; then
  echo "没有改动，跳过提交。"
  exit 0
fi

msg="${1:-sync: $(date '+%Y-%m-%d %H:%M')}"
git commit -q -m "$msg"

# ── 推送（网络不稳时重试 3 次，必要时 rebase）──────────
err=$(mktemp)
attempt=1
until git push -q origin HEAD 2>"$err"; do
  if [ "$attempt" -ge 3 ]; then
    echo "推送失败，已重试 3 次：" >&2
    cat "$err" >&2
    rm -f "$err"
    exit 1
  fi
  echo "推送失败，${attempt}/3 次重试……" >&2
  sleep $((attempt * 10))
  git pull --rebase --autostash -q origin main 2>/dev/null || true
  attempt=$((attempt + 1))
done
rm -f "$err"

echo "已同步：$msg"
