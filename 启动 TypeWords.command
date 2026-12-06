#!/bin/zsh
set -eu
cd -- "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! command -v npm >/dev/null; then
  print -u2 '启动需要 Node.js 和 npm。请先从 nodejs.org 安装 Node.js LTS。'
  exit 1
fi
# Isolate the supported Node and pnpm versions from other projects on this Mac.
tools_dir="$PWD/.typewords-tools"
if [[ ! -x "$tools_dir/node_modules/.bin/node" || ! -x "$tools_dir/node_modules/.bin/pnpm" ]]; then
  print '首次启动正在准备 Node.js 24 和 pnpm …'
  npm install --prefix "$tools_dir" --no-audit --no-fund --no-save node@24 pnpm@10
fi
export PATH="$tools_dir/node_modules/.bin:$PATH"
if [[ ! -x node_modules/.bin/nuxt || ! -f .typewords-tools/install-ready || pnpm-lock.yaml -nt .typewords-tools/install-ready ]]; then
  print '正在安装 TypeWords 依赖 …'
  pnpm install --frozen-lockfile
  touch .typewords-tools/install-ready
fi
print 'TypeWords 正在启动。请保留此窗口，按 Ctrl+C 可停止。'
exec pnpm exec nuxt dev --host 127.0.0.1 --port 5567 --open
