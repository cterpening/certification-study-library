---
exam_code: ADEV1
vendor_id: okta
official_blueprint: https://certification.okta.com/adev1-auth0-certified-developer-exam
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Auth0 Certified Developer Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The linked Okta study guide and exam page are authoritative.

**Scope and status:** ADEV1 is Auth0-specific and distinct from workforce Okta OKDEV1. The issuer guide publishes weighted subject areas and task details; this outline is a learning map, not a reproduction of all objectives.

**Current public scope check (December 30, 2026):** [exam page](https://certification.okta.com/adev1-auth0-certified-developer-exam) shows 20 MC questions and seven hands-on cases, 180 minutes, English, $250 base; hands-on work uses the local environment and Auth0 sample apps. [Issuer study guide](https://certification.okta.com/page/developer-auth0-exam-study-guide) lists separate weighted sections for each part: I: planning/design 30%, authentication 15%, users 5%, customization 20%, security 5%, monitoring 25%; II: authentication 26%, users 13%, authorization 18%, customization 23%, security 20%. These are the issuer's part-specific coverage, not question counts. **VERIFY CURRENT** logistics.

## Objective map

| Issuer topic area | Study focus |
|---|---|
| [Application planning and architecture](#topic-1) | Choose Auth0 application type and trust model for SPA, native, regular web and machine-to-machine clients. |
| [Authentication flows and SDKs](#topic-2) | Implement a suitable OIDC flow with a matching Auth0 SDK or Quickstart. |
| [Users, organizations and migration](#topic-3) | Model users and organizations for a fictional B2B or B2C case. |
| [Authorization and APIs](#topic-4) | Use roles, permissions, audiences and scopes deliberately. |
| [Operations and troubleshooting](#topic-5) | Trace login and API failures using tenant logs and controlled test cases. |

## Topic 1: Application planning and architecture

Choose Auth0 application type and trust model for SPA, native, regular web and machine-to-machine clients. Separate user authentication from service authorization.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 2: Authentication flows and SDKs

Implement a suitable OIDC flow with a matching Auth0 SDK or Quickstart. Validate redirect URI, state, nonce, issuer and session behavior using a local sample app.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 3: Users, organizations and migration

Model users and organizations for a fictional B2B or B2C case. Plan account migration and connection choices with clear identity matching and rollback safeguards.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 4: Authorization and APIs

Use roles, permissions, audiences and scopes deliberately. Configure an API to validate tokens and reject invalid issuer, audience, expiry or missing permission.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 5: Operations and troubleshooting

Trace login and API failures using tenant logs and controlled test cases. Protect secrets, limit personal data in logs and distinguish configuration errors from application defects.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

> **Related item:** The linked Okta product documentation is supporting context for implementation behavior; it does not add or replace published exam objectives.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Applied practice

Build a short, synthetic case that exercises at least two mapped topics. Record assumptions, permissions, expected evidence, failure handling and review conditions. Do not use customer data or change production settings.

## Readiness check

**Scenario:** A single page application receives a token but a backend API returns unauthorized. What evidence matters?

**Answer checkpoint:** Confirm the client and flow, token type, issuer, audience, scopes/permissions, expiry and API validation rules. Use a test tenant, rotate any exposed secret and do not send user tokens to an unrelated debugging service.

## Applied study practice

This is original supplemental practice, not a reproduction of exam tasks, inferred scoring, or evidence of a live configuration. Use only synthetic users and authorized non-production resources. **VERIFY CURRENT** edition, licensing, tenant UI and supported connector/feature behavior before implementation.

### Worked practice: design access for a fictional support portal

A SaaS portal serves two businesses. Staff have browser-based clients, a mobile client and an overnight service that reconciles support records. A shared API exposes read and update operations. Use Auth0 for customer identity; do not assume workforce Okta configuration applies.

| Client | Decision | Verify |
|---|---|---|
| SPA/mobile | Public client; use Authorization Code with PKCE through supported SDK | Exact registered callback, state and nonce as applicable; no embedded client secret |
| Server-rendered app | Confidential server client; keep credentials on server | Redirect and token handling; managed session and logout |
| Overnight service | Confidential M2M identity; client credentials rather than user sign-in | Specific API audience, minimal scopes, no user identity assumptions |

[Auth0 PKCE flow](https://auth0.com/docs/get-started/authentication-and-authorization-flow/authorization-code-flow-with-pkce) explains why public clients use a verifier/challenge. [Authentication and authorization flows](https://auth0.com/docs/get-started/authentication-and-authorization-flow) documents the other options. A client identity does not establish the authority to update every customer.

**Organization boundary.** In the fictional portal, define membership in organization A and B independently. An Auth0 organization-aware login may return an organization claim; compare the expected organization and application authorization before allowing record access. Verify the signed token, issuer, audience, expiry and granted API scopes; distinguish identity tokens for clients from access tokens for APIs. [Organization tokens](https://auth0.com/docs/manage-users/organizations/using-tokens) · [Access-token validation](https://auth0.com/docs/secure/tokens/access-tokens/validate-access-tokens).

**Customization and operations.** A Post-Login Action can apply configured business logic during login. It is not a replacement for resource-server authorization. A migration plan should match users using stable, verified identity keys, validate duplicates and retain a rollback decision; never equate matching email alone with verified account ownership. Use synthetic test claims, safe Action fixtures and log events to find the first divergent step. [Action triggers](https://auth0.com/docs/customize/actions/explore-triggers).

Tabletop: define two fictional organizations, one test user for each, an API read scope and update scope. Create a matrix for correct token/org/scope, incorrect audience, expired token, correct token but wrong organization, and a service token lacking update permission. Expected: only an authorized request succeeds; a successful login alone produces no record update. Record where the real SDK handles state/nonce and where server-side validation must occur.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A mobile client ships with a client secret in its binary. Does that make it confidential?
2. An ID token is correctly signed for a browser client. Can it be used as a general API access token?
3. A valid token has an organization claim for B but the requested record belongs to A. What should happen?
4. A background service needs to read tickets without a user. Which trust model fits?
5. A migration finds two identities with equal email text. Can it automatically merge them?
6. A deployed Action unexpectedly blocks sign-ins for one connection. What is a safe diagnostic path?

### Answer checkpoints

1. No. Treat it as a public client, use PKCE with a supported SDK, and do not depend on a distributed secret.
2. No. The API expects an access token for its configured audience and validates the relevant claims and permissions.
3. Authorize the actual record against the permitted organization at the API boundary; deny cross-organization access.
4. A confidential M2M client with client credentials and narrowly granted API access; do not fabricate an end-user identity.
5. No. Verify stable identity linkage, account ownership and migration rules; resolve ambiguity before changing identities.
6. Reproduce the trigger using synthetic inputs, inspect matching failure events and the Action's version, then restore the previously tested configuration if appropriate. Do not remove authentication controls blindly.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| trust boundary | A point where identity, data or control moves between systems or owners. |
| least privilege | The smallest access set needed for a defined task. |
| issuer | The identity authority that creates a token or assertion. |
| audience | The intended resource or consumer named for a token. |
| scope | A bounded permission requested or granted for an operation. |
| authentication | Evidence used to establish who or what is acting. |
| authorization | The decision about which action an authenticated actor may perform. |
| provisioning | Creating, updating or removing an account or entitlement in another system. |
| lifecycle | The sequence of identity changes from entry through modification to exit. |
| profile mapping | Rules that map attributes between identity sources and applications. |
| federation | A trust relationship that lets one system accept identity assertions from another. |
| policy order | The sequence in which policy rules are evaluated. |
| event evidence | A timestamped record used to investigate a system action. |
| idempotency | A property where repeating an operation does not create an unintended duplicate effect. |
| rollback | A controlled way to reverse or contain a change. |
| acceptance criteria | Observable conditions that show a design or change meets its goal. |
| Application planning and architecture | Choose Auth0 application type and trust model for SPA, native, regular web and machine-to-machine clients. |
| Authentication flows and SDKs | Implement a suitable OIDC flow with a matching Auth0 SDK or Quickstart. |
| Users, organizations and migration | Model users and organizations for a fictional B2B or B2C case. |
| Authorization and APIs | Use roles, permissions, audiences and scopes deliberately. |
| Operations and troubleshooting | Trace login and API failures using tenant logs and controlled test cases. |
| Auth0 tenant | An Auth0 environment containing configuration and identity resources. |
| Application type | A classification that reflects client trust and integration pattern. |
| Single-page application | A browser application where code runs on the user’s device. |
| Machine-to-machine application | A client that requests access for a service rather than a person. |
| Connection | A configured identity source used to authenticate users. |
| Universal Login | Auth0’s hosted sign-in experience. |
| Management API | Auth0 API for administrative tenant operations. |
| Authentication API | Auth0 API for user authentication operations. |
| Quickstart | A guided sample integration for a selected app framework. |
| Organization | An Auth0 structure for representing a business customer or group. |
| Role-based access control | A model that grants permissions through assigned roles. |
| Permission | A defined action allowed on a resource. |
| Claim | A statement carried in an identity token or profile. |
| SDK | A framework-specific library for using Auth0 functionality. |
| Client secret | A confidential credential held only by a trusted server-side client. |
| Callback URL | The registered destination for an authentication response. |
| User migration | Moving identity records while preserving account linkage and security. |
| Tenant log | An event record used to investigate Auth0 behavior. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every item.

- [Official exam page](https://certification.okta.com/adev1-auth0-certified-developer-exam) — current credential identity and registration details. **About 15–25 minutes** to review.
- [Official study guide](https://certification.okta.com/page/developer-auth0-exam-study-guide) — current scope and preparation pointers. **About 45–90 minutes** for a first-pass topic map; estimate is based on the number of topic tables and linked resources.
- [Okta product documentation](https://help.okta.com/) — current behavior and configuration reference; select only the pages relevant to your topic map. **About 1–2 hours** for a focused subset; estimate depends on experience.

Product versions, account entitlements and exam terms can change. Verify current details with Okta before practice or registration.
