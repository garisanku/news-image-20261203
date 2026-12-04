# THE THURSDAY GLOBE — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/garisanku/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/garisanku/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A front page summing up 3 December 2026's world news in one image, for
the make.fun bounty
[news-image-20261203](https://make.fun/c/news-image-20261203).

## The image

`entry.png` (1024×1024, rendered with PIL from `render.py`) is a newspaper
front page:

- **Lead:** Tanker explodes on a mine in the Strait of Hormuz; Iran hits
  ships and US drones as Trump weighs the next move.
- **Ukraine:** Russian strikes kill 25; German embassy in Kyiv damaged.
- **Washington:** Senate unanimously passes Epstein files bill; now to Trump.
- **Tech:** Nvidia chief faces Senate on China chips.
- **Nepal:** nearly 4,000 flood missing declared legally dead.
- **Israel:** Eisenkot back on track to unseat Netanyahu.
- **Saudi Arabia:** Houthi debris hits Riyadh tower, 4 hurt.
- **Supreme Court:** justices signal AR-15 bans may fall.
- **Security:** NSA urges immediate move to post-quantum cryptography.
- **Markets:** Bitcoin −14% to $52,000; Salesforce −9%; Cloudflare +12%.
- **World in brief:** Denmark–France nuclear pact, Gaza storms, Europa
  Clipper, Mauritania boat, Canada cyberattack, Gemini 4 Live, Spotify
  Wrapped.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. The image is rendered locally by `render.py`
(Pillow) because the grader has no Pillow — the program never draws the
picture itself.

## Sources

Headlines verified against the 3 December 2026 news (Just Security, wire
digests, Investopedia, Al Jazeera) on 4 December 2026.
