# Second Foundation Hackathon · Day-Ahead Power Trading

**Team Pastikari · Prague, 28–29 November 2026 · 7th of 21 in the Day-Ahead Game (team-reported)**

We built a trading bot for a simulated electricity market. Each round represented a delivery day. For every hour, we had to submit limit orders before the auction, then settle any filled position against the realised power price. The challenge was to forecast the spread and choose a bid that still made money after our own orders moved prices.

**My contribution.** I developed the E2–E8 spread-model research track, including forecast-revision, provider-bias and nonlinear wind and solar features. I designed the 180 MW E8 ladder that went live and evaluated it by re-clearing archived auctions. [Martin Valachy’s strategies and performance](docs/martin-strategies.md)

**Team result.** Pastikari held first place for a stretch during the first third and finished 7th of 21 in the Day-Ahead Game, according to the team account. [Team standings and strategy performance](docs/team-results.md)

![Competition overview with the team-reported first-place stretch and seventh-place finish, plus five archived standings checkpoints](results/competition-standings-overview.png)

## How the book evolved

| Stage | Trading approach |
| --- | --- |
| Early game | Estimate the hourly spread with a Kalman model of forecast revisions and provider errors. Convert the signal into a signed position with an impact penalty. |
| Ladder phase | Place buys below and sells above estimated fair value. As the auction price moves away from fair value, more of the book can fill. |
| 180 MW phase | Use a wider E8 ladder to reduce sensitivity to day-ahead price surprises while retaining exposure to gate-time spread signals. Later team variants added intraday shape, an auction-price anchor and unusual forecast conditions. |

## Selected evidence

| Strategy | Evaluation | Result |
| --- | --- | --- |
| E7 provider gaps and renewable splines | 500 historical walk-forward days, 180 MW cap, settlement impact 0.03 | **+€2.21m** simulated P&L versus E5, positive in all five folds |
| E8 nonlinear renewable features | Replay on 91 competition days, same 180 MW cap and impact assumption | **+€1.25m** versus E5, positive on 55 of 91 days |
| `m180_e8` wider E8 ladder | Re-cleared 568 archived competition days at a 180 MW cap and settlement impact 0.045 | **+€7.95k/day** versus the then-live mixed ladder, including **+€3.12k/day absolute** on the 62-day forward slice |

These figures are simulated counterfactuals. The underlying market was synthetic, and the comparison with the then-live book uses the same replay for both policies. [Evaluation protocol and limitations](docs/evaluation.md)

## Explore the project

- [Strategy timeline](docs/strategy-timeline.md) covers the traded books and attribution. The [38-name bot registry](results/strategy-registry.csv) includes retired and shadow variants.
- [Research catalog](docs/research-catalog.md) covers experiments across all four team branches. The [research index](results/research-archive-index.csv) gives source revisions and the [50-run research log](results/research-sweep.csv) gives aggregate historical scores.
- [Evaluation notes](docs/evaluation.md) explain the data cutoffs, auction re-clear, settlement assumptions and forward tests.
- [Source notes](docs/source-notes.md) tie deployment and performance claims to their records.
- [Runnable example](examples/ladder_replay.py) shows how a two-sided ladder trades and how competing orders and self-impact change outcomes.

```bash
python examples/ladder_replay.py
```

The example uses generated data and the Python standard library. This portfolio uses original explanatory code and aggregate research results. The team’s production bot, fitted weights and competition files remain in the private project archive.
