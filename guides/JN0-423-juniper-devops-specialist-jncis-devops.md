---
exam_code: JN0-423
vendor_id: juniper
official_blueprint: https://www.juniper.net/content/dam/www/assets/flyers/us/en/automation-and-devops-specialist-jncis-devops.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# JN0-423 Juniper Automation and DevOps Specialist (JNCIS-DevOps) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The [official JN0-423 flyer](https://www.juniper.net/content/dam/www/assets/flyers/us/en/automation-and-devops-specialist-jncis-devops.pdf) is the exam scope authority. The exam baseline is Junos OS 24.4. Tool versions and feature support change; no device, controller or automation workflow was executed.

**Exam contract:** JN0-423; JNCIA-DevOps prerequisite; Pearson VUE; 90 minutes, 65 multiple-choice questions, English. The issuer states Junos OS 24.4. JN0-423 replaced JN0-422 on October 6, 2025. Verify current regional booking and supported tool versions.

> **About related items:** Prerequisites and neighboring credentials provide context, but they do not extend this exam’s published objective scope.

## Objective map

| Official area | Published scope |
|---|---|
| Junos platform automation | MGD/JSD automation and automation platform concepts |
| Junos automation scripts | Commit, op, event and SNMP scripts; templates and automation workflows |
| YANG and models | Syntax/data types, OpenConfig and implementation concepts |
| Automation tools | Ansible playbooks, vault, JSNAPy and Jinja2 |
| Infrastructure as code | Terraform and Juniper automation use cases |
| Telemetry | gRPC/gNMI, OpenConfig and operational data models |

## Model the control path

An automation workflow has an intent source, a transport/API, a device-side or controller-side operation, and a verification step. MGD is the management-process boundary for configuration and operational management; JSD is the service process that handles Juniper Extension Toolkit applications. The current [Junos automation overview](https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/topics/concept/junos-script-automation-overview.html) separates commit/op/event/SNMP scripts, while the [JET overview](https://www.juniper.net/documentation/us/en/software/junos/jet-developer/topics/concept/juniper-extenion-toolkit-overview.html) describes JET's programmatic service/API model. These are different execution models and privilege surfaces. For each mechanism, identify trigger, permissions, runtime, expected output and failure handling. Current platform and release documentation is required before deploying a script.

**Decision example:** A commit script can validate a candidate at change time; an event script responds to a later event. Choose based on when the invariant can be checked, then make the script fail safely and report a clear reason.

**Failure mode:** A script with broad privileges can turn a local event into fleet-wide impact. Keep scope narrow, logs redacted and actions reversible.

## YANG, OpenConfig and telemetry

YANG defines structured data models with types and relationships. OpenConfig is a vendor-neutral model family; implementation coverage varies by device and release. A model being familiar in a tool does not guarantee that every path is implemented on a target platform. Check the supported model and capability information before building automation around it.

gNMI can retrieve or stream modeled state. Treat telemetry as observations with timestamps, paths and possible gaps. A missing update can mean unsupported path, transport issue or no change, depending on subscription behavior. Compare telemetry with device state for a bounded test.

**Safe check:** In a lab, query one supported read-only model path, record the exact model/path, compare with the CLI state and deliberately test an unsupported path. Do not infer support from a successful connection alone.

At the protocol layer, gNMI runs over gRPC. Protocol Buffers define typed message structures and encode request/response data; gRPC carries those messages over HTTP/2. The official [gRPC overview](https://www.juniper.net/documentation/us/en/software/junos/grpc-network-services/topics/concept/grpc-services-overview.html) describes the transport and TLS/X.509 options. The [Junos telemetry overview](https://www.juniper.net/documentation/us/en/software/junos/interfaces-telemetry/topics/concept/understanding-network-telemetry.html) separates vendor-neutral OpenConfig paths from Juniper-native models and generated `genstate` paths. Model names and a successful connection do not prove that a requested path is implemented on a particular device/release.

The gNMI `Get` and `Subscribe` operations serve different study purposes: retrieve a bounded snapshot, or request updates using a supported subscription mode. Juniper documents `ONCE`, `POLL` and `STREAM` modes and release-specific limits in its [subscription reference](https://www.juniper.net/documentation/us/en/software/junos/interfaces-telemetry/topics/concept/subscribe-rpc.html). gNMIc is a client tool, not the model or transport itself; the output depends on the request path, encoding and subscription mode. The Juniper Platform Automation and NetDevOps outline includes gNMIc with Junos targets and a TIG stack exercise; TIG refers to Telegraf, InfluxDB and Grafana in that training workflow. The course outline is learning evidence, not a product support matrix. A quiet stream may reflect no change, unsupported data or a collection problem, so compare a fresh `Get`, device state and collector logs before concluding that the service is healthy.

**Worked reasoning example:** A stream has no interface counter update after a test event. First confirm the exact OpenConfig/native path and model support for that release; next inspect gNMI subscription mode and encoding; then request the same state once and compare timestamps and device output. This separates a path/model mismatch from a subscription or transport issue without changing device configuration.

## Junos scripts and JET boundaries

The objective names both management-process automation and Juniper Extension Toolkit (JECT/JET) service-process work. Juniper's [JET overview](https://www.juniper.net/documentation/us/en/software/junos/jet-developer/topics/concept/juniper-extenion-toolkit-overview.html) describes JET as a programmatic interface for third-party applications and says JSD services requests; the API surface and supported releases still vary. Keep this distinct from MGD-triggered commit, op, event and SNMP scripts. Use the exam's 24.4 baseline as a study reference and check the current JET guide and feature support before treating a service/API example as deployable.

**Unconfirmed — validation needed:** This overview establishes JET's general role, not exact API/service details or support on the JN0-423 24.4 baseline. Confirm the API guide and feature support for the target release before use.

The JN0-423 flyer also names supported files and model implementation concepts. Treat a YANG module, script or playbook as an artifact with a scope and lifecycle: identify its target daemon/process, model or device family, required dependencies, permissions, output and failure behavior. The current [Junos automation scripts overview](https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/topics/concept/junos-script-automation-overview.html) distinguishes commit-time validation, operational scripts, event-triggered scripts and SNMP script behavior. A safe study comparison names the trigger and observable result for each; it does not assume that a script written for one trigger or release can be moved unchanged to another.

## Ansible, JSNAPy and Terraform

Ansible playbooks orchestrate tasks across devices. The published Ansible docs distinguish common file roles: playbooks and YAML variables describe tasks/data; inventory (INI or YAML) selects hosts/groups; Vault stores protected values; Jinja2 templates render candidate content; and Junos configuration modules accept supported payload formats such as text, Junos XML, `set` commands and JSON. A small example chain is an inventory group for one lab device, a YAML playbook calling a configuration module, Vault-protected credentials, a Jinja2 template rendered from variables, and a post-change JSNAPy test. The exact accepted formats depend on the selected module and current collection; see Juniper's [inventory reference](https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/concept/junos-ansible-inventory-file-overview.html) and [configuration loading guide](https://www.juniper.net/documentation/us/en/software/junos-ansible/ansible/topics/topic-map/junos-ansible-configuration-loading-committing.html). Protect credentials with Vault, validate generated configuration and avoid unreviewed broad targeting. JSNAPy-style checks express pre/post invariants, while Jinja2 renders templates; keep source data, template and expected output reviewable.

Terraform describes infrastructure through providers and state. State records what the tool believes it manages; drift or partial failure requires reconciliation. The Juniper-maintained [junos-terraform repository](https://github.com/Juniper/junos-terraform) includes a lab-oriented walkthrough that connects Terraform, YANG/XML data and Ansible; it is one project workflow, not a general provider support matrix or an endorsement of production deployment. Provider resources, Junos feature coverage and version compatibility are not universal. Use a disposable workspace and test plan/apply/destroy lifecycle before relying on it operationally.

**Scenario:** For a small lab fleet, use Ansible to stage one reviewed candidate, compare the diff, apply to one device and run an assertion. Use Terraform only when its provider supports the needed resource and the ownership/state model is clear.

## Readiness checks

- A rule must reject an invalid candidate before it is committed, while another task must react to a later interface event. Which script trigger fits each requirement, and what evidence would show it ran? A good answer distinguishes commit-time validation from event response and checks logs/result state.
- A gNMIc stream does not show a counter. What do you check before changing a sensor or device? A good answer verifies path/model support, encoding and subscription mode, then compares a one-shot read with device state and collector evidence.
- A YANG path exists in a model file but the target returns an unsupported-path error. What does that tell you? A good answer separates model syntax from implementation/release support and records the precise target and path.
- A playbook task succeeds but the intended state does not appear; a Terraform plan is clean but apply fails. Which evidence should be compared? A good answer separates tool completion, device state, assertions, provider state and partial-apply/drift recovery.
- What security boundary differs between an MGD script and a JET/JSD application? A good answer identifies their management versus extension-service roles and checks the permissions, target release and supported API before deployment.
- A change needs an inventory, a playbook, a rendered configuration and a credential. Which artifacts carry each role, and how do you confirm the module accepts the chosen configuration format? A good answer separates inventory, YAML task data, Jinja2 template, Vault-protected secret and module-specific payload formats, then checks the selected collection's documentation.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [MGD](#model-the-control-path) | Management daemon named in Junos automation objectives. |
| [JSD](#model-the-control-path) | Junos service daemon in the platform automation scope. |
| [Commit script](#junos-scripts-and-jet-boundaries) | Script that validates or reacts during configuration commit. |
| [Op script](#junos-scripts-and-jet-boundaries) | Script invoked for an operational task. |
| [Event script](#junos-scripts-and-jet-boundaries) | Script triggered by a configured system event. |
| [SNMP script](#junos-scripts-and-jet-boundaries) | Automation hook associated with SNMP events/traps. |
| [YANG](#yang-openconfig-and-telemetry) | Typed data-model language for configuration/state. |
| [OpenConfig](#yang-openconfig-and-telemetry) | Open network model family with platform-specific coverage. |
| [gNMI](#yang-openconfig-and-telemetry) | gRPC network management interface for modeled data. |
| [Ansible Vault](#ansible-jsnapy-and-terraform) | Mechanism to protect sensitive Ansible data. |
| [JSNAPy](#ansible-jsnapy-and-terraform) | Snapshot and assertion tool listed in the objective. |
| [JECT/JET](#junos-scripts-and-jet-boundaries) | Juniper Extension Toolkit for programmatic Junos applications and APIs. |
| [gRPC](#yang-openconfig-and-telemetry) | Remote-procedure framework carrying typed messages over HTTP/2. |
| [Protocol Buffers](#yang-openconfig-and-telemetry) | Typed message schema and serialization used by gRPC services. |
| [YANG model](#yang-openconfig-and-telemetry) | Typed schema describing configuration, operational state and operations. |
| [Sensor path](#yang-openconfig-and-telemetry) | Model path identifying data requested by a telemetry collector. |
| [Get RPC](#yang-openconfig-and-telemetry) | Bounded request for configuration or operational data. |
| [Subscribe RPC](#yang-openconfig-and-telemetry) | Request for updates using a supported telemetry mode. |
| [ONCE subscription](#yang-openconfig-and-telemetry) | One-time gNMI update mode. |
| [POLL subscription](#yang-openconfig-and-telemetry) | Client-triggered repeated gNMI updates. |
| [STREAM subscription](#yang-openconfig-and-telemetry) | Ongoing gNMI update mode with support-dependent behavior. |
| [gNMIc](#yang-openconfig-and-telemetry) | Client tool for gNMI requests and subscriptions. |
| [TIG stack](#yang-openconfig-and-telemetry) | Training example using Telegraf, InfluxDB and Grafana for telemetry flow. |
| [Ansible inventory](#ansible-jsnapy-and-terraform) | Host/group file selecting devices a playbook can target. |
| [Playbook](#ansible-jsnapy-and-terraform) | YAML task sequence that invokes modules on selected hosts. |
| [Jinja2 template](#ansible-jsnapy-and-terraform) | Template rendered with variables into candidate content. |
| [JSNAPy test](#ansible-jsnapy-and-terraform) | State assertion evaluated against a snapshot or comparison. |
| [Terraform provider](#ansible-jsnapy-and-terraform) | Plugin mapping resource declarations to supported API operations. |
| [Terraform plan](#ansible-jsnapy-and-terraform) | Proposed action summary; it is not proof of successful application. |
| [Terraform state](#ansible-jsnapy-and-terraform) | Record of resources the Terraform workflow believes it manages. |
| [Drift](#ansible-jsnapy-and-terraform) | Difference between recorded state/intention and observed infrastructure. |
| [Supported payload format](#ansible-jsnapy-and-terraform) | Module-specific text/XML/set/JSON form accepted for Junos configuration data. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to use every item.

| Resource | Access | Estimated time |
|---|---|---|
| [Official JN0-423 flyer](https://www.juniper.net/content/dam/www/assets/flyers/us/en/automation-and-devops-specialist-jncis-devops.pdf) | Free public flyer | About 20–30 minutes |
| [Junos automation docs](https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/index.html) | Free public docs | About 2–4 hours for selected script topics |
| [Junos telemetry docs](https://www.juniper.net/documentation/us/en/software/junos/interfaces-telemetry/topics/topic-map/telemetry-interface-overview.html) | Free public docs | About 2–3 hours for model and transport concepts |
| [Understanding Junos telemetry](https://www.juniper.net/documentation/us/en/software/junos/interfaces-telemetry/topics/concept/understanding-network-telemetry.html) and [gNMI Subscribe RPC](https://www.juniper.net/documentation/us/en/software/junos/interfaces-telemetry/topics/concept/subscribe-rpc.html) | Free public references; sensor and subscription support vary by release/platform | About 1–2 hours to trace one model path and compare one-shot and streamed data |
| [Juniper Platform Automation and NetDevOps course outline](https://learningportal.juniper.net/juniper/resources/documents/course_descriptions/datasheets/Juniper%20Platform%20Automation%20and%20NetDevOps%20%28JAUT%29.pdf) | Official course outline; enrollment and lab access depend on current offer/region | About 30–45 minutes to inspect relevant modules; any course runtime is separate |
| [Juniper learning-path curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf#page=20) | Public course map; course purchase/lab access varies | Mapped courses list 4–5 days; confirm exact current listing |
| [Juniper Ansible collection](https://github.com/Juniper/ansible-junos-stdlib) | Public Juniper-maintained source and examples; collection license applies | About 3–6 hours for a lab playbook and result review; verify supported Ansible/Junos releases |
| [Juniper Terraform walkthrough](https://github.com/Juniper/junos-terraform/blob/master/README-ansible.md) | Public Juniper-maintained repository walkthrough; dependencies and lab devices may be required | About 4–8 hours including setup; this is a repository-specific workflow, not general compatibility evidence |
| [Terraform documentation](https://developer.hashicorp.com/terraform/docs) | Free public docs | About 2–3 hours for plan/state/provider basics |

**Scope gap:** The blueprint's 24.4 baseline and tools named in the flyer do not establish today's support matrix. Verify Junos, Python, Ansible collections, provider and model versions before running examples. This limited guide does not provide a production automation recipe.
