---
exam_code: GWEB
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/certified-web-application-defender-gweb
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GWEB GIAC Certified Web Application Defender Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/certified-web-application-defender-gweb) defines the public objective headings. Checked 2026-12-23. This limited guide does not claim to replace the current candidate-account exam version or a complete technical course. Examples are original and synthetic.

> **About related items:** Technical references and examples explain supporting concepts. They do not add objectives to GIAC's published map.

GIAC currently displays this as a Practitioner credential with Register now and Renew. Public page details can differ from an activated attempt; verify the version and requirements in the candidate portal. The issuer states that course associations are preparation recommendations, not exam eligibility rules.

## Objective map

The current public page lists **18 unweighted headings**. The official headings and order are retained below; issuer descriptions and weights are not inferred.

| Public objective | Study focus |
|---|---|
| [Access Control](#access-control) | Enforce authorization on the server for each object/action; hiding a button or route is not a control. |
| [AI/LLM and Microservices Security](#ai-llm-and-microservices-security) | Treat prompts, retrieval results and tool outputs as untrusted; authorize before retrieval/side effects and validate output before use. |
| [Authentication](#authentication) | Review credential lifecycle, session setup/reset/revocation, and SSO trust boundaries. |
| [Browser Security Features and Clickjacking](#browser-security-features-and-clickjacking) | Same-origin and framing controls constrain some cross-origin behavior, but response headers and embedding rules need deliberate configuration. |
| [Cloud Security and SSRF](#cloud-security-and-ssrf) | Treat server fetch as an egress boundary: validate destinations, constrain protocols/addresses and protect metadata services. |
| [Cross-Site Scripting and Cross-Site Request Forgery](#cross-site-scripting-and-cross-site-request-forgery) | XSS occurs when untrusted data becomes executable browser content; encode output for its context and avoid unsafe sinks. |
| [Deserialization, Business Logic, and Concurrency](#deserialization-business-logic-and-concurrency) | Choose trusted serialization formats and validate type, size and authority before processing; unsafe reconstruction crosses code/data boundaries. |
| [HTTP Protocol Introduction](#http-protocol-introduction) | Trace request method, target, headers, body and response status; browser display is not the entire exchange. |
| [Injection Foundations](#injection-foundations) | Injection occurs when data is interpreted as executable syntax; parameterized calls separate values from SQL. |
| [MLSecOps and Threat Modeling](#mlsecops-and-threat-modeling) | Model the model/data/tool/service path: boundaries, data exposure, privileged actions, evaluation and monitoring. |
| [Oauth, OIDC, JWT, and SAML](#oauth-oidc-jwt-and-saml) | Validate issuer, audience, signature, expiry, nonce/state and redirect targets according to protocol/library. |
| [REST and GraphQL API Security](#rest-and-graphql-api-security) | Inventory endpoints, methods, object relations and caller identities; check authorization for each operation and sensitive field. |
| [Same Origin Policy, CORS, and Cross-Origin Attacks](#same-origin-policy-cors-and-cross-origin-attacks) | CORS lets servers selectively permit browser scripts to read cross-origin responses; it does not authenticate callers or replace authorization. |
| [Transport Security and Cryptography](#transport-security-and-cryptography) | Use supported TLS configurations and validated libraries to protect communications; identify data exposure before encryption and after decryption. |
| [Unicode and Internationalization Security](#unicode-and-internationalization-security) | Normalize/validate consistently at boundaries while retaining original values when audit requirements need them. |
| [Web Architecture and Configuration](#web-architecture-and-configuration) | Map browser, edge, app, API, identity, storage and admin paths; assign controls/owners at trust boundaries. |
| [Web Services Security](#web-services-security) | XML/SOAP interfaces need parser hardening, schema/size limits, authentication and operation authorization. |
| [XSS Defense and Client-Side Supply Chain](#xss-defense-and-client-side-supply-chain) | **Source caveat:** the GIAC heading names XSS defense/client-side supply chain, but its displayed description duplicates the AI/microservices description; intent is unresolved. |

## Public exam information

The credential page displays 75 questions, 3 hours, 68% for versions released on or after 2011-04-01. It also currently shows Register now and Renew. GIAC directs candidates to their account for attempt-specific versions, objective sets, format and passing point. This public snapshot is dated 2026-12-23.

## Study model and scope boundary

Use the objective heading as the scope boundary. Product behavior and tool interfaces change; verify current first-party documentation and preserve the version, environment and evidence behind each conclusion.

## Access Control {#access-control}

**Study focus.** Enforce authorization on the server for each object/action; hiding a button or route is not a control. Test role/object combinations using synthetic identities and verify denial does not leak protected data. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## AI/LLM and Microservices Security {#ai-llm-and-microservices-security}

**Study focus.** Treat prompts, retrieval results and tool outputs as untrusted; authorize before retrieval/side effects and validate output before use. Microservice boundaries add service identity, API authorization, observability and failure handling; model behavior varies by version/configuration. [technical reference](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/security.html), [technical reference](https://asvs.owasp.org/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## Authentication {#authentication}

**Study focus.** Review credential lifecycle, session setup/reset/revocation, and SSO trust boundaries. Strong authentication does not replace object authorization or safe session handling. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Trace a fictional login/token flow and mark issuer, audience, expiry and authorization decisions.

## Browser Security Features and Clickjacking {#browser-security-features-and-clickjacking}

**Study focus.** Same-origin and framing controls constrain some cross-origin behavior, but response headers and embedding rules need deliberate configuration. Review which sites may frame sensitive pages and keep action authorization server-side. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Review a local toy application’s browser boundary and server-side checks; do not probe a public site.

## Cloud Security and SSRF {#cloud-security-and-ssrf}

**Study focus.** Treat server fetch as an egress boundary: validate destinations, constrain protocols/addresses and protect metadata services. Allowlisting must account for redirects, DNS and parser differences; assess the deployed path, not only input validation. [technical reference](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/security.html), [technical reference](https://wstg.owasp.org/v4.2/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## Cross-Site Scripting and Cross-Site Request Forgery {#cross-site-scripting-and-cross-site-request-forgery}

**Study focus.** XSS occurs when untrusted data becomes executable browser content; encode output for its context and avoid unsafe sinks. CSRF abuses ambient browser credentials; use anti-CSRF design and check cookie/transaction controls rather than relying on generic input filtering. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Review a local toy application’s browser boundary and server-side checks; do not probe a public site.

## Deserialization, Business Logic, and Concurrency {#deserialization-business-logic-and-concurrency}

**Study focus.** Choose trusted serialization formats and validate type, size and authority before processing; unsafe reconstruction crosses code/data boundaries. Model business-state invariants and test concurrent/reordered operations in a local controlled app. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Review harmless toy code for data/instruction separation and propose a safe API or validation change.

## HTTP Protocol Introduction {#http-protocol-introduction}

**Study focus.** Trace request method, target, headers, body and response status; browser display is not the entire exchange. Caching, redirects, content types and intermediaries affect security behavior and evidence. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## Injection Foundations {#injection-foundations}

**Study focus.** Injection occurs when data is interpreted as executable syntax; parameterized calls separate values from SQL. Avoid shell composition where possible and use strict argument handling plus least-privileged execution. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Review harmless toy code for data/instruction separation and propose a safe API or validation change.

## MLSecOps and Threat Modeling {#mlsecops-and-threat-modeling}

**Study focus.** Model the model/data/tool/service path: boundaries, data exposure, privileged actions, evaluation and monitoring. Integrate model/dependency review into release gates, while recording test limits and re-evaluation triggers for provider/model changes. [technical reference](https://asvs.owasp.org/), [technical reference](https://slsa.dev/spec/v1.2/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## Oauth, OIDC, JWT, and SAML {#oauth-oidc-jwt-and-saml}

**Study focus.** Validate issuer, audience, signature, expiry, nonce/state and redirect targets according to protocol/library. A valid signature does not establish that a token was intended for this service or action. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Trace a fictional login/token flow and mark issuer, audience, expiry and authorization decisions.

## REST and GraphQL API Security {#rest-and-graphql-api-security}

**Study focus.** Inventory endpoints, methods, object relations and caller identities; check authorization for each operation and sensitive field. GraphQL schema validation does not guarantee business authorization; apply resolver-level access and resource limits. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Compare fictional API requests across two synthetic roles and identify missing object-level checks.

## Same Origin Policy, CORS, and Cross-Origin Attacks {#same-origin-policy-cors-and-cross-origin-attacks}

**Study focus.** CORS lets servers selectively permit browser scripts to read cross-origin responses; it does not authenticate callers or replace authorization. Avoid broad credentialed origins and verify preflight, response and cache behavior for the deployed stack. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Review a local toy application’s browser boundary and server-side checks; do not probe a public site.

## Transport Security and Cryptography {#transport-security-and-cryptography}

**Study focus.** Use supported TLS configurations and validated libraries to protect communications; identify data exposure before encryption and after decryption. For stored data, name the key owner and recovery/rotation process; encryption alone is not authorization. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## Unicode and Internationalization Security {#unicode-and-internationalization-security}

**Study focus.** Normalize/validate consistently at boundaries while retaining original values when audit requirements need them. Confusable characters, alternate encodings and normalization differences can create identity/routing mismatches. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Compare two synthetic equivalent text representations and record a normalization rule and test boundary.

## Web Architecture and Configuration {#web-architecture-and-configuration}

**Study focus.** Map browser, edge, app, API, identity, storage and admin paths; assign controls/owners at trust boundaries. Remove unused interfaces and make version/config assumptions visible; a diagram does not prove deployed state. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Draw a fictional application trust-boundary diagram and assign an owner and evidence source to each boundary.

## Web Services Security {#web-services-security}

**Study focus.** XML/SOAP interfaces need parser hardening, schema/size limits, authentication and operation authorization. Disable external entity resolution where unnecessary and validate service-boundary inputs; protocol selection alone is not application security. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Compare fictional API requests across two synthetic roles and identify missing object-level checks.

## XSS Defense and Client-Side Supply Chain {#xss-defense-and-client-side-supply-chain}

**Study focus.** **Source caveat:** the GIAC heading names XSS defense/client-side supply chain, but its displayed description duplicates the AI/microservices description; intent is unresolved. As related web study, use contextual encoding and safe DOM APIs, inventory scripts, pin/verify dependencies and restrict script execution where practical. [technical reference](https://wstg.owasp.org/v4.2/), [technical reference](https://asvs.owasp.org/).

**Practice.** Review a local toy application’s browser boundary and server-side checks; do not probe a public site.

## Hands-on practice boundary

No exam, paid course, customer account, lab tenant, industrial system or third-party target was accessed for this guide. The proposed activities are not execution results. Stop when scope, authorization, safety, privacy or cost controls are unclear.

## Knowledge checks

1. What evidence would support your conclusion, and what important source or time range is missing?
2. Which assumption could change the result across versions, providers, architectures or operating contexts?
3. What authorization, safety or privacy condition requires you to stop?

## Key terms and phrases

These terms follow the guide’s public objective sections. Each link opens the passage that explains the term in context.

| Term | Meaning in this guide |
|---|---|
| [HTTP request](#http-protocol-introduction) | A message from a client containing a method, target, headers and optional body. |
| [HTTP response](#http-protocol-introduction) | A server message containing a status, headers and optional representation. |
| [cookie](#http-protocol-introduction) | A browser-stored value returned under specified domain, path and security conditions. |
| [session](#authentication) | Server or client state used to associate requests with an authenticated user. |
| [authentication factor](#authentication) | A category of evidence used to prove identity, such as knowledge, possession or inherence. |
| [credential stuffing](#authentication) | Attempts to reuse exposed username/password pairs across services. |
| [object-level authorization](#access-control) | A check that a principal may access the specific record or resource named by a request. |
| [function-level authorization](#access-control) | A check that a principal may invoke a particular operation. |
| [deny by default](#access-control) | Reject access unless an explicit policy grants it. |
| [same-origin policy](#same-origin-policy-cors-and-cross-origin-attacks) | A browser isolation rule based on scheme, host and port. |
| [CORS](#same-origin-policy-cors-and-cross-origin-attacks) | A browser mechanism through which a server grants selected cross-origin access. |
| [clickjacking](#browser-security-features-and-clickjacking) | Tricking a user into interacting with a page element presented in a misleading visual context. |
| [content security policy](#browser-security-features-and-clickjacking) | A browser policy controlling permitted content sources and selected execution behaviors. |
| [SQL injection](#injection-foundations) | A flaw where untrusted input changes the structure or meaning of a database query. |
| [parameterized query](#injection-foundations) | A query that keeps input values separate from executable query structure. |
| [output encoding](#injection-foundations) | Transforming data for the context where it is inserted so it is treated as data. |
| [cross-site scripting](#cross-site-scripting-and-cross-site-request-forgery) | Script execution in a user’s browser caused by unsafe handling of untrusted content. |
| [cross-site request forgery](#cross-site-scripting-and-cross-site-request-forgery) | Inducing a browser to send an authenticated state-changing request the user did not intend. |
| [deserialization](#deserialization-business-logic-and-concurrency) | Reconstructing objects from serialized data; unsafe trust assumptions can expose code paths. |
| [business logic flaw](#deserialization-business-logic-and-concurrency) | A weakness in application rules, sequencing or assumptions rather than only syntax handling. |
| [race condition](#deserialization-business-logic-and-concurrency) | A result that depends on the timing or order of concurrent operations. |
| [server-side request forgery](#cloud-security-and-ssrf) | A server can be induced to make a request to a target chosen through attacker-controlled input. |
| [metadata service](#cloud-security-and-ssrf) | A provider endpoint that may expose workload identity or configuration to authorized local requests. |
| [OAuth](#oauth-oidc-jwt-and-saml) | An authorization framework for delegated access; it does not by itself define user authentication. |
| [OpenID Connect](#oauth-oidc-jwt-and-saml) | An identity layer built on OAuth 2.0 with standardized authentication claims. |
| [JSON Web Token](#oauth-oidc-jwt-and-saml) | A compact token format whose signature, claims and validation rules must be checked. |
| [SAML assertion](#oauth-oidc-jwt-and-saml) | A structured statement from an identity provider consumed under configured trust and audience rules. |
| [REST API](#rest-and-graphql-api-security) | An HTTP interface organized around resources and methods; authorization is still required per operation and object. |
| [GraphQL](#rest-and-graphql-api-security) | A query language and runtime where field-level access, query cost and resolver behavior matter. |
| [schema validation](#web-services-security) | Checking request or response data against expected types, fields and constraints. |
| [TLS](#transport-security-and-cryptography) | A protocol for protecting transport confidentiality and integrity and authenticating endpoints. |
| [certificate validation](#transport-security-and-cryptography) | Checking trust chain, identity, validity and usage before accepting a certificate. |
| [Unicode normalization](#unicode-and-internationalization-security) | Mapping equivalent text representations to a selected canonical form before comparison or policy checks. |
| [threat model](#mlsecops-and-threat-modeling) | A structured account of assets, actors, trust boundaries, abuse cases and mitigations. |
| [model supply chain](#ai-llm-and-microservices-security) | Dependencies and artifacts involved in acquiring, building and deploying a model-backed service. |
| [prompt injection](#ai-llm-and-microservices-security) | Untrusted content that attempts to alter model behavior or exceed intended boundaries. |
| [client-side dependency](#xss-defense-and-client-side-supply-chain) | A browser-delivered library or component whose integrity and update path affect application security. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- **SEC522: Application Security: Securing Web Applications, APIs, and Microservices** — **about 30 hours**. This is SANS’s published duration estimate; self-paced access and instructor-led schedules vary. It is the official affiliated preparation course, not an exam prerequisite; check current course scope, delivery, access, fees and version at [SANS](https://www.sans.org/cyber-security-courses/application-security-securing-web-apps-api-microservices).
- **Technical reference:** [https://wstg.owasp.org/v4.2/](https://wstg.owasp.org/v4.2/) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://owasp.org/www-project-application-security-verification-standard/](https://owasp.org/www-project-application-security-verification-standard/) — supports selected concepts and does not define GIAC exam coverage.

**Objective wording gap:** the current final outcome heading is “XSS Defense and Client-Side Supply Chain,” but the public description duplicates the AI/LLM and Microservices Security description. This guide preserves the heading and does not infer the intended description.

**VERIFY CURRENT** — objective versions, thresholds, service behavior, standards, course access and related product details can change.
