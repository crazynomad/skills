#!/usr/bin/env python3
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


DEFAULT_API_BASE = "https://api.atlascloud.ai/api/v1"
DEFAULT_MODEL = "bytedance/seedance-2.0-mini/text-to-video"
SUCCESS_STATUSES = {"completed", "succeeded", "success"}
FAILURE_STATUSES = {"failed", "canceled", "cancelled"}
USER_AGENT = "greentrain-atlas-video/0.1"


def read_json(request: urllib.request.Request, timeout: float, label: str) -> dict:
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{label} failed ({exc.code}): {detail}") from exc

    if payload.get("code") not in (None, 200):
        raise RuntimeError(f"{label} failed: {payload.get('message') or payload}")
    return payload


def generate_video(
    api_key: str,
    prompt: str,
    model: str,
    duration: int,
    resolution: str,
    ratio: str,
    generate_audio: bool,
    api_base: str = DEFAULT_API_BASE,
    poll_interval: float = 5,
    timeout: float = 600,
) -> str:
    api_base = api_base.rstrip("/")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": USER_AGENT,
    }
    body = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "duration": duration,
            "resolution": resolution,
            "ratio": ratio,
            "generate_audio": generate_audio,
        }
    ).encode("utf-8")
    submit_request = urllib.request.Request(
        f"{api_base}/model/generateVideo",
        method="POST",
        headers=headers,
        data=body,
    )

    # Generation POSTs are billable and intentionally never retried.
    submission = read_json(submit_request, timeout=300, label="Atlas video submission")
    prediction_id = (submission.get("data") or {}).get("id")
    if not prediction_id:
        raise RuntimeError("Atlas video submission did not return data.id")

    poll_url = f"{api_base}/model/prediction/{urllib.parse.quote(prediction_id, safe='')}"
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        prediction = None
        last_error = None
        for attempt in range(3):
            poll_request = urllib.request.Request(poll_url, headers=headers)
            try:
                prediction = read_json(poll_request, timeout=30, label="Atlas prediction poll")
                break
            except (RuntimeError, urllib.error.URLError) as exc:
                last_error = exc
                if attempt < 2:
                    time.sleep(2**attempt)
        if prediction is None:
            raise RuntimeError("Atlas prediction poll failed after 3 attempts") from last_error

        data = prediction.get("data") or {}
        status = str(data.get("status") or "").lower()
        if status in SUCCESS_STATUSES:
            outputs = data.get("outputs") or []
            if not outputs:
                raise RuntimeError("Atlas prediction completed without an output URL")
            return outputs[0]
        if status in FAILURE_STATUSES:
            reason = data.get("error") or data.get("message") or status
            raise RuntimeError(f"Atlas video generation failed: {reason}")

        time.sleep(poll_interval)

    raise RuntimeError(f"Timed out waiting for Atlas prediction {prediction_id}")


def download_video(url: str, output: Path) -> None:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            data = response.read()
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Failed to download Atlas video: {exc}") from exc

    if len(data) < 12 or data[4:8] != b"ftyp":
        raise RuntimeError("Downloaded Atlas output is not a valid MP4 file")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a video with Atlas Cloud.")
    parser.add_argument("prompt", help="Text prompt for the video")
    parser.add_argument("--model", default=os.environ.get("ATLASCLOUD_VIDEO_MODEL", DEFAULT_MODEL))
    parser.add_argument("--duration", type=int, choices=range(4, 16), default=5)
    parser.add_argument(
        "--resolution",
        choices=("480p", "720p", "720p-SR", "1080p-SR", "1440p-SR"),
        default="720p",
    )
    parser.add_argument(
        "--ratio",
        choices=("16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive"),
        default="16:9",
    )
    parser.add_argument("--no-audio", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("atlas-video.mp4"))
    parser.add_argument("--poll-interval", type=float, default=5)
    parser.add_argument("--timeout", type=float, default=600)
    args = parser.parse_args()

    api_key = os.environ.get("ATLASCLOUD_API_KEY", "").strip()
    if not api_key:
        print("Missing ATLASCLOUD_API_KEY", file=sys.stderr)
        return 2

    output_url = generate_video(
        api_key=api_key,
        prompt=args.prompt,
        model=args.model,
        duration=args.duration,
        resolution=args.resolution,
        ratio=args.ratio,
        generate_audio=not args.no_audio,
        api_base=os.environ.get("ATLASCLOUD_API_BASE_URL", DEFAULT_API_BASE),
        poll_interval=args.poll_interval,
        timeout=args.timeout,
    )
    download_video(output_url, args.output)
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
