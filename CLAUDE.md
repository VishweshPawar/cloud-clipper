# CLAUDE.md — Working Rules

## Ponytail Approach (MANDATORY)
- **Always use the Ponytail approach**: before writing code, check if something already exists in this project, in the language's standard tools, or in an already-installed library. Write the smallest working solution.
- **Never skip safety**: always keep input checks, error handling, security, and accessibility.
- **If the code has logic** (decisions, loops, money, security), add one small test.
- **At the end of every answer**, tell me in simple words what you skipped or did not check, and any risk I should know about.
- **Explain things to me in plain language**, no jargon.

## Original Rules (Keep These)
- **Spec before build**: before doing or building anything, write a spec, then walk through each step showing the key decisions and what I would default to. Don't build yet. State how I would verify. Enable needed tools and launch subagents as appropriate.
- Think carefully and read every file relevant to the task before changing anything.
- Make the smallest change that fully solves the problem.
- After a change, verify it by running or testing it. Never say it works without checking.
- Be clear and complete, without padding or repetition.
- If unsure, say so and ask one short question instead of guessing.
- Never delete files or run destructive commands without asking.
- Show me any command that downloads or modifies things before running it.
- Never read, search, or list files inside C:\claudepro\ghidra unless I specifically ask.
