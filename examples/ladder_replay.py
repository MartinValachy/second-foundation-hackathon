"""Replay stepped limit books in a generated, one-hour electricity auction."""

from dataclasses import dataclass
from math import sqrt
from random import Random
from statistics import mean


@dataclass(frozen=True)
class Order:
    signed_mw: float  # positive buys, negative sells
    limit_price: float


@dataclass(frozen=True)
class Hour:
    da_forecast: float
    spread_forecast: float
    auction_without_field: float
    settlement_without_field: float
    field_mw: float


@dataclass(frozen=True)
class Fill:
    signed_mw: float
    clearing_price: float


def make_ladder(centre: float, width: float, cap: float, rungs: int) -> list[Order]:
    """Put equal-sized bids and asks one step apart, with total cap on each side."""
    if min(width, cap) <= 0 or rungs < 1:
        raise ValueError("width, cap and rungs must be positive")
    step = width / rungs
    quantity = cap / rungs
    return [
        Order(side * quantity, centre - side * step * rung)
        for side in (1, -1)
        for rung in range(1, rungs + 1)
    ]


def clear_hour(book: list[Order], base_price: float, da_impact: float) -> Fill:
    """Clear a non-crossing book against a linear residual auction curve.

    The base price already includes the field. A buy raises the clearing price
    and a sell lowers it. The marginal rung can fill partially at its limit.
    """
    if da_impact <= 0:
        raise ValueError("day-ahead impact must be positive")
    bids = [order for order in book if order.signed_mw > 0]
    asks = [order for order in book if order.signed_mw < 0]
    if bids and asks and max(x.limit_price for x in bids) >= min(x.limit_price for x in asks):
        raise ValueError("buy and sell ladders must not cross")

    net = 0.0
    for side, orders in ((1, bids), (-1, asks)):
        filled = 0.0
        for order in sorted(orders, key=lambda x: side * x.limit_price, reverse=True):
            room = side * (order.limit_price - base_price) / da_impact - filled
            if room <= 0:
                break
            filled += min(abs(order.signed_mw), room)
        net += side * filled
    return Fill(net, base_price + da_impact * net)


def synthetic_hours(count: int = 2_400, seed: int = 7) -> list[Hour]:
    """Generate noisy gate-time forecasts, auction shocks and correlated field flow."""
    rng = Random(seed)
    hours = []
    for _ in range(count):
        da_forecast = rng.gauss(55, 15)
        spread_forecast = rng.gauss(0, 12)
        auction_shock = rng.gauss(0, 14)
        field_mw = 3 * spread_forecast + rng.gauss(0, 32)
        hours.append(Hour(
            da_forecast=da_forecast,
            spread_forecast=spread_forecast,
            auction_without_field=da_forecast + auction_shock,
            settlement_without_field=(
                da_forecast + 0.8 * auction_shock + spread_forecast + rng.gauss(0, 12)
            ),
            field_mw=field_mw,
        ))
    return hours


def replay(hours: list[Hour], width: float, signal_weight: float, field_scale: float) -> tuple[float, float]:
    da_impact = 0.008
    settlement_impact = 0.045
    pnl = []
    quantities = []
    for hour in hours:
        centre = hour.da_forecast + signal_weight * hour.spread_forecast
        book = make_ladder(centre, width=width, cap=180, rungs=10)
        field = field_scale * hour.field_mw
        fill = clear_hour(book, hour.auction_without_field + da_impact * field, da_impact)
        settlement = hour.settlement_without_field - settlement_impact * (field + fill.signed_mw)
        pnl.append(fill.signed_mw * (settlement - fill.clearing_price))  # one hour of energy
        quantities.append(fill.signed_mw)
    return mean(pnl), sqrt(mean(quantity**2 for quantity in quantities))


def main() -> None:
    hours = synthetic_hours()
    policies = [(25, 0, "Narrow / auction forecast"), (25, 1, "Narrow / with spread"),
                (90, 3, "Wide / weighted spread")]
    print(f"Synthetic replay of {len(hours):,} hourly auctions")
    print(f"{'Book':28}  {'Field':>5}  {'Mean EUR/h':>12}  {'RMS MW':>9}")
    for width, weight, label in policies:
        for field_scale in (1.0, 2.0):
            pnl, rms = replay(hours, width, weight, field_scale)
            print(f"{label:28}  {field_scale:5.1f}  {pnl:12.2f}  {rms:9.2f}")


if __name__ == "__main__":
    main()
