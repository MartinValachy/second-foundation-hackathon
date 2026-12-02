# Source notes

The project has two kinds of evidence. The [public standings extract](../results/public-standings-observations.csv) preserves Pastikari’s rank and released P&L as captured from the event dashboard. The strategy claims are traceable to commits and reports in the team’s private research archive. The references below give archive holders stable revision and file locators. The public repository contains summaries and aggregate results from those reports.

## T1 — Live strategy decisions

- `8e8735c` and `dbe47eb`, `research/norbert/POLICY.md` record the Kalman incumbent at round 116 and the solar-carry promotion at round 232.
- `c5ad98b` records the 75-day 60 MW directional-model bake-off. `303a4ca`, `b4b123d` and `4e4d268` record the fade-ladder replay, width and bias decisions. `a6b3a62` and `757481e` explicitly mark the mixed ladder and the 180 MW E8 book live. `a6c35d4` is Norbert’s G12 strategy record.
- `3e6b799`, `research/martin/m180_live_market/MVP.md` identifies the incumbent before and after changes to the shape/anchor book. Its late update records the short adaptive-book trial and the anomaly-book revert. `4054cb6` records that the anomaly book initially entered as a shadow.
- [Registry audit](../results/strategy-registry.csv) lists every named factory extracted from the history of `bot/strategies.py` through `c8e08f1`. Live evidence is annotated separately from registered and shadow configurations.

## T2 — Team standings

- [Organiser’s event page](https://quant.hackathon.hiring.second-foundation.eu/) gives the event date and location. The [official standings dashboard](https://hackathon.ana.secfo.dev/) used the [public data feed](https://hackathon.ana.secfo.dev/screen/data). The original local watcher export has SHA-256 `ce6e197f2d8ea6e33887adc60b323567dd2a463126b1628ade30b8300bc0614a`. The public CSV preserves only the observation time, displayed round and Pastikari’s rank and P&L, with the ranked-field count.
- `68cb20f`, `game/research/market_anomalies_c9/REPORT.md`, section on the leaderboard, transcribes sixth place and approximately €492k and €470k at the 11 April and 29 April 2025 simulated checkpoints. The public watcher’s round 132 and 157 observations have settlement cutoffs of 11 May and 5 June 2025 respectively.
- `bf87cfa`, `research/jakub/tournament/RESULTS.md`, opening standings paragraph, records ninth place and €2.652m at simulated 14 May 2028. The tournament probabilities later in that report are model output.
- On 2 December 2026, Martin Valachy reported that Pastikari **held first place for a stretch during the first third** and finished **7th of 21**. The first-place interval has no independently verified start or end in the reviewed archive. The finished dashboard response inspected that day showed round 1411 complete, results published and an empty standings list.

## T3 — Teammate strategy evaluations

- `e8d5339`, `research/jakub/split_book/REPORT.md` records the 491-day intraday-shape comparison. `b262ab6` records the anomaly forward comparison. `bf87cfa`, `research/jakub/tournament/RESULTS.md` compares endgame alternatives by simulated rank.
- `53c2bae` and `1e71c59`, Oliver’s `strategies/oliver/shape_anchor.py` and `FINDINGS.md`, record the anchor release, parity check and 186-day comparison. `9051216` tests width under multiple settlement assumptions.
- `1b65227`, Norbert’s `FINDINGS.md`, records the adaptive supply-function strategy and its archived replay. `62406b5` records the rejected sign-CUSUM and XGBoost variants. `b3d076b` and `7491d8f` contain the early structural and low-parameter strategy reports.
- [Research index](../results/research-archive-index.csv) locates the tracked experiment suites across the four team branches, including recovered references to retired Norbert studies. A suite may contain several model specifications or parameter grids. [Research catalog](research-catalog.md)

## M1 — Spread models

- `83d7eea` contains E2’s revision and morning-state study. `9e7786a` and `ed1813b` record the commodity-only, broad ridge and LightGBM controls. `44e6211`, `strategies/martin/e4_live.py` and the Martin branch findings contain the E4 specification and validation.
- `f1a2364`, `strategies/martin/e5_live.py`, records the E5 implementation. The local research pack’s `eval_template.py` was rerun against the frozen E5 prediction file. It reproduced the **€13,202,396** aggregate at 180 MW and settlement impact 0.03 and a maximum displayed prediction difference of **0.000000 €/MWh**.

## M2 — E6 and E7

- `741c694`, `game/research/c6_e6_db30/REPORT.md`, records the packaged E6 specification and competition replay. The offline pack’s `research/REPORT_FOR_NEON_E6.txt` records the exploratory 21-day bias model and its nested alternative.
- `11e1097` and `6d3d3e7`, `game/research/c7_external_e7/REPORT.md` and `qa_results.json`, record E7’s historical and competition gains and live-input checks. The associated [50 scored historical runs](../results/research-sweep.csv) include both preliminary and repeated configurations.

## M3 — E8 and the 180 MW ladder

- `f5e76e0`, `game/research/e7_nlphys/qa_e8_live.py`, and `3e6b799`, `FINDINGS.md`, record the E8 comparison on 91 competition days. The QA replay used a linear 0.0076 auction approximation and settlement impact 0.03. E5 and E8 used identical sizing and penalties.
- The Martin branch’s `research/martin/m180/REPORT.md` at `3e6b799` covers the first 180 MW ladder. `6b54b83`, `research/martin/m180_regime/REPORT.md`, records the successor’s 568-day re-clear, impact sensitivity and 62-day forward slice. `757481e` confirms integration into the live bot.

## M4 — Late-event research

- `3e6b799`, `research/martin/m180_live_market/MVP.md`, records the forward crowd-overlay replay, rival-centre tests, anomaly recheck and directional endgame prototype. `f1c2c83` locates the overlay’s 129-day forward test. `ac23b57` locates the fair-value proxy. `e7603c9` and `626bfe8` record the attention and MLP controls. `92dfc67` and `3e6b799` record the end-to-end prototype checks and sizing update.
