# Team Pastikari’s competition results

Pastikari held **first place for a stretch during the first third** of the Day-Ahead Game and finished **7th of 21**, as reported by team member Martin Valachy. The archived checkpoints give public-feed and team-report observations at specific times. The exact first-place interval and final P&L are unavailable in the reviewed evidence.

![Competition overview with the team-reported first-place stretch and seventh-place finish, plus five archived standings checkpoints](../results/competition-standings-overview.png)

## Standings evidence

| Observation | Pastikari | Released competition P&L | Evidence |
| --- | ---: | ---: | --- |
| During the first third | **1st for a stretch** | Unverified | Team member account. The start and end of the interval are unavailable. [T2](source-notes.md#t2--team-standings) |
| Through simulated 11 Apr 2025 | 6th | ≈€492k | Earlier standings transcribed in Martin’s competition report. [T2](source-notes.md#t2--team-standings) |
| Through simulated 29 Apr 2025 | 6th | ≈€470k | Same competition report. [T2](source-notes.md#t2--team-standings) |
| 28 Nov 2026, 21:40:29 UTC · screen round 132 | 4th of 21 | €503,277.37 | Official public feed capture, labelled “Results so far”. [CSV](../results/public-standings-observations.csv) |
| 28 Nov 2026, 22:05:20 UTC · screen round 157 | 5th of 21 | €687,938.54 | Latest observation in the local public standings capture. [CSV](../results/public-standings-observations.csv) |
| Through simulated 14 May 2028 | 9th | ≈€2.652m | Intra-event standings recorded in Jakub’s tournament report. The public-feed capture ends earlier. [T2](source-notes.md#t2--team-standings) |
| Final · event ended 29 Nov 2026 at 07:00 UTC | **7th of 21** | Unverified | Team member confirmation. The reviewed post-event dashboard returned an empty team standings list. [T2](source-notes.md#t2--team-standings) |

### Public leaderboard capture, rounds 132–157

![Pastikari's provisional rank and released P&L across the 26 captured public snapshots](../results/public-standings.png)

The CSV is a team-only extract of 26 observations from a local watcher of the [official public feed](https://hackathon.ana.secfo.dev/screen/data). Rank counts teams that had a displayed position. Screen round is the round shown at the time of observation, and the score had its own settlement-release cutoff. An organiser-issued final standings record would independently substantiate the team-reported finish.

## How the team’s strategies performed

| Book or signal | Measured result | Evaluation and source |
| --- | --- | --- |
| Kalman with solar carry | **+€1.7k/day** at 60 MW and **+€2.8k/day** at 180 MW relative to the original Kalman book. | Captain’s promotion record. Same archived competition record replayed for both books, with paired t-statistics 1.86 and 2.05. [T1](source-notes.md#t1--live-strategy-decisions) |
| E5 + E8 versus Kalman + E8 | **€3.6k/day versus €2.0k/day** on 75 archived 60 MW days. | Bot integration bake-off. The E5 + E8 book was a challenger to the recorded live comparator. [T1](source-notes.md#t1--live-strategy-decisions) |
| Day-ahead fade ladder | **€555k** on 117 archived days from the 60 MW era. | Bot integration replay. [T1](source-notes.md#t1--live-strategy-decisions) |
| Wider E8 ladder versus narrow mixed ladder | **€7.76k/day versus −€0.19k/day**, a **+€7.95k/day** paired difference. | Re-clear of 568 competition days with both candidate and incumbent evaluated at 180 MW settings and settlement impact 0.045. [M3](source-notes.md#m3--e8-and-the-180-mw-ladder) |
| Intraday shape overlay | **+€846/day** versus the live centre at the same width. | Jakub’s 491-day 60 MW re-clear at impact 0.045. All five folds positive, but the 95% block interval was **−€18 to +€1,660/day**. The tested specification preceded the 180 MW wrapper. [T3](source-notes.md#t3--teammate-strategy-evaluations) |
| Forecast-shape auction-price anchor | **+€1,161/day** versus the live comparator. | Oliver’s 186-day 180 MW re-clear at 0.05 impact, with a 95% block interval of **+€382 to +€2,039/day**. [T3](source-notes.md#t3--teammate-strategy-evaluations) |
| Adaptive supply-function book | Retrospective estimates were positive. The late live trial was stopped after trailing the anomaly-book shadow by **€102.5k** in the runtime note. | The gap is an intra-event comparison with a shadow book. The shadow book’s outcome is a counterfactual. [M4](source-notes.md#m4--late-event-research) · [T3](source-notes.md#t3--teammate-strategy-evaluations) |

Strategy replay gains use different comparators and samples. Adding them would not recover the team’s competition score. [Trading timeline](strategy-timeline.md) · [Evaluation protocol](evaluation.md)
