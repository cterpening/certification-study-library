---
exam_code: JN0-106
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# JN0-106 Junos, Associate (JNCIA-Junos) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

These are the seven issuer objective groups. Check the operating system version before using a lab. [Access and preparation notes](../docs/references/juniper.md)

**Preparation** — No prerequisite certification.

**VERIFY CURRENT.** Pearson VUE, English. 65 multiple-choice questions in 90 minutes. JN0-106 lists Junos OS 21.2. Use that version for version-sensitive practice. The certification lasts three years. [Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Networking Fundamentals](#domain-1) | — | 11 |
| [Junos OS Fundamentals](#domain-2) | — | 5 |
| [User Interfaces](#domain-3) | — | 7 |
| [Configuration Basics](#domain-4) | — | 8 |
| [Operational Monitoring and Maintenance](#domain-5) | — | 6 |
| [Routing Fundamentals](#domain-6) | — | 7 |
| [Routing Policy and Firewall Filters](#domain-7) | — | 6 |

## Networking Fundamentals {#domain-1}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 1 · Addressing and forwarding {#practice-1}

An Ethernet switch uses link-layer addresses within its segment. A router uses the destination IP prefix. The most specific matching installed prefix determines which path is used. Choose a subnet large enough for its hosts and reserve room for growth. Distinguish traffic classification from a guarantee of delivery. [Junos OS Architecture Overview](https://www.juniper.net/documentation/us/en/software/junos/junos-overview/topics/concept/junos-software-architecture.html)

**Try it** — Compare 192.0.2.62 and 192.0.2.66 against 192.0.2.0/26 and a default route.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Shared media** — Sketch which ports see a broadcast and which links can experience contention. Separate VLAN boundaries from physical links.
- [ ] **Device roles** — Trace a same-subnet exchange and a routed one. Mark where a forwarding decision uses an IP prefix.
- [ ] **Frame delivery** — Annotate source and destination MAC addresses on both sides of a routed hop.
- [ ] **Neighbor discovery** — Compare an IPv4 ARP entry with an IPv6 neighbor entry and explain what address was resolved.
- [ ] **Address planning** — Apply a mask to two host addresses to decide whether a gateway is required.
- [ ] **Protocol families** — Compare 32-bit and 128-bit addresses. Verify that both families have their own working route.
- [ ] **Prefix boundaries** — Split a /24 into adjacent /25 networks, then determine why only aligned ranges can be summarized safely.
- [ ] **Bit arithmetic** — Write 192 as 11000000 and use its two leading ones to explain the final octet of a /26 mask.
- [ ] **Prefix selection** — Compare a covering route with a more specific route for the same destination.
- [ ] **Queueing** — Assign delay-sensitive voice and bulk transfers to competing queues. Identify which traffic can tolerate extra delay.
- [ ] **Connection state** — Contrast a TCP connection with independent UDP datagrams. Decide where reliability must be provided.


## Junos OS Fundamentals {#domain-2}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 2 · Junos architecture {#practice-2}

The Routing Engine processes control information and determines forwarding entries. The Packet Forwarding Engine uses installed information for transit traffic. Separate control-plane observations, normal forwarding and traffic requiring additional processing. [Junos OS Architecture Overview](https://www.juniper.net/documentation/us/en/software/junos/junos-overview/topics/concept/junos-software-architecture.html)

**Try it** — Draw one packet addressed to the device and another passing through it.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **System components** — Draw the management, routing and packet-processing responsibilities separately.
- [ ] **Plane separation** — Explain how previously installed forwarding information can differ from a newly computed route during convergence.
- [ ] **RE and PFE** — Assign route calculation to the Routing Engine and ordinary packet lookup to the Packet Forwarding Engine.
- [ ] **Transit path** — Trace a packet addressed to another host using the installed next hop.
- [ ] **Local processing** — Contrast traffic handled by the forwarding path with a packet requiring control-plane attention.


## User Interfaces {#domain-3}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 3 · Configuration interfaces {#practice-3}

Operational mode inspects the running device. Configuration mode edits a hierarchical candidate whose changes become active on commit. Use help and filtered output to locate the relevant hierarchy, compare candidate and active configuration and review rollback options before approval. [CLI Overview](https://www.juniper.net/documentation/us/en/software/junos/cli/topics/topic-map/cli-overview.html)

**Try it** — Compare a mock candidate diff with an active interface summary and the last successful commit.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Command context** — Identify the operational and configuration prompts and use context help to predict the available actions.
- [ ] **Readable output** — Compare a filtered interface summary with full output to identify what the filter hides.
- [ ] **Staged changes** — Compare a candidate change with the active state before deciding whether to commit.
- [ ] **Configuration history** — Explain why loading an older candidate and activating that candidate are separate decisions.
- [ ] **File scope** — Record whether a saved configuration represents a subtree or the entire device.
- [ ] **Load strategy** — Predict which settings survive a merge compared with replacement. Compare the candidate before applying anything.
- [ ] **Web interface** — Match a J-Web status panel with the same operational state in a CLI report.


## Configuration Basics {#domain-4}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 4 · Initial settings {#practice-4}

Interface properties, administrative identities and management services belong to different configuration branches. Shared configuration groups can influence effective values. Plan restricted login classes, authentication, time synchronization, monitoring, log destinations and a verified rescue configuration together. [CLI Overview](https://www.juniper.net/documentation/us/en/software/junos/cli/topics/topic-map/cli-overview.html)

**Try it** — Compare the selected time source and clock state with the log collector before correlating changes.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Initial state** — List the model, installed release and management settings to verify before relying on defaults.
- [ ] **Role separation** — Compare an observer with an authorized operator and document the minimum login class needed for each.
- [ ] **Logical units** — Match physical link state with logical addressing. A working cable alone cannot establish IP reachability.
- [ ] **Inheritance** — Compare shared group values with an interface-specific override. Inspect effective settings.
- [ ] **Management services** — Associate clock consistency with NTP, counters with SNMP and dated events with system logging.
- [ ] **Off-device archives** — Check timestamps and retention of saved copies and identify the owner of a restore test.
- [ ] **Diagnostic detail** — Distinguish routine event records from targeted tracing. Limit the interval and protect collected data.
- [ ] **Known-good state** — Choose a verified recovery configuration and explain why a recent untested change is a poor fallback.


## Operational Monitoring and Maintenance {#domain-5}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 5 · Operational maintenance {#practice-5}

Interface counters describe accumulated behavior. Comparing time-separated snapshots distinguishes historical errors from an active problem. Record software version, interface state and known recovery options before an approved upgrade. Compare the same signals after the maintenance window. [CLI Overview](https://www.juniper.net/documentation/us/en/software/junos/cli/topics/topic-map/cli-overview.html)

**Try it** — Compare readings of 400 at 10:00 and 400 at 10:10 while traffic increases and the counter has not reset.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Operational evidence** — Compare a point-in-time report with a short observation interval.
- [ ] **Interface counters** — Calculate error deltas between samples rather than interpreting a lifetime total as a current rate.
- [ ] **Path evidence** — Distinguish end-to-end reachability from per-hop observations. A missing response may reflect filtering.
- [ ] **Software lifecycle** — Check supported upgrade paths, free space, backups and recovery plans for the exact hardware.
- [ ] **Power planning** — Distinguish an orderly shutdown from a restart and check dependencies before either operation.
- [ ] **Account continuity** — Identify the approved recovery owner, identity verification and audit requirements without attempting a reset.


## Routing Fundamentals {#domain-6}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 6 · Routing and forwarding tables {#practice-6}

A routing table contains candidate routes. The active selection supplies forwarding information. Route preference compares sources for the same prefix while longest match selects among installed prefixes. Check the routing instance and prefix first, then compare eligible routes and next-hop resolution. [Junos OS Architecture Overview](https://www.juniper.net/documentation/us/en/software/junos/junos-overview/topics/concept/junos-software-architecture.html)

**Try it** — Compare an installed aggregate with a more specific route learned from a different source.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Next-hop resolution** — Follow the destination lookup through the selected next hop to the outgoing interface.
- [ ] **Route state** — Compare candidate routes in the routing table with the active entries installed for forwarding.
- [ ] **Preference** — For equally specific routes compare protocol preferences before considering protocol-specific tie breakers.
- [ ] **Separate routing contexts** — Show how two instances can contain the same prefix but select different next hops.
- [ ] **Fixed paths** — Check what happens to an explicitly configured route when its next hop cannot be resolved.
- [ ] **Adaptive routing** — Decide when a changing topology warrants dynamic route exchange instead of manual updates.
- [ ] **Route verification** — Predict the active route after an approved change, then compare the planned and observed next hops.


## Routing Policy and Firewall Filters {#domain-7}

[Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354)

### 7 · Policy and packet handling {#practice-7}

Import policy governs routes entering the routing table. Export policy governs advertisements from it. A firewall filter evaluates packets rather than route announcements. Review ordered terms, matching conditions, actions and the protocol’s default behavior for unmatched routes. [Understanding Routing Policies](https://www.juniper.net/documentation/us/en/software/junos/routing-policy/topics/concept/policy-routing-policies-overview.html)

**Try it** — Trace a representative prefix through local selection, export eligibility and the neighboring import decision.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Policy direction** — Identify whether a decision applies to routes entering the routing table or being advertised from it.
- [ ] **Evaluation order** — Trace an example route through ordered terms and record the effect of the first terminating action.
- [ ] **Matching and action** — Separate the prefix condition from the action taken when it matches.
- [ ] **Traffic handling** — Compare an interface filter affecting packets with routing policy affecting route distribution.
- [ ] **Reverse-path validation** — Explain why an asymmetric return route matters when assessing a strict source-path check.
- [ ] **Observation** — Compare filter counters and advertised routes separately to establish which policy changed behavior.


## Hands-on lab

A routing table contains active paths for 192.0.2.0/24 through A and 192.0.2.128/25 through B, plus a default through C.

Predict the next hop for 192.0.2.20, 192.0.2.130 and 198.51.100.2. Remove the narrower prefix on paper and repeat.

**Expected reasoning** — The first pass uses A, B and C by longest matching prefix. After withdrawal .130 follows the remaining /24 through A. Check that the chosen route also reached the forwarding table.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — A destination follows the default path although a nearby subnet has a specific route. Why?
2. [Practice 2](#practice-2) — An administrator can reach the management interface but a transit application still fails. Why?
3. [Practice 3](#practice-3) — A candidate shows the new address but operational output still shows the previous one. Why?
4. [Practice 4](#practice-4) — A device sends events with inconsistent timestamps. Which prerequisite should be checked first?
5. [Practice 5](#practice-5) — An interface reports 400 errors after an upgrade. Is the fault still active?
6. [Practice 6](#practice-6) — A less-preferred source supplies the path for a specific destination. Is that necessarily wrong?
7. [Practice 7](#practice-7) — A local route is active but the neighboring router does not learn it. What should be reviewed?

## Answers and reasoning

1. The /26 covers addresses 0 through 63 in the last octet. Only the first address matches it. The second uses the default in this example.
2. Management reachability tests a different path. Check forwarding entries, interfaces and applicable filters for the transit destination.
3. Uncommitted or rejected edits have not changed the active configuration. Check the commit outcome before proposing another change.
4. A clock offset can reorder events. Verify synchronization and effective configuration before interpreting the event sequence.
5. No additional errors appeared during that interval. Extend observation and check service behavior before attributing the historical count to the upgrade.
6. Different prefix lengths solve different decisions. The more specific matching entry can govern the packet even if the aggregate comes from a preferred source.
7. Local selection alone does not establish advertisement. Verify the protocol can export that route and inspect both policy boundaries before changing any packet filter.

## Readiness checklist

- [ ] [Networking Fundamentals](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Junos OS Fundamentals](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [User Interfaces](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Configuration Basics](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Operational Monitoring and Maintenance](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Routing Fundamentals](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Routing Policy and Firewall Filters](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and decisions

| Concept | Decision to practice |
|---|---|
| [Addressing and forwarding](#practice-1) | Choose a subnet large enough for its hosts and reserve room for growth. Distinguish traffic classification from a guarantee of delivery. |
| [Junos architecture](#practice-2) | Separate control-plane observations, normal forwarding and traffic requiring additional processing. |
| [Configuration interfaces](#practice-3) | Use help and filtered output to locate the relevant hierarchy, compare candidate and active configuration and review rollback options before approval. |
| [Initial settings](#practice-4) | Plan restricted login classes, authentication, time synchronization, monitoring, log destinations and a verified rescue configuration together. |
| [Operational maintenance](#practice-5) | Record software version, interface state and known recovery options before an approved upgrade. Compare the same signals after the maintenance window. |
| [Routing and forwarding tables](#practice-6) | Check the routing instance and prefix first, then compare eligible routes and next-hop resolution. |
| [Policy and packet handling](#practice-7) | Review ordered terms, matching conditions, actions and the protocol’s default behavior for unmatched routes. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official JN0-106 scope](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14354) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Junos OS CLI quick tour](https://www.juniper.net/documentation/us/en/software/junos/cli/topics/topic-map/getting-started.html) | Public vendor documentation. Use an authorized sandbox for hands-on work. Distinguish operational status from editing a candidate configuration. Sketch the sequence for checking a proposed change before committing it. Commands and permissions vary by platform. Avoid changes to shared network equipment. | About 30–45 minutes for reading and a paper exercise (library estimate) |
| [Junos OS route preferences overview](https://www.juniper.net/documentation/us/en/software/junos/routing-overview/topics/concept/routing-protocols-route-preferences-overview.html) | Public vendor documentation. Use an authorized sandbox for hands-on work. Compare two eligible routes to one prefix and explain why a lower preference generally wins. Then distinguish route selection from forwarding to the longest matching prefix. Confirm protocol-specific selection rules and configured policy before assuming a default. | About 20–30 minutes for reading and a paper exercise (library estimate) |
