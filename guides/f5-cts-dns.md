---
exam_code: F5-CTS-DNS
vendor_id: f5
official_blueprint: https://education.f5.com/exams/big-ip-dns-specialist-302
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# F5 Certified Technology Specialist, BIG-IP DNS — limited study guide

> **Independent AI-assisted resource — review required.** F5 controls credential identity, objectives, version, prerequisites and booking. Read the linked blueprint as the authoritative objective source. This guide does not claim to reproduce every objective.

> **About related items:** Product concepts and component credentials support the visible credential scope; they do not add objectives to F5’s blueprint.

## Current public credential check (2026-12-23)

**Assessment:** Passing the single 302 exam awards CTS BIG-IP DNS. 90 minutes, English, test-center proctored, scaled score 245, USD $180. Blueprint and scheduling links are on the current exam page.

**Public scope:** DNS protocol operation, ZoneRunner, deployment and testing, troubleshooting, and DNS services for global application delivery.

**Prerequisites and lifecycle:** The visible 302 page identifies CTS DNS as a prerequisite for CSE Cloud. It does not state F5-CA in its visible summary; the separate linked blueprint PDF currently opens an F5 404 page, so that prior F5-CA claim cannot be verified from the PDF. Confirm the full current prerequisite checklist before planning.

No appointment, product, lab or exam was accessed.

## Objective and pathway map

The current official exam page is linked above. It provides a public minimum-qualifier summary, while its separate detailed blueprint PDF currently returns an F5 404 page. This guide maps only the accessible scope summary; detailed objectives remain a gap.

| Public scope area | Guide section | Study boundary |
|---|---|---|
| DNS protocol and records | [DNS protocol and records](#dns-protocol-and-records) | Use the record type and query context to reason about the answer expected from a DNS service. |
| Wide IPs and pools | [Wide IPs and pools](#wide-ips-and-pools) | Connect a wide IP’s name/record type to pools and candidate virtual servers for global delivery. |
| ZoneRunner and DNS services | [ZoneRunner and DNS services](#zonerunner-and-dns-services) | Understand zone administration at the level stated by the blueprint; verify exact release behavior. |
| Deployment, testing and troubleshooting | [Deployment, testing and troubleshooting](#dns-deploy-test-troubleshoot) | Test the intended resolution path, inspect health evidence, and isolate a mismatch or unhealthy target. |

## Study notes

### DNS protocol and records

Begin with the question being asked: A and AAAA return IPv4 and IPv6 addresses, CNAME aliases one name, and MX identifies mail exchangers. A zone is an authoritative set of records; a recursive resolver’s cached answer may differ from a fresh authoritative lookup until TTL expiry. For a reported mismatch, record the queried name/type, resolver, response code, answer section and TTL before changing records. F5’s [DNS profile documentation](https://my.f5.com/manage/s/article/K18522641) discusses DNS Express and DNS-related profile behavior; **VERIFY CURRENT** exact feature interactions and command syntax for the selected BIG-IP release.

### Wide IPs and pools

Model selection in layers: a wide IP represents the externally queried name and record type; it selects an eligible pool; that pool supplies candidate virtual servers. Eligibility depends on configured methods and health evidence. A returned answer can therefore be syntactically valid while routing to an unhealthy or unintended site. When reviewing a design, trace one query through name/type, selected pool, member/virtual server and monitor result; state which layer would explain an unexpected answer.

### ZoneRunner and DNS services

Treat zone editing and global traffic steering as related but separate jobs. ZoneRunner is the BIG-IP interface for zone and record administration; DNS Express serves authoritative zone data using its own operational model. DNSSEC adds authenticity/integrity checks to DNS data, while DNS64 synthesizes IPv6 answers for IPv4-only destinations in supported designs. These features have different prerequisites and failure modes; do not assume enabling one changes a wide-IP decision. Confirm supported combinations and release-specific behavior in the linked F5 profile documentation before configuration.

### Deployment, testing and troubleshooting {#dns-deploy-test-troubleshoot}

Write expected answers before testing. Compare a query to the intended record and then inspect the wide IP/pool/member health path separately. If the answer is stale, check TTL and the resolver queried; if it is unexpected, check record type and selection policy; if a site is missing, inspect monitor state and the pool’s eligibility. Capture query, time, resolver, response and relevant health evidence. Change one layer at a time in a disposable or authorized environment.

## Original practice scenario

A fictional service has two data centers and one unhealthy application pool. State what record type is requested, how the wide IP selects candidates, what monitor/health evidence matters, and how you would test both healthy and failed outcomes.

Record your reasoning, assumptions and evidence before consulting the explanation in the current F5 blueprint. This scenario is original; it is not an F5 exam item or lab reproduction.

## Applied study decisions

**Scope check, December 31, 2026:** The [issuer DNS Specialist page](https://education.f5.com/exams/big-ip-dns-specialist-302) supports DNS administration, configuration and failure investigation; the existing public scope limits remain.

**Name resolution and application availability.** Draw a synthetic path from recursive resolver to the authoritative service and the returned answer to a client. Separate DNS answer validity and caching from actual endpoint health. A Wide IP and pool design can steer answers toward appropriate available services, subject to the configured policy and supported version. The client can retain cached data under its resolver's behavior; changing an authoritative policy is not an instantaneous guarantee that every client switches.

For troubleshooting, compare DNS reply, time, expected record, resolver/authority evidence, site/pool health and application transaction result. Do not claim a successful lookup proves the application is running. **VERIFY CURRENT:** product object semantics, configuration procedure, DNSSEC and version-specific implementation.

## Scenario checks and exam distinctions

### Knowledge checks

1. A client gets the intended DNS answer but HTTPS connections fail. What has been established and what has not?
2. An authoritative site selection changes, but clients keep reaching the old site. Which behavior is relevant?
3. A pool reports a failing member while global lookup returns another site. What distinction should be made?
4. A DNS problem affects only one resolver population. What comparison helps?
5. A zone/record change is proposed for a production domain. Why validate with synthetic input and rollback?
6. A service has valid records but the underlying application is unhealthy. Is adjusting TTL the same as fixing service health?

### Answer checkpoints

1. Name resolution returned a value; application reachability, TLS and backend availability remain separate tests.
2. Resolver/client caching and TTL behavior; compare authoritative and actual resolver answers over time rather than promise immediate convergence.
3. Local endpoint/pool health and global traffic-selection policy; check the applicable scope and policy.
4. Compare authoritative and multiple resolver answers, timestamps, preceding cache behavior and network context.
5. DNS changes can affect many clients and may persist through caching; verify exact planned records and approved recovery criteria before acting.
6. No. Caching behavior and application availability solve different problems. Investigate the unhealthy service and intended steering behavior.

### Readiness checklist

- Explain each decision in terms of the stated requirement, observable evidence, and least-risk next check.
- Practice in an authorized disposable environment or use the paper exercise; do not claim live configuration results.
- Recheck the issuer and deployed product version before applying a concrete procedure.

## Key terms and phrases

| Term | Meaning |
|---|---|
| DNS | Domain Name System; resolves names to typed records and can participate in global site selection. |
| FQDN | Fully qualified domain name, the complete name queried (including all labels and the root). |
| record type | The requested data class, such as A, AAAA, CNAME, MX or TXT; query it explicitly when troubleshooting. |
| A record | A DNS record that maps a name to an IPv4 address. |
| AAAA record | A DNS record that maps a name to an IPv6 address. |
| CNAME | An alias record that points one DNS name to another canonical name. |
| zone | An authoritative administrative portion of the DNS namespace containing records. |
| ZoneRunner | BIG-IP’s zone and record administration interface; exact supported workflows vary by release. |
| wide IP | A BIG-IP DNS object representing a queried application name and record type for global selection. |
| GSLB | Global server load balancing: choosing among sites or services using policy and health inputs. |
| pool | A set of candidate virtual servers or destinations eligible for a wide-IP decision. |
| virtual server | A BIG-IP traffic endpoint with an address/service and associated behavior. |
| member | A candidate destination within a pool, whose state can affect eligibility. |
| iQuery | F5’s inter-device communication mechanism used in some BIG-IP DNS deployments; verify current topology and security behavior. |
| health monitor | A probe or observation used to determine whether a target should be considered available. |
| topology | A client/location-to-service selection policy based on mapped network or geographic data. |
| DNS Express | BIG-IP DNS authoritative service that loads and serves zone data; verify release-specific behavior. |
| DNSSEC | DNS Security Extensions, which authenticate signed DNS data and support integrity validation. |
| resolver | A DNS server that obtains or returns answers, often using cached data. |
| TTL | Time to live: how long a DNS answer may be cached before revalidation. |
| answer section | The DNS response portion containing records that answer the question asked. |
| query | A DNS request specifying a name and record type. |
| response code | The DNS result status, such as success, name error or server failure. |
| global delivery | Serving users from an appropriate site based on policy, reachability and health evidence. |
| deployment | The placement and connection of BIG-IP DNS services, authoritative data and monitored targets. |
| configuration test | A controlled check comparing expected DNS answers and health decisions with observed results. |
| troubleshooting | Isolating the layer responsible for an unexpected answer using query and health evidence. |
| 302 | F5’s BIG-IP DNS Specialist exam identifier in the current public credential path. |
| CTS | Certified Technology Specialist, the F5 credential tier containing BIG-IP DNS. |
| CSE Cloud | F5’s Cloud Solutions Expert credential; CTS DNS is a listed prerequisite path. |
| F5-CA | F5 Certified Administrator, BIG-IP; named as a prerequisite in the linked 302 blueprint. |
| blueprint | F5’s published exam scope document; it defines measured objectives, not product behavior by itself. |

<!-- # Places to learn -->

## Places to learn

This curated list is not a complete list of preparation resources.

- [F5 BIG-IP DNS Specialist (302) exam page](https://education.f5.com/exams/big-ip-dns-specialist-302) — **about 20–40 minutes** to review the public MQC summary and record its study boundaries (library estimate). The page links a separate blueprint PDF; the checked PDF URL currently opens an F5 404 page, so detailed objectives remain an explicit gap.
- [BIG-IP DNS introduction](https://education.f5.com/courses/1103) — **51 minutes** listed for two modules; this is introductory training and not full exam coverage.

**VERIFY CURRENT** product releases, component prerequisites, course access and exam scheduling with F5 before relying on volatile details.

**Review status:** review-required. No F5 portal purchase, paid enrollment, product, lab, practice test or exam appointment was accessed.
