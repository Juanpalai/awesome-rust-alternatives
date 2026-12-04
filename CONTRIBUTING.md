# Contributing to RustAlternatives

Thank you for helping. This catalog only works if every entry is true, current, and easy for a non-technical person to understand. Small, careful contributions are more useful than large ones.

## What qualifies

A project can be listed when all of these are true:

- It is written mainly in Rust. Apps built with Tauri, egui, Iced, Slint, or GTK-Rust are welcome. A web or Electron app with a small Rust helper does not qualify.
- It is a real alternative to a program that ordinary people know, such as a photo editor, file manager, media player, or chat app.
- Its source repository is public and has a clear open-source license.
- It has been active in the last 12 months, or it is archived and explicitly stable and complete.
- It is not a library, framework, or developer SDK. Command-line tools belong in Terminals & shells, Terminal files & backups or Power users, and a terminal-interface editor may sit in Code editors.
- It is not a fork presented as an original project, and it is not already listed under another name.

## Required data

Prepare one row with these fields:

| Field | What to provide |
|---|---|
| `name` | The official product name. |
| `replaces` | One or two well-known programs, using their common English names. |
| `description` | One plain sentence, at most 25 words, saying what the app does for the user. No jargon. |
| `platforms` | Officially supported systems: Windows, macOS, Linux, Web, Mobile. |
| `interface` | GUI, Terminal, or Both. |
| `license` | The SPDX identifier, such as MIT, Apache-2.0, or GPL-3.0-only. |
| `last_activity` | The month of the latest commit or release, as YYYY-MM. |
| `maturity` | Experimental, Beta, or Stable. |
| `download` | The official download or install page. Not the repository unless no other page exists. |
| `repo` | The canonical public source repository. |
| `why` | A factual differentiator in 12 words or fewer, or an empty value. No marketing. |
| `notes` | Framework or important caveats, or an empty value. |

## How to verify

Please check each point yourself instead of trusting a search result:

1. **Repository** — open it in a browser. Confirm it is public and is the original project, not a mirror or fork.
2. **License** — find the license file or the repository's license badge. Confirm the SPDX identifier. If the project is dual-licensed, use the main license and mention the other in `notes`.
3. **Last activity** — open the releases page and the commit history. Use the later of the latest release and the latest commit, in YYYY-MM form.
4. **Download link** — open it and confirm it loads and offers a real download or install. A link that returns an error, a parked domain, or a login wall is not acceptable.
5. **Interface** — confirm GUI, Terminal, or Both from screenshots, the README, or the release assets. Do not assume.
6. **Platforms** — list only systems the project officially supports. A build that compiles from source is not the same as an official download.
7. **Description** — read it aloud. Would someone with no technical background understand it? If not, simplify it.

## Pull request process

1. Open one pull request per entry. This keeps review simple and makes mistakes easy to revert.
2. Edit the category page that matches the app's main job.
3. Keep the table sorted alphabetically by name, case-insensitive.
4. Match the existing table row shape exactly, including all 10 columns.
5. Add or update the `Why choose it` bullet only if the reason is factual and still true.
6. If the count in the README changes, update the number for that category in the same pull request.
7. Run the checklist below before submitting.

### Checklist

- [ ] The repository is public and is the original project.
- [ ] The license is confirmed and uses a valid SPDX identifier.
- [ ] The last activity date is correct and no older than 12 months, unless the project is stable and complete.
- [ ] The download link returns a working page.
- [ ] The interface is confirmed as GUI, Terminal, or Both.
- [ ] The supported platforms are confirmed from official sources.
- [ ] The description is one plain sentence of 25 words or fewer.
- [ ] The reason is 12 words or fewer and contains no marketing language.
- [ ] The row has exactly 10 cells and is in the correct alphabetical position.
- [ ] No other file or unrelated change is included.

## Style rules

- Write in English, in a warm and neutral tone.
- Use plain words. Avoid hype, superlatives, and phrases such as "revolutionary" or "game-changing".
- Keep the description to one sentence. Say what the app does, not how it is built.
- Use sentence case for headings and table text.
- Do not add badges, images, tracking links, or affiliate links.
- Escape a pipe character as `\|` if it ever appears in text.
- Do not use HTML in table cells.

## Review

A maintainer will check the facts, the links, the license, and the writing. Reviews usually focus on accuracy first and style second. Please be patient; a correction request is normal and not a rejection. If a project no longer meets the criteria, it may be removed even if it was listed before.

## Code of conduct

Be respectful. Assume good intent, keep discussion about the work, and welcome people with different levels of technical experience. Harassment, personal attacks, and discriminatory language are not acceptable.

Data checked: December 2026.
