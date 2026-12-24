# Profile maintenance

The README intentionally contains only an animated hero and a native link row. Projects belong in GitHub's pinned repository section.

- assets/hero.svg: desktop version, 960 × 292.
- assets/hero-mobile.svg: compact version, 440 × 240, selected below 600px.
- scripts/build_hero.py: reproducible generator. Requires Python, matplotlib, and Space Grotesk Bold / DejaVu Sans Mono at the font paths in FONTS.

Hero lettering is outlined in SVG. The name stays still; a 15-second loop types three interest areas. A neutral light/dark palette follows the viewer's system preference, with a small blue cursor. CSS prefers-reduced-motion renders one complete static role and hides the cursor.

No JavaScript, hosted animation service, credentials, live-stat claims, or scheduled jobs are needed. The links remain normal HTML links rather than being baked into the artwork.

preview.html approximates the README. GitHub controls final text styling and image sizing. Older artwork and scripts remain unreferenced for history; the active generator is scripts/build_hero.py.
