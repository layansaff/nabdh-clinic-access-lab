# Model notes

## Unit and horizon

One simulated appointment slot in an aggregate planning window of `days × daily capacity` slots. The booked count is physical capacity multiplied by booked utilization. Each booked slot receives exactly one modeled outcome. Days define the horizon and waitlist ceiling; the model does not generate a day-by-day schedule, patient queue, provider-slot matching, or patient wait-time distribution.

## Baseline categories

The baseline partitions booked appointments into no-show, early cancellation, late cancellation, or attended. The early share of cancellations is a scenario assumption. The reminder reach parameter applies across booked appointments; the model then applies an assumed homogeneous reminder effect to otherwise-missed visits. This is an aggregate counterfactual, not perfect targeting of people known in advance to miss an appointment. Rescued appointments are split between attendance and early cancellation using a separate assumption. This makes the policy mechanism visible and adjustable, but does not establish causality.

The app compares four policies: current workflow, reminder only, waitlist only, and reminder plus waitlist. Each starts from the same per-run baseline outcomes. Separate seeded random streams model reminder and waitlist events, preserving the underlying baseline when policy assumptions change. Paired differences make the policy comparison less noisy; they still describe only the model.

## Waitlist constraint

Refills are sampled from eligible early cancellations, capped by both the released slots and `days × waitlist candidates per day`. Refilled visits replace released bookings; the model never books above physical capacity. No-show slots are not filled on the same day.

## Uncertainty

Each result is a Monte Carlo run with a reproducible random seed. The app reports the 5th–95th percentile interval over simulations (a 90% simulation interval). It is not a statistical confidence interval over observed facility data.

The decision frontier repeats the paired policy comparison across 25 combinations of reminder effect (0%–40%) and waitlist-fill probability (0%–100%), using up to 200 runs per combination. It displays the 5th percentile of additional completed visits for each combination and compares it with a user-set planning target. A combination clears the target when its empirical 5th percentile is at least that target. This is a downside-oriented scenario screen, not a calibrated chance of success; it does not account for uncertainty in the input assumptions themselves, and the grid is not a local estimate.

## Key measures

- **Completed visits:** scheduled attended visits plus waitlist refills.
- **Unused capacity:** physical capacity minus completed visits.
- **No-show rate:** modeled no-shows divided by booked appointments.
- **Capacity utilization:** completed visits divided by physical capacity.
- **Additional visits:** policy completions minus current-workflow completions in paired model runs.

## Model boundary

No patient demographics, protected attributes, clinical urgency, actual lead time, cost, or real facility records are modeled. The aggregate simulation omits day-by-day schedule and queue dynamics, provider-slot matching, appointment-duration differences, staffing disruptions, patient outcomes, rescheduling chains, and operational cost. Before any real use, stakeholders must validate assumptions, definitions, equity safeguards, and a suitable evaluation design.

## Research scope and evidence boundary

The public Riyadh dental dataset published with Alabdulkarim et al. (2019 appointments; article published 2022) has already supported a later retrospective study that evaluated calibrated no-show estimates, temporal/provider validation, and duration-weighted prioritization under fixed outreach budgets. NABDH does not claim novelty in no-show prediction or reproduce that analysis. It is a simulation-first policy and pilot-planning prototype: its scenarios are synthetic, and its suggested measures describe what a future governed local evaluation could observe. Neither the published dataset nor the later study provides causal evidence that NABDH's assumed interventions improve local attendance or capacity.

References:

- Alabdulkarim et al., [Predicting no-shows for dental appointments](https://peerj.com/articles/cs-1147/), PeerJ Computer Science, 2022.
- Bălan et al., [From No-Show Prediction to Operational Action](https://pmc.ncbi.nlm.nih.gov/articles/PMC13763047/), Healthcare, 2026.
