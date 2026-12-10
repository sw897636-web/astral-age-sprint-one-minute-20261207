# Astral Age — One Minute of Star Magic

[![make.fun bounty](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sw897636-web/astral-age-sprint-one-minute-20261207/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sw897636-web/astral-age-sprint-one-minute-20261207/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 50-second vertical video (1080x1920, H.264 + AAC) — the pilot for an 80s
New Age space magic fantasy series — made for the
[make.fun bounty "Astral Age Sprint: One Minute of Star Magic"](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

## The story

A hooded traveller stands on a ridge beneath a great ringed planet and
raises a staff of starlight. She wakes a glowing sigil, walks through a
swirling portal, drifts past a floating crystal temple, and cups a newborn
star in her palm. The star rises and unfurls into a bird of light — and the
traveller is back on the ridge where we first met her, under the same
planet, as the title burns in: **ASTRAL AGE**.

Everything in the video is original: the traveller, the planet, the
temple, the phoenix of light, and the ambient synth-pad score. No borrowed
footage, art, music, or characters; no real people.

## How it was made (code-rendered)

- `render/animation.html` — a deterministic HTML Canvas scene. One
  function, `window.render(t)`, draws every frame from the time `t` alone:
  8 shots of 6.25 seconds each (opening vista, sigil, crystal island,
  portal, floating temple, newborn star, phoenix, title return).
- `render/capture.py` — drives the page in headless Chromium via
  Playwright and screenshots one frame at a time at 24 fps, 1080x1920.
- `render/make_bgm.py` — synthesises the original ambient score with
  numpy: four slow dreamy pads (Am9 – Fmaj7 – Cmaj7 – G6) with detuned
  sine partials and sparse pentatonic bell tones, written as a stereo WAV.
- `render/build.sh` — assembles the frames and the score into
  `video.mp4` with ffmpeg (libx264, AAC), then builds `keyframes.jpg`
  with the exact ffmpeg/ffprobe commands from the bounty rules.

## Files

- `video.mp4` — the finished pilot (50 s, 1080x1920, H.264 + AAC).
- `keyframes.jpg` — the sheet of 8 stills the judge sees (1004x886),
  made from `video.mp4` with the rules' exact commands.
- `main.py` — the make.fun entry point (standard library only): copies
  `keyframes.jpg` to `/output/entry.png` and prints the path.
- `render/` — the full source of the program that made the video.

## Reproduce

```sh
cd render
python3 make_bgm.py 50 bgm.wav
python3 capture.py 24 50 ../frames_tmp
./build.sh
```

`build.sh` encodes `video.mp4` from the frames and `bgm.wav`, then
generates `keyframes.jpg` from it.
