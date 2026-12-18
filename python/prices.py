#!/usr/bin/env python3
"""List eroq's video engines with their live price per second. Free: GET calls only, nothing is charged.

    python prices.py                     # public price list, no key needed
    EROQ_API_KEY=eroq_sk_... python prices.py   # adds private mode, length, frames and sound per engine

GET /v1/models (public) gives the credits per second by resolution; GET /v1/engines (with a key)
says what each engine takes and whether it is live right now. Engines whose privacy is `private`
are eroq's own (eroq Motion One, eroq Motion Phone): uncensored under a written policy, and the
only ones that take `private: true`. The others are named third-party engines, moderated by their makers.

Dollars: credits cost $9.99 for 1,000 (Starter pack) to $99.99 for 12,000 (Scale pack).
Docs: https://eroq.ai/docs/models  ·  https://eroq.ai/docs/engines
"""

import os

import requests

API = os.environ.get("EROQ_API_URL", "https://eroq.ai").rstrip("/") + "/v1"
STARTER, SCALE = 9.99 / 1000, 99.99 / 12000


def main() -> None:
    models = [m for m in requests.get(f"{API}/models", timeout=30).json()["data"]
              if m.get("kind") == "video" and m.get("input") != "video"]  # clip editors take a video in: left out

    engines = None
    key = os.environ.get("EROQ_API_KEY")
    if key:
        res = requests.get(f"{API}/engines", headers={"Authorization": f"Bearer {key}"}, timeout=30)
        if res.ok:
            engines = res.json()
            models = [m for m in models if engines["models"].get(m["id"])]  # live engines only
    else:
        print("(no EROQ_API_KEY: public prices only; engines that are paused right now may still be listed)\n")

    def cheapest(model: dict) -> tuple[str, int]:
        rates = model["video_pricing"]["credits_per_second"]
        resolution = min(rates, key=rates.get)
        return resolution, rates[resolution]

    for model in sorted(models, key=lambda m: cheapest(m)[1]):
        rates = model["video_pricing"]["credits_per_second"]
        resolution, low = cheapest(model)
        line = f"{model['id']:<20} {model['name']:<24} " + " · ".join(f"{r} {c}" for r, c in rates.items()) + " cr/s"
        with_audio = model["video_pricing"].get("credits_per_second_with_audio")
        if with_audio:  # engines that bill sound on top: the plain rate above is the silent clip
            line += " (with sound: " + " · ".join(f"{r} {c}" for r, c in with_audio.items()) + ")"
        line += f"   from ${low * STARTER:.3f} to ${low * SCALE:.3f}/s at {resolution}"
        line += f"   plan: {model.get('requires_plan') or 'any account'}"
        print(line)
        if engines:
            mid = model["id"]
            seconds = engines["seconds"].get(mid, {})
            facts = [
                "eroq's own engine, private mode" if engines["privacy"].get(mid) == "private" else "third-party engine, moderated by its maker",
                f"{seconds.get('min')}-{seconds.get('max')} s",
                "first frame" if engines["startFrame"].get(mid) else "no first frame",
                "last frame" if engines["endFrame"].get(mid) else "no last frame",
                "sound" if engines["audio"].get(mid) else "no sound",
                "aspects " + ", ".join(engines["aspects"].get(mid, [])),
            ]
            print(" " * 21 + "; ".join(facts))


if __name__ == "__main__":
    main()
