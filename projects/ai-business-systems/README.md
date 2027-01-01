# AI-first business systems portfolio
**Biju Philip Jacob · Enterprise systems, analytics & intelligent automation**

These are eleven independent, working portfolio projects inspired by recurring buyer requirements and my enterprise systems experience. All data and business examples are fictional; these are not commissioned client implementations. The web screenshots are captured from locally running applications; the CommissionPilot image is an actual generated workbook render.

| Project | Business capability | Stack | Verified tests |
|---|---|---|---:|
| [Reporting Studio](#reporting-studio) | Multi-source data, actionable KPIs and reporting | Python, SQLite, CSV, REST, JavaScript, HTML/CSS | 32 |
| [FreightLens](#freightlens) | Freight-tender analysis and explainable procurement | Python, SQLite, REST, web UI | 25 |
| [OrderFlow](#orderflow) | ERP sales and purchasing workflows | Python, SQLite, REST, role and approval controls | 27 |
| [Knowledge Desk](#knowledge-desk) | Document retrieval, citations and evidence-backed Q&A | Python, SQLite FTS5, REST, responsive web UI | 26 |
| [OpsWatch](#opswatch) | IT service assurance, asset and SLA monitoring | Python, SQLite, REST, CSS/JS | 21 |
| [SignalForge](#signalforge) | Evidence-led prospect qualification and review | Python, SQLite, REST, CSV | 12 |
| [CrawlLedger](#crawlledger) | Website quality and SEO remediation | Python, HTML fixtures, JSON/CSV, web UI | 49 |
| [LedgerMatch](#ledgermatch) | Invoice, PO and receipt reconciliation | Python, SQLite, Decimal, PDF/CSV, REST | 31 |
| [CommissionPilot](#commissionpilot) | Commission policy, exceptions and Excel reporting | Python, Excel, CSV/JSON | 21 |
| [RelayGuard](#relayguard) | Reliable signed webhook ingestion and recovery | Node.js 24, SQLite, HMAC, REST | 46 |
| [IntakeBridge](intakebridge/README.md) | Request intake, routing, deduplication and mock CRM/draft review | Python, SQLite, REST, responsive UI | 22 |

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

## OpsWatch

**Challenge:** Prioritize operational incidents, asset health, SLA risks and upcoming renewals in one view.

**Solution:** A local service command centre with inventory, incident queue, renewal alerts, deterministic advisory summaries and CSV export. Eight fictional assets and four incidents demonstrate the approach.

![OpsWatch actual dashboard](images/opswatch.png)

**Technical evidence:** 21 repeatable automated checks, including local HTTP service behavior. No live device monitoring or operational intervention.

## SignalForge

**Challenge:** Convert scattered prospect evidence into a consistently prioritized B2B discovery workflow.

**Solution:** Explainable evidence scores, deduplicated signals, approved draft queue, follow-up tracking and CSV workbench. The sample narrative adapter drafts a discovery question from controlled inputs.

![SignalForge actual prospect qualification dashboard](images/signalforge.jpg)

**Technical evidence:** 12 HTTP integration tests. Fictional companies only; no message sending or scraping.

## CrawlLedger

**Challenge:** Make website defects visible, prioritized and reproducible before release.

**Solution:** A quality and SEO inspection tool for bundled local pages, with actionable alerts, filterable remediation queue and evidence export. The fictional baseline has 26 findings; the corrected fixture has none under the same rules.

![CrawlLedger actual website audit dashboard](images/crawlledger.png)

**Technical evidence:** 49 automated checks, including HTTP and fixture regression. No live website crawling or ranking promise.

## LedgerMatch

**Challenge:** Match purchase orders, invoices and receipts, and review differences before ledger closure.

**Solution:** Decimal-based reconciliation, controlled CSV/PDF template intake, duplicate prevention, partial allocation, version-specific exception approval and audit evidence.

![LedgerMatch actual reconciliation desk](images/ledgermatch.png)

**Technical evidence:** 31 local HTTP tests, including role and approval controls. Fictional transactions only; no live finance posting.

## CommissionPilot

**Challenge:** Calculate sales commissions consistently, handle returns and incomplete evidence, and reconcile results in a practical workbook.

**Solution:** A Python rules engine with effective input validation, tier/cap calculations, exception handling, exact Decimal rounding, CSV/JSON outputs and an Excel workbook with summary and checking formulas.

![CommissionPilot actual workbook summary render](images/commissionpilot.png)

**Technical evidence:** 21 repeatable Python tests, additional workbook checks, seven eligible and eight held fictional records. No payroll posting, VBA or native Excel automation.

### CommissionPilot extension — daily hours and tip allocation

An independent synthetic demonstration of configurable hours-based allocation and exception review. It aggregates eligible hours by calendar day, applies declared weights, distributes rounded cents deterministically, and holds days with missing, duplicate, zero-weight or invalid input.

![CommissionPilot extension, actual fictional workbook overview showing known input, draft allocation and held amounts](images/commissionpilot-tip-overview.png)

![CommissionPilot extension, actual fictional daily workbook review showing allocated and held days](images/commissionpilot-tip-daily-review.png)

**Technical evidence:** 25 additional automated tests passed; the generated Excel workbook's reconciliation formulas were independently recalculated and checked. The seven-day fictional example reconciles USD 455.00 of known input to USD 280.00 in draft shares and USD 175.00 held for correction, with USD 0.00 known difference. This is an allocation review demonstration, not payroll, wage-law advice, payment approval, client work or a production deployment. Native Microsoft Excel and VBA execution were not tested.

## RelayGuard

**Challenge:** Receive events once, preserve tenant separation, recover from interruptions and track delivery outcomes.

**Solution:** Authenticated signed intake, durable SQLite queue, replay protection, idempotent processing, retry/dead-letter state and operational dashboard. Delivery is mocked.

![RelayGuard actual webhook operations dashboard](images/relayguard.jpg)

**Technical evidence:** 46 tests covering local HTTP, signatures, replay, duplicate prevention and restart recovery. No production integration or live customer message delivery.

## Verification and delivery approach

Independent repeat: **290/290 core automated tests passed**, including local HTTP checks. All nine web interfaces loaded in desktop and mobile Chromium viewports, with no JavaScript errors, failed local requests or horizontal page overflow in the tested initial screens. CommissionPilot is a workbook, verified separately with spreadsheet formula and calculation checks. A sample Knowledge Desk query returned actual source citations.

AI integration is purpose-specific. In this portfolio, modeled or configurable AI boundaries are tested using controlled fixtures; automated business decisions remain deterministic. No external paid inference, production integration or end-customer data is claimed.

The full implementation is private. The images and selected endpoint examples here demonstrate working capabilities without disclosing the complete source. Project requirements, integration credentials, security and commercial scope are agreed separately.

[Return to my profile](../../README.md)
