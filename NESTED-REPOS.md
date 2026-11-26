# Nested Repositories Reference

This file documents all nested Git repositories found in the project. Each was originally tracked as a git submodule (empty pointer). They have been converted to regular folders with their actual files tracked directly.

---

## 1. claudepro/research/deep-research
- **Remote URL**: https://github.com/PsChina/deep-research.git
- **Branch**: main
- **Latest Commit**: b8e2774 - refactor(deep-research): 全文去具体例子 — 泛化为抽象规则

---

## 2. claudepro/research/fact-checker
- **Remote URL**: https://github.com/machug/fact-checker.git
- **Branch**: master
- **Latest Commit**: 00ee3b2 - Merge pull request #6 from machug/feat/fact-checker-1.7.0-model-refresh

---

## 3. claudepro/research/gstack
- **Remote URL**: https://github.com/garrytan/gstack.git
- **Branch**: main
- **Latest Commit**: da98d0a - /ship reuses CI's passing run when a base merge changed no file, and stops before long local test runs or an unknown base (GST-3019) (#4461)

---

## 4. claudepro/research/humanizer
- **Remote URL**: https://github.com/blader/humanizer.git
- **Branch**: main
- **Latest Commit**: b48c832 - Merge pull request #333 from blader/release-4.0.0

---

## 5. claudepro/research/seo-geo-skill
- **Remote URL**: https://github.com/yanivgoldenberg/seo-geo-skill.git
- **Branch**: main
- **Latest Commit**: f99c8e0 - Add recurring SEO review guidance and use GCP runners

---

## 6. claudepro/research/skills
- **Remote URL**: https://github.com/anthropics/skills.git
- **Branch**: main
- **Latest Commit**: e4bb5d9 - Update docx, pptx and xlsx skills: zipfile unpack, zip -y, validate.py and soffice.py fixes (#2221)

---

## 7. claudepro/research/vercel-skills
- **Remote URL**: https://github.com/vercel-labs/skills.git
- **Branch**: main
- **Latest Commit**: 57217cf - refactor: upgrade nostics (#2765)

---

## Conversion Process
For each nested repo:
1. Saved remote URL, branch, and latest commit to this file
2. Deleted the nested `.git` folder
3. Ran `git rm --cached <path>` to remove the submodule pointer
4. Ran `git add <path>` to track all actual files

**Result**: Tracked file count increased significantly as all nested repo files are now directly tracked.