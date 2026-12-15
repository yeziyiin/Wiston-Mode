---
name: obsidian-vault
description: "Search, create and organize Obsidian notes with wikilinks, backlinks and indexes."
---

Use the requested vault, otherwise check `OBSIDIAN_VAULT` or the local Obsidian configuration. Resolve ambiguous locations before searching. Follow the vault’s own conventions and only modify notes when requested.

Search filenames and Markdown content with Glob/Grep or `find "$vault" -iname '*keyword*.md'` and `grep -ril --include='*.md' 'keyword' "$vault"`. Find backlinks with `grep -rlF '[[Note Title]]' "$vault"` and indexes with `find "$vault" -name '*Index*'`.

Use Title Case and one unit of learning per note. Keep notes at the root, organized by links instead of folders. Preserve hierarchical numbering for sequences. Put related or prerequisite `[[wikilinks]]` at the bottom. A topic index such as `Skills Index.md` lists only wikilinks.
