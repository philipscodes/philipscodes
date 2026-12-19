# Vision 360 Sales Desk
**Internal CRM and quoting workflow for Vision 360 Media**

## The problem
A sales advisor needs to capture a prospect and prepare a quote quickly. Management needs to know which version was approved, prevent a retry from sending a second copy, and retain the earlier record if the scope changes.

## My role
I lead the technical design and delivery. I defined the advisor and management workflows, the approval rules and the acceptance scenarios, and used AI-assisted development for implementation and regression testing.

## What I chose and why
- **An approval follows the quote version.** If the scope changes, the new version does not inherit the earlier approval. The original record stays available for review.
- **Preview and sending are separate.** An advisor can check a draft without issuing it. A retry is designed to use the existing quote rather than create a duplicate.
- **Keep practice separate from commercial use.** Rehearsals use fictional customers and controlled workflows. They do not require access to real customer records.
- **Keep the Android front end on the same workflow.** I’m building a companion rather than introducing a separate sales database or a different set of approval rules.

### Example scenario
A fictional café asks for a five-page site. The advisor prepares a quote, then the café requests online ordering. The change produces a new scope and quote version; management can review exactly what changed without overwriting the original.

## Watch the workflows

Both clips are captioned illustrations using fictional data, not production screen recordings.

| Demo | What it shows |
| --- | --- |
| [From enquiry to approved revision](../media/Sales-Desk-Quote-Revision.mp4) · 1:06 | A five-page website becomes an online-ordering project. The change creates a new quote version and needs a fresh approval. |
| [When sending fails](../media/Sales-Desk-Safe-Delivery-Retry.mp4) · 1:04 | A dropped connection leaves delivery uncertain. Verify what happened before retrying, and keep the same issued document when a controlled retry is appropriate. |

### Status
- **Web:** Invite-only UAE practice is live. Commercial customer sending is not enabled.
- **Android:** Development and private build checks are underway. No published Android app.

This is a public design case study. The application source, pricing rules, customer records and security configuration are private.
