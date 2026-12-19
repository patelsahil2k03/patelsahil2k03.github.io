# H-04 — Pages deploys from the branch and from Actions; the actions run on a deprecated Node

| Priority | Status | Area | Owner | Opened | Updated |
|---|---|---|---|---|---|
| P2 | Done 2026-12-20: Node 24 actions released on `main`; Pages `build_type` switched to `workflow` | ci | Sahil (setting); agent (workflows) | 2026-11-24 | 2026-12-20 |

## Finding

GitHub Pages is set to build from the `main` branch (`build_type: legacy`), so every push to `main` runs two deploys: GitHub's
branch build ("pages build and deployment") and the project's Next.js workflow. The Next.js deploy has always finished last and
won (release 2026-11-24: branch build 20:22:45, Next.js deploy 20:23:20), but a slow Actions run could leave the raw branch
build live. Separately, GitHub warns that `actions/checkout@v4`, `actions/setup-node@v4` and `actions/setup-python@v5` target the
deprecated Node 20 runtime.

## Evidence

`gh api repos/<owner>/<repo>/pages` returns `build_type: legacy, source: main /`; both workflows ran on every `main` push since
2026-08-22. CI log of run 45258237547 carries the Node 20 deprecation notice.

## Done so far

**2026-12-20:** Verified live `action.yml` `using: node24` (or `composite`) for the latest releases and bumped `.github/workflows/ci.yml` and `.github/workflows/portfolio.yml` on `dev` to `actions/checkout@v7`, `actions/setup-node@v7`, `actions/setup-python@v7`, `actions/cache@v6`, `actions/configure-pages@v6`, `actions/upload-pages-artifact@v5`, and `actions/deploy-pages@v5`. Confirmed `gh api repos/patelsahil2k03/patelsahil2k03.github.io/pages` still returns `build_type: legacy`.

**2026-12-20 (release):** Merged `dev` to `main` as `1718743`. Next.js deploy run 50546822452 finished after the branch build and won. Live checks: `/`, `/case-studies/`, one case-study page, `sitemap.xml`, `robots.txt`, `resume.pdf`, and the AI Catalyst photo all returned 200; recognition images decoded on the live homepage. Then switched Pages to `build_type: workflow`.

## Next action

None. Watch the next `main` push to confirm only the Next.js workflow deploys.

## Done when

Only the Next.js workflow deploys `main`, and CI runs without the deprecation notice.
