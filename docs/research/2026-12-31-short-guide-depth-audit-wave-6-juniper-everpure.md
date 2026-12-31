# December 31, 2026 — short-guide depth audit, Juniper and Everpure

## Evidence and scope

Reviewed seven genuine short active guides (roughly 695–944 whitespace-delimited words including resource lists before expansion) on December 31. Current public issuer pages were opened individually. Existing review-required states, catalog versions, blueprint dates, external source records and eligibility claims remain unchanged. No exam recalls, paid preparation resources, hardware tests or private content were accessed.

| Guide | Current public scope verified | Limits |
|---|---|---|
| [JN0-281](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14349) | Data-center architecture, switching/VLANs, protocol-independent routes, OSPF/BGP, high availability | Junos baseline and hardware-dependent behavior must be confirmed; no physical/simulated lab |
| [JN0-683](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14351) | Deployment/telemetry, L3 fabric, VXLAN, EVPN, DCI, multitenancy and security | Feature support varies by release and platform; lab not executed |
| [FAAA_005](https://www.everpuredata.com/partners/certifications/flasharray-architect-associate.html) | Role qualification, architecture, lifecycle, Pure1 and positioning | Current linked detail access-controlled; older FAAA_004 not current |
| [FAAP_004](https://www.everpuredata.com/partners/certifications/flasharray-architect-professional.html) | Advanced design, integration and positioning | Public 2024 guide dated; current guide gated |
| [FBAA_004](https://www.everpuredata.com/partners/certifications/flashblade-architect-associate.html) | FlashBlade qualification, architecture, lifecycle and positioning | Public guide dated; check current models and contracts |
| [FBAP_004](https://www.everpuredata.com/partners/certifications/flashblade-architect-professional.html) | Scalable, high-performance design and integration | Older public guide and current hardware examples not interchangeable |
| [Pure1 Professional Academy activity](https://customeracademy.purestorage.com/student/activity/3767869-certification-pp) | Fleet/capacity, lifecycle, security, AI workflows | P1P vs Certification-PP identifier unconfirmed; protected course and labs not accessed |

Technical behavior was cross-checked with Juniper's [centrally routed fabric example](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/example/evpn-vxlan-irb-within-data-center.html), [symmetric IRB overview](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/topic-map/evpn-sym-t2-routing-ov.html), [Type 5 route overview](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/evpn-route-type5-understanding.html), and [DCI stitching reference](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/symm-t2-seamless-stitch.html). Product-level context checked against the issuer's [FlashArray family overview](https://www.everpuredata.com/products/block-file-object-storage.html), [About FlashBlade](https://support.everpuredata.com/r/nvidia/about-flashblade) and the existing support portals. Technical documentation does not define exam scope; review-required guides link to their existing documentation portals. Synthetic calculations use explicit assumptions, not product benchmark results. Verify current interfaces, features, models, release, support, entitlements and access.

## Changes

Added applied learning sections, domain- or role-aligned examples, paper exercises, specific term definitions and eight original numbered question/answer checkpoints per guide (56 total). No actual test items or restricted training reproduced. The four architecture role summaries and Pure1 Academy description do not establish a complete current weighted map; the new context is deliberately labeled practical role depth. The read-time floor is not a quality target.

Validation: source comparison and structural checks before the PR; repository and Pages build/validation required to pass at the exact PR head before merge. No local product lab or device testing.
