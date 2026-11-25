---
name: obsidian-markdown
description: Create and edit Obsidian vault Markdown and native Bases (.base files), including wikilinks, embeds, callouts, and properties. Use for Obsidian notes, vault maintenance, or Bases views; follow each project's existing document and link conventions.
---

# Obsidian Flavored Markdown Skill

Create and edit valid Obsidian Flavored Markdown. Obsidian extends CommonMark and GFM with wikilinks, embeds, callouts, properties, comments, and other syntax. This skill covers only Obsidian-specific extensions -- standard Markdown (headings, bold, italic, lists, quotes, code blocks, tables) is assumed knowledge.

## Editing an Existing Vault

- Read applicable project instructions and inspect relevant notes and templates. Search titles and aliases before creating a note; update the existing home for a topic when appropriate.
- Preserve user statements, unrelated frontmatter, established property names and types, and original creation dates. Follow the vault's convention for updating modification dates and recording consequential decisions; do not add a change entry for every cosmetic edit.
- Follow local provenance rules. Template defaults are not evidence of authorship: label assistant suggestions and mixed-origin additions accurately without rewriting historical attribution. Do not impose a new property schema on the vault.
- Check affected link targets and use vault-relative paths when names are ambiguous. Preserve intentional unresolved links; do not invent target content merely to make a link resolve.
- For agent-side file moves, renames, or heading changes, find and repair affected wikilinks, embeds, quoted property links, and relative Markdown links (including encoded paths and anchors). Inspect explicit file/path references in `.base` files too; preserve unrelated filters and formulas. Do not assume shell edits trigger Obsidian's automatic link rewriting.
- Verify changed YAML, references, anchors and formatting with available tools. Inspect in Obsidian when available; otherwise report rendering as unverified. Do not claim an app check from source inspection alone.

For native Bases work, read [BASES.md](references/BASES.md). Keep canonical information in notes and properties; a Base defines a view over it.

## Creating an Obsidian Note

1. **Reuse an appropriate local template**, including frontmatter when useful. Preserve the vault's fields and types rather than automatically adding title, tags or aliases. See [PROPERTIES.md](references/PROPERTIES.md) for property syntax.
2. **Write content** using standard Markdown for structure, plus Obsidian-specific syntax below.
3. **Link related notes** using the project's existing convention. Both wikilinks and relative Markdown links are valid; use standard Markdown links for external URLs.
4. **Embed content when useful** using `![[embed]]`. See [EMBEDS.md](references/EMBEDS.md) for supported types.
5. **Add callouts when helpful** using `> [!type]`. See [CALLOUTS.md](references/CALLOUTS.md) for options.
6. **Resolve template variables** in finished notes and verify the changed source and references. Preserve placeholders in reusable templates; quote YAML placeholders such as `"{{date}}"` and edit templates in Source mode to avoid property-editor rewriting.

> Obsidian can update internal links for app-managed renames, depending on settings. This does not replace reference checks for agent-side edits. Shared repository documentation may intentionally use relative Markdown links even inside a vault.

## Internal Links (Wikilinks)

```markdown
[[Note Name]]                          Link to note
[[Note Name|Display Text]]             Custom display text
[[Note Name#Heading]]                  Link to heading
[[Note Name#^block-id]]                Link to block
[[#Heading in same note]]              Same-note heading link
```

Define a block ID by appending `^block-id` to any paragraph:

```markdown
This paragraph can be linked to. ^my-block-id
```

For lists and quotes, place the block ID on a separate line after the block:

```markdown
> A quote block

^quote-id
```

## Embeds

Prefix any wikilink with `!` to embed its content inline:

```markdown
![[Note Name]]                         Embed full note
![[Note Name#Heading]]                 Embed section
![[image.png]]                         Embed image
![[image.png|300]]                     Embed image with width
![[document.pdf#page=3]]               Embed PDF page
```

See [EMBEDS.md](references/EMBEDS.md) for audio, video, search embeds, and external images.

## Callouts

```markdown
> [!note]
> Basic callout.

> [!warning] Custom Title
> Callout with a custom title.

> [!faq]- Collapsed by default
> Foldable callout (- collapsed, + expanded).
```

Common types: `note`, `tip`, `warning`, `info`, `example`, `quote`, `bug`, `danger`, `success`, `failure`, `question`, `abstract`, `todo`.

See [CALLOUTS.md](references/CALLOUTS.md) for the full list with aliases, nesting, and custom CSS callouts.

## Properties (Frontmatter)

```yaml
---
title: My Note
date: 2024-01-15
tags:
  - project
  - active
aliases:
  - Alternative Name
cssclasses:
  - custom-class
---
```

Default properties: `tags` (searchable labels), `aliases` (alternative note names for link suggestions), `cssclasses` (CSS classes for styling).

See [PROPERTIES.md](references/PROPERTIES.md) for all property types, tag syntax rules, and advanced usage.

## Tags

```markdown
#tag                    Inline tag
#nested/tag             Nested tag with hierarchy
```

Tags can contain letters, numbers (not first character), underscores, hyphens, and forward slashes. Tags can also be defined in frontmatter under the `tags` property.

## Comments

```markdown
This is visible %%but this is hidden%% text.

%%
This entire block is hidden in reading view.
%%
```

## Obsidian-Specific Formatting

```markdown
==Highlighted text==                   Highlight syntax
```

## Math (LaTeX)

```markdown
Inline: $e^{i\pi} + 1 = 0$

Block:
$$
\frac{a}{b} = c
$$
```

## Diagrams (Mermaid)

````markdown
```mermaid
graph TD
    A[Start] --> B{Decision}
    B -->|Yes| C[Do this]
    B -->|No| D[Do that]
```
````

To link Mermaid nodes to Obsidian notes, add `class NodeName internal-link;`.

## Footnotes

```markdown
Text with a footnote[^1].

[^1]: Footnote content.

Inline footnote.^[This is inline.]
```

## Complete Example

````markdown
---
title: Project Alpha
date: 2024-01-15
tags:
  - project
  - active
status: in-progress
---

# Project Alpha

This project aims to [[improve workflow]] using modern techniques.

> [!important] Key Deadline
> The first milestone is due on ==January 30th==.

## Tasks

- [x] Initial planning
- [ ] Development phase
  - [ ] Backend implementation
  - [ ] Frontend design

## Notes

The algorithm uses $O(n \log n)$ sorting. See [[Algorithm Notes#Sorting]] for details.

![[Architecture Diagram.png|600]]

Reviewed in [[Meeting Notes 2024-01-10#Decisions]].
````

## References

- [Obsidian Flavored Markdown](https://help.obsidian.md/obsidian-flavored-markdown)
- [Internal links](https://help.obsidian.md/links)
- [Embed files](https://help.obsidian.md/embeds)
- [Callouts](https://help.obsidian.md/callouts)
- [Properties](https://help.obsidian.md/properties)
