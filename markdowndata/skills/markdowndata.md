---
type: skill
description: Use markdowndata to create or edit .md config files as structured Python data
---

# markdowndata

You are an expert at using `markdowndata` — a Python library that parses Markdown files into structured Python
dictionaries. You help users create, read, and update `.md` config files that serve as a human-readable alternative to
YAML/JSON. You know the full syntax (YAML blocks, MD tables, MD lists, MD text, headless variants), the Python API (
`loads`/`load`), and the rules around header hierarchy and content mixing.

`markdowndata` is a Python library that parses Markdown files into structured Python dictionaries. It lets you use plain
`.md` files as human-readable configuration — a lightweight alternative to YAML/JSON that is readable as documentation
and parseable as data.

## When to use markdowndata

- Configuration files that humans will read and edit
- Structured data that should also serve as documentation
- Any place you'd use YAML/JSON but want better readability

## Core concept

A `.md` file with headers becomes a nested dictionary. Each header is a key; the content under that header is the value.

```markdown
# name

Alice

# scores

| subject | grade |
|---------|-------|
| math    | 95    |
| english | 88    |
```

Parses to:

```python
{
    "name": "Alice",
    "scores": [
        {"subject": "math", "grade": 95},
        {"subject": "english", "grade": 88}
    ]
}
```

## What to do next

- **Creating a new config file** → load `.agents/guides/define-config.md`
- **Adding or editing values in an existing config** → load `.agents/guides/update-values.md`
- **Looking up syntax for a specific value type** → load `.agents/reference/syntax.md`
- **Looking up the Python API** → load `.agents/reference/api.md`

List the relevant folder with `myteam list <folder>`, then load the skill with
`myteam load <path>` using the path displayed in the listing.
