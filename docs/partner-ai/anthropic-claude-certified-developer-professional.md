---
title: Claude Certified Developer – Professional
description: Exam access, scheduling evidence and independent preparation for Claude partners.
---

# Claude Certified Developer – Professional

> **Independent AI-assisted reference** · Public sources checked. **VERIFY CURRENT** access, fees and timing with the issuer. Official terms take precedence.

🟠 **Restricted access** · Claude Partner Network · December 20, 2026

The [certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) requires age 18 or older, a supported location and a recognized work email at a partner organization. Start in Partner Academy and use single sign-on to Pearson. Confirm the fee and appointment there.

**Planning figures** · US$175 before discounts · 120 minutes in a 135-minute appointment · scaled pass score 720 on a 100–1,000 scale.
The FAQ lists 70 questions, including 10 unscored.

## What you can verify before registering

The FAQ names this exam and gives its fee. The [registration page](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification) displays a free registration step. Budget for the FAQ exam fee. The visible [catalog](https://anthropic-partners.skilljar.com/page/partner-certifications) shows four other exams. We could not confirm booking availability, a public exam code, prerequisites, a weighted guide or any exam-specific renewal exceptions. The FAQ gives a general 12-month term and free, unproctored renewal through Partner Academy before expiry. After a lapse, plan for the full exam and fee.

Ask your partner administrator to confirm the exact title and current guide before buying training. The [Developer Foundations](anthropic-claude-certified-developer-foundations.md) weights apply only to that exam.

## Independent preparation

Review a code change that introduces a new tool. List the permissions it needs, limit the test account to synthetic records and capture each tool result. Compare a successful run with a denied request and a timeout. Keep the diff, trace and regression test together for review.

## Self-check

Start with Claude Code in action and Model Context Protocol advanced topics in the [public Claude Academy study routes](claude-academy.md).

Simulate an interrupted tool call on a fictional billing service. Replay the same request, then try a different customer with the same operation ID. Show that the first replay cannot duplicate a charge and that the second cannot disclose another customer’s result.

## Independent practice

These exercises use fictional data. The issuer has not supplied a public objective map we could verify. These are learning suggestions only.

### Tool reliability under interruption

An interrupted tool response creates uncertainty about the committed outcome. A safe replay must identify the original caller, operation and payload. Separate status lookup from execution and persist a receipt before confirming a completed operation.

Use two fictional tenants and a common order number. Compare retries, denied requests and a changed payload. An identical order ID appears under a second customer. Is it safe to return the first receipt?

**Check your answer** — Authorize access before returning results and scope replay records to the tenant and operation. A changed request requires a new decision. [Supporting material](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

### Regression evidence for code changes

A useful review connects the proposed change with observable behavior, including failure paths. Capture sanitized tool traces and assert effects as well as final text.

Replace a successful tool result with a denied result and inspect the test assertion. The test response says success but no state changed. Why can the suite pass?

**Check your answer** — The test may compare prose only. Add an assertion on the resulting state and verify the denial path cannot report success. [Supporting material](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

### Suggested reading

- [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) — Compare client and server responsibilities for a read-only lookup. Define expected behavior for rejected input and unavailable resources. Public Claude Academy course. Account for progress. 1 hour (Academy estimate). Introductory Python examples. Professional exam coverage is unconfirmed.

- [Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) — Sketch the tool request, argument checks, execution boundary and returned result. Add cases for denied permission and timeout. Public first-party reading. No live calls needed for this exercise. About 30–45 minutes for reading and a paper exercise (library estimate). The application must independently enforce authorization. Confirm current SDK details before coding.

- [Anthropic engineering guide to agent evaluations](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Turn a failed workflow into an evaluation with synthetic inputs, an inspectable trace and a criterion that distinguishes completion from a plausible answer. Public first-party reading. No live calls needed for this exercise. About 40–60 minutes for reading and a paper exercise (library estimate). Engineering practice only. No verified Developer Professional weights follow from this article.
