# AI Customer Inquiry Automation — Human-in-the-Loop n8n System

> **From an incoming customer question to an approved reply—without losing context between teams or revisions.**  
> A portfolio simulation built with **n8n, OpenAI, Google Sheets and Gmail**.

![n8n](https://img.shields.io/badge/n8n-workflow_automation-FE6D5E?style=flat-square) ![OpenAI](https://img.shields.io/badge/OpenAI-AI_classification_%26_drafting-1D9D8F?style=flat-square) ![Google Sheets](https://img.shields.io/badge/Google_Sheets-inquiry_log-1F9D55?style=flat-square) ![Gmail](https://img.shields.io/badge/Gmail-notifications_%26_approval-E94235?style=flat-square) ![Simulation](https://img.shields.io/badge/Status-tested_simulation-2A67AF?style=flat-square)

## Why I built this

Customer inquiries are often scattered across inboxes. Someone must read each one, judge urgency, find the right team, acknowledge receipt, prepare a response and follow up on revisions. The repetitive work is small per message but significant at scale. Misrouting, duplicate emails and premature AI replies create additional costs.

I designed this system to **automate the repetitive coordination** while **keeping the decision to send an AI-generated response with a human reviewer**.

### At a glance

|  | Implemented in this project |
|---|---|
| **2** interconnected workflows | New inquiries + feedback-driven revisions |
| **52** n8n nodes | 34 in the main workflow, 18 in the revision workflow |
| **4** department destinations | Sales, Service, Finance, Customer Support |
| **3** AI stages | Classification, draft generation, revision generation |
| **Human gate** | Reviewer approves or requests revisions before final delivery |
| **Stateful logging** | One inquiry ID links classification, approvals, notifications and revision history |
| **Test-only delivery** | Approved drafts went to a test mailbox, not actual customers |

## See the workflows

### 1 · Main inquiry processing

![Main n8n workflow](assets/workflow-main.webp)

[Open full-size main workflow image](assets/workflow-main.webp)

**Intake → AI classification → deterministic validation → Google Sheets upsert → acknowledgement and department routing → AI draft → human approval → test delivery or reviewer correction request.**

### 2 · Revision feedback and reapproval

![Revision n8n workflow](assets/workflow-revision.webp)

[Open full-size revision workflow image](assets/workflow-revision.webp)

**Authenticated reviewer form → retrieve rejected inquiry → AI correction → revision audit record → updated draft → reapproval → main workflow's delivery branch.** A second rejection asks for further human feedback rather than silently ending the inquiry.

## How the automation works

```mermaid
flowchart TD
  A[Customer form submitted] --> B[AI: category, urgency, summary]
  B --> C{Classification valid?}
  C -- No --> X[Manual classification review]
  C -- Yes --> D[Upsert inquiry by unique ID]
  D --> E[Customer acknowledgement, duplicate check]
  D --> F[Route to Sales / Service / Finance / Support]
  D --> G[AI drafts a response]
  F --> H[Notify department if not already notified]
  G --> I[Reviewer approval request]
  I --> J{Approved?}
  J -- Yes --> K[Read approval from shared log]
  J -- No --> L[Save rejection + email form link]
  L --> M[Revision feedback form]
  M --> N[AI revises with reviewer instructions]
  N --> O[Save revision history + updated draft]
  O --> P{Reapproved?}
  P -- No --> Q[Request further feedback]
  Q --> M
  P -- Yes --> K
  K --> R{Approved and not already sent?}
  R -- Yes --> S[Send to test mailbox]
  S --> T[Record TEST_SENT + TEST_COMPLETED]
  R -- No --> U[Stop: skip duplicate]
```

The two workflows interact through a **shared inquiry record**, a reviewer form link for rejected drafts, and an n8n **Execute Sub-workflow** call after a revised draft is approved. The main workflow exposes a **When Executed by Another Workflow** trigger to reuse the existing delivery logic.

## Features that matter in a business setting

| Problem | Automation response | Potential business benefit |
|---|---|---|
| Manual sorting and triage | AI classification + rule-based validation | Faster initial handling and more consistent assignment |
| Requests lost between departments | Explicit routing and internal notifications | Clearer ownership and fewer follow-up gaps |
| Slow acknowledgement | Immediate, template-based acknowledgement | Customers know the request was received |
| Duplicate processing | Inquiry-ID-based upsert and notification/send checks | Less duplicate work and lower risk of repeat messages |
| AI responses with wrong details | Draft-only AI and explicit human approval | Reduces the chance of sending unverified claims |
| Corrections disappear in email threads | Saved revision instructions and draft history | Traceability, easier audits and reviewer handovers |
| Changes require restarting the entire process | Separate reusable revision workflow | Less repeated classification and notification work |

### Business impact — illustrative, not measured

For **100 inquiries/week**, if automation saves **4 minutes** of administrative work per inquiry, it frees about **6.7 staff-hours/week**. At a hypothetical **€25/hour** loaded labour cost, that's approximately **€167/week** or **€8,667/year** in gross staff time capacity before platform costs, reviewer time and exceptions. These are assumptions, **not observed results or guaranteed cash savings**. See [the full calculation and sensitivities](docs/business-value.md).

The larger benefit may be reliability: timestamps, repeatable routing, faster acknowledgement and a documented approval trail. The system complements staff; it does not eliminate necessary customer-service or technical expertise.

## Evidence from the simulation

| Scenario | Observed outcome |
|---|---|
| Different inquiry types | Routed among Sales, Service, Finance and Customer Support |
| Duplicate inquiry ID | Google Sheets upsert avoided a second inquiry record |
| Initial draft rejected | Marked `REJECTED` and `REVISION_REQUIRED`; requested human feedback |
| Revision rejected again | Sent an internal *further revision required* notification with the form link |
| Revised draft approved | Called the main workflow's shared delivery branch |
| Approved test email delivered | Recorded `TEST_SENT` and `TEST_COMPLETED` |
| Same approved inquiry executed again | Delivery condition returned FALSE; duplicate email skipped |

**Examples (redacted):**

<table>
<tr>
<td width="50%"><img src="assets/reapproval-example-redacted.webp" alt="Redacted approval request evidence" /></td>
<td width="50%"><img src="assets/approved-test-email-redacted.webp" alt="Redacted Gmail test delivery evidence" /></td>
</tr>
</table>

![Further-revision notification, redacted](assets/further-revision-notification-redacted.webp)

These demonstrate **simulation behavior**, not a production SLA or independently measured accuracy. The screenshots have identifying details and private form URLs removed. Read [test cases and coverage](docs/verification.md).

## Repository contents

```text
.
├── workflows/
│   ├── main-inquiry-processing.json       # Public-safe workflow export (34 nodes)
│   └── revision-feedback.json             # Public-safe workflow export (18 nodes)
├── assets/
│   ├── workflow-main.webp
│   ├── workflow-revision.webp
│   ├── reapproval-example-redacted.webp
│   ├── further-revision-notification-redacted.webp
│   └── approved-test-email-redacted.webp
├── examples/
│   ├── inquiries-header-only.csv
│   ├── revision-history-header-only.csv
│   └── synthetic-test-cases.csv
├── docs/
│   ├── architecture.md
│   ├── business-value.md
│   ├── data-model.md
│   ├── setup.md
│   ├── security.md
│   └── verification.md
├── scripts/
│   └── check_workflows.py
└── README.md
```

## Try or adapt it

**Requirements:** An n8n instance with Forms, OpenAI, Google Sheets and Gmail nodes, plus accounts/permissions for each service. Workflow JSON is an **example configuration**, not a one-click production deployment.

1. Import [`main-inquiry-processing.json`](workflows/main-inquiry-processing.json) and [`revision-feedback.json`](workflows/revision-feedback.json).
2. Create the `Inquiries` and `Draft_Revision_History` tabs using the [header-only templates](examples/).
3. Reconnect credentials and select your Google Sheets document and tabs in each Sheets node.
4. Re-select the imported **main workflow** in Workflow 2's `Call 'AI Customer Inquiry Processing - V1'` node, and confirm the `inquiry_id` mapping.
5. Set reviewer/test email destinations and replace the example revision-form link with the actual authenticated **production** form URL.
6. Test with synthetic data first. Review each Gmail destination before publishing.

**Full instructions:** [Setup and import](docs/setup.md) · [Data model](docs/data-model.md) · [Security considerations](docs/security.md)

> ⚠️ **Test mailbox only.** The provided workflow intentionally uses placeholder recipient `reviewer@example.com`. Do not point it at real customer addresses without consent, privacy review, approval controls, duplicate-sending safeguards and production error-handling.

## Design decisions

- **AI proposes, rules check, people approve.** Classification is checked for allowed category/department pairs; drafted replies are not automatically authorized.
- **Separate inquiry and revision workflows.** Revision logic can evolve without duplicating intake and initial routing.
- **State lives outside the execution.** Google Sheets preserves the inquiry ID, status and history across form submissions and sub-workflow calls.
- **Use a test-only email stage.** This project demonstrates the end-to-end loop without sending to real customers.
- **Don't fabricate answers.** The AI instructions prohibit made-up prices, specifications, technical diagnoses or promises.

## Current limitations and next hardening steps

This is a **portfolio prototype** with successful functional test runs, not a fully hardened production helpdesk. Key next steps: concurrent-send locking (the existing read-before-send guard is not atomic), retry/error alerts, access control, data retention rules, provider usage/cost monitoring, domain-specific accuracy evaluation, and more robust audit handling. The `requires_human_review` flag means *additional inquiry triage*; all outgoing AI-written drafts still require approval.

See [the architecture notes](docs/architecture.md) and [security/production checklist](docs/security.md).

---

**Built as a hands-on AI & Automation engineering portfolio project (December 2026).** The case study demonstrates workflow orchestration, state management, API-enabled services, human-in-the-loop control, and test-based validation.
