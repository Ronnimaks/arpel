#!/usr/bin/env bash
# Выкладка arpel.ru на Timeweb + копия на GitHub (Ronnimaks/arpel, ветка main).
# Запуск из корня проекта: bash tools/deploy.sh
# Перед выкладкой изменения должны быть закоммичены - иначе GitHub отстанет от сайта.
# Логин хостинга и путь к ключу - в ДОСТУПЫ/deploy.env (вне git).
set -euo pipefail
cd "$(dirname "$0")/.."
source ДОСТУПЫ/deploy.env
SSH=(ssh -i "$KEY" -o IdentitiesOnly=yes -o BatchMode=yes)

if [ "$(git branch --show-current)" != "main" ]; then
  echo "Выкладывать можно только из ветки main." >&2
  exit 1
fi
if [ -n "$(git status --porcelain)" ]; then
  echo "Есть незакоммиченные изменения - сначала git commit." >&2
  exit 1
fi

python tools/build_deploy.py --https
(cd deploy && tar -cf - .) | "${SSH[@]}" "$HOST" \
  'cd ~/arpel.ru/public_html && tar -xf - && find . -type d -exec chmod 755 {} + && find . -type f -exec chmod 644 {} +'
echo "Сайт выложен на Timeweb."

git push origin main
echo "GitHub обновлён: https://github.com/Ronnimaks/arpel (превью обновится само через пару минут)"
