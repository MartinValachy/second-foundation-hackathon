# Team Pastikari’s competition results

Pastikari held **first place** for a long stretch in the Day-Ahead Game, then fell back and **finished seventh**.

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
