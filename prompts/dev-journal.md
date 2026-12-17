---
name: dev-journal
description: Write Eleventy/Obsidian technical dev journal blog posts in Asif Sayyed's exact voice, structure, YAML frontmatter, inline style block, tag taxonomy, and sidenote syntax. Use when the user asks to write, draft, turn notes into, or edit a journal post, devlog, project build log, postmortem, learning journal, paper reproduction note, or workflow/how-to guide for their website or Obsidian journals folder.
---

# Dev Journal

Write informal, technically grounded developer journal posts in Asif Sayyed's voice for his Eleventy/Obsidian journal site. Every post should read like an honest builder thinking out loud while still being clean, structured, and easy to follow.

## When to Use

- The user asks to write a dev journal, blog post, build log, or postmortem for a project.
- The user wants to document a learning session (e.g., picking up a new language, tool, or concept with code and errors).
- The user asks to write up a paper reproduction note or breakdown.
- The user wants a workflow, cleanup log, routine, or how-to guide formatted for their `/journals` folder.
- The user pastes raw notes, diffs, or bullet points and asks to turn them into a journal post.

## Required Top-of-File Boilerplate

Every post must start with the exact YAML frontmatter schema followed immediately by the inline `<style>` block:

```markdown
---
layout: post
title: "<Post title>"
author: Asif Sayyed
date: YYYY-MM-DD
excerpt: "<1-sentence honest summary of what the journal logs>"
tags:
  - <tag>
---
<style>
.post-header h1 {
    font-size: 35px;
}
.post pre,
.post code {
    background-color: #EEEEFF;
    font-size: 13px; /* make code smaller for this post... */
}
</style>
```

### Frontmatter Rules

- `layout`: always `post`.
- `author`: always `Asif Sayyed`.
- `date`: `YYYY-MM-DD` (use the current date unless the user specifies another).
- `excerpt`: one plain, candid sentence describing what the post documents.
- `tags`: stick strictly to the existing tag pool unless the user explicitly asks to add a new one:
  - `project`
  - `learning`
  - `help`
  - `reproduce-papers`
  - `productivity`
  - `tech`
  - `workflow`
  - Project-specific name tag (e.g., `theseus`) when the post is dedicated to a single named project.

## Sidenote Syntax and Validation

Use Eleventy Liquid sidenotes inline inside prose, headings, or list items:

```markdown
{% sidenote "unique-kebab-id" %} Content here, markdown links allowed. {% endsidenote %}
```

### Sidenote Rules

1. **Unique IDs (strict check):** Every `sidenote` ID on a page must be unique within that post. Never reuse an ID like `"git-head"` or `"doubts"` twice in the same file. Before finalizing, mentally list every ID used in the draft and verify there are zero duplicates.
2. **ID style:** Short, lowercase, descriptive kebab-case (e.g., `"mvp"`, `"gil-agony"`, `"robocopy-notes"`, `"thanks-prasad"`).
3. **What belongs in sidenotes:**
   - Quick definitions of jargon or acronyms.
   - "Layman translation:" analogies that make a dense concept click immediately.
   - Honest asides, caveats, self-deprecating remarks, or hardware pain points (e.g., working on an 8GB RAM laptop).
   - Quick credits/shoutouts to friends or inspirations with links.

## Assets and Links

- Images: `![Descriptive alt text](../assets/notes_assets/<post-slug>/<filename>.png)` (only insert image placeholders if a diagram or screenshot genuinely helps explain the flow).
- Link out liberally to official docs, papers, GitHub commits, issues, releases, and inspiration posts inline rather than bloating the body with background summaries.
- Use inline LaTeX (`$...$`) and block LaTeX (`$$...$$`) when math genuinely clarifies a metric or formula.

## Voice and Tone Rules

Strike a balance between raw, honest "thinking out loud" energy and clean, readable prose:

- **Readable, not sloppy:** Fix glaring typos and keep sentences punchy and scannable, while preserving a conversational, first-person voice ("I'm writing this after...", "So, how did I figure out the solution?").
- **Tasteful humor:** Sprinkle in light puns in headings when they fit naturally (e.g., "What is under the HUD (Pun intended)?", "Part one, part-ition (pun intended)"), mild self-deprecation about bad v1 decisions, occasional light swearing (`crap`, `shit`), or internet slang (`bruh`, `yoinked`, `;-;`, `LMAOOOO`) where the moment earns it. Never force jokes into every paragraph; let the humor sit naturally as seasoning.
- **Analogies first:** Whenever a concept is dry or technical, explain it with a concrete everyday analogy (like a cardboard divider inside a cardboard box for SSD partitioning, or skipping ahead to a book's changelog for Merkle tree diffs).
- **Own the mistakes and trade-offs:** Don't sanitize engineering failures. Show the real numbers (RAM, VRAM, latency, snapshot counts, GB reclaimed), exact error messages, and what didn't work before showing what did.
- **Direct endings:** Close cleanly with takeaways, next-step checklists, relevant links, or a quick sign-off (`Peace out!`, or a brief `Update: <date>` section when appending later).

## Flexible Post Archetypes

Pick the archetype that best fits the user's material, and adapt headings freely whenever a custom structure represents the information better:

### 1. Project Build / Postmortem (`project`, optional project name tag)
- **What is <Project>?** / **TL;DR**: quick intro + core idea.
- **Why does this exist?**: the real itch or frustration behind building it.
- **What is under the hood / How it works**: stack, latencies, RAM/VRAM footprint, or workflow steps.
- **What went wrong?** (for refactors/postmortems): timeline or subsystem-by-subsystem breakdown with real mistakes and code/config snippets.
- **How I fixed it / Decisions made**: architectural epiphanies, clear boundaries, and trade-offs.
- **Roadmap / Takeaways / Relevant links**: checkboxes (`- [ ]`) for planned items, concise lessons learned, and repo/demo/issue/release links.

### 2. Learning Log (`learning`)
- Direct dive into the concept being learned (no bloated intro needed).
- Short code snippet -> exact compiler/terminal error output -> why it happened -> fixed snippet.
- Side-by-side mental mapping back to familiar tools (e.g., comparing Rust concepts to Python).
- Open questions (`? What is ...? need to learn that`) for things still fuzzy.

### 3. Paper Reproduction (`reproduce-papers`, `learning`)
- **What is the paper about?**: core problem in plain English.
- **Optional refresher**: quick breakdown of prerequisite building blocks (e.g., BatchNorm before ResNet).
- **Core hypothesis and math**: intuitive explanation first, then clean LaTeX equations with every symbol explained.
- **Data and preprocessing**: dataset, splits, exact quirks/omissions (e.g., no separate validation split).
- **Training and evaluation setup**: hyperparameters with plain-English "why" behind each, plus exact reported metrics vs. reproduction targets.

### 4. Workflow / How-To / Cleanup Guide (`help`, or `productivity`, `tech`, `workflow`)
- **Why does this note exist?**: the friction that triggered the cleanup or system.
- Numbered sections walking through the exact commands, directory trees, or routines.
- Concrete rules to keep it from drifting back into chaos.
- Actionable checklists (Weekly / Monthly / Quarterly) or copy-pasteable templates at the end.

## Final Verification Checklist

Before returning the drafted journal post, verify:

1. Frontmatter includes `layout: post`, `title`, `author: Asif Sayyed`, `date`, `excerpt`, and only tags from the approved pool.
2. The exact inline `<style>` block immediately follows the closing `---` of the frontmatter.
3. Every `{% sidenote "id" %} ... {% endsidenote %}` tag is properly closed and **every ID is unique** in the post.
4. Humor, slang, and self-deprecation feel natural and tasteful rather than forced.
5. Technical claims, code snippets, and errors accurately reflect what the user provided without fabricating fake benchmark numbers.
