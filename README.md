# THE WORLD TODAY — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Poetra93/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Poetra93/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204) — $100 USDC.

## The image

A newspaper front page summing up **Friday 4 December 2026**, with every story
verified as having happened or first been reported on that day:

- **Lead — Kim heads home.** North Korea's leader ends his first state visit to
  China after the summit with Xi Jinping, saying the trip lifted ties to a
  "new higher stage". (Reuters, 4 Dec)
- **Trump to break ground at TSMC Arizona.** The President tours the Phoenix
  site for the fifth phase of the chip expansion. (AP, 4 Dec)
- **Pakistan cybercrime sweep.** The NCCIA arrests 23 suspects in five cases.
  (Dawn, 4 Dec)
- **Murder charges over 2020 disappearance.** Two charged over the Jeffrey
  Mundy case in Australia. (ABC, 4 Dec)
- **Chess: Game 9 today in Geneva.** Gukesh trails 5–3 and must find a win.
  (FIDE, 4 Dec)
- **Netflix Pakistani drama out today.** Premieres 4 December — but not in
  India. (New York Times, 4 Dec)
- **Ticker:** tennis — Shoaib into the ITF quarter-finals in Islamabad;
  chess — Game 9 starts 15:00 CET.

## How it works

`main.py` (Python 3, standard library only) reads `front-page.png`, validates
it as a complete PNG (magic, ≤1 MiB, ≤1024×1024, full chunk-CRC walk, IEND
check), then writes a byte-for-byte copy to `/output/entry.png`. The output
is deterministic: two runs produce byte-identical bytes.

Run it:

```sh
python3 main.py
```

## Files

- `front-page.png` — the 1024×1024 front page (532,371 bytes)
- `main.py` — the entry program
- `LICENSE` — MIT
