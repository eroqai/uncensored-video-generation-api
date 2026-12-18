#!/usr/bin/env bash
# Text-to-video or image-to-video on eroq's own uncensored engines: start a clip, poll it, download the MP4.
# Needs curl and jq.
#
#   export EROQ_API_KEY=eroq_sk_...
#   ./video.sh "a motorcyclist rides toward the camera on a desert road at noon, low tracking shot"
#   FIRST_FRAME=https://example.com/start.jpg ./video.sh "she turns and walks into the storm, thunder"
#   FIRST_FRAME=https://example.com/a.jpg LAST_FRAME=https://example.com/b.jpg CLIP_SECONDS=8 ./video.sh "the door swings open"
#   MODEL=eroq-motion-phone RESOLUTION=768p ./video.sh "two friends dance on a rooftop, filmed on a phone"
#   PRIVATE=1 ./video.sh "a lighthouse keeper at night, rain on the glass"
#
# Settings (environment): MODEL (eroq-motion-one | eroq-motion-phone | any video id from GET /v1/models),
# CLIP_SECONDS (5-15 on eroq's own engines; 10 at most without a plan), RESOLUTION (480p, 768p, 1080p, 2K),
# ASPECT (16:9, 9:16, 1:1, 4:3, 3:4; eroq-motion-phone is 9:16 only), FIRST_FRAME / LAST_FRAME (https URLs),
# PRIVATE=1 (not saved to your library; the file is deleted 30 minutes after upload).
#
# POST /v1/videos/generations charges at submit and answers 202 with a job id; GET /v1/videos/generations/{id}
# is free and walks processing -> succeeded | failed. A render that fails refunds itself.
# Docs: https://eroq.ai/docs/video  ·  Policy: https://eroq.ai/legal/aup
set -euo pipefail
: "${EROQ_API_KEY:?Set EROQ_API_KEY (create a key at https://eroq.ai/dashboard/keys)}"
API="${EROQ_API_URL:-https://eroq.ai}/v1"
PROMPT="${1:-a motorcyclist rides toward the camera on a desert road at noon, low tracking shot}"
MODEL="${MODEL:-eroq-motion-one}"
CLIP_SECONDS="${CLIP_SECONDS:-5}"  # not SECONDS: bash reserves that name
AUTH="Authorization: Bearer $EROQ_API_KEY"

body=$(jq -n \
  --arg model "$MODEL" --arg prompt "$PROMPT" --argjson seconds "$CLIP_SECONDS" \
  --arg resolution "${RESOLUTION:-}" --arg aspect "${ASPECT:-9:16}" \
  --arg first "${FIRST_FRAME:-}" --arg last "${LAST_FRAME:-}" --arg private "${PRIVATE:-}" '
  {model: $model, prompt: $prompt, seconds: $seconds, aspect: $aspect}
  + (if $resolution != "" then {resolution: $resolution} elif $model == "eroq-motion-one" then {resolution: "480p"} else {} end)
  + (if $first != "" then {references: [$first]} else {} end)
  + (if $last != "" then {end_reference: $last} else {} end)
  + (if $private == "1" then {private: true} else {} end)')

started=$(curl -sS "$API/videos/generations" -H "$AUTH" -H "Content-Type: application/json" -d "$body")
if jq -e '.error' <<<"$started" >/dev/null; then jq '.error' <<<"$started"; exit 1; fi
jq -r '"\(.model), \(.duration): \(.usage.credits_spent) credits spent, \(.usage.credits_remaining) left"' <<<"$started"
job=$(jq -r '.id' <<<"$started")

while :; do
  sleep 5
  state=$(curl -sS "$API/videos/generations/$job" -H "$AUTH")
  status=$(jq -r '.status' <<<"$state")
  case "$status" in
    succeeded)
      url=$(jq -r '.data[0].url // empty' <<<"$state")
      if [ -z "$url" ]; then echo "succeeded, but the file is no longer served (a private clip is deleted 30 minutes after upload)"; exit 1; fi
      jq -r '.data[0].deletes_in_seconds // empty | "private clip: its file is deleted in \(.)s"' <<<"$state"
      curl -sS -o clip.mp4 "$url"
      echo "saved clip.mp4"
      break ;;
    failed)
      jq '.error' <<<"$state"; echo "credits refunded"; exit 1 ;;
    *)
      echo "$job: $(jq -r '.phase // .status' <<<"$state")" ;;
  esac
done
