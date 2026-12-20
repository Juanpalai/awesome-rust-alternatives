# Contributing to Awesome Rust Alternatives

Thank you for helping. This catalog only works if every entry is true, current, and easy for a non-technical person to understand. Small, careful contributions are more useful than large ones.

## Welcome

Awesome Rust Alternatives is a list of everyday apps written mainly in Rust. It is read by people who want a photo editor, a file manager, a media player, or a chat app that is not the one they already know. Most readers never open the source code; they just want to know whether a program is real, maintained, and safe to try.

That is why every contribution here is about accuracy and clear writing, not about code. A fixed download link or a corrected platform list is as valuable as a new entry.

## Who can contribute

Anyone can contribute. You do not need to know Rust, and you do not need to be a programmer.

- If you use one of these apps, you can report a mistake or confirm that an entry is still correct.
- If you know a project that deserves a place here, you can suggest it or add it yourself.
- If you write clearly, you can improve a description that uses jargon.
- If you are careful with details, you can verify a license, a release date, or a download page.
- If you have never opened a pull request, the walkthrough below uses only the GitHub website for the simplest route.

Maintainers review facts first and style second. Questions in an issue are welcome before any work begins.

## Ways to help

| How you can help | What it involves |
|---|---|
| Report a mistake | Open an issue with the page name, the entry, and what is wrong. A broken link, a wrong license, or an outdated platform is enough. |
| Suggest a project | Open an issue with the project name, its repository, and the category you think fits. You do not have to write the entry. |
| Submit an entry | Add one complete row, its `Why choose it` bullet, and any note, then open a pull request. |
| Improve a description | Rewrite one sentence so a non-technical reader understands what the app does. Keep it under 25 words. |
| Verify a stale entry | Recheck the release date, license, download link, and platforms, then report or fix what changed. |
| Propose a category | Open an issue when a whole group of apps has no natural home. See [Propose a new category](#propose-a-new-category). |

You can also review someone else's pull request, answer a question in an issue, or point out a category page that has grown hard to read.

## Before you start

- **Search first.** Look through the README and the category pages. If the project is already listed, improve that entry and its row instead of adding a second one.
- **One entry per pull request.** This keeps review simple and makes a mistake easy to revert. A separate pull request for a category proposal or a bulk correction is fine.
- **You do not need permission to open an issue.** If you are unsure whether a project qualifies, ask there before doing the work.
- **Check open pull requests.** Someone may already be adding the same app. A short comment is better than a duplicate.
- **Keep the change focused.** Do not reformat unrelated rows, rename categories, or mix a new entry with a style cleanup.

## What qualifies

A project can be listed when all of these are true:

- It is written mainly in Rust. Apps built with Tauri, egui, Iced, Slint, or GTK-Rust are welcome. A web or Electron app with a small Rust helper does not qualify.
- It is a real alternative to a program that ordinary people know, such as a photo editor, file manager, media player, or chat app.
- Its source repository is public and has a clear open-source license.
- It has been active in the last 12 months, or it is archived and explicitly stable and complete.
- It is not a library, framework, or developer SDK. Graphical apps are preferred. Command-line tools belong in Terminals & shells, Terminal files & backups or Power users, and a terminal-interface editor may sit in Code editors.
- It is not a fork presented as an original project, and it is not already listed under another name.

The default minimum is 2,000 GitHub stars. A smaller project can still qualify when it is a clear, useful alternative with a public repository and a confirmed license; the pull request should say why it is an exception.

## Choose the right category

Each entry goes on the page that matches the app's main everyday job, not the technology it uses. If an app could fit two pages, choose the job a reader would search for first, and mention the other use in `notes`.

| What the app does | Page | Example listed there |
|---|---|---|
| Runs commands in a terminal window, or replaces the shell, prompt, or multiplexer | [Terminals & shells](categories/terminals-shells.md) | Alacritty |
| Edits source code with a graphical interface | [Code editors](categories/code-editors.md) | Zed |
| Manages, transfers, backs up, or compresses files from the terminal | [Terminal files & backups](categories/terminal-files-backups.md) | Yazi |
| Replaces a familiar command-line utility for text, data, Git, network, or keyboard work | [Power users](categories/power-users.md) | bat |
| Manages files, disks, or backups in a graphical window | [Files & storage](categories/files-storage.md) | Spacedrive |
| Plays local music or streams from a music service | [Music players](categories/music-players.md) | Psst |
| Plays films and series, or runs a media center or TV interface | [Video, TV & media centers](categories/video-tv.md) | Tsukimi |
| Edits, records, converts, or processes video and audio | [Video & audio](categories/video-audio.md) | Kooha |
| Edits photos, draws graphics, or designs layouts | [Image editing & design](categories/image-editing-design.md) | Graphite |
| Writes documents, builds spreadsheets or slides, or works with PDFs | [Office & documents](categories/office-documents.md) | Ely Office |
| Reads mail, manages a calendar, or transcribes meetings | [Mail & meetings](categories/mail-meetings.md) | Meetily |
| Takes notes, draws, or reads ebooks | [Notes & reading](categories/notes-reading.md) | Rnote |
| Reads feeds, downloads from the web, or manages browser profiles | [Web tools](categories/web-tools.md) | NewsFlash |
| Chats, makes calls, or sends files to another person | [Messaging & communication](categories/messaging-communication.md) | Fractal |
| Plays games, emulates old hardware, or manages a game library | [Games & emulators](categories/games-emulators.md) | Ruffle |
| Stores passwords, protects privacy, or provides remote access | [Security & privacy](categories/security-privacy.md) | RustDesk |
| Changes how the desktop looks or behaves: shells, window managers, bars, launchers, widgets | [Desktop & customization](categories/desktop-customization.md) | Niri |
| Does one small everyday job: clipboard, snippets, color picking, screenshots, small system helpers | [Everyday utilities](categories/everyday-utilities.md) | Espanso |

The README is the main list. The category pages are the detailed reference for their own scope. Both are generated from one data file, `data/catalog.json`, so they cannot drift apart. Read the short introduction at the top of a page before choosing it.

## Add a project step by step

The example below adds one entry to [Terminal files & backups](categories/terminal-files-backups.md). The same steps work for any page.

### Option A: edit on GitHub, without local Git

This route needs only a browser and a GitHub account.

1. Open the repository and press **Fork** to make your own copy.
2. In your fork, open `data/catalog.json`, the single data file for the whole catalog.
3. Press the pencil icon and copy an existing entry in the `entries` list as a model. Fill in the fields from `templates/entry.md`, including `stars` and `category` (the page file name, for example `terminal-files-backups.md`).
4. Add a `why` reason (12 words or fewer) and a `note` only if there is a real caveat.
5. Commit to a branch and open the pull request with a clear title and the completed checklist. Say in the description that you did not regenerate the pages: a maintainer will run `python3 tools/build_catalog.py` and push the result to your branch.

If you cannot edit the file, you can still open an issue with the project details and a maintainer or another contributor can apply it.

### Option B: work locally with Git

Use this route if you already have Git installed and prefer an editor.

1. Fork the repository on GitHub.
2. Clone your fork and enter the folder:

   ```bash
   git clone https://github.com/YOUR-USERNAME/awesome-rust-alternatives.git
   cd awesome-rust-alternatives
   ```

3. Create a branch with a short, descriptive name:

   ```bash
   git switch -c add-yazi
   ```

4. Add the entry to `data/catalog.json`, regenerate the pages, then check the diff:

   ```bash
   python3 tools/build_catalog.py
   git diff
   ```

5. Commit the changes:

   ```bash
   git add data categories README.md docs
   git commit -m "Add Yazi to terminal files"
   ```

6. Push the branch to your fork:

   ```bash
   git push -u origin add-yazi
   ```

7. Open the repository page on GitHub and follow the **Compare & pull request** link. Describe the change, fill in the checklist, and submit.

The generated pages, counts and Highlights are included in the same branch because the build script writes them.

### What to write in the row, the bullet, and the notes

**The row.** Copy the shape from [templates/entry.md](templates/entry.md). It has exactly 10 cells, in this order: name, replaces, what it does, platforms, interface, license, last activity, maturity, download, repo. A real row looks like this:

```markdown
| Yazi | ranger / Midnight Commander | A fast terminal file manager with previews, tabs and asynchronous file operations. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Download](https://github.com/sxyazi/yazi/releases) | [GitHub](https://github.com/sxyazi/yazi) |
```

- Put the row in alphabetical order by name, case-insensitive.
- Join platforms with ` · ` and use only the names Windows, macOS, Linux, Web, and Mobile.
- Use `GUI`, `Terminal`, or `Both` for the interface.
- Write the license as a plain SPDX identifier, not a link.
- Use `YYYY-MM` for the last activity date.
- Link the download page with `[Download](url)` or `[Website](url)`, and the repository with `[GitHub](url)`, `[GitLab](url)`, `[Codeberg](url)`, or `[Repo](url)`.

**The bullet.** Add one line under `### Why choose it`, in the same alphabetical position as the row:

```markdown
- **Yazi** — Fast previews and asynchronous file operations in the terminal.
```

The reason must be factual, 12 words or fewer, and already visible in the project's own documentation. If there is no clear differentiator, leave the bullet out; an empty reason is better than a slogan.

**The notes.** Add a line under `### Notes` only when a reader needs it to avoid a surprise, for example a platform gap, a terminal dependency, or a pre-1.0 warning:

```markdown
- Yazi image previews depend on terminal support.
```

Do not repeat the description in the notes, and do not add general praise.

### Counts and Highlights

You do not edit counts by hand. `python3 tools/build_catalog.py` recalculates the category counts, the total in the README Footnotes, the total in [docs/about.md](docs/about.md) and the Highlights list (the ten most-starred entries) from `data/catalog.json`. Never edit the generated parts of the README, `categories/` or `docs/about.md` directly: the next build would overwrite them, and the lint check fails when they differ from the data file.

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

A complete real entry, as it appears on the Terminal files & backups page:

```markdown
| Yazi | ranger / Midnight Commander | A fast terminal file manager with previews, tabs and asynchronous file operations. | Windows · macOS · Linux | Terminal | MIT | 2026-12 | Stable | [Download](https://github.com/sxyazi/yazi/releases) | [GitHub](https://github.com/sxyazi/yazi) |
```

```markdown
- **Yazi** — Fast previews and asynchronous file operations in the terminal.
```

```markdown
- Yazi image previews depend on terminal support.
```

This example shows the three pieces together: the table row, the reason bullet, and the note. A project with no differentiator and no caveat needs only the row.

## How to verify

Please check each point yourself instead of trusting a search result:

1. **Repository** — open it in a browser. Confirm it is public and is the original project, not a mirror or fork.
2. **License** — find the license file or the repository's license badge. Confirm the SPDX identifier. If the project is dual-licensed, use the main license and mention the other in `notes`.
3. **Last activity** — open the releases page and the commit history. Use the later of the latest release and the latest commit, in YYYY-MM form.
4. **Download link** — open it and confirm it loads and offers a real download or install. A link that returns an error, a parked domain, or a login wall is not acceptable.
5. **Interface** — confirm GUI, Terminal, or Both from screenshots, the README, or the release assets. Do not assume.
6. **Platforms** — list only systems the project officially supports. A build that compiles from source is not the same as an official download.
7. **Description** — read it aloud. Would someone with no technical background understand it? If not, simplify it.

Useful direct links, replacing `OWNER/REPO` with the project's repository path:

- **Stars and general activity:** `https://github.com/OWNER/REPO` shows the star count, the latest commit date, and the license in the sidebar. Stars are context, not a requirement for most entries; the 2,000-star preference applied to the December 2026 expansion only.
- **Commit history:** `https://github.com/OWNER/REPO/commits` shows the latest commit month.
- **Releases:** `https://github.com/OWNER/REPO/releases` shows the latest release and its date.
- **License file:** `https://github.com/OWNER/REPO/blob/HEAD/LICENSE` opens the license text directly. If that path does not exist, use the sidebar link or search the repository for `LICENSE`, `COPYING`, or `LICENSE.md`.
- **GitLab projects:** use `https://gitlab.com/OWNER/REPO/-/commits` and `https://gitlab.com/OWNER/REPO/-/releases` in the same way.

Record the month you actually saw. Do not copy a date from a blog post or a search snippet, and do not round an old project forward to keep it in the catalog.

## Run the checks

The repository includes a small checker that validates the shape and consistency of the whole catalog. It uses only the Python 3 standard library, so there is nothing to install.

From the repository root, run:

```bash
python3 tools/build_catalog.py --check
python3 tools/check_catalog.py .
```

The first command fails when a generated page does not match `data/catalog.json`; run `python3 tools/build_catalog.py` without `--check` to fix it. To refresh stars and last-activity months from the public APIs, run `python3 tools/refresh_data.py`; a monthly workflow does this and opens a pull request.

The checker reads every page in `categories/` and the README, then reports one line per page with its entry count, followed by `PASS` or `FAIL`.

It checks that:

- every table row has exactly 10 cells;
- each row's platforms, interface, license, last activity, and maturity cells are not empty;
- rows are in case-insensitive alphabetical order on each page;
- each description is 25 words or fewer;
- each `Why choose it` bullet is 12 words or fewer;
- no project name appears twice across all pages;
- every page has a `Data checked:` line and the `[Back to the catalog](../README.md)` link;
- every category section in the README exists and matches the category pages;
- every category row has a matching README entry, and every README entry has a matching row;
- every category count in the README Footnotes matches the page, and the total matches the sum of the pages.

A passing run ends with:

```text
18 pages, 143 entries
PASS
```

If it ends with `FAIL`, each problem is printed on its own line as `file:line: message`. Read the message, fix that exact spot, and run the command again. Common messages mean:

- `9 cells` or `11 cells` — a pipe is missing or an extra pipe was added. Check the row against the template.
- `order, 'X' after 'Y'` — move the row to its alphabetical position.
- `description 27 words` — shorten the sentence.
- `bullet 'X' 14 words` — shorten the reason.
- `duplicate 'X'` — the project is already listed, possibly under another name.
- `README: ... says 7, page has 6` — run `python3 tools/build_catalog.py` to regenerate the counts.
- `README: says 143 entries, catalog has 144` — run `python3 tools/build_catalog.py` to regenerate the totals.
- `README: missing entry for 'X'` — add the matching entry to the README category section.
- `README: entry 'X' has no category row` — add the matching row to the category page, or remove the stale entry.

The checker does not confirm that a fact is true. It cannot tell whether a download page works, a license is correct, or a platform is supported; those still need the manual checks above.

Before submitting, also compare your change with [templates/entry.md](templates/entry.md). The template contains the row shape, a filled-in example, the `Why choose it` bullet format, and a short verification checklist. Copy it rather than retyping the table structure.

## Propose a new category

The catalog has 18 category pages. A new one is justified when a group of qualifying apps has no natural home, not when a single app is hard to classify.

Open an issue before creating a page, and include:

- a short proposed name and a one-sentence scope;
- at least three real projects that would go on the page, each with a repository link;
- the closest existing page and why these apps do not fit it;
- whether the new page would take entries from an existing page or add new ones.

A maintainer will reply with a decision or a suggestion to widen an existing page. If the category is accepted, the pull request should add the page in `categories/`, add a matching H2 section with its entries to the README, add a link with the correct count to the README Footnotes, update the total, and make sure the new page follows the same structure as the others: title, short introduction, table, `Why choose it`, `Notes`, `Data checked: December 2026.`, and the back link.

## Review process

A maintainer will check the facts, the links, the license, and the writing. Reviews usually focus on accuracy first and style second.

- **What is checked:** the repository is the original project, the license is correct, the activity date is current, the download link works, the platforms and interface are accurate, the row has 10 cells, and the text is plain English.
- **A change request is normal.** It is part of the review, not a rejection. A maintainer may ask you to shorten a description, move a row, or verify one link again.
- **No review time is promised.** This is a volunteer project, so please be patient and keep the discussion in the pull request.
- **After the merge:** the entry becomes part of the catalog, and the README entry and counts are updated with it. A later correction is still welcome; open a new issue or pull request with the evidence.
- **Removal is possible.** If a project stops qualifying, for example because it is no longer maintained or its repository disappears, it may be removed even if it was listed before.

## Style rules

- Write in English, in a warm and neutral tone.
- Use plain words. Avoid hype, superlatives, and phrases such as "revolutionary" or "game-changing".
- Keep the table description to one sentence. Say what the app does, not how it is built.
- Use sentence case for table text and body text. Category headings use title case.
- Do not add badges, images, tracking links, or affiliate links to entries or category pages. The README uses only the official awesome badge.
- Escape a pipe character as `\|` if it ever appears in text.
- Do not use HTML in table cells.

## Code of conduct

Be respectful. Assume good intent, keep discussion about the work, and welcome people with different levels of technical experience. Harassment, personal attacks, and discriminatory language are not acceptable.

Data checked: December 2026.
