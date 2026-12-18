#!/usr/bin/env python3
"""Text-to-video and image-to-video with eroq's own uncensored engines: start a clip, poll it, save the MP4.

    export EROQ_API_KEY=eroq_sk_...
    python video.py "a motorcyclist rides toward the camera on a desert road at noon, low tracking shot"
    python video.py "she turns and walks into the storm, hair whipping, thunder" --image first-frame.jpg
    python video.py "the door swings open on an empty corridor" --image start.jpg --end-image end.jpg --seconds 8
    python video.py "two friends dance on a rooftop, filmed on a phone" --model eroq-motion-phone
    python video.py "a lighthouse keeper at night, rain on the glass" --private
    python video.py "a lighthouse keeper at night, rain on the glass" --resolution 768p --seconds 10 --dry-run

Engines: eroq-motion-one (default; 480p, 768p, 1080p, 2K; 16:9, 9:16, 1:1, 4:3, 3:4) and
eroq-motion-phone (vertical 9:16 clips that look filmed on a phone; 768p, 1080p, 2K).
Both render 5 to 15 seconds with sound, from a prompt, a first frame, or a first and a last frame,
under eroq's written policy instead of a model filter, and both take `private: true`.
Any other video id from GET /v1/models works too; named third-party engines keep their makers' filters.

--dry-run reads the public price list (GET /v1/models, no key) and prints what the clip would cost,
without starting it. Without --dry-run the POST charges at submit; a render that fails refunds itself.

Video is asynchronous: POST /v1/videos/generations answers 202 with a job id,
then GET /v1/videos/generations/{id} (free) walks processing -> succeeded | failed.

Private mode (--private): the clip is not saved to your library; it comes back through a
temporary link whose file is deleted 30 minutes after upload, so this script downloads it at once.

Docs: https://eroq.ai/docs/video  ·  https://eroq.ai/docs/video-status  ·  https://eroq.ai/legal/aup
"""

import argparse
import base64
import math
import mimetypes
import os
import sys
import time

import requests

API = os.environ.get("EROQ_API_URL", "https://eroq.ai").rstrip("/") + "/v1"
EXTENSIONS = {"video/mp4": ".mp4", "video/webm": ".webm"}
# Credit packs, in US dollars per credit: Starter ($9.99 for 1,000) and Scale ($99.99 for 12,000).
STARTER, SCALE = 9.99 / 1000, 99.99 / 12000


def picture(value: str | None) -> str | None:
    """A picture for the API: an https URL as is, a local file as a base64 data URI."""
    if not value or value.startswith(("http://", "https://", "data:")):
        return value
    kind = mimetypes.guess_type(value)[0] or "image/jpeg"
    with open(value, "rb") as handle:
        return f"data:{kind};base64,{base64.b64encode(handle.read()).decode()}"


def estimate(args: argparse.Namespace, frames: int) -> None:
    """Print the clip's price from the public price list. Charges nothing."""
    models = requests.get(f"{API}/models", timeout=30).json()["data"]
    entry = next((m for m in models if m["id"] == args.model), None)
    if not entry or "video_pricing" not in entry:
        sys.exit(f"{args.model} is not a video model in GET /v1/models")
    pricing = entry["video_pricing"]
    rates = pricing["credits_per_second"]
    resolution = args.resolution if args.resolution in rates else pricing["default_resolution"]
    rate = rates[resolution]
    if args.audio:
        rate = pricing.get("credits_per_second_with_audio", {}).get(resolution, rate)
    factor = pricing.get("aspect_multiplier", {}).get(args.aspect, 1)
    credits = math.ceil(rate * factor * args.seconds) + pricing.get("credits_per_frame_picture", 0) * frames
    print(f"{entry['name']}, {args.seconds}s at {resolution}: about {credits} credits "
          f"(${credits * STARTER:.2f} at the Starter pack, ${credits * SCALE:.2f} at the Scale pack)")
    if entry.get("requires_plan"):
        print(f"needs the {entry['requires_plan']} plan or above")
    print("estimate only: the engine snaps the length to its grid and your plan caps it; "
          "the POST answer's usage.credits_spent is the exact charge")


def client() -> requests.Session:
    key = os.environ.get("EROQ_API_KEY")
    if not key:
        sys.exit("Set EROQ_API_KEY first (create a key at https://eroq.ai/dashboard/keys).")
    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {key}"
    return session


def call(session: requests.Session, method: str, path: str, **kwargs) -> dict:
    """One API call. Waits out a 429 (Retry-After) and stops on an error answer."""
    while True:
        res = session.request(method, API + path, timeout=120, **kwargs)
        if res.status_code == 429:
            wait = float(res.headers.get("Retry-After", "10"))
            print(f"rate limited, retrying in {wait:g}s", file=sys.stderr)
            time.sleep(wait)
            continue
        body = res.json()
        if res.status_code >= 400:
            error = body.get("error", {})
            sys.exit(f"HTTP {res.status_code} {error.get('code')}: {error.get('message')}")
        return body


def wait_for(session: requests.Session, job_id: str, every: float = 5, timeout: float = 1800) -> dict:
    """Poll the job until it lands; returns the final job."""
    deadline = time.monotonic() + timeout
    last_phase = None
    while time.monotonic() < deadline:
        job = call(session, "GET", f"/videos/generations/{job_id}")
        if job["status"] in ("succeeded", "failed"):
            return job
        if job.get("phase") != last_phase:
            last_phase = job.get("phase")
            print(f"{job_id}: {last_phase or job['status']}")
        time.sleep(every)
    sys.exit(f"{job_id}: still processing after {timeout:.0f}s - poll it again later (job ids live 24 hours)")


def download(url: str, path: str) -> None:
    with requests.get(url, stream=True, timeout=300) as res:
        res.raise_for_status()
        with open(path, "wb") as out:
            for chunk in res.iter_content(chunk_size=1 << 20):
                out.write(chunk)


def main() -> None:
    parser = argparse.ArgumentParser(description="Text-to-video and image-to-video with eroq Motion One or eroq Motion Phone.")
    parser.add_argument("prompt", help="the shot: subject, motion, camera, sound; with --image, only what happens")
    parser.add_argument("--model", default="eroq-motion-one", help="eroq-motion-one (default), eroq-motion-phone, or any video id from GET /v1/models")
    parser.add_argument("--seconds", type=int, default=5, help="5 to 15 on eroq's own engines; 10 at most without a plan")
    parser.add_argument("--resolution", help="eroq-motion-one: 480p (default here), 768p, 1080p, 2K; eroq-motion-phone: 768p (default), 1080p, 2K")
    parser.add_argument("--aspect", default="9:16", choices=["16:9", "9:16", "1:1", "4:3", "3:4", "21:9", "retain"],
                        help="retain = follow the first frame's own ratio; eroq-motion-phone is always 9:16")
    parser.add_argument("--image", help="first frame (image-to-video): an https URL or a local file")
    parser.add_argument("--end-image", help="last frame: the clip travels from --image to this picture")
    parser.add_argument("--no-audio", dest="audio", action="store_false", help="ask for a silent clip (eroq's own engines always render sound)")
    parser.add_argument("--private", action="store_true", help="private mode: not saved to your library; the file is deleted 30 minutes after upload")
    parser.add_argument("--engine-check", action="store_true", help="on a named third-party engine, answer 409 engine_filtered before any charge when it is expected to refuse")
    parser.add_argument("--dry-run", action="store_true", help="print the price from GET /v1/models and stop; charges nothing, needs no key")
    parser.add_argument("--out", default="clip", help="output file name, without extension")
    args = parser.parse_args()

    if args.resolution is None and args.model == "eroq-motion-one":
        args.resolution = "480p"  # the cheapest tier; leave it out elsewhere and the engine's default applies

    if args.dry_run:
        estimate(args, frames=int(bool(args.image)) + int(bool(args.end_image)))
        return

    body = {"model": args.model, "prompt": args.prompt, "seconds": args.seconds, "aspect": args.aspect}
    if args.resolution:
        body["resolution"] = args.resolution
    if args.image:
        body["references"] = [picture(args.image)]  # the first picture IS the first frame
    if args.end_image:
        body["end_reference"] = picture(args.end_image)
    if not args.audio:
        body["audio"] = False
    if args.private:
        body["private"] = True
    if args.engine_check:
        body["engine_check"] = True

    session = client()
    started = call(session, "POST", "/videos/generations", json=body)
    usage = started.get("usage", {})
    print(f"{started['model']}, {started.get('duration')}: {usage.get('credits_spent')} credits spent, "
          f"{usage.get('credits_remaining')} left - job {started['id']}")

    job = wait_for(session, started["id"])
    if job["status"] == "failed":
        error = job.get("error", {})
        sys.exit(f"failed ({error.get('code')}): {error.get('message')} - credits refunded")

    if not job.get("data"):
        sys.exit("succeeded, but the file is no longer served (a private clip is deleted 30 minutes after upload)")
    item = job["data"][0]
    if item.get("deletes_in_seconds") is not None:
        print(f"private clip: its file is deleted in {item['deletes_in_seconds']}s, downloading now")
    path = args.out + EXTENSIONS.get(item.get("content_type", ""), ".mp4")
    download(item["url"], path)
    print(f"saved {path} (rendered in {job.get('generation_ms', 0) / 1000:.0f}s)")
    if item.get("library_id"):
        print(f"in your library as {item['library_id']}")


if __name__ == "__main__":
    main()
