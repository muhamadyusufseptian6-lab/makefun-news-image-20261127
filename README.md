# The World in One Day — Friday, 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/muhamadyusufseptian6-lab/makefun-news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/muhamadyusufseptian6-lab/makefun-news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

One image that sums up the world's news of **Friday, 27 November 2026** — a
newspaper front page in six panels, drawn entirely in code (Python + PIL, no
photographs). The program (`main.py`, standard library only) copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`; running it twice writes
byte-identical output.

## The six stories

1. **Storm drowns Thanksgiving (USA)** — A nor'easter cuts power to 900,000+
   on the US East Coast, cancels 400+ flights, and postpones the Macy's
   Thanksgiving Day parade — a first in 100 years. *Sources: Reuters, AP,
   The Wall Street Journal, The Times.*
2. **Trump: "Victory at hand" (Middle East)** — President Trump tells US
   troops victory over Iran is near. A Houthi strike on Aramco's Jazan
   refinery kills a worker; 2 Italians die in a drone attack on Kuwait.
   *Sources: Breitbart, Middle East Forum, Global Journal.*
3. **One seat short (New Zealand)** — Final election results: PM Luxon's
   coalition wins 65 of 130 seats, one short of a majority; newcomer
   Opportunity Party (7 seats) is kingmaker. *Source: Reuters.*
4. **19 killed in plane crash (Russia)** — A Russian military transport
   plane crashes in western Siberia; all 19 aboard are killed.
   *Source: The Munich Eye, citing the Russian Defence Ministry.*
5. **900,000 AI chips to China (Tech)** — A US House panel says the Trump
   administration approved nearly 900,000 Nvidia and AMD AI chips for
   Chinese firms in Dec 2025–May 2026. *Source: The Munich Eye / House
   Foreign Affairs Committee disclosure.*
6. **Eagles' 21-point comeback (Sport)** — Philadelphia stun Dallas on
   Thanksgiving, sealed by a 59-yard field goal. In Christchurch, New
   Zealand reach 246/5 on day one of the 2nd Test vs India.
   *Sources: Reuters, MyKhel.*

All six stories happened or were first reported on 27 November 2026, across
regions (North America, Middle East, Europe, Asia-Pacific) and fields
(weather, conflict, politics, disaster, tech, sport). The footer of the
image names the main wire sources; the per-story sources above are the
outlets that first reported each item.

## Verify

```sh
mkdir -p /tmp/out1 /tmp/out2
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png   # identical
```

`entry.png` is 1024×1024, under 1 MiB.

---

Built with [make.fun](https://make.fun) — referral code `515temp1`.
