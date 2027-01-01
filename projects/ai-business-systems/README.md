# AI-first business systems portfolio
**Biju Philip Jacob · Enterprise systems, analytics & intelligent automation**

These are four independent, working portfolio projects inspired by recurring buyer requirements and my enterprise systems experience. All data and business examples are fictional; these are not commissioned client implementations. The screenshots are captured from locally running applications, not concept illustrations.

| Project | Business capability | Stack | Verified tests |
|---|---|---|---:|
| [Reporting Studio](#reporting-studio) | Multi-source data, actionable KPIs and reporting | Python, SQLite, CSV, REST, JavaScript, HTML/CSS | 32 |
| [FreightLens](#freightlens) | Freight-tender analysis and explainable procurement | Python, SQLite, REST, web UI | 25 |
| [OrderFlow](#orderflow) | ERP sales and purchasing workflows | Python, SQLite, REST, role and approval controls | 27 |
| [Knowledge Desk](#knowledge-desk) | Document retrieval, citations and evidence-backed Q&A | Python, SQLite FTS5, REST, responsive web UI | 26 |

## Reporting Studio

**Challenge:** Multiple exports, inconsistent data and repetitive manual management reports.

**Solution:** Import and normalize two CSV schemas, detect duplicate or invalid records, calculate reconciled KPIs and filter interactive charts by relevant dimensions. Narrative insights use validated calculations, with a model integration boundary for future AI-assisted summaries.

![Reporting Studio actual screenshot with 300 synthetic transactions and performance charts](images/reporting-studio.png)

**Technical evidence:** 32 automated tests, including local API responses and import/export. Example read-only endpoint: `GET /api/report?region=North`. Demonstration data: 300 synthetic orders. Actual values in the screenshot are computed from that dataset, not client results.

## FreightLens

**Challenge:** Compare offers across currencies, lead times and reliability while honoring procurement constraints.

**Solution:** Normalize quoted costs, apply explicit eligibility rules, calculate transparent weighted scores and display evidence behind trade-off decisions. An optional local AI narrative adapter is designed to explain already computed results without changing the supplier ranking.

![FreightLens actual screenshot showing a ranked synthetic freight tender](images/freightlens.png)

**Technical evidence:** 25 automated tests. Example endpoint: `GET /api/tenders/T-101/analysis?max_days=25&min_reliability=90&budget=4550`. Three synthetic tenders, twelve offers. No supplier commitment or automatic procurement award.

## OrderFlow

**Challenge:** Maintain a reliable connection between quotations, purchase orders, receiving and invoices, including authorization and accounting exceptions.

**Solution:** A web workspace and REST service with a controlled order lifecycle, sales and procurement approvals, partial receipts, traceable state transitions, idempotency and settlement controls. A deterministic advisory module classifies exceptions; an AI narrative provider can be added using its defined boundary.

![OrderFlow actual screenshot showing transaction stages and approval controls](images/orderflow.png)

**Technical evidence:** 27 local HTTP integration tests, including role separation, concurrency, duplicate prevention, receipts and payment validation. Example read-only endpoint: `GET /api/workflows`. No production accounting or real transactions.

## Knowledge Desk

**Challenge:** Find reliable information across business documents without inventing answers or unnecessarily transmitting documents externally.

**Solution:** Versioned ingestion of text, ranked full-text retrieval, source passage citations, and an insufficient-evidence response. A bounded model adapter can use retrieved evidence in a future generative answer layer. Current demo uses retrieval only.

![Knowledge Desk actual screenshot showing cited evidence in response to a sample query](images/knowledge-desk.png)

**Technical evidence:** 26 automated service and local HTTP tests. Five fictional policies, fifteen indexed passages. Example request: `POST /api/ask` with a JSON field named `question`. No external model call.

## Verification and delivery approach

Independent repeat: **110/110 automated tests passed**, with live local HTTP tests. All four native interfaces loaded in a desktop and mobile Chromium viewport, with no JavaScript errors, failed local requests or horizontal page overflow in the tested initial screen. A sample Knowledge Desk query returned actual source citations.

AI integration is purpose-specific. In this portfolio, modeled or configurable AI boundaries are tested using controlled fixtures; automated business decisions remain deterministic. No external paid inference, production integration or end-customer data is claimed.

The full implementation is private. The images and selected endpoint examples here demonstrate working capabilities without disclosing the complete source. Project requirements, integration credentials, security and commercial scope are agreed separately.

[Return to my profile](../../README.md)
