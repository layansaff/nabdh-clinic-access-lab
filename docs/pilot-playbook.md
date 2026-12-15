# NABDH pilot measurement playbook

This playbook turns the simulator's assumptions into a measurement plan. It is not an authorization to run a clinical or operational intervention. A clinic's operational, clinical, privacy, and quality owners must approve any local evaluation.

## Evaluation question

Among eligible outpatient appointments, does an approved reminder enhancement and/or a capacity-limited waitlist improve appointment completion and access without increasing workload, patient burden, or demand beyond staffed capacity?

## Design

1. Define the target service, appointment eligibility, exclusions, local cancellation/refill cutoff, normal standard-of-care reminders, and study period before looking at results.
2. If operationally and ethically approved, use a pre-registered 2×2 factorial design at clinic-day level: usual workflow, approved reminder enhancement, waitlist process, and both. Everyone continues to receive standard care. Do not withhold a required service.
3. If randomized allocation is infeasible, use a pre-specified phased rollout with a contemporaneous comparison where possible. Describe it as observational and avoid causal claims.
4. Record assignment, intervention actually delivered, timestamp, refusal/opt-out, cancellation time, whether a released slot was offered, accepted and completed, patient wait, staff effort, and staffed capacity. Collect only fields needed for the protocol.
5. Analyze by assigned group as the primary comparison; report delivery/adherence separately. Account for clinic-day/provider clustering, missingness, calendar effects, and uncertainty. Do not use appointment-level random splits as a substitute for future-period validation.
6. Have privacy and quality owners pre-approve aggregate subgroup checks. Do not use protected or sensitive characteristics to target individuals. Suppress small cells and review both attendance and access outcomes.

## Core measures

| Measure | Definition | Unit / denominator | Review |
| --- | --- | --- | --- |
| Appointment completion | Eligible appointments attended / eligible appointments assigned | Scheduled appointments | Weekly |
| Unreassigned no-show | Did not attend and did not cancel before the locally defined refill cutoff / eligible appointments | Scheduled appointments | Weekly |
| Early cancellation | Cancelled before local refill cutoff / eligible appointments | Scheduled appointments | Weekly |
| Released-slot completion | Slots released, offered and later completed / released slots offered | Offered released slots | Weekly |
| Access time | Median days from documented request to appointment; report distribution, not only median | Eligible booking requests | Monthly |
| Staff effort | Staff minutes spent on reminder enhancement and waitlist workflow | Clinic-day and completed refill | Weekly |
| Capacity guardrail | Scheduled demand or completed visits above staffed physical capacity | Clinic-days; target zero | Daily |
| Access disparity monitor | Pre-specified aggregate differences in completion and access time | Approved group × study arm | Monthly |

Use the local organization's definitions for eligibility, completion, clinical urgency, cancellations, and capacity. Lock these definitions before the pilot. Do not infer an appointment's clinical value from duration alone.

## Safety and stop rules

- No overbooking. Pause the intervention if demand or completed appointments exceed staffed physical capacity.
- Preserve clinical triage and urgent access; a waitlist must not displace clinically urgent patients.
- Pause and review if access times, opt-outs/complaints, staff workload, or approved subgroup measures cross thresholds set by the governance team before launch.
- Do not use the simulator's output as a forecast, clinical recommendation, performance claim, or substitute for local evidence.

## Reporting checklist

Publish the protocol, assignment method, eligibility flow, intervention delivery, baseline comparability, missing data, pre-specified outcomes, absolute counts and rates, uncertainty intervals, deviations, safety events, access/workload results, and limitations. Separate observed pilot results from simulated scenarios. Report null or adverse findings as carefully as positive ones.

## Research context

The publicly released Riyadh appointment dataset is historical and belongs to one dental clinic. It has no patient identifier, treatment type, actual treatment time, or financial outcome. A 2026 retrospective paper already evaluates calibrated prediction and duration-weighted prioritization on this same public file. NABDH therefore makes no novelty claim about no-show prediction and does not treat retrospective rankings as intervention effects. A governed prospective evaluation would be needed to estimate real operational impact.

- [Original study and dataset](https://peerj.com/articles/cs-1147/)
- [Later study on the same dataset](https://pmc.ncbi.nlm.nih.gov/articles/PMC13763047/)
