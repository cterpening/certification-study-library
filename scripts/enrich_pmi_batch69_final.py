from pathlib import Path

items = {
    "pmi-acp-agile-certified-practitioner-pmi-acp.md": (
        """### Worked decision: recover a delivery system

A team has 12 items in progress, median cycle time of 8 days, and 6 defects escaping each release. The sponsor asks to start more work to improve throughput. Map blocked and aging work, then test whether WIP limits and explicit completion criteria shorten cycle time without increasing escaped defects. Treat shorter cycle time as a hypothesis until user outcome and quality signals improve.

**Check:** Which two signals will you inspect weekly, and what result would reverse the change?""",
        """| [PMI Authorized PMI-ACP Exam Prep Course](https://www.pmi.org/shop/tb/p-/elearning/pmi-agile-certified-practitioner-pmi-acp-exam-prep-course/el109) | PMI self-paced course; issuer says it aligns to the ECO and satisfies 21 training hours. Paid access terms vary. | about 21 hours of course; about 15 minutes to compare its outline with the ECO. |
| [PMI-ACP preparation options](https://www.pmi.org/certifications/agile-acp/exam-prep) | Official course, Study Hall and practice exam options; price/access vary. | About 15 minutes to compare scope and access. |""",
    ),
    "pmi-rmp-risk-management-professional-pmi-rmp.md": (
        """### Worked decision: choose a risk response

A supplier delay has an estimated 30% probability and $200,000 schedule impact. Simple expected monetary value is $60,000 (0.30 × $200,000), a prioritization input rather than a precise forecast. Compare a $25,000 alternate-supplier qualification with exposure, residual risk, feasibility and secondary risks. Assign an owner, trigger and response deadline; update the estimate when evidence changes. Do not multiply ordinal ratings as if calibrated dollars.

**Check:** State the assumption that most affects the decision and evidence that would update it.""",
        """| [PMI-RMP authorized prep course](https://www.pmi.org/shop/us/p-/elearning/pmi-risk-management-professional-%28pmi-rmp%29-exam-prep-course/el170) | Paid PMI course; product page describes ECO alignment and 30 education hours. Verify current access. | about 30 hours of course; about 15 minutes to compare course outline with ECO. |
| [PMI-RMP practice exam](https://www.pmi.org/shop/us/p-/elearning/pmi-on-demand-authorized-pmi-rmp-exam-prep/el198) | Paid practice resource; PMI product page describes latest-outline alignment. | Use current product duration; otherwise 30–60 minutes for one block and review. |""",
    ),
    "pmi-pba-professional-in-business-analysis-pmi-pba.md": (
        """### Worked case: trace an eligibility problem

A customer cannot complete checkout on mobile. Separate the business need (reduce abandoned purchases) from a proposed feature. Baseline abandonment by device and step; interview affected users and support; model the journey; compare form simplification with a payment-provider change. Link a measurable requirement to the need and acceptance evidence, then test with representative users. A conversion gain accompanied by worse fraud or accessibility outcomes does not meet the whole need.

**Check:** Trace a requirement from business need through acceptance evidence and name a stakeholder who can reject the measure.""",
        """| [PMI-PBA preparation course](https://ccrs.pmi.org/search/course/572591) | PMI CCRS catalog listing; provider delivery and access vary. Inspect agenda and ECO alignment before enrolling. | About 15 minutes to inspect listing; use provider-published course duration for study time. |
| [PMI-PBA credential page and linked ECO](https://www.pmi.org/certifications/business-analysis-pba) | Public current format, eligibility and domains. Linked ECO carries a 2013 copyright date; currency remains unresolved. | About 15 minutes to compare page and downloadable outline. |""",
    ),
    "pmi-sp-scheduling-professional-pmi-sp.md": (
        """### Worked case: forecast and control a schedule

A critical-path baseline is 40 workdays. After 20 elapsed days, remaining critical-path work is forecast at 25 days, making the current estimate 45 days, five later than baseline. Validate progress and remaining-duration assumptions with owners; inspect near-critical paths, calendars, constraints and approved changes. Recovery that adds resources can increase cost or handoff risk. Report forecast, variance, cause, decision and next review date together.

**Check:** What evidence could show this variance is a status-data problem rather than a genuine delay?""",
        """| [PMI Practice Standard for Scheduling, Third Edition](https://www.pmi.org/standards/scheduling-third-edition) | PMI study reference and practice guide; member access may be included, other terms vary. Supplements, but does not replace, the ECO. | About 30–45 minutes to inspect public summary and contents. |
| [PMI-SP credential page and linked ECO](https://www.pmi.org/certifications/scheduling-sp) | Current domains, exam contract, eligibility and download link for ECO; PDF target may change. | About 15 minutes to inspect page and outline. |""",
    ),
    "pmi-pmocp-pmo-certified-professional-pmi-pmocp.md": (
        """### Worked decision: prioritize a PMO portfolio

Three initiatives compete for analysts: mandatory compliance remediation due in 10 weeks; a customer portal with estimated $400k benefit at low confidence; and reporting platform with estimated $250k benefit at high confidence. Apply mandatory constraints, then compare strategic fit, dependencies, capacity, risk-adjusted outcomes and time-to-value. Do not rank on benefit alone. Record trade-off, owner and measurable outcome; revisit as confidence or capacity changes.

**Check:** Which assumption most threatens portal value, and what small evidence-gathering step could test it?""",
        """| [PMI-PMOCP official prep course](https://www.pmi.org/shop/us/p-/elearning/pmi-pmo-certified-professional-pmi-pmocp-exam-prep-course/el175) | PMI self-paced course; product page says it fulfills the 10-hour PMO education requirement. Paid access and availability vary. | about 10 hours of course; about 15 minutes to compare scope with ECO. |
| [PMI-PMOCP credential page and ECO](https://www.pmi.org/certifications/pmo-certified-professional-pmi-pmocp) | Current credential summary and linked outline; detailed products may require sign-in or purchase. | About 15 minutes to inspect route, exam and domain scope. |""",
    ),
    "pmi-cpmai-certified-professional-in-managing-ai-pmi-cpmai.md": (
        """### Worked decision: launch with data and risk controls

A support team proposes an AI classifier to route customer cases. Define service outcome and baseline, confirm permitted data use and representative coverage, and agree a human fallback for low-confidence or high-impact cases. On holdout data compare class-specific precision/recall and subgroup results, not accuracy alone. After launch monitor input and outcome drift, incidents and overrides; define rollback and retraining authority in advance.

**Check:** What evidence would stop deployment even if aggregate accuracy exceeds target?""",
        """| [PMI-CPMAI official preparation course](https://www.pmi.org/certifications/ai-project-management-cpmai) | PMI states the current credential requires its 21-hour course. Bundle and access details may change. | about 21 hours of course; about 15 minutes to compare page with 2025 ECO. |
| [PMI-CPMAI credential page and 2025 ECO](https://www.pmi.org/certifications/ai-project-management-cpmai) | Current PMI page and linked 2025 outline, distinct from older CPMAI v7. Confirm current transition and appointment terms. | About 15 minutes for public page and outline summary. |""",
    ),
}

for filename, (case, resource_rows) in items.items():
    path = Path("guides") / filename
    content = path.read_text(encoding="utf-8")
    if "### Worked decision:" not in content and "### Worked case:" not in content:
        content = content.replace("## Readiness check\n", case + "\n\n## Readiness check\n", 1)
    start = content.index("## Places to learn\n")
    end = content.index("\n**VERIFY CURRENT**", start)
    replacement = "## Places to learn\n\nThis is a curated starting point, not a complete list.\n\n| Resource | Access | Estimated time |\n|---|---|---|\n" + resource_rows + "\n"
    path.write_text(content[:start] + replacement + content[end:], encoding="utf-8")



