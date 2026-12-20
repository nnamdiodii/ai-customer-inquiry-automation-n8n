# Business case: where automation could save time and money

## The operational problem

Manual support intake can consume staff time before anyone solves the customer's actual question: receiving messages, recording contact details, classifying urgency, forwarding to the right team, acknowledging receipt, drafting a response, chasing approvals and reworking rejected replies.

This prototype automates **preparation, coordination and record keeping**. Humans still judge the correctness of outbound responses and resolve technical or commercial questions.

## Value drivers

| Activity | Manual exposure | What the prototype changes |
|---|---|---|
| Triage | Read and sort each request | AI labels and validates categories/urgency |
| Data entry | Copy details into a tracker | Automatic structured logging keyed by inquiry ID |
| Acknowledgement | Draft and send receipt mail | Automated acknowledgement with duplicate check |
| Assignment | Forward or tag internal teams | Deterministic department routing |
| First draft | Write from scratch | AI proposes a grounded draft for human approval |
| Rework | Search through email threads | Reviewer-form instructions and revision audit trail |
| Repeat sends | Accidentally notify twice | Status checks before notifications and delivery |

## Illustrative capacity model — NOT measured results

Assume 4 minutes of staff handling are avoided per inquiry across manual logging, routing, first acknowledgement and draft preparation. Assume 25 euro per staff-hour, 52 weeks per year. Human approval and exceptions remain necessary.

**Gross freed capacity per week** = `inquiries/week × minutes avoided ÷ 60`  
**Illustrative annual labour capacity value** = `hours/week × €/hour × 52`

| Weekly inquiry volume | Minutes avoided/inquiry | Hours/week freed | Illustrative annual capacity value |
|---:|---:|---:|---:|
| 25 | 4 | 1.7 | €2,167 |
| 100 | 4 | 6.7 | €8,667 |
| 250 | 4 | 16.7 | €21,667 |

These are **scenario calculations**, not invoices, realized savings, customer evidence, or predictions. Total financial benefit depends on real volumes, manual baseline, AI usage fees, n8n plan, exception rates, response quality and reviewer workload. The time freed may become higher-value service work, not an actual payroll reduction.

## How to measure impact in a pilot

1. Benchmark median minutes for **manual triage + logging + acknowledgement + first-draft preparation** on 30–50 inquiries.
2. Run the same case mix through the automation and record **human interaction time** (do not mix with workflow runtime).
3. Track initial routing accuracy, misclassification rate, median acknowledgement latency, first-pass approval rate, duplicate messages, revision cycles, and cost per inquiry.
4. Collect failure modes and measure time spent on exceptions.
5. Recalculate net capacity value after platform/API costs and review time, with an explicit confidence range.

## Why guardrails have an economic value

A fully automatic answer can be quick but expensive when it invents a price, promises a repair, or misroutes an urgent customer. Human approval, explicit state and revision history aim to reduce costly corrections and make automation auditable. Those benefits were **designed for** in the prototype, but their monetary effect still needs a measured production pilot.
