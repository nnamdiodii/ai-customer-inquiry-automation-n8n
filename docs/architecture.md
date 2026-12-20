# Architecture and decision logic

## System boundary

The automation uses two n8n workflows sharing a Google Sheets workbook. Each workflow has a distinct entry point and responsibility.

| Workflow | Entry point | Responsibility | Nodes in export |
|---|---|---|---:|
| `AI Customer Inquiry Processing - V1` | Customer form or Execute Workflow Trigger | Intake, classification, routing, draft, initial approval, shared test delivery | 34 |
| `Revision Feedback Form` | Authenticated internal form | Human feedback, AI re-draft, history, reapproval and handoff | 18 |

## Why two workflows?

A rejected draft does not need to be classified again; it needs the original record and a fresh reviewer instruction. The revision workflow looks up `inquiry_id`, checks eligibility, saves an audit entry, updates the main record, and requests reapproval. A successful reapproval passes the same ID into the main workflow via `Execute Sub-workflow`, which retrieves the latest approved response and reuses a single guarded test-delivery path.

## Department rules

| Category | Routed department | Representative case |
|---|---|---|
| Sales | Sales | Purchase, product price, quotation |
| Technical Support | Service | Equipment failures, repairs, installation |
| Billing | Finance | Invoice/payment discrepancies |
| General | Customer Support | Hours, access, general questions |

AI classification is constrained to enums, then deterministically validated for allowed category/department combinations, urgency and nonempty summaries. Invalid classification diverts to manual review; it is not silently routed.

`requires_human_review` is **additional triage**, driven by AI and business policy (pricing confirmation, technical and billing requests, General support policy, high urgency, validation errors). It does not replace the **mandatory approval gate for any AI-drafted outward reply**. For example, a straightforward purchase question may be valid with `requires_human_review=false` while still needing draft approval.

## State machine (simplified)

```mermaid
stateDiagram-v2
  [*] --> NEW: Ingested and valid
  NEW --> PENDING_HUMAN_REVIEW: Additional triage or drafted reply
  PENDING_HUMAN_REVIEW --> REVISION_REQUIRED: Reviewer rejects
  REVISION_REQUIRED --> PENDING_HUMAN_REVIEW: Revised draft saved
  PENDING_HUMAN_REVIEW --> APPROVED_PENDING_DELIVERY: Reviewer approves revised draft
  APPROVED_PENDING_DELIVERY --> TEST_COMPLETED: Test Gmail sent
  TEST_COMPLETED --> [*]
```

Not all initial approval branches write `APPROVED_PENDING_DELIVERY` before test delivery; see node mappings. `draft_status` (`PENDING_APPROVAL`, `REJECTED`, `APPROVED`) is a **separate dimension** from `processing_status`.

## Duplicate checks

1. **Inquiry log:** `appendOrUpdate` with `inquiry_id` as the matching column, preventing repeated submissions with the same ID from creating duplicate rows under ordinary sequential tests.
2. **Department notification:** Read the row, compare `notification_status` to `SENT`, and skip a repeated department email.
3. **Acknowledgement:** Check Gmail for the `ACK-<inquiry_id>` message subject before sending again.
4. **Approved test delivery:** Read the row, check approved fields and absence of `TEST_SENT`/`SENT`, send only if eligible, then record `TEST_SENT`.

These are **sequential idempotency guards**, not an atomic transactional lock; racing executions could still duplicate a send.

## Revised-draft audit trail

`Draft_Revision_History` records each form revision, using a composite key of inquiry ID and revision submission timestamp. The main `Inquiries` row remains the current canonical state. This makes changes reviewable without multiplying the main intake rows.

## Safeguards and limitations

- Review input is stored as data; the AI revision prompt explicitly forbids invented pricing, policies, technical diagnoses and unsupported commitments.
- The revision form is configured to require n8n-user authentication in the supplied export. Confirm roles and access on a new instance.
- Reviewer rejection is a distinct event, not implied by a missing approval response.
- No real customer send is configured in the provided public sample; delivery is to a placeholder test mailbox.
- Current Google Sheets read-then-send checks are not concurrency-safe. Production use would require a durable outbox, send reservations, retries and audit logging.
