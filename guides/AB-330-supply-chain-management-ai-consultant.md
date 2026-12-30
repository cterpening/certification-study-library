---
exam_code: AB-330
vendor_id: microsoft
official_blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-11-20
upcoming_change_status: none-announced
upcoming_change_checked: 2026-11-20
---

# AB-330 Supply Chain Management AI Consultant Associate

> **Independent AI-assisted resource.** Beta study guide, checked November 20, 2026. Human review and live Dynamics 365 exercises are pending. Microsoft's [AB-330 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330) is authoritative.

AB-330 is for functional consultants who turn supply chain requirements into Dynamics 365 configurations. Start with purchasing, warehousing and sales. Together they carry the largest weights. Practice following one order through all three so you can explain which team owns the next decision.

**VERIFY CURRENT.** Microsoft opened the beta in October and expects general availability in January 2027. The credential page lists English, 100 minutes, a passing score of 700 and Pearson VUE scheduling. Beta results are delayed. Microsoft lists no practice assessment on the credential page. MB-330 and its separate Functional Consultant Associate credential retire February 1, 2027. [Credential and booking](https://learn.microsoft.com/en-us/credentials/certifications/supply-chain-management-ai-consultant-associate/) · [Microsoft launch and transition notice](https://techcommunity.microsoft.com/blog/skills-hub-blog/new-microsoft-certified-supply-chain-management-ai-consultant-associate/4564533)

## Objective map

Microsoft's English outline was updated October 15, 2026. It lists six business processes and supplies no separate skills-effective date. AI-enabled capabilities appear in the audience description. The six process areas below carry the published weights. [Official objectives](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330)

| Process | Weight | Decision to practice |
|---|---:|---|
| Design to retire | 5–10% | Release a product to the right company. Choose its dimensions, lifecycle state, cost and applicable bill of materials or formula. |
| Forecast to plan | 1–5% | Turn demand into planned supply. Check coverage, calendars and time fences before firming an order. |
| Inventory to deliver | 20–25% | Decide where goods should move, which work the warehouse should create and what to do with stock under inspection. |
| Order to cash | 20–25% | Price a sales order, promise a date, reserve supply and trace a return or intercompany dependency. |
| Plan to produce | 1–5% | Schedule resources, record material and time consumption, report finished output and close the order. |
| Source to pay | 30–35% | Select the purchasing document, approval route, supplier agreement and receipt evidence appropriate to the request. |

> **About related items:** A **Related item:** adds practical context beyond the wording of an objective.

## From purchase request to supplier delivery

A factory needs 120 replacement bearings. Its usual supplier has a price agreement, but can ship only 80 this week. Before changing the sales promise, trace what each purchasing document establishes. A requisition records the internal need. An RFQ lets buyers compare offers. A purchase agreement records terms for purchases over time. A purchase order specifies the quantities and delivery terms for this transaction. Select the documents that the scenario actually needs. Check purchasing policy, approval authority and delivery tolerances before accepting a split shipment. [Microsoft procurement process](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-procure-materials-services-overview)

Suppose the warehouse posts a receipt for the first 80. Inspect both the document history and remaining quantity. The latest posted document can be a product receipt while the order quantity status remains open. Capture the vendor confirmation for the last 40 and distinguish it from an actual second receipt. For a return, identify the original receipt, the quantity being returned and the vendor return document. [Purchase order types and statuses](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview)

## From product design to a customer promise

For a new assembly, identify which product variant the company released and which BOM or formula version applies. A BOM identifies components. A formula can also account for co-products and by-products. Check the version's applicability before trusting an explosion or a cost calculation. For a make-to-order item, a valid component list still leaves the question of when the work centre can run the order. [Bills of materials and formulas](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom)

Read a planned purchase or production order as a proposed response to demand. Inspect the item, site, dates and existing supply before firming. For a customer's delivery date, ATP uses availability information. CTP also considers materials, capacity and lead times. If the production line is fully booked, ask which method produced the quoted date and which calendars it used. Trace the customer, price, reservation and confirmed date back to the sales order. [Planned order firming](https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming) · [Delivery date calculations](https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/calculate-delivery-dates-using-ctp)

## From stock arrival to finished goods

A work template defines the warehouse tasks. A location directive selects an eligible pick or put location for the relevant work line. When put-away fails, first check whether work was created. If it exists, inspect the warehouse, line criteria and eligible locations. For an inspection failure, identify the quality order and its test results, then verify inventory blocking before offering the stock for shipment. [Warehouse work and location directives](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/control-warehouse-location-directives) · [Quality orders](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-orders)

On the production order, compare scheduled inputs with what the floor actually consumed. Picking list journals record material consumption. Route or job card journals record operations and time. Reporting as finished records output. Ending the order has separate costing implications. Capture each event before explaining a difference between estimated cost, actual consumption and finished inventory. [Production order lifecycle](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview)

## Decisions to rehearse across the six processes

Use these changes to the bearing order to test a different part of the outline each time. For each one, name the first record you would inspect and the evidence that would allow the order to proceed.

| Change in the scenario | Decision and evidence |
|---|---|
| A second company will stock the bearing | Choose the product dimensions and tracking requirements, release the variant to that company, and check its lifecycle state and active cost. Verify that the applicable BOM version, dates and unit of measure match the intended item. |
| The plan repeatedly proposes a new purchase one day before an existing receipt | Check the forecast model, working calendar, item coverage, time fences and safety margin. Compare the pegged demand and available supply before accepting an action message, changing planning policy or firming the proposal. |
| The carrier arrives with only part of the inbound load | Compare load lines with physically registered quantities and the posted product receipt. For outbound work, trace the reservation, wave, pick, put and shipment confirmation. Look for the first missing event before changing the load. [Inbound load handling](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/inbound-load-handling) |
| A bin contains fewer bearings than on-hand inventory shows | Use cycle counting work to record the physical quantity and review the difference. A transfer order records stock traveling between warehouses. A count discrepancy alone supplies no evidence of a transfer. Check owner, status and blocking before releasing stock. [Cycle counting](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting) |
| Another legal entity sells the assembly to the customer | Check customer delivery terms, price and reservation on the external order. For the internal leg, verify that the buying company's vendor and selling company's customer point to the correct counterpart, then trace the linked purchase and sales orders. [Intercompany trading setup](https://learn.microsoft.com/en-us/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items) |
| A production resource is unavailable | Check the route, resource capability, calendar and capacity assumptions. Compare the operations schedule with detailed job assignments. Before release, check component reservations. During execution, record consumption, output or scrap against the correct job and reconcile before ending the order. [Production lifecycle](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) |
| The supplier proposes a new price and delivery date | Verify the vendor account, category policy, purchase agreement, delivery tolerance and approval workflow. Give the supplier access to the appropriate collaboration records. Compare its response with the approved PO and record the buyer's decision before accepting a change. [Vendor collaboration](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors) |

## Practice and readiness

> **Related item:** The supplier communications capability in the Procurement Agent can help purchasers review proposed changes to purchase orders. Supplier communications and impact analysis are enabled independently. A change submitted through vendor collaboration can reach impact analysis without email classification. For a delayed delivery, compare the proposed date and quantity with the vendor's message and the customer's demand before accepting the change. **VERIFY CURRENT.** Microsoft describes the agent as a production-ready preview. Check availability and setup in your environment. [Microsoft's Procurement Agent overview](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/procurement-agent-overview)

On paper, draw the 120-bearing order as a timeline. Add an inspection hold on 10 of the 80 received, an outstanding delivery of 40 and a customer request for 90. Assume one bearing per unit, no other stock and all other components available. Mark each number as ordered, received, eligible or still expected. Name the screen or document you would inspect before committing to a shipment.

**Answer check.** At most 70 bearings from the first delivery are eligible under those assumptions. A buyer can confirm the supplier's next delivery, a quality owner can disposition the held stock, and a planner can check component and production capacity. Explain which new evidence would change the promised date. Treat an AI-generated summary as a proposal to verify against those records before changing the order.

## Reconcile a partial shipment, inspection and vendor return

### Follow the first delivery beyond receipt

Continue the order for 120 bearings. The warehouse receives and posts 80. The remaining 40 have not shipped. An inspector selects ten of the 80 for testing. Assume the quality setup blocks only those ten and that there are no reservations, other holds or existing stock.

Use four columns in a worksheet. Keep physical stock, blocked stock, usable stock and unreceived purchase quantity separate. Blocked units are already inside physical stock.

| Event | Physical | Blocked | Usable | Not yet received |
|---|---:|---:|---:|---:|
| First receipt posted | 80 | 0 | 80 | 40 |
| Ten held for inspection | 80 | 10 | 70 | 40 |
| Six released, four remain on hold | 80 | 4 | 76 | 40 |
| Four rejected units physically returned and recorded | 76 | 0 | 76 | 40 |

The last row assumes the buyer handles the rejected units on a separate return and has not agreed to replacements. The original receipt remains evidence of 80 received. A net position of 76 does not prove that the supplier originally shipped only 76.

### Build a return packet

On paper, record the vendor, item, original receipt, inspection result, rejected quantity and the vendor’s return material authorization (RMA) number. For a Dynamics 365 purchase order of type **Returned order**, identify the vendor RMA on the header and enter **−4** for the line quantity. Verify the quantity and item against the inspection record before dispatch. Keep the physical dispatch evidence and any later financial credit distinct.

**Expected result.** Seventy-six units remain usable. The business needs 14 more to fulfill a request for 90 today. A promised replacement date could support a later commitment but does not put units on the shelf.

**Diagnose a discrepancy.** If the worksheet says 72 usable, check whether it deducted the same four rejected units both as a hold and as a shipment. If the original order shows 44 still due, ask for the approved replacement agreement or order change that increased the outstanding obligation.

### Change the inspection rule

Repeat the inspection using full blocking of the received batch while testing the same ten-unit sample. What can be promised immediately after the hold?

**Answer.** None of this receipt until it is released. Sample size determines what the inspector examines. Blocking determines what the warehouse may use. Verify the quality association and the quantity actually blocked before deciding that a count or receipt is wrong.

### Separate possession, ownership and routing

Two deliveries have identical cartons. The first contains 60 vendor-owned units received under consignment. The second contains 60 units the company buys outright. A count of 120 proves how many units are present. It does not establish the amount owned by the company.

For the consigned goods, use the owner dimension to distinguish stock and the [inventory ownership change journal](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/set-up-consignment) to record an agreed transfer. Suppose the company takes ownership of 15 units before production consumes them. Immediately after transfer and before consumption, the warehouse still holds 120. The vendor owns 45 and the company owns 75. After production consumes those 15, 105 remain. Check the ownership records and the generated purchase order before reconciling the vendor invoice.

Now suppose an eligible outbound shipment needs 30 units from the ordinary purchased receipt. **Planned cross-docking** can direct qualifying inbound goods toward outbound demand without the usual storage step. Check the [cross-docking template and time window](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/planned-cross-docking), linked demand and warehouse work. Compare the expected destination with the one on the actual work record. If the delivery arrives late, recheck eligibility and any receipt-time revalidation before blaming the warehouse worker. Neither an expedited route nor a reservation transfers ownership.

### Allocate a purchase charge once

A separate order contains two lines, 30 and 70 units, with a freight charge of 200 in the order currency. The policy allocates freight by quantity and includes it in product cost. Review the [purchase order charge rules](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-creation). With an Item debit charge code, allocate the header charge to lines before sending the order. The first line receives 60 and the second 140. Reconcile their sum to 200.

**What if the reconciliation shows 400?** Inspect automatic line charges and any manual entries before changing quantities. A duplicated charge and a wrong allocation basis require different corrections. For a second attempt, allocate by value with line values 500 and 500. Each line receives 100. The allocation changed, while the original freight total stayed fixed.

**Sources for this exercise** · [AB-330 official study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330) · [Purchase order types and statuses](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview) · [Quality orders](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-orders) · [Inbound load handling](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/inbound-load-handling)

**Continue with [Process purchase orders in Dynamics 365 Supply Chain Management](https://learn.microsoft.com/en-us/training/modules/process-purchase-orders-dyn365-supply-chain-mgmt/)** · Allow about 30 minutes for this focused exercise. Review the units on delivery quantities, charges and vendor returns. For an order of 100 with 80 received and five returned, distinguish the 20 never delivered from the five physically sent back and identify the records needed to reconcile both. The Microsoft Learn module is public. A live exercise needs a suitable Dynamics 365 environment. Whether returned units will be replaced depends on the agreed process.

### Trace a late shipment from the order to the loading dock

A distributor orders five cases of parts. One case contains twelve each. The warehouse receives 60 each, the assembly team needs 48 and the planner expects a same-day shipment. The packing station prints no labels. Decide which records to check before changing the promised date.

| Observation | Check | Expected evidence |
|---|---|---|
| The order shows 5 and the receipt shows 60 | Compare the purchasing unit, warehouse unit sequence group and product conversion | Five cases account for all 60 each. After issuing 48, twelve remain if there are no other movements. |
| Assembly needs three hours and the line has two hours free today | Check finite capacity on the plan and resource, the calendar and whether today falls inside the capacity time fence | With one eligible line and no overtime, today's capacity falls short by one hour. Material availability alone cannot prove a ship date. |
| A vendor finishes the parts before packing | Identify the subcontracted operation and the document accompanying the components | For a production order, inspect the picking list journal and delivery note for the vendor transfer. A delivery note alone cannot establish completion. |
| Packing receives the parts but no labels print | Check whether the applicable wave template invokes label printing and inspect the label configuration, layout and printer routing | Determine whether the label was generated before investigating printer delivery. |

**Change one assumption.** Suppose purchasing now defaults to one case on new orders. Does that fix a missing case-to-each conversion? No. Default order settings suggest a starting quantity and unit. Warehouse processing still needs a valid conversion. Recreate the five-case calculation before adjusting stock.

**Check your reasoning** · [Warehouse units](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies) · [Finite capacity](https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity) · [Subcontracting](https://learn.microsoft.com/dynamics365/supply-chain/production-control/subcontracting) · [Wave labels](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/configure-wave-label-printing)

## Scenario checks and exam distinctions

### Knowledge checks

These original study prompts, added December 30, 2026, use the public objective map and the guide’s linked official product references. They are not recalled exam questions or a comprehensive new content review.

1. **A factory already uses a product in one legal entity and needs to purchase it in another. What must be confirmed before creating supply?** Release the correct product/variant to the target company and confirm dimensions, tracking, lifecycle, unit of measure, cost and applicable BOM/formula and procurement settings. Shared definition alone does not establish company-specific readiness.
2. **Master planning proposes a purchase although an existing supply order is expected. Should the consultant immediately firm the proposal?** No. Inspect demand pegging, item coverage, working calendars, time fences, lead time and existing supply dates first. Firm the planned order only after validating its quantity, date and applicable planning assumptions.
3. **Put-away fails after inbound receipt. What is the distinction between a warehouse work template and a location directive?** The work template defines tasks/work lines; the location directive determines eligible picking/putting locations. Verify creation of work, work-line criteria, warehouse, location capacity/status and inventory dimensions before changing configuration.
4. **A supplier ships 80 of 120 ordered units, and ten of those received are blocked for inspection. Assuming no other inventory, how many are usable and still unreceived?** 70 usable units and 40 remaining unreceived. Blocked stock is included in the received 80. A supplier’s promised date is not a receipt; verify quality disposition and actual arrivals before changing a customer commitment.
5. **A customer needs 90 units today but the eligible stock is 70. What do ATP and CTP help the planner assess?** There is a 20-unit immediate availability gap under the scenario assumptions. ATP considers available supply; CTP additionally considers material availability, capacity and timing. Validate the promise against relevant planning setup, reservations and confirmed dates.
6. **A production order is reported as finished. Does that alone prove the order is ended and its costs finalized?** No. Reporting finished output updates finished inventory; ending an order follows applicable actual-cost processing. Reconcile materials, resource labor, quantities, scrap and costing evidence before closure.
7. **A buyer is comparing offers from two suppliers and one has an established purchase agreement. Which purchasing documents serve different purposes?** A requisition establishes an internal need, an RFQ requests and compares vendor offers, a purchase agreement defines continuing terms, and a PO records the specific transaction. Apply the relevant sourcing policy and approval workflow before issuing or changing the order.
8. **An AI-generated procurement summary proposes a supplier delivery-date change. Is the summary sufficient evidence to accept it?** No. Check the proposed change against the vendor message, confirmed order, purchasing policy and downstream demand; assess inventory and customer impact. The authorized buyer owns the change decision. Verify current agent availability and enabled capabilities rather than assuming preview or licensed behavior.

## Key terms and phrases

**From purchase request to supplier delivery**

| Term or phrase | Meaning |
|---|---|
| [Purchase requisition](#from-purchase-request-to-supplier-delivery) | An internal request for goods or services that can be reviewed before a purchase order goes to a supplier. |
| [Request for quotation (RFQ)](#from-purchase-request-to-supplier-delivery) | A request for suppliers to submit offers so a buyer can compare commercial and delivery terms. |
| [Purchase agreement](#from-purchase-request-to-supplier-delivery) | Terms negotiated with a vendor for purchases over time, from which individual orders can be placed. |
| [Purchase order (PO)](#from-purchase-request-to-supplier-delivery) | The document specifying goods or services, quantities, prices and delivery terms for a particular supplier transaction. |
| [Delivery tolerance](#from-purchase-request-to-supplier-delivery) | The permitted variation between ordered and delivered quantities under the purchasing setup. |
| [Product receipt](#from-purchase-request-to-supplier-delivery) | The posted record of the quantity actually received against a purchase order. |

**From product design to a customer promise**

| Term or phrase | Meaning |
|---|---|
| [Bill of materials (BOM)](#from-product-design-to-a-customer-promise) | A list of the components and quantities needed to make an item. If each assembly needs two bearings, a plan for 30 assemblies requires 60 bearings before scrap allowances. |
| [Available to promise (ATP)](#from-product-design-to-a-customer-promise) | A delivery-date calculation based on supply and demand that estimates when a requested quantity will be available. |
| [Capable to promise (CTP)](#from-product-design-to-a-customer-promise) | A delivery-date calculation that accounts for the materials and production capacity needed to fulfill demand. |
| [Firming](#from-product-design-to-a-customer-promise) | Turning a proposed planned order into an actual order after validating the demand, dates and supply. |
| [Product variant](#from-product-design-to-a-customer-promise) | A specific combination of a product master's dimensions, such as size and color, that can be stocked and sold. |
| [Planned order](#from-product-design-to-a-customer-promise) | A proposed supply order calculated by planning to cover demand within the planning assumptions. |
| [Reservation](#from-product-design-to-a-customer-promise) | The allocation of inventory or expected supply to a demand so competing orders cannot freely consume it. |
| [BOM version](#from-product-design-to-a-customer-promise) | The applicable component structure for a particular item and set of conditions, such as date or quantity. |
| [Formula](#from-product-design-to-a-customer-promise) | The material definition for process manufacturing, including ingredient quantities and eligible co-products or by-products. |
| [Co-product](#from-product-design-to-a-customer-promise) | An additional planned output produced alongside the principal product in a manufacturing process. |
| [By-product](#from-product-design-to-a-customer-promise) | A secondary output arising from production and accounted for under the applicable formula and costing setup. |
| [BOM explosion](#from-product-design-to-a-customer-promise) | Expanding a parent item's applicable component structure to determine lower-level material requirements. |
| [Lead time](#from-product-design-to-a-customer-promise) | The elapsed time assumed for procuring, producing or moving the item before it is available. |

**From stock arrival to finished goods**

| Term or phrase | Meaning |
|---|---|
| [Work template](#from-stock-arrival-to-finished-goods) | A warehouse configuration that defines the operations workers must carry out, such as a pick followed by a put. |
| [Location directive](#from-stock-arrival-to-finished-goods) | A rule that chooses eligible warehouse locations for a particular picking or putting task. |
| [Quality order](#from-stock-arrival-to-finished-goods) | A record of the tests, sample and results used to decide how inspected inventory should be handled. |
| [Inventory blocking](#from-stock-arrival-to-finished-goods) | Restricting the use of a quantity of stock, for example while inspection results are pending. |
| [Picking list journal](#from-stock-arrival-to-finished-goods) | The production posting that records the materials consumed against an order. |
| [Route card journal](#from-stock-arrival-to-finished-goods) | A production record of operation progress or time charged to a production order. |
| [Report as finished](#from-stock-arrival-to-finished-goods) | Record the quantity produced and move the reported output into inventory under the configured posting rules. |

**Decisions to rehearse across the six processes**

| Term or phrase | Meaning |
|---|---|
| [Cycle counting](#decisions-to-rehearse-across-the-six-processes) | Counting selected stock and comparing it with the inventory record so discrepancies can be investigated. |
| [Item coverage](#decisions-to-rehearse-across-the-six-processes) | Planning settings that determine how supply is proposed for an item at the relevant dimensions. |
| [Time fence](#decisions-to-rehearse-across-the-six-processes) | A planning horizon within which specified calculations or planning behaviors apply. |
| [Pegging](#decisions-to-rehearse-across-the-six-processes) | The planning relationship that connects a demand quantity to the supply expected to cover it. |
| [Transfer order](#decisions-to-rehearse-across-the-six-processes) | A document tracking inventory sent between warehouses, including shipment and receipt. |
| [Wave](#decisions-to-rehearse-across-the-six-processes) | A grouping and processing step that releases eligible warehouse demand into executable work. |
| [Load](#decisions-to-rehearse-across-the-six-processes) | A grouping of goods planned to travel together on a transportation movement. |
| [Intercompany order](#decisions-to-rehearse-across-the-six-processes) | A linked sale and purchase between related legal entities, each with its own transaction record. |
| [Vendor collaboration](#decisions-to-rehearse-across-the-six-processes) | A controlled way for a supplier to review or respond to shared procurement documents and proposed changes. |

## Places to learn

This is a starting sequence, not a complete list. Times below are editorial estimates for the selected reading or exercise. Hands-on configuration requires access to a suitable Dynamics 365 environment.

| Resource | Access | Estimated time |
|---|---|---|
| [AB-330 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330) | Public outline | 20–30 minutes to mark each process and list the documents you already know. |
| [Configure and manage procurement and vendors](https://learn.microsoft.com/en-us/training/paths/configure-manage-procurement-vendors-dyn365-supply-chain-mgmt/) | Public Microsoft Learn path | Microsoft lists 13 hr 41 min for all seven modules. Allow about 30–45 minutes for selected purchasing lessons and the split-delivery exercise. |
| [Master planning in Dynamics 365](https://learn.microsoft.com/en-us/training/paths/master-planning-supply-chain-management/) | Public Microsoft Learn path | Microsoft lists 7 hr 20 min for the full path. Allow about 20–40 minutes to trace one demand, a planned order and a firming decision. |

The two selected paths total 21 hours 1 minute across ten module entries in the December 20 Learn catalog. Budget separately for hands-on practice.
