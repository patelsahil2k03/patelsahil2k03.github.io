# Roadmap

Active programme lines and open findings live in `docs/PENDING_TASKS.md`; resolved choices live in `docs/DECISIONS.md`.

## Milestones

- **M1 Truth & Agent Harness (`2026-10-26`):** Claims ledger, public-safety checks, agent guard hooks, role ladder, and Word résumé (`R-01`) shipped locally.
- **M2 Evidence Redesign & Release (`2026-11-24`, `main` `7c0dce9`):** Option C visual system (`DESIGN.md`), 10 footnoted `KEY_FIGURES`, 10 `SystemFigure` diagrams, one-page `public/resume.pdf` rebuilt, Lighthouse mobile `53 → 85` and accessibility `100`.
- **M3 Harness Alignment, Assets & UI Polish (`2026-12-20`, released):** Harness, public-safe visuals, recognition photos, CI/Pages hygiene, and the Case studies header label released on `main` (`1091c62`). Remaining: profile README (`F-03`), production screenshots (`B1`).
- **M4 Stack Upgrade (`F-11`, planned):** Dedicated branch upgrade of Next.js, React, and Tailwind CSS with full visual and build gates.

## History (newest first; full pre-2026-12 log in `docs/HISTORY.md`)

- **2026-12-20** — Released M3 on `main` (`1718743`): harness, diagrams, public-repo screenshots, LinkedIn recognition photos, Node 24 actions. Live checks passed. Pages source switched to GitHub Actions only (`H-04`). Header label Case studies released as `1091c62`.
- **2026-11-24** — Released Evidence redesign (`7c0dce9` on `main`): 10 case-study figures, 10 footnoted key claims, one-page LaTeX PDF, mobile Lighthouse `85`, accessibility `100`, LCP `3.0 s` live (`docs/HISTORY.md`).
- **2026-11-23** — Chose Evidence visual direction (`D-13`), captured profile sources (`PROFILE_SOURCES.md`), hid 3D avatar (`D-11`), removed 5.4 MB of dead assets (`C14`), consolidated docs (`H-03`).
- **2026-10-26** — Completed evidence audit, claims ledger, public-safety checks, and `nextprompt.md` working brief (`docs/HISTORY.md`).
