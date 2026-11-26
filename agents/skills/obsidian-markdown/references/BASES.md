# Native Bases

Bases is a core Obsidian feature for viewing and editing note properties. The source data remains in Markdown/YAML; a `.base` file stores view configuration. Use it for requested overviews without introducing Dataview or a separate database. Ordinary notes and navigation should remain understandable without the view.

## Authoring

Inspect the vault's existing fields, property types, folders and Base files first. A Base must be valid YAML using Bases filters and expressions, not Dataview syntax. Choose filters that exclude templates and configuration notes when they are not intended records. Missing properties can appear as empty cells; do not infer values just to fill a view.

This minimal example is illustrative: adapt the filter and columns to the existing vault rather than requiring new fields or a folder named `templates`.

```yaml
filters:
  and:
    - 'file.ext == "md"'
    - '!file.inFolder("templates")'
views:
  - type: table
    name: Notes
    order:
      - file.name
      - note.status
      - note.updated
```

Global filters apply to all views; each view can add its own `filters`. Columns use `views[].order`, not a `columns` key. Quote expressions beginning with `!` so YAML does not treat them as tags; a `not:` filter object is another supported form.

`file.inFolder("notes")` includes subfolders. `file.hasTag("project")` includes frontmatter and inline tags, including nested tags such as `project/research`. Account for those semantics when checking which files should appear.

Embed a Base with its extension: `![[Overview.base]]`, or choose a view with `![[Overview.base#Notes]]`. In shared repository docs, a normal relative link such as `[Overview](Overview.base)` preserves the existing Markdown convention.

## Verification

Parse the YAML and inspect the documented keys and expressions. Check included/excluded files against actual metadata and relevant inline tags. Check referenced files, fields and embedded view names. This establishes source consistency, not successful Obsidian evaluation or rendering; disclose any app verification gap.

## Official references

- [Introduction](https://obsidian.md/help/bases)
- [Syntax](https://obsidian.md/help/bases/syntax)
- [Functions and filter semantics](https://obsidian.md/help/bases/functions)
- [Creating and embedding a Base](https://obsidian.md/help/bases/create-base)
