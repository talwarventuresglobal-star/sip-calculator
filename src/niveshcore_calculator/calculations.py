"""Core calculations for educational investment-value illustrations."""
from __future__ import annotations

from dataclasses import dataclass
import math


def _positive(name: str, value: float, *, allow_zero: bool = False) -> float:
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    if value < 0 or (value == 0 and not allow_zero):
        qualifier = "non-negative" if allow_zero else "greater than zero"
        raise ValueError(f"{name} must be {qualifier}")
    return value


def _rate(name: str, value: float) -> float:
    value = float(value)
    if not math.isfinite(value) or value <= -1:
        raise ValueError(f"{name} must be finite and greater than -1")
    return value


def sip_future_value(monthly_amount: float, annual_return: float, years: float) -> float:
    """Future value of month-end contributions using annual_return / 12."""
    payment = _positive("monthly_amount", monthly_amount)
    rate = _rate("annual_return", annual_return) / 12
    duration = _positive("years", years)
    months_float = duration * 12
    months = round(months_float)
    if not math.isclose(months_float, months, rel_tol=0, abs_tol=1e-9):
        raise ValueError("years must represent a whole number of months")
    if rate == 0:
        return payment * months
    return payment * (((1 + rate) ** months - 1) / rate)


def lumpsum_future_value(principal: float, annual_return: float, years: float) -> float:
    """Future value with monthly compounding at annual_return / 12."""
    amount = _positive("principal", principal)
    rate = _rate("annual_return", annual_return) / 12
    duration = _positive("years", years, allow_zero=True)
    months_float = duration * 12
    months = round(months_float)
    if not math.isclose(months_float, months, rel_tol=0, abs_tol=1e-9):
        raise ValueError("years must represent a whole number of months")
    return amount * (1 + rate) ** months


def cagr(start_value: float, end_value: float, years: float) -> float:
    """Compound annual growth rate as a decimal; e.g. 0.12 means 12%."""
    start = _positive("start_value", start_value)
    end = _positive("end_value", end_value)
    duration = _positive("years", years)
    return (end / start) ** (1 / duration) - 1


@dataclass(frozen=True)
class SWPMonth:
    month: int
    opening_balance: float
    growth: float
    withdrawal: float
    closing_balance: float


def swp_projection(
    initial_corpus: float,
    monthly_withdrawal: float,
    annual_return: float,
    months: int,
) -> list[SWPMonth]:
    """Project an SWP with monthly growth followed by month-end withdrawals.

    Withdrawals are capped at the balance available after that month's growth.
    The annual rate is converted to an effective monthly rate.
    """
    balance = _positive("initial_corpus", initial_corpus)
    withdrawal = _positive("monthly_withdrawal", monthly_withdrawal, allow_zero=True)
    annual = _rate("annual_return", annual_return)
    if not isinstance(months, int) or isinstance(months, bool) or months < 1:
        raise ValueError("months must be a positive integer")
    monthly_rate = (1 + annual) ** (1 / 12) - 1
    rows: list[SWPMonth] = []
    for month in range(1, months + 1):
        opening = balance
        growth = opening * monthly_rate
        available = max(0.0, opening + growth)
        actual_withdrawal = min(withdrawal, available)
        balance = max(0.0, available - actual_withdrawal)
        rows.append(SWPMonth(month, opening, growth, actual_withdrawal, balance))
        if balance == 0:
            break
    return rows
