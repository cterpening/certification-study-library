---
exam_code: JPR-935
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# JPR-935 Juniper Security Expert (JNCIE-SEC) Lab Preparation Guide

> **Independent AI-assisted resource — limited lab-preparation guide, review required.** HPE describes JPR-935 as a six-hour practical assessment. This guide organizes the published objectives into practice workflows; it is not a substitute for the current official blueprint or a verified reproduction of the live lab. No exam lab, hardware or virtual appliance was run.

**Exam contract:** JPR-935; prerequisite JNCIP-SEC; six-hour hands-on lab delivered by Juniper Networks. HPE lists vSRX 23.2R1 and Junos Space/Security Director 23.1R1 software in the current overview. JPR-935 replaced JPR-934 in April 2024. Candidate-region scheduling and actual lab-image parity were not verified.

> **About related items:** Prerequisites and neighboring credentials provide context, but they do not extend this exam’s published objective scope.

## Objective map

| Official domain | Published practical work |
|---|---|
| Security Infrastructure | Multi-site cluster, IPsec, zones, local-host services, policies, NAT and system services |
| Security Management | Use captures, logs and session tables; implement screens; operate Security Director and custom syslog |
| Advanced Security | AppTrack, APBR, IDP database/templates, PKI and SSL forward proxy, ATP Cloud, and geographic blocking in Security Director |

## Plan the six-hour work as a dependency graph

Before configuring, convert each requirement into an observable outcome and map dependencies. A useful order is: baseline addressing and management access; interfaces/zones/routes; core policy and NAT; VPN and redundancy; advanced inspection and integrations; then verification and evidence. This order is a study heuristic, not a claim about the live lab sequence. Protect management access with a tested fallback and keep a change log.

Build a topology sheet with sites, interfaces, zones, subnets, tunnel endpoints, routing and expected flows. For each requirement, define a positive and negative test: the intended service must work, and a forbidden path must remain blocked. Track which device enforces each decision.

**Failure mode:** Spending most of the lab on a sophisticated feature before confirming base routing, management reachability and policy dependencies. A broken foundation can make several later tasks appear defective.

**Safe practice:** Use a disposable multi-node lab, snapshot before each major phase, and practice restoring from a known state. The public course/bundle details do not prove identical live exam images.

## Security infrastructure workflow

For chassis clustering, identify redundancy groups, priorities, monitored links and expected failover ownership. Juniper's [cluster configuration overview](https://www.juniper.net/documentation/us/en/software/junos/chassis-cluster-security-devices/topics/task/chassis-cluster-srx-series-creating.html) lays out platform-dependent setup requirements; the task objective is to reason about the resulting failover and traffic path, not to assume one interface mapping applies to every SRX model. For IPsec, separate peer reachability, authentication, security associations, selectors, routes and policies. Validate one site-to-site path before scaling the pattern. For zones and policies, build a matrix of source zone, destination zone, application and action; keep local-host/protocol traffic distinct from transit traffic.

NAT should be planned from address requirements. Document original and translated tuples, rule match, policy interaction and return route. Juniper's [NAT policy reference](https://www.juniper.net/documentation/us/en/software/sd-cloud/sd-cloud-user-guide/user-guide/topics/concept/about-nat-policies.html) describes source, destination and static translation in Security Director Cloud; treat its workflow and platform-specific caveats as SD Cloud context, not a universal Junos rule order. Use one-to-one, overlap or internet-access patterns only when the stated requirement calls for them. System services such as NTP, SSH and HTTPS should be scoped to management and operational needs, with permitted sources recorded.

**Decision example:** If a branch server needs inbound publication and outbound updates, draw separate inbound and outbound flows. Specify destination translation for the service, source translation for egress if required, and independent policies for each direction.

**Check:** After each service is configured, verify both its device state and a test flow. Save the before/after evidence and avoid relying only on configuration presence.

## Security management and advanced controls

Use session tables, security logs and packet captures together. A capture shows packets at an observation point; a session table shows the device's flow state; logs explain selected policy or threat decisions. Timestamp and correlate them rather than treating one as complete proof. Screens and custom syslog should be tested against known benign and test-malicious patterns in an authorized lab.

Security Director work spans onboarding, policy management, monitoring and reporting. The official [Security Director Cloud and SRX use case](https://www.juniper.net/documentation/us/en/software/jvd/jvd-data-center-ngfw-use-case/jvd-data-center-ngfw-use-case.pdf) shows discovery, logging, ATP Cloud enrollment and management tasks in a named design; it is an architecture example, not a guarantee for every product version. Verify that the device is reachable, assigned to the intended group, receives the expected policy and reports state back. A manager-side success message alone does not prove forwarding behavior.

For APBR, identify match criteria and intended path, then test a matching and nonmatching flow. For IDP, confirm database availability, policy attachment, signature behavior and logging; Juniper's [IDP signature database guidance](https://www.juniper.net/documentation/us/en/software/junos/idp-policy/topics/topic-map/security-idp-signature-database.html) notes that package synchronization and resource limits matter, including in a cluster. For SSL forward proxy, plan certificate trust, exclusions and client impact before testing a controlled TLS flow. Juniper's [SSL proxy guide](https://www.juniper.net/documentation/us/en/software/junos/application-identification/application-identification.pdf) explains that decrypted payload may be consumed by configured services such as IDP and ATP Cloud, and documents version/platform limits; verify the exact stack before applying them. For ATP Cloud, verify service entitlement, connectivity, file support and the configured response. The [SRX enrollment procedure](https://www.juniper.net/documentation/us/en/software/sd-cloud/sd-cloud-user-guide/user-guide/topics/task/enroll-device-to-atp.html) includes certificate and secure-connection setup and distinguishes cluster enrollment actions. Geographic blocking must be scoped and auditable; test expected allow/deny cases and rollback.

**Failure mode:** A security control can be configured yet ineffective because of missing entitlement, stale content, wrong policy attachment, unreachable service or unsupported platform. Build a dependency checklist instead of assuming “enabled” means “working.”

## Readiness checks

Practice these tasks under a timer: restore a multi-site baseline; prove one secure tunnel and its traffic; cause and diagnose a controlled failover; publish a policy through the manager and verify on-device; use logs/session/capture evidence to isolate a fault; implement one controlled IDP/SSL/ATP requirement; and demonstrate rollback. Score yourself on correctness, evidence, security boundaries and time used—not on commands memorized alone.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Redundancy group](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Cluster ownership unit used to reason about failover. |
| [IPsec tunnel](https://www.juniper.net/documentation/us/en/software/junos/vpn-ipsec/index.html) | Protected path whose negotiation, routes and policy must all align. |
| [Security zone](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Security boundary used to organize interface and policy behavior. |
| [Local-host traffic](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Traffic to a firewall's own services, separate from transit traffic. |
| [Security policy](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Rule expressing permitted and denied flows between contexts. |
| [NAT](https://www.juniper.net/documentation/us/en/software/junos/nat/topics/topic-map/security-nat.html) | Address mapping that must be tested with policy and return path. |
| [Session table](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Runtime flow state evidence on a security device. |
| [Packet capture](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Packet evidence at a selected observation point. |
| [Screen](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Control for detecting/handling selected traffic patterns. |
| [Security Director](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Central onboarding, policy and monitoring system. |
| [AppTrack](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Application tracking/logging objective in the advanced domain. |
| [APBR](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Policy-driven route selection for matching traffic. |
| [IDP](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Signature-based intrusion detection/prevention service. |
| [SSL forward proxy](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | TLS inspection path with certificate and exclusion requirements. |
| [ATP Cloud](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | External threat service whose entitlement and connectivity matter. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to use every item.

| Resource | Access | Estimated time |
|---|---|---|
| [JPR-935 official exam objectives](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14365) | Free public page | About 30–45 minutes to convert outcomes into a checklist |
| [JNCIE-SEC Self-Study Bundle](https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=11036&sf99695175=1) | Official bundle listing; purchase and region terms must be confirmed; includes lab-related preparation per issuer | Use the issuer's current listed duration; no separate study-time estimate published |
| [Juniper Security On-Demand](https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=10925) | Paid official course listing; page advertises labs and 365-day access; verify current price, enrollment and regional availability before purchase | 4 days as listed on the checked page; reserve additional time for lab work |
| [Junos Security Services](https://www.juniper.net/documentation/us/en/software/junos/security-services/index.html) | Free public documentation | About 3–5 hours for selected topics |
| [IDP signature database guidance](https://www.juniper.net/documentation/us/en/software/junos/idp-policy/topics/topic-map/security-idp-signature-database.html) and [Application Security guide](https://www.juniper.net/documentation/us/en/software/junos/application-identification/application-identification.pdf) | Free public docs; verify software and hardware support for the target stack | About 2–4 hours for selected signature, SSL proxy and service-dependency topics |
| [Security Director Cloud SRX use case](https://www.juniper.net/documentation/us/en/software/jvd/jvd-data-center-ngfw-use-case/jvd-data-center-ngfw-use-case.pdf) | Free public architecture example; not a universal configuration recipe | About 1–2 hours to map discovery, policy and telemetry boundaries |
| [Junos VPN/IPsec documentation](https://www.juniper.net/documentation/us/en/software/junos/vpn-ipsec/index.html) | Free public documentation | About 2–4 hours for selected topics |
| [Chassis cluster documentation](https://www.juniper.net/documentation/us/en/software/junos/chassis-cluster-security-devices/index.html) | Free public documentation | About 2–4 hours for design and operational checks |

**Scope gap:** HPE publishes high-level task outcomes and an exam software stack, but does not document current lab image parity or every task's weighting. This guide is a practice framework only. Confirm exact stack, policies and booking details with HPE before treating any workflow as current exam behavior.
