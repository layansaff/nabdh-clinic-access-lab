from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from nabdh_core import Scenario, compare_policies


st.set_page_config(page_title="NABDH | Clinic Access Lab", page_icon="◉", layout="wide")

COPY = {
    "en": {
        "brand": "NABDH", "sub": "CLINIC ACCESS LAB", "title": "Explore appointment recovery.\nStay within capacity.",
        "lede": "An operations simulator for testing appointment recovery policies under uncertainty.",
        "demo": "Portfolio simulation · Synthetic assumptions · No patient data · Not a clinical scheduling system",
        "lang": "Language / اللغة", "inputs": "Scenario assumptions", "days": "Days in planning window", "cap": "Appointments per day",
        "util": "Currently booked capacity", "noshow": "Baseline no-show rate", "cancel": "Cancellation rate", "early": "Cancellations made early enough to refill",
        "reminder": "Reminder reach", "effect": "Assumed effect among otherwise-missed visits reached by reminders", "convert": "Reduced no-shows becoming early cancellations", "fill": "Waitlist fill probability",
        "waitlist": "Waitlist candidates per day", "runs": "Simulation runs", "tabs": ["Decision view", "Sensitivity lab", "How it works", "Pilot blueprint"],
        "decision": "Compare four operational policies", "current": "Current workflow", "reminder_only": "Reminder only", "waitlist_only": "Waitlist only", "proposed": "Reminder + waitlist",
        "added": "Additional completed visits", "unused": "Fewer unused slots", "noshow_delta": "No-show rate reduction", "util_delta": "Capacity utilization lift",
        "ci": "90% simulation interval", "completed": "Completed visits per planning window", "occupancy": "Capacity use", "range": "90% modeled range", "policy_axis": "Policy",
        "recovered": "Expected appointments refilled from waitlist", "baseline": "Current", "policy": "Proposed", "notpromise": "These are scenario outputs, not measured results. The interval describes simulation variability under your assumptions; it is not a confidence interval from hospital data.",
        "sens_title": "Find the decision frontier", "sens_copy": "Test 25 combinations of reminder effect and waitlist fill success. The frontier asks which combinations still clear your access target at the 5th percentile of paired simulations—not just at the average. These assumptions are not local evidence.",
        "effect_axis": "Reminder effect", "fill_axis": "Waitlist fill probability", "extra": "Lower 5th percentile of added visits",
        "target": "Minimum additional visits to explore", "target_help": "Planning threshold only; it is not a promised outcome.",
        "frontier_metric": "Assumption pairs clearing target", "frontier_caption": "Cells show the 5th percentile of paired modeled uplift. A check means the target was met in at least 95% of simulated runs for that assumption pair.",
        "frontier_download": "Export decision frontier (CSV)", "frontier_result": "of 25 tested assumption pairs clear the target", "frontier_note": "This is a stress test of assumptions, not a forecast or confidence interval from clinic data. Validate local rates and operational feasibility before acting.",
        "expected_uplift": "Expected modeled uplift", "lower_tail": "5th percentile modeled uplift", "target_column": "Planning target", "clears_target": "Clears target",
        "problem": "The operational problem", "problem_copy": "Missed visits and late cancellations leave appointment capacity unused, while patients may still wait for access. A blanket overbooking policy can create crowding. This prototype instead tests reminders that may surface cancellations earlier and a capacity-limited waitlist that fills only released slots.",
        "assumptions": "Assumptions and guardrails", "guard": "No overbooking: completed visits cannot exceed physical capacity. Patient attendance and cancellation behavior are modeled, not observed. Reminder effects vary by population and workflow; local baseline rates and a governed pilot are needed before any operational decision.",
        "measurement": "Pilot measures to validate", "measures": "Appointment completion rate · no-show rate · early-cancellation lead time · released slots refilled · patient wait time · staff workload · subgroup differences",
        "source": "Evidence context", "source_copy": "A public 2019 Riyadh dental dataset has already supported no-show prediction research and a later retrospective study of duration-weighted prioritization. NABDH does not claim a new prediction model; it focuses on capacity-safe policy scenarios and what a prospective local pilot must measure. Published findings are not Saudi facility effect estimates for this prototype.",
        "pilot_title": "From scenario to a responsible pilot", "pilot_copy": "Use this measurement blueprint with an operations, clinical, privacy, and analytics owner before any live test. Keep standard care in place, define the cancellation cutoff locally, and stop if capacity, access, or workload guardrails are breached.",
        "pilot_design_title": "Suggested evaluation design", "pilot_design": "If approved and feasible, compare the four policies through a pre-registered, phased or randomized rollout at clinic-day level. Keep standard reminders for everyone; evaluate only an approved enhancement. Analyze by assigned group, account for clinic-day/provider clustering, and report uncertainty. If randomization is not feasible, label the comparison observational and do not make causal claims.",
        "pilot_download": "Download pilot measurement plan (CSV)", "pilot_table": "Pilot measures and definitions", "pilot_guard": "Do not upload patient-level data to this demo. Use approved, minimized, de-identified operational extracts only in a governed environment. Do not use the simulator as a live scheduler or for individual patient decisions.",
        "pilot_metric": "Measure", "pilot_definition": "Operational definition", "pilot_denominator": "Denominator / unit", "pilot_frequency": "Review cadence", "pilot_owner": "Suggested owner",
        "author": "A portfolio project by Layan Al-Sarf · Access is an operations outcome.",
    },
    "ar": {
        "brand": "نَبض", "sub": "مختبر إتاحة المواعيد", "title": "استكشفي استعادة المواعيد.\nمع الحفاظ على طاقة العيادة.",
        "lede": "محاكي تشغيلي لاختبار سياسات استعادة المواعيد في ظل عدم اليقين.",
        "demo": "محاكاة لملف الأعمال · افتراضات اصطناعية · بلا بيانات مرضى · ليس نظام جدولة سريريًا",
        "lang": "اللغة / Language", "inputs": "افتراضات السيناريو", "days": "أيام فترة التخطيط", "cap": "المواعيد المتاحة يوميًا",
        "util": "نسبة الطاقة المحجوزة حاليًا", "noshow": "معدل عدم الحضور الأساسي", "cancel": "معدل الإلغاء", "early": "الإلغاءات المبكرة القابلة لإعادة الشغل",
        "reminder": "نسبة الوصول بالتذكير", "effect": "الأثر المفترض للتذكير على المواعيد التي كان سيحدث فيها عدم حضور", "convert": "نسبة الحالات التي تتحول لإلغاء مبكر", "fill": "احتمال شغل الموعد من قائمة الانتظار",
        "waitlist": "مرشحو الانتظار يوميًا", "runs": "مرات المحاكاة", "tabs": ["مقارنة القرار", "مختبر الحساسية", "طريقة العمل", "خطة تجربة ميدانية"],
        "decision": "قارني أربع سياسات تشغيلية", "current": "الوضع الحالي", "reminder_only": "التذكير فقط", "waitlist_only": "قائمة الانتظار فقط", "proposed": "التذكير + الانتظار",
        "added": "زيادة الزيارات المكتملة", "unused": "انخفاض المواعيد غير المستغلة", "noshow_delta": "انخفاض عدم الحضور", "util_delta": "تحسن استخدام الطاقة",
        "ci": "نطاق المحاكاة 90٪", "completed": "الزيارات المكتملة خلال فترة التخطيط", "occupancy": "استخدام الطاقة", "range": "النطاق المتوقع في 90٪ من المحاكاة", "policy_axis": "السياسة",
        "recovered": "المواعيد المتوقع استعادتها من قائمة الانتظار", "baseline": "الحالي", "policy": "المقترح", "notpromise": "هذه مخرجات سيناريو وليست نتائج مقاسة. يصف النطاق تذبذب المحاكاة وفق افتراضاتك، ولا يمثل نطاق ثقة مستخرجًا من بيانات مستشفى.",
        "sens_title": "اكتشفي حدّ القرار", "sens_copy": "اختبري 25 تركيبة من أثر التذكير ونجاح قائمة الانتظار. يوضح الحد التركيبات التي تحقق هدف الإتاحة حتى عند الشريحة المئوية الخامسة من المحاكاة، وليس المتوسط فقط. هذه افتراضات وليست دليلًا محليًا.",
        "effect_axis": "أثر التذكير", "fill_axis": "نجاح قائمة الانتظار", "extra": "الشريحة المئوية الخامسة للزيارات الإضافية",
        "target": "الحد الأدنى للزيارات الإضافية لاستكشافه", "target_help": "عتبة تخطيطية فقط وليست نتيجة مضمونة.",
        "frontier_metric": "تركيبات الافتراضات التي تحقق الهدف", "frontier_caption": "تعرض الخلايا الشريحة المئوية الخامسة للزيادة المحاكاة. علامة ✓ تعني تحقق الهدف في 95٪ على الأقل من مرات المحاكاة لهذه التركيبة.",
        "frontier_download": "تنزيل بيانات حدّ القرار (CSV)", "frontier_result": "من أصل 25 تركيبة افتراضات تحقق الهدف", "frontier_note": "هذا اختبار ضغط للافتراضات وليس تنبؤًا أو نطاق ثقة مستخرجًا من بيانات عيادة. تحققي من المعدلات المحلية وإمكانية التنفيذ قبل اتخاذ أي إجراء.",
        "expected_uplift": "الزيادة المتوقعة في المحاكاة", "lower_tail": "الشريحة المئوية الخامسة للزيادة", "target_column": "الهدف التخطيطي", "clears_target": "تحقق الهدف",
        "problem": "المشكلة التشغيلية", "problem_copy": "يترك عدم الحضور والإلغاء المتأخر مواعيد غير مستغلة بينما قد ينتظر مرضى آخرون. وقد يؤدي الحجز فوق الطاقة إلى الازدحام. يختبر النموذج التذكير الذي قد يكشف الإلغاء مبكرًا، مع قائمة انتظار لا تملأ إلا المواعيد التي أُتيحت فعليًا.",
        "assumptions": "الافتراضات والضوابط", "guard": "لا يوجد حجز فوق الطاقة: لا تتجاوز الزيارات المكتملة السعة الفعلية. سلوك الحضور والإلغاء افتراضي لا مرصود. يختلف أثر التذكير حسب الفئة وسير العمل؛ يلزم قياس المعدلات المحلية وتجربة محكومة قبل اتخاذ قرار تشغيلي.",
        "measurement": "مقاييس تجربة التحقق", "measures": "معدل إكمال المواعيد · عدم الحضور · وقت الإلغاء المبكر · المواعيد المعاد شغلها · وقت انتظار المريض · جهد الموظفين · الفروق بين الفئات",
        "source": "سياق الأدلة", "source_copy": "استُخدمت بيانات أسنان عامة من الرياض لعام 2019 في أبحاث التنبؤ بعدم الحضور، ثم في دراسة استعادية أحدث عن ترتيب المواعيد بحسب الدقائق المجدولة المعرضة للغياب. لا يدّعي نَبض ابتكار نموذج تنبؤ جديد؛ بل يركز على سيناريوهات تشغيلية لا تتجاوز الطاقة وما يجب قياسه في تجربة محلية مستقبلية. نتائج الدراسات المنشورة ليست أثرًا مقاسًا لهذا النموذج أو لمنشأة سعودية بعينها.",
        "pilot_title": "من السيناريو إلى تجربة مسؤولة", "pilot_copy": "استخدمي خطة القياس مع مسؤول التشغيل والجانب السريري والخصوصية والتحليل قبل أي تجربة حية. أبقوا الرعاية المعتادة، وحددوا محليًا آخر وقت يمكن فيه إعادة شغل الموعد، وأوقفوا التجربة عند تجاوز ضوابط الطاقة أو الإتاحة أو عبء العمل.",
        "pilot_design_title": "تصميم تقييم مقترح", "pilot_design": "إذا وافق الفريق وكان ذلك ممكنًا، قارِنوا السياسات الأربع عبر تطبيق مرحلي أو توزيع عشوائي على مستوى يوم العيادة، مع تسجيل الخطة مسبقًا. تستمر التذكيرات المعتادة للجميع؛ ويُقيّم فقط أي تحسين معتمد. حلّلوا حسب المجموعة المخصصة، وراعوا تجمّع النتائج حسب اليوم أو مقدم الخدمة، واعرضوا عدم اليقين. إذا تعذر التوزيع العشوائي، فصِفوا المقارنة بأنها رصدية ولا تنسبوا إليها أثرًا سببيًا.",
        "pilot_download": "تنزيل خطة قياس التجربة (CSV)", "pilot_table": "مقاييس التجربة وتعريفاتها", "pilot_guard": "لا ترفعي بيانات مرضى إلى هذا العرض التجريبي. استخدمي فقط بيانات تشغيلية مصرحًا بها، محدودة ومنزوعة الهوية، داخل بيئة محكومة. لا تستخدمي المحاكي للجدولة الحية أو لاتخاذ قرار يخص مريضًا بعينه.",
        "pilot_metric": "المقياس", "pilot_definition": "التعريف التشغيلي", "pilot_denominator": "المقام / وحدة القياس", "pilot_frequency": "وتيرة المراجعة", "pilot_owner": "المسؤول المقترح",
        "author": "مشروع ضمن ملف أعمال ليان السارف · الإتاحة نتيجة تشغيلية.",
    },
}

st.session_state.setdefault("lang", "en")
choice = st.sidebar.selectbox(COPY[st.session_state.lang]["lang"], ["English", "العربية"], index=0 if st.session_state.lang == "en" else 1)
lang = "ar" if choice == "العربية" else "en"
if lang != st.session_state.lang:
    st.session_state.lang = lang
    st.rerun()
t = COPY[lang]

st.markdown("""
<style>
:root{--ink:#122532;--teal:#146C70;--blue:#357C8A;--coral:#D8735F;--sand:#D6AF79;--paper:#F4F6F2;--line:#DCE4DF;--muted:#65757D}
.stApp{background:radial-gradient(ellipse at 88% 0%,#deece7,transparent 35%),var(--paper);color:var(--ink)}
[data-testid=stSidebar]{background:#E7EFEC;border-right:1px solid var(--line)}
.block-container{max-width:1450px;padding-top:1.5rem;padding-bottom:2rem}
h1,h2,h3{color:var(--teal)!important;letter-spacing:-.025em}
.hero{background:linear-gradient(115deg,#102D3B,#146C70 68%,#285867);color:#F7FAF8;padding:32px 36px;border-radius:23px;margin-bottom:18px;box-shadow:0 16px 40px #102d3b20;position:relative;overflow:hidden}
.hero:after{content:'◉';position:absolute;right:4%;top:-70px;font:300px Georgia;color:#ffffff0d;pointer-events:none}
.brand{color:#E9C98F;font-size:14px;font-weight:700;letter-spacing:.24em}.sub{color:#B9D1D0;font-size:11px;letter-spacing:.16em;margin-top:6px}.title{font:700 clamp(31px,4vw,50px)/1.1 Georgia,serif;white-space:pre-line;margin:24px 0 12px}.lede{color:#E0EBE9;max-width:850px;font-size:16px}.badge{display:inline-block;border:1px solid #e9c98f66;color:#F0D8AA;border-radius:999px;padding:8px 12px;font-size:11px;margin-top:17px}
[data-testid=stMetric]{background:#fff;border:1px solid var(--line);border-radius:15px;padding:16px;box-shadow:0 5px 20px #12253208}[data-testid=stMetricLabel]{color:var(--muted)!important}[data-testid=stMetricValue]{color:var(--teal)!important;font-family:Georgia,serif!important;font-weight:700}
[data-testid="stSidebar"] label,[data-testid="stSidebar"] [data-testid="stWidgetLabel"],[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p{color:var(--ink)!important;opacity:1!important}
[data-testid="stTabs"] button{color:var(--ink)!important}[data-testid="stTabs"] button[aria-selected="true"]{color:var(--teal)!important;border-bottom-color:var(--coral)!important}
.callout{background:#fff;border:1px solid var(--line);border-left:4px solid var(--sand);padding:15px 17px;border-radius:12px;color:#485961;font-size:13px}.guard{background:#FCEEEA;border:1px solid #F0D1C9;border-left:4px solid var(--coral);padding:15px 17px;border-radius:12px;color:#583F39;font-size:13px}.sig{border-top:1px solid var(--line);margin-top:24px;padding-top:14px;color:var(--muted);font-size:12px}
[dir=rtl] .hero{text-align:right}[dir=rtl] .hero:after{right:auto;left:4%}
</style>
""", unsafe_allow_html=True)
if lang == "ar":
    st.markdown("<style>[data-testid='stAppViewContainer'],[data-testid='stSidebar']{direction:rtl;text-align:right}[data-testid='stSidebar']{border-right:0;border-left:1px solid #DCE4DF}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.subheader(t["inputs"])
    days = st.slider(t["days"], 14, 90, 30, step=1)
    capacity = st.slider(t["cap"], 20, 400, 120, step=10)
    utilization = st.slider(t["util"], .60, 1.0, .92, step=.01)
    no_show = st.slider(t["noshow"], .02, .40, .18, step=.01)
    cancellation = st.slider(t["cancel"], .01, .20, .055, step=.005)
    reach = st.slider(t["reminder"], .2, 1.0, .82, step=.02)
    effect = st.slider(t["effect"], 0.0, .40, .15, step=.01)
    conversion = st.slider(t["convert"], 0.0, 1.0, .25, step=.05)
    early_share = st.slider(t["early"], 0.0, 1.0, .62, step=.02)
    fill = st.slider(t["fill"], 0.0, 1.0, .58, step=.02)
    waitlist = st.slider(t["waitlist"], 0, 50, 12)
    runs = st.select_slider(t["runs"], options=[100, 200, 400, 800], value=400)

s = Scenario(days=days, daily_capacity=capacity, booked_utilization=utilization, no_show_rate=no_show, cancellation_rate=cancellation, early_cancellation_share=early_share, reminder_reach=reach, reminder_effect=effect, conversion_to_early_cancel=conversion, waitlist_per_day=waitlist, waitlist_fill_probability=fill, runs=runs)
st.markdown(f'<div class="hero"><div class="brand">◉ {t["brand"]}</div><div class="sub">{t["sub"]}</div><div class="title">{t["title"]}</div><div class="lede">{t["lede"]}</div><div class="badge">{t["demo"]}</div></div>', unsafe_allow_html=True)

tabs = st.tabs(t["tabs"])
with tabs[0]:
    st.subheader(t["decision"])
    summary, deltas = compare_policies(s)
    combined_name = "Reminder + waitlist"
    d_visits = deltas.loc[(deltas.policy.eq(combined_name)) & deltas.metric.eq("additional_completed_visits")].iloc[0]
    d_unused = deltas.loc[(deltas.policy.eq(combined_name)) & deltas.metric.eq("fewer_unused_slots")].iloc[0]
    d_noshow = deltas.loc[(deltas.policy.eq(combined_name)) & deltas.metric.eq("no_show_rate_change_pp")].iloc[0]
    base_util = summary.loc[(summary.policy.eq("Current workflow")) & summary.metric.eq("capacity_utilization"), "mean"].iloc[0]
    policy_util = summary.loc[(summary.policy.eq(combined_name)) & summary.metric.eq("capacity_utilization"), "mean"].iloc[0]
    cards = st.columns(4)
    cards[0].metric(t["added"], f"{d_visits['mean']:+,.0f}", f"{d_visits['p05']:+,.0f} to {d_visits['p95']:+,.0f} · {t['ci']}")
    cards[1].metric(t["unused"], f"{d_unused['mean']:+,.0f}", f"{d_unused['p05']:+,.0f} to {d_unused['p95']:+,.0f} · {t['ci']}")
    cards[2].metric(t["noshow_delta"], f"{d_noshow['mean']:+.1f} pp", f"{d_noshow['p05']:+.1f} to {d_noshow['p95']:+.1f} · {t['ci']}")
    cards[3].metric(t["util_delta"], f"{(policy_util-base_util)*100:+.1f} pp", f"{base_util:.1%} → {policy_util:.1%}")
    left, right = st.columns([1.2, 1], gap="large")
    with left:
        st.subheader(t["completed"])
        plot = summary[summary.metric.eq("completed_visits")].copy()
        policy_labels = {"Current workflow": t["current"], "Reminder only": t["reminder_only"], "Waitlist only": t["waitlist_only"], combined_name: t["proposed"]}
        plot["label"] = plot.policy.map(policy_labels)
        order = [policy_labels[name] for name in policy_labels]
        colors = ["#357C8A", "#D6AF79", "#73A9A0", "#D8735F"]
        fig = px.bar(plot, x="label", y="mean", error_y=plot["p95"]-plot["mean"], error_y_minus=plot["mean"]-plot["p05"], color="label", category_orders={"label": order}, color_discrete_sequence=colors)
        fig.update_layout(showlegend=False, yaxis_title=t["range"], xaxis_title=t["policy_axis"], xaxis_tickangle=-12, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=5,r=5,t=12,b=5), height=360)
        st.plotly_chart(fig, width="stretch", config={"displayModeBar":False})
    with right:
        st.subheader(t["occupancy"])
        utilization_plot = summary[summary.metric.eq("capacity_utilization")].copy()
        utilization_plot["label"] = utilization_plot.policy.map(policy_labels)
        fig = px.bar(utilization_plot, x="label", y="mean", color="label", category_orders={"label": order}, color_discrete_sequence=colors, range_y=[0,1])
        fig.update_layout(showlegend=False, yaxis_tickformat=".0%", yaxis_title=t["range"], xaxis_title=t["policy_axis"], xaxis_tickangle=-12, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=5,r=5,t=12,b=5), height=360)
        st.plotly_chart(fig, width="stretch", config={"displayModeBar":False})
    policy_filled = summary.loc[(summary.policy.eq(combined_name)) & summary.metric.eq("waitlist_filled"), "mean"].iloc[0]
    st.info(f"{t['recovered']}: {policy_filled:,.0f}")
    st.markdown(f'<div class="guard">{t["notpromise"]}</div>', unsafe_allow_html=True)

with tabs[1]:
    st.subheader(t["sens_title"])
    st.caption(t["sens_copy"])
    target_max = min(1000, days * capacity)
    target = st.slider(t["target"], 0, target_max, min(100, target_max), step=10, help=t["target_help"])
    effects = [0.0, .10, .20, .30, .40]
    fills = [0.0, .25, .50, .75, 1.0]
    matrix = []
    expected_matrix = []
    for e in effects:
        row = []
        expected_row = []
        for f in fills:
            scenario = Scenario(days=days,daily_capacity=capacity,booked_utilization=utilization,no_show_rate=no_show,cancellation_rate=cancellation,early_cancellation_share=early_share,reminder_reach=reach,reminder_effect=e,conversion_to_early_cancel=conversion,waitlist_per_day=waitlist,waitlist_fill_probability=f,runs=min(runs,200),seed=20261209)
            _, d = compare_policies(scenario)
            result = d.loc[(d.policy.eq(combined_name)) & d.metric.eq("additional_completed_visits")].iloc[0]
            row.append(float(result["p05"]))
            expected_row.append(float(result["mean"]))
        matrix.append(row)
        expected_matrix.append(expected_row)
    heat=pd.DataFrame(matrix,index=[f"{v:.0%}" for v in effects],columns=[f"{v:.0%}" for v in fills])
    heat.index.name=t["effect_axis"]
    heat.columns.name=t["fill_axis"]
    fig=px.imshow(heat,text_auto=".0f",aspect="auto",color_continuous_scale=["#EEF2ED","#73A9A0","#146C70"])
    fig.update_layout(coloraxis_colorbar_title=t["extra"],height=430,margin=dict(l=8,r=8,t=12,b=8))
    fig.update_traces(text=[[f"{value:.0f}{' ✓' if value >= target else ''}" for value in row] for row in matrix])
    st.plotly_chart(fig,width="stretch",config={"displayModeBar":False})
    passed = sum(value >= target for row in matrix for value in row)
    frontier_cols = st.columns([1, 2])
    frontier_cols[0].metric(t["frontier_metric"], f"{passed} / 25")
    frontier_cols[1].caption(t["frontier_caption"])
    frontier_data = pd.DataFrame([
        {t["effect_axis"]: f"{e:.0%}", t["fill_axis"]: f"{f:.0%}", t["expected_uplift"]: expected_matrix[i][j], t["lower_tail"]: matrix[i][j], t["target_column"]: target, t["clears_target"]: matrix[i][j] >= target}
        for i, e in enumerate(effects) for j, f in enumerate(fills)
    ])
    st.download_button(t["frontier_download"], data=frontier_data.to_csv(index=False).encode("utf-8-sig"), file_name="nabdh-decision-frontier.csv", mime="text/csv")
    st.markdown(f'<div class="guard">{passed} {t["frontier_result"]}. {t["frontier_note"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="callout">{t["problem_copy"]}</div>',unsafe_allow_html=True)

with tabs[2]:
    st.subheader(t["problem"])
    st.markdown(f'<div class="callout">{t["problem_copy"]}</div>',unsafe_allow_html=True)
    st.subheader(t["assumptions"])
    st.markdown(f'<div class="guard">{t["guard"]}</div>',unsafe_allow_html=True)
    st.subheader(t["measurement"])
    st.write(t["measures"])
    st.subheader(t["source"])
    st.markdown(f'{t["source_copy"]}  \n\n[Original Riyadh dental appointment study and public dataset](https://peerj.com/articles/cs-1147/) · [Later retrospective study using the same dataset](https://pmc.ncbi.nlm.nih.gov/articles/PMC13763047/) · [Saudi Ministry of Health appointment service](https://www.moh.gov.sa/en/eservices/sehhaty/pages/appointment-booking-on-sehhaty.aspx)')

with tabs[3]:
    st.subheader(t["pilot_title"])
    st.caption(t["pilot_copy"])
    st.subheader(t["pilot_design_title"])
    st.write(t["pilot_design"])
    if lang == "ar":
        pilot_rows = [
            ["معدل إكمال المواعيد", "المواعيد المؤهلة التي حضرها المراجع ÷ جميع المواعيد المؤهلة المخصصة لمجموعة الدراسة", "المواعيد المجدولة المؤهلة", "أسبوعيًا", "التشغيل والتحليلات"],
            ["عدم الحضور غير القابل لإعادة الشغل", "لم يحضر ولم يلغ قبل حد إعادة الشغل المحلي ÷ المواعيد المؤهلة", "المواعيد المجدولة المؤهلة", "أسبوعيًا", "تشغيل العيادة"],
            ["معدل الإلغاء المبكر", "المواعيد الملغاة قبل حد إعادة الشغل المحلي ÷ المواعيد المؤهلة", "المواعيد المجدولة المؤهلة", "أسبوعيًا", "مسؤول الجدولة"],
            ["إكمال المواعيد المعاد عرضها", "المواعيد المتاحة التي قُبلت لاحقًا واكتملت ÷ المواعيد المعروضة على قائمة الانتظار", "المواعيد المتاحة المعروضة", "أسبوعيًا", "مسؤول الجدولة"],
            ["مدة الوصول للرعاية", "وسيط الأيام من تسجيل طلب الموعد حتى الموعد؛ ولا تُجزّأ النتائج إلا بموافقة وبحجم آمن", "طلبات الحجز المؤهلة", "شهريًا", "مسؤول الإتاحة والجودة"],
            ["جهد الموظفين", "دقائق العمل المستخدمة في تحسين التذكير وإدارة قائمة الانتظار", "يوم العيادة وإعادة الشغل المكتملة", "أسبوعيًا", "تشغيل العيادة"],
            ["ضابط الطاقة", "أيام تجاوز الطلب المجدول أو الزيارات المكتملة للطاقة الفعلية المجهزة؛ الهدف صفر", "أيام عمل العيادة", "يوميًا", "مسؤول التشغيل السريري"],
            ["مراقبة فروق الإتاحة", "فروق مجمعة ومحددة مسبقًا في الإكمال ومدة الوصول، تراجع وفق حوكمة الخصوصية", "فئة معتمدة × مجموعة الدراسة", "شهريًا", "الجودة والخصوصية"],
        ]
    else:
        pilot_rows = [
            ["Appointment completion rate", "Eligible appointments attended / eligible appointments assigned to a study group", "Eligible scheduled appointments", "Weekly", "Clinic operations + analytics"],
            ["Unreassigned no-show rate", "Did not attend and did not cancel before the local refill cutoff / eligible appointments", "Eligible scheduled appointments", "Weekly", "Clinic operations"],
            ["Early-cancellation rate", "Appointments cancelled before the local refill cutoff / eligible appointments", "Eligible scheduled appointments", "Weekly", "Scheduling lead"],
            ["Released-slot completion rate", "Released slots later accepted and completed / released slots offered to the waitlist", "Released slots offered", "Weekly", "Scheduling lead"],
            ["Patient access time", "Median days from documented request to appointment; stratify only where approved and sufficiently aggregated", "Eligible booking requests", "Monthly", "Access / quality lead"],
            ["Staff effort", "Staff minutes spent on the intervention and waitlist process", "Clinic-day and completed refill", "Weekly", "Clinic operations"],
            ["Capacity guardrail", "Days where scheduled demand or completed visits exceed staffed physical capacity; target is zero", "Clinic-days", "Daily", "Clinical operations lead"],
            ["Access disparity monitor", "Pre-specified aggregate differences in completion and access time, reviewed under privacy governance", "Approved subgroup and study arm", "Monthly", "Quality + privacy lead"],
        ]
    plan = pd.DataFrame(pilot_rows, columns=[t["pilot_metric"], t["pilot_definition"], t["pilot_denominator"], t["pilot_frequency"], t["pilot_owner"]])
    st.dataframe(plan, width="stretch", hide_index=True)
    st.download_button(t["pilot_download"], data=plan.to_csv(index=False).encode("utf-8-sig"), file_name="nabdh-pilot-measurement-plan.csv", mime="text/csv")
    st.markdown(f'<div class="guard">{t["pilot_guard"]}</div>', unsafe_allow_html=True)

st.markdown(f'<div class="sig">◉ &nbsp; {t["author"]}</div>',unsafe_allow_html=True)
