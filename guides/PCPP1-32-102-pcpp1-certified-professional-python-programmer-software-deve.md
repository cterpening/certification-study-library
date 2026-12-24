---
exam_code: PCPP1-32-102
vendor_id: python-institute
official_blueprint: https://pythoninstitute.org/pcpp1-exam-syllabus
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# PCPP1-32-102 PCPP1 – Certified Professional Python Programmer: Software Development Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus) is authoritative. This review uses the public edition available on December 24, 2026. Examples and checks are original practice.

**Preparation** — The syllabus assumes associate-level Python fluency. Practice design, maintenance and integration tasks. Verify formal registration requirements with the issuer.

**VERIFY CURRENT.** 45 questions and 72% passing score. The issuer profile headline lists 70 minutes, but its FAQ says the final blueprint does not specify duration. Confirm the duration shown for your current voucher or booking. Blueprint 1.3. Verify delivery and version before scheduling. [Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus), [issuer profile and duration FAQ](https://pythoninstitute.org/pcpp1)

**Syllabus revision** — November 6, 2026. Compare this code with your voucher and use the matching syllabus. Earlier editions have different section numbers.

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Advanced Object-Oriented Programming and Core Syntax](#domain-1) | 15% | 5 |
| [Abstract Classes, Metaclasses, and Exception Groups](#domain-2) | 12% | 4 |
| [Data Modeling, Object Mechanics, and Type Systems](#domain-3) | 19% | 6 |
| [Advanced Text Processing, String Formatting, and Security](#domain-4) | 12% | 4 |
| [Code Development and Maintenance: Conventions, Best Practices, and Standardization](#domain-5) | 15% | 5 |
| [Communication with Services and Logging](#domain-6) | 15% | 5 |
| [Collaborative Engineering and AI-Assisted Development](#domain-7) | 12% | 4 |

## Advanced Object-Oriented Programming and Core Syntax {#domain-1}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 1.1 · Perform Python Core Syntax Operations with Special Methods {#practice-1}

Special methods connect a class to operations such as length, iteration and comparison. Implement the smallest protocol that matches the object’s meaning. [Python3.13 data model](https://docs.python.org/3.13/reference/datamodel.html)

**Failure clue** — A custom collection reports a negative length.

### 1.2 · Design and Apply Function and Class Decorators {#practice-2}

A decorator replaces the decorated binding with the callable it returns. Nested decorators apply from the inside out. Preserve wrapped metadata and return the underlying result from a tracing wrapper. [Python3.13 functools](https://docs.python.org/3.13/library/functools.html)

**Failure clue** — A logged computation suddenly yields None.

### 1.3 · Design and Use Class Methods and Static Methods {#practice-3}

A class method receives the calling class while a static method receives no implicit instance or class. Implement an alternate constructor using cls and a stateless validator as a static method. [Python 3.13 built-in functions](https://docs.python.org/3.13/library/functions.html)

**Failure clue** — A subclass factory returns a base instance.

### 1.4 · Implement Properties and Descriptors for Attribute Management {#practice-4}

Descriptors intercept attribute access. A property is useful for one attribute while a reusable descriptor can enforce a shared rule. Store managed values under a distinct backing name on each instance. [Python3.13 data model](https://docs.python.org/3.13/reference/datamodel.html)

**Failure clue** — A setter assigns its own public attribute and repeats indefinitely.

### 1.5 · Extend Built-in Python Classes Through Subclassing {#practice-5}

Subclassing built-ins can change selected operations without automatically preserving subclass invariants in all paths. Test construction, mutation and slicing independently before relying on a specialized container. [Python3.13 data model](https://docs.python.org/3.13/reference/datamodel.html)

**Failure clue** — A list subclass loses its extra behavior after slicing.

## Abstract Classes, Metaclasses, and Exception Groups {#domain-2}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 2.1 · Define and Implement Abstract Classes and Methods {#practice-6}

An abstract base class defines obligations concrete subclasses must satisfy. Leave required behavior abstract until a subclass supplies a usable implementation. [Python3.13 abstract base classes](https://docs.python.org/3.13/library/abc.html)

**Failure clue** — A purported implementation misspells an abstract method.

### 2.2 · Explain and Apply Metaprogramming Concepts {#practice-7}

A metaclass controls class creation while a class decorator receives the class after creation. Use a decorator for simple registration instead of introducing a custom metaclass without a creation-time requirement. [Python3.13 data model](https://docs.python.org/3.13/reference/datamodel.html)

**Failure clue** — A registry is populated only after constructing instances.

### 2.3 · Analyze Advanced Exception Objects and Chaining {#practice-8}

An explicit exception cause connects a translated error to its original failure. Raise a domain-specific error from the parsing exception while preserving diagnostic context. [Python 3.13 errors and exceptions tutorial](https://docs.python.org/3.13/tutorial/errors.html)

**Failure clue** — A high-level message obscures the input failure.

### 2.4 · Analyze and Handle Exception Groups {#practice-9}

Exception groups carry several failures. An except-star clause handles the matching subgroup. Separate invalid records from service failures in a batch result. [Python 3.13 try statement](https://docs.python.org/3.13/reference/compound_stmts.html)

**Failure clue** — Only one category appears handled and the remaining exceptions surface later.

## Data Modeling, Object Mechanics, and Type Systems {#domain-3}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 3.1 · Apply Shallow and Deep Copying Operations {#practice-10}

A shallow copy duplicates the outer container while retaining references to inner objects. Deep copying recursively copies supported contents. Deep-copy nested mutable settings when edits must be independent. [Python3.13 copy](https://docs.python.org/3.13/library/copy.html)

**Failure clue** — Changing a nested list also changes the original configuration.

### 3.2 · Serialize and Deserialize Python Objects {#practice-11}

Serialization converts object state to a representation that a corresponding reader can reconstruct. Use a defined data schema across trust boundaries and restrict pickle to trusted sources. [Python3.13 pickle](https://docs.python.org/3.13/library/pickle.html)

**Failure clue** — An external file is treated as safe just because it has a familiar extension.

### 3.3 · Process Structured Data Using CSV, JSON, and XML {#practice-12}

CSV rows, JSON values and XML trees differ in how they represent nested data and field types. Define an explicit schema before converting records between formats. [Python3.13 JSON](https://docs.python.org/3.13/library/json.html)

**Failure clue** — An identifier loses its initial zeros in an intermediate conversion.

### 3.4 · Apply Type Hints and Type Annotations {#practice-13}

Annotations describe intended types. Ordinary Python calls do not enforce the annotations by themselves. Validate data at an external boundary when incorrect types create operational risk. [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)

**Failure clue** — A string reaches a function annotated for integers.

### 3.5 · Implement Advanced Dataclasses and Initialization Logic {#practice-14}

A dataclass generates common methods from declared fields. A default factory creates values separately for each instance. Use `field(default_factory=list)` for per-instance collections and check dependent fields in post-initialization. [PCPP1 – Certified Professional Python Programmer: Software Development (PCPP1-32-102) official scope](https://pythoninstitute.org/pcpp1-exam-syllabus)

**Unconfirmed — validation needed.** Run the local Order example and compare equal objects and invalid identifiers.

**Failure clue** — Two records unexpectedly share mutable state supplied by the same external list.

### 3.6 · Implement Context Managers and Manage Resource Lifecycles {#practice-15}

A context manager separates resource acquisition and release from ordinary processing. Return a false value from exit when an exception should propagate after cleanup. [Python3.13 contextlib](https://docs.python.org/3.13/library/contextlib.html)

**Failure clue** — A failed operation appears successful because the manager suppressed the error.

## Advanced Text Processing, String Formatting, and Security {#domain-4}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 4.1 · Analyze Immutable Data Types and Their Uses {#practice-16}

Immutable outer structure does not guarantee immutable contents or hashability. Use stable, hashable field values for dictionary keys. [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html)

**Failure clue** — A tuple containing a list cannot serve as a key.

### 4.2 · Apply Regular Expressions for Advanced Text Processing {#practice-17}

Regular expressions distinguish finding a matching portion from validating the entire string. Use a full match for a fixed-width order identifier. [PCPP1 – Certified Professional Python Programmer: Software Development (PCPP1-32-102) official scope](https://pythoninstitute.org/pcpp1-exam-syllabus)

**Unconfirmed — validation needed.** Compare fullmatch results for AB12 and AB12x in the exercise below.

**Failure clue** — A search accepts trailing characters after a valid prefix.

### 4.3 · Construct and Analyze Advanced String Formatting {#practice-18}

Format fields combine alignment, width and precision. Width normally sets a minimum. Specify fixed precision for a numeric display and handle unusually large values separately. [Python 3.13 file input and output](https://docs.python.org/3.13/tutorial/inputoutput.html)

**Failure clue** — Large values spill beyond a report column.

### 4.4 · Evaluate Secure Dynamic Templating and Injection Risks {#practice-19}

Templates and their data have different trust requirements. Output formatting alone does not provide context-specific escaping. Keep templates under application control and treat externally supplied content as data. [PCPP1 – Certified Professional Python Programmer: Software Development (PCPP1-32-102) official scope](https://pythoninstitute.org/pcpp1-exam-syllabus)

**Unconfirmed — validation needed.** Pass a missing field to string.Template.substitute and compare safe_substitute on the same input.

**Failure clue** — User-provided text controls which object attributes a template accesses.

## Code Development and Maintenance: Conventions, Best Practices, and Standardization {#domain-5}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 5.1 · Explain Python Enhancement Proposals and Python Philosophy {#practice-20}

Python Enhancement Proposals document changes, conventions and design principles. Their status and purpose matter. Check the specific proposal and the target interpreter before assuming a feature is available. [PEP20 Zen of Python](https://peps.python.org/pep-0020/)

**Failure clue** — A design recommendation is mistaken for an enforced language rule.

### 5.2 · Apply PEP 8 Coding Conventions and Best Practices {#practice-21}

PEP 8 provides conventions for readable Python source and consistent naming. Follow project conventions and separate unrelated formatting changes from bug fixes. [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)

**Failure clue** — A mechanical rename breaks a public keyword argument.

### 5.3 · Apply PEP 257 Documentation Conventions {#practice-22}

A docstring is the first statement in the documented scope and describes the public contract. Document the result, side effects and meaningful exceptions in addition to a short summary. [PEP 257 — Docstring Conventions](https://peps.python.org/pep-0257/)

**Failure clue** — A descriptive comment is missing from generated API help.

### 5.4 · Use Linters, Formatters, and Code Quality Tools {#practice-23}

Formatters standardize presentation while linters flag selected code patterns. Neither establishes functional correctness. Run behavioral tests separately from formatting and lint checks. [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)

**Failure clue** — All style checks pass despite an incorrect tax formula.

### 5.5 · Analyze Dead Code and Code Coverage {#practice-24}

Coverage reports show execution, while assertions establish what a test actually checks. Examine untested branches and callers before removing apparently unused code. [PCPP1 – Certified Professional Python Programmer: Software Development (PCPP1-32-102) official scope](https://pythoninstitute.org/pcpp1-exam-syllabus)

**Unconfirmed — validation needed.** Compare branch coverage before and after adding a case for an unvisited conditional path.

**Failure clue** — A rare recovery path is labeled dead because the test suite never reaches it.

## Communication with Services and Logging {#domain-6}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 6.1 · Explain Fundamental Network Programming Concepts {#practice-25}

Stream sockets carry bytes without preserving application message boundaries. Define message framing and accumulate data until the complete expected record arrives. [Python3.13 socket reference](https://docs.python.org/3.13/library/socket.html)

**Failure clue** — A partial read is decoded as a complete message.

### 6.2 · Use HTTP in Python Applications {#practice-26}

HTTP responses have a status, headers and optional content. A successful transport does not guarantee a usable response. Check status and expected content before decoding a response and set an explicit timeout. [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)

**Failure clue** — A client attempts JSON parsing on an empty successful reply.

### 6.3 · Interact with REST Web Services {#practice-27}

REST clients combine resource identifiers, method semantics and representation validation. Check whether an operation can safely be repeated before retrying after a timeout. [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)

**Failure clue** — A repeated create request produces two orders.

### 6.4 · Implement Database Operations Using Python {#practice-28}

Parameterized statements bind data separately from the database instruction. Transactions group related writes. Update related balances within one transaction and handle failure by rolling back. [Python 3.13 sqlite3 reference](https://docs.python.org/3.13/library/sqlite3.html)

**Failure clue** — One account changes while the corresponding credit fails.

### 6.5 · Configure and Analyze Application Logging {#practice-29}

A logger creates records and handlers send accepted records to destinations. Propagation may forward them to ancestor handlers. Choose one intended handling path and redact sensitive fields. Structured logging adds named fields to an event so downstream systems can filter or serialize them; `structlog` is one implementation, not a Python standard-library feature. Compare a JSON-rendered record with a plain message and check that secret values are excluded. [Python 3.13 logging](https://docs.python.org/3.13/library/logging.html), [structlog documentation](https://www.structlog.org/en/stable/)

**Failure clue** — A message appears twice even though the application logs once.

## Collaborative Engineering and AI-Assisted Development {#domain-7}

[Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus)

### 7.1 · Apply Advanced Version Control Strategies {#practice-30}

Merging integrates histories while rebasing changes the ancestry of replayed commits. Agree on a shared-branch policy before rewriting any published history. [Git merge and conflict recovery](https://git-scm.com/docs/git-merge)

**Failure clue** — Collaborators refer to commit identifiers that no longer match the proposed branch.

### 7.2 · Manage Technical Risks and Development Decisions {#practice-31}

A decision record connects a technical choice to assumptions, risks and exit conditions. Document who owns a migration rollback and what measurable threshold triggers it. [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)

**Failure clue** — A successful trial hides the absence of a recovery plan.

### 7.3 · Integrate AI-Assisted Tools into Professional Engineering Workflows {#practice-32}

Choose a tool for the task: a code-completion model can help with a small local change, retrieval-augmented generation can ground answers in selected references, and an agent can perform a bounded sequence of repository actions. These modes differ in context, autonomy, cost and review effort; none establishes correctness. For an unfamiliar codebase, first map the entry points and tests, give the tool only the relevant context, constrain the requested change, and inspect dependencies, architecture impact and test evidence before accepting it. Use synthetic or approved data. [Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus), [responsible use of GitHub Copilot inline suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions), [responsible use of GitHub Copilot agents](https://docs.github.com/en/copilot/responsible-use/agents)

**Failure clue** — The patch silently broadens the public API.

### 7.4 · Apply Governance and Accountability to AI-Assisted Development {#practice-33}

Treat generated code as untrusted until verified against authoritative API documentation, tests and project policy. Check for nonexistent APIs, hidden dependencies, security defects, license or provenance concerns, and sensitive data exposure. Record the evidence and material AI involvement required by policy, then obtain approval from an accountable person. A passing test suite is evidence for tested behavior, not proof of licensing or complete security. [Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus), [responsible use of GitHub Copilot inline suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions), [responsible use of GitHub Copilot agents](https://docs.github.com/en/copilot/responsible-use/agents)

**Failure clue** — The team cannot explain the provenance of newly generated code.

## Hands-on lab

A library accepts order identifiers consisting of two uppercase ASCII letters and two digits. The previous implementation accepted trailing characters. A reviewer also wants identical orders to compare equal.

Specify the domain boundary with an immutable data class. Compare a valid pair, a valid prefix with a suffix and a non-ASCII digit. Identify which assertion protects each part of the contract.

**Expected reasoning** — Validate the complete input with explicit ASCII ranges. Value equality on a frozen data class makes duplicate identifiers compare consistently. Negative tests should reject invalid forms at construction, before downstream storage.

### Local check

Run this exercise with a local Python 3 interpreter. It uses only the standard library. A successful run prints nothing. Change one assertion to test your prediction.

~~~python
from dataclasses import dataclass
from re import fullmatch

@dataclass(frozen=True)
class Order:
    identifier: str

    def __post_init__(self):
        if not fullmatch(r"[A-Z]{2}[0-9]{2}", self.identifier):
            raise ValueError("Invalid order identifier")

assert Order("AB12") == Order("AB12")
assert len({Order("AB12"), Order("AB12")}) == 1
for bad in ("AB12x", "ab12", "AB1²", "AB1", ""):
    try:
        Order(bad)
    except ValueError:
        continue
    raise AssertionError(bad)
~~~

The assertions passed on Python 3.13.14 during this review. This check covers only this example.

## Knowledge checks

1. [Practice 1](#practice-1) — What happens if `__len__` returns minus one?
2. [Practice 2](#practice-2) — For a wrapper that calls the function and discards its result, what changes?
3. [Practice 3](#practice-3) — What should the inherited constructor instantiate?
4. [Practice 4](#practice-4) — How can a property named price avoid recursive assignment?
5. [Practice 5](#practice-5) — What should be tested for a standard list subclass without a slice override?
6. [Practice 6](#practice-6) — When is the missing implementation detected?
7. [Practice 7](#practice-7) — Where should registration occur if classes must be discoverable on import?
8. [Practice 8](#practice-8) — What does `raise ConfigError() from exc` retain?
9. [Practice 9](#practice-9) — What happens when a group contains ValueError and OSError but only ValueError is handled using except-star?
10. [Practice 10](#practice-10) — Why does copying the outer dictionary fail to isolate its list?
11. [Practice 11](#practice-11) — Is an unsolicited pickle appropriate for ordinary data import?
12. [Practice 12](#practice-12) — How should a code such as 007 survive a round trip?
13. [Practice 13](#practice-13) — Does `def echo(x: int): return x` reject a string at runtime?
14. [Practice 14](#practice-14) — Will a default factory copy an explicitly supplied list?
15. [Practice 15](#practice-15) — What happens when `__exit__` returns True after a ValueError?
16. [Practice 16](#practice-16) — Why does hashing `([1],2)` fail?
17. [Practice 17](#practice-17) — Should `AB12x` match a whole-field rule of two uppercase ASCII letters and two decimal digits?
18. [Practice 18](#practice-18) — Does formatting 12345 with a width of three truncate it?
19. [Practice 19](#practice-19) — How should an invoice renderer accept a customer name containing braces?
20. [Practice 20](#practice-20) — Does the preference for explicit code make an implicit conversion a syntax error?
21. [Practice 21](#practice-21) — Should a released parameter be renamed solely to match local style?
22. [Practice 22](#practice-22) — Why does an ordinary comment not appear in the function’s docstring?
23. [Practice 23](#practice-23) — Which evidence should block a release with a known wrong total?
24. [Practice 24](#practice-24) — Does zero coverage prove a branch cannot run?
25. [Practice 25](#practice-25) — Does requesting 100 bytes guarantee that many bytes from a stream socket?
26. [Practice 26](#practice-26) — How should a documented 204 No Content response be handled?
27. [Practice 27](#practice-27) — What should the client establish before retrying an ambiguous creation?
28. [Practice 28](#practice-28) — How can an in-memory test demonstrate atomicity?
29. [Practice 29](#practice-29) — What should be inspected first when a child and root logger both have handlers?
30. [Practice 30](#practice-30) — What approach preserves existing commits when integrating divergent shared work?
31. [Practice 31](#practice-31) — What should a reviewer request before approving an irreversible data change?
32. [Practice 32](#practice-32) — How can an unintended signature change be caught before merging?
33. [Practice 33](#practice-33) — What should happen when provenance or permission remains unclear?

## Answers and reasoning

1. Calling len raises ValueError. A length must be a nonnegative integer.
2. Return the wrapped call’s result. Use `functools.wraps` separately to retain descriptive metadata.
3. Use `cls(...)` so the calling subclass controls construction.
4. Validate the amount and write to `self._price`, then read that field in the getter.
5. An ordinary slice produces a list. Verify the result type and implement deliberate conversion if preservation matters.
6. Ordinary instantiation of a class with unresolved abstract methods raises TypeError.
7. Register at class definition time through the decorator and verify importing the module populates the registry.
8. The original exception is available as `__cause__` on the new error.
9. The matching subgroup is handled and the unmatched OSError subgroup propagates.
10. Both dictionaries reference the same list after a shallow copy. Copy that list or use deepcopy for this structure.
11. No. Reject the untrusted pickle and request a constrained data format with validation.
12. Keep it as a string at every step and assert the exact value after parsing the exported result.
13. No. Add runtime validation for that requirement and use static checks during development.
14. No. The factory runs only for an omitted value. Copy supplied data when the contract requires independent ownership.
15. The exception is suppressed. Release the resource and return False or None to propagate it.
16. The list element is unhashable. A nested tuple of integers would work.
17. No. A full match rejects the extra character even though a substring search could find the prefix.
18. No. All five digits appear. Check the formatted length before placing it in a fixed-width report.
19. Pass it as a value to a fixed template, avoid a second formatting pass and apply escaping appropriate to the destination.
20. No. The design principle guides review. The language specification determines valid syntax.
21. Preserve compatibility or plan an explicit transition. Style alone does not justify breaking callers.
22. Comments do not populate `__doc__`. Use a string literal as the first function statement.
23. The failing behavior test. Preserve the case and correct the computation before release.
24. No. Construct an input that triggers its condition or establish that the condition is unreachable through supported entry points.
25. No. A read can yield fewer bytes. Handle partial data and end-of-stream explicitly.
26. Treat the operation as successful without parsing a body. Test that case with a local response fixture.
27. Determine whether the first request committed using a supported lookup or idempotency mechanism. Avoid an unqualified retry.
28. Start an explicit transaction, simulate a failure after the debit, roll back and verify both opening balances.
29. Check propagation. Keep one suitable handler path or disable propagation intentionally for that child.
30. A merge preserves the existing histories. Review the resolved result and rerun the integration tests.
31. Evidence of a tested recovery path, explicit acceptance criteria and a responsible decision owner.
32. Compare the public interface with the previous version and run compatibility tests using existing call patterns.
33. Keep the disputed portion out of the release until the team verifies the source and rights or independently replaces it.

## Readiness checklist

- [ ] [Advanced Object-Oriented Programming and Core Syntax](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Abstract Classes, Metaclasses, and Exception Groups](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Data Modeling, Object Mechanics, and Type Systems](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Advanced Text Processing, String Formatting, and Security](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Code Development and Maintenance: Conventions, Best Practices, and Standardization](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Communication with Services and Logging](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Collaborative Engineering and AI-Assisted Development](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| [Perform Python Core Syntax Operations with Special Methods](#practice-1) | Special methods connect a class to operations such as length, iteration and comparison. |
| [Design and Apply Function and Class Decorators](#practice-2) | A decorator replaces the decorated binding with the callable it returns. Nested decorators apply from the inside out. |
| [Design and Use Class Methods and Static Methods](#practice-3) | A class method receives the calling class while a static method receives no implicit instance or class. |
| [Implement Properties and Descriptors for Attribute Management](#practice-4) | Descriptors intercept attribute access. A property is useful for one attribute while a reusable descriptor can enforce a shared rule. |
| [Extend Built-in Python Classes Through Subclassing](#practice-5) | Subclassing built-ins can change selected operations without automatically preserving subclass invariants in all paths. |
| [Define and Implement Abstract Classes and Methods](#practice-6) | An abstract base class defines obligations concrete subclasses must satisfy. |
| [Explain and Apply Metaprogramming Concepts](#practice-7) | A metaclass controls class creation while a class decorator receives the class after creation. |
| [Analyze Advanced Exception Objects and Chaining](#practice-8) | An explicit exception cause connects a translated error to its original failure. |
| [Analyze and Handle Exception Groups](#practice-9) | Exception groups carry several failures. An except-star clause handles the matching subgroup. |
| [Apply Shallow and Deep Copying Operations](#practice-10) | A shallow copy duplicates the outer container while retaining references to inner objects. Deep copying recursively copies supported contents. |
| [Serialize and Deserialize Python Objects](#practice-11) | Serialization converts object state to a representation that a corresponding reader can reconstruct. |
| [Process Structured Data Using CSV, JSON, and XML](#practice-12) | CSV rows, JSON values and XML trees differ in how they represent nested data and field types. |
| [Apply Type Hints and Type Annotations](#practice-13) | Annotations describe intended types. Ordinary Python calls do not enforce the annotations by themselves. |
| [Implement Advanced Dataclasses and Initialization Logic](#practice-14) | A dataclass generates common methods from declared fields. A default factory creates values separately for each instance. |
| [Implement Context Managers and Manage Resource Lifecycles](#practice-15) | A context manager separates resource acquisition and release from ordinary processing. |
| [Analyze Immutable Data Types and Their Uses](#practice-16) | Immutable outer structure does not guarantee immutable contents or hashability. |
| [Apply Regular Expressions for Advanced Text Processing](#practice-17) | Regular expressions distinguish finding a matching portion from validating the entire string. |
| [Construct and Analyze Advanced String Formatting](#practice-18) | Format fields combine alignment, width and precision. Width normally sets a minimum. |
| [Evaluate Secure Dynamic Templating and Injection Risks](#practice-19) | Templates and their data have different trust requirements. Output formatting alone does not provide context-specific escaping. |
| [Explain Python Enhancement Proposals and Python Philosophy](#practice-20) | Python Enhancement Proposals document changes, conventions and design principles. Their status and purpose matter. |
| [Apply PEP 8 Coding Conventions and Best Practices](#practice-21) | PEP 8 provides conventions for readable Python source and consistent naming. |
| [Apply PEP 257 Documentation Conventions](#practice-22) | A docstring is the first statement in the documented scope and describes the public contract. |
| [Use Linters, Formatters, and Code Quality Tools](#practice-23) | Formatters standardize presentation while linters flag selected code patterns. Neither establishes functional correctness. |
| [Analyze Dead Code and Code Coverage](#practice-24) | Coverage reports show execution, while assertions establish what a test actually checks. |
| [Explain Fundamental Network Programming Concepts](#practice-25) | Stream sockets carry bytes without preserving application message boundaries. |
| [Use HTTP in Python Applications](#practice-26) | HTTP responses have a status, headers and optional content. A successful transport does not guarantee a usable response. |
| [Interact with REST Web Services](#practice-27) | REST clients combine resource identifiers, method semantics and representation validation. |
| [Implement Database Operations Using Python](#practice-28) | Parameterized statements bind data separately from the database instruction. Transactions group related writes. |
| [Configure and Analyze Application Logging](#practice-29) | A logger creates records and handlers send accepted records to destinations. Propagation may forward them to ancestor handlers. |
| [Apply Advanced Version Control Strategies](#practice-30) | Merging integrates histories while rebasing changes the ancestry of replayed commits. |
| [Manage Technical Risks and Development Decisions](#practice-31) | A decision record connects a technical choice to assumptions, risks and exit conditions. |
| [Integrate AI-Assisted Tools into Professional Engineering Workflows](#practice-32) | An AI-produced change should pass the same review and test boundaries as any other contribution. |
| [Apply Governance and Accountability to AI-Assisted Development](#practice-33) | Accountability requires identifiable approval, evidence of verification and appropriate handling of data and source rights. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PCPP1-32-102 outline](https://pythoninstitute.org/pcpp1-exam-syllabus) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Python Professional course series](https://pythoninstitute.org/python-professional-1) | Free official courses, but the issuer says the currently available series prepares for PCPP1-32-101. Use selected lessons for advanced OOP and conventions only; compare the 32-102 candidate guide and outline for exception groups, data modeling, security, quality tools, logging and collaborative/AI topics. | Provider lists 115 hours across the series; select only relevant lessons |
| [PCPP1-32-101 to PCPP1-32-102 candidate guide](https://pythoninstitute.org/assets/6aedfd1a733a0843034573.pdf) | Free official version comparison. Use it to identify changed areas, then plan against the current 32-102 outline. | About 30–45 minutes (library estimate) |
| [PCPP1 Certification Prep (PCPP1-32-102)](https://learn.modernagecoders.com/courses/pcpp1-python-professional-certification-course) | Paid live mentor course; the public page advertises a 20-week program and maps seven domains, including new exception-group, data-model, secure-templating and AI topics. Its 65-minute claim conflicts with the issuer profile headline of 70 minutes and FAQ saying duration is unspecified; do not rely on the course's logistics. Course quality and full coverage were not independently inspected. Verify cohort, price and syllabus before enrolling. | Provider advertises 20 weeks |
| [structlog documentation](https://www.structlog.org/en/stable/) | Free project documentation. Compare structured event logging and JSON output with the exam's logging objective; this is a library reference, not certification training. | About 1–2 hours for a focused logging exercise (library estimate) |
| [Learning Python, 6th Edition](https://www.oreilly.com/library/view/learning-python-6th/9781098171292/) | Paid O'Reilly subscription. Broad language reference for OOP, exceptions, descriptors and metaclasses; the public description targets Python 3.12, and it does not claim 32-102 coverage. Use selectively for foundations; it does not cover the new exam's full data-model, logging or collaborative/AI scope. | About 15–25 hours for selected chapters (library estimate) |
