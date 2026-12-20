# December 20, 2026 maintenance review

This is a scoped review of five objective alerts, the December transition list and the 83 failures in the [December 16 health report](https://github.com/cterpening/certification-study-library/actions/runs/49731969820). The base is main at 245d8f8. The [evidence ledger](2026-12-20-maintenance.json) records the issue memberships, sources, decisions, old or new locations, retries and review hashes. Dated full reviews remain historical.

## Objective alerts

Each cell counts issue entries. A repeated exam gets one decision in the ledger.

| Issue | Match or monitor correction | Reviewed change | Retired | Future edition | Deferred | Total |
|---|---:|---:|---:|---:|---:|---:|
| [20](https://github.com/cterpening/certification-study-library/issues/20) | 6 | 5 | 2 | 2 | 4 | 19 |
| [23](https://github.com/cterpening/certification-study-library/issues/23) | 7 | 3 | 0 | 1 | 4 | 15 |
| [28](https://github.com/cterpening/certification-study-library/issues/28) | 3 | 6 | 0 | 2 | 4 | 15 |
| [36](https://github.com/cterpening/certification-study-library/issues/36) | 1 | 7 | 0 | 1 | 4 | 14 |
| [39](https://github.com/cterpening/certification-study-library/issues/39) | 4 | 9 | 0 | 0 | 8 | 21 |
| Distinct exams | 18 | 22 | 2 | 4 | 16 | 62 |

The December workflow artifacts were available. Older artifacts were unavailable, so the October and November decisions compare the issue lists with newly fetched material and current files. They cannot reconstruct every earlier page. Matching text gives no assurance about labs or linked products.

- **Monitor repairs.** The [December 8 failure](https://github.com/cterpening/certification-study-library/actions/runs/48188247691) included a dated GH-900 skills heading and two Cisco HTTP 403 responses. GH-900 and both Cisco pages now extract locally. If the same Cisco denial recurs, the report requires manual review. Other errors still fail. Seasonal Cisco promotions and a CompTIA footer link no longer affect objectives. The Oracle Java monitor uses the direct MyLearn path and isolates its six outcomes. Snowflake’s uppercase files are recognized on case-sensitive runners. The [December 16 patch](https://github.com/cterpening/certification-study-library/actions/runs/49730349715) had treated COF-C03 as new. The same pattern affected DEA-C02 in December 8’s run.
- **Other failed runs.** The partial-result workflow change was already present on main. All nine changes recoverable from the [November 8 job](https://github.com/cterpening/certification-study-library/actions/runs/42507475670/job/128813122435) appear in the five-issue union. AZ-104 and PCAP-31-03 extracted locally. This review did not trigger a hosted workflow.
- **Deferred comparisons.** Fourteen Fortinet records combine exam details, course or pathway evidence, prerequisites and delivery limits in ways the individual monitored pages do not. The five detailed exam pages agree with the guides on timing, languages and question ranges. The other nine pages need separate course or option checks, including the announced FortiADC, FortiVoice and FortiMail WorkSpace options. For PCES-30-01 and PCEI-30-01, the dated syllabus and block item counts agree but the expanded source text needs item-by-item reconciliation with the summaries. These 16 baselines remain unchanged. Individual due tasks are in the [maintenance queue](../../config/certification-maintenance.json).
- **Future editions.** AB-100, AB-730 and AB-731 retain their current English baselines until January 11. DP-750 retains its October edition until January 14. Resource follow-up also found the January 12 AZ-120 wording update. Staged text is separate. All five dates are comparison checkpoints.

## Lifecycle decisions

The [lifecycle page](../CERTIFICATION-LIFECYCLE.md) lists the official sources and dates. For AB-210, AB-250, AB-410, AB-620, MB-500 and MB-800, the published English outline matched the staged December 18 text. PL-900 now also has dated December tasks. The current guides reflect the changed weights and wording. Earlier objective bytes are archived with their review references. AB-620 still needs confirmation of the harness rollout. The AB-210 credential lists scheduling without its earlier beta notice. No exact general availability date is inferred.

MS-102 and its expert credential retired November 30. AB-650 remains a distinct associate award. The MB-330 credential still gives February 1, 2027 even though the monitor no longer extracts that warning from its study guide. ANS-C01 retains December 31 as its last testing date, with a January 1 closure check. AWS gives January 13 for all MLA-C01 languages while older guidance gives September 28 for English. Verify the appointment. The C01 HTML remains unavailable and the English PDF responded successfully.

Snowflake’s [transition FAQ](https://publish-p93462-e887935.adobeaemcloud.com/content/dam/GenAIGES-C03FAQS.pdf) schedules GES-C03 for January 20 and GES-C02 retirement for February 28. The successor is an announced inventory entry. The library still teaches C02. NSE 4 FortiOS 8.0 is available alongside 7.6 through February 28. Check the booked version.

## Source repairs

Of 83 previously failing URLs, 20 responded on retry, 37 have verified new destinations and 26 were retained as unavailable historical evidence, removed from reading lists or redirected to existing registered resources. An additional Oracle destination brings the replacement check to 38 successful responses. Paid content was not accessed. Course times distinguish advertised durations from inconsistent visible card totals where relevant.

None of the 63 failed retry URLs remains a clickable Markdown citation in a guide. The catalog still contains 31 of those URLs to preserve dated evidence, including five older destinations whose successors have separate IDs. The MLA-C01 HTML address remains the monitored canonical identifier with its explicit failure limitation. The full collector will continue reporting unavailable sources. The wider blocked, changed and stale lists were outside this targeted pass.

## Review and validation

Coordinator checks compared direct source material and the candidate files in sequential batches of at most ten exams. Separate fresh-context AI reviewers checked lifecycle, resource, monitor and provider packets. Their findings included stale September scope claims, ambiguous contact-center agent names, course totals and unversioned CNCF links. Corrections were made and the final three scoped packets were rechecked. The ledger distinguishes review inputs from final files. These are bounded AI checks. They do not confer full rubric audit, practitioner review, listening review or lab execution.

The 209 unit tests, repository validation, generated catalog and lifecycle exports, deep-review status, shared learning-resource sync, site preparation, strict MkDocs build and generated-site validation passed locally. No issue was closed or commented on by this pass.
