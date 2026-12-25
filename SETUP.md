# Profile maintenance

The README contains an animated hero, the uploaded snake, a compact labeled technology row, and native links. Projects belong in GitHub's pinned repository section.

- assets/hero.svg: desktop version, 960 × 292.
- assets/hero-mobile.svg: compact version, 440 × 240, selected below 600px.
- scripts/build_hero.py: reproducible generator. Requires Python, matplotlib, and Space Grotesk Bold / DejaVu Sans Mono at the font paths in FONTS.

Hero lettering is outlined in SVG. The name stays still; a 15-second loop types three interest areas. A neutral light/dark palette follows the viewer's system preference, with a small blue cursor. CSS prefers-reduced-motion renders one complete static role and hides the cursor.

No JavaScript, hosted animation service, credentials, live-stat claims, or scheduled jobs are needed. The links remain normal HTML links rather than being baked into the artwork.

preview.html approximates the README. GitHub controls final text styling and image sizing. Older artwork and scripts remain unreferenced for history; the active generator is scripts/build_hero.py.

## Labeled technology row

assets/stack contains eight icon-plus-name SVG badges in light and dark variants. Each shows the logo on the left and the technology name on the right. Keep each badge as a separate inline picture so the row wraps naturally on narrow screens. All images are hosted in the repository; no live icon API is required. Skill Icons attribution is in THIRD_PARTY_LICENSES.md.


## Automatic contribution snake

[Refresh contribution snake](https://github.com/jlcuenca00/jlcuenca00/actions/workflows/contribution-snake.yml) runs daily around 23:37 Philippines time (15:37 UTC), and whenever the workflow file changes. Use Run workflow on that page for an extra refresh.

It fetches the owner's current contribution graph and updates assets/github-user-contribution.svg. Purple snake and existing green palette are preserved. It uses the built-in GITHUB_TOKEN and publishes only changed SVG output under github-actions[bot]; no personal token setup is required. This does not create personal contribution credit from the bot's scheduled updates.
