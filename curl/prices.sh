#!/usr/bin/env bash
# eroq's video engines and their live credits per second, from the public price list. Free, no key. Needs curl and jq.
#   ./prices.sh
#   EROQ_API_KEY=eroq_sk_... ./prices.sh   # also says which engines are eroq's own (private mode) and their length
#
# Dollars: credits cost $9.99 for 1,000 (Starter pack) to $99.99 for 12,000 (Scale pack).
# Docs: https://eroq.ai/docs/models  ·  https://eroq.ai/docs/engines
set -euo pipefail
API="${EROQ_API_URL:-https://eroq.ai}/v1"

curl -sS "$API/models" | jq -r '
  .data[] | select(.kind == "video" and .input != "video")
  | "\(.id)\t\(.video_pricing.credits_per_second | to_entries | map("\(.key) \(.value)") | join(" · ")) cr/s\t\(.requires_plan // "any account")"'

if [ -n "${EROQ_API_KEY:-}" ]; then
  echo
  curl -sS "$API/engines" -H "Authorization: Bearer $EROQ_API_KEY" | jq -r '
    . as $e | .privacy | to_entries[] | select($e.models[.key] and $e.seconds[.key] != null)
    | "\(.key)\t\(if .value == "private" then "own engine, private mode" else "third-party, moderated by its maker" end)\t\($e.seconds[.key].min)-\($e.seconds[.key].max) s"'
fi
