---
title: Claude Certified Developer – Foundations
description: Exam access, scheduling evidence and independent preparation for Claude partners.
---

# Claude Certified Developer – Foundations

> **Independent AI-assisted reference** · Public sources checked. **VERIFY CURRENT** access, fees and timing with the issuer. Official terms take precedence.

🟠 **Restricted access** · Claude Partner Network · December 20, 2026

The [certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) requires age 18 or older, a supported location and a recognized work email at a partner organization. Start in Partner Academy and use single sign-on to Pearson. Confirm the fee and appointment there.

**Planning figures** · US$125 before discounts · 120 minutes in a 135-minute appointment · scaled pass score 720 on a 100–1,000 scale.
The FAQ lists 70 questions, including 10 unscored.

The July 2026 guide lists 53 questions. Use the newer FAQ for scheduling and check your confirmation. The guide describes multiple-choice and multiple-response items and 12 months of validity.
The public materials reviewed do not require a prior certification.

[Study guide with domain exercises and answer key](../../guides/CCDV-F-claude-certified-developer-foundations.md)

## CCDV-F domain practice

The [July 2026 exam guide](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf) linked from [Partner Academy](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) supplies the weights. The exercises are independent suggestions for each domain. The map covers public domains.

| Domain | Weight | Practice with fictional data |
|---|---:|---|
| Agents and Workflows | 14.7% | Trace the exit condition for an agent that cannot locate an order. |
| Applications and Integration | 33.1% | Design a client that validates inputs, records request IDs and handles temporary failures. |
| Claude Code | 3.1% | Limit a coding session to a test fixture and review the resulting diff. |
| Eval, Testing, and Debugging | 2.6% | Turn a failing tool trace into a repeatable regression test. |
| Model Selection and Optimization | 16.8% | Compare latency and accuracy on the same small evaluation set. |
| Prompt and Context Engineering | 11.0% | Keep untrusted ticket content separate from instructions. |
| Security and Safety | 8.1% | Require server-side authorization before returning order data. |
| Tools and MCPs | 10.6% | Define an MCP lookup schema and test malformed arguments. |

## Self-check

Start with Building with the Claude API and Introduction to Model Context Protocol in the [public Claude Academy study routes](claude-academy.md).

A tool receives a valid order ID from another customer. Should the call proceed? The integration must verify access for the caller independently of schema validation. A good test records a denial without returning the order.
