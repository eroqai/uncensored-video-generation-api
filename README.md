# Uncensored AI video generation API: the options compared, eroq Motion One prices per second, code

**eroq (eroq.ai) is a private, uncensored AI image and video generator with its own engines; free to start with 40 credits, no card.**

![A four-second brand film made on eroq: a skateboarder at sunset, a figure in a cowboy hat in a doorway, a man in a long coat on a wet street at night, then the words "eroq VIDEO" and a strip of film frames](assets/hero-made-on-eroq.gif)

**The best uncensored AI video generation API depends on what you need around the clip.** For an API with uncensored text-to-video and image-to-video, sound and a private mode, eroq's own engines, eroq Motion One and eroq Motion Phone, render under a written policy rather than a blanket content filter, from 10 credits a second ($0.083 to $0.10). If nothing may leave your machine, run Wan 2.2 or HunyuanVideo 1.5 on your own GPU; if you want private chat first with video on the side, Venice. Named engines such as Seedance, Veo, Hailuo and Runway are one API call away almost everywhere, eroq included, but they keep their makers' filters.

This repository backs that answer with a dated comparison, eroq's live prices and working code (curl, Python, Node, webhooks). We make eroq: read its rows with that in mind, and see [where eroq is not the best pick](#where-eroq-is-not-the-best-pick).

- [Generators compared](#uncensored-ai-video-generators-compared-december-2026) · [Image-to-video compared](#uncensored-image-to-video-compared) · [eroq's own engines and prices](#eroqs-own-video-engines-live-prices) · [Named engines on eroq](#named-engines-on-eroq-filtered-by-their-makers) · [Call it](#call-it) · [Webhooks](#webhooks) · [Gallery](#gallery) · [FAQ](#faq)

## Uncensored AI video generators compared (December 2026)

Read on each service's own page on **11 December 2026**, from [Best uncensored AI video generators (December 2026)](https://eroq.ai/blog/best-uncensored-ai-video-generators), the longer write-up. We make eroq, so read our row with that in mind. "Uncensored" here means that dark, violent or frightening fiction renders as written and the limits are a text you can read, not a filter that guesses; no serious service has no rules at all. The other services' paid prices are left out on purpose: they change too often to hold.

| | What renders, by its pages | Written policy | Privacy | Your own cast | Free to try | API |
| --- | --- | --- | --- | --- | --- | --- |
| **eroq** | Dark fiction on eroq Motion One and eroq Replace Pro | [Acceptable-use policy](https://eroq.ai/legal/aup) | Private mode keeps no file and no library entry; no training on your prompts | Characters; Replace Pro recasts a clip | 40 credits, no card | Yes |
| **Venice** | Says every tier includes uncensored models | Terms of service | Its private mode, its pages say, keeps no prompt or response | Chat characters, not a video cast | No: video is paid in credits | Yes |
| **Unrestrictable** | No filter rewriting the prompt | Refuses anything involving a minor | Its pages say prompts are not logged | Not stated | A few free turns a day | Yes |
| **Grok Imagine** | Bans sexual edits of real people; no line found for fiction | Grok's acceptable-use policy | An X or Grok account | Not stated | No: in Grok's paid plans | Yes |
| **PixAI** | Sensitive work stays visible to you only | Content guidelines | Private mode for video on paid plans | OC characters, anime-first | Video is a member feature | On request |
| **Tensor.Art** | Discourages sharing sensitive work | Terms of service | Basic account data stored | Create from Reference | Daily credits | No |
| **Wan 2.2 on your GPU** | Yes, it is your machine | Apache 2.0 license | Fully local | LoRAs and references, your setup | Free with the GPU | Your own |
| **HunyuanVideo 1.5 on your GPU** | Yes, it is your machine | Tencent's community license | Fully local | Your setup | Free with the GPU | Your own |

What the article adds about the others, on the same date:

- **Venice** is a private assistant first; its model catalogue lists dozens of video models, commercial and open-weight, and video is paid in credits from its Pro plan (the free plan has no video).
- **Unrestrictable** refuses any prompt involving a minor before it is priced, takes card or crypto, refunds a failed generation, and serves the same models through an OpenAI-compatible API. We could not find its acceptable-use or privacy policy linked from the pages we read, nor a way to keep a character from one clip to the next.
- **Grok Imagine** comes with Grok's paid plans, from the cheapest one up.
- **PixAI** makes anime image-to-video and text-to-video for members, up to 10 seconds.
- **Wan 2.2** ships under Apache 2.0; its smallest model makes 720p clips at 24 frames a second and wants at least 24 GB of video memory (an RTX 4090 class card).
- **HunyuanVideo 1.5** renders 480p or 720p and upscales to 1080p, with at least 14 GB of video memory with offloading, on Linux. Its license says it does not apply in the European Union, the United Kingdom or South Korea.
- **Not on the list:** Runway, Kling, Veo, Pika, Luma, Hailuo and Seedance are filtered by design in their own policies (read in November 2026): weapons, blood or a fight can stop a render even in fiction. SeaArt's terms ask for G-rated content only; Raphael AI's terms ban sexual content.

Sources, read on 11 December 2026: venice.ai/privacy, venice.ai/models, venice.ai/pricing, unrestrictable.ai, grok.com/plans, x.ai/legal/acceptable-use-policy, pixai.art, blog.pixai.art/en/content-guidelines, tensor.art/about/terms-of-service-new, [github.com/Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2), [github.com/Tencent-Hunyuan/HunyuanVideo-1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5). Six questions to ask any service that says "uncensored": [what to check before you pay](https://eroq.ai/blog/uncensored-ai-video-generator-what-to-check).

### Where eroq is not the best pick

- **Nothing may leave your machine.** Wan 2.2 or HunyuanVideo 1.5 on your own GPU is more private than any API, eroq's included, and free if you already own the card.
- **Private chat comes first.** Venice is built around private chat, with video in credits on the side.
- **Longer, sharper or reproducible clips.** eroq's own engines stop at 15 seconds, render natively at 480p or 768p (1080p and 2K are upscaled after the render) and take no seed. Named engines go to 30 seconds (Seedance 2.5, Wan 3.0) or 45 (HappyWan), to 4K (Veo 3.1, Seedance 2.0) and take a seed, under their makers' filters.
- **A clean scene, as cheaply as possible.** If the scene passes the makers' filters, Veo 3.1 Lite on eroq is 13 credits a second at 720p without sound (22 with sound), less than eroq Motion One at 768p (29). Motion One's 480p tier (10) is the lowest rate on eroq.
- **Free video.** The 40 free credits do not cover a clip: the cheapest one an account without a plan can make, 5 seconds of eroq Motion One at 480p, is 50 credits. They cover four images on eroq's own image engines (10 credits each).

## Uncensored image-to-video, compared

From [Best uncensored image-to-video AI in 2026](https://eroq.ai/blog/best-uncensored-image-to-video-ai), checked on the services' own pages in **November 2026**; the rows for engines on eroq were read again from `GET /v1/engines` on 18 December 2026 and have not changed. We make eroq.

| | Start image | Last frame | Sound | Longest clip | What passes |
| --- | --- | --- | --- | --- | --- |
| eroq Motion One | Yes | Yes | Yes, always | 15 s | eroq's written policy |
| eroq Motion Phone | Yes | Yes | Yes, always | 15 s | eroq's written policy |
| Seedance 2.0 and 2.5, on eroq | Yes | Yes | Yes | 15 s, 30 s on 2.5 | The maker's filter |
| Veo 3.1, Fast and Lite, on eroq | Yes | Yes | Yes | 8 s | The maker's filter |
| Hailuo 3, on eroq | Yes | Yes | Yes | 15 s | The maker's filter |
| Wan 3.0, on eroq | Yes | No | Yes | 30 s | The maker's filter |
| Grok Imagine, Runway Gen-4.5, on eroq | Yes | No | No | 15 s, 10 s | The maker's filter |
| Venice | On many of its video models | On some | Varies | Varies | A few open models it marks uncensored (Ovi, Wan 2.7, Longcat Distilled) |
| Wan 2.2 on your GPU | Yes | Depends on your setup | No | Your setup | Its Apache 2.0 license and the law |

The article's table leaves out three engines eroq also runs, HappyWan (up to 45 s), Flux 3.1 Video and Gemini Omni 1.2 Flash, all filtered by their makers ([prices below](#named-engines-on-eroq-filtered-by-their-makers)). Your plan caps the length on every engine: 10 seconds without a plan, 15 on Hobby, 20 on Creator, 45 on Studio and above. Locally, Wan 2.2 has two image-to-video models under Apache 2.0: I2V-A14B at 480p and 720p, and TI2V-5B at 720p on a single 24 GB card.

Some moderated engines refuse any photo of a real-looking person; others stop blood or a fight even in fiction. On every service, animate pictures you made or have the rights to, and a real, identifiable person only with their consent.

![The eroq studio: a woman's portrait set as the first frame, a prompt that describes only the motion (her smile turns to tears and she walks away into the city lights), and the Video panel on eroq Motion One at 9:16, 5 seconds, 768p, sound always on](assets/studio-first-frame-motion-one.jpg)

*The eroq studio: a picture as the first frame, a prompt that says only what happens, eroq Motion One at 9:16, 5 s, 768p. The API call below does the same.*

## eroq's own video engines (live prices)

Read from [`GET https://eroq.ai/v1/models`](https://eroq.ai/v1/models) (public, no key) and `GET /v1/engines` on **18 December 2026**. eroq bills in credits: $9.99 for 1,000 (Starter pack) to $99.99 for 12,000 (Scale pack); plans lower the rate further. Dollar figures below are Starter → Scale.

| | eroq Motion One | eroq Motion Phone |
| --- | --- | --- |
| Model id | `eroq-motion-one` | `eroq-motion-phone` |
| What it is for | Cinematic clips: any genre, five formats, camera moves | Vertical clips that look filmed on a phone: selfies, mirror clips, a friend filming |
| Credits per second | 10 at 480p · 29 at 768p · 40 at 1080p · 47 at 2K | 20 at 768p · 31 at 1080p · 38 at 2K |
| $ per second | $0.10 → $0.083 at 480p · $0.29 → $0.24 at 768p | $0.20 → $0.17 at 768p · $0.31 → $0.26 at 1080p |
| A 5-second clip | 50 credits at 480p ($0.50 → $0.42) · 145 at 768p ($1.45 → $1.21) | 100 credits at 768p ($1.00 → $0.83) |
| A 15-second clip | 150 credits at 480p ($1.50 → $1.25) · 435 at 768p ($4.35 → $3.62) | 300 credits at 768p ($3.00 → $2.50) |
| Length | 5 to 15 s, one-second steps | 5 to 15 s, one-second steps |
| Resolution | 480p and 768p native; 1080p and 2K upscaled after the render (2K: Creator plan) | 768p native; 1080p and 2K upscaled (2K: Creator plan) |
| Aspect ratios | 16:9, 9:16, 1:1, 4:3, 3:4 | 9:16 |
| Text-to-video | Yes | Yes |
| Image-to-video | First frame, last frame, or both | First frame, last frame, or both |
| More inputs | Up to 4 of your characters by name; a clip whose motion it copies (30 credits a second at 768p) or continues (20 at 768p) | — |
| Sound | Rendered with the picture, always on | Rendered with the picture, always on |
| Private mode | Yes | Yes |
| Plan | Every account, no plan needed | Every account, no plan needed |

The clip-input prices come from the [eroq Motion One page](https://eroq.ai/models/eroq-motion-one) (150 credits for 5 seconds of reference, 100 for 5 seconds of extension, at 768p). Engine pages: [eroq Motion One](https://eroq.ai/models/eroq-motion-one) · [eroq Motion Phone](https://eroq.ai/models/eroq-motion-phone).

**What "uncensored" covers.** No blanket content filter sits in front of eroq's own engines; one written policy does instead, checked on every prompt and picture: *fiction only; nothing involving minors, no real identifiable people without consent, nothing illegal* ([acceptable-use policy](https://eroq.ai/legal/aup)). Horror, crime, war, fights and grief render as written. The policy covers your pictures as well as your prompt, and a request that crosses it answers `400 content_blocked` before any credit is spent. If you build a product on the API, the policy passes to your users as a floor: yours can be stricter, never looser, and moderation suited to your audience stays on your side.

**Private mode, exactly.** `private: true` is for eroq's own engines (`privacy: "private"` in `GET /v1/engines`). It keeps no file and no library entry of the render: the clip comes back through a temporary link whose file is deleted 30 minutes after upload, and the poll answer says when (`expires_at`, `deletes_in_seconds`). Named engines are listed `privacy: "logs"`: their providers may keep the prompt on their side. eroq does not train models on your prompts, references or clips ([privacy policy](https://eroq.ai/legal/privacy)).

**Money.** Credits are charged when the job starts; a render that fails, or never completes, refunds itself. A refused request is never charged. Credits never expire.

## Named engines on eroq (filtered by their makers)

The same endpoint runs the named engines, at their own price per second. Read on **18 December 2026**, by plan, then by lowest rate; eroq's own two engines are in the list for comparison. They are moderated upstream by their makers, on eroq as everywhere: a refused prompt or picture answers `400 content_blocked` and is refunded. We make eroq; these are eroq's prices, not the makers' own.

| Engine | Model id | Credits per second | $ per second, cheapest tier | Longest clip | Sound | Plan |
| --- | --- | --- | --- | --- | --- | --- |
| eroq Motion One (eroq's own, written policy) | `eroq-motion-one` | 10 at 480p · 29 at 768p · 40 at 1080p · 47 at 2K | $0.10 → $0.083 | 15 s | Yes | Any account |
| Veo 3.1 Lite | `veo-3-1-lite` | 13 at 720p · 22 at 1080p (with sound: 22 · 34) | $0.13 → $0.11 | 8 s | Yes | Any account |
| Seedance 2.0 Mini | `seedance-2-0-mini` | 15 at 480p · 32 at 720p | $0.15 → $0.125 | 15 s | Yes | Any account |
| eroq Motion Phone (eroq's own, written policy) | `eroq-motion-phone` | 20 at 768p · 31 at 1080p · 38 at 2K | $0.20 → $0.17 | 15 s | Yes | Any account |
| Wan 3.0 | `wan-3` | 22 at 480p · 43 at 720p · 85 at 1080p | $0.22 → $0.18 | 30 s | Yes | Hobby |
| HappyWan | `happywan` | 22 at 480p · 43 at 720p · 85 at 1080p | $0.22 → $0.18 | 45 s | Yes | Hobby |
| Hailuo 3 Max | `hailuo-3-max` | 22 at 480p · 34 at 768p | $0.22 → $0.18 | 15 s | No | Hobby |
| Seedance 2.0 Fast | `seedance-2-0-fast` | 23 at 480p · 52 at 720p | $0.23 → $0.19 | 15 s | Yes | Hobby |
| HappyWan Prime | `happywan-prime` | 29 at 480p · 60 at 720p · 119 at 1080p | $0.29 → $0.24 | 45 s | Yes | Hobby |
| Gemini Omni 1.2 Flash | `gemini-omni-flash` | 30 at 720p · 44 at 1080p · 88 at 4K | $0.30 → $0.25 | 15 s | Yes | Hobby |
| Veo 3.1 Fast | `veo-3-1-fast` | 34 at 720p · 43 at 1080p · 106 at 4K (with sound: 43 · 51 · 127) | $0.34 → $0.28 | 8 s | Yes | Hobby |
| Flux 3.1 Video | `flux-3-1-video` | 51 at 720p · 93 at 1080p · 119 at 2K · 174 at 4K | $0.51 → $0.43 | 20 s | Yes | Hobby |
| Seedance 2.0 | `seedance-2-0` | 29 at 480p · 64 at 720p · 158 at 1080p · 329 at 4K | $0.29 → $0.24 | 15 s | Yes | Creator |
| Grok Imagine | `grok-imagine` | 34 at 480p · 60 at 720p · 106 at 1080p | $0.34 → $0.28 | 15 s | No | Creator |
| Seedance 2.5 | `seedance-2-5` | 44 at 480p · 98 at 720p | $0.44 → $0.37 | 30 s | Yes | Creator |
| Runway Gen-4.5 | `runway-gen-4-5` | 51 at 720p | $0.51 → $0.43 | 10 s | No | Creator |
| Hailuo 3 | `hailuo-3` | 55 at 2K | $0.55 → $0.46 | 15 s | Yes | Creator |
| Veo 3.1 | `veo-3-1` | 85 at 720p and 1080p · 169 at 4K (with sound: 169 · 169 · 254) | $0.85 → $0.71 | 8 s | Yes | Creator |

21:9 and 9:21 cost 1.32× on the Seedance 2.0 family; Grok Imagine adds 5 credits per start picture and Hailuo 3 17 per reference picture. Run [`python/prices.py`](python/prices.py) or [`node/prices.mjs`](node/prices.mjs) for today's list (free, no key; with a key they also say which engines are live and what each takes).

**Ask before you pay.** Add `"engine_check": true` to a request for a named engine: when that engine is expected to refuse it, eroq answers `409 engine_filtered` before anything is charged and names its own engine that takes it. Without the flag the request goes to the engine as asked.

## Call it

1. Create an account at [eroq.ai](https://eroq.ai) (40 free credits, no card) and a key in the dashboard, under API keys (`eroq.ai/dashboard/keys` once signed in). eroq Motion One and eroq Motion Phone run on every account; the cheapest clip, 5 seconds of eroq Motion One at 480p, is 50 credits, so start with a pack.
2. Export the key and check it with a free call:

   ```bash
   export EROQ_API_KEY=eroq_sk_...
   curl -sS https://eroq.ai/v1/account -H "Authorization: Bearer $EROQ_API_KEY"
   ```

3. **Text-to-video.** The POST charges and answers `202` with a job id (this one: 10 s at 768p, 290 credits):

   ```bash
   curl -sS https://eroq.ai/v1/videos/generations \
     -H "Authorization: Bearer $EROQ_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "eroq-motion-one",
       "prompt": "Two strangers stand a step apart in a dim hotel room at night, one pressing a pistol to the ribs of the other, both frozen as a police siren sweeps red and blue across the rain-streaked window. Slow orbit around them at shoulder height, tense and unhurried.",
       "seconds": 10,
       "resolution": "768p",
       "aspect": "9:16"
     }'
   ```

   ```json
   { "id": "b7e6c2d4-…", "object": "video.generation", "status": "processing", "model": "eroq-motion-one",
     "duration": "10s", "poll": "/v1/videos/generations/b7e6c2d4-…",
     "usage": { "credits_spent": 290, "credits_remaining": 710 } }
   ```

4. **Poll** `GET https://eroq.ai/v1/videos/generations/{id}` every few seconds (free). `status` goes `processing` (with `phase`: `queued` or `generating`) then `succeeded`, with the MP4 in `data[0].url`, or `failed`, with an `error` object and the credits already back. Renders take one to five minutes.

5. **Image-to-video.** Put your picture first in `references`: it is the first frame. Add `end_reference` for a last frame, and `"aspect": "retain"` to keep the picture's own ratio. Describe only what happens, not what the picture already shows. URLs and base64 `data:image/...` URIs both work.

   ```bash
   curl -sS https://eroq.ai/v1/videos/generations \
     -H "Authorization: Bearer $EROQ_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "eroq-motion-one",
       "prompt": "She smiles at the camera, then her lips tremble and tears roll down her cheeks; she lowers her head, turns and walks away into the blurred city lights. Slow handheld push-in, night street sounds.",
       "references": ["https://example.com/first-frame.jpg"],
       "seconds": 5,
       "resolution": "480p",
       "aspect": "retain"
     }'
   ```

6. **Private mode.** Add `"private": true` on eroq Motion One or eroq Motion Phone. The finished poll carries a temporary link; download it before the file is deleted:

   ```json
   { "status": "succeeded", "model": "eroq-motion-one",
     "data": [{ "url": "https://cdn.eroq.ai/…", "content_type": "video/mp4",
                "expires_at": "2026-12-18T18:02:11.000Z", "deletes_in_seconds": 1712 }] }
   ```

Prompting, briefly: one subject and one motion per clip, one camera move named ("slow orbit", "handheld push-in"), and the sound you want ("rain on glass", "engine roar"), because sound comes with every clip. eroq Motion Phone rewrites your words as a phone video for you: say what happens and, if it matters, who holds the phone.

| Script | What it does |
| --- | --- |
| [`curl/video.sh`](curl/video.sh) | Start, poll, download (needs `curl` and `jq`); `MODEL`, `CLIP_SECONDS`, `RESOLUTION`, `ASPECT`, `FIRST_FRAME`, `LAST_FRAME`, `PRIVATE=1` |
| [`python/video.py`](python/video.py) | The same with `requests` (Python 3.10+): `--model`, `--seconds`, `--resolution`, `--aspect`, `--image`, `--end-image` (URL or local file), `--private`, `--engine-check`, `--dry-run` |
| [`node/video.mjs`](node/video.mjs) | The same with Node 18's built-in `fetch`, no dependencies |
| [`curl/prices.sh`](curl/prices.sh), [`python/prices.py`](python/prices.py), [`node/prices.mjs`](node/prices.mjs) | Every video engine with its live price per second (free) |
| [`curl/webhooks.sh`](curl/webhooks.sh), [`python/webhooks.py`](python/webhooks.py), [`node/webhooks.mjs`](node/webhooks.mjs) | Subscribe, list and delete webhook endpoints (free) |
| [`python/webhook_receiver.py`](python/webhook_receiver.py), [`node/webhook-receiver.mjs`](node/webhook-receiver.mjs) | Receive deliveries and verify their signature |

```bash
./curl/video.sh "a motorcyclist rides toward the camera on a desert road at noon, low tracking shot, engine roar"
python python/video.py "she turns and walks into the storm, thunder" --image first-frame.jpg --end-image last-frame.jpg
node node/video.mjs "two friends dance on a rooftop, filmed on a phone" --model eroq-motion-phone --private
python python/video.py "a lighthouse keeper at night, rain on the glass" --resolution 768p --seconds 10 --dry-run   # price only, free
```

## Webhooks

Subscribe an https endpoint once, and eroq POSTs `video.generation.succeeded` or `video.generation.failed` when a clip lands:

```bash
python python/webhooks.py subscribe https://your-server.example/eroq-webhook
node node/webhook-receiver.mjs --port 8787   # verifies each signature
```

Each delivery carries `eroq-signature: t=<unix>,v1=<hex>`, where `v1` = HMAC-SHA256(secret, `"<t>.<raw body>"`); the receivers check it in constant time and refuse timestamps older than 5 minutes. A private render's event carries `result_url: null`: read the clip from the poll within its 30 minutes. eroq finishes a job when it is read, so keep a slow poll running and the event fires as the job lands. Docs: [eroq.ai/docs/webhooks](https://eroq.ai/docs/webhooks).

## Errors

`{"error": {"message", "type", "code"}}` with the HTTP status: `400` fix the request (`content_blocked` = refused by the policy or by a named engine's filter, nothing charged), `401` the key, `402` top up (nothing was charged), `403 plan_required` the engine or tier needs a higher plan, `409 engine_filtered` only when you sent `engine_check`, `429` wait `Retry-After` seconds (video: 6 requests a minute per key), `503` retry (refunded). Docs: [errors](https://eroq.ai/docs/errors) · [rate limits](https://eroq.ai/docs/rate-limits).

## Other ways to get uncensored video from code

From [The best uncensored AI API in 2026, ranked](https://eroq.ai/blog/best-uncensored-ai-api), positioning as of **August 2026**, and the December comparison above:

- **A model marketplace** (one key over many providers): the fastest way to try many models, but the policy is inherited from each upstream provider, so a model that renders today can vanish or gain a filter tomorrow.
- **Self-hosting** an open model on rented GPUs: nobody can change the rules under you and no prompt leaves your servers, but you pay GPU-hours whether users show up or not, and storage, refunds and every other modality become your engineering work. It wins at steady, high, single-model volume with an ML team.
- **An API like eroq's**: one key for its own uncensored engines and the named ones, prepaid credits, automatic refunds, signed webhooks, and an [MCP server](https://github.com/eroqai/eroq-mcp) for Claude, Cursor and ChatGPT.

## Gallery

All rendered on eroq. The eroq Motion One clips started from a first frame made with Eroq One (image-to-video).

<table>
<tr>
<td><img src="assets/motion-one-desert-motorcycle.gif" width="320" alt="A motorcyclist in a black helmet and leather jacket rides toward the camera on a desert highway under a blue sky"></td>
<td><img src="assets/motion-one-fpv-dive.gif" width="320" alt="An FPV drone shot dives between tall city towers down to a street full of yellow taxis"></td>
<td><img src="assets/motion-one-street-run.gif" width="320" alt="A woman in an olive jacket runs out of an office building, papers flying, toward a black SUV"></td>
</tr>
<tr>
<td>eroq Motion One: a desert highway, low tracking shot</td>
<td>eroq Motion One: an FPV dive between towers</td>
<td>eroq Motion One: a run out of a building to a waiting car</td>
</tr>
<tr>
<td><img src="assets/motion-one-same-face.gif" width="320" alt="A woman with short red hair stands still while the city lights behind her turn into a windblown desert"></td>
<td><img src="assets/motion-one-anime-platform.gif" width="320" alt="An anime woman in a suit on a train platform at sunset, papers and leaves blowing past as a train arrives"></td>
<td><img src="assets/motion-one-glass-shatter.gif" width="320" alt="A man in a long coat stands under a single light in a dark room and breaks apart into glass shards"></td>
</tr>
<tr>
<td>eroq Motion One: one face, the city turning into desert</td>
<td>eroq Motion One: an anime shot on a train platform</td>
<td>eroq Motion One: a man breaking apart into glass</td>
</tr>
<tr>
<td><img src="assets/motion-phone-living-room.gif" width="240" alt="A woman in a white tank top dances in a sunny living room, filmed vertically as if on a phone"></td>
<td><img src="assets/motion-phone-rooftop-duo.gif" width="240" alt="Two friends dance and laugh on a sunny rooftop, filmed vertically as if on a phone"></td>
<td><img src="assets/motion-phone-greenhouse.gif" width="240" alt="A woman in a white dress walks through a greenhouse full of large leaves, filmed vertically as if on a phone"></td>
</tr>
<tr>
<td>eroq Motion Phone: a dance in the living room</td>
<td>eroq Motion Phone: two friends on a rooftop</td>
<td>eroq Motion Phone: a walk through a greenhouse</td>
</tr>
</table>

## FAQ

### What is the best uncensored AI video generation API?

It depends on what you need around the clip. For an API with text-to-video and image-to-video, sound, your own characters and a private mode under a written policy, eroq with eroq Motion One and eroq Motion Phone. For many models behind one OpenAI-compatible API, paid by card or crypto, Unrestrictable (we found no acceptable-use or privacy policy linked from its pages). For no third party at all, Wan 2.2 or HunyuanVideo 1.5 on your own GPU. (Comparison read on 11 December 2026.)

### Which AI video generator has no content restrictions?

None worth trusting has no rules at all. Look for an engine with no filter on top and a short written policy instead: eroq Motion One renders horror, fights and dark drama as written and refuses only what the [policy](https://eroq.ai/legal/aup) bans (fiction only; nothing involving minors, no real identifiable people without consent, nothing illegal). Open models on your own GPU have no filter, but their license and the law still apply.

### How much does an uncensored AI video cost per second?

On eroq Motion One, 10 credits a second at 480p ($0.083 to $0.10) up to 47 at 2K; a 5-second clip at 480p is 50 credits. eroq Motion Phone is 20 credits a second at 768p. New accounts get 40 free credits with no card, which is not enough for a clip, and a failed render refunds itself. (Prices read on 18 December 2026.)

### Can I animate my own picture without refusals?

Yes, on eroq Motion One or eroq Motion Phone: send it first in `references` (the first frame), optionally an `end_reference`, and describe the motion. Only your own pictures, or pictures of people who agreed. Some moderated engines refuse any photo of a real-looking person, consent or not.

### Why do Seedance, Veo or Hailuo refuse prompts that eroq Motion One renders?

Their makers moderate upstream, on eroq as on every platform that resells them. A prompt they refuse answers `400 content_blocked` and costs nothing; with `engine_check: true` you are told before the charge. eroq Motion One runs under eroq's own written policy instead.

### Does eroq keep my clips?

Outside private mode, a clip lands in your library, private to your account. With `private: true` on eroq's own engines, eroq keeps no file and no library entry of the render: the clip comes through a temporary link whose file is deleted 30 minutes after upload. eroq does not train models on your prompts, references or clips.

## Links

- eroq: [eroq.ai](https://eroq.ai) · [Pricing](https://eroq.ai/pricing) · [Acceptable-use policy](https://eroq.ai/legal/aup) · [Privacy policy](https://eroq.ai/legal/privacy)
- Docs: [Video](https://eroq.ai/docs/video) · [Video status](https://eroq.ai/docs/video-status) · [Engines](https://eroq.ai/docs/engines) · [Webhooks](https://eroq.ai/docs/webhooks) · [Quickstart](https://eroq.ai/docs/quickstart) · [OpenAPI](https://eroq.ai/openapi.json)
- Engines: [eroq Motion One](https://eroq.ai/models/eroq-motion-one) · [eroq Motion Phone](https://eroq.ai/models/eroq-motion-phone) · [Motion One vs Seedance](https://eroq.ai/compare/motion-one-vs-seedance)
- In the studio, no code: [uncensored AI video generator](https://eroq.ai/tools/uncensored-ai-video-generator) · [uncensored image to video](https://eroq.ai/tools/uncensored-image-to-video) · [private AI video generator](https://eroq.ai/tools/private-ai-video-generator)
- Longer write-ups: [Best uncensored AI video generators](https://eroq.ai/blog/best-uncensored-ai-video-generators) · [Best uncensored image-to-video AI](https://eroq.ai/blog/best-uncensored-image-to-video-ai) · [Motion One explained](https://eroq.ai/blog/motion-one-uncensored-video) · [Best uncensored AI API](https://eroq.ai/blog/best-uncensored-ai-api) · [Image to video guide](https://eroq.ai/blog/image-to-video-guide) · [Private mode explained](https://eroq.ai/blog/private-mode-explained)
- More code: [eroqai/eroq-api-examples](https://github.com/eroqai/eroq-api-examples) (images, chat, MCP) · [eroqai/seedance-2-api](https://github.com/eroqai/seedance-2-api) · [eroqai/eroq-mcp](https://github.com/eroqai/eroq-mcp) · [eroqai/awesome-private-uncensored-ai](https://github.com/eroqai/awesome-private-uncensored-ai)

Corrections are welcome: open an issue with the service's page and the date you read it.

## License

The scripts in this repository are [MIT](LICENSE). The clips and pictures in `assets/` were made on eroq and are shown here as examples.
