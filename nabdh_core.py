from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from numbers import Integral, Real

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class Scenario:
    days: int = 30
    daily_capacity: int = 120
    booked_utilization: float = 0.92
    no_show_rate: float = 0.18
    cancellation_rate: float = 0.055
    early_cancellation_share: float = 0.62
    reminder_reach: float = 0.82
    reminder_effect: float = 0.15
    conversion_to_early_cancel: float = 0.25
    waitlist_per_day: int = 12
    waitlist_fill_probability: float = 0.58
    runs: int = 400
    seed: int = 20261209


POLICIES = {
    "Current workflow": (False, False),
    "Reminder only": (True, False),
    "Waitlist only": (False, True),
    "Reminder + waitlist": (True, True),
}


def validate(s: Scenario) -> None:
    for name in ("days", "daily_capacity", "waitlist_per_day", "runs", "seed"):
        value = getattr(s, name)
        if isinstance(value, bool) or not isinstance(value, Integral):
            raise ValueError(f"{name} must be an integer")
    if s.days < 1 or s.daily_capacity < 1 or s.runs < 1:
        raise ValueError("days, daily_capacity, and runs must be positive")
    if s.waitlist_per_day < 0:
        raise ValueError("waitlist_per_day cannot be negative")
    if not 0 <= s.seed <= (2**64 - 3):
        raise ValueError("seed must be between 0 and 2**64 - 3")
    rates = ("booked_utilization", "no_show_rate", "cancellation_rate", "early_cancellation_share", "reminder_reach", "reminder_effect", "conversion_to_early_cancel", "waitlist_fill_probability")
    for name in rates:
        value = getattr(s, name)
        if isinstance(value, bool) or not isinstance(value, Real) or not isfinite(float(value)) or not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1")
    if s.no_show_rate + s.cancellation_rate > 1:
        raise ValueError("no-show and cancellation rates cannot sum above 100%")


def run_scenario(s: Scenario, reminders: bool, waitlist: bool, *, fill_probability: float | None = None) -> pd.DataFrame:
    """Run one policy on reproducible simulated appointment slots.

    Every policy starts from the same per-run baseline outcomes. Reminder reach
    is applied to all booked appointments, with a homogeneous assumed effect
    among otherwise-missed visits; it does not assume the clinic knows who will
    miss an appointment. Reminder and waitlist random draws use separate seeds,
    which supports paired comparisons. Outputs are modeled, not observed.
    """
    validate(s)
    probability = s.waitlist_fill_probability if fill_probability is None else fill_probability
    if isinstance(probability, bool) or not isinstance(probability, Real) or not isfinite(float(probability)) or not 0 <= probability <= 1:
        raise ValueError("fill_probability must be between 0 and 1")

    capacity = s.days * s.daily_capacity
    booked = int(round(capacity * s.booked_utilization))
    rng_base = np.random.default_rng(s.seed)
    early_rate = s.cancellation_rate * s.early_cancellation_share
    late_rate = s.cancellation_rate - early_rate
    category_rates = [s.no_show_rate, early_rate, late_rate, 1 - s.no_show_rate - s.cancellation_rate]
    counts = rng_base.multinomial(booked, category_rates, size=s.runs)
    no_shows, early_cancels, late_cancels, scheduled_visits = counts.T

    if reminders:
        rng_reminder = np.random.default_rng(s.seed + 1)
        # Under homogeneous reach, thinning baseline no-shows by reach then
        # effect is equivalent to reaching a random share of all bookings.
        reached_no_shows = rng_reminder.binomial(no_shows, s.reminder_reach)
        rescued = rng_reminder.binomial(reached_no_shows, s.reminder_effect)
        converted_to_early_cancel = rng_reminder.binomial(rescued, s.conversion_to_early_cancel)
        no_shows = no_shows - rescued
        early_cancels = early_cancels + converted_to_early_cancel
        scheduled_visits = scheduled_visits + rescued - converted_to_early_cancel

    waitlist_ceiling = min(booked, s.days * s.waitlist_per_day)
    refilled = np.zeros(s.runs, dtype=int)
    if waitlist and waitlist_ceiling:
        rng_waitlist = np.random.default_rng(s.seed + 2)
        fill_draws = rng_waitlist.random((s.runs, waitlist_ceiling))
        eligible = np.minimum(early_cancels, waitlist_ceiling)
        refilled = ((fill_draws < probability) & (np.arange(waitlist_ceiling)[None, :] < eligible[:, None])).sum(axis=1)

    completed = scheduled_visits + refilled
    if np.any(completed > capacity):
        raise AssertionError("Simulation exceeded physical appointment capacity")

    return pd.DataFrame({
        "capacity": capacity,
        "booked": booked,
        "no_shows": no_shows,
        "early_cancellations": early_cancels,
        "late_cancellations": late_cancels,
        "scheduled_visits": scheduled_visits,
        "waitlist_filled": refilled,
        "completed_visits": completed,
        "unused_capacity": capacity - completed,
        "no_show_rate": no_shows / booked if booked else 0.0,
        "capacity_utilization": completed / capacity,
    })


def compare_policies(s: Scenario, *, fill_probability: float | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    outputs = {
        name: run_scenario(s, reminders=reminders, waitlist=waitlist, fill_probability=fill_probability)
        for name, (reminders, waitlist) in POLICIES.items()
    }
    metrics = ("completed_visits", "unused_capacity", "no_show_rate", "waitlist_filled", "capacity_utilization")
    summaries = []
    for name, data in outputs.items():
        for metric in metrics:
            summaries.append({"policy": name, "metric": metric, "mean": float(data[metric].mean()), "p05": float(data[metric].quantile(.05)), "p95": float(data[metric].quantile(.95))})
    baseline = outputs["Current workflow"]
    differences = []
    for name, data in outputs.items():
        paired = pd.DataFrame({
            "additional_completed_visits": data.completed_visits - baseline.completed_visits,
            "fewer_unused_slots": baseline.unused_capacity - data.unused_capacity,
            "no_show_rate_change_pp": (baseline.no_show_rate - data.no_show_rate) * 100,
        })
        for metric in paired:
            differences.append({"policy": name, "metric": metric, "mean": float(paired[metric].mean()), "p05": float(paired[metric].quantile(.05)), "p95": float(paired[metric].quantile(.95))})
    return pd.DataFrame(summaries), pd.DataFrame(differences)
