#!/usr/bin/env node
// List eroq's video engines with their live price per second. Free: GET calls only, nothing is charged.
// Node 18 or later, no dependencies.
//
//   node prices.mjs                                 # public price list, no key needed
//   EROQ_API_KEY=eroq_sk_... node prices.mjs        # adds private mode, length, frames and sound per engine
//
// GET /v1/models (public) gives the credits per second by resolution; GET /v1/engines (with a key)
// says what each engine takes and whether it is live right now. Engines whose privacy is `private`
// are eroq's own (eroq Motion One, eroq Motion Phone): uncensored under a written policy, and the
// only ones that take `private: true`. The others are named third-party engines, moderated by their makers.
//
// Dollars: credits cost $9.99 for 1,000 (Starter pack) to $99.99 for 12,000 (Scale pack).
// Docs: https://eroq.ai/docs/models  ·  https://eroq.ai/docs/engines

const API = `${(process.env.EROQ_API_URL ?? 'https://eroq.ai').replace(/\/$/, '')}/v1`
const KEY = process.env.EROQ_API_KEY
const STARTER = 9.99 / 1000
const SCALE = 99.99 / 12000

const rateList = rates => Object.entries(rates).map(([resolution, credits]) => `${resolution} ${credits}`).join(' · ')

function cheapest(model) {
  const rates = model.video_pricing.credits_per_second
  const resolution = Object.keys(rates).reduce((low, key) => (rates[key] < rates[low] ? key : low))
  return [resolution, rates[resolution]]
}

async function main() {
  const { data } = await (await fetch(`${API}/models`)).json()
  // clip editors (they take a video in) are left out
  let models = data.filter(model => model.kind === 'video' && model.input !== 'video')

  let engines = null
  if (KEY) {
    const res = await fetch(`${API}/engines`, { headers: { Authorization: `Bearer ${KEY}` } })
    if (res.ok) {
      engines = await res.json()
      models = models.filter(model => engines.models[model.id]) // live engines only
    }
  }
  else {
    console.log('(no EROQ_API_KEY: public prices only; engines that are paused right now may still be listed)\n')
  }

  models.sort((a, b) => cheapest(a)[1] - cheapest(b)[1])
  for (const model of models) {
    const pricing = model.video_pricing
    const [resolution, low] = cheapest(model)
    let line = `${model.id.padEnd(20)} ${model.name.padEnd(24)} ${rateList(pricing.credits_per_second)} cr/s`
    // engines that bill sound on top: the plain rate above is the silent clip
    if (pricing.credits_per_second_with_audio) line += ` (with sound: ${rateList(pricing.credits_per_second_with_audio)})`
    line += `   from $${(low * STARTER).toFixed(3)} to $${(low * SCALE).toFixed(3)}/s at ${resolution}`
    line += `   plan: ${model.requires_plan ?? 'any account'}`
    console.log(line)
    if (engines) {
      const id = model.id
      const seconds = engines.seconds[id] ?? {}
      console.log(' '.repeat(21) + [
        engines.privacy[id] === 'private' ? 'eroq\'s own engine, private mode' : 'third-party engine, moderated by its maker',
        `${seconds.min}-${seconds.max} s`,
        engines.startFrame[id] ? 'first frame' : 'no first frame',
        engines.endFrame[id] ? 'last frame' : 'no last frame',
        engines.audio[id] ? 'sound' : 'no sound',
        `aspects ${(engines.aspects[id] ?? []).join(', ')}`,
      ].join('; '))
    }
  }
}

main().catch((error) => {
  console.error(error.message)
  process.exit(1)
})
