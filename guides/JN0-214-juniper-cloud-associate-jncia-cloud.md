---
exam_code: JN0-214
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# JN0-214 Juniper Cloud Associate (JNCIA-Cloud) Study Guide

> **Independent AI-assisted resource — limited, legacy-version guide, review required.** HPE's [current JNCIA-Cloud overview](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) publishes the objective map and lists Contrail 22.4, OpenStack Zed, Kubernetes 1.24 and OpenShift 4.10. This is an explicitly version-frozen baseline, not a current deployment recommendation. The current framework groups JNCIA-Cloud as an additional-course category; no higher Cloud track credential is inferred here.

**Exam contract:** JN0-214; no prerequisite; Pearson VUE; 90 minutes, 65 multiple-choice questions, English. The current HPE exam list and Pearson VUE catalog list the code, but a local appointment was not checked. JN0-214 replaced JN0-213 in January 2024. The current HPE framework places JNCIA-Cloud under an additional-course category; no Cloud specialist/professional/expert exam is inferred here.

> **About related items:** Prerequisites and neighboring credentials provide context, but they do not extend this exam’s published objective scope.

## Objective map

| Official area | Published scope |
|---|---|
| Cloud Fundamentals | Public/private/hybrid deployment; SaaS/IaaS/PaaS; cloud-native architecture and automation tools |
| Cloud Infrastructure (NFV and SDN) | NFV architecture/orchestration/VNFs and SDN architecture/controllers/solutions |
| Network Virtualization | Virtual networks, underlay/overlay and MPLS-over-GRE/UDP, VXLAN, EVPN-VXLAN and GENEVE |
| Cloud Virtualization | Linux/hypervisors, KVM/QEMU, VMs, containers and Docker |
| Cloud Orchestration with OpenStack | VM lifecycle, HEAT/YAML, UI, networking plug-ins and security groups |
| Cloud Orchestration with Kubernetes | Containers, Pods, ReplicaSets, Deployments, Services, namespaces and CNI plug-ins |
| Cloud Orchestration with OpenShift | Workload lifecycle, CLI/Web UI and node/network types |

## Separate the layers

Cloud networking crosses several layers: physical transport, host hypervisor/virtual switch, tenant network, overlay encapsulation, routing and application. A VM can be healthy while its virtual interface, tenant route or overlay is wrong. A container can start while its namespace, policy or service path is broken. Diagnose the layer that owns the symptom before changing another.

NFV and SDN describe different ideas. NFV runs network functions in software on general compute; SDN separates or centralizes aspects of control and forwarding. They can be used together, but neither guarantees a specific vendor architecture. Use the objective terms to explain control/forwarding responsibilities and operational trade-offs.

**Decision example:** If two VMs on the same host communicate but cross-host traffic fails, compare virtual switch/overlay state, endpoint learning and underlay reachability. Do not begin by changing application configuration.

## Virtualization and containers

KVM/QEMU represent a Linux virtualization stack in the dated blueprint. A hypervisor hosts VM compute; virtual interfaces attach guests to virtual switching/network services. Docker containers share a host kernel model and use namespaces/cgroups and image/runtime boundaries; they are not simply small VMs. Kubernetes adds orchestration, service and scheduling abstractions beyond a container runtime.

The flyer’s versions matter. OpenStack Zed, Kubernetes 1.24, OpenShift 4.10 and Contrail 22.4 are historical baselines and may no longer reflect current upstream/vendor lifecycle or syntax. Learn the concepts and check current project docs before using commands or deployment patterns.

**Failure mode:** Treating a container network address, VM address, overlay VNI and physical address as interchangeable. Write down which layer assigns and routes each identifier.

## OpenStack, Kubernetes and OpenShift orchestration

OpenStack groups compute, network and identity services. A VM lifecycle request may allocate compute and attach one or more virtual networks; HEAT templates describe orchestration in YAML, while security groups express traffic filtering in the OpenStack context. Separate a VM creation failure from port/network attachment and from a reachable VM with an application problem.

Kubernetes schedules containers through objects. A Pod is the basic workload unit; ReplicaSets maintain replicas; Deployments manage rollout; Services provide stable access to selected Pods. Namespaces scope objects, while a CNI plug-in supplies pod networking. OpenShift workload operations also depend on control-plane and node/network roles. Do not treat these systems as interchangeable interfaces over identical networking.

**Decision example:** If a Deployment is ready but the application cannot be reached, inspect Pod status, Service selectors/endpoints, namespace policy and CNI/route evidence before restarting a VM host.

**Failure mode:** A healthy control-plane object does not prove data-plane connectivity. Confirm endpoint membership and an authorized test path.

**Safe check:** In a disposable release-matched cluster, create a minimal workload and Service, record object state and test a permitted/denied path. Do not use old exam-version commands in a current cluster without checking compatibility.

## Tunnels and overlays

An overlay carries logical network traffic over an underlay. Encapsulation adds headers and identifiers; the underlay must route the encapsulated packets and support required MTU. VXLAN and GENEVE are overlay encapsulations; EVPN can provide a control plane for endpoint learning/distribution. MPLS-over-GRE/UDP combines distinct tunnel and label layers. Do not conflate encapsulation with segmentation policy or encryption.

**Safe check:** In a lab matching the dated software context, trace one packet from guest interface to physical egress. Record source/destination at each layer, encapsulation, MTU and route lookup. For any modern platform, repeat against its current supported docs rather than applying an old command sequence.

## Readiness checks

Explain NFV versus SDN, VM versus container, hypervisor versus orchestration, underlay versus overlay and encapsulation versus encryption. Trace a cross-host virtual flow. Explain how MTU and endpoint learning can break an overlay path. List which version statements in this guide are stale-baseline warnings.


## Applied learning and practical examples

### Worked cross-layer incident

The [JNCIA-Cloud outline](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) includes cloud models, NFV/SDN, network virtualization, hosts/containers and three orchestration environments. IaaS, PaaS and SaaS divide operational responsibility; public/private/hybrid describe deployment context. NFV places network functions on virtualized software infrastructure, SDN controls/coordinates forwarding and network virtualization presents logical networks. They can coexist but are not interchangeable.

A fictional application has a VM in OpenStack and a Kubernetes service. For a VM reaching its gateway but not a peer, inspect guest IP/interface, virtual port attachment, security groups, route and overlay reachability. An Active compute instance doesn't prove a permitted network path. HEAT templates describe orchestrated resources; policy objects control allowed traffic in the appropriate environment. Consult [OpenStack documentation](https://docs.openstack.org/) for supported version-specific behavior.

For containers, a Deployment and ReplicaSet manage desired replicas, while a Service offers a stable access abstraction. Check labels/selectors, endpoint readiness and Pod networking when an app has healthy-looking replicas but no reachable endpoints. Namespaces scope objects; they are not by themselves network isolation. CNI supplies network integration; verify supported network policy for actual restrictions. Consult [Kubernetes documentation](https://kubernetes.io/docs/) and the OpenShift release documentation before using operational procedures. KVM/QEMU virtualize machines; containers share the host kernel model with runtime/isolation boundaries.

### Paper lab

Draw the VM-to-VM and Pod-Service-Pod paths, label management state, route, overlay, policy and application evidence on each. Model a healthy instance with a denied peer and a Deployment with no eligible Service endpoint. Name the next read-only checks. Historical exam versions are not deployment recommendations. No infrastructure executed. **VERIFY CURRENT:** releases, APIs and feature support.

## Scenario checks and exam distinctions

Original study questions, not recalled exam items.

### Knowledge checks

1. Does a private cloud necessarily mean IaaS?
2. What is the distinction between NFV and SDN?
3. Endpoint mapping exists but the host-to-host transport fails. Which layer is missing?
4. A VM reports Active but its peer cannot reach it. Which independent states matter?
5. HEAT and a security group: what does each solve?
6. Deployment desired replicas are present but no Service targets. What should be checked?
7. Do Kubernetes namespaces automatically isolate traffic?
8. An older product baseline appears in an exam guide. Can it be recommended for current deployment?

### Answer checkpoints

1. No; deployment location and service responsibility are separate dimensions.
2. NFV implements network functions in software infrastructure; SDN programs or coordinates network control and forwarding.
3. Underlay transport reachability; inspect route and MTU before overlay repair.
4. Virtual port, addresses, route, security group and actual end-to-end path.
5. HEAT describes orchestration/resources; a security group expresses network access rules.
6. Selectors/labels, readiness and endpoint state, Pod health and networking.
7. No; verify supported enforcement and actual network policies.
8. No; separate exam versions from current support, lifecycle and documentation.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [NFV](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Network functions delivered in virtualized software form. |
| [SDN](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Software-defined networking control/forwarding architecture concepts. |
| [KVM](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Linux kernel virtualization component named in the blueprint. |
| [QEMU](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Machine emulator/virtualizer used with KVM. |
| [Container](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Isolated application process sharing the host kernel. |
| [Docker](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Container tooling named in the dated objective material. |
| [Underlay](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Routed transport carrying overlay encapsulated traffic. |
| [Overlay](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Logical network constructed over physical/routed transport. |
| [VXLAN](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | UDP-based overlay encapsulation with a VNI. |
| [EVPN](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | BGP-based control plane for Ethernet VPN routes. |
| [GENEVE](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Extensible network virtualization encapsulation named in the older scope. |
| [GRE](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Tunnel encapsulation referenced in MPLS-over-GRE objectives. |
| [MTU](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Maximum frame/packet size constraint affected by encapsulation overhead. |
| [Contrail](https://www.juniper.net/documentation/product/us/en/contrail-networking/) | Juniper cloud networking product named at an older 22.4 baseline. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to use every item.

| Resource | Access | Estimated time |
|---|---|---|
| [Official JN0-214 objectives](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14348) | Free public HPE page; version baseline is dated | About 25–40 minutes |
| [Contrail Networking documentation](https://www.juniper.net/documentation/product/us/en/contrail-networking/) | Free public docs; product route can change | About 2–4 hours for selected concepts |
| [OpenStack documentation](https://docs.openstack.org/) | Free public docs; use release-specific material | About 2–3 hours for networking concepts |
| [Kubernetes documentation](https://kubernetes.io/docs/) | Free public docs; current versions differ from exam baseline | About 2–4 hours for networking fundamentals |
| [HPE Juniper current exam list](https://www.hpe.com/psnow/downloadDoc/HPE%20Discover%202026%20-%20Technical%20certification%20exams-a00147895enw.pdf) | Free public PDF | About 15–25 minutes to check current listing context |

**Scope gap:** The listed software context is old and the credential is grouped as an additional item in the current framework. The exam/test-provider listings support current catalog presence but not regional bookability. This guide teaches dated concepts only and makes no claim about current Contrail, OpenStack or Kubernetes deployment behavior.
