# Harrington and Vale LLP: Communication, Collaboration and Calling Rollout

## Executive summary

Harrington and Vale LLP is a 60 person commercial law firm with offices in Manchester and Leeds. It is retiring an on premises Exchange server and a legacy PBX. This repository contains the design, policies, scripts, diagrams and test plans for moving to Exchange Online, Teams Meetings, Teams Phone and SharePoint, with time limited audited admin access and seven year retention of recordings and case files.

**Honest status:** this is a design and build pack. Nothing has been executed in a live tenant, so screenshots and test results are templates. Pricing figures are assumptions to be replaced with quotes.

## Index

| Area | File |
|---|---|
| Exchange migration runbook | docs/exchange_migration_runbook.md |
| Policy design | docs/policy_design.md |
| Teams Phone cost analysis | docs/teams_phone_cost_analysis.md |
| Cost comparison report (3 years) | docs/cost_comparison_report.md |
| Associate onboarding guide | docs/associate_onboarding_guide.md |
| Policy register | policies/policy_register.md |
| Call flow diagram | diagrams/call_flow.drawio and .png |
| Identity tiering diagram | diagrams/identity_tiering.drawio and .png |
| Email flow diagram | diagrams/email_flow.drawio and .png |
| Test plan and results | test-results/test_plan_and_results.md |
| PowerShell and Purview steps | scripts/ |
| Screenshots by workload | screenshots/ |

## Maintaining the environment

1. Policies are defined in policies/policy_register.md. Change the register first, then the tenant.
2. Re run tests in test-results after every policy change.
3. Review PIM access reviews monthly (Tier 2) and quarterly (Tiers 0 and 1).
4. Review DMARC reports monthly and move policy toward reject.
5. Re check Microsoft licensing and pricing assumptions before each renewal.

## Diagram notes

The .drawio files open in diagrams.net and can be edited. PNG exports are simplified renders, so re export from draw.io if you want orthogonal arrows.
