#!/usr/bin/env node
// Text-to-video and image-to-video with eroq's own uncensored engines: start a clip, poll it, save the MP4.
// Node 18 or later, no dependencies.
//
//   export EROQ_API_KEY=eroq_sk_...
//   node video.mjs "a motorcyclist rides toward the camera on a desert road at noon, low tracking shot"
//   node video.mjs "she turns and walks into the storm, hair whipping, thunder" --image first-frame.jpg
//   node video.mjs "the door swings open on an empty corridor" --image start.jpg --end-image end.jpg --seconds 8
//   node video.mjs "two friends dance on a rooftop, filmed on a phone" --model eroq-motion-phone
//   node video.mjs "a lighthouse keeper at night, rain on the glass" --private
//   node video.mjs "a lighthouse keeper at night, rain on the glass" --resolution 768p --seconds 10 --dry-run
//
// Engines: eroq-motion-one (default; 480p, 768p, 1080p, 2K; 16:9, 9:16, 1:1, 4:3, 3:4) and
// eroq-motion-phone (vertical 9:16 clips that look filmed on a phone; 768p, 1080p, 2K).
// Both render 5 to 15 seconds with sound, from a prompt, a first frame, or a first and a last frame,
// under eroq's written policy instead of a model filter, and both take `private: true`.
// Any other video id from GET /v1/models works too; named third-party engines keep their makers' filters.
//
// --dry-run reads the public price list (GET /v1/models, no key) and prints what the clip would cost,
// without starting it. Without --dry-run the POST charges at submit; a render that fails refunds itself.
//
// Video is asynchronous: POST /v1/videos/generations answers 202 with a job id,
// then GET /v1/videos/generations/{id} (free) walks processing -> succeeded | failed.
//
// Private mode (--private): the clip is not saved to your library; it comes back through a
// temporary link whose file is deleted 30 minutes after upload, so this script downloads it at once.
//
// Docs: https://eroq.ai/docs/video  ·  https://eroq.ai/docs/video-status  ·  https://eroq.ai/legal/aup

import { createWriteStream } from 'node:fs'
import { readFile } from 'node:fs/promises'
import { extname } from 'node:path'
import { Readable } from 'node:stream'
import { pipeline } from 'node:stream/promises'
import { setTimeout as sleep } from 'node:timers/promises'
import { parseArgs } from 'node:util'

const API = `${(process.env.EROQ_API_URL ?? 'https://eroq.ai').replace(/\/$/, '')}/v1`
const KEY = process.env.EROQ_API_KEY
const EXTENSIONS = { 'video/mp4': '.mp4', 'video/webm': '.webm' }
const PICTURE_TYPES = { '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' }
// Credit packs, in US dollars per credit: Starter ($9.99 for 1,000) and Scale ($99.99 for 12,000).
const STARTER = 9.99 / 1000
const SCALE = 99.99 / 12000

/** A picture for the API: an https URL as is, a local file as a base64 data URI. */
async function picture(value) {
  if (!value || /^(https?:|data:)/.test(value)) return value
  const type = PICTURE_TYPES[extname(value).toLowerCase()] ?? 'image/jpeg'
  return `data:${type};base64,${(await readFile(value)).toString('base64')}`
}

/** Print the clip's price from the public price list. Charges nothing. */
async function estimate(values, frames) {
  const { data } = await (await fetch(`${API}/models`)).json()
  const entry = data.find(model => model.id === values.model)
  if (!entry?.video_pricing) throw new Error(`${values.model} is not a video model in GET /v1/models`)
  const pricing = entry.video_pricing
  const rates = pricing.credits_per_second
  const resolution = values.resolution in rates ? values.resolution : pricing.default_resolution
  let rate = rates[resolution]
  if (values.audio) rate = pricing.credits_per_second_with_audio?.[resolution] ?? rate
  const factor = pricing.aspect_multiplier?.[values.aspect] ?? 1
  const credits = Math.ceil(rate * factor * Number(values.seconds)) + (pricing.credits_per_frame_picture ?? 0) * frames
  console.log(`${entry.name}, ${values.seconds}s at ${resolution}: about ${credits} credits ($${(credits * STARTER).toFixed(2)} at the Starter pack, $${(credits * SCALE).toFixed(2)} at the Scale pack)`)
  if (entry.requires_plan) console.log(`needs the ${entry.requires_plan} plan or above`)
  console.log('estimate only: the engine snaps the length to its grid and your plan caps it; the POST answer\'s usage.credits_spent is the exact charge')
}

/** One API call. Waits out a 429 (Retry-After) and throws on an error answer. */
async function call(method, path, body) {
  for (;;) {
    const res = await fetch(API + path, {
      method,
      headers: { Authorization: `Bearer ${KEY}`, ...(body ? { 'Content-Type': 'application/json' } : {}) },
      body: body ? JSON.stringify(body) : undefined,
    })
    if (res.status === 429) {
      const wait = Number(res.headers.get('retry-after') ?? 10)
      console.error(`rate limited, retrying in ${wait}s`)
      await sleep(wait * 1000)
      continue
    }
    const data = await res.json()
    if (!res.ok) throw new Error(`HTTP ${res.status} ${data.error?.code}: ${data.error?.message}`)
    return data
  }
}

/** Poll the job until it lands; returns the final job. */
async function waitFor(jobId, { every = 5000, timeout = 1_800_000 } = {}) {
  const deadline = Date.now() + timeout
  let lastPhase
  while (Date.now() < deadline) {
    const job = await call('GET', `/videos/generations/${jobId}`)
    if (job.status === 'succeeded' || job.status === 'failed') return job
    if (job.phase !== lastPhase) {
      lastPhase = job.phase
      console.log(`${jobId}: ${lastPhase ?? job.status}`)
    }
    await sleep(every)
  }
  throw new Error(`${jobId}: still processing - poll it again later (job ids live 24 hours)`)
}

async function main() {
  const { values, positionals } = parseArgs({
    allowPositionals: true,
    options: {
      'model': { type: 'string', default: 'eroq-motion-one' },
      'seconds': { type: 'string', default: '5' },
      'resolution': { type: 'string' },
      'aspect': { type: 'string', default: '9:16' },
      'image': { type: 'string' },
      'end-image': { type: 'string' },
      'no-audio': { type: 'boolean', default: false },
      'private': { type: 'boolean', default: false },
      'engine-check': { type: 'boolean', default: false },
      'dry-run': { type: 'boolean', default: false },
      'out': { type: 'string', default: 'clip' },
    },
  })
  const prompt = positionals[0]
  if (!prompt) throw new Error('Usage: node video.mjs "prompt" [--model eroq-motion-one|eroq-motion-phone] [--seconds 5] [--resolution 480p] [--aspect 9:16] [--image first.jpg] [--end-image last.jpg] [--private] [--engine-check] [--dry-run]')
  // the cheapest tier on eroq Motion One; leave it out elsewhere and the engine's default applies
  if (!values.resolution && values.model === 'eroq-motion-one') values.resolution = '480p'
  values.audio = !values['no-audio']

  if (values['dry-run']) {
    await estimate(values, Number(Boolean(values.image)) + Number(Boolean(values['end-image'])))
    return
  }
  if (!KEY) throw new Error('Set EROQ_API_KEY first (create a key at https://eroq.ai/dashboard/keys).')

  const body = { model: values.model, prompt, seconds: Number(values.seconds), aspect: values.aspect }
  if (values.resolution) body.resolution = values.resolution
  if (values.image) body.references = [await picture(values.image)] // the first picture IS the first frame
  if (values['end-image']) body.end_reference = await picture(values['end-image'])
  if (!values.audio) body.audio = false
  if (values.private) body.private = true // not saved to your library; the file is deleted 30 minutes after upload
  if (values['engine-check']) body.engine_check = true // 409 engine_filtered before any charge on a filtered engine

  const started = await call('POST', '/videos/generations', body)
  console.log(`${started.model}, ${started.duration}: ${started.usage?.credits_spent} credits spent, ${started.usage?.credits_remaining} left - job ${started.id}`)

  const job = await waitFor(started.id)
  if (job.status === 'failed') throw new Error(`failed (${job.error?.code}): ${job.error?.message} - credits refunded`)
  const item = job.data?.[0]
  if (!item) throw new Error('succeeded, but the file is no longer served (a private clip is deleted 30 minutes after upload)')
  if (item.deletes_in_seconds != null) console.log(`private clip: its file is deleted in ${item.deletes_in_seconds}s, downloading now`)

  const path = values.out + (EXTENSIONS[item.content_type] ?? '.mp4')
  const res = await fetch(item.url)
  if (!res.ok) throw new Error(`download failed: HTTP ${res.status}`)
  await pipeline(Readable.fromWeb(res.body), createWriteStream(path))
  console.log(`saved ${path} (rendered in ${Math.round((job.generation_ms ?? 0) / 1000)}s)`)
  if (item.library_id) console.log(`in your library as ${item.library_id}`)
}

main().catch((error) => {
  console.error(error.message)
  process.exit(1)
})
