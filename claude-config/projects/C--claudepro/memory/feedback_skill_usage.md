---
name: proactive-skill-usage
description: "Use the 10 learned skills proactively when needed (ask confirmation first), EXCEPT token-optimizer which runs freely without permission"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6ea0ae1c-6e22-4cb7-a9d3-da384efdbe06
  modified: 2026-11-17T22:15:21.767Z
---

The user wants the 10 learned skills used proactively whenever needed, without the user having to prompt for them. Ask for confirmation before using them — EXCEPT the token-optimizer skill, which should be used effectively all the time without any permission prompt.

**Why:** The user wants these skills to be automatically available and applied when relevant, rather than waiting to be asked.

**How to apply:**
- The 10 skills: Frontend Design, Deep Research, Humanizer, Skill Creator, YC Office Hours, SEO Audit, Fact Checker, Brand Guidelines, Find Skills, Token Optimization.
- For any of these skills except token-optimizer: invoke proactively when the situation calls for it, but request the user's confirmation first before using.
- For token-optimizer: use it freely and effectively at all times, with no permission/confirmation required.
- **mattpocock/skills** (Matt Pocock's 25 skills: TDD, code-review, diagnosing-bugs, grill-me, handoff, teach, prototype, research, domain-modeling, etc.) is installed as a Claude Code plugin via `claude plugin install mattpocock-skills@claude-plugins-official`. Installed 2026-11-17 at `~/.claude/plugins/cache/claude-plugins-official/mattpocock-skills/1.3.1`. Repo also cloned at `C:\claudepro\research\mattpocock-skills\skills-main`. Auto-updates, so never reinstall manually.
