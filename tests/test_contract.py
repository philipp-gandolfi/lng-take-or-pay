import pytest
from hypothesis import given
from hypothesis import strategies as st

from lng_top.cli import main
from lng_top.contract import Seller, Terms, buyer_lifts, settle

T = Terms(cargoes_per_year=10, mmbtu_per_cargo=1000.0, hub_multiplier=1.2, fixed_fee=2.0)
S = Seller(feedgas_factor=1.1, variable_cost=0.5)


def test_fixed_fee_owed_on_every_contracted_cargo() -> None:
    y = settle(T, S, hub=3.0, cancelled=4)
    assert y.fixed_fee_on_cancelled == 4 * 1000 * 2.0
    assert y.buyer_pays == pytest.approx(10 * 1000 * 2.0 + 6 * 1000 * 1.2 * 3.0)


@given(st.integers(min_value=0, max_value=10), st.floats(min_value=0.5, max_value=20))
def test_seller_fixed_revenue_does_not_depend_on_cancellations(cancelled: int, hub: float) -> None:
    y = settle(T, S, hub, cancelled)
    delivered_margin = y.delivered * 1000 * (1.2 * hub - 1.1 * hub - 0.5)
    assert y.seller_margin == pytest.approx(10 * 1000 * 2.0 + delivered_margin)


def test_buyer_ignores_the_sunk_fixed_fee() -> None:
    # variable price 3.6 plus 1.0 shipping = 4.6; the 2.0 fixed fee does not enter
    assert buyer_lifts(T, 3.0, 4.6, 1.0) and not buyer_lifts(T, 3.0, 4.5, 1.0)


def test_invalid_cancellation_rejected() -> None:
    with pytest.raises(ValueError):
        settle(T, S, 3.0, 11)


def test_demo(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["demo"]) == 0
    assert "cancellation risk sits with the buyer" in capsys.readouterr().out
