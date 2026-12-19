# F-12 — LinkedIn cannot be read automatically

| Priority | Status | Area | Owner | Opened | Updated |
|---|---|---|---|---|---|
| P2 | Partial 2026-12-20: signed-in browser session captured activity posts and media; field-by-field profile audit still open | external | Sahil | 2026-10-26 | 2026-12-20 |

## Finding

The profile returns HTTP 999 to automated fetches, the scraping tool's person lookup is disabled, and a browser session using the owner's profile hung. The only source is a 27-post snapshot from about October 2025 plus the 2026 recognition post.

## Evidence

Fetch attempts on 2026-10-26.

## Done so far

**2026-12-20:** A signed-in Cursor browser session opened the owner's activity feed and individual posts. Award, hackathon, convocation, and certificate images were saved privately and the public-safe subset was wired into recognition. Automated unauthenticated fetches still fail.

## Next action

Finish the field-by-field headline, about, and experience audit against the ledger from the same signed-in session or an owner export.

**Owner:** Content agent; Sahil  
**Done when:** The LinkedIn headline, about and experience are audited against the ledger.

---
*Single source of truth for F-12. Update this file in place; `docs/PENDING_TASKS.md` only indexes it.*
