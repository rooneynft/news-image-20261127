# The World in One Page — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/rooneynft/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/rooneynft/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up Friday 27 November 2026:
**36 stories, 9 regions**, angle D — *Deadlock in Brussels, fire over Kyiv*.

## Angle

- **Lead (Europe, 27 Nov):** the EU summit ends in deadlock — no deal on the
  2028–2034 budget or the €45B Ukraine loan. 24 of 27 back the loan;
  Hungary, Slovakia and Czechia refuse. Leaders return 17–18 December.
- **Ukraine (27 Nov):** Russia hits a Kyiv shopping centre with ballistic
  missiles, 7 hurt; Zelenskyy warns of a new mass strike.
- **North America (27 Nov):** Black Friday — $12.9B online sales forecast.
- **Asia (27 Nov):** China–Japan row deepens over ships near Diaoyu/Senkaku.
- **Africa (26 Nov):** Ebola in DRC crosses 12,000 cases (12,021, 5,904 dead).
- **In Pictures:** Bangkok oil-depot blast (9 hurt), Indonesia gold-mine flood
  (13 dead), cargo ship Med Emre sinks near Ibiza, Venezuela parliament repeals
  the Simon Bolivar law.
- **27 dated briefs** across Africa, Asia, Europe, the Middle East, North
  America, Oceania, South America, the Caribbean and Ukraine.

## Honest dates

Every story is dated to the day it happened, not the day it was reported:
Kyiv strike overnight 26–27 Nov (reported 27 Nov), Ebola crossing 12,000 on
26 Nov, US tariffs on 14 economies on 25 Nov. The Cairo tanker fire (25 Nov)
and the Macy's parade postponement (26 Nov) are yesterday's stories and are
not repeated here.

## How it is built

`render_front.py` (Pillow, DejaVu fonts) draws the 1024×1024 front page:
masthead, a six-number strip, the lead story with a drawn EU scene, four
feature cards with drawn scenes, four "In Pictures" cards, a schematic world
map with six pins, a "When it happened" date strip, 27 dated briefs, and a
footer with sources and a date check. `main.py` copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`. Two runs are byte-identical.

## Entry

- Competition: https://make.fun/bounty/news-image-20261127
- Image: `entry.png` — 1024×1024, RGB, 152,745 bytes (under the 1 MiB limit).
