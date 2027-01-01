# IntakeBridge — request intake and controlled response review

**Independent working portfolio demonstration.** Fictional business records; not commissioned client work.

**Challenge:** Incoming email and web-form requests can be duplicated, incomplete or slow to reach the correct team. Staff need one queue and a clear first-response review process.

**Solution:** Python, SQLite, REST and responsive HTML/CSS/JavaScript. Validated structured form input and a strict email-template adapter feed a durable queue; duplicate events are safely replayed, conflicting identifiers rejected, and declared categories route cases to appropriate review teams. Unknown classifications enter manual triage. Category-aware deterministic reply drafts remain local and reviewable. A simulated connector demonstrates bounded retries, persistent state and hold after three failed attempts.

![IntakeBridge actual local desktop browser screenshot](IntakeBridge-desktop.png)

![IntakeBridge actual local mobile browser screenshot](IntakeBridge-mobile.png)

**Verified evidence:** 22 automated tests passed on Windows and in a clean cloud extraction, including duplicate concurrency, restart persistence, exception rollback, SQLite connection closure, HTTP behavior, bounded retries and review acknowledgement. In a separate Windows headless Chrome run of the exact same private source, the desktop and mobile initial screens returned HTTP 200; no page-wide horizontal overflow, JavaScript errors or failed local requests. The mobile request table is internally horizontally scrollable. Browser review of a draft changed the awaiting-review count from 5 to 4, while synced mock records remained unchanged. No non-local page request was observed.

**Fictional baseline:** six cases, three synced to a local mock CRM, one retry, one held, one pending; five drafts awaiting review. These screenshots are actual local browser captures of that baseline, not rendered concept illustrations.

**Scope:** No live Airtable, mailbox, Make/Zapier, LLM, external CRM or message-sending integrations. The mock connector and deterministic draft templates illustrate a controlled integration boundary only. No real customer data, production installation, delivery guarantee, or platform-specific experience claim. Production requires agreed schema and authorization, secure identity and role separation, approved connectors, consent/privacy controls, remote reconciliation and integration tests. Full source remains private.
