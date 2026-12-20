# Test evidence and validation coverage

This section records **qualitative behaviors demonstrated in the user's n8n trial**, observed from provided screenshots and inquiry-log snapshots. It is not a formal automated test suite or a benchmark of classification accuracy.

## Tested behavior

| Test | Setup / action | Recorded observation | Confidence |
|---|---|---|---|
| T01 | Sales purchase/pricing, technical breakdown, billing, general access inquiries | Corresponding department classification and routed notification observed | Demonstrated with sample cases |
| T02 | Execute same inquiry ID more than once | No duplicate inquiry log row under sequential test | Demonstrated |
| T03 | Run department notification and check `notification_status` | Status recorded and repeat-notification logic exercised | Demonstrated |
| T04 | AI draft for missing product specifications | Draft asks for clarifications rather than inventing a quotation | Demonstrated |
| T05 | Reject initial draft | Log shows `REJECTED` / `REVISION_REQUIRED`, reviewer notified | Demonstrated |
| T06 | Submit reviewer instructions | AI creates a revised draft; revision history recorded | Demonstrated |
| T07 | Reject revised draft again | Further revision notification and production-form handoff exercised | Demonstrated |
| T08 | Approve revised draft | Cross-workflow call reaches main delivery path; test inbox receives approved text | Demonstrated |
| T09 | Repeat approved-delivery execution with same ID | IF condition returns false, skips duplicate send | Demonstrated |
| T10 | Run approved test email node | `TEST_SENT` and `TEST_COMPLETED` recorded in the shared log | Demonstrated |

## Example trace — anonymized excavator inquiry

- Incoming Sales inquiry: buyer asks about an excavator.
- Initial AI reply is sent for approval, not to the buyer.
- Reviewer rejects the draft and provides instructions to request intended application and specifications.
- Revision workflow generates a more targeted response and requests reapproval.
- The revised response is approved and passed back to the main workflow's guarded test-delivery section.
- The final record holds `draft_status=APPROVED`, `customer_email_status=TEST_SENT`, `processing_status=TEST_COMPLETED`.

No real customer was emailed as part of this test-only delivery demonstration. Customer names and live links have been redacted in [`../assets`](../assets/).

## Tests still needed before production

- Load test / concurrent submissions with identical IDs.
- Recovery after Gmail or Google Sheets API timeouts, including half-completed writes.
- Explicit invalid-classification and ambiguous-review regressions.
- Approval response expiration and authorization checks.
- Measured precision/recall of triage decisions on a labeled dataset.
- Audit integrity and retention behavior.
- Actual authenticated reviewer-account access testing on the target instance.

## Static export check

Run `python scripts/check_workflows.py` from the repository root. This checks JSON integrity, unique node IDs, connection targets and absence of known private identifiers. It **does not execute n8n nodes**.
