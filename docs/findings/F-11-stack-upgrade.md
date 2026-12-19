# F-11 — Framework versions lag by one to two majors

| Priority | Status | Area | Owner | Opened | Updated |
|---|---|---|---|---|---|
| P2 | Researched & re-audited 2026-12-20 (26 `npm audit` advisories); upgrade branch pending | stack | Sahil (approval); UI agent | 2026-10-26 | 2026-12-20 |

## Finding

Next.js 14.2 (latest 16.4), React 18.2 (19.3), Tailwind 3.4 (4.3), react-three-fiber 8 (9), framer-motion 10 (14), lucide-react 0.303 (1.x). CI and deploy ran Node 20, whose security support ended 30 April 2026.

## Evidence

`npm outdated`; `.github/workflows/*.yml`; Node release schedule.

## Done so far

Workflows moved to Node 22 and `npm ci` (released 2026-11-24).

**2026-12-20:** Re-ran `npm outdated` and `npm audit`: `next@14.2.35` (latest `16.5.3`), `react@18.2.0` (latest `19.3.1`), `tailwindcss@3.4.14` (latest `4.3.5`), `mermaid@11.17.2` (latest `13.0.0`), `eslint@8.57.1` (latest `10.17.0`). `npm audit` reports 26 advisories (2 critical, 9 high, 13 moderate, 2 low), notably `next` and `dompurify` (via `mermaid`, which runs client-side on case-study articles).

**2026-12-20 (after header release):** `npm outdated` still shows the same majors. `npm audit --omit=dev` reports 8 production advisories (2 critical, 3 high, 1 moderate, 2 low), all under `next` / nested `postcss` / `source-map-js`. The upgrade stays on its own branch; it is not mixed into a content or header release.

## Next action

Create an isolated branch from `dev` (`upgrade/stack`) to upgrade `mermaid` (first, since it runs client-side), then `next`, `react`, `tailwindcss`, and `eslint`, gating each step with `npm run build`, `content_inventory.mjs`, and visual screenshots.

**Owner:** Sahil (approval); UI agent  
**Done when:** The site builds and passes the gates on the target versions with no regression in the screenshots.

---
*Single source of truth for F-11. Update this file in place; `docs/PENDING_TASKS.md` only indexes it.*
