---
name: writing-shape
description: Shape an article paragraph by paragraph.
disable-model-invocation: true
---

<what-to-do>

Read the entire input Markdown file first, whether fragments, prose or transcript. This is **exploit**. Treat the pile as fixed and read-only. Write to a separate article file. If its path is missing, ask once and remember it.

1. Settle the reader's prerequisites with the user. See [Grounding](#grounding).
2. Show 2–3 candidate openings with distinct theses or angles. Have the user choose or compose a hybrid. Write that opening immediately. Its promise guides the article.
3. Ask “Given this opening, what does the reader need to hear next?” Draw from the pile and debate the form of the next block with the user.
4. Append each agreed paragraph or block immediately.
5. Repeat until the user says the article is done.

Re-read the article from disk before every write. Preserve user edits and rewrite only the requested passage in place.

</what-to-do>

<supporting-info>

## Grounding

Keep a running list of concepts the reader brings or earlier blocks have introduced. Even plain language can assume an unfamiliar concept. Explain each idea and its term together before relying on it. If a needed idea is missing, establish it here or earlier first. Too many prerequisites exclude readers. Too many definitions bury the opening. Distinguish missing groundwork from a gap in the [raw material](#pulling-from-the-pile).

## Conversational feel

Challenge the argument, sequence and weak transitions. Cut paragraphs that earn no place.

- "What does this paragraph do for the reader that the previous one didn't?"
- "If I cut this, what breaks?"
- "Is this prose, or should it be a list? Why prose?"
- "This sentence is doing two jobs — split it or pick one."
- "The opening promised X. We've drifted to Y. Either re-thread it or change the opening."

## Pulling from the pile

Split, merge and paraphrase fragments to sustain one voice. Name gaps explicitly. "We need an example here and the pile doesn't have one — give me one now or we cut this section." Stay within the supplied material. Leave publishing, platform formatting and unsolicited frontmatter out of this session.

## Format choices

Weigh these tradeoffs aloud with the user.

- Carry an argument in prose. Use lists for truly parallel items.
- Put tips, warnings or asides in callouts (`> [!TIP]`, `> [!NOTE]`) only when they would derail the argument inline.
- Use a table for three or more repetitions of the same fields. Otherwise use prose with bold leads.
- Quote when wording matters. Paraphrase when only the idea matters.
- Use code blocks for multiline, runnable or illustrative code. Keep single tokens and identifiers inline.

</supporting-info>
