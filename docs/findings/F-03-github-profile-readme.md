# F-03 — GitHub profile README carries stale dates; profile has no bio or location

| Priority | Status | Area | Owner | Opened | Updated |
|---|---|---|---|---|---|
| P1 | Partial local diff in separate clone; full ledger alignment mapped 2026-12-20 | external | Sahil (session in profile repo, push, bio, pins) | 2026-10-26 | 2026-12-20 |

## Finding

The profile README showed AI-Manthan as January 2025 (correct: October 2025) and Team Star as June 2024 (correct: March 2025). The profile has no bio or location, and the pinned repositories are tutorial-level rather than the strongest work.

## Evidence

Live `github.com/patelsahil2k03` and `gh api user`; dates checked against the achievements data and LinkedIn posts.

## Done so far

Five stale facts corrected in the local profile-repository clone (awards, dates, AWS wording).

**2026-12-20:** Full cross-check against `docs/CLAIMS_LEDGER.md` found the local clone still needs: remove `"National athlete"` / `"National West Zone"` (`C4`), add SDE II client engagement (`500K+` unique products / `85+` marketplaces / `6` vector indexes, industry descriptor only, `F-30` / `C12`), narrow FinTech mobile claim (`F-19`), separate `93.17%` CNN+LSTM forecasting POC into the Jan–Jun 2024 internship (`F-22`), fix HealthTech `44K+` → `44,500+`, fix Fruit Detection `88%` → `78.56%` validation + repo link (`F-28`), fix `B.E.` → `B.Tech`, fix `70+ teams` → `70+ proposals`, fix AIP paper year `2024` → `2025` with DOIs for both papers, add Odoo Hackathon 2026 (`857 / 20,000+`) and Kanad S.H.I.E.L.D. 2026 (`F-31`), and change `21 Projects` badge. The local clone already has an uncommitted partial diff (Team Star 2025, AI-Manthan October 2025, AWS course wording). A session opened in this portfolio repository cannot write `../patelsahil2k03/README.md` (write guard). Apply the remaining alignments from a session opened inside `patelsahil2k03`. Live GitHub profile still has empty bio, empty location, and no pinned repositories. Setting those fields from this session failed: the GitHub CLI token lacks the `user` scope.

## Next action

Open a session in `../patelsahil2k03`, apply the remaining ledger alignments above to `README.md`, review the diff, and push via `github.com-patelsahil` with Sahil's approval; also set bio, location, and pinned repositories on GitHub.

**Owner:** Sahil (push, bio, pins)  
**Done when:** The live profile shows the corrected README, a bio, a location and pins that match the portfolio's strongest work.

## Surfaces (propagation)

Profile README: edited locally

---
*Single source of truth for F-03. Update this file in place; `docs/PENDING_TASKS.md` only indexes it.*
