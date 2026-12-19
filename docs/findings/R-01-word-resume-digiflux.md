# R-01 — Word resume in the company format

| Priority | Status | Area | Owner | Opened | Updated |
|---|---|---|---|---|---|
| P1 | Built and validated; 2026-12-20 fact check found remaining ledger drift; awaiting the owner's read-through | resume | Sahil | 2026-10-26 | 2026-12-20 |

## Finding

A Word resume in the employer's template, with six project blocks and an evidence-checked summary, built from the untouched template.

## Evidence

Structural validation against the original passed; every page rendered and viewed in LibreOffice with a conservative font substitution (10 pages; the template is 8).

## Done so far

Built, validated, proofed (no template leftovers, no removed claims, American spelling, consistent figures). The template's third-party metadata was stripped.

## Next action

Owner reads it; open once in Word to confirm the bullet glyphs and pagination; copy the build sources into the repo's private area so the file can be regenerated.

**2026-12-20 fact check** against the claims ledger (file stays git-ignored): summary still says Associate Software Engineer only (SDE II client engagement missing); AI-Manthan is still `70+ teams` (ledger: `70+ proposals`); CNN+LSTM `93.17%` still sits under the FoodTech project (ledger: internship Jan–Jun 2024 proof of concept); Odoo 2026 and Kanad S.H.I.E.L.D. 2026 are absent; ICRAIC is listed as 2024 (publisher record: published 2025).

**Owner:** Sahil  
**Done when:** Owner signs off and the file opens cleanly in Word.

## Surfaces (propagation)

Local file only (git-ignored)

---
*Single source of truth for R-01. Update this file in place; `docs/PENDING_TASKS.md` only indexes it.*
