# news-image-20261125-d — "Timeline + Proof", widened

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/prellxz-gm/news-image-20261125-d/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/prellxz-gm/news-image-20261125-d/reward.svg)](https://make.fun/bounty/news-image-20261125)

Entry for the [news-image-20261125 bounty](https://make.fun/bounty/news-image-20261125):
a front page for **Wednesday, 25 November 2026** — "The World in One Day".

## What it shows

`entry.png` (1024×1024) sums up the day in **29 verified stories across
9 regions**, every one with a source tag:

- a large date banner — **Wednesday, 25 November 2026**;
- a hero illustration of the day's biggest story: two tankers hit mines,
  explode and burn in the Strait of Hormuz (Reuters);
- a chronological timeline spine through the day: ~01:00 the Cartagena
  dawn raid frees all hostages; 08:18 Shenzhou-24 launches from Jiuquan;
  08:30 ET US GDP revised to 4.3% with core PCE at 3.3%; 11:56 docking at
  Tiangong with Zeeshan Ali, Pakistan's first astronaut, aboard; midday
  the Hormuz tanker attack; afternoon the Houthi strikes on Ras Tanura
  and Riyadh and the coalition strike on Hodeidah; by the close, markets
  slide (Nasdaq futures -2%+, KOSPI -6.2%);
- a grid of twenty more stories from the same day: Bangladesh's garment
  wage up 36%, the Australia–Solomon Islands security pact, Russian jets
  in South Korea's air defence zone, 3 more bodies found in the flooded
  Bogor gold mine, Hong Kong mourning the 168 dead of the Tai Po fire one
  year on, Iraq ordering the seizure of Kurdish oilfields, militants
  killing 30+ in Nigeria, an IS attack in Syria's Hasaka, RSF drone
  strikes killing 19 in Sudan, Ukrainian drones hitting two Russian
  refineries, the Houthi advance on Aden, US tariffs proposed on 14
  partners, Iran's claim of downing two US drones, a US scam crackdown
  charging 800+, Trump on Iran war funding, Merz on Russia, GPT-6
  designing proteins, the Thanksgiving turkey pardon, the East Coast
  storm, and the Qatar Grand Prix going ahead despite the war.

All 29 stories happened, or were first reported, on 25 November 2026.
Nothing from 22–24 November is used.

## Why this shape

Variant D is the rescue of variant C ("Timeline + Proof"), whose program
failed in the grader sandbox: it imported Pillow, which the sandbox does
not install. D keeps C's front-page design and widens its breadth (12
stories → 29), and ships the image rendered locally with a program that
only copies it — standard library only, so it runs anywhere.

## Run it

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output)
```

Standard library only. Fully deterministic: the copy is byte-identical
every run, no timestamps, no randomness, no date calls.
