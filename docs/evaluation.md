# Evaluation

## Information available at the gate

For delivery day $D$, the gate was $D-1$ at 12:00 UTC. Inputs included pre-gate forecast vintages, published outage notices, and released market outcomes. For D−1 morning data, each observed hour had to finish by the gate. Daily provider-error features used complete days through D−2. Realised delivery-day fundamentals and auction outcomes were training targets or replay inputs.

The main historical panel covered 500 out-of-sample delivery days from August 2023 through December 2024 in five chronological blocks. Each fit dropped the last training day to respect the availability of daily aggregates, and transformations were fitted within the training fold. The historical auction had no team orders. The competition replays used archived curves that did include other teams. Later candidate screens reserved a nominal fifth block while comparing designs on the first four, but the same history had already been used for other experiments. The forward slices in the competition archive are a separate form of evidence.

Future-data injection tests appended late forecasts or outcomes and checked that the gate-time signal stayed unchanged. Replay parity checks compared archived curves with known auction clears and compared packaged predictors against research outputs. These checks address different failure modes. For example, matching the historical clear does not identify the settlement response to a new position.

## From a signal to a fill

In the direction-and-size strategies, a spread estimate $s$ informed a signed quantity. With a linear marginal auction move and settlement move, the simplified objective is $q s - (k_{\mathrm{DA}} + k_{\mathrm{settle}})q^2$. The resulting size is $s / [2(k_{\mathrm{DA}} + k_{\mathrm{settle}})]$, clipped to the venue limit.

The 180 MW book instead offered a price-contingent response. Let $c$ be the gate-time fair-value centre, $p$ the clearing price, $Q$ the per-side cap and $W$ the ladder width. The continuous approximation is

$$q(p) = Q\,\mathrm{clip}\!\left(\frac{c-p}{W}, -1, 1\right).$$

A finite book implements this with steps on both sides of $c$. Widening $W$ reduces the change in inventory for a given clearing-price surprise. The E8 book separately weighted the spread predictors inside $c$, which preserved exposure to their signal when widening the ladder. This addressed an empirical difference between the strength of the forecast-driven spread signal and the weaker mean reversion of auction-price surprises.

## Competition-curve replay

For each archived hour, the replay stripped the team’s contribution from the observed curves, held the rest of the field fixed and inserted the candidate book. It removed individual orders where full books were archived and reconstructed the earlier cap/floor orders from net fills. It then re-cleared the auction to obtain a new price and fill. Under the linear settlement model with impact $k$ per filled MW, a candidate net quantity $q$ receives

$$R_{\mathrm{candidate}} = R_{\mathrm{observed}} + k\,(q_{\mathrm{observed}} - q).$$

Hourly P&L is the signed filled energy times $(R_{\mathrm{candidate}} - P_{\mathrm{clear}})$. Candidate and incumbent are compared on the same delivery days. Changing the field’s orders or $k$ changes the answer. The field stays fixed within each replay scenario, and larger-volume policies replayed on earlier curves are counterfactual even though the curves were collected during the competition.

### 180 MW ladder versus the mixed book

| Settlement impact (€/MWh per MW) | E8 ladder P&L per day | Mixed ladder P&L per day | Paired difference per day |
| ---: | ---: | ---: | ---: |
| 0.030 | €8.33k | €2.30k | +€6.03k |
| 0.045 | €7.76k | −€0.19k | +€7.95k |
| 0.080 | €6.43k | −€5.99k | +€12.42k |

The comparison covers 568 archived competition days. At $k=0.045$, the E8 ladder was profitable in all five reported folds, with €375k simulated maximum drawdown versus €1.445m for the mixed-ladder configuration. On the designated 62-day forward slice, the E8 ladder earned €3.12k/day at the same impact assumption. In a separate stress replay with elevated field volume and settlement impact, the E8 book’s P&L fell as crowding increased. Results are transcribed from the team’s 180 MW research report and rounded.

### Historical spread-model comparison

![Historical replay for E5, E7 and E8 at 180 MW, with simulated P&L of €13.20m, €15.42m and €15.24m respectively](../results/historical-spread-models.png)

These models use the same 500-day historical protocol and impact setting of 0.03. E7 was selected after feature research and gains in the nominal fifth fold do not erase the broader search. E8’s 91-day competition replay uses a different sample and cannot be compared numerically to this chart. The aggregate source figures are in the [research catalog](research-catalog.md) and [round-two scores](../results/research-sweep.csv).

## Evidence behind the case study

The strategy timeline draws on the captain’s promotion policy, bot strategy history and the late-event runtime notes. The research results draw on the E2–E8 ablation and QA reports, the 180 MW ladder and forward-overlay reports, teammate research notes, and the two offline research bundles. The runnable example illustrates the mechanics with independent generated inputs. Reproducing the historical figures requires the original archived competition and research data.
