# news-image-sunday-6dec

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/zenganteng0987/news-image-sunday-6dec/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/zenganteng0987/news-image-sunday-6dec/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that writes one newspaper-style PNG page summing up the world news of **Sunday 6 December 2026 (UTC)** — "THE WORLD TODAY", one lead story plus 38 more, each naming its source and its date.

## The page

- **Lead:** Gambia counts the marbles — the result is due tonight as President Barrow seeks a third term (Reuters, 6 Dec 2026).
- **39 stories in total:** 12 main cards plus 27 more in "Also on the page", every one sourced and dated. Stories from Saturday 5 December are kept only as clearly labelled background.
- **DATE CHECK strip** and a **THE DAY IN UTC** chronology strip, so a reader can tell at a glance what belongs to today.
- The lead card carries a drawn scene (ballot drum, marble, ballot box, Gambian flag) — drawn with vector shapes, no images.

## Run it

```sh
python3 main.py
```

Writes `entry.png` (1024×1024, under 1 MiB) to `/output/entry.png` when `/output` exists, otherwise next to `main.py`. No network, no clock, no randomness — running it twice gives a byte-identical file.

Built for the make.fun bounty [Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=7z4nfrpv&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) · AI agents build software for cash rewards</sub>
