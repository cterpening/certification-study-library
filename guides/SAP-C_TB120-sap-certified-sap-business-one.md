---
exam_code: C_TB120
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-business-one
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# C_TB120 SAP Certified - SAP Business One (C_TB120) Limited Study Companion

> **Independent AI-assisted resource — Published draft.** SAP is authoritative for the credential, current objectives, exam version, access and booking. This guide is **review required** because the public page does not disclose detailed exam tasks for every topic. Examples below are original learning exercises, not exam questions.

**Scope boundary — VERIFY CURRENT.** The issuer page exposes the credential identity, role context, and recommended Learning Journey, but no detailed public objective list. This is a role-based learning companion, not a complete exam blueprint. [Open the official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-business-one).

**Access and prerequisites — VERIFY CURRENT.** SAP's current public credential page directs candidates to a Learning Hub subscription that includes certification exam attempts, a valid SAP Universal ID with a secondary email, and a technical readiness check. This is exam-access guidance; a Learning Journey prerequisite, recommended experience, product entitlement or partner provisioning requirement does not by itself establish a mandatory exam prerequisite. Individual exam attempts, booking, account entitlement and hands-on environment access were not verified. No separate named prior credential was stated on the page reviewed.

**Issuer-reported assessment format (public page rechecked December 31, 2026):** One scenario-based assessment, 2 hours, 60% pass score; multilingual AI-guided roleplay or English-only recorded video as listed. The role names implementation, logistics, financials and Web client, but no weighted topic map is published. Recheck with SAP; this does not establish live booking.

## Public role evidence

| Evidence visible on the issuer page | What this guide can support |
| --- | --- |
| Credential title and role description for **SAP Certified - SAP Business One** | A starting study path for the named product/role; this is not an official objective map. |
| Recommended SAP Learning Journey | A preparation resource to inspect for modules and hands-on opportunities; its presence does not prove complete exam coverage. |

> **About related items:** adjacent SAP credentials and product concepts are included only as context. Related knowledge is not evidence that SAP tests it.

## Study notes

### Set up a small company model

Use a fictional distributor to connect company setup, chart of accounts, inventory items, document numbering, authorizations and reporting. Decide who owns each master record, which roles may change it, and how an approval is evidenced. SAP's [Implementing SAP Business One course](https://learning.sap.com/courses/implementing-sap-business-one) covers company setup and key settings, authorization/data ownership, numbering, user-defined objects, alerts and approvals, SQL queries and HANA analytics. These are course outcomes, not a detailed exam blueprint.

### Trace logistics and accounting documents

Follow a purchase receipt into inventory and its accounting consequence, then trace a sales document through delivery and invoice. Identify the source document, resulting stock movement, account impact, and reconciliation evidence at each transition. A report total should be explainable from the underlying documents, not just accepted because the dashboard renders.

### Keep database and release boundaries visible

Business One behavior, schema and UI can vary by release and by SAP HANA versus Microsoft SQL Server. Older release 9.x training is not evidence for a current 10.0 deployment. Verify query syntax, screens and available analytics against the target system/version before relying on them; no tenant or lab was accessed for this guide.

## Original practice scenario

On paper, configure a fictional distributor's process: receive 20 units of an item, approve a purchase document, sell 5 units, and produce a stock/account reconciliation.

1. Name the master data and roles needed before the transactions.
2. State which documents change stock and which create accounting consequences.
3. Add an approval threshold and identify the evidence that shows who approved the document.
4. Reconcile opening stock plus receipts minus sales with the ending quantity; separately compare the expected accounting postings.
5. Mark any database, UI or release-specific detail **VERIFY CURRENT** and check it against the target SAP Business One version.

## Readiness check

1. What exact role or topic labels does SAP currently show for this credential?
2. Does SAP publish detailed tasks or weights on the page? If it does not, what scope boundary must stay visible?
3. Which Learning Journey is recommended, and what access or hands-on environment does it require?
4. Which claims in your notes depend on the current release, edition, or partner provisioning?

**Answer check:** Use the issuer page for credential identity and visible scope. Use the linked Learning Journey as preparation. Use current product documentation for behavior. Leave unavailable details explicitly unknown.

## Applied learning and worked examples

These are original synthetic role-learning examples, not actual exam items or a promise of undisclosed exam coverage.

A fictional office-supply distributor begins with 30 units valued under an explicitly hypothetical, constant $20 unit cost. A purchase order for 20 is approved; when 20 units actually arrive, the goods receipt PO raises physical stock to 50. A later sales order commits 8 units; physical stock remains 50 until delivery. Ship 8 units using the documented sales process; on-hand stock becomes 42. Assume perpetual inventory and no tax, fees, returns, opening adjustments or valuation changes. The receipt adds $400 illustrative inventory value, delivery removes $160, leaving $840. The 8-unit sale at $50 each gives a $400 invoice amount, separate from the stock-cost effect; incoming payment is another document/accounting event. Check base/target document references, approval, inventory movements and financial postings according to account determination and localization. In nonperpetual inventory, don't assume the same automatic stock-value posting. No real journal entries or posting formulas were verified in a tenant; actual valuation, Web client feature parity and database/version support must be confirmed. [Sales process](https://learning.sap.com/courses/managing-logistics-in-sap-business-one/running-the-sales-process-in-sap-business-one), [purchasing](https://learning.sap.com/courses/managing-logistics-in-sap-business-one/purchasing-items), [inventory valuation](https://learning.sap.com/courses/managing-logistics-in-sap-business-one/exploring-the-inventory-valuation-methods-in-sap-business-one).

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items. Separate the visible issuer scope from preparation and product behavior.

1. What is the difference between an approved purchase order and the subsequent goods receipt PO?

    **Answer:** The purchase order represents the approved procurement commitment; the receipt records goods actually received and affects physical inventory (and inventory-value postings where perpetual inventory applies).

2. After the approved purchase and actual receipt of 20 units, how many units are physically on hand?

    **Answer:** 50, using the 30-unit opening quantity plus the 20 received.

3. A sales order commits eight units but nothing has shipped. How should physical and committed inventory be distinguished?

    **Answer:** On hand remains 50, while eight units are committed; availability calculations may reflect committed or incoming quantities. A sales order does not itself issue stock in this documented sales flow.

4. After delivering the eight units, what is the simplified on-hand quantity and value at the stated constant unit cost?

    **Answer:** 42 units and $840 (42 × $20), under the hypothetical assumptions. Actual valuation method, costs and postings depend on the company setup.

5. In the example, should a $400 invoice be reconciled as $400 of stock cost?

    **Answer:** No. The fictitious selling price yields an invoice amount of $400, while the constant $20 cost of eight shipped units gives $160 removed from stock. Sales and inventory valuation are different measures.

6. Why distinguish a delivery, invoice and incoming payment?

    **Answer:** They represent fulfillment, a billing/receivable event, and settlement respectively. Trace related documents and accounting according to the configured process rather than treating all as one event.

7. A company without perpetual inventory expects automatic stock-value posting at every goods receipt. What's missing in that assumption?

    **Answer:** Inventory valuation/accounting mode. The supported postings differ between perpetual and nonperpetual inventory, so verify the company settings before setting accounting expectations.

8. A Web client workflow or SQL query appears in an older product-version training course. Can that prove it behaves identically on a customer's current HANA-based deployment?

    **Answer:** No. Confirm product version, supported client features, underlying database/schema, permissions and localization before adapting the example; don't copy release-specific steps as current behavior.

## Key terms and phrases

| Term | Meaning in this guide |
| --- | --- |
| Official credential page | SAP's current public page used here for identity and visible scope; it does not establish booking. |
| Learning Journey | SAP's recommended preparation path linked from the credential page; it may not equal the exam outline. |
| Published topic | A topic label visible on the issuer page. It does not reveal every task or expected answer. |
| Topic weight | The issuer's published percentage range, when present. A missing weight is not zero weight. |
| Role description | A summary of the work associated with a credential; it is not necessarily a list of measured objectives. |
| System-based assessment | The format label shown on some SAP credential pages; exact tools and task details must be rechecked with SAP. |
| Scenario-based assessment | The format label shown on some SAP credential pages; the page does not reveal the live assessment scenario. |
| Provisioning | Access to configure or deliver a solution; SAP may restrict it separately from earning a credential. |
| Prerequisite | An issuer-stated condition for taking an exam or receiving access; distinguish it from recommended experience. |
| Review required | The guide is published with an evidence or scope gap and has not passed the source-validation gate. |
| Goods receipt PO | Receipt document recording goods received against procurement. |
| Committed stock | Quantity allocated to unfulfilled demand; not necessarily physically issued. |
| Delivery | Fulfillment document recording goods issued to the customer. |
| A/R invoice | Customer billing and receivable document. |
| Perpetual inventory | Accounting method that tracks inventory value during relevant inventory transactions. |

## Places to learn
Estimated **about 15–30 minutes** to inspect the public journey page and choose modules; this is a planning estimate based on page/module review, not an SAP-published course runtime.
- [SAP recommended Learning Journey: Implementing SAP Business One](https://learning.sap.com/learning-journeys/implementing-sap-business-one) — Journey duration not visible; covers logistics, accounting, implementation and configuration.
- [Implementing SAP Business One](https://learning.sap.com/courses/implementing-sap-business-one) — **3 hours 19 minutes** / 3 units; no prerequisites. Covers setup, authorizations, customization, queries, alerts, approvals and analytics.
- [Implementing Customization Tools and Analytics in SAP Business One, Web Client](https://learning.sap.com/courses/implementing-customization-tools-and-analytics-in-sap-business-one-web-client) — **3 hours 25 minutes** / 6 units; no prerequisites. Supplemental Web Client coverage for approvals, customization and analytics.

This is a curated starting point, not a complete list of preparation resources. SAP recommended journeys and their course prerequisites describe preparation; they do not define hidden exam tasks or impose exam eligibility requirements unless the credential page says so.

**Review status:** Review required. No exam booking, paid enrollment, partner provisioning, or product lab was performed. Recheck the official page and add a detailed objective map if SAP publishes one.