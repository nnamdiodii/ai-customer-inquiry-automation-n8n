# Data model and status semantics

## Shared workbook

- **`Inquiries`** is the canonical one-row-per-inquiry state table. Primary matching key: `inquiry_id`.
- **`Draft_Revision_History`** is the separate revision history with a compound `revision_key` (inquiry ID plus revision form submission time).
- Both workflows read/write the same workbook; in the public JSON its ID is replaced with `REPLACE_WITH_YOUR_GOOGLE_SHEET_ID`.

The header-only CSV templates in [`../examples`](../examples/) contain **no actual customer records**. Create a workbook with tabs named exactly `Inquiries` and `Draft_Revision_History`, paste their corresponding header rows into row 1, and reconnect the two tabs in n8n.

## Important inquiry fields

| Column | Purpose |
|---|---|
| `inquiry_id` | Deterministic reference generated from form submission timestamp |
| `submittedAt`, `customer_name`, `customer_email`, `company`, `subject`, `message` | Original customer submission |
| `category`, `urgency`, `department`, `summary` | AI classification output |
| `validation_status`, `validation_errors` | Deterministic classification checks (errors may not be persisted in every configuration) |
| `requires_human_review` | Additional inquiry-triage flag, not the email approval gate |
| `processing_status` | State of the end-to-end inquiry handling |
| `notification_status`, `department_notified_at` | Department email de-duplication and audit |
| `draft_subject`, `ai_draft_response`, `missing_information` | Proposed AI reply and follow-up details |
| `draft_status` | `PENDING_APPROVAL`, `REJECTED`, or `APPROVED` |
| `approved_response`, `approved_by`, `approved_at` | Human-authorized text and approval audit |
| `approval_request_status`, `approval_requested_at` | Approval request lifecycle |
| `customer_email_status`, `customer_sent_at`, `customer_email_message_id` | Reserved for actual customer delivery; unused in this simulation except status flag |
| `test_email_sent_at` | Timestamp for successful test-only email |

## Example status combinations

| Stage | `draft_status` | `processing_status` | `customer_email_status` |
|---|---|---|---|
| Draft waiting for reviewer | PENDING_APPROVAL | PENDING_HUMAN_REVIEW or NEW | empty |
| Reviewer rejected | REJECTED | REVISION_REQUIRED | empty |
| Corrected draft waiting | PENDING_APPROVAL | PENDING_HUMAN_REVIEW | empty |
| Approved revised draft | APPROVED | APPROVED_PENDING_DELIVERY | empty |
| Test email sent | APPROVED | TEST_COMPLETED | TEST_SENT |

An approval request may pass through `REQUESTED`, `REVISION_READY`, then `COMPLETED`. The two workflows share the record, so transitions should be checked in the spreadsheet, not inferred from a single n8n node's green status.

## Important limitations

- An ID based on a timestamp is stable for the same form submission, but collision handling and dedupe across distinct submissions with identical content were not implemented.
- A Google Sheets upsert is not an ACID transaction. Do not promise exactly-once behavior under concurrency.
- `customer_email_status=TEST_SENT` is not actual customer delivery. Do not set real `customer_sent_at` or real Gmail message IDs in the demonstration.
