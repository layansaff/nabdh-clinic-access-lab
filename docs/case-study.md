# Case study: NABDH Clinic Access Lab

**Live demo:** https://nabdh-clinic-access-lab.onrender.com/
**Source code:** https://github.com/layansaff/nabdh-clinic-access-lab

## The question

How could an outpatient operations team reduce idle appointment capacity without using blanket overbooking that risks exceeding clinic capacity?

## Product approach

NABDH models a planning window as four mutually exclusive appointment outcomes: no-show, early cancellation, late cancellation, or attended. It separately compares current workflow, reminders, a waitlist, and both combined. Reminder reach applies across booked appointments; a visible assumed effect is applied to otherwise-missed visits, without pretending the clinic knows who will miss in advance. A capacity-limited waitlist can only refill early cancellations. Paired simulation intervals and a sensitivity map expose how results move when assumptions change. Its decision frontier tests 25 reminder-effect and waitlist-fill combinations against a user-set access target, using the lower 5th percentile of paired simulated uplift rather than the average alone. The frontier can be exported for review. A downloadable pilot blueprint defines outcome, access, workload, and capacity measures that would be needed before claiming local impact.

## Why this is credible for my background

My hospital operations experience involved patient registration, appointments, and insurance administration. NABDH translates familiarity with appointment workflows into an explicit operations model, capacity guardrails, and a prospective measurement plan. It does not claim previous data-science employment.

## How success would be evaluated in a real pilot

Use approved, minimized appointment operations data and pre-agreed definitions. Compare a suitable control or phased rollout and track appointment completion, no-show rate, cancellation lead time, waitlist fill rate, patient waiting time, staff workload, accessibility, capacity guardrails, and approved aggregate subgroup differences. Do not use the simulator's synthetic output as a reported outcome. The public Riyadh 2019 dataset has already been analyzed in later work for calibrated, duration-weighted targeting, so NABDH makes no claim of prediction novelty; its contribution is the transparent policy simulator and pilot measurement blueprint.

## Interview explanation

> I built NABDH after seeing how appointment administration affects the patient's path through a hospital. I modeled mutually exclusive appointment outcomes and a waitlist bounded by physical capacity, then added a pilot measurement plan for attendance, access, staff effort, and guardrails. The decision frontier shows which assumption combinations still clear a target at the lower tail of simulated outcomes, instead of relying only on an average. Every result is simulated; a governed local pilot is needed before claiming operational impact.

## Skills demonstrated

Python, NumPy, pandas, Monte Carlo simulation, operations analytics, scenario analysis, sensitivity analysis, bilingual product design, testing, and evidence-aware communication.
