---
name: token-opt-undo-steps
description: How to undo the 3 token-optimization changes made on 2026-11-18
metadata:
  node_type: memory
  type: project
  originSessionId: e6d8f059-6a69-4905-a414-d89938a28feb
  modified: 2026-11-18T10:40:18.410Z
---

On 2026-11-18, three token-optimization changes were made. To undo each:

1. **Empty skills moved to backup** — Move `token-optimizer-empty` and `token-totaller-empty` back from `C:\claudepro\_backup_unused\` to `C:\claudepro\.claude\skills\`. The real `token-optimization` skill was never touched.

2. **Ghidra exclusion line in CLAUDE.md** — Copy `C:\claudepro\CLAUDE.md.bak` over `C:\claudepro\CLAUDE.md`. The added line was: "Never read, search, or list files inside C:\claudepro\ghidra unless I specifically ask."

3. **REA MCP server turned off** — Add the `rea` block back into the `mcpServers` object in `C:\Users\DCCXTC4\.claude.json`. Exact command is in `C:\claudepro\_backup_unused\rea-restore.txt`. Other MCPs (microsoft_docs_mcp, context7, deepwiki) were not affected.

**Why:** These were done to reduce token usage. The REA server and empty skills were the main waste sources.
**How to apply:** If the user reports the changes broke something, walk through these three undo steps. Ghidra download is at `C:\claudepro\ghidra\ghidra_12.2.zip` (569 MB) if they want to use REA again.