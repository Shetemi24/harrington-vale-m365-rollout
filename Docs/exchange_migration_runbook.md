# Exchange Migration Runbook: On Premises Exchange to Exchange Online

**Status:** Documented, not executed (no test lab). **Users:** 60. **Method:** Hybrid minimal cutover in batches, with staged fallback.

## 1. Prerequisites

| Item | Owner | Check |
|---|---|---|
| Exchange server patched to a supported CU, hybrid ready | Infrastructure | Run Hybrid Configuration Wizard readiness |
| Entra Connect synchronising users, Office attribute populated | Identity | Manchester or Leeds set on every user |
| Licences assigned (Exchange Online plan, Teams Phone Standard where needed) | M365 admin | Group based licensing |
| Mailbox sizes reviewed, large mailboxes flagged | Infrastructure | Report from Get-MailboxStatistics |
| SPF, DKIM and DMARC plan agreed | Messaging | See section 5 |
| Client Outlook version supports Autodiscover to Exchange Online | Service desk | Version audit |
| Backups verified | Infrastructure | Restore test |

## 2. Migration waves

| Wave | Users | Purpose |
|---|---|---|
| 0 Pilot | 5 IT and friendly users | Validate mail flow, Outlook profile rebuild, mobile |
| 1 | Paralegals (Manchester then Leeds) | Lower risk, highest volume |
| 2 | Associates | Moderate risk |
| 3 | Partners | Last. Enable Litigation Hold before move completes. |
| 4 | Shared mailboxes and resource mailboxes | After owners migrate |

## 3. Cutover steps per wave

1. T minus 7 days: communicate. Lower DNS TTL to 300 seconds.
2. T minus 1 day: create migration batch, run initial sync, verify item counts.
3. Cutover night: final sync, complete batch, convert on premises mailbox to mail user.
4. Verify Autodiscover, send and receive internal, external inbound, external outbound.
5. Next morning: service desk standby for Outlook profile recreation and mobile re sync.
6. After wave: review failed items, update the tracking sheet.

## 4. MX and mail flow cutover

1. Keep on premises as hybrid relay until Wave 4 completes.
2. Update MX to Exchange Online Protection after all mailboxes move.
3. Lock down connectors, remove on premises smart host.
4. Decommission server only after 30 days of clean operation and a final backup.

## 5. Email authentication

| Record | Value pattern | Notes |
|---|---|---|
| SPF | `v=spf1 include:spf.protection.outlook.com -all` | Add any approved third party senders first |
| DKIM | Two CNAME selectors, enable signing | Verify with Get-DkimSigningConfig |
| DMARC | `v=DMARC1; p=none; rua=...` then quarantine, then reject | Move after 4 weeks of clean reports |

## 6. Rollback

| Trigger | Action |
|---|---|
| Wave fails verification before MX change | Re run batch back to on premises using offboarding move request |
| Mail flow failure after MX change | Restore previous MX, re enable on premises connectors |

## 7. Post migration checklist

* Litigation Hold confirmed on all partner mailboxes.
* Transport rules and DLP validated using the test plan in /test-results.
* Journal and compliance mailbox receiving copies.
* Legacy PBX decommission scheduled after Teams Phone cutover.
