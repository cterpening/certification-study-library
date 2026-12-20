# AZ-900 — Microsoft Azure Fundamentals: visual study pack

> **Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING. Structural checks do not establish factual accuracy or renew source review. The official exam blueprint is authoritative.**

[Official exam blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900)

[Full library guide](https://github.com/cterpening/certification-study-library/blob/main/guides/AZ-900-microsoft-azure-fundamentals.md) (current repository version; this package's exact source hash is recorded in manifest.json).

**Accepted objective baseline:** Skills measured as of July 20, 2026

**Blueprint last checked in the catalog:** 2026-10-28. This build performs no live source refresh.

**Scope:** Two decisions in Azure fundamentals: keeping reservations available during a location failure and choosing who maintains a ticketing application. These cases cover selected public objectives.

**VERIFY CURRENT:** Recheck volatile product details and unresolved limitations in the source guide. A matching file hash does not establish current technical accuracy.

## Can the booking desk stay open when a zone goes down?

Follow a customer reserving a bicycle. Two web servers can share a point of failure, and a healthy web page can hide a broken reservation system. Decide what must survive by tracing the customer's whole booking through the affected location.

**Supporting sources:** [List of Azure regions](https://learn.microsoft.com/en-us/azure/reliability/regions-list), [Azure paired and nonpaired regions](https://learn.microsoft.com/en-us/azure/reliability/regions-paired), [Azure reliability documentation](https://learn.microsoft.com/en-us/azure/reliability/)

**Published objectives:**

- Describe availability zones
- Describe Azure datacenters
- Describe the benefits of high availability and scalability in the cloud

**Source-guide sections:** Regions, availability zones, and datacenters; Design from geography to resource; Separate the cloud benefits

![Trace a reservation through the failure](visuals/keep-the-booking-desk-open.svg)

**Diagram in words:** Customer submits reservation — Route the request → Reachable app with capacity; Reachable app with capacity — Save the booking → Available booking database; Available booking database — Confirm success → Confirmed reservation

**Remember:**

- A datacenter houses equipment. An availability zone groups one or more datacenters within an Azure region and has independent power, cooling and networking.
- A zonal resource occupies a chosen zone. With a supported zone-redundant configuration, the service distributes or replicates the resource across zones. The application still depends on every service needed to complete a booking.
- Scaling adds capacity. Resilience to a zone outage also depends on where that capacity runs, how customers reach it and where their records are stored.
- A region-wide outage requires a recovery plan that works outside the affected region. Region pairing alone does not replicate an entire workload or route its users.
- VERIFY CURRENT: Check zone support and the reliability guidance for each service, region and deployment configuration.

**Try it:** The booking app has capacity for 60 reservations per minute in each of two zones. Demand is 80 per minute. What happens to the capacity target if one zone goes offline? What else must work for customers still to reserve a bike?

**Answer and reasoning:** Only 60 reservations per minute of app capacity remain, leaving a shortfall of 20 per minute. Plan for sufficient surviving capacity, a functioning route and a booking database that can still serve the application. Verify a complete booking under the failure condition.

## Who patches the ticket counter on Azure App Service?

Two update notices reach the theater before doors open. Follow a barcode fix from build to production, decide where a new driver must run, and check the result of a guest update on a virtual machine. A cashier’s refund access tests what the theater still owns with a finished ticketing service.

**Supporting sources:** [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [Choose an Azure compute service](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [Azure Virtual Machines overview](https://learn.microsoft.com/en-us/azure/virtual-machines/overview)

**Published objectives:**

- Describe the shared responsibility model
- Describe infrastructure as a service (IaaS)
- Describe platform as a service (PaaS)
- Describe software as a service (SaaS)
- Identify appropriate use cases for each cloud service type (IaaS, PaaS, and SaaS)

**Source-guide sections:** Shared responsibility; IaaS, PaaS, SaaS, and serverless; Turn a cloud requirement into a responsibility decision; Select compute by control, orchestration, and workload shape

![Match the requirement to the layer the theater owns](visuals/who-patches-the-ticket-counter.svg)

**Diagram in words:** Use a finished booking app — Configure its use → Software as a service; Deploy custom booking code — Bring the code → Managed web platform; Install a guest OS driver — Administer the OS → Customer-managed virtual machine

**Remember:**

- Azure App Service can host the theater’s code in a built-in Windows environment. Microsoft patches the platform operating system. The theater updates the libraries it includes with its code, rebuilds the app and deploys the release.
- Match the release serving production to the build that contains the fixed package. Then issue and scan a test ticket. Version evidence and a functional test answer different questions.
- A scanner driver installed on a lobby laptop can leave the cloud app in place. A vendor-supported driver that must load into the same Windows guest as the booking process calls for guest-level control, which Azure Virtual Machines provides.
- With infrastructure as a service, the theater owns guest updates and its application. Microsoft operates the physical host. For a supported machine, Azure Update Manager can schedule guest updates and show installation results.
- With a finished ticketing application delivered as software as a service, the provider maintains the software. The theater manages its staff accounts, refund permissions and customer data.

**Try it:** A build named Friday includes the fixed barcode library. Production still reports Thursday, but a test ticket scans. Can the theater close the alert? What changes if a new driver must run inside Windows on the booking server?

**Answer and reasoning:** Deploy Friday, confirm production is serving the build that contains the fixed library, then repeat the ticket scan. The older build can also issue a readable ticket. A mandatory, vendor-supported server driver makes a Windows guest on Azure Virtual Machines a candidate. The theater then owns guest patches as well as the application. Microsoft maintains the physical host.

## Places to learn

The linked source guide and registered references are a curated starting point, not a complete list or a requirement to consume everything. This focused pack does not replace the complete guide or official objectives.
