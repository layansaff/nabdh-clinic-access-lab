# NABDH | Clinic Access Lab

![NABDH Clinic Access Lab cover](assets/nabdh-cover.svg)

**A bilingual outpatient operations simulator that compares appointment recovery policies under uncertainty while enforcing a hard capacity ceiling.**

## Why this project

Missed appointments and late cancellations can leave clinic capacity unused while patients continue to wait. NABDH tests a bounded operational idea: reminders may surface a cancellation earlier, and a waitlist can refill a released slot. It does not overbook appointments. The problem connects to Layan Al-Sarf's confirmed experience supporting patient registration, appointments, and insurance administration.

## What the user can do

- Change capacity, booking utilization, baseline no-show and cancellation assumptions, reminder reach and effect, and waitlist capacity and fill probability.
- Compare four distinct options: current workflow, reminder only, waitlist only, and the combined policy.
- Use paired random baselines so policy differences are evaluated against the same underlying simulated appointment outcomes.
- See a 90% **simulation interval** for modeled outcomes and a sensitivity heatmap for reminder and waitlist assumptions.
- Download the pilot measurement plan in the selected interface language, with definitions for attendance, access, staffing and capacity guardrails.
- Inspect guardrails, a pilot blueprint, and research context in Arabic or English.

## Visual identity

NABDH uses a light ivory canvas (`#F4F6F2`) with deep teal (`#102D3B`) and sea-glass teal (`#146C70`), then restrained coral (`#D8735F`) and sand (`#E9C98F`) accents. The appointment-grid and pulse motif connects scheduling with operational measurement. This palette gives NABDH a lighter, healthcare-oriented identity distinct from RASD Intelligence's dark navy and gold interface.

## What makes it a decision tool

The interface is backed by an explicit categorical appointment-outcome simulation, not just static charts. It separates the effects of reminders and waitlists instead of crediting the combined scenario alone. A released slot can be refilled only up to the waitlist ceiling; a completed visit cannot exceed physical capacity. The sensitivity view exposes how results change when uncertain assumptions change.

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

## Deployment preparation

`Dockerfile` and `render.yaml` are included for a Render web service. The app binds to the `PORT` environment variable on `0.0.0.0`, runs as a non-root user, and exposes Streamlit's health endpoint. Push this project to a repository and select that repository's Blueprint in Render to create the service. This checkout has not been published or deployed.

## Limitations

- No patient-level or facility data are used. All rates are illustrative inputs, not measured Saudi benchmarks.
- The simulation is not a forecast or a causal estimate. Published intervention effects are not presented as local results.
- It is an aggregate planning-window model, not a day-by-day queueing or slot-matching simulator; it does not estimate patient wait times.
- It does not connect to a hospital system, contact patients, book appointments, or make patient-level decisions.
- A real pilot would need authorized data, stakeholder review, and safeguards for waiting time, accessibility, equity, workload, staffed capacity, and clinical urgency.

## Evidence context

- [Saudi Ministry of Health appointment booking service](https://www.moh.gov.sa/en/eservices/sehhaty/pages/appointment-booking-on-sehhaty.aspx)
- [Predictive model-based interventions to reduce outpatient no-shows: rapid systematic review](https://academic.oup.com/jamia/article/30/3/559/6889491)
- [Behavioral economic interventions to reduce appointment non-attendance: systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594857/)
- [Saudi CHI Beneficiaries Report, outpatient experience](https://www.chi.gov.sa/en/knowledge-center/researchlibrary/CHI%20Beneficiaries%20Report.pdf#page=5)

**Independent portfolio project by Layan Al-Sarf · Access is an operations outcome.**
