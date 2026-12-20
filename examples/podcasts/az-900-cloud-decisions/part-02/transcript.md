# AZ-900 study conversation — Part 2

> Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING.

The [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900) is authoritative.

Series scope: Two decisions in Azure fundamentals: keeping reservations available during a location failure and choosing who maintains a ticketing application. These cases cover selected public objectives.

Baseline: Skills measured as of July 20, 2026. Recorded blueprint check: 2026-10-28.

This is a production script, not an assertion that audio has been generated or listened to.

[Companion study guide, practice questions and visual aids](<../../../study-packs/az-900-cloud-decisions/study-guide.md>)

[Full source study guide](<../../../../guides/AZ-900-microsoft-azure-fundamentals.md>)

## Introduction

**Host:** Welcome to part 2 of 2 of our AZ-900 study conversation. Who patches the ticket counter on Azure App Service? Both voices are synthetic. This independent, AI-assisted material is awaiting human review. The show notes link to the official exam blueprint and list the dates used for this episode.

**Learner:** We will work through the ideas, compare common choices, and pause for recall. The linked guide and show notes contain the sources and visual aids.

## Who patches the ticket counter on Azure App Service?

**Host:** It's five o'clock at the theater. Doors open at seven. The box office runs its own ticketing app on Azure App Service, using standard hosting with the built-in Windows environment. Two notices just landed. Microsoft has announced a Windows security update. The developers got a separate alert about the barcode library they ship with the app. If you take the box office shift, which fix can you actually deploy?

**Learner:** The barcode fix. Our team chose that library. It's the bit of code that turns a seat reservation into something the usher can scan. I can change the library in our project. I don't get to sign in to the Windows machine underneath App Service and run its updater.

**Host:** That's the shared responsibility model in Azure. App Service is platform as a service. Microsoft patches the operating system that runs our code. We own the code and the packages we deploy with it. Let's follow our half of that deal. The developer updates the barcode package, builds a release called Friday, and says the fix is done. Would you close the alert?

**Learner:** I'd check what went live. The build record for Friday lists the fixed package, but the version screen on the live ticketing app still says Thursday. The fix is sitting in a build. Customers are still getting barcodes from the old version.

**Host:** Now the team deploys Friday to the production web app. Pause here. What two checks would convince you both that the fix reached the counter and that an usher can still admit someone?

**Learner:** I'd match the release running in production to Friday's build record with the fixed library. Then I'd reserve a test seat, issue the ticket, and scan it at the door. The old library could print a perfectly readable ticket, too. A successful scan answers whether the ticket works. The release record tells me which code produced it.

**Host:** Half an hour later the vendor calls. Next month's tickets will need a new encoder. Someone hears the word driver and asks for an Azure virtual machine. What would you ask before agreeing to move the booking app?

**Learner:** Where does the driver have to run? If it's for the scanner plugged into the usher's laptop, I'd install it on that laptop. Our Azure web app could stay exactly where it is.

**Host:** The vendor checks. This driver must load into Windows on the same server as the booking process. The vendor will support this encoder only on a Windows Server guest that the theater administers. Now what would you choose, and which new item goes on the theater's maintenance calendar? Take a moment.

**Learner:** I'd choose Azure Virtual Machines. That's infrastructure as a service. Our administrator can install the driver inside the guest operating system. In our existing App Service setup, we could deploy a library with the app, but we couldn't install that driver into the platform's Windows kernel. On the virtual machine, our team owns Windows updates inside the guest. Microsoft still maintains the physical host underneath it.

**Host:** Let's see what that means after opening night. The theater uses Azure Update Manager to schedule guest updates on its supported ticketing machine. At breakfast the manager sees a maintenance window on the calendar. Can she tell the box office that the Windows update succeeded?

**Learner:** I'd open the update history for that machine and check the result for the specific update. A scheduled window tells me when the job was supposed to run. Once the update succeeds, I'd issue a test ticket and check that the driver and scanner still work together. Azure can run the patch job we've arranged. Our team still owns the outcome.

**Host:** One last offer comes in. The theater could retire its code and subscribe to a finished online ticketing service. The provider runs the booking software. On Friday a seasonal cashier leaves, and their account can still issue refunds. Who has a job to do? Pause and name the service model as well.

**Learner:** Software as a service. The theater removes the cashier's refund access and checks which staff can still see customer records. The provider maintains the ticketing app. Think of the three rows in the companion diagram. Buying the finished service leaves us with staff access and data to manage. Bringing our own code to App Service adds the barcode library. Requiring that driver inside a virtual machine adds the guest operating system. So before I assign a patch, I'd ask what we bought and where the affected code runs.

## Next steps

**Learner:** Before moving on, explain the distinctions from this episode without looking at your notes. Use the original practice questions in the study pack to find gaps.

**Host:** Then check the current official sources and complete the relevant hands-on work. This conversation covers selected objectives; listening alone is not evidence of readiness or complete exam coverage.

## Show notes

These registered sources are pinned through the study package's input fingerprints.

- **Who patches the ticket counter on Azure App Service?** — [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [Choose an Azure compute service](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree), [Azure Virtual Machines overview](https://learn.microsoft.com/en-us/azure/virtual-machines/overview). Guide sections: Shared responsibility; IaaS, PaaS, SaaS, and serverless; Turn a cloud requirement into a responsibility decision; Select compute by control, orchestration, and workload shape.
