# Policy Design Document

**Client:** Harrington and Vale LLP (Manchester and Leeds, 60 users)
**Workloads:** Entra, PIM, Exchange Online, Teams (meetings and phone), SharePoint, Purview

## 1. Design principles

1. Least privilege and time limited admin access.
2. Privilege protection by default: recording off unless justified.
3. Seven year retention aligned to regulatory expectations, with automated purge.
4. Every control has a test and an owner.

## 2. Identity and admin roles

| Tier | Roles | PIM setting | Review |
|---|---|---|---|
| 0 | Global Administrator | Eligible only, approval from two approvers, justification, MFA, 1 hour maximum | Quarterly |
| 1 | Exchange, Teams, SharePoint Administrator | Eligible, MFA and justification, 4 hour maximum | Quarterly |
| 2 | Helpdesk Administrator | Standing | Monthly access review |

Two cloud only break glass accounts are excluded from Conditional Access, monitored with alerts, and stored offline.

Conditional Access: require compliant device or MFA for admin role activation, with Manchester and Leeds as trusted named locations. Start in report only mode for 7 days.

## 3. Exchange Online compliance

* Privileged subject rule adds header and copies a compliance mailbox.
* Partner mailboxes on Litigation Hold.
* DLP blocks credit card numbers and client reference numbers (pattern HV-CL plus 6 digits) leaving by email.
* Executable attachments blocked. PDFs allowed. Note: Exchange Online cannot validate digital signatures on PDFs in a transport rule. Treat "signed PDF" as an allow rule for PDF extension, with Defender for Office 365 Safe Attachments scanning, and document the residual risk.
* Three disclaimer rules: Manchester, Leeds, general.

## 4. Teams Phone

* Number plan chosen after cost review (see teams_phone_cost_analysis.md).
* Auto attendants: one per office, business hours 08:00 to 18:00 Monday to Friday, holiday calendar for UK bank holidays.
* Call queues: Reception (longest idle), Paralegal (round robin), Billing (serial).
* Five resource accounts: Manchester AA, Leeds AA, Reception queue, Paralegal queue, Billing queue. Each assigned Teams Phone Resource Account licence and a service number.
* Compliance recording for 10 partners via policy based recording with a certified partner. Document licensing and partner choice before sign off.

## 5. Teams meetings

* Four policies plus global. See policies/policy_register.md.
* Global lobby: people in my org and guests.
* Webinar template for quarterly regulatory updates: registration required, 500 attendee capacity, Q and A on, recording on, partner as organizer.
* Recording retention: Purview retention policy 7 years, with Teams automatic expiry set to never so Purview governs deletion.

## 6. SharePoint

* Case management site with columns Case Number, Partner, Client, Status, Confidentiality.
* Content type "HV Case File" with all five columns required.
* Retention label 7 years applied as default on the case library.

## 7. Risks and open items

| Risk | Mitigation |
|---|---|
| Signed PDF cannot be checked in transport rules | Safe Attachments plus user guidance |
| Compliance recording partner not yet selected | Procurement action for the firm |
| Teams meeting recording location depends on meeting type | Retention applied to both OneDrive and SharePoint |
| Pricing assumptions in the cost model | Replace with quotes |
