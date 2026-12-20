# Security, privacy and production-readiness checklist

## What was scrubbed before public release

- Original Google Sheets document ID and document links were replaced.
- User's n8n Cloud hostname, production form endpoints and webhook IDs were replaced.
- Gmail addresses and credential references were removed/replaced.
- Original workflow/instance metadata and internal workflow IDs were removed.
- Email screenshots were redacted to hide customer, sender and live endpoint information.
- No real inquiry rows or production credentials are present in this repository.

## Before real customer usage

- [ ] Use service accounts or least-privilege app credentials and store them in n8n's credential store.
- [ ] Authenticate the revision form and limit to authorized reviewers.
- [ ] Validate that form submitters can only revise inquiries they are permitted to see.
- [ ] Collect the minimum personal data required; define retention, deletion and access policies.
- [ ] Review privacy-law obligations (GDPR and other applicable requirements) and vendor processing agreements.
- [ ] Add robust retries, error notifications and a dead-letter/manual recovery process.
- [ ] Use an atomic send-reservation/outbox strategy to avoid duplicate sends from concurrent executions.
- [ ] Prevent invalid or missing approval responses from being interpreted as rejection.
- [ ] Add human QA tests for AI accuracy, hallucinations and prompt injection.
- [ ] Log message IDs and delivery outcomes accurately; distinguish submission, Gmail API acceptance and final recipient delivery.
- [ ] Limit AI data exposure; evaluate whether sending personal data to an external model is permitted.
- [ ] Remove all demo account names, template URLs and placeholders before deployment.
- [ ] Test with synthetic data before handling real customer messages.

## Public-repository safety

This is a **sanitized demonstration**. Do not commit raw exports, credential JSON, customer log snapshots, production form links, internal Google Sheet links, unredacted inbox screenshots or execution traces containing PII. The `.gitignore` is only a safety net, not a substitute for inspection.
