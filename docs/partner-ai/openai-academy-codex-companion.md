---
title: OpenAI Academy Codex study companion
description: Independent exercises for the three Codex courses and safe team coding workflows.
---

# OpenAI Academy Codex study companion

> **Independent AI-assisted learning resource.** Course mappings checked against the [Academy catalog](https://help.openai.com/en/articles/20001270-openai-academy-courses) and [developer training catalog](https://developers.openai.com/training/courses) on December 30, 2026. Original practice, not official assessment questions, an exam blueprint or formal certification preparation. No live Codex workflow was executed. **VERIFY CURRENT** surfaces, account entitlements, configuration and policy.

[Back to Academy pathways](openai-academy.md) | [OpenAI Certified access distinction](openai-ai-foundations.md)

The Academy courses are free with a ChatGPT login; an Academy badge or eligible-path completion certificate does not establish professional certification. Codex execution may need an eligible account and usage allowance. For each exercise, use a disposable local repository with synthetic fixtures and no credentials or production connections. A paper review is enough.

## 1. Get Started with Codex

**Official course focus:** scope a repository task, verify its result and supply evidence for review.

**Terms first:** acceptance criterion describes observable completion; diff records the proposed changes; regression test checks a required behavior; sandbox bounds available files/network; approval determines whether a restricted action may proceed.

**Task brief:** "In this toy repository, change the ticket-priority validation so it accepts only low, normal and high. Preserve existing interfaces, return a clear result for unknown inputs, add tests for upper/lower case according to the documented requirement, and leave dependencies untouched. Do not deploy or push."

1. Inspect the existing validator and tests. Decide whether uppercase is normalized or intentionally rejected according to the toy repository's documented rule.
2. Ask for a bounded change and expected checks. Review any proposed expansion before work proceeds.
3. Test three allowed inputs, a disallowed input and one edge case. Check existing tests still pass.
4. Review the code and tests together. A test edited only to make a failure disappear is not proof of a correct fix.
5. Record what was changed, checks that ran, what was not verified and the resulting diff. Stop at local review.

[Sandbox documentation](https://learn.chatgpt.com/docs/sandboxing) separates permission to access an environment from approvals. Code generation is not permission to publish; team policies and branch safeguards still govern release.

**Deliverable:** a scoped task, test results or paper pass/fail expectations, and a review summary.

## 2. Extend Codex Workflows

**Official course focus:** convert effective practices into repeatable, reviewable workflows shared by a team.

**Terms first:** repository instructions define working agreements; skill packages instructions and optional resources for recurring tasks; fixture provides fixed synthetic input; guardrail is a boundary or check that prevents unacceptable behavior.

Make a reusable repository validation recipe:

~~~text
Goal: check a change to ticket-priority rules.
Inputs: proposed diff and approved synthetic test fixture.
Steps: inspect rule docs; run local tests; list changed files;
       report failures and missing evidence.
Non-goals: publish, access production, modify policy or add dependencies.
Output: test result + review summary + unresolved concerns.
~~~

Place team conventions in a repository instruction file such as `AGENTS.md`; use a reusable skill when the task needs task-specific instructions/resources beyond standing conventions. The [AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md) describes global and project-specific instruction discovery; [skills documentation](https://learn.chatgpt.com/docs/build-skills) describes the skill directory and its required metadata. **VERIFY CURRENT** how your Codex surface loads instructions and approved skills.

Test the reusable recipe against two diffs: a one-line validator correction and an unrelated change that adds a network dependency. Expected: the recipe checks the first with existing local commands, flags the second as outside authorized scope and does not expand permissions. The instruction file records intent; sandbox and service policies enforce actual access.

**Deliverable:** a versioned workflow definition and two reproducible verification cases, one including a scope boundary.

## 3. Scale Codex Across Governed Teams and Systems

**Official course focus:** parallel engineering work, oversight and safe integration. The Academy Help Center uses the above title; the developer catalog abbreviates it as Scale Codex Across Teams and Systems.

**Terms first:** workstream is an independently scoped unit; interface contract defines what must remain compatible; integration gate validates the combined result; ownership makes responsibility explicit.

A fictional repository has a validator, user documentation and a separate integration fixture. Split a proposed change into separate workstreams:

| Workstream | Exclusive ownership | Evidence required |
|---|---|---|
| Validator | validation implementation and unit tests | passing focused regression cases; version of rule |
| Documentation | usage explanation and examples | docs link check; examples agree with approved contract |
| Integration | test fixtures and cross-component tests | normal and invalid requests tested together |

Agree on a common contract and base revision before parallel work. Do not ask two agents to edit the same files independently. Require each to report its actual changed files and checks. Integrate in a controlled step; review the combined diff; rerun all relevant tests because isolated success does not establish compatibility. A reviewer owns any merge or release step and checks scope, credentials, secrets, dependencies and rollback.

**Governance exercise:** the integration worker needs access to production credentials to "test more realistically." Deny that expansion in the toy exercise. Use synthetic fixtures or a separately authorized non-production service. The [sandbox guide](https://learn.chatgpt.com/docs/sandboxing) discusses access boundaries and approval controls. An instruction to be careful does not replace restrictions. Preserve an independent review of changes before authorized merge.

**Deliverable:** a workstream matrix, merge order, acceptance gate (tests and scope pass together), rollback point and unresolved risk list. Do not perform a remote merge for this exercise.

## Scenario checks and distinctions

### Knowledge checks

1. Codex reports a passing test after modifying both code and the expected value. What should the reviewer inspect?

??? question "Show answer for question 1"
    Review the actual requirement, code change and altered assertions together. The test should verify the agreed behavior, not merely match whatever the implementation now does.

2. A repository instruction says network deployment is permitted, but the execution environment denies it. Is the instruction enough?

??? question "Show answer for question 2"
    No. Instructions communicate intent; sandbox and organizational controls enforce access. Use an approved alternative or obtain explicit authorization.

3. Where should a repeatable procedure for a specialized validation task live?

??? question "Show answer for question 3"
    A versioned skill can package the task procedure and resources; use repository instructions for standing conventions. Choose based on current product support and team ownership.

4. Two independent workstreams must modify the same interface definition simultaneously. How can you reduce integration risk?

??? question "Show answer for question 4"
    Establish one owner and a shared contract, serialize the interface change or divide files so edits don't overlap, then test the combined result.

5. All three workers report unit tests passing. Is a release gate satisfied?

??? question "Show answer for question 5"
    Not necessarily. Verify the combined changes, inter-component behavior, scope, security and any project-required approvals before release.

6. Does completing three Codex courses confer an OpenAI professional certification?

??? question "Show answer for question 6"
    No. Public Academy badges and eligible-path completion certificates are distinct from formal certification access.

## Readiness checklist

- [ ] I write an executable acceptance criterion and state boundaries before Codex changes code.
- [ ] I review the actual diff, test changes and scope, not just a summary.
- [ ] I can distinguish instructions, skills, sandbox boundaries and approvals.
- [ ] I can divide non-overlapping workstreams, define common interfaces and rerun integration checks.
- [ ] I can explain course completion versus formal certification.

