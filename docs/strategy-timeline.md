# Strategy timeline

Each simulated delivery day had a gate at 12:00 UTC on the preceding day. The bot combined the forecast available at that gate with released observations and generated one book for the next day. Quantities and widths below describe the team’s configurations. The auction limits changed during the event.

## Books recorded as live

| Strategy | Signal and execution | Team contribution and evidence |
| --- | --- | --- |
| `kalman` | Adaptive Kalman estimates of provider errors, combined with forecast revisions. The expected spread determined side and quantity, capped by the round limit. | Jakub developed the signal and Norbert ran the bot. The captain’s policy records it as live by round 116. |
| `kalman_carrysolar` | Added a carry term from already-settled D−1 morning solar errors. Kept the impact-aware position sizing. | Jakub’s extension. The captain’s policy records the promotion at round 232 after shadow evaluation. |
| Kalman + E8 blend | Averaged the adaptive Kalman spread and the nonlinear-physics E8 estimate. | Jakub and Martin supplied the respective legs. The bot’s 60 MW bake-off records the blend as the live comparator. |
| `ladder_fade` | Two-sided ladder centred on a rolling estimate of day-ahead price. Orders closer to the centre filled first, increasing position as the price moved farther away. | Martin researched the ladder and Norbert integrated it. Bot history records live width and price-bias changes in this family. The E8-centred sibling was also registered. |
| `mix_ladder` | Combined the rolling auction-price estimate and a commodity-informed fair-value estimate with a small positive offset. The recorded rollout used a narrow ladder and an internal 120 MW cap. | Martin’s ladder research, Jakub’s fair-value signal and Norbert’s deployment. Bot history records later support for a provider-gap spread leg. |
| `m180_e8` | Combined a rolling auction-price ensemble, a 12-feature cross-provider gap model (G12) and a version of E8 without the seasonal wave. A wider two-sided ladder reduced the position response to auction surprises. Its initial width was 90 €/MWh at 180 MW. | Martin designed the ladder and its evaluation. Norbert developed G12 and deployed the ladder at the 180 MW transition. |
| `m180_shaped` | Added a within-day, mean-zero spread adjustment to the E8 ladder. This changed the relative value of hours while preserving the day’s average signal. | Jakub developed the shape overlay. The later replay memo identifies it as the live incumbent before the anchor update. |
| `m180_anchor` | Added a day-ahead anchor based on the forecast shape. The team also used a discretionary centre offset and widened the book again later in the event. | Oliver developed the anchor. Runtime notes record live widths of 120 and 150 €/MWh and a stop-and-restart after a large adverse day. |
| `m180_anom` and `sfe_game` trial | The anomaly variant adds information from unusual forecast levels relative to recent same-hour history. The adaptive supply-function experiment changes the order book in response to estimated price impact and crowding. | Martin researched the anomaly signal, Jakub implemented its wrapper and Norbert developed the adaptive book. The anomaly variant first ran as a shadow. The late-event note records a short live `sfe_game` trial and a revert to the anomaly book. |

## Shadow, replay and deployment candidates

| Family | What was run |
| --- | --- |
| Early baselines and linear blends | Flat and hour-of-day baselines, morning-spread carry, E2, E2+Kalman, E4, E4+Kalman, E5, E5+Kalman, E5 revision-only variants and a trailing-level filter. These appear in the bot history and research harness. Exact early submission order is incomplete. |
| Forecast-model challengers | E6 dynamic provider biases, E7 provider gaps and renewable splines, E8 standalone, and the E5+E8 blend. E6 was recommended for shadow evaluation. E7 passed live-input QA. E8 later traded as a component of the blended book and the 180 MW ladder. |
| Kalman alternatives | Solar-carry variants, no-solar revisions, intercept recalibration, solar-plus-thermal state, blends with E8, confidence scaling and fundamental-bias tracking. The 60 MW bake-off scored several of these on the archived rounds. |
| Alternative fair values | Commodity fair-value ladder, `ladder_e8`, G12-only and G12+E8 centres, separate daily-level sizing, and statistical fair-value ladders based on the expected distribution of settlement. The commodity signal traded inside `mix_ladder`. |
| Crowding and endgame | The `crowd_swing` centre adjustment ran as a dry shadow. Martin also built and tested the `m180_crowd` per-hour overlay and `day_bet`, which moved some existing rungs to aggressive limit prices on strong directional days. The reviewed notes record deployment recommendations and end-to-end tests for these two. |
| Supply-function variants | Anomaly-enhanced SFE was implemented and compared in replay. Its presence in the strategy registry establishes availability to the operator. |

## Complete bot registry

The [strategy registry audit](../results/strategy-registry.csv) covers all 38 named strategies found in the bot’s Git history, including retired names and shadow configurations. A live label requires a captain decision, an explicit live change in implementation history, or a runtime note identifying the incumbent. A shadow configuration is a book scored alongside the actual submission or designated for that role. A registration establishes that the operator could select the book. Exact switch rounds and live intervals are available for only some policies. [Live evidence](source-notes.md#t1--live-strategy-decisions)

The [research catalog](research-catalog.md) covers experiments outside the bot registry, including teammate prototypes that never became selectable there. [Team results](team-results.md) covers the competition finish and strategy comparisons.
