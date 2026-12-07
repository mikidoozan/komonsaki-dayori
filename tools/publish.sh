#!/bin/bash
# 使い方: tools/publish.sh create   → 非公開リポジトリ mikidoozan/komonsaki-dayori を作成して push
#         tools/publish.sh pages    → リポジトリを公開し GitHub Pages(main:/docs)を有効化 ※公開の承認後に実行
set -euo pipefail
cd "$(dirname "$0")/.."
OWNER=mikidoozan; REPO=komonsaki-dayori
case "${1:-}" in
  create)
    gh repo create "$OWNER/$REPO" --private --description "顧問先だより: 社労士向け 出典つき月次ニュースレター下書きサービス" --source . --remote origin --push ;;
  pages)
    gh repo edit "$OWNER/$REPO" --visibility public --accept-visibility-change-consequences
    gh api -X POST "repos/$OWNER/$REPO/pages" -f "source[branch]=main" -f "source[path]=/docs" || gh api -X PUT "repos/$OWNER/$REPO/pages" -f "source[branch]=main" -f "source[path]=/docs"
    echo "URL: https://$OWNER.github.io/$REPO/" ;;
  *) echo "usage: $0 create|pages"; exit 1 ;;
esac
