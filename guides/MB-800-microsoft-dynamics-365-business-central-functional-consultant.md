---
exam_code: MB-800
vendor_id: microsoft
official_blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-800
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-20
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-20
---

# MB-800 Microsoft Dynamics 365 Business Central Functional Consultant Study Guide

[November 20 source check and study resources](../docs/research/2026-11-20-microsoft-refresh-group-05.md#mb-800)

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The October 28, 2026 team refresh reconciles this complete guide and detailed objectives with current public exam, product and learning evidence. See the [October group report](../docs/research/2026-10-28-microsoft-refresh-group-04.md#mb-800) and [sources-and-objectives record](../docs/SOURCE-VALIDATION.md#mb-800-coverage-record). Source limits and unexecuted exercises remain explicit. This is not human review or live product validation. The [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-800) is authoritative.

**English outline effective December 18, 2026.** The [official study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-800) now lists these skills. **VERIFY CURRENT** for other languages. The December 20 check covers scope, with full technical and human review pending.<br>
**Lifecycle:** The [Business Central Functional Consultant Associate credential](https://learn.microsoft.com/en-us/credentials/certifications/d365-business-central-functional-consultant-associate/) is active, renews every 12 months, and has no announced retirement. The exam is 100 minutes, is offered in eight languages, and has a free Practice Assessment.<br>
**Recent blueprint change:** The June 2026 update removed the standalone integration objective, added Copilot and agent setup, substantially revised core setup/basic operations, increased operations weighting, and added inventory transactions. Older courses remain useful only after this gap check.<br>
**Official source:** [MB-800 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-800)

The [September deep-review report](../docs/research/2026-09-28-mb-800-deep-review.md) maps all **123 detailed objectives**, explains source corrections and records the limits of this review. That mapping covers the June edition. Use the December wording for recurring journals and dimension correction.

## How to use this guide

Study each business process as a traceable control chain:

1. requirement, company and role;
2. master data and setup that drive behavior;
3. source document or journal and its state changes;
4. posting groups, dimensions, number series and approvals;
5. ledger entries and general-ledger impact;
6. exception, correction or reversal path;
7. report, reconciliation and audit evidence.

Use a disposable Business Central sandbox or trial. Repeat transactions from setup through posting and correction; screenshots alone do not prove that you understand the accounting and inventory effects.

> **About related items:** A `Related item:` callout adds prerequisite, operational, architectural, or adjacent context that makes the current topic easier to understand. It is useful supporting knowledge, not a claim that the item appears verbatim in the published exam objectives.

## Objective map

| Domain | Weight | Central question |
|---|---:|---|
| Set up Business Central | 20–25% | Can you create a governed company, migrate data, secure it, automate work and configure core behavior? |
| Configure financials | 30–35% | Can you turn accounting policy into accounts, posting groups, dimensions, journals, receivables, payables and assets? |
| Configure sales and purchasing | 10–15% | Can you configure item, customer, vendor, price, discount and location behavior correctly? |
| Perform Business Central operations | 30–35% | Can you execute, trace, reconcile, correct and explain everyday financial, trade, asset and inventory transactions? |

---

## 1. Set up Business Central

### Create a company and move data

Choose the company-creation option according to purpose: production-like setup, evaluation/demo data, or a clean company. Assisted Setup guides common tasks; it does not replace a signed configuration workbook. Record localization, base currency, fiscal year, posting ranges, number series, dimensions, taxes, inventory costing and opening-balance decisions before importing dependent records.

A configuration worksheet organizes tables and setup tasks. A configuration package selects fields, validates relationships, imports/export data and applies package records. Templates provide defaults for repeatable master-data creation. Sequence imports—setup and dimensions before customers/vendors/items, then opening entries—and reconcile counts, balances and rejected rows. A green import status is not financial acceptance.

Opening balances normally enter through journals so the system produces traceable entries. Decide cutover date, open versus historical transactions, customer/vendor/item detail, document application and control-account reconciliation. Rehearse, correct source data, reload, and obtain business sign-off.

> **Related item:** Migration establishes a starting state; master-data synchronization maintains selected facts afterward. A configuration package is not a permanent integration architecture.

### Manage users and security

Synchronize or create users as supported, then separate the concepts:

- a profile/role center shapes the workspace;
- a permission set grants object/data capabilities;
- a security group makes assignments manageable at scale;
- a security filter restricts which records an entitlement can reach;
- user setup can impose business constraints such as posting dates.

Start with standard permission sets, compose least-privilege access through groups, and add custom permission sets only for a documented gap. Test with the target user, not an administrator. Cover direct pages, Edit in Excel, reports, APIs and background jobs. Audit setup and sensitive record changes, protect audit access and define retention/review ownership.

> **Related item:** Personalization hides or rearranges controls; it never revokes permission. Profiles improve usability, while permission sets and filters enforce authorization.

**Check combined permissions.** For multiple permission sets granting access to the same table, Business Central uses the least restrictive security filter. Adding a filtered permission set does not narrow another broader grant. Test every applicable assignment in the intended company, including unfiltered grants. Security filters do not support `*` or `?` wildcards; supported expressions and length limits differ from an ordinary page filter. See [security-filter behavior](https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/security/security-filters) and worked example 1.

#### Configure evidence before testing a permission change

In Change Log Setup, select the relevant tables/fields and insert/modify/delete events, then enable logging. With a test user, make one authorized synthetic permission/setup change and inspect Change Log Entries using the correct company/user/time filters. Session refresh/restart can affect when the entries appear. Field monitoring and Change Log have overlapping-control restrictions; choose the documented mechanism for a sensitive field. See [Change Log configuration](https://learn.microsoft.com/en-us/dynamics365/business-central/across-log-changes).

Test a denied change separately: the lack of a change-log row does not prove an attempted unauthorized write was recorded. Protect log access, retain a review owner and configure retention deliberately. Logging every field indefinitely adds noise and storage, while enabling logging after an incident cannot recover earlier unrecorded changes.

### Configure core functionality

Number series provide controlled identifiers for master data, documents and journals. Define automatic/manual numbering, relationships, dates and collision behavior. Report selection and layouts determine which report runs and how output renders; distinguish Word, RDLC and Excel layouts, defaults, custom copies and per-customer/vendor requirements. Test data, localization, email/print output and upgrades.

Job queues schedule background tasks. Specify category, recurrence, earliest start, concurrency, retry, failure notification and owner. A job that is “ready” is not necessarily completing. Inspect entries and logs, reproduce failures and verify idempotency before rerunning.

Enable Copilot and built-in agent capabilities only after validating geography, licensing, privacy, permissions and business ownership. Treat AI suggestions as proposed actions: identify input/grounding, user confirmation, downstream record change, exception path and audit evidence. Do not grant broader permissions merely to make an agent work.

**Queue states need evidence.** Earliest Start Date/Time is scheduling eligibility, not a completion guarantee. Entries in one category can wait for the running entry. Putting an entry On Hold prevents a future start; it does not stop a run already in progress. Inspect log entries and the affected documents before retrying. See [job-queue scheduling and states](https://learn.microsoft.com/en-us/dynamics365/business-central/admin-job-queues-schedule-tasks).

**Agent setup changes the control boundary.** Current [Payables Agent setup](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-agent-setup) lists the capability as generally available. Availability still depends on the supported country/region, language, permissions and environment billing. Trial mode is available only in production before the agent has been activated. After 50 invoices the agent automatically switches to billable processing. Check activation history and credit availability before a demonstration. Credit exhaustion pauses invoice processing while the scheduled task can remain active, and replenishment can resume a backlog.

**Check whose mailbox access is used.** [Payables Agent setup](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-agent-setup) says activation starts a background task in the activating user's context; configuring a shared mailbox requires Full Access, and Exchange permission propagation can take hours. For multiple companies sharing a mailbox, route invoices into company-specific folders and test the intended company before activation. Folder routing also changes email-review behavior, so reconcile it with the sender controls below. **VERIFY CURRENT:** mailbox delegation, billing and supported environments.

Separate email review, draft review, vendor approval and posting. Finalizing an invoice draft creates an unposted purchase invoice. A vendor credit note follows the draft and review process but skips purchase order matching and results in a purchase credit memo. Check the document type before treating an unmatched item as an exception. An agent-created vendor starts blocked; the agent does not provide vendor-approval workflows. The [Payables Agent overview](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-agent) documents PDF and daily-processing limits—include malformed attachments and exceptions in acceptance tests.

[Known-sender policies](https://learn.microsoft.com/en-us/dynamics365/business-central/payables-agent-known-senders) apply when email review is Manage per sender and no monitored subfolder is configured. Always/Never settings override sender policy; a monitored subfolder bypasses these email-review controls. Do not interpret Approve as permission to post every invoice. Test authenticated internal senders separately using the setup document's rules, and treat mailbox folder routing as a business control.

The [Sales Order Agent](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-order-agent) creates a quote first even when configured to proceed directly to an order. A quote does not reserve stock. Sender email identifies the contact; a forwarded message is matched using the forwarder's address, so a name in the body is insufficient. Use the supported one-time contact association for a forwarded request after verifying it. Review outgoing communications and the task timeline through [agent supervision](https://learn.microsoft.com/en-us/dynamics365/business-central/supervise-agent-tasks); document creation is not shipment, invoicing or cash settlement.

### Set up dimensions

**Practice check.** To analyze sales by department and project, assign dimension values to the postings and use them as reporting filters. Reserve the two global dimension positions for frequent filters. Business Central provides up to eight shortcut dimensions for direct entry on journals and document lines. [Work with dimensions to track and analyze data - Business Central | Microsoft Learn](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-dimensions)

Dimensions classify entries for management reporting without multiplying G/L accounts. Define stable dimension/value codes and ownership. Global dimensions are highly integrated and costly to change; shortcut dimensions simplify entry but do not change the underlying dimension-set model. Default dimensions on G/L accounts, customers, vendors, items and other master data can enforce values or block combinations.

An account-type default applies across a category of accounts; an individual account default can replace that type default. On Dimensions, select the dimension and open **Account Type Default Dim.** to configure the relevant type, value and Value Posting rule. For an original example, suggest department SERVICE for the chosen account type, give one specific account a REPAIRS default and compare the resulting journal lines. Use Code Mandatory with a blank value when a value is required without choosing one automatically; check documented batch-job restrictions before enforcing such rules. See [default dimensions and priorities](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-dimensions).

Priorities resolve competing sources per source code, rather than changing the account-versus-type override. Configure the source code and source priorities, then test customer/item/location conflicts and both header-first and line-first entry. Inspect actual line dimensions and any overwrite prompt before posting. This is a proposed sandbox check, not an executed configuration.

Default-dimension priorities resolve competing defaults. Dimension combinations can block a complete pair or selected values. Test documents containing multiple sources because headers, lines and account types may contribute different defaults. Use the Dimension Correction feature for supported posted-entry corrections with approval and audit evidence; it does not rewrite every operational fact or replace preventive validation.

**Posted dimension correction has a defined scope.** The [Dimension Correction feature](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-troubleshooting-correcting-dimensions) changes G/L entries, not the dimensions on their customer, vendor or item subledger entries. Select and validate the intended entry set, check the required permission, retain the correction history, and decide whether to update analysis views. Cost-accounting synchronization needs separate attention. Reports based on different ledgers can therefore show different dimension allocations after a valid correction.

### Manage approvals with workflows

A native workflow connects an event, conditions, responses and steps. Configure approval users, limits, substitutes/delegation, workflow user groups, notifications and escalation. Decide whether approval follows amount, dimension, responsibility center or another condition. Test submit, approve, reject, delegate, cancel, resubmit, overdue and unavailable-approver paths.

Power Automate can orchestrate adjacent cross-system work, but the native workflow should own the Business Central transaction state when that is the durable system rule. Monitor flow connections separately from Business Central workflow entries.

> **Related item:** A workflow controls a business-state transition; a job queue schedules background execution; a notification communicates an event. Combining them without distinct ownership makes failures hard to diagnose.

---

## 2. Configure financials

**Recurring journal check.** For monthly rent, inspect the recurring method, next posting date and amount after the first posting. If the expense is correct but the department is wrong, review the posted general ledger entries for dimension correction. Posting another rent journal would duplicate the expense.

### Financial policy and chart of accounts

General Ledger Setup controls foundational accounting behavior such as local/reporting currency conventions, posting dates and other shared rules. Accounting periods define the fiscal calendar; permitted posting ranges exist at company and user levels. Payment terms calculate due dates/discounts, payment methods describe settlement behavior, and deferral templates spread revenue or expense according to a schedule. Currency setup requires codes, exchange rates, rounding and gain/loss accounts plus an update/revaluation process.

The chart of accounts should express statutory and management reporting without encoding every department or project as a separate account. G/L account type, direct-posting setting, posting restrictions and account category/subcategory all affect use and reporting. Financial reports combine row definitions/accounts/categories with column definitions, periods, dimensions and calculations. G/L allocations distribute amounts using fixed, percentage or variable bases; test rounding and reversal behavior.

> **Related item:** The chart of accounts classifies the economic nature of a posting; dimensions classify who, where, why or which initiative. Keeping these axes separate makes reporting more maintainable.

### Posting groups: predict the ledger before posting

Posting groups translate business context into G/L accounts. Specific posting groups classify entities or items—for example customer, vendor, bank and inventory posting groups. General business and product posting groups meet in General Posting Setup to choose sales, purchases, cost and related accounts. Inventory Posting Setup combines inventory posting group and location to select inventory accounts.

Multiple posting groups can support a master record that legitimately posts under more than one accounting treatment, but they increase user choice and control risk. For any document line, predict every account before posting: receivable/payable, revenue/purchase, inventory/interim, COGS, tax/VAT, discount and rounding as applicable. Then post and reconcile the actual G/L entries.

> **Related item:** Posting setup is a routing matrix. A correct source document with a wrong posting-group combination can still produce a balanced but economically wrong ledger.

For expected item cost, **Inventory Account (Interim)** belongs in Inventory Posting Setup, selected by location and inventory posting group. **Invt. Accrual Acc. (Interim)** belongs in General Posting Setup, selected by general business/product groups. Do not swap these matrices. Expected cost is an estimate before invoicing and uses interim accounts when configured; the invoice clears the corresponding interim amount and records actual cost. See [expected-cost posting](https://learn.microsoft.com/en-us/dynamics365/business-central/design-details-expected-cost-posting) and [posting-group responsibilities](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-posting-groups).

### Journals and bank accounts

Journal templates define journal purpose/behavior; batches divide work, permissions and number series; lines hold the transactions. Recurring journals add recurrence method/frequency and allocation behavior. Configure bank cards, currency, posting group, account details and import/reconciliation capabilities. Separate preparation, approval and posting where the control model requires it.

Test balancing account versus separate balancing lines, dimensions, document/external document numbers, tax, currency and reversal. Preview posting when available. After posting, follow the register and entries rather than assuming that the journal page preserves the evidence.

### Payables and receivables

Vendor setup combines address, currency, language, payment terms/method, bank information, posting group and purchasing defaults. Purchases & Payables Setup controls shared document/number/posting behavior; payment journals propose and execute vendor settlements. Trace vendor → vendor ledger entry → detailed vendor ledger entry → G/L entry. The detailed entry explains applications, discounts, tolerances and currency effects that change remaining amounts.

Customer setup uses analogous sales, payment, shipping and receivables controls. Sales & Receivables Setup governs documents and posting. Cash receipt journals and Payment Registration capture receipts through different working experiences. Trace customer → customer ledger → detailed ledger → G/L, including partial application, unapplication, discount and tolerance.

Bank details and payment exports are sensitive. Apply least privilege, approval and change audit; validate files and bank responses rather than treating generation as payment completion.

### Fixed assets

Fixed Asset Setup, classes/subclasses, locations and posting groups define structure. Depreciation books hold accounting or tax treatments. A main asset groups separately created component assets; it is different from assigning a class/subclass for classification or a depreciation book for valuation. For an original production-line example, create separate fixed-asset cards for the line and its motor, assign the appropriate books before acquisition, then open **Main Asset Components** on the line and select the motor's FA No. Inspect the resulting main/component fields, and deliberately configure **Allow Posting to Main Assets** in Fixed Asset Setup for the intended posting design. See [asset cards and component setup](https://learn.microsoft.com/en-us/dynamics365/business-central/fa-how-acquire).

Test adding an existing component and changing the component list in a disposable company. Reconcile each card's acquisition, depreciation and ledger history; grouping does not by itself establish that costs were acquired, transferred or depreciated. Compare this component relationship with an ordinary shared asset class. No asset or component transaction was posted here. Understand straight-line, declining-balance and other supported depreciation methods conceptually: basis, dates, conventions, residual value and posting integration determine results.

> **Related item:** A fixed-asset card identifies the asset; a depreciation book defines a valuation/depreciation view; the FA posting group routes transactions to G/L. One physical asset can require more than one accounting book.

---

## 3. Configure sales and purchasing

### Inventory and item structure

Inventory Setup establishes shared behavior. Item categories and attributes support classification/search; base and alternate units of measure require accurate conversions; variants distinguish versions of an item. Locations represent physical or logical inventory points. Stockkeeping units override planning and replenishment settings for an item/location/variant combination.

Know the entry chain: an item transaction creates item ledger entries for quantity, value entries for cost/value changes, and—through expected/actual cost posting and setup—G/L entries. Costing method changes how outbound cost is assigned; Standard, FIFO, Average, Specific and other supported behavior should be understood through transactions rather than definitions. Run and explain Adjust Cost–Item Entries and the relevant G/L posting process.

Keep three controls separate: **Automatic Cost Adjustment** forwards cost changes to related item value entries; **Automatic Cost Posting** transfers value to G/L; **Expected Cost Posting to G/L** controls interim estimates. Choose scheduling from transaction volume and acceptable latency using [Inventory Setup](https://learn.microsoft.com/en-us/dynamics365/business-central/inventory-how-setup-general). A later invoice can change COGS for an earlier shipment through [cost adjustment](https://learn.microsoft.com/en-us/dynamics365/business-central/design-details-cost-adjustment) without changing quantity. Before manual [Post Inventory Cost to G/L](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-how-to-post-inventory-costs-to-the-general-ledger), adjust costs, inspect the test report and resolve skipped entries. A test report with Post cleared does not update G/L.

#### Compare the cost assumption before choosing the item method

| Method | Cost assignment to distinguish |
|---|---|
| FIFO | Uses the eligible earliest receipt cost flow |
| Average | Calculates a weighted cost under configured period and item/location/variant scope |
| Specific | Follows the individually identified receipt through fixed application/item tracking |
| Standard | Uses maintained standard cost and records actual differences through variances |
| LIFO | Uses the latest-receipt assumption; policy/localization restrictions require verification |

See [Business Central costing methods](https://learn.microsoft.com/en-us/dynamics365/business-central/design-details-costing-methods). A serial number does not by itself select Specific costing. Do not change the costing method casually once item ledger entries exist.

For an original simplified example, receive one unit at 40 and another at 60, then sell one after both receipts. FIFO assigns 40, an assumed single average-cost bucket assigns 50 and Specific assigns the cost of the identified unit; a preset standard of 45 assigns 45 with separate variance treatment. Remaining quantity is one in every case. Dates, applications, average-cost period and later adjustment can change actual results, so test the configured method and reconcile value entries rather than treating this paper model as a posted result.

### Customer and vendor master data

Customer configuration includes ship-to addresses, location, shipping agent/service, lead time and sales defaults. Vendor configuration includes order addresses, location, lead time and purchasing defaults. Separate legal/pay-to or bill-to identity from operational ship-to/order addresses. Templates speed entry but need controlled ownership because defaults affect tax, currency, posting and fulfillment.

### Prices and discounts

Purchase and sales price logic selects among item/resource, vendor/customer or groups, currency, unit of measure, quantity and effective dates. Line discounts apply to eligible lines; invoice discounts use document totals and eligibility. Determine whether price, line discount and invoice discount can combine, and preview the result at boundaries such as quantity, date, currency and UOM.

Current [price-list setup](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-record-sales-price-discount-payment-agreements) distinguishes Draft from Active lists; draft lists do not participate in price calculation.

Avoid memorizing screen positions. For each rule, state the eligible party/item, unit/currency, date range, quantity break, precedence and stacking behavior, then prove it on a quote/order.

> **Related item:** Pricing chooses a unit amount; a line discount changes a line; an invoice discount responds to eligible document total. They are separate calculations and may post differently.

---

## 4. Perform Business Central operations

### Navigate, personalize and analyze

Designing changes the application through development, customization changes a profile for users, and personalization changes one user's experience. Know who owns each layer and how to clear/disable it. Apply filters, filter panes and saved views deliberately; preserve context when opening related entries. Page inspection exposes page/table/extension details for diagnosis without granting permission to change them.

Edit in Excel publishes supported edits back through a connector; Open in Excel is export-oriented. Validate keys, allowed edits, permissions and error feedback. Data analysis mode groups, pivots and summarizes list data without requiring a separate report, but the selected fields, filters and company context still define meaning.

### Purchase and sales documents

A purchase quote can become an order. A purchase order supports receipt and invoice as separate quantities/states; over-receipt requires configuration and policy. Reverse a receipt only through supported correction behavior and understand downstream dependencies. Multiple receipts can be combined into one invoice. Blanket orders express longer-term agreement; recurring purchase lines provide reusable defaults; deferrals spread recognized value.

A sales quote can become an order or invoice. Before committing, inspect item availability and dates. Sales orders support shipment then invoicing; reverse shipments through the supported path. Combine shipments, use recurring lines, blanket orders, deferrals and prepayments only when their lifecycle fits the requirement.

For both directions, release freezes a document for downstream processing; reopen permits editing. Compare delete, cancel, credit memo, corrective credit memo and reversal according to whether the document is unposted, partly processed or fully posted. Preserve the audit chain rather than editing history.

**Choose correction by state.** Use [Undo Receipt/Shipment](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-how-reverse-journal-posting) before the quantities are invoiced and when the transaction is eligible. Reverse Transaction is a separate general-journal mechanism; it is not a universal posted-document delete, and the documented additional-reporting-currency limitation requires a different correction process. An unpaid invoice may support Cancel/Correct subject to its origin and shipment state. A partially or fully paid [sales invoice](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-correct-cancel-sales-invoice) needs a credit/return path; a paid purchase invoice or one based on combined purchase receipts needs the [purchase credit/return path](https://learn.microsoft.com/en-us/dynamics365/business-central/purchasing-how-correct-cancel-unpaid-purchase-invoices). Correct related prepayments as necessary, and inspect application/unapplication rather than discarding the receipt history. For returned inventory, [exact cost reversing](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-process-sales-returns-cancellations) links to the original item entry, preserving its original cost.

**Over-receipt is not an invoice agreement.** An [over-receipt code](https://learn.microsoft.com/en-us/dynamics365/business-central/purchasing-how-record-purchases) defines quantity tolerance and can require approval. Receiving extra units does not settle their financial treatment with the vendor. Work through the quantity and invoice decisions separately in example 3.

#### Reuse lines or release a blanket quantity

For recurring purchases, create a recurring-line code with the standard items/accounts/quantities, assign it to the vendor and choose manual/automatic/ask behavior per document type. Insert it with Get Recurring Purchase Lines on a new document and inspect calculated prices/discounts there; the recurring definition does not fix those prices. See [recurring purchase lines](https://learn.microsoft.com/en-us/dynamics365/business-central/purchasing-how-work-recurring-purchase-lines). Repeat the pattern for a customer with Recurring Sales Lines. The batch Create Recurring Sales Invoices uses assigned codes and valid dates, then creates invoices for review/posting. See [recurring sales workflow](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-work-standard-lines). Test two eligible codes and a changed price so insertion does not silently select the wrong agreement.

A blanket order records the larger agreement. Create dated quantity lines, specify the quantity to release for the next order and use Make Order; keep the blanket reference and inspect quantities shipped/received and invoiced as the child orders progress. Blanket quantities do not themselves affect availability. See [blanket sales and purchase workflow](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-to-create-blanket-sales-orders). For a synthetic 120-unit agreement released as 30, then 40, reconcile 70 released with the remaining agreement and actual fulfillment; an order number is not shipment evidence. Use purchase receipt quantities for the purchasing counterpart. Test an attempted child quantity above its blanket quantity. A recurring-line template is neither a blanket commitment nor automatic posting.

### Financial documents, journals and payments

Process purchase/sales invoices and credit memos with correct application and reason. A posted correction must reverse both business and ledger effects. Prepayments create invoices/payments before final fulfillment and must be applied through the final document lifecycle.

Payment and cash-receipt journals post cash and apply entries. Payment Registration offers an invoice-centric receipt experience. Application connects an open payment/credit to invoices; unapplication restores open detailed-ledger effects without deleting history. Reverse posted journals only when supported and understand what dependent entries prevent reversal.

Bank reconciliation matches statement lines to bank-account ledger entries, explains differences and posts adjustments. A successful import is not reconciliation. Recurring journals and G/L allocations automate repeated/distributed postings but still need period, dimension, amount and reversal controls. Exchange-rate adjustment revalues open foreign-currency entries; distinguish realized and unrealized gains/losses. Dimension Correction changes supported posted dimensions under audit. G/L currency revaluation has different scope from customer/vendor/bank adjustments.

**Revaluation and closing controls.** [G/L account revaluation](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-revalue-account-balances) adjusts accumulated source-currency balances by G/L account, currency and dimension combination through a reviewable journal. It preserves source-currency amounts while changing LCY valuation. Do not revalue control-account balances already adjusted through customer, vendor or bank processes. Source-currency tracking does not itself enable revaluation. Closing accounting periods marks the year closed irreversibly but still permits prior-year entries if posting ranges allow them; repeat the income-statement closing process after such entries. See [closing accounting periods](https://learn.microsoft.com/en-us/dynamics365/business-central/year-close-account-periods).

For [bank reconciliation](https://learn.microsoft.com/en-us/dynamics365/business-central/bank-how-reconcile-bank-accounts-separately), distinguish imported statement lines, matched bank-ledger entries, outstanding timing items and missing postings. A bank fee missing from the ledger needs a posting, not a forced match. The [Copilot reconciliation assist (preview)](https://learn.microsoft.com/en-us/dynamics365/business-central/bank-reconciliation-with-copilot) supplements ordinary automatch and proposes additional matches/accounts; review those proposals before posting. Localization and current operational limits matter.

#### Combine fulfilled lines and account for deposits

For a combined sales invoice, start with posted, uninvoiced shipments for the compatible customer/currency, create the invoice header, use Get Shipment Lines, select the intended remaining quantities and review/post. The invoice updates the originating orders' invoiced quantities but does not automatically remove every completed order. See [combined-shipment invoicing](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-to-combine-shipments-on-a-single-invoice). For purchasing, use the corresponding purchase invoice and Get Receipt Lines to select posted, uninvoiced receipts for the same vendor/currency; reconcile the selected receipt/order references and remaining quantities before posting. A receipt already invoiced is not a second billable receipt. See [combined-receipt workflow](https://learn.microsoft.com/en-us/dynamics365/business-central/purchasing-how-to-combine-receipts). Test a wrong-party or already-invoiced selection rather than copying freehand lines that lose the source link.

For a prepayment, set the appropriate posting accounts/number series and customer/vendor/item defaults, create the order, review the calculated deposit and post the prepayment invoice. Post/apply the payment through the appropriate receipt/payment process, then reconcile prepayment deduction on the final invoice. For an assumed 2,000 order with a 25% deposit, the deposit is 500 and the later remaining amount is 1,500 before tax/rounding and other changes. A prepayment credit memo is required before deleting a line whose prepayment was invoiced; do not just reduce its quantity. See [prepayment invoice lifecycle](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-invoice-prepayments). **VERIFY CURRENT:** posting setup, tax, blocking-unpaid-prepayment behavior and correction eligibility. No invoice/payment was posted here.

### Fixed-asset and inventory operations

Post fixed-asset acquisition, depreciation and disposal with the intended depreciation book, dates and integration. Reconcile FA ledger entries to G/L and explain gain/loss on disposal.

Inventory receipts and shipments adjust quantity outside normal sales/purchase flows when appropriate. Transfers move quantity between locations and may use in-transit state. Physical inventory counts compare expected and observed quantity; post only reviewed differences. Reclassification changes dimensions such as location/bin/variant without representing purchase or sale. Cost adjustment updates value assignment and can create later value/G/L postings.

> **Related item:** Quantity and value are related but not identical timelines. An item ledger entry carries quantity; value entries can arrive or adjust later, so operational availability can be correct while cost remains provisional.

---

### Prove depreciation and inventory changes through entries

Straight-line allocates the depreciable amount across its configured life; declining-balance front-loads expense using a declining basis. Combined DB/SL methods switch according to their rules, Manual requires deliberate entries and a user-defined method requires the configured depreciation table. For an original full-year paper model with cost 18,000 and no salvage, three-year straight-line gives 6,000 per year; a 30% declining assumption gives 5,400 then 3,780. This is a conceptual comparison, not a prediction for every Business Central day convention. See [depreciation methods](https://learn.microsoft.com/en-us/dynamics365/business-central/fa-depreciation-methods).

To exercise the actual book, verify acquisition, starting date/method/life and G/L integration, run Calculate Depreciation for the chosen book/date/filter, review the proposed journal lines and post, then reconcile FA and G/L entries. A calculation job proposing lines does not itself establish posted depreciation. Test a Manual book and a previously posted period. See [depreciation proposal and posting](https://learn.microsoft.com/en-us/dynamics365/business-central/fa-how-depreciate-amortize).

For a simple location without directed warehouse handling, use an Item Journal positive adjustment for a justified nonpurchase receipt and negative adjustment for a justified nonsales issue. Specify item, date, location, quantity and tracking/cost context; preview/post and inspect item/value/G/L entries. For a physical count, calculate the expected quantity in the Physical Inventory Journal, control movements while counting, enter the observed quantity and review/post only the difference. If expected is 25 and observed 23, the adjustment is −2, not a new receipt of 23. Advanced warehouse locations require their warehouse count/register and item-ledger synchronization path. See [counting and quantity-adjustment workflow](https://learn.microsoft.com/en-us/dynamics365/business-central/inventory-how-count-adjust-reclassify).

For a location transfer, configure locations/routes, create the transfer and choose the supported direct or in-transit mode. Ship then receive for an in-transit transfer; goods in transit are not destination stock yet. For supported direct reclassification, use the Item Reclassification Journal with old/new location, bin or tracking fields and inspect paired entries. Changing classification does not create a sale/purchase. See [transfers and reclassification](https://learn.microsoft.com/en-us/dynamics365/business-central/inventory-how-transfer-between-locations). Test missing destination setup and tracking mismatch; reconcile total company quantity before/after, location quantities, cost and any in-transit remainder. **VERIFY CURRENT:** warehouse/direct-transfer combinations. No journal or transfer was posted here.

## Worked examples

These original examples omit tax, charges and currency rounding unless stated. They are calculation and control exercises, not executed tenant transactions.

### 1. A second permission set broadens access

For the same table and company, permission set A permits department EAST, while B permits WEST. The user's combined access can include both departments. Adding an unfiltered grant can expose every department. Replacing A with a narrower filter does not repair B. Produce an assignment matrix and test EAST, WEST and a third department through each required access path.

### 2. Quantity is final before cost is final

Receive 10 FIFO units at expected cost 50 each: expected value is 500. Ship and invoice four before the purchase invoice; their provisional cost is 200. The vendor invoice later prices all ten at 55, with no other cost layers or charges. After adjustment, COGS is 220 and six units remain valued at 330. The 50 increase splits into 20 for sold units and 30 for remaining stock. Quantity remains six. Reconcile these value entries to G/L after cost posting; do not count clearing of the original interim value as another purchase cost.

### 3. Receiving extra stock and correcting a paid sale

Order 100 units with a 5% over-receipt tolerance: the limit is 105. A receipt of 104 is within tolerance; 106 exceeds it. Four additional units at an agreed 20 each represent 80 of extra invoice value, but that agreement and invoice still need to be recorded.

Separately, a sales invoice of 1,000 has a payment of 300 applied: 700 remains. The customer returns the entire purchase. Use a credit/return and review the existing application and reimbursement; the Cancel action is not the paid-invoice solution. The original sale, receipt and credit must remain traceable. Do not simply treat the remaining 700 as the full credit value.

### 4. Reconcile timing differences and a missing bank fee

The bank statement ends at 9,700. Add a 500 deposit in transit and subtract a 200 outstanding payment: adjusted statement balance is 10,000. The book balance is 10,050 because a 50 bank fee already on the statement is absent from the books. Post the fee to bring books to 10,000, then verify the outstanding items. Matching unrelated 50 entries would hide the error.

### 5. Pricing, deferral and allocation boundaries

Assume one eligible line of ten units at 100, a 10% line discount and an additional 5% invoice discount on that net line: 1,000 − 100 = 900; then 900 − 45 = 855. The effective discount is 14.5%, not 15%. Confirm eligibility, active price-list status, UOM, dates and rounding before using this result.

A separate 12,000 annual service expense, under an equal-month schedule of twelve full periods, recognizes 1,000 per month. After three periods, 3,000 is recognized and 9,000 deferred. An independent 6,000 overhead allocation split 25%/75% produces 1,500/4,500. Verify the posting dates, dimensions and allocation basis as well as the sum.

### 6. Foreign-currency balance and dimension corrections

A directly maintained G/L asset has EUR 2,000, originally valued at USD 1.10 per EUR: USD 2,200. At 1.15, target LCY value is 2,300, so the adjustment is +100 under these assumptions. At 1.12, target value is 2,240; the subsequent adjustment is −60, not another +40 on top of 2,300. The source balance remains EUR 2,000. Use the journal and configured gain/loss treatment; do not duplicate an AR/AP/bank adjustment.

If a posted 1,000 expense moves from department A to B through G/L dimension correction, total expense remains 1,000. The corresponding subledger dimension can still be A. Reconcile by entry and reporting source before concluding that one report is wrong.

### 7. Sender policy and document state

Prepare four paper cases: Manage per sender with Approve; Manage per sender with Ask; Always with Approve; and a monitored subfolder with Reject. The first can skip email review, the next two require review, and the subfolder case does not use the sender policy. Add a separate authenticated-internal-sender case using the setup rules. For every case, independently identify draft review, vendor approval and posting requirements. A green task icon does not prove a posted, correct invoice.

## Integrated scenarios

### Scenario 1: controlled company migration

A new distribution company defines fiscal calendar, local currency, posting ranges, number series, account categories, dimensions and posting matrices before loading masters. Configuration packages load setup and records in dependency order; opening journals establish G/L, customer, vendor and item balances. Security groups separate setup, transaction and approval work. Reconciliation proves subledgers, inventory value and bank openings, while audit records and signed totals form cutover evidence.

### Scenario 2: order-to-cash with price and exception control

A customer, ship-to address, location, item/SKU, UOM, price and discount determine the quote. Approval handles a threshold exception. The quote becomes an order; availability informs the promised date; shipment and invoice occur separately. Posting creates item/value, customer/detailed-customer and G/L entries. A partial payment is registered/applied, a returned unit uses a credit path, and reports reconcile revenue, receivable, inventory and COGS.

### Scenario 3: procure-to-pay and close

A blanket purchase agreement provides planned quantity, while orders use vendor prices and over-receipt policy. Receipts and invoices are combined correctly, a deferral spreads a service charge, and the payment proposal uses approved bank information. Bank reconciliation verifies settlement. Period close includes recurring allocations, exchange adjustment, depreciation, inventory-cost adjustment and dimension/report review; job-queue failures are resolved before sign-off.

---

## Hands-on labs

Use an isolated test company with synthetic data. These are proposed tenant labs; this review executed only offline calculations.

1. **Cutover:** Import dependent setup and masters, inject one missing dependency, then reconcile opening journals and every reject. Keep a before/after control-total sheet.
2. **Security:** Test EAST/WEST and an unfiltered grant with a nonadministrator across company and access paths. Record both permitted and denied records.
3. **Core and dimensions:** Configure numbering/layouts, default priorities and blocked combinations. Correct a posted G/L dimension and compare the unchanged subledger and refreshed analysis view.
4. **Workflow and queue:** Run approve/reject/delegate and queue success/failure cases. Show why On Hold during execution is not cancellation and verify recovery does not duplicate effects.
5. **Financial setup:** Configure chart/categories, general/specific/inventory posting matrices, currency and deferral. Predict accounts before posting and compare actual entries.
6. **Trade:** Test UOM, SKU/location, active/draft prices and date/quantity discount boundaries. Explain every price and calculate the expected total.
7. **Documents and payments:** Process quote/order/partial fulfillment/invoice/prepayment and paid-invoice credit paths, including combined receipts. Trace application and unapplication without deleting history.
8. **Inventory and bank:** Reproduce examples 2–4, run adjustment before manual cost posting, resolve skipped entries and distinguish outstanding bank items from missing fees.
9. **Assets and close:** Acquire, depreciate and dispose of an asset; reconcile FA/G/L and a direct G/L currency balance. In a disposable company, document the irreversible year-close state and later prior-year entry behavior.
10. **Agents:** Begin with a paper control matrix for sender settings, subfolders, forwarded contacts, blocked vendors, invoice drafts and credit exhaustion. If an authorized test environment is available, record the actual setting/version and task evidence. Do not enable the production-only automatically billable trial as a sandbox shortcut.

## Knowledge checks with answers

1. **When use a clean company?** When a controlled implementation needs its own setup and opening state; demo data is for evaluation and practice.

2. **Worksheet, package or template?** A worksheet organizes setup tasks; a package imports/applies selected tables and fields; a template supplies repeatable record defaults.

3. **What accepts a migration?** Reconciled counts, rejects, opening balances and subledger/control totals, with business sign-off.

4. **Does a profile secure data?** No. It shapes the workspace; permissions and security filters govern access.

5. **What happens when table filters overlap?** The least restrictive combined permission applies; a narrow set cannot cancel another broad grant.

6. **Which security tests matter?** The target company/user and required pages, reports, Excel, APIs and background operations, including negative cases.

7. **What does a number-series relationship provide?** A controlled alternative series; still test date, manual-number and collision rules.

8. **Does Ready prove successful work?** No. Inspect job logs and resulting business records.

9. **Does On Hold stop a running job?** No. It prevents a future start; running work has a separate lifecycle.

10. **What activates agent use responsibly?** Supported environment/language, permission and mailbox setup, billing, review owners and exception tests.

11. **Does finalizing a Payables draft post it?** No. It creates a purchase invoice awaiting the applicable approval/posting process.

12. **Do sender policies always apply?** No. Always/Never and monitored-subfolder behavior can override or bypass them.

13. **Why review agent-created vendors?** They begin blocked; vendor approval and bank validation remain separate responsibilities.

14. **Does a Sales Order Agent quote reserve stock?** No. Its initial quote has no reservation/planning effect; an order is a later state.

15. **How is forwarded sales email identified?** By the forwarder’s sender address; use a verified one-time contact association when appropriate.

16. **How do default dimensions interact?** Defaults come from records/account types and priorities; blocked combinations can still reject the result.

17. **What does dimension correction leave unchanged?** Related subledger dimensions; also check analysis-view and cost-accounting follow-up.

18. **Why distinguish workflow from notification?** Workflow governs the business transition; a notification only communicates it.

19. **How do account categories and dimensions differ?** Categories organize account/report structure; dimensions classify transactions along management axes.

20. **Where is Inventory Account (Interim) configured?** Inventory Posting Setup by location and inventory posting group.

21. **Where is Invt. Accrual Acc. (Interim) configured?** General Posting Setup by general business and product posting groups.

22. **Why inspect multiple posting groups?** They allow different accounting treatments but also add choices that can route a balanced posting incorrectly.

23. **Template, batch and journal line?** Purpose/default structure, grouped work/numbering, and individual transactions respectively.

24. **What do detailed ledger entries explain?** Applications, unapplications, discounts, tolerances and exchange effects on remaining customer/vendor amounts.

25. **How do FA books and posting groups differ?** Books define depreciation/valuation treatment; posting groups select the G/L accounts.

26. **How do item, value and G/L entries relate?** Quantity, valuation and financial accounting are linked but may update at different times.

27. **What does a SKU add?** Item/location/variant-specific planning and replenishment settings.

28. **Which master-data addresses matter?** Bill-to/pay-to identity and ship-to/order addresses have distinct financial and operational roles.

29. **Does a draft price list apply?** No. Activate it and verify eligibility/date/quantity/UOM/currency conditions.

30. **Do 10% and then 5% discounts equal 15%?** No. With both applicable sequentially, the effective discount is 14.5%.

31. **How do design, customization and personalization differ?** Application development, a shared profile experience, and one user’s preferences.

32. **Why use page inspection?** To identify page/table/extension context for diagnosis without assuming edit rights.

33. **Edit in Excel versus Open in Excel?** Supported publish-back editing versus an export-oriented experience; validate permissions and errors.

34. **What gives analysis mode meaning?** Its company, filters, fields, grouping and reporting grain.

35. **Why separate receipt/shipment from invoice?** Physical quantity and financial valuation can reach completion at different times.

36. **Does tolerated over-receipt settle the vendor invoice?** No. Agree and record its financial treatment separately.

37. **Blanket order versus recurring lines?** A longer-term quantity agreement versus reusable document-line defaults.

38. **When can Undo Receipt/Shipment apply?** Before invoicing and subject to supported transaction conditions.

39. **How correct a partially paid sale?** Use a credit/return and review applications/refund; Cancel/Correct on the paid invoice is not the route.

40. **Which purchase invoices need a credit path?** Paid invoices and invoices based on combined receipts are documented examples.

41. **Why link a return to the original item entry?** Exact cost reversing preserves the cost of the original sale.

42. **What must a prepayment correction include?** Its own corrective lifecycle plus correct application in the final order/invoice process.

43. **Does unapplication delete payment history?** No. It changes application effects through detailed entries while preserving the posting trail.

44. **How distinguish a timing item from a missing fee?** A timing item already exists in one system and is outstanding in the other; the fee needs the missing ledger posting.

45. **What must precede manual inventory cost posting?** Current adjusted value entries, a checked test report and resolved skipped-entry causes.

46. **Which balances belong in G/L currency revaluation?** Eligible directly maintained source-currency balances, excluding balances already handled by customer/vendor/bank adjustment.

47. **Does closing accounting periods prevent every backdated entry?** No. Posting ranges still matter; later prior-year entries require another income-statement close.

48. **How prove asset and inventory close?** Reconcile acquisition/depreciation/disposal and gain/loss, counts/transfers/reclassification, adjusted costs and G/L totals with consistent filters.

---

## Useful articles and current documentation

- [Sumit Singh: Inventory Setup in Business Central](https://community.dynamics.com/blogs/post/?postid=7989aea7-627b-f011-b4cc-7c1e5248819c) provides prompts for an inventory-reconciliation worksheet. **Use it selectively:** its placement of Inventory Account (Interim) conflicts with the official setup documented above. Do not copy its account map or generic configuration defaults. Publication date was not independently established.
- [Mike Morton: Sales Order Agent public-preview introduction](https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2025/04/03/sales-order-agent-in-microsoft-dynamics-365-business-central-now-in-public-preview/) (April 3, 2025) helps trace a request through review and document creation. Its preview status and defaults are historical; current setup/supervision docs govern the lab. The embedded video was not watched.
- [Richard Riley: the AI at Work roadmap transition](https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2026/08/25/one-always-on-roadmap-dynamics-365-power-platform-and-dataverse-join-the-ai-at-work-roadmap/) (August 25, 2026) explains the September move of new release disclosures. The former Release Planner address redirected to the Microsoft Copilot Roadmap on November 20, 2026. Use that destination for new disclosures and Learn product documentation to confirm supported behavior. Use roadmap discoveries to select a current-documentation check; an announced feature is not evidence that it is enabled in your company.

For each article, write one requirement, one predicted ledger/document state, one negative case and the evidence that would prove the result. This makes optional reading useful without treating a blog as the exam blueprint.

## Final readiness checklist

- [ ] I can create, migrate, secure and audit a company and reconcile its opening state.
- [ ] I can configure number series, layouts, queues, dimensions, workflows and governed AI capabilities.
- [ ] I can predict postings from chart, journals and every relevant posting-group matrix.
- [ ] I can configure and trace receivables, payables, bank and fixed-asset entries to G/L.
- [ ] I can configure items, locations/SKUs, customers/vendors, prices and discounts.
- [ ] I can execute purchase/sales/prepayment/correction lifecycles and explain every state.
- [ ] I can reconcile journals, payments, bank, currency, fixed assets, inventory quantity/cost and close evidence.
- [ ] I rechecked the official blueprint, lifecycle, languages, assessment and June 2026 changes before scheduling.

## Source notes

The June 30, 2026 study guide defines exam scope. Microsoft Learn, product documentation and public course labs support behavior but may include adjacent features or localization-dependent steps. Commercial sources are optional supplements and never define the objective contract. All scenarios, labs and checks here are original; no dumps or recalled questions were used.

## Choose a correction path from payment and shipment evidence

### Two customers report the same billing error

A sales team billed the wrong item on two fictional Business Central invoices. Each invoice totals 900 in the same currency. Invoice A is a standalone posted invoice that is unpaid and unshipped. Invoice B is fully shipped and has a payment of 300 applied. Assume no prepayments or other adjustments.

The team wants to replace A with a corrected invoice. For B, the customer will return the goods and the entire sale will be reversed.

| Decision | Invoice A | Invoice B |
|---|---|---|
| First evidence | Confirm eligibility, shipment and outstanding amount | Inspect payment application, shipment and return request |
| Correction path | Use Correct on the eligible invoice | Use a sales return order that generates the related credit memo, or a standalone sales credit memo for a simple return. Credit the sale once. |
| Evidence afterward | Posted corrective credit memo and new invoice to review | Return evidence, posted credit and application history |

### Reconcile the customer balance

Draw the ledger for B on paper. Start with a debit of 900, subtract the payment of 300 and then a full credit of 900. **Expected result.** The customer has a credit of 300 before any reimbursement, assuming no other entries. Check the applied entries and obtain approval before deciding how to settle it.

**Why would refunding 900 be wrong?** Only 300 was collected. The other 600 of the credit offsets the outstanding receivable.

**If Correct is unavailable**, check payment and shipment state and whether the document originated from a sales order. Do not infer a permission defect from the missing action alone.

**Sources for this exercise** · [Correct posted sales invoice](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-correct-cancel-sales-invoice) · [Sales returns and exact cost reversal](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-process-sales-returns-cancellations)

## Key terms and phrases

**Set up Business Central**

| Term or phrase | Meaning |
|---|---|
| [Configuration package](#create-a-company-and-move-data) | A defined collection of table data used to move setup or master records into a company. |
| [Company](#create-a-company-and-move-data) | A Business Central data and accounting boundary representing a particular business or legal entity. |
| [Permission set](#manage-users-and-security) | A collection of object permissions that can be assigned to grant a user defined access. |
| [Security group](#manage-users-and-security) | A group used to assign permissions to multiple Business Central users consistently. |
| [Dimension](#set-up-dimensions) | A reusable analysis category, such as department or project, attached to transactions for reporting. |
| [Dimension value](#set-up-dimensions) | A member of a dimension, such as Sales within the Department dimension. |
| [Default dimension](#set-up-dimensions) | A suggested or required dimension value from a master record that can flow to transaction lines. |
| [Dimension combination](#set-up-dimensions) | Rules governing which dimension values may appear together on an entry. |
| [Approval workflow](#manage-approvals-with-workflows) | A rule-driven sequence that routes a document or action to the authorized approver before it proceeds. |
| [Approval entry](#manage-approvals-with-workflows) | The record connecting an approval request to its assigned approver, status and outcome. |
| [Approval user setup](#manage-approvals-with-workflows) | The configuration identifying approvers, approval limits and the user relationships used in approval workflows. |

**Configure financials**

| Term or phrase | Meaning |
|---|---|
| [Chart of accounts](#financial-policy-and-chart-of-accounts) | The collection of general ledger accounts used to classify transactions and report financial results. |
| [Posting group](#posting-groups-predict-the-ledger-before-posting) | A mapping that helps determine which general ledger accounts a business transaction will affect. |
| [General business posting group](#posting-groups-predict-the-ledger-before-posting) | A classification of the business partner that combines with the product classification to determine accounts for posting. |
| [General product posting group](#posting-groups-predict-the-ledger-before-posting) | A classification of what is sold or purchased that helps determine accounts through posting setup. |
| [Inventory posting group](#posting-groups-predict-the-ledger-before-posting) | A grouping used with location and posting setup to select inventory-related ledger accounts. |
| [General journal](#journals-and-bank-accounts) | A place to prepare balanced accounting entries before posting them to the ledger. |
| [Journal template](#journals-and-bank-accounts) | The definition of a journal's purpose and behavior, under which individual batches are created. |
| [Journal batch](#journals-and-bank-accounts) | A named working set of journal lines with its own settings under the journal template. |
| [Bank reconciliation](#journals-and-bank-accounts) | Matching bank statement activity to bank ledger entries and resolving differences. |
| [Customer ledger entry](#payables-and-receivables) | A posted financial record of a customer's transaction, such as an invoice or payment. |
| [Vendor ledger entry](#payables-and-receivables) | A posted financial record of a vendor transaction that can be applied against another open entry. |
| [Depreciation book](#fixed-assets) | A set of rules and asset entries used to record depreciation on a particular reporting basis. |
| [Fixed asset card](#fixed-assets) | The master record identifying an asset and its associated depreciation books and posting setup. |

**Configure sales and purchasing**

| Term or phrase | Meaning |
|---|---|
| [Item tracking](#inventory-and-item-structure) | Following specific inventory units or groups through transactions by lot or serial information. |
| [Stockkeeping unit (SKU)](#inventory-and-item-structure) | An item configuration for a particular location or variant that can carry planning or replenishment settings. |
| [Costing method](#compare-the-cost-assumption-before-choosing-the-item-method) | The rule used to assign inventory costs to issues and remaining quantities, such as FIFO or average cost. |
| [FIFO](#compare-the-cost-assumption-before-choosing-the-item-method) | First in, first out, a cost assumption that assigns earlier eligible receipt costs to outgoing quantities first. |
| [Average costing](#compare-the-cost-assumption-before-choosing-the-item-method) | Valuing outgoing inventory using an average unit cost calculated under the relevant costing setup. |
| [Customer card](#customer-and-vendor-master-data) | The master record holding customer details, payment terms, posting settings and related information. |
| [Vendor card](#customer-and-vendor-master-data) | The master record holding supplier identity, payment settings and purchasing defaults. |
| [Line discount](#prices-and-discounts) | A reduction applied to an individual document line under the applicable pricing rules. |
| [Invoice discount](#prices-and-discounts) | A reduction calculated across the qualifying document amount according to the configured criteria. |

**Perform Business Central operations**

| Term or phrase | Meaning |
|---|---|
| [Purchase receipt](#purchase-and-sales-documents) | The posted record that goods from a purchase order have been received. |
| [Sales shipment](#purchase-and-sales-documents) | The posted record that ordered goods have been shipped to the customer. |
| [Sales invoice](#purchase-and-sales-documents) | The document that posts a customer receivable and the corresponding revenue or related entries under posting setup. |
| [Blanket order](#reuse-lines-or-release-a-blanket-quantity) | An agreement-like document whose quantities can be released into individual orders over time. |
| [Apply entries](#financial-documents-journals-and-payments) | Link a payment, credit or other ledger entry to the open invoice or transaction it settles. |
| [Prepayment](#combine-fulfilled-lines-and-account-for-deposits) | An amount invoiced or paid before the final delivery or invoice, later applied as configured. |
| [Combined invoice](#combine-fulfilled-lines-and-account-for-deposits) | A single invoice collecting multiple eligible shipment or receipt lines for a customer or vendor. |
| [Item ledger entry](#fixed-asset-and-inventory-operations) | A record of a posted item movement used to trace inventory quantity changes. |
| [Item journal](#fixed-asset-and-inventory-operations) | The mechanism for posting inventory quantity adjustments or movements outside the normal sales and purchase documents. |
| [Value entry](#prove-depreciation-and-inventory-changes-through-entries) | A posted record of inventory cost associated with an item ledger entry. |

## Places to learn

**Suggested practice.** Test sample purchase requests below and above an approval limit in a sandbox and record the resulting approval status for each. About 35–60 minutes to follow the setup, approval-user, notification and testing tasks with a prepared sandbox (editorial estimate). [Hands-on-Lab: Set up and use a purchase approval workflow](https://microsoftlearning.github.io/MB-800-Business-Central-Functional-Consultant/Instructions/Labs/Lab05_Set_up_and_use_a_purchase_approval_workflow.html)

This is not a complete list and is not meant to be consumed in full. Choose one primary route, build one company from setup through close, and add a second resource only for a measured gap.

### Focused reading and evidence route

Turn MicrosoftLearning’s [purchase approval workflow lab](https://microsoftlearning.github.io/MB-800-Business-Central-Functional-Consultant/Instructions/Labs/Lab05_Set_up_and_use_a_purchase_approval_workflow.html) into an approval-chain worksheet. Allow about 60–90 minutes to map requester, approver, limit, substitute, event, condition, response, notification and final document state, then predict approve, reject, above-limit and absent-approver outcomes. The range is an editorial estimate for reading and four test traces; tenant configuration takes additional time. **Source discrepancy:** its setup says to leave Approver ID blank, but its check asks each user to have an approver. Resolve the intended chain using current Business Central documentation and your configuration; the sample is not a universal default. The full textual exercise was read; no approval, notification or purchase document was created.

| Resource | Access | Estimated time |
|---|---|---:|
| [Official MB-800 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-800) | Free | 1–2 hours to map four domains and June change log |
| [Set up Business Central](https://learn.microsoft.com/en-us/training/paths/set-up-business-central/) | Free | 5 modules; 5h 42m catalog estimate; 12–20 hours with setup/migration/security labs |
| [Configure financials](https://learn.microsoft.com/en-us/training/paths/configure-financials-business-central/) | Free | 15 modules; 11h 06m catalog estimate; 25–40 hours with posting/reconciliation practice |
| [Configure sales and purchasing](https://learn.microsoft.com/en-us/training/paths/configure-sales-purchasing-business-central/) | Free | 7 modules; 6h 17m catalog estimate; 12–20 hours with price/inventory setup |
| [Process sales and purchasing](https://learn.microsoft.com/en-us/training/paths/process-sales-purchasing-business-central/) | Free | 12 modules; 12h 56m catalog estimate; 25–40 hours with full document lifecycles |
| [Process financial operations](https://learn.microsoft.com/en-us/training/paths/process-financial-operations-business-central/) | Free | 9 modules; 7h 46m catalog estimate; 18–30 hours with close/correction/reconciliation |
| [MB-800T00-A: Manage business solutions with Microsoft Dynamics 365 Business Central](https://learn.microsoft.com/en-us/training/courses/mb-800t00) | Paid/provider-dependent | 5 days; English |
| [MicrosoftLearning MB-800 labs](https://github.com/MicrosoftLearning/MB-800-Business-Central-Functional-Consultant) | Free; MIT | 15–30 hours selected; review open issues and current tenant/localization differences |
| [Free MB-800 legacy Learn assessment](https://learn.microsoft.com/en-us/credentials/certifications/d365-business-central-functional-consultant-associate/practice/assessment?assessment-type=practice&assessmentId=109&practice-assessment-type=certification) | Legacy questions are no longer updated. Use signed-in AI Skills Navigator via the credential page. | 45–90 minutes plus remediation |
| [Business Central documentation](https://learn.microsoft.com/en-us/dynamics365/business-central/) | Free | 20–50 hours selected implementation/reference reading |
| [O’Reilly: Business Central Essentials](https://www.oreilly.com/library/view/microsoft-dynamics-365/9798868822292/) | Subscription/trial | 186-page Apress book by Dr. Gomathi S, January 2026; 2h38 platform reading estimate, not video runtime; broad primer |
| [Udemy MB-800 by Dr. Gomathi Srinivasan](https://www.udemy.com/course/mb-800-dynamics-365-bc-functional-consultant-exam-training/) | Paid | 14 sections, 36 lectures, 18h43; public listing updated February 2026, gap-check against June inventory/agent changes |
| [MeasureUp MB-800 practice test](https://www.measureup.com/microsoft-practice-test-mb-800-microsoft-dynamics-365-business-central-functional-consultant.html) | Paid; free demo | 2–5 hours; 132 questions, last updated January 2026, so map against June changes first |
| [Microsoft Partner Skilling Hub](https://www.skilling-hub.com/en-US) | Partner login required | Use the five-day course pattern for planning; signed-in event start/end times control |

The course lists 5 paths, 48 module entries, 43h 47m in the December 20 Learn catalog. Linked units were not exhaustively read; budgeted asset and integration material can be adjacent to the detailed exam bullets. Allow roughly **100–170 hours** for a learner without current Business Central implementation experience to configure, transact, reconcile, correct and remediate. No exact current Pluralsight or Whizlabs MB-800 product was independently verified. Question-bank-only, recalled-content and guaranteed-pass listings were excluded.
