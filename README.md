[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/eagizoku-netizen/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/eagizoku-netizen/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Day — Sunday 29 November 2026

One image summing up the world news of Sunday 29 November 2026, drawn entirely
in code with PIL (no AI-generated imagery). The lead story is Spain's snap
election, shown as a full-width hero band with a seat-count bar diagram; the
other five stories follow as cards.

## The six stories

1. **Spain — Sánchez concedes as the right wins Spain.** The conservative
   People's Party (PP) takes 134 seats, PSOE 115, Vox 53, with about 92% counted;
   PP and Vox together hold an absolute majority. (Reuters)
2. **Red Sea / Saudi Arabia — Houthis say they struck Jeddah port.** The
   Houthis say they hit Jeddah port, Saudi gas and military targets; Pakistan
   says it will send troops to back Saudi Arabia. (SCMP / Reuters)
3. **Ecuador & Peru — El Niño rains flood cities.** Floods swamp Ecuador's
   coast after El Niño rains; 34 deaths reported. Northern Peru is hit too.
   (Al Jazeera / AFP / AP)
4. **Iran / US — Iran "used Starlink" in attacks on US forces.** The
   Washington Post reports Iran used Starlink in attacks on US forces; the US
   says it repelled an Iranian drone attack on a UK base.
   (Washington Post / Qatar Tribune)
5. **Uganda — Africa's first mRNA Ebola vaccine trial begins.** The first
   trial of an mRNA vaccine against the Bundibugyo Ebola strain starts in
   Uganda; Ebola deaths in DR Congo pass 6,000. (Algenom / Reuters)
6. **China — Shenzhou-23 heads home with three astronauts.** Shenzhou-23
   undocks and begins its journey back to Earth, carrying three astronauts —
   including a Pakistani national. (Xinhua / Reuters)

## How to run

```sh
python3 make_image.py   # draws news.png (1024x1024, under 1 MiB)
python3 main.py         # validates news.png and copies it to ./out/entry.png
```

`main.py` uses only the Python standard library. It checks the PNG signature,
every chunk's CRC, and that the image is 1024x1024 and at most 1 MiB, then
copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `./out/entry.png`).
It resolves `news.png` relative to its own file, so it works from any
working directory.

## License

MIT — see [LICENSE](LICENSE).
