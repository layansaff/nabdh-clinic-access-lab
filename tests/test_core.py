import unittest

from nabdh_core import POLICIES, Scenario, compare_policies, run_scenario


class SimulationTests(unittest.TestCase):
    def test_results_are_reproducible(self):
        scenario = Scenario(runs=50)
        self.assertTrue(run_scenario(scenario, True, True).equals(run_scenario(scenario, True, True)))

    def test_simulation_never_exceeds_capacity(self):
        scenario = Scenario(days=14, daily_capacity=50, booked_utilization=1.0, runs=100)
        for reminders, waitlist in POLICIES.values():
            result = run_scenario(scenario, reminders, waitlist)
            self.assertLessEqual(result.completed_visits.max(), scenario.days * scenario.daily_capacity)
            self.assertGreaterEqual(result.unused_capacity.min(), 0)

    def test_appointment_outcomes_reconcile_and_refills_are_additional(self):
        scenario = Scenario(runs=100)
        for reminders, waitlist in POLICIES.values():
            result = run_scenario(scenario, reminders, waitlist)
            outcome_total = result.no_shows + result.early_cancellations + result.late_cancellations + result.scheduled_visits
            self.assertTrue((outcome_total == result.booked).all())
            self.assertTrue((result.completed_visits == result.scheduled_visits + result.waitlist_filled).all())

    def test_zero_effect_and_no_waitlist_has_zero_policy_lift(self):
        scenario = Scenario(reminder_effect=0, waitlist_fill_probability=0, waitlist_per_day=0, runs=50)
        _, deltas = compare_policies(scenario)
        lift = deltas.loc[(deltas.policy.eq("Reminder + waitlist")) & deltas.metric.eq("additional_completed_visits"), "mean"].iloc[0]
        self.assertEqual(lift, 0)

    def test_four_policies_are_compared(self):
        summary, deltas = compare_policies(Scenario(runs=50))
        self.assertEqual(set(summary.policy), set(POLICIES))
        self.assertEqual(set(deltas.policy), set(POLICIES))

    def test_waitlist_only_does_not_change_no_show_rate(self):
        _, deltas = compare_policies(Scenario(runs=100))
        row = deltas.loc[(deltas.policy.eq("Waitlist only")) & deltas.metric.eq("no_show_rate_change_pp")].iloc[0]
        self.assertEqual(row["mean"], 0)

    def test_reminder_policy_reduces_no_shows_under_assumed_effect(self):
        _, deltas = compare_policies(Scenario(runs=100))
        row = deltas.loc[(deltas.policy.eq("Reminder only")) & deltas.metric.eq("no_show_rate_change_pp")].iloc[0]
        self.assertGreater(row["mean"], 0)

    def test_waitlist_refills_are_capacity_bounded(self):
        scenario = Scenario(waitlist_per_day=2, days=14, runs=100)
        result = run_scenario(scenario, reminders=False, waitlist=True)
        self.assertLessEqual(result.waitlist_filled.max(), 28)
        self.assertTrue((result.waitlist_filled <= result.early_cancellations).all())

    def test_intervention_does_not_change_physical_capacity(self):
        scenario = Scenario(runs=100)
        summary, _ = compare_policies(scenario)
        utilization = summary.loc[summary.metric.eq("capacity_utilization"), "mean"]
        self.assertTrue(utilization.between(0, 1).all())

    def test_invalid_probability_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(no_show_rate=1.1), True, True)

    def test_negative_waitlist_capacity_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(waitlist_per_day=-1), False, True)

    def test_fractional_day_count_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(days=1.5), False, False)

    def test_negative_seed_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(seed=-1), False, False)

    def test_seed_that_overflows_derived_rng_seeds_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(seed=2**64 - 2), False, False)

    def test_non_finite_probability_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(reminder_effect=float("nan")), True, False)

    def test_non_finite_waitlist_probability_override_is_rejected(self):
        with self.assertRaises(ValueError):
            run_scenario(Scenario(), False, True, fill_probability=float("inf"))


if __name__ == "__main__":
    unittest.main()
