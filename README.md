# MKA Football Analytics Platform

> **IMPORTANT NOTICE — EXAMPLE DATA ONLY (NOT REAL)**
> The dataset in `data/` (`example_football_games_NOT_REAL.csv` and `example_football_plays_NOT_REAL.csv`) is **100% synthetic example data** created solely to demonstrate the MKA Football Analytics platform and schema. It does **not** represent real MKA football games, players, or statistics.

## Platform Overview

This repository packages the play-by-play football analytics engine used by MKA Sports Analytics:

- **Efficiency metrics:** Yards per play (YPP), run/pass splits, and average starting field position.
- **Success rate:** Standard down-and-distance thresholds (40% of needed yards on 1st down, 60% on 2nd down, 100% on 3rd/4th down, plus touchdowns and first downs).
- **Explosive play rate:** Runs of 10+ yards and passes of 20+ yards.
- **Situational & ball security:** 3rd/4th down conversion rates and turnover margin.
- **Player production:** Rushing attempts/yards, receiving targets/catches/yards, and touchdowns by jersey number.

## Included Files

- `football_analytics.py` — Standalone analytics runner matching the MKA Football web app.
- `data/example_football_games_NOT_REAL.csv` — 3 synthetic example games (`is_real_data=false`).
- `data/example_football_plays_NOT_REAL.csv` — 240 synthetic example plays (`is_real_data=false`).
- `requirements.txt` — Python dependencies.
- `LICENSE` — MIT License.

## Run

```bash
python -m pip install -r requirements.txt
python football_analytics.py
```
