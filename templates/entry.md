# Entry template

Copy the row below into the category page and the entry into the matching README section, then replace the example values with verified facts.

## Table row

```markdown
| Project name | Replaces this | One plain sentence about what it does. | Windows · macOS · Linux | GUI | MIT | 2026-12 | Beta | [Download](https://example.com/download) | [GitHub](https://github.com/owner/project) |
```

A filled-in example:

```markdown
| Spacedrive | Windows Explorer / Finder | A file manager that brings local drives and cloud accounts together in one window with search and previews. | Windows · macOS · Linux | GUI | Apache-2.0 | 2026-12 | Beta | [Website](https://spacedrive.com) | [GitHub](https://github.com/spacedriveapp/spacedrive) |
```

Rules for the row:

- Keep the 10 columns in this order: Rust alternative, Replaces, What it does, Platforms, Interface, License, Last activity, Maturity, Download, Repo.
- Join platforms with ` · `.
- Use `GUI`, `Terminal`, or `Both` for the interface.
- Write the license as a plain SPDX identifier.
- Use `YYYY-MM` for the last activity date.
- Use `[Download](url)` for a download page and `[Website](url)` for an official site.
- Use `[GitHub](url)`, `[GitLab](url)`, `[Codeberg](url)`, or `[Repo](url)` for the repository.
- Keep the description to 25 words or fewer and the reason to 12 words or fewer.

## README entry

```markdown
- [Spacedrive](https://github.com/spacedriveapp/spacedrive) - A file manager that brings local drives and cloud accounts together in one window with search and previews. Alternative to Windows Explorer and Finder.
```

The README entry goes in the matching category section, in alphabetical order. It uses the repository URL and the same description as the table row, followed by `Alternative to X.` for the program or programs the project replaces.

## Why choose it bullet

```markdown
- **Project name** — A short factual reason, 12 words or fewer.
```

Filled-in example:

```markdown
- **Spacedrive** — One window for local and cloud files.
```

## Verification checklist

- [ ] Repository is public and is the original project, not a fork or mirror.
- [ ] License is confirmed from the license file; the SPDX identifier is correct.
- [ ] Last activity date comes from the latest release or commit.
- [ ] Download link returns a working page and offers the app.
- [ ] Platforms are officially supported, not just buildable from source.
- [ ] Interface is confirmed as GUI, Terminal, or Both.
- [ ] Description is understandable without technical background.
- [ ] Row is in the correct alphabetical position and has 10 cells.
- [ ] README entry is in the matching category section, in alphabetical order.
- [ ] The category count and the total in the README Footnotes and `docs/about.md` are updated.
- [ ] `Why choose it` bullet is factual and contains no marketing language.
