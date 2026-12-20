# AZ-900 — Microsoft Azure Fundamentals: visual study pack

> **Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING. Structural checks do not establish factual accuracy or renew source review. The official exam blueprint is authoritative.**

[Official exam blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900)

[Full library guide](https://github.com/cterpening/certification-study-library/blob/main/guides/AZ-900-microsoft-azure-fundamentals.md) (current repository version; this package's exact source hash is recorded in manifest.json).

**Accepted objective baseline:** Skills measured as of July 20, 2026

**Blueprint last checked in the catalog:** 2026-10-28. This build performs no live source refresh.

**Scope:** A listening guide to cloud concepts, Azure architecture and services, and management and governance. Four chapters teach selected decisions from each published domain in blueprint order.

**VERIFY CURRENT:** Recheck volatile product details and unresolved limitations in the source guide. A matching file hash does not establish current technical accuracy.

## Cloud concepts and shared responsibility

Start with the difference between buying hardware and consuming a service. Choose how much of the software stack the team needs to operate, then separate the ability to handle more traffic from the ability to survive a failure.

**Supporting sources:** [Describe cloud concepts learning path](https://learn.microsoft.com/en-us/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/), [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [Choose an Azure compute service](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [Virtual machine states and billing](https://learn.microsoft.com/en-us/azure/virtual-machines/states-billing)

**Published objectives:**

- Define cloud computing
- Define cloud models, including public, private, and hybrid
- Describe the consumption-based model
- Describe the benefits of high availability and scalability in the cloud
- Describe the shared responsibility model
- Describe serverless
- Identify appropriate use cases for each cloud service type (IaaS, PaaS, and SaaS)

**Source-guide sections:** Cloud computing and the consumption model; Public, private, and hybrid cloud; Shared responsibility; IaaS, PaaS, SaaS, and serverless; Separate the cloud benefits

![Choose the layer the team operates](visuals/cloud-concepts.svg)

**Diagram in words:** Which layer needs customer control? — Software as a service → Use finished software; Which layer needs customer control? — Platform as a service → Deploy application code; Which layer needs customer control? — Infrastructure as a service → Manage the guest operating system

**Remember:**

- Public, private and hybrid describe how infrastructure is provided and connected. Infrastructure, platform and software as a service describe how responsibilities are divided.
- In Azure, Microsoft maintains the physical host. The customer also maintains the guest operating system on a virtual machine.
- Deallocation ends virtual machine instance usage charges. Retained disks can still incur charges.
- Scaling out adds instances. Surviving a location failure also depends on independent placement and working dependencies.

**Try it:** A customer needs its own application and must install a driver in a guest operating system it administers. Who patches that operating system? What if the customer instead buys a finished online application?

**Answer and reasoning:** An Azure virtual machine supplies the required guest control. The customer owns guest updates and Microsoft maintains the physical host. With finished software, the provider operates the application and the customer still manages its users and their access.

## Where Azure resources live and how they connect

Trace the location, management scope and network path of a resource. Use those three facts to reason about a failed zone or a connection that reaches storage but still needs permission.

**Supporting sources:** [List of Azure regions](https://learn.microsoft.com/en-us/azure/reliability/regions-list), [Azure paired and nonpaired regions](https://learn.microsoft.com/en-us/azure/reliability/regions-paired), [What is Azure Resource Manager?](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview), [Choose an Azure compute service](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [Azure networking overview](https://learn.microsoft.com/en-us/azure/networking/fundamentals/networking-overview), [What is a private endpoint?](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview)

**Published objectives:**

- Describe Azure regions, region pairs, and sovereign regions
- Describe availability zones
- Describe the hierarchy of resource groups, subscriptions, and management groups
- Compare compute types, including containers, virtual machines, and functions
- Describe virtual networking, including the purpose of Azure virtual networks, subnets, peering, Azure DNS, Azure VPN Gateway, and ExpressRoute
- Define public and private endpoints

**Source-guide sections:** Regions, availability zones, and datacenters; Resource hierarchy and scope; Compute choices; Networking

![Follow one registration](visuals/architecture-and-connectivity.svg)

**Diagram in words:** Student reaches the app — Send the request → Healthy app has capacity; Healthy app has capacity — Save the registration → Reachable database accepts the write; Reachable database accepts the write — Confirm the saved record → Student can retrieve the registration

**Remember:**

- A zone has independent power, cooling and networking within a region. A recovery design has to account for the application, its data and the route to working copies.
- Management groups organize subscriptions. Subscriptions contain resource groups and resource groups contain resources.
- A private endpoint provides a private address for reaching a supported service. Data access also requires suitable authorization.

**Try it:** Two app servers run in different zones but every registration writes to one database in the failed zone. What must the operator check before saying the service has recovered?

**Answer and reasoning:** Check that a database capable of accepting the write survived, the healthy app can reach it and the student can save and retrieve a registration. Two healthy app instances alone do not demonstrate recovery.

## How Azure stores data and controls access

Choose storage by what the application does with its data. Then trace a request from a signed-in person to a particular operation on a specific set of records.

**Supporting sources:** [Introduction to Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/storage-introduction), [Azure Storage redundancy](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy), [Blob access tiers](https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview), [Azure Migrate services overview](https://learn.microsoft.com/en-us/azure/migrate/migrate-services-overview), [Azure Data Box overview](https://learn.microsoft.com/en-us/azure/databox/data-box-overview), [What is Microsoft Entra?](https://learn.microsoft.com/en-us/entra/fundamentals/whatis), [Microsoft Entra Conditional Access overview](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview), [What is Azure role-based access control?](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview)

**Published objectives:**

- Compare Azure Storage services
- Describe storage tiers
- Describe redundancy options
- Describe migration options, including Azure Migrate and Azure Data Box
- Describe Microsoft Entra Conditional Access
- Describe Azure role-based access control (RBAC)
- Describe the concept of Zero Trust
- Describe the purpose of Microsoft Defender for Cloud

**Source-guide sections:** Storage services and redundancy; Account type, access tier and redundancy are separate choices; Authentication and authorization; Zero Trust and defense in depth

![Trace an authorized read](visuals/storage-and-identity.svg)

**Diagram in words:** Identify the caller — Evaluate the access policy → Meet the sign-in conditions; Meet the sign-in conditions — Check the permission and scope → Role allows reading this data; Role allows reading this data — Authorize the operation → Read the enrollment file

**Remember:**

- Azure Files supplies shared file access. Blob Storage stores objects. Choose retrieval tier and redundancy separately.
- Archive blobs require rehydration before they can be read. Geographic replication can lag and a backup can preserve earlier recoverable data.
- Microsoft Entra ID authenticates identities. A Conditional Access policy can require stronger sign-in and an Azure role assignment grants operations at a defined scope.
- VERIFY CURRENT — The exam blueprint uses Azure Migrate. The product overview now uses Azure Catalyst and identifies Azure Migrate as the former name.

**Try it:** A staff member signed in using a second factor and can reach the storage service over a private network. Reading an enrollment document is still denied. What evidence should the operator look for?

**Answer and reasoning:** Check the caller identity and the role assignment that grants blob data read access at the relevant scope. Authentication and connectivity do not by themselves grant the data operation.

## Managing Azure cost, configuration and health

Follow an estimate through a real bill, choose the control for a deployment rule or deletion risk, and distinguish a provider incident from a slow request inside the application.

**Supporting sources:** [Cost Management budgets and alerts](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets), [Resource tags and inheritance](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources), [What is Azure Policy?](https://learn.microsoft.com/en-us/azure/governance/policy/overview), [Lock Azure resources to protect infrastructure](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources), [Learn about Microsoft Purview](https://learn.microsoft.com/en-us/purview/purview), [What is Azure Resource Manager?](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview), [Azure Arc overview](https://learn.microsoft.com/en-us/azure/azure-arc/overview), [Azure Service Health overview](https://learn.microsoft.com/en-us/azure/service-health/overview), [Azure Monitor documentation](https://learn.microsoft.com/en-us/azure/azure-monitor/), [Introduction to Azure Advisor](https://learn.microsoft.com/en-us/azure/advisor/advisor-overview)

**Published objectives:**

- Describe factors that can affect costs in Azure
- Explore the pricing calculator
- Describe cost management capabilities in Azure
- Describe the purpose of tags
- Describe the purpose of Microsoft Purview in Azure
- Describe the purpose of Azure Policy
- Describe the purpose of resource locks
- Describe the purpose of Azure Arc
- Describe infrastructure as code (IaC)
- Describe Azure Resource Manager (ARM) and ARM templates
- Describe the purpose of Azure Advisor
- Describe Azure Service Health
- Describe Azure Monitor, including Log Analytics, Azure Monitor alerts, and Azure Monitor Application Insights

**Source-guide sections:** Cost management; Governance controls; Deployment and management tools; Monitoring and service health; Build an evidence chain from platform incident to application behavior

![Investigate a forecast alert](visuals/management-and-governance.svg)

**Diagram in words:** Forecast crosses budget threshold — Inspect actual and projected cost → Find the service causing the change; Find the service causing the change — Filter by resource or cost tag → Identify the accountable team; Identify the accountable team — Choose a response → Change the workload or adjust the plan

**Remember:**

- Use a pricing estimate before deployment, cost analysis for actual charges and a budget to alert on actual or forecast spending. A budget alone keeps resources running.
- Azure Policy evaluates resource configuration. A resource lock helps protect management operations. Microsoft Purview supports data governance.
- A repeatable Resource Manager template declares desired resources. Azure Arc extends management to supported resources outside Azure.
- Service Health reports Azure incidents relevant to a subscription. Azure Monitor can show how a workload behaves. Azure Advisor suggests improvements.

**Try it:** A monthly budget is two hundred dollars. The forecast is two hundred and thirty dollars but actual spending is one hundred and fifty dollars. What does a forecast alert tell the owner, and what should they inspect?

**Answer and reasoning:** The forecast is thirty dollars above the budget while actual spending is fifty dollars below it. The owner can review cost by service, resource or available billing tags and act on the cause. The budget alert itself does not stop the workload.

## Places to learn

The linked source guide and registered references are a curated starting point, not a complete list or a requirement to consume everything. This focused pack does not replace the complete guide or official objectives.
