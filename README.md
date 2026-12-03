# 3 December 2026 — The World in One Image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/bukler/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/bukler/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty
[“Sum up 3 December’s world news in one image”](https://make.fun/bounty/news-image-20261203)
($100, 50 places paid).

## What it is

A single 1024×1024 PNG (`entry.png`) that sums up the world news of
Thursday 3 December 2026: **32 verified stories across 10 regions**
(North America, Latin America, Western Europe, Eastern Europe,
Middle East, Africa, South Asia, East Asia, Southeast Asia, Oceania),
each shown as one short line under its region heading, plus a UTC
timeline strip along the bottom and a date-checked panel.

Every story on the image is dated **3 December 2026**. Nothing from
2 December or earlier is included — the Dec 1 Hormuz tanker incident,
the Dec 2 Kyiv strikes, the UAE quitting the Sudan Quad and other
Dec 1–2 events that dominated Dec 3 coverage were deliberately left
out. Six items from the research notes were dropped as single-sourced
or unconfirmed (US Strategic Petroleum Reserve level, Bolivia army
deployment, UN Lebanon probe, Kabila-led rebel advance, Rawatbhata
reactor criticality, Meta renting Google AI chips).

## How to run

```sh
python3 main.py        # writes /output/entry.png
```

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` byte-for-byte to `/output/entry.png`, so two runs
produce identical bytes. `render.py` (stdlib + Pillow) regenerates
`entry.png` from the story list embedded in it, deterministically.

## Sources

Reuters, AP, Agence Europe, EFE, Anadolu Ajansı, FIBA, The Neuron,
US Senate Banking Committee, and national outlets — see the
date-checked panel at the foot of the image.
