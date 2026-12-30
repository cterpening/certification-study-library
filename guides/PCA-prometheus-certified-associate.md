---
exam_code: PCA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/prometheus-certified-associate/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# PCA Prometheus Certified Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/prometheus-certified-associate/) is authoritative.

**Official objective baseline:** 2026-12-23; 5 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Observability Concepts | 18% | [Domain 1](#domain-1) |
| Prometheus Fundamentals | 20% | [Domain 2](#domain-2) |
| PromQL | 28% | [Domain 3](#domain-3) |
| Instrumentation and Exporters | 16% | [Domain 4](#domain-4) |
| Alerting & Dashboarding | 18% | [Domain 5](#domain-5) |

## Domain study prompts

### Domain 1

**Observability Concepts — 18%**

**Published competencies:**
- Metrics
- Understand logs and events
- Tracing and Spans
- Push vs Pull
- Service Discovery
- Basics of SLOs, SLAs, and SLIs

**Study task:** Use an original scenario involving Metrics; Understand logs and events; Tracing and Spans. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Observability Concepts*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Prometheus Fundamentals — 20%**

**Published competencies:**
- System Architecture
- Configuration and Scraping
- Understanding Prometheus Limitations
- Data Model and Labels
- Exposition Format

**Study task:** Use an original scenario involving System Architecture; Configuration and Scraping; Understanding Prometheus Limitations. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Prometheus Fundamentals*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**PromQL — 28%**

**Published competencies:**
- Selecting Data
- Rates and Derivatives
- Aggregating over time
- Aggregating over dimensions
- Binary operators
- Histograms
- Timestamp Metrics

**Study task:** Use an original scenario involving Selecting Data; Rates and Derivatives; Aggregating over time. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *PromQL*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Instrumentation and Exporters — 16%**

**Published competencies:**
- Client Libraries
- Instrumentation
- Exporters
- Structuring and naming metrics

**Study task:** Use an original scenario involving Client Libraries; Instrumentation; Exporters. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Instrumentation and Exporters*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 5

**Alerting & Dashboarding — 18%**

**Published competencies:**
- Dashboarding basics
- Configuring Alerting rules
- Understand and Use Alertmanager
- Alerting basics (when, what, and why)

**Study task:** Use an original scenario involving Dashboarding basics; Configuring Alerting rules; Understand and Use Alertmanager. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Alerting & Dashboarding*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied metric interpretation and failure modes

Use the [Prometheus documentation](https://prometheus.io/docs/) to connect scraping, time series, queries and alert handling. Consider a fictional service exposing a monotonically increasing HTTP request counter and a cumulative count of failed requests. A five-minute interval records 1200 requests and 36 failures across uniformly monitored replicas.

| Question | Metric/decision | Evidence |
|---|---|---|
| Is target reachable by scraper? | Target scrape health (up) | target metadata and scrape error; reachability alone doesn't establish app success |
| How many requests per second? | Counter rate over a time range | 1200/300 = 4 requests/s in simplified fixture; real queries handle time samples and counter resets |
| What fraction failed? | Failure rate divided by matching total request rate | 36/1200 = 3%; check denominator and label matching |
| Is queue depth increasing? | Gauge sampled over time | instantaneous and trend values, not counter rate |
| What is latency distribution? | Appropriate histogram or summary | bucket boundaries, aggregation constraints and quantile interpretation |
| Which operator is notified? | Alerting rule evaluates; Alertmanager groups/routes notifications | firing rule, routing, silences, destination receipt |

### Tabletop: diagnose a sudden series drop

Sketch two replicas. Both expose a total request counter; one restarts and resets its counter. Compare direct subtraction with a rate calculation that accounts for counter resets. Next add an unavailable scrape target: distinguish missing scrape samples from an actual zero request count. Build a rule that flags a sustained failure-rate threshold only when it has sufficient request volume; separately alert on missing scrape targets. Use bounded labels such as method or normalized route, not arbitrary URL/user ID. Predict an alert's pending and firing states, then trace notification routing.

**VERIFY CURRENT:** Match metric names and conventions to the fixture, verify PromQL and histogram features against deployed release; no live tests performed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. A process counter resets after restart. Why prefer rate over naïve subtraction?
2. The fictional service records 36 failures out of 1200 total requests. What is the error percentage?
3. Which type describes current in-flight requests?
4. Why is a user identifier generally a poor label for request rate?
5. The scrape target's up value is 1. Does this prove checkout transactions are healthy?
6. Why distinguish a series missing from a numeric zero value?
7. Is an alert expression evaluating true sufficient proof a human was notified?
8. Why consider request volume when alerting solely on failure percentage?

### Answer checkpoints

1. Counter-aware rate calculation handles expected counter resets; simple subtraction may misleadingly indicate negative work.
2. 3 percent. Divide failures by total requests over the same interval; ensure consistent populations.
3. Gauge, which can move up and down; verify current and trend rather than assuming monotonic accumulation.
4. Unbounded user values cause high-cardinality series and higher storage/query cost, and can reveal sensitive identifiers.
5. No. It indicates scrape success, not individual transaction outcomes. Inspect request metrics and application probes.
6. Absence may reflect scrape, instrumentation or discovery problems; zero is an actual observation. Diagnose missingness independently.
7. No. Rules may be pending, route/notification policy may suppress or group them, and downstream delivery can fail. Check notification state and destination.
8. A tiny denominator can generate misleading percentages. Add suitable volume and sustained duration criteria proportional to risk.

### Distinctions to retain

- Counter versus gauge; instant versus range query; target health versus business health.
- Aggregate compatible rates before deriving a fleet-wide ratio; avoid averaging ratios without regard to denominator.
- Prometheus evaluation and Alertmanager notification handling are distinct.

Readiness evidence: calculate fixture rate and ratio, explain restart and missingness, then outline a verified notification path.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Metrics | [Domain 1](#domain-1) |
| Understand logs and events | [Domain 1](#domain-1) |
| Tracing and Spans | [Domain 1](#domain-1) |
| Push vs Pull | [Domain 1](#domain-1) |
| Service Discovery | [Domain 1](#domain-1) |
| Basics of SLOs, SLAs, and SLIs | [Domain 1](#domain-1) |
| System Architecture | [Domain 2](#domain-2) |
| Configuration and Scraping | [Domain 2](#domain-2) |
| Understanding Prometheus Limitations | [Domain 2](#domain-2) |
| Data Model and Labels | [Domain 2](#domain-2) |
| Exposition Format | [Domain 2](#domain-2) |
| Selecting Data | [Domain 3](#domain-3) |
| Rates and Derivatives | [Domain 3](#domain-3) |
| Aggregating over time | [Domain 3](#domain-3) |
| Aggregating over dimensions | [Domain 3](#domain-3) |
| Binary operators | [Domain 3](#domain-3) |
| Histograms | [Domain 3](#domain-3) |
| Timestamp Metrics | [Domain 3](#domain-3) |
| Client Libraries | [Domain 4](#domain-4) |
| Instrumentation | [Domain 4](#domain-4) |
| Exporters | [Domain 4](#domain-4) |
| Structuring and naming metrics | [Domain 4](#domain-4) |
| Dashboarding basics | [Domain 5](#domain-5) |
| Configuring Alerting rules | [Domain 5](#domain-5) |
| Understand and Use Alertmanager | [Domain 5](#domain-5) |
| Alerting basics (when, what, and why) | [Domain 5](#domain-5) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Prometheus documentation](https://prometheus.io/docs/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Monitoring Systems and Services with Prometheus (LFS241)](https://training.linuxfoundation.org/training/monitoring-systems-and-services-with-prometheus-lfs241/) | Paid | About 20–25 hours (publisher estimate) | The public page says it teaches skills also tested by PCA and lists labs; it does not establish complete objective coverage. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/prometheus-certified-associate/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
