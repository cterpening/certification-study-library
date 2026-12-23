---
exam_code: JN0-224
vendor_id: juniper
official_blueprint: https://www.hpe.com/psnow/downloadDoc/Automation%20and%20DevOps%2C%20Associate%20%28JNCIA-DevOps%29-a00151423enw.pdf?contentDisposition=attachment&deepLink=&form=false&hf=regular&id=a00151423enw&isFutureVersion=true&isLinearized=false&originalObjectName=&prelaunchSection=&preview=false&print=&r=&section=&softrollSection=&ver=1
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# JN0-224 Juniper Automation and DevOps Associate (JNCIA-DevOps) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The [official Juniper flyer](https://www.hpe.com/psnow/downloadDoc/Automation%20and%20DevOps%2C%20Associate%20%28JNCIA-DevOps%29-a00151423enw.pdf?contentDisposition=attachment&deepLink=&form=false&hf=regular&id=a00151423enw&isFutureVersion=true&isLinearized=false&originalObjectName=&prelaunchSection=&preview=false&print=&r=&section=&softrollSection=&ver=1) defines scope and its version notes. Examples below are conceptual; no router, PyEZ session or API call was executed.

**Exam contract:** JN0-224; no prerequisite; Pearson VUE; 90 minutes, 65 multiple-choice questions, English. HPE's current brochure lists Junos 24.2, Python 3.8.10 and PyEZ 2.6.3, but prints the exam code as **JNO-224** with a letter “O”; HPE's 2026 exam catalog and the earlier Juniper flyer use **JN0-224** with a zero. This guide follows the catalog code and records the brochure typo. JN0-224 replaced JN0-223 in February 2025. The software versions are dated blueprint context, not present-day support guarantees.

> **About related items:** Prerequisites and neighboring credentials provide context, but they do not extend this exam’s published objective scope.

## Objective map

| Official objective area | Published scope clusters |
|---|---|
| Junos Automation Stack and DevOps Concepts | Automation tools/frameworks/APIs and DevOps culture, practices and tools |
| NETCONF/XML API | XML syntax, XPath, NETCONF and XML API concepts |
| Data Serialization | YAML and JSON |
| Python/PyEZ | Python/PyEZ syntax, JSNAPy, Jinja2, RPCs, exception handling, device status and configuration handling |
| REST API | Junos REST API, REST API Explorer and cURL access |

## Start with a safe automation lifecycle

Use a repeatable loop: gather inventory and intent, render or construct a candidate, validate syntax and policy, compare candidate with current state, apply through an approved change, then verify observed behavior. Automation makes repeated actions consistent; it can also repeat a wrong assumption across a fleet. Use small scope, explicit credentials and a rollback path.

Python is the control logic; JSON, YAML and XML represent data exchanged with devices and tools. Keep data separate from code, validate required fields and handle errors explicitly. A script that parses a successful HTTP response still needs to check whether the device accepted the requested operation.

**Decision example:** Use a structured inventory to generate a VLAN change for two lab switches. Validate field types, render the intended configuration, inspect the diff, apply to one device, then compare observed state. Expand only after the first result is understood.

**Failure mode:** Treating “script exited zero” as proof of network correctness. A process can succeed while the request is rejected, only partly applied or aimed at the wrong device.

The DevOps part is the delivery discipline around the tool: keep intended state in reviewable version control, test small changes automatically, use peer review and staged rollout, and retain evidence/rollback so repeated changes are observable and recoverable. A single-purpose script can be right for one task; a playbook/orchestration system can coordinate reusable tasks; CI can run checks before a deployment. Choose the smallest layer that fits the repeatability and scope. Automation alone does not create a safe delivery process.

## Junos interfaces: CLI, RPC, PyEZ and REST

Junos automation can be on-box or off-box. CLI commands, XML RPCs, PyEZ and REST expose related operations through different interfaces and authentication paths. Prefer the narrowest supported interface for the task and verify device/release compatibility before coding. Read-only inventory and state queries are good early exercises; configuration changes need candidate validation and a planned commit/rollback process.

PyEZ wraps device sessions and configuration workflows. Keep connection timeouts, authentication failures, device identity and exceptions visible. Do not embed secrets in source or logs. When a familiar CLI command is automated, understand the RPC/output shape rather than depending on brittle screen scraping.

**Safe check:** In a lab, connect to one test device with a least-privilege account, fetch a harmless fact, print a redacted result and close the session. Then inject an invalid hostname and expired credential to verify controlled failure handling.

The Junos XML API maps many operational commands to request tags and returns structured response tags inside NETCONF messages. The [NETCONF and XML API overview](https://www.juniper.net/documentation/us/en/software/junos/netconf/topics/concept/netconf-xml-protocol-and-junos-api-overview.html) shows how a CLI operation such as interface inspection maps to an RPC. XPath selects nodes in that XML tree; think of it as a path through nested elements, and check namespaces and actual response structure before relying on a selector. **Unconfirmed — validation needed:** this guide does not give a production XPath filter expression; exact syntax/output details must be checked against the target Junos release and response tree. A path that matches one sample response can fail when options or release-specific output change.

The [REST API Explorer example](https://www.juniper.net/documentation/us/en/software/junos/rest-api/topics/example/rest-api-explorer-example.html) exposes the HTTP method, RPC URL, input/output formats, response headers/body and an equivalent cURL request. Use this as a way to inspect a request shape, not as proof that an endpoint is enabled or supported on every platform. Treat the generated cURL command as sensitive when it contains authentication material; do not paste credentials into shared notes, shell history or tickets. Confirm the device's supported release documentation before using GET/POST or multiple-RPC behavior.

PyEZ error handling should distinguish connection/authentication failures from device RPC and configuration failures. Juniper's [connection troubleshooting](https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-connection-errors-troubleshooting.html) and [configuration troubleshooting](https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-configuration-errors-troubleshooting.html) pages describe common failure classes; the [commit workflow](https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-program-configuration-committing.html) includes RPC/commit error handling. **VERIFY CURRENT:** exception class names and recovery depend on operation and library/device versions; this guide does not assume that the current PyEZ API taxonomy is identical to the exam's 2.6.3 baseline. Preserve the error, stop before retrying a potentially non-idempotent write, and verify device state before deciding whether to retry.

**Worked reasoning example:** If an automation request reports success but the expected interface state is absent, inspect the HTTP/NETCONF status and response body, confirm the RPC and XPath selected the intended node, then compare the returned device state with a fresh read. Do not equate a successful transport response with an accepted configuration or correct operational outcome.

## Templates, snapshots and telemetry

JSON, YAML and XML can all represent structured data, but they are not interchangeable syntax. JSON uses objects/arrays and is common in APIs; YAML uses indentation and is often easier to edit as configuration; XML uses nested elements and namespaces and is common in Junos RPC exchanges. Parse into a known structure, validate required keys/types and ranges, and reject ambiguous or missing values before rendering. Do not assume that changing a filename extension converts one representation into another.

Templates and serialization help produce consistent configuration, but rendered output should be inspectable before deployment. JSNAPy separates the configuration that defines devices/tests from YAML test files that name commands/RPCs, XPath starting points, identifiers and assertions. It can capture snapshots and compare them under selected tests; a failed assertion is evidence to investigate, not an automatic explanation of device cause. Juniper's [configuration-file guide](https://www.juniper.net/documentation/us/en/software/junos-snapshot/snapshot-python/topics/concept/automation-junos-snapshot-python-configuration-file-overview.html), [test-file guide](https://www.juniper.net/documentation/us/en/software/junos-snapshot/snapshot-python/topics/concept/automation-junos-snapshot-python-test-file-overview.html) and [test-operator guide](https://www.juniper.net/documentation/us/en/software/junos-snapshot/snapshot-python/topics/concept/automation-junos-snapshot-python-operators-overview.html) document this structure. Exact tool version, file support and test execution must be checked against the current project/device environment.

For configuration handling, separate retrieval, candidate generation, validation/diff, commit and post-change verification. PyEZ exposes configuration workflows, but RPC and commit errors need explicit handling. A [commit workflow reference](https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-program-configuration-committing.html) describes commit checks, confirmed commit/rollback behavior and relevant error handling. Never treat a generated candidate or a successful transport response as proof that the device accepted the intended state.

Build checks around intent: expected interface state, route presence or configuration invariant. Include units, scope and missing-data handling. A missing telemetry sample is not necessarily a passing assertion.

**Readiness checks:**

- Given an XML response with nested interface elements, how would you choose and validate an XPath for an interface name? A good answer checks the real tree and namespaces, then verifies that the selected node is the intended interface.
- What can the REST API Explorer tell you, and what does it not prove? A good answer identifies method, RPC URL, formats, request/response and cURL representation, while still checking device enablement, platform/release support and credentials.
- A PyEZ call fails before reaching the device; another reaches the device but returns an RPC error. Which evidence separates these cases, and what should happen before a retry? A good answer checks connection/authentication versus RPC/configuration evidence and reads device state before retrying a write.
- A rendered Jinja2 candidate looks valid but a JSNAPy assertion fails after a change. What do you compare? A good answer checks input data, rendered candidate, assertion scope, device response and observed state separately.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [NETCONF](https://www.juniper.net/documentation/us/en/software/junos/netconf/index.html) | Structured management protocol commonly used for device automation. |
| [RPC](https://www.juniper.net/documentation/us/en/software/junos/netconf/index.html) | Structured operation that exposes device functionality. |
| [PyEZ](https://www.juniper.net/documentation/us/en/software/junos-pyez/) | Python library for Junos device automation. |
| [REST API](https://www.juniper.net/documentation/us/en/software/junos/rest-api/) | HTTP interface for supported Junos operations. |
| [JSON](#templates-snapshots-and-telemetry) | Structured data format used in automation exchanges. |
| [YAML](#templates-snapshots-and-telemetry) | Human-readable structured data format often used for inventories. |
| [XML](#templates-snapshots-and-telemetry) | Markup representation used by Junos interfaces and RPCs. |
| [Jinja2](#templates-snapshots-and-telemetry) | Template system used to render configuration/data. |
| [JSNAPy](#templates-snapshots-and-telemetry) | Snapshot/assertion tool named in the automation objective. |
| [Telemetry](https://www.juniper.net/documentation/us/en/software/junos/interfaces-telemetry/topics/topic-map/telemetry-interface-overview.html) | Streaming or periodic operational data with platform-specific support. |
| [Candidate configuration](https://www.juniper.net/documentation/us/en/software/junos/cli/topics/topic-map/junos-configuration-commit.html) | Proposed configuration before it is committed. |
| [Idempotence](#templates-snapshots-and-telemetry) | Property where repeating an intended operation converges to the same state. |
| [Automation framework](#start-with-a-safe-automation-lifecycle) | Reusable layer that coordinates device tasks, data and checks; it does not replace validation. |
| [DevOps practice](#start-with-a-safe-automation-lifecycle) | Reviewed, versioned changes with automated checks and staged rollout. |
| [Continuous integration](#start-with-a-safe-automation-lifecycle) | Automated validation run when a change is proposed or committed. |
| [Structured data](#templates-snapshots-and-telemetry) | Values organized into fields, lists or nested elements rather than free text. |
| [JSON object](#templates-snapshots-and-telemetry) | Key/value structure commonly returned by APIs. |
| [JSON array](#templates-snapshots-and-telemetry) | Ordered collection represented in JSON. |
| [YAML mapping](#templates-snapshots-and-telemetry) | Indented key/value structure often used in inventories and test files. |
| [YAML sequence](#templates-snapshots-and-telemetry) | Ordered list represented by indented sequence items. |
| [XML namespace](#junos-interfaces-cli-rpc-pyez-and-rest) | Identifier that qualifies element names in an XML document. |
| [XPath](#junos-interfaces-cli-rpc-pyez-and-rest) | Query path used to select nodes from XML; validate it against the actual response tree. |
| [XML RPC](#junos-interfaces-cli-rpc-pyez-and-rest) | Junos XML API request/response representing a device operation. |
| [RPC error](#junos-interfaces-cli-rpc-pyez-and-rest) | Device-reported operation failure that must be separated from transport failure. |
| [Connection error](#junos-interfaces-cli-rpc-pyez-and-rest) | Failure to establish or authenticate a device session. |
| [REST API Explorer](#junos-interfaces-cli-rpc-pyez-and-rest) | Device interface for inspecting API method, RPC URL, format and response. |
| [cURL](#junos-interfaces-cli-rpc-pyez-and-rest) | Command-line HTTP client; generated credentials/headers must remain private. |
| [HTTP method](#junos-interfaces-cli-rpc-pyez-and-rest) | Request action such as GET or POST; endpoint support varies. |
| [Candidate diff](#junos-interfaces-cli-rpc-pyez-and-rest) | Reviewable proposed configuration change before commit. |
| [Commit check](#junos-interfaces-cli-rpc-pyez-and-rest) | Validation step that checks a candidate before applying it. |
| [Confirmed commit](#junos-interfaces-cli-rpc-pyez-and-rest) | Timed commit safeguard that can roll back if not confirmed in time. |
| [Rendered template](#templates-snapshots-and-telemetry) | Output produced from a template and input variables before device loading. |
| [JSNAPy configuration file](#templates-snapshots-and-telemetry) | YAML settings that identify device scope and test files. |
| [JSNAPy test file](#templates-snapshots-and-telemetry) | YAML definition of command/RPC data, XPath and assertions. |
| [Snapshot](#templates-snapshots-and-telemetry) | Captured device state used for a later comparison or test. |
| [Pre/post invariant](#templates-snapshots-and-telemetry) | Expected condition checked across a change window. |
| [Missing telemetry sample](#templates-snapshots-and-telemetry) | Absent measurement that requires diagnosis rather than automatic pass. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to use every item.

| Resource | Access | Estimated time |
|---|---|---|
| [JN0-224 HPE brochure and objectives](https://www.hpe.com/psnow/downloadDoc/Automation%20and%20DevOps%2C%20Associate%20%28JNCIA-DevOps%29-a00151423enw.pdf?contentDisposition=attachment&deepLink=&form=false&hf=regular&id=a00151423enw&isFutureVersion=true&isLinearized=false&originalObjectName=&prelaunchSection=&preview=false&print=&r=&section=&softrollSection=&ver=1) | Free public HPE PDF; contains a code typo (`JNO-224`) in the exam-details page | About 20–30 minutes |
| [Junos automation documentation](https://www.juniper.net/documentation/us/en/software/junos/automation-scripting/index.html) | Free public documentation | About 2–4 hours for selected topics |
| [JSNAPy configuration](https://www.juniper.net/documentation/us/en/software/junos-snapshot/snapshot-python/topics/concept/automation-junos-snapshot-python-configuration-file-overview.html), [test files](https://www.juniper.net/documentation/us/en/software/junos-snapshot/snapshot-python/topics/concept/automation-junos-snapshot-python-test-file-overview.html) and [operators](https://www.juniper.net/documentation/us/en/software/junos-snapshot/snapshot-python/topics/concept/automation-junos-snapshot-python-operators-overview.html) | Free public Juniper docs; verify current JSNAPy and Junos compatibility | About 1–2 hours to map one pre/post invariant and expected failure evidence |
| [Junos PyEZ documentation](https://www.juniper.net/documentation/us/en/software/junos-pyez/) | Free public documentation | About 2–3 hours for connection/configuration examples |
| [PyEZ connection troubleshooting](https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-connection-errors-troubleshooting.html) and [configuration troubleshooting](https://www.juniper.net/documentation/us/en/software/junos-pyez/junos-pyez-developer/topics/task/junos-pyez-configuration-errors-troubleshooting.html) | Free public references | About 45–90 minutes to compare failure classes and write a safe retry/verification plan |
| [NETCONF and XML API overview](https://www.juniper.net/documentation/us/en/software/junos/netconf/topics/concept/netconf-xml-protocol-and-junos-api-overview.html) and [REST API Explorer example](https://www.juniper.net/documentation/us/en/software/junos/rest-api/topics/example/rest-api-explorer-example.html) | Free public references; supported formats and methods vary by device/release | About 1–2 hours to trace one read-only RPC and inspect its XPath/API response |
| [Junos REST API documentation](https://www.juniper.net/documentation/us/en/software/junos/rest-api/) | Free public documentation | About 1–2 hours for API concepts and examples |
| [Official Juniper curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf#page=20) | Public course map; exact purchase and lab access vary | Course duration depends on current option; check listing |

**Scope gap:** The flyer is versioned to Python 3.8.10, PyEZ 2.6.3 and Junos 24.2. Confirm current package/runtime and device support before running examples. This guide omits executable scripts because behavior was not tested against an authorized device.

