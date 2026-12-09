import pytest

from niveshcore_calculator import (
    cagr,
    lumpsum_future_value,
    sip_future_value,
    swp_projection,
)


def test_sip_zero_return():
    assert sip_future_value(1000, 0, 1) == pytest.approx(12000)


def test_sip_positive_return_exceeds_contributions():
    assert sip_future_value(1000, 0.12, 1) > 12000


def test_lumpsum_zero_years():
    assert lumpsum_future_value(10000, 0.12, 0) == pytest.approx(10000)


def test_cagr():
    assert cagr(100, 121, 2) == pytest.approx(0.10)


def test_swp_caps_last_withdrawal():
    rows = swp_projection(1000, 600, 0, 5)
    assert rows[-1].withdrawal == pytest.approx(400)
    assert rows[-1].closing_balance == pytest.approx(0)
    assert len(rows) == 2


def test_invalid_sip_inputs():
    with pytest.raises(ValueError):
        sip_future_value(0, 0.1, 2)
