#!/bin/sh
# Sends every URL of sitemap.xml to IndexNow (Bing, Yandex and others share it).
# The key is the *.txt file of 32 hex characters at the top of the site.
set -e
cd "$(dirname "$0")/.."
key=$(ls | grep -E '^[0-9a-f]{32}\.txt$' | head -n 1); key=${key%.txt}
urls=$(sed -n 's|.*<loc>\(.*\)</loc>.*|"\1"|p' sitemap.xml | paste -sd, -)
curl -sS -o /dev/null -w 'IndexNow: HTTP %{http_code}\n' -H 'Content-Type: application/json; charset=utf-8' \
  -d "{\"host\":\"sandbranch.github.io\",\"key\":\"$key\",\"keyLocation\":\"https://sandbranch.github.io/$key.txt\",\"urlList\":[$urls]}" \
  https://api.indexnow.org/indexnow
