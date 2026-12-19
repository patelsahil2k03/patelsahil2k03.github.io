# AGENTS.md — patelsahil2k03.github.io (Sahil Patel portfolio)

> One rule set for every AI agent in this repo (Claude Code, Antigravity, Cursor, Codex, Gemini CLI). `CLAUDE.md` imports
> this file and `.cursor/rules/patelsahil2k03.mdc` points to it, so nothing is written twice. Working brief: `nextprompt.md`
> (§0–§14). Global preferences: `/home/lenovo/Sahil/agent-harness/GLOBAL_PREFERENCES.md`. Universal rules:
> `ai_guidelines/UNIVERSAL_AI_RULES.md`, `UNIVERSAL_GIT_RULES.md`, `UNIVERSAL_CLEANUP_REORGANIZATION_RULES.md` (master copies
> in `/home/lenovo/Sahil/agent-harness/`). Session prompts: `docs/AGENT_PROMPTS.txt` (and `docs/SESSION_START_PROMPTS.md`).
> Open work: `docs/PENDING_TASKS.md` (the only task list). Health check: `python3 scripts/doctor.py`.

**This repository is PUBLIC.** Read `nextprompt.md` §3 before writing any file.

**`.cursor/skills/` is the one home of the project skills for EVERY harness; the folder name is historical, not Cursor-only.**
Claude Code reads the same skills through `.claude/skills/` and Antigravity through `.agents/skills/` (relative links to
that one copy, tracked in git). Never copy a skill into either.

## What this repo is

Next.js 14 (App Router, static export) portfolio for Sahil Patel, deployed from `main` to GitHub Pages at
`https://patelsahil2k03.github.io`, with companion résumé sources and an evidence-backed claims ledger. Hiring managers,
technical recruiters, and engineers use it to evaluate production AI/ML and full-stack delivery in one minute and inspect
traceable sources on demand. It must never publish client names, internal repository/project names, credential locations,
private metrics, or unverified claims.

| System | Entry point | Status | One-line purpose |
|---|---|---|---|
| Static portfolio site | `src/app/page.tsx`, `src/app/case-studies/**` | Live | Evidence-design homepage, case-study index, 10 case-study articles, 404, sitemap |
| Content & claims ledger | `src/data/*.ts`, `docs/CLAIMS_LEDGER.md` | Live | Single source of truth for copy, figures, grain, sources, and footnotes |
| Published LaTeX résumé | `resume/main.tex` → `public/resume.pdf` | Live | One-page public PDF rebuilt in a TeX Live container |
| Employer-format Word résumé | `resume/*.docx` (git-ignored) | Local | Private Digiflux-template résumé, never committed |
| Checks & agent guard | `scripts/doctor.py`, `tools/checks/`, `tools/agent-guard/` | Live | Claims coverage, public-safety scanner, content inventory, link check, hooks |
| 3D avatar companion | `src/components/avatar/`, `src/lib/avatarConfig.ts` | Paused | Kept behind `AVATAR_ENABLED = false` and unimported (`U-02`, `D-11`) |

## Which agent are you? (read the row, then only the files it names)

| You were asked to | Start here |
|---|---|
| Change facts, wording, case studies, achievements, skills, stats; verify a claim | `docs/AGENT_PROMPTS.txt` (Prompt 1), `nextprompt.md` §5–§6, `.cursor/skills/portfolio-content/SKILL.md`, `docs/CLAIMS_LEDGER.md` |
| Change layout, sections, styling, motion, accessibility, performance; review the UI | `docs/AGENT_PROMPTS.txt` (Prompt 1), `nextprompt.md` §7, `.cursor/skills/portfolio-ui-review/SKILL.md`, `PRODUCT.md`, `DESIGN.md`, `docs/design/DESIGN_DIRECTION.md` |
| Edit the LaTeX or Word résumé, or the GitHub profile README | `docs/AGENT_PROMPTS.txt` (Prompt 1), `nextprompt.md` §5–§6, `.cursor/skills/portfolio-resume/SKILL.md` |
| Build, check links, prepare `dev` → `main`, deploy | `docs/AGENT_PROMPTS.txt` (Prompt 1), `nextprompt.md` §8–§9, `.cursor/skills/portfolio-release/SKILL.md`, `docs/DEPLOYMENT.md` |
| Run an audit pass, harness upgrade, or cross-area work | `docs/AGENT_PROMPTS.txt` (Prompt 1), `nextprompt.md` §10–§11 |
| Clean up / reorganise | `ai_guidelines/UNIVERSAL_CLEANUP_REORGANIZATION_RULES.md` (inventory → propose → approve → execute) |

## Owner's standing rules (non-negotiable)

1. **Public repo confidentiality (`nextprompt.md` §3).** Never write a client name, internal project/repo name, credential
   file name/location, or private metric into any tracked file. Use industry descriptors; private evidence goes in
   `docs/private/` (git-ignored). `tools/checks/check_public_safe.py` and the write hook enforce this.
2. **Approval gate.** Propose and wait for an explicit yes before: `git commit`, `git push` (`main` deploys live — its own
   yes every time), deletions, dependency or config/hook changes, starting a server (check ports and open terminals first),
   or any write to an external account.
3. **Truth & evidence (`nextprompt.md` §6).** Every figure has a ledger row (grain, source, status) in `docs/CLAIMS_LEDGER.md`
   before it appears on a page; only `KEY_FIGURES` in `src/data/claims.ts` are footnoted. Role wording follows the
   git-authorship ladder (neither inflated nor undersold). Publications follow the publisher's Crossref/DOI record.
4. **Skills & design workflow.** Load matching skills (`impeccable`, `design-taste-frontend`, `web-design-guidelines`,
   `vercel-react-best-practices`, `emil-design-eng`, `portfolio-*`) before writing; verify rendered UI at desktop (1440)
   and phone (375) widths in light and dark modes (`nextprompt.md` §7).
5. **Read whole files before editing**; read the whole flow (data, components, checks, docs) before changing it.
6. **Deletion & credentials.** `gio trash` only, never `rm -rf`. Never open credential files (cloud key CSVs, credential text
   files, `*.pem`, `.env*`).
7. **Hidden features stay unimported (`nextprompt.md` §12 trap 16).** When `AVATAR_ENABLED = false`, keep avatar components
   out of route imports so zero three.js bytes ship.
8. **Docs single source of truth.** One finding per file in `docs/findings/`; index in `docs/PENDING_TASKS.md` via
   `build_pending_index.py`; no session-note files; sync affected docs (`ROADMAP.md`, `PROJECT_STATUS.md`, `OWNER_INPUTS.md`,
   findings, `README.md`) at close-out.
9. **Commits & Git remote.** Daily work on `dev`; Conventional Commits; stage files by name; **no `Co-Authored-By` or other
   trailer and no mention of AI tools** (use `git commit-tree` + `git update-ref` in Cursor per `UNIVERSAL_GIT_RULES.md` §14).
   Push via the `github.com-patelsahil` SSH host alias (default `github.com` maps to a different account).

## Facts an agent keeps getting wrong

- **SDE II client engagement (2026-11-23, `DECISIONS.md` D-8 & `C12`):** Since Nov 2025 alongside Associate Software Engineer
  at Digiflux; describe the client only as `"a creator-commerce marketplace platform"` and location as `"Remote"` (no city/country).
- **2022 internships overlap is real (2026-11-19 LinkedIn capture, `F-21`, `F-06`):** L&T Power ML intern May–Jun 2022 and
  Motorola Solutions web development intern May–Dec 2022 legitimately overlap; do not "fix" or hide it.
- **AWS Cloud Practitioner (2026-10-26, `F-18`):** University-delivered CHARUSAT / AWS Academy course with a university exam,
  not the AWS certification exam.
- **Awards & hackathons (`CLAIMS_LEDGER.md`):** Team Star Award is **March 2025** (not 2024); AI Catalyst 2026 is **March 2026**;
  AI-Manthan is **October 2025** (`70+` **proposals**, not teams); Odoo 2026 finalist (`857` / `20,000+` teams).
- **Published marketplace grain (`D-1`, `F-01`):** `500K+` unique products across `85+` marketplace storefronts, `6` vector indexes.
- **Football wording (`C4`, `F-23`):** Played for CHARUSAT at the West Zone Inter-University tournament (2022, 2023); never `"national"`.
- **Contact (`C2`, `U-10`):** Public site is email-only (`patelsahil2k03@gmail.com`); phone number stays off the site.

## Quick reference

```bash
python3 scripts/doctor.py                      # offline health check (read-only)
npx tsc --noEmit && npm run lint               # types + ESLint
npm run build                                  # static export to out/ (Node 22)
node tools/checks/content_inventory.mjs        # after build: 0 rendered data strings lost
python3 tools/checks/check_links.py            # after build, before release: 0 broken links
```

**When in doubt: Stop → Ask → Wait → Proceed with confidence.**
