# Profile maintenance

The visible README contains the introduction hero, contribution snake and credit, 21 labeled technology badges, four contact links, and two linked Currently building entries.

Pinned repositories provide the broader project list. Rejected timeline, milestone and decorative-background assets remain in this repository for history but are not part of the current README.

## Active files

| Content | Source | Published assets |
| --- | --- | --- |
| Hero and introduction | `scripts/build_hero.py` | `assets/hero-intro.svg`, `assets/hero-intro-mobile.svg` |
| Technology badges | `scripts/stack-manifest.json`; generator `scripts/build_profile_refresh.py` | `assets/stack-badges/*.svg` |
| Footer labels and compact middle dots | `scripts/build_text_links.py` | `assets/text/portfolio.svg`, `resume.svg`, `creative.svg`, `email.svg`, `middle-dot-compact.svg` |
| Currently building | `scripts/build_terminal.py` | `assets/building/terminal-header*.svg`, `terminal-budget-tracker*.svg`, `terminal-typing-roguelite*.svg` |
| Contribution snake | `.github/workflows/contribution-snake.yml` | `assets/github-user-contribution.svg` |

## Hero

The desktop hero is 960 × 348; mobile is 440 × 340 and selected below 600px. The name and two-sentence introduction stay stationary. Three interest areas rotate over a 21-second loop, starting seven seconds apart.

Light/dark colors follow system preference. Reduced motion shows one complete static role and hides the caret. Lettering is outlined, so viewers do not need the build fonts installed.

## Regenerate artwork

Use Python with matplotlib for the hero and footer lettering. Their font paths are local build inputs; update the relevant font mappings for your machine. The typefaces are Space Grotesk and DejaVu Sans Mono. The terminal generator needs only Python's standard library.

Run only the generator for the section you are changing:

```sh
python scripts/build_hero.py
python scripts/build_text_links.py
python scripts/build_terminal.py
```

The badge generator fetches Simple Icons source artwork and retains older project-art generation code. Use it only when intentionally refreshing badges; inspect the diff for obsolete artwork output. See `THIRD_PARTY_LICENSES.md` for logo attribution.

## Links and responsive layout

- Keep project anchors outside their SVG image files. Each Currently building row is wrapped in a native README link to its own repository.
- The résumé points to the existing public PDF at https://jlcuenca00.github.io/developer/resume.pdf . The résumé itself is maintained in the portfolio repository.
- Stack badges wrap naturally. Their README width/height attributes match the actual SVG canvases; update both if a badge's dimensions change.
- Footer labels share a 24px canvas height. Compact decorative separators are 12 × 24, with their dots centered at y=12.
- Preserve the native italic Platane/snk credit below the snake.

## Contribution snake

[Refresh contribution snake](https://github.com/jlcuenca00/jlcuenca00/actions/workflows/contribution-snake.yml) is scheduled daily at 15:37 UTC / 23:37 Philippines time. GitHub may delay scheduled starts. It also supports a manual run and a push trigger limited to workflow-file changes.

The workflow fetches the repository owner's current contribution graph, regenerates the existing SVG, and commits changed output as github-actions[bot]. It uses the built-in GITHUB_TOKEN; no personal token is needed. Scheduled bot commits are distinct from the owner's authored work.

## Before publishing

Inspect only intended file changes, confirm local image paths exist, and check SVG XML plus desktop/mobile wrapping. Check dark-mode colors and reduced-motion behavior when changing artwork or animation. Keep descriptive alt text and working native links.

Append significant choices to `DECISIONS.md`. Preserve unrelated files and update main without force. `preview.html` is a legacy approximation, not an authoritative preview of the current profile.
