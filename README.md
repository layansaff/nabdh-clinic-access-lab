# NABDH | Clinic Access Lab

![NABDH Clinic Access Lab cover](assets/nabdh-cover.svg)

**A bilingual outpatient operations simulator that compares appointment recovery policies under uncertainty while enforcing a hard capacity ceiling.**

[Open the live demo](https://nabdh-clinic-access-lab.onrender.com/) · [Browse the source code](https://github.com/layansaff/nabdh-clinic-access-lab) · [Read the case study](docs/case-study.md)

[![Tests and container build](https://github.com/layansaff/nabdh-clinic-access-lab/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/layansaff/nabdh-clinic-access-lab/actions/workflows/tests.yml) [![CodeQL](https://github.com/layansaff/nabdh-clinic-access-lab/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/layansaff/nabdh-clinic-access-lab/actions/workflows/codeql.yml)

## Why this project

Missed appointments and late cancellations can leave clinic capacity unused while patients continue to wait. NABDH tests a bounded operational idea: reminders may surface a cancellation earlier, and a waitlist can refill a released slot. It does not overbook appointments. The problem connects to Layan Al-Sarf's confirmed experience supporting patient registration, appointments, and insurance administration.

## What the user can do

- Change capacity, booking utilization, baseline no-show and cancellation assumptions, reminder reach and effect, and waitlist capacity and fill probability.
- Compare four distinct options: current workflow, reminder only, waitlist only, and the combined policy.
- Use paired random baselines so policy differences are evaluated against the same underlying simulated appointment outcomes.
- See a 90% **simulation interval** for modeled outcomes, then use the decision frontier to test 25 reminder and waitlist assumption pairs against an access target using the lower 5th percentile of paired simulated lift.
- Export the decision frontier as CSV, including each tested assumption pair, expected uplift, lower-tail uplift, target, and pass/fail result.
- Download the pilot measurement plan in the selected interface language, with definitions for attendance, access, staffing and capacity guardrails.
- Inspect guardrails, a pilot blueprint, and research context in Arabic or English.

## Visual identity

NABDH uses a light ivory canvas (`#F4F6F2`) with deep teal (`#102D3B`) and sea-glass teal (`#146C70`), then restrained coral (`#D8735F`) and sand (`#E9C98F`) accents. The appointment-grid and pulse motif connects scheduling with operational measurement. This palette gives NABDH a lighter, healthcare-oriented identity distinct from RASD Intelligence's dark navy and gold interface.

## What makes it a decision tool

The interface is backed by an explicit categorical appointment-outcome simulation, not just static charts. It separates the effects of reminders and waitlists instead of crediting the combined scenario alone. A released slot can be refilled only up to the waitlist ceiling; a completed visit cannot exceed physical capacity. The decision frontier goes beyond a mean-only sensitivity chart: it asks how many assumption combinations still meet a user-set target at the 5th percentile of paired simulation runs, making downside variability visible before a team considers a pilot.

## Research scope

The project is deliberately not presented as a novel no-show prediction model. A public 2019 Riyadh dental appointment dataset has already been analyzed in a later retrospective study using calibrated predictions, temporal/provider validation, duration-weighted ranking and intervention-budget scenarios. NABDH focuses on a different artifact: capacity-safe policy simulation plus a prospective measurement blueprint. Its assumptions are illustrative and it has no patient or facility records. See the [pilot playbook](docs/pilot-playbook.md) and [methodology note](docs/methodology.md) for the scope, evidence boundaries, and research citations.

## Run locally

Python 3.11+ is recommended.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Live demo and deployment

The [public demo](https://nabdh-clinic-access-lab.onrender.com/) is deployed on Render. It uses synthetic assumptions, has no patient-data integration, and is not a clinical scheduling system. The service may take time to wake after inactivity on its free plan.

The deployment configuration is in `Dockerfile` and `render.yaml`. The container binds to Render's `PORT` on `0.0.0.0`, runs as a non-root user, and exposes Streamlit's health endpoint. Build context exclusions are defined in `.dockerignore`.

## Security and maintenance

- GitHub Actions runs the unit and bilingual UI smoke tests, then builds the container on pushes and pull requests.
- CodeQL analyzes the Python code and GitHub Actions workflows on pushes, pull requests, and a weekly schedule.
- Dependabot is configured for weekly Python and GitHub Actions dependency updates; repository alerts and security updates are enabled.
- Secret scanning and push protection are enabled for the public repository. See [SECURITY.md](SECURITY.md) for private reporting and scope.

## Limitations

- No patient-level or facility data are used. All rates are illustrative inputs, not measured Saudi benchmarks.
- The simulation is not a forecast or a causal estimate. Published intervention effects are not presented as local results.
- The decision frontier's lower-tail result is an empirical simulation percentile across tested assumptions, not a 95% real-world success probability or a confidence interval.
- It is an aggregate planning-window model, not a day-by-day queueing or slot-matching simulator; it does not estimate patient wait times.
- It does not connect to a hospital system, contact patients, book appointments, or make patient-level decisions.
- A real pilot would need authorized data, stakeholder review, and safeguards for waiting time, accessibility, equity, workload, staffed capacity, and clinical urgency.

## Evidence context

- [Saudi Ministry of Health appointment booking service](https://www.moh.gov.sa/en/eservices/sehhaty/pages/appointment-booking-on-sehhaty.aspx)
- [Predictive model-based interventions to reduce outpatient no-shows: rapid systematic review](https://academic.oup.com/jamia/article/30/3/559/6889491)
- [Behavioral economic interventions to reduce appointment non-attendance: systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594857/)
- [Saudi CHI Beneficiaries Report, outpatient experience](https://www.chi.gov.sa/en/knowledge-center/researchlibrary/CHI%20Beneficiaries%20Report.pdf#page=5)

**Independent portfolio project by Layan Al-Sarf · Access is an operations outcome.**
