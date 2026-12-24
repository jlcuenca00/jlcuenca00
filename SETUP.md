# Profile maintenance

This profile is maintained directly in jlcuenca00/jlcuenca00. Change README.md and its assets together, and append design decisions to DECISIONS.md.

## Animated artwork

- assets/intro-animated.svg: original 15-second sequence with code, a camera viewfinder, and a film timeline. The name is static; a secondary line types in.
- assets/work-animated.svg: original slow-moving timeline accent.
- scripts/build_profile_art.py: reproducible generator; requires Python, matplotlib, and the fonts listed in FONTS. Lettering is converted to SVG paths, so viewers do not need installed fonts.

Both SVGs include light/dark palettes and CSS prefers-reduced-motion fallbacks. They run as images: no JavaScript, external font requests, API keys, or scheduled workflows. This is looping presentation, not live project-status data.

The original photo and earlier Money Tracker preview remain unchanged. README labels the old UI preview explicitly.

preview.html is an approximation for local inspection. GitHub determines the actual text and table styling. Older artwork/source remains in the repository for history and is not referenced by the new README.

References for implementation:
- https://github.com/DenverCoder1/readme-typing-svg
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
