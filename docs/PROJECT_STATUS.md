# Project status (dated record)

Numbers and facts per date, newest first. Grep by topic before re-measuring anything. Full narrative history lives in `docs/HISTORY.md`.

## 2026-12-20: M3 released on `main` (`1718743`)

- **What:** Upgraded repo harness to `STANDARD.md` (`H1`–`H14`), synced `ai_guidelines/` (`v1.6` AI, `v1.4` Cleanup), removed 4 dead `src/data/` exports, extended `check_claims.py` to scan `src/components/` & `src/app/` (`F-29`), fixed `Hero.tsx` `H1` whitespace and `@media print` figure visibility, wired 3 verified public-repo WebP visuals + 6 additional Mermaid architecture diagrams (`U-14`), bumped CI/Pages workflows to Node 24 action majors (`H-04`), and re-audited `npm audit` (`F-11`) plus `patelsahil2k03` profile README drift (`F-03`).
- **Numbers (verified on `dev`):**
  - Harness audit (`harness.py audit`): `14/14` pass, `0` must-fail (up from `3/14`).
  - `scripts/doctor.py`: `7/7` pass (`claims ledger`, `public safety`, `agent card`, `pending index`, `agent-guard tests`, `portfolio checks`).
  - Content & build: `16` static pages built on Node `v22.22.0`, `content_inventory.mjs` `560` rendered strings (`0` lost, `0` changed), `check_links.py` `12` external links (`0` broken).
  - Visuals: `10/10` case studies have `SystemFigure`, `7/10` have Mermaid `architectureDiagram`s (`0` broken SVGs/images in Chromium at `1440`/`768`/`375`), plus recognition plates for AI Catalyst, Team Star, AI-Manthan, Odoo finale, convocation, ICTIS, ICRAIC, and NPTEL.
  - Live Lighthouse (`7c0dce9` release on `main`, `2026-11-24`): mobile performance `85`, accessibility `100`, LCP `3.0 s`, page weight `465 KiB`.
- **Release:** `dev` merged to `main` as `1718743`. Next.js deploy finished last. Live `/`, `/case-studies/`, a case-study page, `sitemap.xml`, `robots.txt`, `resume.pdf`, and recognition photos returned 200. Pages `build_type` is now `workflow`.
- **Header release:** Case studies label merged to `main` as `1091c62`. Live `/` and `/case-studies/` show Case studies.
- **Not done / open:** Client-masked production screenshots/logos (`OWNER_INPUTS.md` `B1`, `B2`, `B7`), remaining certificate badges (`B4`: NVIDIA, Google Cloud), `F-03` profile README (this session cannot write the separate clone), Word résumé fact drift (`R-01`: 70+ teams, missing SDE II, forecasting still under FoodTech), `F-11` stack upgrade on `upgrade/stack` branch.
