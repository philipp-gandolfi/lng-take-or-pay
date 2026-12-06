"""Command line: lng-top demo."""

from __future__ import annotations

import argparse

from lng_top import __version__
from lng_top.contract import Seller, Terms, buyer_lifts, settle

TERMS = Terms(cargoes_per_year=24, mmbtu_per_cargo=3_500_000, hub_multiplier=1.2, fixed_fee=2.5)
SELLER = Seller(feedgas_factor=1.1, variable_cost=0.15)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="lng-top")
    parser.add_argument("--version", action="version", version=f"lng-top {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="settle one MODEL contract year under three destination prices")
    parser.parse_args(argv)
    hub = 3.0
    print(
        f"MODEL terms: {TERMS.cargoes_per_year} cargoes of {TERMS.mmbtu_per_cargo:,.0f} MMBtu, "
        f"price {TERMS.hub_multiplier} x hub + ${TERMS.fixed_fee}/MMBtu fixed; hub ${hub}"
    )
    print(
        f"{'Destination':>12}{'Lifts?':>8}{'Delivered':>11}{'Buyer pays':>16}"
        f"{'Fee on cancelled':>18}{'Seller margin':>16}"
    )
    for destination in (9.0, 5.0, 4.0):
        lifts = buyer_lifts(TERMS, hub, destination, shipping_and_regas=1.0)
        y = settle(TERMS, SELLER, hub, cancelled=0 if lifts else TERMS.cargoes_per_year)
        print(
            f"{destination:>12.2f}{'yes' if lifts else 'no':>8}{y.delivered:>11}"
            f"{y.buyer_pays:>16,.0f}{y.fixed_fee_on_cancelled:>18,.0f}{y.seller_margin:>16,.0f}"
        )
    print("The fixed fee is paid in every row: cancellation risk sits with the buyer.")
    print("Not modeled: construction delay and cost overrun, which stay with the developer.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
