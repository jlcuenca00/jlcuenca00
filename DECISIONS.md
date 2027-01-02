# Profile README decision log

## 2026-12-19 — Visual redesign

Problem: the first draft used standard Markdown headings and small badges, with too little visual identity.

### Research

Read the profile README sources of seven developers through the GitHub connector:

| Profile | Design input |
| --- | --- |
| https://github.com/anuraghazra/anuraghazra | Custom hero image, technology marks, and featured project cards |
| https://github.com/DenverCoder1/DenverCoder1 | Branded header, typing graphic, coordinated social links, and project sections |
| https://github.com/simonw/simonw | Concrete project-first content and clear information hierarchy |
| https://github.com/abhisheknaiidu/abhisheknaiidu | Personal voice and grouped activity information |
| https://github.com/rajput2107/rajput2107 | Visual personality, illustration, and technology grouping |
| https://github.com/BrunnerLivio/BrunnerLivio | Coherent retro theme and bespoke graphic lettering |
| https://github.com/kautukkundan/kautukkundan | Direct current-work positioning and clear contact links |

Also examined the curated gallery at https://github.com/abhisheknaiidu/awesome-github-profile-readme. This is a varied inspiration sample, not a ranking of the most popular developers. sindresorhus/sindresorhus/README.md returned 404 and was excluded. These observations are based on repository source, not visual screenshots of all profiles.

GitHub's rendering pipeline removes inline styles and script tags: https://github.com/github/markup. A README is not a fully styled webpage.

### Decisions

- Give Jake a coherent charcoal, warm-white, and acid-green identity connecting software with visual arts.
- Use original Space Grotesk vector lettering in the hero, project cards, and footer. Convert glyphs to SVG paths so the font does not depend on remote font loading or fonts installed on the viewer's device.
- Use matching original parcel, finance, and radar symbols to distinguish projects. These are decorative symbols, not application screenshots or data charts.
- Keep project descriptions as native text, with meaningful alt text for image content.
- Stack project graphics vertically rather than placing dense three-column cards on narrow screens. SVGs scale to available width; small image labels become smaller on phones, while the native descriptions remain readable.
- Use a consistent set of larger badges for contact links and grouped technology lists.
- Borrow layout principles without copying another developer's artwork, biography, or achievements.
- Keep COTW fork attribution and avoid claiming planned Budget Tracker features are complete.
- Omit automated stats and novelty widgets in this version; focus the visual design on Jake's actual work. No secrets or workflows are required.
- Deliver a ZIP with README.md and assets together because a standalone Markdown file would leave relative images missing.

### Validation and limitations

- Generated five SVG assets and parsed all five as XML.
- Visually inspected the composite PNG proof for clipping, spacing, and typography.
- Verified that relative image targets exist and local SVGs contain no script tags or external font references.
- The preview is a static artwork proof, not a screenshot of the complete README on GitHub.
- GitHub rendering, external badge availability, and mobile rendering have not been tested on the published profile. No GitHub write was performed.

## 2026-12-19 — Personal revision

- User rejected the coordinated acid-green design as looking AI-made and accepted a personal sketchbook direction.
- Replaced oversized branding, generic slogans, badges, and repeated cards with a modest Caveat name graphic, casual copy, native text, and real visuals.
- The handwriting-style lettering is a typeface, not a simulation of Jake's own handwriting. Convert it to vector outlines for reliable rendering without font requests.
- Use the unmodified photography hero image referenced by photography/index.html at https://live.staticflickr.com/65535/55044685184_893a6b55e6_b.jpg. Downloaded and visually inspected it: a discarded television by a fence. Do not invent a title, capture location, or camera metadata.
- Use unmodified budget-tracker/docs/audit-preview-390-light.png, downloaded and visually inspected. Label it as an earlier interface preview; do not imply it is today's build.
- The DAR screenshot in the portfolio contains older denied/released language, so omit it. No COTW screenshot was present in the repository tree, so do not invent one.
- Maintain truthful project descriptions and COTW fork attribution.
- Include meaningful alt text and native descriptions. Float images right with modest sizes; clear floats before subsequent sections.
- Local HTML preview approximates the README layout, without claiming exact GitHub rendering. No GitHub write performed.

## 2026-12-19 — Polish pass

- Reduce the introduction photo to 145px and replace the broad handwriting graphic with a small Caveat greeting and Playfair Display italic name. Both use the same muted terracotta tone; glyphs are outlined in SVG.
- Tighten the introduction, remove self-deprecating filler, and retain a natural first-person project description.
- Make Budget Tracker the current featured project with an aligned text-and-image table; label its earlier preview clearly.
- Place the capstone and desktop fork in equal secondary columns with consistent label, description, and technology ordering. On narrow screens the columns remain side by side and may wrap; use short copy and native text to limit crowding.
- Use native GitHub headings, links, and table layout so the published design does not depend on custom CSS. The standalone preview uses approximate GitHub typography and borders; exact live rendering has not been verified.
- Preserve the user's real photo without cropping, recoloring, or adding fabricated details.
- Validate relative image references, balanced tables/cells, SVG XML, and the final ZIP file integrity.

## 2026-12-19 — Direct GitHub updates

- User authorized publishing the current design to jlcuenca00/jlcuenca00 and requested direct repository updates for subsequent changes in this conversation.
- Publish the current README, lettering, source, preview, and instructions together. Retain unrelated existing files. Update main using an expected-head check without force.


## 2026-12-24 — Animated workbench redesign

- User requested a redesign inspired by animated profile references; direct GitHub publishing remains authorized.
- Keep a personal, editorial direction with muted terracotta, sage, and paper/charcoal palettes. Avoid repeating the earlier rejected neon-card design.
- Add an original 15-second workbench animation: software snippet, camera focus frame, film-edit timeline. Keep the name stationary and the project content as native text.
- Add one slow timeline accent above selected work. Limit movement to these two SVGs instead of animating every project.
- These are decorative loops, not live GitHub stats or project-status feeds. No API keys, hosted animation service, JavaScript, or Actions permissions are required.
- Generate lettering as paths from Playfair Display, Caveat, Space Grotesk, and DejaVu Sans Mono so it does not depend on remote fonts. Commit the generator for maintenance.
- Add light/dark SVG palettes and CSS prefers-reduced-motion fallbacks. Reduced motion shows the complete subtitle and static code scene.
- Reviewed current project README files. Rename the featured project to Money Tracker, matching its current repository README, and mention its implemented daily budgets. Keep COTW fork attribution and label the retained screenshot as an earlier preview.
- Keep the unaltered real photograph in the creative section. Leave unrelated existing repository files intact.
- Validation: SVG XML parsing, balanced Markdown HTML, local asset references against the existing tree, and a GitHub readback after publishing. Browser observations, if completed, are recorded separately below.

- Browser validation completed on the candidate commit's GitHub-rendered README: SVGs loaded, the camera scene changed to the edit-timeline scene between observations, the selected-work accent changed position, and project tables and images rendered. Desktop light appearance was inspected; dark and mobile appearances were not visually tested. Reduced-motion fallback was checked in source, not through an OS setting.

- Final published profile was inspected in the browser. Refined the typing caret to follow the revealed text instead of remaining at the end of the line.


## 2026-12-24 — Hero-only profile

- User rejected the warm palette and staged workbench as looking AI-made, then explicitly requested removing project sections because GitHub already provides pinned repositories.
- Replace the README with only an animated hero and one native row of portfolio, creative-work, and email links. Do not change pinned repository settings.
- Use GitHub-like neutral white/charcoal backgrounds and black/white lettering. The small cursor uses GitHub blue; remove terracotta, sage, decorative handwriting, slogans, staged scenes, project tables, and old screenshots from the visible README.
- Keep the name stationary and type three short interest areas on a 15-second loop. Do not imply live activity or project status.
- Include a separate 440px artwork variant for viewports below 600px so mobile text does not rely on shrinking the desktop banner.
- Render full static text and hide the cursor under prefers-reduced-motion. Outline font glyphs so the image does not request remote fonts.
- Keep links outside the image for normal keyboard navigation and mobile use.
- Preserve existing unused repository files; the active generator is scripts/build_hero.py.
- Validation: both SVGs parsed as XML; verified local image targets and that README has no project tables or descriptions. Live browser checks are recorded after rendering.

- Browser validation: GitHub-rendered desktop light README showed the complete hero and three links, with no project sections. Observed changing typed text and the completed game-development label with its caret. Dark/reduced-motion behavior and mobile artwork were checked in source but not visually exercised.


## 2026-12-24 — Compact technology icon row

- User requested a line of technology icons beneath the hero. Add one centered 360px row while keeping project descriptions out of the README.
- Include PHP, Laravel, PostgreSQL, Flutter, Dart, C#, .NET, and Godot, drawn from the user's inspected project stacks. Do not add unrelated logos or claim proficiency ratings.
- Use Skill Icons' documented icon IDs, perline=8, and separate light/dark theme URLs selected with picture. Keep the banner neutral; brand colors appear only in the small icons.
- Add descriptive alt and title text. The single row scales down with GitHub's responsive image styling.
- Trade-off: this small icon row depends on skillicons.dev; the hero remains self-contained. No Actions, tokens, or scheduled processes added.
- Keep native links below the icons. Update main with an expected-head check and verify the written README.


## 2026-12-24 — Uploaded contribution snake

- User supplied github-user-contribution.svg and requested adding it to the profile.
- Inspected the actual upload: 880×192 SVG, generated with Platane/snk, with a 36.5-second CSS animation and a purple snake. No script, foreignObject, or external image references were present.
- Commit the original SVG unchanged as assets/github-user-contribution.svg. Place it below the native link row as a footer, keeping the hero and stack icons together.
- Use descriptive alt text without asserting the uploaded grid is verified current account data.
- The upload is a fixed contribution snapshot with a looping animation. No automatic data refresh, workflow, or credential changes are part of this request.
- Preserve the existing README content and record the addition in this decision log. Validate the published README and uploaded blob through readback.


## 2026-12-24 — Fix dark-mode icons and reorder snake

- User reported that only PHP was visible and requested the snake before the links.
- Confirmed the root cause in GitHub's rendered DOM: the dark-mode source srcset had been rewritten to a Camo URL encoding only https://skillicons.dev/icons?i=php. The normal light img src still contained all eight icon IDs. The previous light-only visual check missed the dark-source failure.
- Replace the remote multi-icon API URLs with two repository-hosted strips, each explicitly containing all eight icons in order: PHP, Laravel, PostgreSQL, Flutter, Dart, C#, .NET, Godot.
- Obtain original icon SVGs from tandpfun/skill-icons. Preserve the original icon geometry, prefix internal IDs to avoid collisions, and assemble eight 48px nested SVGs with 8px gaps. Retain upstream MIT attribution in THIRD_PARTY_LICENSES.md.
- Local srcset paths contain no query-string commas and no runtime dependency on skillicons.dev.
- New README order: hero, uploaded snake, technology icons, native links. Keep uploaded snake unchanged and preserve pinned repositories.
- Validate each SVG as XML, count eight direct child SVGs in both strips, check unique IDs, and inspect GitHub's rendered image sources after publication.


## 2026-12-24 — Visible names beside technology icons

- User requested visible names beside icons and research into comparable README setups.
- Read the current README sources of DenverCoder1, Ileriayo, alexandresanlim, and rishavchanda. DenverCoder1's tools section and Ileriayo's profile use named logo badges; alexandresanlim uses labeled stack badges alongside work. Adopt the icon-plus-name pattern, not their full page layouts.
- References: https://github.com/DenverCoder1/DenverCoder1 ; https://github.com/Ileriayo/Ileriayo ; https://github.com/alexandresanlim/alexandresanlim ; https://github.com/Ileriayo/markdown-badges .
- Replace the unlabeled strip with eight independent neutral badges. Each badge has its original colored technology icon on the left and a visible text name on the right: PHP, Laravel, PostgreSQL, Flutter, Dart, C#, .NET, Godot.
- Keep total badge widths to 663px plus inter-item whitespace so they fit a typical desktop profile content column. Allow natural wrapping on narrower screens rather than shrinking all labels into unreadable text.
- Store light/dark badge SVGs locally; use comma-free source paths and individual alt/title text. Preserve the previous dark-mode URL fix and the upstream Skill Icons MIT attribution.
- Preserve order: hero, snake, labeled stack, links. Keep projects in pinned repositories.
- Validation: parsed all 16 SVGs, checked eight visible text labels per theme, and verified the README contains eight badges without changing banner/snake/link sections.


## 2026-12-24 — Snake attribution

- User requested the italic credit “generated with Platane/snk” directly under the uploaded SVG, linking to https://github.com/Platane/snk.
- Add an em element and native hyperlink immediately after the snake image within its centered paragraph. Keep all eight labeled technology badges below the attribution.


## 2026-12-24 — Styled labels and official introduction links

- User requested styled technology names and clickable icons, asking whether documentation or introductions make the best destination.
- Choose official overview/introduction pages, which give unfamiliar profile visitors context and access to deeper documentation, rather than API references or download-only pages.
- Style only the technology badge labels in Space Grotesk Bold at 12.5px, matching the hero's type family. Convert glyphs to vector paths so the badges render consistently without external fonts. Keep icons, neutral backgrounds, and light/dark variants.
- Wrap each entire badge in a native HTML anchor, so both the icon and its label are clickable and keyboard accessible. Retain the eight alt labels and descriptive link titles.
- Verified official targets using current primary sources; PHP's /whatisphp is available, Flutter's /get-started redirects to installation so use its explanatory homepage instead, and Laravel's PHP framework overview is /php. Other targets are PostgreSQL About, Dart Overview, Microsoft Learn's C# tour and .NET introduction, and Godot's official introduction.
- Preserve the uploaded snake, italic Platane/snk credit, hero, native links, and responsive wrapping. No change to pinned repositories.
- Validation: parsed all 16 updated SVGs, checked outlined labels and matching light/dark widths, and confirmed eight native badge links in README.

| Technology | Official destination |
| --- | --- |
| PHP | https://www.php.net/whatisphp |
| Laravel | https://laravel.com/php |
| PostgreSQL | https://www.postgresql.org/about/ |
| Flutter | https://flutter.dev/ |
| Dart | https://dart.dev/overview |
| C# | https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/overview |
| .NET | https://learn.microsoft.com/en-us/dotnet/core/introduction |
| Godot | https://docs.godotengine.org/en/stable/about/introduction.html |


## 2026-12-24 — Credit and footer typography correction

- User clarified that the requested font changes included the native snake attribution and bottom links; the previous change had styled only the badge labels.
- Replace those visible strings with small SVG text assets using outlined Space Grotesk. Use 12.5px regular lettering with a 10-degree italic skew for the credit, and 15px bold lettering for Portfolio, Photos & films, and Email.
- Keep each link as a native HTML anchor wrapping its image, with meaningful alt text and titles. Keep the exact attribution wording and Platane/snk destination. Preserve all eight stack links, the banner, and uploaded snake.
- Generate the five text assets with scripts/build_text_links.py. Light/dark colors remain the GitHub-like blue and muted gray; no remote font service is required.
- User also requested stack links open separately from GitHub. GitHub README rendering does not support forcing target=_blank; do not add a misleading attribute or JavaScript workaround. Explain Ctrl/middle-click behavior. Source: https://github.com/orgs/community/discussions/38634 .
- Validation: parsed all five new SVGs and checked outlined glyphs. Confirmed the native URLs and eight existing badge anchors remain unchanged. This change does not claim to force new windows.


## 2026-12-24 — Default attribution font and centered footer dots

- User requested restoring the default font for the snake attribution and fixing low-looking footer separators.
- Restore native italic README text for “generated with Platane/snk” and preserve its creator link.
- Root cause of footer misalignment: native middle-dot text aligned with the surrounding text baseline, while link lettering was drawn inside 24px-tall images.
- Replace both native separator characters with the same 24px-tall SVG canvas as the link labels. Position a small neutral circle at y=12, matching the link labels' visual center. Keep transparent backgrounds and light/dark colors.
- Wrap decorative separator images in picture elements and use empty alt text, avoiding the automatic image-link treatment and redundant screen-reader wording.
- Preserve all three footer link labels, their URLs, the eight stack links, and the hero/snake layout.
- Validation: checked that both separators were replaced, native credit text is restored, and all existing href values remain identical.


## 2026-12-25 — Hero animation pacing

- User approved polishing the hero's typing animation, specifically smoother transitions and longer reading pauses. The earlier proposed static snake change was rejected and was not made.
- Extend the complete three-phrase loop from 15 to 21 seconds, with phrases starting 7 seconds apart rather than 5.
- Finish typing at 8% of the new loop (1.68 seconds), then hold the full phrase until 28% (5.88 seconds): a 4.2-second full-text pause instead of 2.55 seconds.
- Keep the existing stepped type/delete motion and matched caret position, while lengthening the fade between roles and changing the caret blink to a gentle 1.2-second opacity fade.
- Apply identical pacing to desktop and mobile SVGs and their generator. Preserve wording, geometry, themes, reduced-motion behavior, snake, links, and badges.
- Validation: compared SVG contents outside their style blocks byte-for-byte; only animation CSS changed. Checked both role delays (7s and 14s), 21s loop durations, and updated generator timing. Verified GitHub file readback after publishing; no live-browser playback check was performed.


## 2026-12-25 — Automatic contribution snake refresh

- User authorized a daily GitHub Actions refresh and an initial run.
- Add .github/workflows/contribution-snake.yml with a daily UTC schedule of 15:37 (23:37 Asia/Manila), workflow_dispatch for manual refresh, and a path-filtered push trigger to run immediately when the workflow is installed or edited.
- Use Platane/snk's SVG-only v3 action, pinned to inspected commit d8f6715049803e982ee5ff501b6b9b7d5deeb09b, and checkout v4 pinned to 11d5960a326750d5838078e36cf38b85af677262.
- Read the repository owner's current contribution graph using the built-in action token. No personal access token or additional secret is required.
- Regenerate the exact existing README image path and preserve the purple snake / dark green palette from the upload. Keep the credit and page layout unchanged.
- Commit only the generated SVG as github-actions[bot] and skip the commit when unchanged. Generated commits do not impersonate the user or manufacture personal contribution activity.
- Give contents:write only to the refresh job for publishing this repository's image. Serialize runs, time out after ten minutes, rebase onto current main before publishing, and never force-push.
- Scheduled runs can be delayed by GitHub; no exact-time guarantee. Initial execution is triggered by installing the workflow, avoiding a separate dispatch capability requirement.

- Initial validation succeeded: Actions run https://github.com/jlcuenca00/jlcuenca00/actions/runs/51809291715 completed successfully, including generation and publishing. Verified the updated SVG on main and the github-actions[bot] refresh commit.


## 2026-12-26 — Currently building line

- User approved adding a single currently-building sentence while retaining the hero-focused layout.
- Add a compact centered line immediately beneath the hero: “Currently building: Money Tracker and a typing roguelite.” Link each name directly to its repository.
- Checked both project README files: Money Tracker is an Android beta and Typing Roguelite is a Godot prototype. Do not imply either is a finished release.
- Keep the snake, attribution, eight technology links, footer typography, and pinned repositories unchanged.
- Validate the added sentence and both link destinations through GitHub readback.


## 2026-12-26 — Dedicated currently-building section

- User found the single status line too basic and requested a dedicated section below the main links. This supersedes the previous line-only placement.
- Remove the sentence beneath the hero. Add a Currently building heading and two equal-width project panels after Portfolio / Photos & films / Email.
- Show linked project names, honest beta/prototype statuses, short descriptions, and technology tags. Use the project scope checked in the previous update; avoid release promises, percentages, or artificial live-status indicators.
- Preserve the hero, daily-refreshing snake, attribution, stack documentation links, and footer typography. Pinned repositories remain unchanged.
- Validate that the old line is absent, the new section follows the footer, and both repository links are retained.


## 2026-12-26 — Style the currently-building section

- User requested styling beyond the basic heading and HTML table.
- Replace the table with two full-width, clickable SVG project panels and a custom section heading. Keep this section below the main links.
- Match the existing hero's Space Grotesk typography and GitHub-like neutral palette. Use stronger project titles, small monospaced beta/prototype labels, quiet dividers, and restrained technology lines. Avoid gradients, neon colors, fake progress bars, or additional looping animations.
- Supply separate mobile assets with larger relative text and deliberate line wrapping; desktop and mobile panels retain the same status and scope.
- Outline text for predictable font rendering. Each full panel is wrapped in a native repository link and has a descriptive alt label.
- Preserve all content above this section, including the snake automation, creator credit, stack links, and footer.
- Commit scripts/build_project_panels.py for regeneration. Validation: parsed all six SVG files, checked asset references and both native repository destinations, and verified published README readback. No live browser visual check was performed for this revision.


## 2026-12-26 — Repository-audited stack and open project layout

- User selected https://github.com/whatastickleydude as the stack-format reference and authorized a surprise redesign of Currently building. Read the actual profile README: the technology treatment is a dense set of rectangular, colored, icon-plus-name badges using Shields' for-the-badge format.
- Adopt that formatting principle with 21 local SVG badges. Preserve the original eight technologies; add HTML, CSS, JavaScript, Python, GDScript, React, Tailwind CSS, Alpine.js, Flask, Vite, SQLite, Git, and GitHub Actions. These indicate technologies used in the user's own projects, not proficiency ratings.
- Evidence: DAR-LTCMS/README.md, composer.json and package.json establish Laravel/PHP/PostgreSQL/Blade/Tailwind/Alpine/Vite; wordspace/package.json establishes React/JavaScript/Vite; flask-activity/requirements.txt establishes Flask/Python; budget-tracker/pubspec.yaml and README.md establish Flutter/Dart/Riverpod/Drift/SQLite; typing-roguelite/README.md and game/project.godot establish Godot/GDScript; cotw-live-tracker/README.md establishes C#/.NET/WPF; jlcuenca00.github.io/README.md establishes HTML/CSS/JavaScript/Git/GitHub Pages; the existing profile workflow establishes GitHub Actions.
- Do not inflate the list with dependencies from forked repositories or disclose private project names. Riverpod and Drift remain in the Money Tracker description rather than adding a badge for every library.
- Each badge links to official documentation or an introduction, has an accessible name, and wraps naturally inside one centered paragraph. Host the badges in this repository to remove live Shields/icon-service dependencies and avoid the earlier comma-in-srcset issue. Use Simple Icons geometry, with an attributed Skill Icons fallback for C#. Outline labels in bold sans-serif.
- Replace uniform project panels with open, numbered Space Grotesk project titles and native first-person descriptions. Keep the section below the main links. Use an unmodified earlier UI study from budget-tracker/docs/entry-idle-390-light.png, explicitly labeled as an earlier study rather than the latest beta.
- The roguelite includes an original mechanic sketch based on game/data/combat/weapons.json: word_complete triggers the shotgun's five projectiles. This is an explanatory diagram, explicitly identified in alt text, not fabricated gameplay footage or a live game state.
- Keep hero, snake automation, credit, footer links, pinned repositories, and unrelated existing files unchanged. Commit the generator and stack manifest for maintenance. Preserve earlier unused assets rather than deleting history.
- Validation: parsed all new SVGs as XML; checked 21 badge links, source-backed names, preserved upper sections, and absence of old project-panel references. Inspected rendered React badge and mobile mechanic sketch locally. Local browser runtime was unavailable; GitHub-rendered validation is recorded separately after publishing.

- GitHub-rendered candidate inspection showed all icons, linked labels, project titles, the UI screenshot and mechanic sketch. Fixed Markdown's blank-line paragraph splitting within the badge block so the complete stack wraps as one centered collection. Desktop light mode inspected; mobile and dark variants checked in source, not visually exercised.


## 2026-12-26 — Compact terminal replacement

- User approved replacing the rejected oversized project layout with a compact terminal-style Currently building section. Keep all 21 stack badges unchanged.
- Remove the UI screenshot, large numbered project headings, mechanic sketch and long descriptions from the visible README. Retain unrelated assets and generators in the repository.
- Use one responsive, theme-aware terminal SVG: a small prompt/header, two project names with honest beta/prototype statuses, short descriptions, and one subtle blinking cursor. Respect prefers-reduced-motion by keeping the cursor static.
- Keep native repository links directly beneath the graphic because anchors inside an SVG displayed as an image are not interactive. Supply meaningful alt text and a separate mobile composition with readable text and explicit line breaks.
- Use system monospace text with no external font requests. Commit scripts/build_terminal.py; it regenerates both SVGs using only Python's standard library.
- Validation: both SVGs parsed as XML; checked mobile label/status spacing and 21 unchanged stack badges. README prefix through the main links remains byte-for-byte identical. Published readback is verified after the expected-head update.


## 2026-12-26 — Links inside the terminal project rows

- User requested that project links be on the project entries themselves, removing the separate links below the terminal.
- Split the terminal graphic into header and two cropped project rows. Wrap each entire project row in a native HTML anchor pointing to its own repository. Both the name and description are now within the clickable area, supporting keyboard focus and activation.
- Place the three rows inside one native table to retain a compact terminal boundary. Remove the standalone Money Tracker / Typing Roguelite links below the terminal. Preserve the monospace text, statuses, cursor animation, reduced-motion rule and responsive crops.
- Update scripts/build_terminal.py to regenerate all six segment assets. Keep the 21 badges, main links, hero and snake unchanged.
- Validation: parsed all six SVGs; checked row crop boundaries, individual repository anchors and the absence of the previous outside link paragraph. Verify published README by exact readback.


## 2026-12-26 — Restrained project background accents

- User requested subtle background styling for each terminal project entry.
- Add a 5.5%-opacity teal wash to Money Tracker and muted violet wash to Typing Roguelite. A narrow 2px edge marker at 28% opacity gives each row a quiet identity.
- Use translucent fills so the existing GitHub light/dark table background still dominates. Avoid patterns, shadows, extra labels, or new motion.
- Apply identical accents to desktop and mobile row assets. Preserve all existing text, crop dimensions, clickable row anchors, cursor behavior, header, README and 21 stack badges.
- Update scripts/build_terminal.py for reproducible regeneration.
- Validation: parsed all four modified project SVGs; checked the two added background rectangles, unchanged viewBox dimensions, and matching treatment in both sizes. Verify assets and unchanged README through published readback. No live browser check claimed.


## 2026-12-26 — Project-specific background textures

- User clarified that each project needs subtle related texture and objects, beyond a colored fill.
- Money Tracker: add fine ledger ruling, dashed columns, a lightly tilted receipt outline with a torn edge, and stacked coin outlines.
- Typing Roguelite: add a faint arena grid, small diamond-shaped enemy pixels, a targeting mark and keyboard key outlines.
- Draw original SVG linework rather than stock artwork or fabricated screenshots. These are decorative motifs, not financial records, actual game captures or interactive controls.
- Fade all motifs toward the text area with a horizontal mask. Keep them static and low contrast, behind the existing text; retain the previous quiet tint and edge accent.
- Apply the treatment to desktop and mobile crops without changing row dimensions, labels, status text, cursor, links, header, README or technology badges.
- Validation: parsed all four SVGs, checked masks and self-contained definitions, and visually inspected rendered desktop Money Tracker and mobile roguelite proofs on white. Text remained readable. Verify changed files and unchanged README through GitHub readback.


## 2026-12-27 — Remove decorative backgrounds and match repository names

- User clarified that the rejected part was the Currently building backgrounds, not the section itself. Retain the section and both in-row repository links.
- Remove all custom tint, colored edge markers, receipt/coin/ledger motifs and game/keyboard textures. Use transparent row images over GitHub's native table styling.
- Rename the visible money-tracker entry to budget-tracker, matching https://github.com/jlcuenca00/budget-tracker . Keep typing-roguelite exactly matching its repository name. Align native link titles, image alternative text and SVG titles/descriptions.
- Generate newly named terminal-budget-tracker and terminal-typing-roguelite assets for desktop and mobile so the current README no longer references the old textured project SVGs.
- Preserve project descriptions, statuses, cursor animation/reduced-motion fallback, dimensions, stack badges, hero, snake and main links.
- Validation: parsed all six SVGs; confirmed that decorative definitions, masks, fills and motifs are absent and the only direct rectangle is the cursor. Checked repository naming and both native project anchors. Verify publication by exact README and asset readback.


## 2026-12-29 — Dev timeline

- User selected a dev timeline as an addition focused on their development journey.
- Add a compact vertical timeline below the existing Currently building section. Keep the current section and all content above it intact.
- Include five public, non-fork repositories with exact repository names: flask-activity, DAR-LTCMS, wordspace, typing-roguelite and budget-tracker. Link each visible row directly to its repository, including its name and skill description.
- Use a 2025 marker for Flask exercises and one 2026 marker for the subsequent project group. Years follow verified public repository creation metadata; do not imply graduation dates, finished releases, expertise levels, or exact dates when the user first learned a technology.
- Repository creation timestamps checked: flask-activity 2025-04-06; DAR-LTCMS 2026-02-05; wordspace 2026-08-31; typing-roguelite 2026-09-26; budget-tracker 2026-12-06. Initial-day commit history confirms Flask, Wordspace, Typing Roguelite and Budget Tracker activity; DAR-LTCMS had no commits on its creation day in the current history, so no creation-day development milestone is asserted.
- Descriptions are grounded in the current READMEs and flask-activity/requirements.txt: Flask web exercises; Laravel/PostgreSQL workflows for DAR; React typing feedback and local drafts; Godot combat/upgrades/balance; Flutter state/local persistence.
- Match the existing terminal typography and neutral light/dark palette. Use thin connectors and small nodes; omit decorative backgrounds, personal hobbies, achievements not evidenced in the repositories, and extra animations.
- Provide separate mobile compositions with readable line breaks and native HTML anchors around each entry. Commit scripts/build_timeline.py for standard-library regeneration.
- Validation: parsed all 12 generated SVGs; visually inspected a desktop middle row and mobile final row; checked the five repository destinations and unchanged existing README prefix. Verify publication by exact readback. No live-browser inspection claimed.


## 2026-12-29 — Remove dev timeline

- User rejected the timeline and requested its removal, while asking for another addition to consider.
- Remove only the timeline table and its preceding spacer from the visible README. Keep Currently building, the hero, snake, 21 stack badges and main links unchanged.
- Retain unused timeline assets and generator for history; do not introduce a replacement section without the user's choice.
- Validation: confirmed no timeline asset references remain and the existing project rows remain. Verify exact README readback after updating main.


## 2026-12-29 — Latest milestone

- User approved adding one compact Latest milestone entry after rejecting the dev timeline.
- Inspect recent commits in budget-tracker, typing-roguelite and DAR-LTCMS. Select typing-roguelite commit 968c9723340b76b159ffe217967de392a618879e, dated 2026-12-21, “Freeze combat on death and verify core regression paths.”
- Read the commit diff and its decisionlog.md entry. The implementation returns before outstanding attacks after lethal contact, and expanded tests cover death/run summaries, Tab/F6 controls and XP retention.
- Add a small monospace section label, one linked milestone title, the actual commit date and one concrete sentence. Link directly to https://github.com/jlcuenca00/typing-roguelite/commit/968c9723340b76b159ffe217967de392a618879e . Do not imply a final game release or claim tests were rerun during this README edit.
- Treat this as a manually curated milestone, not an automated activity feed. No new workflow or external image service.
- Preserve Currently building, all existing links, the hero, snake and 21 stack badges. Do not restore the rejected timeline or decorative backgrounds.
- Validation: verify exact README readback, milestone destination, date and unchanged prior README content. Update main with an expected-head check and no force.


## 2026-12-29 — Streamline profile after content review

- User clarified that “proceed with your recommendation” referred to the GitHub profile recommendations from the README research discussion.
- Remove the Latest milestone section: the combat maintenance fix is better represented in its project's commit history than as a profile-level achievement.
- Keep the hero, contribution snake and credit, 21 stack badges, portfolio/creative/email links, and compact Currently building section with native repository anchors. Do not add another replacement section.
- Leave pinned repository settings and project repository READMEs unchanged; improving those can be a separate scoped task.
- Validation: checked 21 stack badge references, both project rows and unchanged README prefix; verify exact published readback after an expected-head, non-force main update.


## 2026-12-29 — Short hero introduction

- User approved the proposed introduction beneath the name: “I’m an IT student building web systems, mobile apps, and game prototypes. I’m interested in making everyday tools simpler and interactions feel better.”
- Add the exact two sentences as stationary Space Grotesk text within the hero. Keep the existing name, metadata, rotating roles, 21-second animation pacing and reduced-motion behavior.
- Increase hero height to accommodate the introduction: two lines on desktop and four deliberately wrapped lines on mobile. Use the same neutral light/dark palette; add no section, slogan, decorative background or status widget.
- Update scripts/build_hero.py and add new hero-intro.svg / hero-intro-mobile.svg paths so the README references freshly named assets. Update image alternative text with the introduction.
- Preserve the rest of README, including the snake, 21 stack badges, main links and Currently building.
- Validation: parsed both SVGs, confirmed text, preserved animation timing and reduced-motion CSS, and visually inspected desktop and mobile rendered proofs for wrapping and spacing. Verify exact published file readbacks after updating main with an expected-head check.


## 2027-01-01 — Résumé link in the profile footer

- Add a native link to the existing public résumé at https://jlcuenca00.github.io/developer/resume.pdf beside the portfolio link.
- Verified the portfolio repository contains developer/resume.pdf and the live URL returns HTTP 200 with a PDF signature. Do not copy or publish a new résumé file.
- Generate an outlined Space Grotesk Résumé label on the same 24px canvas as the other footer labels; include the PDF format in accessible alt/title text.
- Update scripts/build_text_links.py for regeneration. Preserve current project rows, hero, snake and 21 stack badges.
- Validation: parsed the new SVG and checked the live PDF and footer anchor. Verify published content after the final branch update.


## 2027-01-01 — Reserve stack badge layout space

- Add intrinsic width attributes to all 21 technology images, keeping their existing 28px height.
- Read each actual SVG width from the current repository instead of estimating label lengths. The rendered badge sizes, order, names, colors and documentation URLs stay the same.
- Explicit image dimensions let browsers reserve the badge footprints while assets load, reducing layout movement in the stack section. Responsive image sizing still follows GitHub rendering.
- Validation: matched exactly 21 badges to measured SVG dimensions and preserved every existing anchor. This is a markup improvement; no browser performance measurement is claimed.


## 2027-01-01 — Compact four-link footer spacing

- The résumé makes the footer four links wide. Replace the three 24px separator canvases with 12px canvases while retaining a 24px height.
- Keep each middle dot at the vertical center (y=12), with the same 1.5px radius and neutral light/dark colors. This reduces separator space by 36px without shrinking or restyling the link labels.
- Keep separators decorative with empty alt text and picture wrappers. The row can still wrap naturally on very narrow screens.
- Add separator generation to scripts/build_text_links.py for consistent future output.
- Validation: checked all three replacements and SVG geometry; retain the four original link labels and destinations, including the new résumé URL.


## 2027-01-01 — Refresh profile maintenance instructions

- SETUP.md still documented the old eight-icon stack, hero-intro-free dimensions and 15-second animation. Replace those stale instructions with the current active file map, 21-second hero, 21 badge assets, linked terminal rows and four-link footer.
- Document targeted generator commands, local font prerequisites, résumé source ownership, intrinsic badge dimensions and compact separator geometry.
- Retain accurate snake schedule/manual-refresh instructions and distinguish scheduled bot updates from the user's authored commits. Identify obsolete artwork and preview files without deleting them.
- Validation: cross-checked instructions against the current generator sources, workflow and final README references. No workflow, token, repository visibility or project-content changes.


## 2027-01-03 — Clarify contribution animation alt text

Describe the snake as a visualization of the GitHub contribution calendar in its alt text.


## 2027-01-03 — Consolidate footer generator entry point

Generate the footer labels and separator from a single script entry point.


## 2027-01-03 — Add source markers for profile sections

Mark the hero and current work in README source so they are easier to find when editing.


## 2027-01-03 — Clarify project link descriptions

Give the two project links descriptive tooltips that identify the app and game.
