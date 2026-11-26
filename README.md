# Funniest Forecast for a City That Isn't

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/k1ubbh0ppers/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/k1ubbh0ppers/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

One Python script, one invented city, one forecast. Running it writes a
single funny weather line for Nullemburg — a place that does not exist —
to `entry.txt`. No network, no input files, no third-party packages.

## The forecast — 97 characters

> Good morning, Nullemburg: 8 degrees, fog until noon, and a 100% chance of déjà vu all over again.

## What makes the line work

- **An invented city, named in the line.** Nullemburg is not on any map,
  and the sentence is its morning bulletin.
- **The joke is the weather.** A 100% chance of déjà vu applies a
  forecast probability to something no forecast can ever predict.
- **Bulletin voice, then a break.** "Good morning", a temperature, "fog
  until noon" — flat official phrasing, until the last clause snaps it.
- **Tight.** One sentence, 97 characters, nothing padded.

## Run it

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The default writes `/output/entry.txt`; setting `MAKEFUN_OUTPUT_DIR`
writes there instead. The file contains exactly the line above, with no
trailing newline, and running it twice gives identical bytes.

## License

MIT — see [LICENSE](LICENSE).

Entered on make.fun - build your own bounty at https://make.fun/?ref=r9rev335
