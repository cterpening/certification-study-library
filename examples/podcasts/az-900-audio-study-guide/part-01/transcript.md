# AZ-900 audio study guide

> Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING.

The [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900) is authoritative.

Scope: A listening guide to cloud concepts, Azure architecture and services, and management and governance. Four chapters teach selected decisions from each published domain in blueprint order.

Baseline: Skills measured as of July 20, 2026. Recorded blueprint check: 2026-10-28.

This is a production script, not an assertion that audio has been generated or listened to.

[Companion study guide, practice questions and visual aids](<../../../study-packs/az-900-audio-study-guide/study-guide.md>)

[Full source study guide](<../../../../guides/AZ-900-microsoft-azure-fundamentals.md>)

## Introduction

**Host:** Welcome to the AZ-900 audio study guide. We'll work through selected objectives from the written guide. Both voices are synthetic. This independent, AI-assisted guide is awaiting human review.

## Cloud concepts and shared responsibility

**Host:** Chapter 1. Cloud concepts and shared responsibility. Start with cloud computing. A training company opens course registration for two days each month. It could buy enough servers for the rush and keep them all year. Or it could request computing power, networking and storage from a cloud provider as demand changes. With consumption pricing, what might still cost money after registration closes?

**Learner:** The database still holds registrations, so storage costs continue. Shutting down Windows inside a virtual machine can also leave it allocated and accruing compute charges. Deallocating it releases that compute allocation. If the company keeps the disks for next month, it should still allow for disk charges.

**Host:** Separate two choices. Public, private and hybrid describe the environment. A public cloud provider serves many customers with isolation between them. A private cloud is dedicated to one organization. In a hybrid design the environments work together. A public registration site might connect securely to a records system on the company's premises.

**Learner:** So a public cloud can hold private records. I still decide who can read them. To figure out who patches Windows, though, I need to know which service we bought and how much control we kept.

**Host:** Start with a virtual machine. It's a computer implemented in software. The operating system running inside it is called the guest, and Microsoft manages the physical host underneath. If our application requires a driver inside a Windows guest that we administer, infrastructure as a service gives us that control. Our team also takes responsibility for updating Windows in that guest.

**Learner:** I can give back some of that work. Azure App Service is an example of platform as a service. With standard hosting, I deploy my application code to the managed platform. Microsoft maintains the underlying operating system. My team owns the code and the libraries it ships. With software as a service, we'd use a finished application, such as Microsoft 365. We'd still decide which people have access to our records.

**Host:** Another option is serverless computing. An Azure function can run our code when a registration arrives. The provider manages the servers. We define the trigger and which records the function may read. Now demand doubles. The team adds a web server beside the first in the same location. Pause and think. Which problem did that solve, and which failure could still stop registrations?

**Learner:** Adding a server scales the site out. Giving one server more memory scales it up. Elasticity means capacity adjusts as demand changes. Two servers in one location could still fail together. High availability asks whether a student can finish registering through a failure. That brings us to where each part of the service lives.

## Where Azure resources live and how they connect

**Host:** Chapter 2. Where Azure resources live and how they connect. Let's follow one registration into Azure. Where is the equipment? A datacenter houses physical servers. An Azure region groups datacenters in an area. Sovereign regions serve particular jurisdictional needs. In regions with availability zones, each zone groups datacenters with independent power, cooling and networking. Putting app instances in different zones helps when one zone fails. What about the database?

**Learner:** If the only writable database fails, students still can't register. I'd check its redundancy configuration, then test saving and retrieving a registration. If a whole region fails, recovery is a larger job. Some regions have a designated partner. The pairing alone doesn't replicate our app or direct students to a working site.

**Host:** Location is one question. Management scope is another. Think from the individual item outward. A virtual machine is a resource. It belongs to one resource group. A subscription contains resource groups and provides a billing and management boundary. Management groups can organize multiple subscriptions. A Microsoft Entra tenant is the identity directory trusted by a subscription. Why might the team group the application and its supporting resources together?

**Learner:** So we can manage resources that share a lifecycle, even if some run in different regions. Then we can give an operator access at the resource group rather than across every subscription. The hierarchy tells me where instructions and permissions can apply. It doesn't tell me how traffic gets from one machine to another.

**Host:** A virtual network gives resources a private network in Azure. A subnet divides its address space. Peering can connect virtual networks privately. An office can connect using an encrypted internet tunnel via a virtual private network gateway, or use ExpressRoute for private connectivity through a provider. DNS, the domain name system, translates names into addresses.

**Learner:** That gives me a way to diagnose a failed request. A private endpoint gives a supported service a private address in our virtual network. I'd check whether the storage name resolves to that private address and whether our app can reach it. Even with a working route, the request needs permission to read the file. A public endpoint exposes a service at a publicly routable address. Its firewall and permissions can still limit access.

**Host:** Compare three ways to run code. A virtual machine runs a guest operating system. A container packages an application and its dependencies while sharing a host kernel. A function runs code when triggered. Pause and choose. A new image arrives and we need a thumbnail, with no requirement to administer a guest. What would you use?

**Learner:** I'd start with a function triggered by the new file. Its identity needs access to the input and output. Containers would be useful if our main requirement were to run the same packaged application across several environments.

## How Azure stores data and controls access

**Host:** Chapter 3. How Azure stores data and controls access. Where would you put lesson recordings, a shared folder and thumbnail requests waiting for a worker? Azure Blob Storage holds objects such as videos. Azure Files supplies a shared file system for apps that expect folders and paths. A storage queue holds messages for workers to pick up.

**Learner:** For the recordings, how quickly must a video open, and which failures must it survive? The hot tier suits frequent reads. Cooler online tiers can suit less active recordings. Archive trades lower storage cost for delayed access. Rehydration means restoring archived data to an online tier before it can be read. That takes time a waiting student may not have.

**Host:** Redundancy answers the second question. Locally redundant storage keeps copies in one datacenter. Zone redundant storage puts copies in separate zones of the region. Geographic replication adds a secondary region, and that copy can lag because replication is asynchronous. If somebody deletes the wrong file, a deletion can propagate to the copies. Work out separately how to recover yesterday's version.

**Learner:** What about moving an existing library? If the link is too slow for the volume and deadline, Azure Data Box can transfer data offline using a shipped device. To assess a whole server estate and plan migration, the exam guide names Azure Migrate. Microsoft's product documentation now calls it Azure Catalyst.

**Host:** Now a staff member opens an enrollment document. Microsoft Entra ID establishes who signed in. That's authentication. Multifactor authentication asks for evidence from different kinds of factors, such as something you know and something you have. Conditional Access evaluates signals such as the device and can require a stronger sign-in before allowing access.

**Learner:** And authorization answers what that identity may do. An Azure role assignment combines an identity, a role and a scope. We could give a staff member a role that reads blob data, scoped to the required container. Zero Trust asks us to verify the request explicitly, give only the access needed and plan for a breach. Layers such as identity checks, network controls and data permissions can work together. Defender for Cloud can help teams identify security posture weaknesses.

**Host:** Here's your check. Someone signs in with a second factor. Their app reaches storage through the private endpoint, but reading the enrollment file is denied. Pause and name the next thing you'd inspect.

**Learner:** I'd check which identity made the request and whether its role grants the data read at that container. A successful sign-in verified the caller. A successful network connection reached the service. The missing piece may be permission for this particular action.

## Managing Azure cost, configuration and health

**Host:** Chapter 4. Managing Azure cost, configuration and health. Before launch, use the Azure pricing calculator to estimate costs from region, service size and expected usage. After launch, Cost Management can show actual charges. A department or project tag helps finance attribute costs. Changing that label doesn't grant anyone access.

**Learner:** Say the monthly budget is two hundred dollars. We've spent one hundred and fifty. Our forecast is two hundred and thirty. That's fifty dollars left against actual spending, but a projected overrun of thirty dollars. A forecast alert gives me time to find which service is growing. A budget notification by itself leaves the service running.

**Host:** How about permission, policy and protection? A role lets an engineer create resources. Azure Policy can still deny a deployment in a disallowed region. It checks resource configuration against an organizational rule. A deletion lock on a resource group helps stop accidental removal even by someone allowed to delete resources. Will it protect a file inside a storage account?

**Learner:** I'd protect the file separately. The management lock can block deleting the account itself. A caller with blob data permissions may still delete a file through the data service. I'd check the data recovery features. For a different question, where sensitive records live and how they're classified, Microsoft Purview helps discover and govern data.

**Host:** How do we deploy the same approved environment twice? The Azure portal gives us a graphical way to manage resources. Azure Cloud Shell gives us a browser terminal with command-line tools. With infrastructure as code, we describe the desired resources in a file we can review and reuse. Azure Resource Manager takes a template and deploys the resources it describes. Azure Arc extends Azure management to supported systems outside Azure, such as a server in the company's own datacenter.

**Learner:** Once the environment is running, I'd match each question to the evidence. Azure Service Health tells me about provider issues and planned maintenance that affect my subscriptions. Azure Monitor collects metrics and logs. A metric could show that response time rose. In Application Insights I can trace a slow registration request to a database call. Log Analytics lets me query relevant log records, and alerts can notify the team when a monitored condition is met.

**Host:** Last check. Some students report a slow registration site. The manager wants to know whether Azure reported an incident, which part of the app is slow and which improvements Microsoft recommends for our resources. Pause and name a starting point for each question.

**Learner:** Service Health for the provider incident. Application Insights under Azure Monitor for that slow request. Azure Advisor for recommendations on reliability or cost. Across this guide I've asked who owns the work, where it runs, how a request reaches permitted data, and what evidence shows the service is healthy. Those questions help me reason when the names start to blur.

## Next steps

**Host:** When you're ready to practice, pick a question from the companion and explain your answer aloud. The transcript links to the written guide and the official exam objectives.

## Show notes

These registered sources are pinned through the study package's input fingerprints.

- **Cloud concepts and shared responsibility** — [Describe cloud concepts learning path](https://learn.microsoft.com/en-us/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/), [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [Choose an Azure compute service](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [Virtual machine states and billing](https://learn.microsoft.com/en-us/azure/virtual-machines/states-billing). Guide sections: Cloud computing and the consumption model; Public, private, and hybrid cloud; Shared responsibility; IaaS, PaaS, SaaS, and serverless; Separate the cloud benefits.
- **Where Azure resources live and how they connect** — [List of Azure regions](https://learn.microsoft.com/en-us/azure/reliability/regions-list), [Azure paired and nonpaired regions](https://learn.microsoft.com/en-us/azure/reliability/regions-paired), [What is Azure Resource Manager?](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview), [Choose an Azure compute service](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [Azure networking overview](https://learn.microsoft.com/en-us/azure/networking/fundamentals/networking-overview), [What is a private endpoint?](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview). Guide sections: Regions, availability zones, and datacenters; Resource hierarchy and scope; Compute choices; Networking.
- **How Azure stores data and controls access** — [Introduction to Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/storage-introduction), [Azure Storage redundancy](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy), [Blob access tiers](https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview), [Azure Migrate services overview](https://learn.microsoft.com/en-us/azure/migrate/migrate-services-overview), [Azure Data Box overview](https://learn.microsoft.com/en-us/azure/databox/data-box-overview), [What is Microsoft Entra?](https://learn.microsoft.com/en-us/entra/fundamentals/whatis), [Microsoft Entra Conditional Access overview](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview), [What is Azure role-based access control?](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview). Guide sections: Storage services and redundancy; Account type, access tier and redundancy are separate choices; Authentication and authorization; Zero Trust and defense in depth.
- **Managing Azure cost, configuration and health** — [Cost Management budgets and alerts](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets), [Resource tags and inheritance](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources), [What is Azure Policy?](https://learn.microsoft.com/en-us/azure/governance/policy/overview), [Lock Azure resources to protect infrastructure](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources), [Learn about Microsoft Purview](https://learn.microsoft.com/en-us/purview/purview), [What is Azure Resource Manager?](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview), [Azure Arc overview](https://learn.microsoft.com/en-us/azure/azure-arc/overview), [Azure Service Health overview](https://learn.microsoft.com/en-us/azure/service-health/overview), [Azure Monitor documentation](https://learn.microsoft.com/en-us/azure/azure-monitor/), [Introduction to Azure Advisor](https://learn.microsoft.com/en-us/azure/advisor/advisor-overview). Guide sections: Cost management; Governance controls; Deployment and management tools; Monitoring and service health; Build an evidence chain from platform incident to application behavior.
