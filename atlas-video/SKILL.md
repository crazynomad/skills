---
name: atlas-video
description: Generate text-to-video clips through Atlas Cloud with one billable submission, bounded status polling, and local MP4 download. Use when the user explicitly chooses Atlas Cloud or provides ATLASCLOUD_API_KEY.
version: 0.1.0
---

# atlas-video

Generate a video through Atlas Cloud without changing the existing Google Flow subscription workflow.
This is an opt-in API route and requires `ATLASCLOUD_API_KEY`.

## When to use

- The user explicitly asks to generate video with Atlas Cloud.
- A project needs a direct API workflow instead of browser automation.
- The user accepts that the selected Atlas model is billed per generation.

For Google Flow subscription credits, continue using `flow-media` instead.

## Usage

```bash
export ATLASCLOUD_API_KEY="..."
python3 scripts/atlas_video.py \
  "A paper boat glides across a rain puddle, cinematic tracking shot" \
  --duration 4 \
  --resolution 480p \
  --ratio 16:9 \
  --output ./out/paper-boat.mp4
```

The default model is `bytedance/seedance-2.0-mini/text-to-video`. Override it with
`--model` or `ATLASCLOUD_VIDEO_MODEL` only after checking the live model schema.

## Cost safety

- The generation POST is sent exactly once and is never retried.
- Only prediction GET requests use bounded retries.
- A failed or timed-out submission must be reported; do not automatically submit again.

## Output

The script waits for a terminal prediction state, downloads the first output URL, validates
the MP4 signature, and prints the saved path.
