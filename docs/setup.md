# Reproduce the portfolio demo with n8n

> The repository files are **sanitized template copies**, not the original operational configuration. All integrations must be reconnected on the target n8n instance. Do not enable public customer delivery without a privacy/security review.

## 1. Import both workflow files

In the n8n editor, open the workflow menu and select **Import JSON**, then import:

1. [`../workflows/main-inquiry-processing.json`](../workflows/main-inquiry-processing.json)
2. [`../workflows/revision-feedback.json`](../workflows/revision-feedback.json)

Imported workflows should remain **unpublished** until you replace placeholders, reselect credentials, and check test recipients.

## 2. Connect services

- Gmail OAuth account for internal notifications and interactive approval email.
- Google Sheets OAuth account with access to the workbook.
- OpenAI model credential / n8n-managed AI entitlement appropriate to your n8n environment. These exports used GPT-4o-mini; check model availability and billing for your instance.
- n8n Forms and access control for the reviewer form.

The public export deliberately has **no credential bindings**. In each node, select/recreate the appropriate credential.

## 3. Recreate Google Sheets tabs

Create a workbook with two tabs:

- `Inquiries`: paste the header row from [`inquiries-header-only.csv`](../examples/inquiries-header-only.csv) into A1.
- `Draft_Revision_History`: paste the header row from [`revision-history-header-only.csv`](../examples/revision-history-header-only.csv) into A1.

In **every Sheets node in both workflows**, reselect the new workbook and its correct tab. The public JSON contains placeholder spreadsheet IDs; the revision history tab ID is also a placeholder.

## 4. Relink the two workflow interfaces

- In the **main workflow**, preserve the `When Executed by Another Workflow` trigger's input schema: `inquiry_id` (String).
- In **Revision Feedback Form**, open `Call 'AI Customer Inquiry Processing - V1'`, choose the **imported main workflow**, and map the revision's `inquiry_id` string into the input field.
- Verify the main workflow's `Read Approved Inquiry` node looks up the incoming `inquiry_id`; do not recreate or regenerate a different reference.
- Ensure the main workflow allows calls from the revision workflow under your n8n permission/caller policy.

## 5. Restore the private reviewer form link

In `Revision Feedback Form`, open `On form submission`, check its authentication settings, publish the workflow and copy the **Production URL**, not `/form-test/`. Update both reviewer-notification Gmail nodes with that production URL:

- Main workflow: `Notify Reviewer to Submit Corrections`.
- Revision workflow: `Notify Reviewer for Further Revision`.

The placeholder `https://your-n8n-host.example/form/REPLACE_WITH_REVISION_FORM_ID` is intentional and must be replaced.

## 6. Keep the simulation safe

Before publishing the workflows:

- Replace `reviewer@example.com` with a **mailbox you control**.
- Check the `Send Approved Customer Response - TEST` recipient is **your own test mailbox**, never `customer_email`.
- Keep test statuses `TEST_SENT` and `TEST_COMPLETED` distinct from actual customer messages.
- Review approval email recipient, access controls, data retention and manual-review routes.

## 7. Smoke test in order

1. Submit a synthetic Sales inquiry and confirm the row is logged with correct department mapping.
2. Check customer acknowledgement and department notification (both to your test mailbox in the public sample).
3. Approve a draft; confirm `TEST_SENT` and `TEST_COMPLETED` in the same row.
4. Repeat the approved-delivery call with the **same ID**; verify the IF FALSE branch and no second email.
5. Submit another synthetic inquiry, reject its initial draft, open the revision production form, submit changes, reject once more, then approve a later revision.
6. Confirm the shared log, revision history, internal review notification and final test email reflect those transitions.

A working workflow was verified with screenshots for the original trial. **Reimports must be retested:** environment versions, credentials, IDs and permissions change.

## After the trial

If access to the original n8n Cloud instance ends, the two exported workflow JSON files preserve the node definitions. They do **not** export Google Sheets records, execution history, Gmail messages, OAuth secrets or the original external accounts. Maintain backups of those separately if legitimately needed and authorized.
