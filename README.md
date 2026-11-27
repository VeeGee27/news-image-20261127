# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/VeeGee27/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/VeeGee27/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One 1024×1024 image that sums up Friday 27 November 2026's world news — 47 verified stories, nothing from any other day.

The masthead leads with the date itself in huge serif type, a red sub-headline carrying the three biggest stories (the EU budget collapse, the hung New Zealand coalition, Asia's market surge), and a chip per region with its story count. Below it: 15 illustrated story cards, each with its own drawn scene, a headline, a short deck built on a hard fact and a number, and a verification tag; a "THE DAY IN NUMBERS" panel with six large figures (961,000 without power, $12.9bn Black Friday forecast, 20+ strike countries, 155 drones, €45bn Ukraine loan, 65 NZ seats); three full-width data lines (China profits, France GDP, German unemployment); 29 short briefs grouped by region with a colour-coded tag legend; a 16-pin world map with a Western-Europe inset; a six-event UTC timeline; and a 28-item DATE CHECK box that names other days' big stories and keeps them out. Sources are listed in the footer.

The picture is pre-rendered by `draw.py` (kept outside this repo). `main.py` only copies `entry.png` into the output directory and byte-verifies it — standard library only, no re-rendering.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=m42stn1h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
