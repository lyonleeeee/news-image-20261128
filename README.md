# The World in One Day — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/lyonleeeee/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/lyonleeeee/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

An entry for the [make.fun](https://make.fun/?ref=msgjqgjb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) news-image competition of 28 November 2026: one 1024×1024 picture that sums up that single day's world news.

## What the picture holds

- **36 stories, 14 regions, 14 fields** — 12 lead stories, each with its own small scene drawn in code (a drone swarm, a ballot box, a parliament building, a seismograph, a schoolhouse blast cloud, a paused ballot box, a protest crowd, parade balloons, a football, a lab flask, a gavel, eight flags), plus 24 one-line briefs.
- **Date discipline.** Every story happened, or was first reported, on Saturday 28 November 2026 by the local time where it happened — not by Beijing or UTC conversion. The red **DATE CHECK** strip at the foot names what was deliberately left out as earlier days' news — New Zealand's hung parliament, the Canary boat rescue, Mashaba's election as Joburg mayor, Spain's campaign close, Wall Street's Black Friday rally, the UN hunger report, Canada's Bill 21 ruling, the Cloud One hack report, the Karachi toll, the DWP outage and the Steelers' win (all Friday 27 Nov), plus the Thanksgiving nor'easter, the postponed Macy's parade (26 Nov) and the Cairo tanker fire (25 Nov).
- **Trust labels.** Each story carries its sources and a confidence badge — CONFIRMED (two or more outlets), OFFICIAL (on the record), REPORTED (one outlet), CLAIM (one side's word) — with the legend printed on the page. Spain's reflection day is badged REPORTED, not CONFIRMED, because its sources are small outlets rather than Reuters or AP.
- **The day's biggest stories** lead the page: Russia downs a near-record 1,246 Ukrainian drones overnight into Saturday, Taiwan votes as the DPP doubles to 10 mayoral seats and the nuclear referendum passes, and the conservatives wipe out Labor in Victoria's state election.

## How the image is made

`draw.py` draws the whole broadsheet with Pillow — flat vector shapes and DejaVu type, no photographs and no generated imagery. It writes `entry.png` (1024×1024, under 1 MiB). The entry program, `main.py`, is a small standard-library script: it base64-decodes the embedded image and writes the exact bytes to `entry.png` in the output directory, after checking the PNG magic bytes. Running it twice produces identical bytes.

## Run it

```sh
python3 draw.py            # redraw the image from scratch
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

| File | What it is |
| --- | --- |
| `draw.py` | The program that draws the broadsheet in code |
| `entry.png.b64` | The finished image, base64-encoded for delivery |
| `main.py` | The entrypoint: decodes the image into the output directory |
| `README.md` | This file |
| `LICENSE` | MIT |
| `.makefun/owner.json` | Wallet claim for the entry |

<sub>Entered on [make.fun](https://make.fun/?ref=msgjqgjb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
