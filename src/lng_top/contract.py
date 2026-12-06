"""A long-term LNG sale with a fixed fee and a hub-linked variable price.

The buyer pays, per MMBtu, a variable part (a multiple of the hub price) and a fixed part.
For a cargo the buyer cancels, the fixed part is still owed. All parameters are inputs;
nothing here is a published contract term.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Terms:
    cargoes_per_year: int
    mmbtu_per_cargo: float
    hub_multiplier: float  # variable price = multiplier x hub
    fixed_fee: float  # dollars per MMBtu, owed for every contracted cargo


@dataclass(frozen=True)
class Seller:
    feedgas_factor: float  # MMBtu of feedgas bought per MMBtu delivered (liquefaction uses gas)
    variable_cost: float  # other variable cost, dollars per MMBtu delivered


@dataclass(frozen=True)
class Year:
    delivered: int
    cancelled: int
    buyer_pays: float
    fixed_fee_on_cancelled: float
    seller_margin: float


def buyer_lifts(t: Terms, hub: float, destination_price: float, shipping_and_regas: float) -> bool:
    """The fixed fee is owed either way, so the buyer lifts when the destination price covers
    the variable price plus shipping and regasification."""
    return destination_price >= t.hub_multiplier * hub + shipping_and_regas


def settle(t: Terms, s: Seller, hub: float, cancelled: int) -> Year:
    if not 0 <= cancelled <= t.cargoes_per_year:
        raise ValueError("cancelled cargoes must be between 0 and the contracted number")
    delivered = t.cargoes_per_year - cancelled
    volume = delivered * t.mmbtu_per_cargo
    fixed_all = t.cargoes_per_year * t.mmbtu_per_cargo * t.fixed_fee
    variable_revenue = volume * t.hub_multiplier * hub
    seller_cost = volume * (s.feedgas_factor * hub + s.variable_cost)
    return Year(
        delivered=delivered,
        cancelled=cancelled,
        buyer_pays=fixed_all + variable_revenue,
        fixed_fee_on_cancelled=cancelled * t.mmbtu_per_cargo * t.fixed_fee,
        seller_margin=fixed_all + variable_revenue - seller_cost,
    )
