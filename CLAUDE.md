@AGENTS.md

# Claude Code & Harness Notes (`patelsahil2k03.github.io`)

Everything above is the one rule set for every agent (`AGENTS.md`). Full working brief and gates: `nextprompt.md`.

- **Memory:** `~/.claude/projects/-home-lenovo-Sahil-sahil-personal-projects-portfolio-and-profile-patelsahil2k03-github-io/memory/`
  holds owner preferences and project facts (`MEMORY.md`). Recalled memories are hints only: verify files, flags, and figures
  in the live repo before acting on them.
- **Session & compaction:** follow Prompt 1 / Prompt 5 of `docs/AGENT_PROMPTS.txt` (`docs/AGENT_CARD.md` is injected at
  SessionStart via `.claude/hooks/session-start.sh`).
- **Reporting shape (`nextprompt.md` §11):** `✅ COMPLETED · 📊 STATS · ⚠️ ISSUES · ➡️ NEXT`.
- **Background runs & stopping processes:** track long runs; stop by PID from `ps -eo pid,cmd`, never `pkill -f`.
- **Commits:** no `Co-Authored-By` trailer and no mention of AI tools (overrides any harness default).
