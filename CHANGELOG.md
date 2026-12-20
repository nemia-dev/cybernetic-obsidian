# Cybernetic changelog

## Mobile File Explorer Fix — 2026-12-20

The mobile drawer fade now runs on the active drawer tab wrapper instead of the view container. Animating the view container prevented Obsidian 1.12's virtualized mobile file explorer from rendering its rows. Obsidian 1.15, dark and light protocols, mobile motion opt-outs and desktop behavior are unchanged.

## 1.0.0 — 2026-12-08

- First stable release; visual baseline: 0.10.8.
- Retire ten network wallpapers; saved selections fall back to local ambient.
- Bundle license notices in the distributed stylesheet and preserve font bytes.
- Refresh installation, compatibility, attribution and release documentation.

## Development history (through 0.10.8)

## Validation Feedback — 0.10.8

Native error tooltips (including invalid filenames) and semantically marked warning notices/messages now use opaque red-tinted surfaces with high-contrast ink and a thin inset edge. The error colors follow the effective dark/light protocol independently of decorative palettes. The tooltip keeps its original chamfer and native placement; normal tooltips, hover effects and other error-token consumers remain unchanged. Tested against synthetic native error markup; verify in Obsidian.

## Tactical Hover Feedback — 0.10.7

Desktop pointer hover on unselected explorer rows keeps each folder's accent and uses a restrained tinted surface with stronger left/bottom edges. Selected rows retain the existing selection treatment. Native navigation icons receive a subtle inset highlight, and Advanced Tables uses consistent icon ink on tinted hover and solid press states. No changes to touch targets, palette definitions, logo, or typography. Existing motion transitions and opt-outs are retained; hover is pointer-gated, while table press states work on touch. Native Obsidian verification is required.

## Independent Boot Sequence — 0.10.6

The empty-tab logo now assembles in five independent SVG layers (brackets, outer frame, links, inner frame, core), followed by the wordmark, subtitle and actions. The original static artwork and sizing are restored after the finite animation. All palettes, motion speeds, reduced-motion and boot opt-outs remain supported. No JavaScript or additional assets. The sequence restarts when an empty view is newly created; returning to an existing cached view may not replay it.

## Rajdhani Typography — 0.10.5

Rajdhani is the new default typography profile for interface, headings and notes. Five unmodified supplied WOFF2 weights (300–700) are embedded as Base64, all with Polish glyphs. Prose uses Medium (500), headings use SemiBold (600), and code remains JetBrains Mono. Rajdhani has no native italic face; the browser can synthesize italic. Other typography profiles and native overrides remain available; if a profile was previously saved explicitly, select Rajdhani manually. The optional legacy font rebuild preserves the new embedded block. License: `licenses/rajdhani-OFL.txt`. No palette or geometry changes.

## System Typography — 0.10.4

Style Settings → Cybernetic typography → Typography profile: System (default; platform UI sans), Industrial (embedded IBM Plex Sans), Terminal (JetBrains Mono for notes with system interface), Original (the 0.10.3 embedded combination). The existing Original typography toggle still restores Obsidian's font settings and takes precedence over the new selector. New profiles explicitly use their selected fonts for normal note text in Reading View and Live Preview, headings and interface, while preserving JetBrains Mono for code. Raw Source Mode remains under native editor styling. The font profiles apply to both effective protocols and mobile; no additional font downloads or assets. Font metrics may naturally affect line wrapping. Native Obsidian testing remains necessary.

## Light Sidebar Seam Fix — 0.10.3

Desktop light protocols now use transparent Data Directory and vault footer backgrounds so the existing sidebar surface shows through the stepped separators. The line geometry, spacing, palette values, mobile styling and dark rules are unchanged. Tested using synthetic browser layouts; native Obsidian verification remains necessary.

## Dual Protocol System — 0.10.2

Style Settings → Cybernetic Color System now has two independent selectors: Color scheme (eight identities and Custom) and Protocol (Follow Appearance, Dark, Light). Follow Appearance is the default. Cybernetic Light is Titanium; Netrunner, Arasaka, Militech, Cyber Goth, Ghost, Amber Terminal and White Protocol each have a light counterpart. Silver and Arctic are retired as standalone choices. After upgrading from a standalone light preset, choose Cybernetic and Light explicitly; old light classes fall back to Titanium if the new protocol is not set. Existing dark scheme IDs and custom picker IDs are preserved. Custom Light has its own tertiary accent picker; its logo retains Titanium defaults. Folder spectra remain independent, with light-safe shared inks. Accent inks are darkened only when necessary for contrast. The protocol is a CSS visual override, not a change to native Appearance or plugin JavaScript mode detection. Dark wallpapers remain dark-only. Native Obsidian and device testing is required.

## Unified Color Scheme — 0.10.1 (historical)

Style Settings → Cybernetic Color System → Color scheme now contains every dark and light preset, including Custom for each mode and Follow Appearance. The former Light color scheme dropdown is removed; old light classes are accepted only in the native-light fallback. Explicit selection controls the Cybernetic CSS appearance independent of the native theme class; it does not change Obsidian's stored Appearance setting or plugin JS checks. Follow Appearance restores native mode selection. Light palettes have softer, differentiated surfaces, angular desktop landing actions, and a single stepped footer/header separator. Native Obsidian validation is still required.

## Light Protocol — 0.10.0 (historical preview)

Choose Light in Obsidian Appearance, then Style Settings → Light Protocol → Light color scheme. Titanium (default), Silver, Arctic, and Custom. Custom offers six color pickers; its logo and semantic folder colors retain Titanium defaults. Dark settings remain separate. Existing folder palette controls have light-safe variants. Dark wallpapers are disabled in light mode. Accent inks are darkened for contrast. Native Obsidian desktop/mobile testing remains necessary.

Local dark-theme fork of [cybrcore 1.1.0](https://github.com/cybrcore/cybr-obsidian), original author scherrer-txt, upstream revision `df139e1bccc77c1aee47b519e7c066d873042cce`.
Modified 2026-12-08. Distributed under GPL-3.0 (see LICENSE). Original credits and instructions: UPSTREAM-README.md.

## Folder Color System — 0.9.23

Style Settings → Folders → Folder palette adds Neon Spectrum (default), Tactical Spectrum, Cyberpunk Spectrum and Original. The presets color the first six root folders in displayed order, excluding root files and the vault placeholder, and inherit into descendants. They are independent of global color schemes. Original uses the actual previous default folder colors, while Individual colors (legacy) restores the existing per-position controls and any saved choices. Folder 7 and 8 retain legacy settings. Presets override old per-folder classes for the first six folders; explicit plugin inline color overrides are not removed. Mobile counts follow the folder accent when the preset is active. Geometry, surfaces, selection behavior and motion are unchanged. Synthetic browser checks cover both supported tree structures; native plugin behavior requires device verification.

## Final Polish — 0.9.22

Desktop Properties disclosure now has an independent inline slot and a 10 px start inset. Root file Diamonds use the UI accent; hovered, selected and active markers follow the row foreground. Nested files keep folder colors in the resting state. The CSS-only glitch now has three independent intensity and recurrence presets, an explicit opt-out, and a 240 ms staggered pulse. Editing and reduced motion disable the effect; embedded notes and classic document modes are excluded. The effect is a deterministic text-shadow/offset illusion, not a random shader or literal text slicing. Existing metadata pseudo-elements and document layout are retained. Native Obsidian/iOS behavior still requires device verification.

## Text Glitch Pulse — 0.9.21

Typed CSS color properties allow the existing chamfered button frames and surfaces to interpolate, including mobile raised header groups. More visible finite entrances, 220 ms button feedback, 240 ms Sector and a 1.02 s boot reveal. Mobile press scale is 0.96. Existing preferences, reduced-motion handling, layout and static shapes are retained. The native app still controls whether reused drawer/view elements enter again; no JavaScript.

## Motion System — 0.9.18

Optional CSS-only motion, enabled by default on desktop and mobile Tactical / Full HUD. Short button feedback, Sector fill crossfade, tree and menu entrances, and a staged empty-tab branding reveal. The logo remains a single embedded SVG; individual paths are not animated. The normal boot sequence is 720 ms; Fast and Slow use 0.7× and 1.5× timing. Style Settings provides master and per-group opt-outs. System reduced motion and classic / Minimal interface opt-outs are respected. Native dismissal, drawer positioning and gestures remain native; CSS cannot guarantee exit animations or replay when Obsidian reuses an existing view. No new assets, layout changes, or JavaScript.

## Mobile Button Shapes Hotfix — 0.9.17

Mobile native raised header controls and groups, including panel and overflow actions, receive complete six-edge frames. Navbar and drawer action buttons have quieter chamfered surfaces and an accent frame on interaction. Nested controls in raised groups remain transparent to avoid overlapping frames. Native geometry, disabled states, classic/Minimal opt-outs and the rest of the theme are retained. Synthetic browser checks only; verify on device.

## Mobile Shape Language — 0.9.16

Mobile Tactical / Full HUD add flat chamfered landing actions, compact header icon shapes, top-cut navigation and drawer action strips, stepped Data Directory rule, outlined Properties and chamfered tab thumbnails. Geometric hard-stop CSS layers draw the surfaces and diagonal edges; no visible gradients or external assets. Native touch sizes, mobile landing offset, Properties disclosure layout and desktop rules are retained. The mobile, original interface, Minimal and relevant document/landing opt-outs remain in place. Iconize assets are unchanged. Synthetic browser validation only; check native drawer and tab switcher markup on Android/iOS.

## Mobile Landing & Properties Hotfix — 0.9.15

Mobile document metadata headings keep the native disclosure in a dedicated inline flex slot, aligned with the title. The empty view uses top padding on its scrollable pane (56–112 px in portrait-sized viewports, 12 px at heights up to 500 px) rather than relying on a container margin. Branding, native collapse handlers, existing palettes and desktop CSS remain unchanged. Synthetic browser checks only; verify on device.

## Mobile Tactical Refinement — 0.9.14

Mobile-only refinement: flat Tactical folder panels, smaller Sector/Diamond markers, preserved Iconize layout, clearer landing actions, neutral navigation controls, unclipped menus and restrained editor scrollbar. Native positions and touch gestures remain unchanged. Tab previews retain their native layout; title wrapping is enabled. No changes to desktop modules. Synthetic Chromium tests only; verify on Android/iOS. Iconize missing-icon text requires plugin-side verification.

## Native Disclosure Layout Hotfix — 0.9.13

Desktop Tactical and Full HUD move the folder disclosure into normal flex flow, overriding absolute offsets and negative margins, with a 6 px trailing gap. Root inset and marker sizes are retained. The fix is scoped to folder rows; files, nested indentation guides, footer and palettes are unchanged. Tested against synthetic native-like absolute and negative-margin layouts, not an actual Obsidian installation.

## Iconize Spacing Hotfix — 0.9.12

Desktop Tactical and Full HUD reserve a dedicated 28 px root / 24 px nested disclosure slot for the existing 18 px Sector, with a 6 px trailing gap and the existing 4 px root inset. Leading margins on adjacent Iconize icons are reset locally to avoid overlap. Diamond sizes, nested indentation, footer, folder geometry and colors remain unchanged. The native disclosure control and Iconize artwork are preserved. Synthetic Chromium tests cover constrained disclosure controls and both direct-sibling and title-contained icons; actual Obsidian rendering still requires confirmation.

## Explorer Proportions — 0.9.11

Desktop Tactical and Full HUD reduce Diamond markers to 12 px, retain 18 px Sector markers with a 4 px inset at the root folders, and compact nested levels to a 7 px start margin plus 3 px start padding. The vault footer uses 24 px top padding (15 px beyond the stepped rule), 10 px bottom padding and a 62 px minimum height to avoid squeezing the native controls. Separator geometry, action strip, Iconize and the existing folder disclosure states are unchanged. Minimal, Original interface and mobile modes retain their prior values. Verified with synthetic Chromium fixtures; native Obsidian rendering still requires visual confirmation.

## Explorer Spacing — 0.9.10

Desktop Tactical and Full HUD add 6 px top padding to the end-aligned action strip and set vault footer top padding to 16 px (7 px beyond the stepped rule). Sector icons use an 18 px box and Diamond markers a 16 px box, with tighter SVG viewBoxes for more visible geometry. Native disclosure states, Iconize, flat folder surfaces and separator geometry are preserved. Minimal, Original interface and mobile modes are unchanged.

## Hierarchy Refinement — 0.9.9

Desktop Tactical and Full HUD replace native folder disclosure arrows with a fixed-angle Sector: outlined when collapsed and filled when expanded. Files receive a small outlined Diamond, inheriting their parent folder color (or the palette accent at root). Markers are embedded SVG masks; no gradients, external assets or JavaScript are introduced. Native folder controls and separate Iconize icons remain intact. The red trailing /// is removed from Data Directory. Existing stepped separators, folder surfaces, Minimal, Original interface and mobile modes are retained. The new markers have been designed for native disclosure SVG markup; verify in Obsidian with your installed Iconize version.

## File Explorer Refinement — 0.9.8

Desktop Tactical and Full HUD share one stepped separator geometry (76 px before the bend, 9 px chamfer) and the same color at the Data Directory header and vault footer. Both descend in the same direction. The native action strip is end-aligned with Flexbox, without offset margins. Top-level sector rows use solid palette-aware surfaces instead of gradients, retain their chamfered silhouette and colored rails, and have subdued lower edges and transparent count backgrounds. The trailing /// accent is quieter. Native folder colors, selection, editing, drag/drop, icons and spacing are preserved. Minimal, Original interface and mobile modes retain their previous appearance. Other panels and optional global wallpaper gradients are unchanged.

## Data Registry Refinement — 0.9.7

Bases and Dataview tables now use subdued palette-aware row and column separators, low-contrast alternating surfaces, soft hover fills and a clearer header. Both native Bases variables and inherited generic table variables are scoped to Bases; Dataview table-cell selectors also cover embedded Markdown views. Standard Markdown tables, Properties, Calendar, existing opt-outs, row sizing and native editing are unchanged. Tested against a synthetic Chromium fixture, not an actual Obsidian installation.

## Interaction Consistency — 0.9.6

Desktop interaction tokens now follow the current secondary accent rather than the inherited blue hover palette. Inactive tabs use a subtle accent tint; active tabs keep their primary fill, including stacked tabs. Native keyboard focus on icon controls is visible. Context menus paint all six chamfered edges with CSS background layers rather than clipping a rectangular shadow, with no change to positioning, item spacing or scroll behavior. The original interface and mobile opt-outs are retained. The Calendar, dialog action fix, folder colors, document styles, and Bases/Dataview tables are not redesigned in this release.

## Calendar Outline Hotfix — 0.9.5

The current-day cell now paints its full chamfered outline, including the two diagonal edges, instead of clipping a rectangular inset shadow. The existing active-day fill, hover colors, classic Calendar opt-out, cell dimensions and native controls are unchanged.

## Dialog Action Refinement — 0.9.4

Native modal action rows now use a continuous two-layer chamfered outline, consistent solid primary and destructive buttons, palette-aware hover/pressed states, visible keyboard focus and subdued disabled states. Other controls and original interface opt-out are unchanged.

## Interface Consistency — 0.9.3

Desktop Tactical and Full HUD add a small Calendar label and matching labels to supported right-sidebar views when a native navigation header is present. The vault switcher receives a stepped top rule. Main Markdown scrollbars use a subdued primary accent and brighter hover. Standalone Markdown Properties have painted chamfered corners, without clipping the container, inputs or CONTENT separator. Inactive Live Preview line numbers are brighter. Mobile, Minimal and original interface opt-outs are unchanged; document and Calendar opt-outs are respected. Calendar styling uses its documented `#calendar-container` scope. No new settings, assets or dependencies.

## Structural Refinement — 0.9.2

Tactical (default) and Full HUD use a slim palette-aware divider at each open sidebar, with a short center grip accent on the native resize handle. Sidebar surfaces receive a very subtle tint. DATA DIRECTORY adds a narrow leading accent, a small trailing /// and a stepped underline. Existing folder counts, ribbon and vault-profile separation receive small visual refinements. No new layout wrappers or background patterns are introduced. Minimal, Original interface styling and mobile keep the previous behavior. Native handle dimensions and positioning are untouched. Plugin-rendered counts may vary with plugin markup. The landing, documents, Canvas, graph, font binaries and palettes are unchanged.

## Refined Emblem — 0.9.1

The empty-tab emblem uses a refined symmetric vector design with chamfered brackets, recessed octagonal frame details and a balanced red core. The SVG is embedded in the stylesheet with a transparent background. All eight built-in palettes retain their existing emblem colors; Custom retains the default emblem colors as before. Desktop and mobile dimensions, positioning and other interface styling are unchanged.

## Stabilization & Optimization — 0.9.0

The accepted 0.8.3 appearance is the baseline. This release consolidates proven redundant CSS, fixes a duplicate Black setting and a description typo, and groups existing settings by purpose without changing their IDs or defaults. **UI → Reduced visual effects** (off by default) disables backdrop blur on dialogs, tooltips and popovers. The embedded font module is byte-for-byte unchanged.

For developers: `python scripts/build.py --check` checks generated CSS; `python -m pip install -r requirements-dev.txt` installs validation dependencies; `python scripts/validate.py` validates CSS, settings, manifest and fonts; `python scripts/release.py` validates and produces a reproducible ZIP. The build remains offline and dependency-free; validation requires the development dependencies. A GitHub Actions workflow is included. See [the audit and release checklist](docs/stabilization.md) for known limits and [development notes](docs/development.md) for cascade and token ownership.

## Document Interface — 0.8.3

Tactical Division separates the real inline title, native Properties and content in standalone Markdown notes. A static DOCUMENT // label, palette-aware stepped title divider, compact cyan-accented metadata panel, CONTENT // separator and subtle Live Preview gutter preserve native editing and the existing heading styles. The separator follows visible Properties, or the title in notes without Properties and in Reading View when the theme's Hide Properties in Reading View setting is enabled. Hidden states controlled by other plugins may vary. Canvas, embedded notes and raw Source Mode are not restyled. No metadata or text is inserted into the note. Use Style Settings → Cybernetic Document Interface → Original document header to disable the new layer. Original Properties styling retains its previous panel styling. Mobile uses shorter title dividers and respects the existing mobile opt-out.

## Interface Expansion — 0.8.2

Tactical is the default desktop preset: top-level folder sector surfaces and color rails, a Data Directory label, colored nested guides, minimal ribbon highlights, outlined inactive main tabs, vault-profile separation and a neutral segmented status bar. Minimal restores the 0.8.1 appearance; Full HUD strengthens folder and tab borders and adds ribbon button surfaces. Select under Style Settings → Cybernetic Interface Expansion → Interface preset. This layer respects the existing Original interface styling opt-out, does not alter mobile styling, and retains native filenames, controls and interaction states. Count badges target existing flair/count elements when available; the theme does not calculate counts or add new actions. Native plugin-specific count styling may vary. No JavaScript or new dependency is required.

## Mobile Interface — 0.8.0

The mobile-only layer activates on Obsidian's `is-mobile`, `is-phone` or `is-tablet` body classes in dark mode. It uses palette-aware opaque drawer and toolbar surfaces, 44px minimum touch rows (38px with Compact mobile controls), larger UI labels, smaller phone headings, responsive landing branding, and neutral non-blurred dialogs. Reading-view tables and code blocks can scroll horizontally. Existing native positioning, gestures and keyboard handling are retained. The native interface on newer mobile builds reads theme variables; its system controls may not match the WebView styling exactly.

Style Settings → **Cybernetic Mobile Interface** → **Original mobile styling** disables the new layer; **Compact mobile controls** reduces row height and branding. Desktop and embedded fonts are unchanged. Tested using a browser fixture, not a real Obsidian Android/iOS installation. Test on a phone and tablet, with the keyboard open, in portrait and landscape.

## Installation

Copy the Cybernetic directory into your vault's `.obsidian/themes/`. Select Cybernetic in Settings → Appearance. Use dark mode. With the optional Style Settings plugin, select Wallpaper → Local ambient (default, offline) or Samurai (smooth, offline), Wallpaper intensity → Medium (65%). Existing settings may be inherited, so change Wallpaper from None and intensity from Soft if needed. Original cybrcore settings ID is retained. Markdown uses an automatic semantic palette: neutral body text, colored headings and links, yellow bold text, violet italics and cyan inline code. The temporary body-text selector was removed. Original online wallpapers require network access. The local ambient option requires no downloads.

## Graph View — Netrunner Network

Graph View and Local Graph use a low-contrast technical grid, cyan note nodes, red focused nodes, green tag nodes, violet attachments, salmon unresolved nodes and readable neutral labels. Native user-defined graph color groups and display settings are not changed. The graph settings panel uses an opaque technical surface and cyan accents. Style Settings → Cybernetic graph styling offers **Hide network grid** and **Original graph styling**. The grid depends on the native graph surface being transparent; the WebGL renderer is not modified. No extra plugin or downloads are required. Canvas has its own styling described below.

## Canvas — Tactical Board

Canvas uses a subtle native dot grid, dark chamfered cards with colored frames, and cyan control accents. The six native node colors set the frame and title color. An existing first Markdown heading (H1–H3) or native inline title becomes a colored header; plain cards have a thin color rail. Default edges are cyan; explicit edge colors, routing, native control placement and interaction paths remain unchanged. Groups and custom-color cards retain the native shape. Style Settings → Cybernetic canvas styling offers Hide tactical grid and Original canvas styling.

## Data Registry — Properties, Bases, Calendar

Properties uses a dark technical metadata panel, cyan keys, neutral values and subtle row separators. Bases uses its documented CSS variables for tables, cards and active cells, preserving native editing and sizing. Calendar uses stable #calendar-container selectors, a neutral day palette, cyan note days, green today and red selected date (using theme accents). Calendar requires the community Calendar plugin; Bases requires an Obsidian version with the core Bases plugin. Each area has an opt-out under Style Settings → Cybernetic data registry. No plugins are installed by the theme.

## Interface System — Quick Access, Data Hierarchy, System Configuration

Native prompts receive a terminal-inspired header, cyan selection and readable query text. The file explorer retains folder colors and native nesting, with neutral file names and cyan active items. Search and backlinks receive data-retrieval styling. Settings, dialogs, toggles, menus, notices, dropdowns, and small UI details receive a consistent HUD palette. Empty tabs show a static Cybernetic emblem and title above the existing native actions, with no fabricated live status or added commands. Style Settings → Cybernetic interface system offers Original interface styling and Minimal empty tab. No JavaScript, plugin, remote branding asset or change to Canvas/Graph positioning is required. Native layout and actual status/counts are preserved; exact selector coverage depends on the Obsidian version.

## Typography — offline fonts

The prebuilt stylesheet embeds WOFF2 faces as Base64 data URLs; no font installation or network request is needed. The prebuilt display fallback is IBM Plex Sans Condensed (Oxanium could not be fetched in the packaging environment), the body and UI use IBM Plex Sans, and code uses JetBrains Mono. Each embedded face includes Polish letters; the sans and mono families include normal and italic variants. All converted font faces have project-specific family names. Fonts remain under SIL OFL 1.1 (see `licenses/`); the theme CSS remains GPL-3.0 apart from the separately licensed font data.

To build the intended Oxanium / IBM Plex Sans / JetBrains Mono variable-font combination, run from the Cybernetic directory:

```powershell
uv run scripts/build_fonts.py
```

This downloads the upstream font sources and their licenses, checks Polish character coverage, converts the fonts to WOFF2, and replaces the marked embedded font block in `src/70-embedded-fonts.css` and rebuilds `theme.css`. Internet access is needed for this optional build step, not for using the resulting theme. Python 3.10+ and uv are required. Alternatively, install `fonttools[woff]` and `brotli` and run `python scripts/build_fonts.py`. The build script has not been tested end-to-end against the network in the packaging environment.

Style Settings → Cybernetic typography → Original typography restores the old font behavior; Use body font for headings and branding disables the separate display face. The embedded body face is applied directly to Live Preview prose, so it takes precedence over the Obsidian text-font override in that mode. Original typography restores the native behavior. Other native font variables continue to respect Obsidian overrides. The separate display styling can be disabled independently.

## Color System (0.6.0)

In Style Settings, open **Cybernetic Color System**. Choose Cybernetic (legacy/default), Netrunner, Arasaka, Militech, Cyber Goth, Ghost, Amber Terminal, White Protocol, or Custom. Presets take precedence over older primary/secondary/tertiary and heading accent selections; returning to Cybernetic restores those selections. Custom uses the four color pickers (choose readable light accents); its emblem retains the original brand colors. Semantic callout colors, explicitly assigned Canvas colors, and explicit folder colors remain intact (folder choices tied to primary/secondary/tertiary follow the palette).

Choose one of six ambient gradient styles; the existing Wallpaper intensity setting controls opacity. Gradient choices apply only to Local ambient and Samurai, not remote wallpapers or the existing Solid Background setting. Blackout forces full opacity for ambient backgrounds.

### Development

The distributed `theme.css` is self-contained. Edit the ordered CSS modules in `src/`, then run `python scripts/build.py` (no network or dependencies). `uv run scripts/build_fonts.py` is optional and downloads fonts during development, updates the embedded-font CSS module, and rebuilds the final stylesheet. The bundled display font is still IBM Plex Sans Condensed, not Oxanium. Font licenses are unchanged. Keep both source and generated CSS when distributing a modified version.

## Changes

- 0.8.1: fixed low-contrast selected Omnisearch results: readable text, yellow match highlights and palette-aware icons.

- 0.8.0: added mobile-only responsive typography, touch navigation, drawers, dialogs, landing screen and compact/classic options.

- 0.6.0: seven alternative presets, custom accents and ambient color, six ambient shapes, palette-aware visual layers, and modular offline CSS build. No intentional geometry or typography changes.

- 0.5.8: added bottom spacing for H2–H4 in Live Preview and Reading View; retained the H2 underline position. H1, H5, H6 and Source Mode are unchanged.
- 0.5.7: explicitly separated proportional Live Preview prose from monospaced code, frontmatter and line numbers. Source Mode, Reading View and display headings keep their existing styling.
- 0.5.6: added embedded offline typography, original typography toggle, optional display-font toggle and a reproducible font build script. The prebuilt display font is IBM Plex Sans Condensed pending Oxanium acquisition.

- 0.5.5: Crimson Horizon replaces the default offline ambient gradient (including the Samurai alias): a subdued burgundy upper edge fading vertically into near-black by 55% of the window height. Existing wallpaper intensity settings and alternate wallpapers are unchanged.
- 0.5.4: moved the empty-tab landing group higher using a bounded responsive top margin, retaining the existing branding scale and scroll behavior.

- 0.5.3: vertically centers and compacts the enlarged landing screen, preserving native actions. Changes the legacy Folder 4 gray/default class to amber so existing settings inherit the new color; Light gray is separately selectable.

- 0.5.2: changed the top-level Alchemia folder to a warmer alchemical gold tone and replaced the red modal backdrop with a dark neutral overlay, especially improving the command palette.
- 0.5.1: enlarged the branded empty-tab landing screen. The emblem, CYBERNETIC title, subtitle and native action list now use a larger scale and a wider centered layout for better presence on big displays.
- 0.5.0: added Interface System for prompts, explorer, search/backlinks, settings, dialogs, empty tabs, menus, notifications and scoped UI details; preserved previous document, Canvas, graph and registry rules.

- 0.4.0: added Data Registry styling for Properties, Bases and Calendar. Canvas and Graph View retained unchanged.

- 0.3.2: added chamfered card frames, native palette mapping, tinted title strips from real Markdown headings or inline note titles, and cyan default edges. Retained the 0.3.1 layout fix and native dot grid. No fake node titles or custom edge routing.

- 0.3.1: rebuilt Canvas styling on 0.2.1 without the layout overrides from 0.3.0. Restored native control positioning, removed the duplicate fixed grid and corrected registration of Canvas settings. Retained a restrained tactical visual layer. Static validation only; live Obsidian testing is still needed.

- 0.2.1: aligned the graph grid layers to a shared top-left origin (32px minor / 128px major) and reduced their contrast. Graph colors, controls and other views are unchanged.

- 0.2.0: Netrunner Network — graph and local graph palette, scoped background and graph controls. Existing document styles and other workspace views are unchanged.

- 0.1.9: opaque salmon unresolved links with dashed underlines; H4 parallelogram marker in Reading View and inactive Live Preview. Active editor lines retain native Markdown syntax. No other visual changes.

- 0.1.8: corrected H1 circuit slope, added H3 prefix in inactive Live Preview headings, styled split CM6 hashtag tokens, and increased code header clearance. Callouts unchanged.

- 0.1.7: reference-inspired HUD heading geometry, rendered heading markers and link brackets, semantic SYS callout prefixes and diamond footers, terminal header/footer in rendered code blocks, chamfered tags, task and list refinements, four selectable HUD separators. Live Preview retains native editable syntax and uses geometric heading underlines rather than injected textual prefixes. No simulated READY status or generated section numbers.

- 0.1.6: document HUD styling for Reading View and Live Preview, with semantic syntax colors in Source Mode. Adds segmented heading underlines, technical callout panels, quote treatments, inline accents, terminal-like code panels, diamond bullets, task outlines, separators and data-table styling. H4–H6 default to yellow, violet and gray; saved heading selections are respected. Style Settings → Cybernetic document styling → Minimal document decorations disables the new decorative layer, retaining semantic colors. No changes to wallpapers or workspace UI. No plugin is required. Native titles, copy buttons and task states are retained; no fake status labels, generated numbering or injected Markdown.

- 0.1.5: replaced the default and legacy Samurai wallpaper with a single smooth burgundy-to-black gradient with no blue hotspot. Removed the temporary note text selector in favor of a semantic multicolor Markdown palette in editor and reading view. Existing explicit alternative wallpapers and heading customizations remain available.
- 0.1.4: removed the bright lower-left hotspot from the offline Local ambient wallpaper and replaced the old note-text toggle with a full body-text color selector (Primary accent, Neutral gray, Soft white, Cyan, Green, Violet).
- 0.1.3: restored upstream palette, transparent panels, heading weights and spacing, original properties, tooltips, status bar and hover styles. Wallpaper visibility defaults to 65%, with 40% and 100% alternatives. Added offline local gradient and optional neutral note text.
- Retained native controls and navigation, focus visibility, reduced-motion support, collapse-icon variable correction and file explorer chamfer fixes from earlier versions.
- 0.1.2: renamed to Cybernetic; 0.1.1: file explorer chamfer and padding fixes.

Static validation only. Not tested in running Obsidian or with installed third-party plugins; verify visually, especially chamfers and window controls. Native window controls also depend on Obsidian's window frame settings.

## Plugin Integration (0.7.0)

New optional dark-mode styles for Dataview, Advanced Tables, Omnisearch, Emoji Toolbar, Recent Files, Outliner, Style Settings and Excalidraw. They use the existing Color System tokens and preserve native layout and interaction. Calendar retains its dedicated existing 0.4.0+ styling. No plugin is required or installed by this theme. Style Settings > Cybernetic Plugin Integration offers an opt-out for all new rules and a separate Excalidraw opt-out. Excalidraw only receives dark-mode UI accent variables; its drawings are not modified. Plugin CSS may override some styles, especially Excalidraw's dynamic styling.

Iconize, File Explorer Note Count, Banners Reloaded and Automatic Table Of Contents are left on existing styling pending version-specific DOM verification. Disabled plugins are outside this release's scope. These are source-informed integrations, not a compatibility certification: the installed versions have not been tested inside Obsidian.

Selector references: upstream stylesheets for [Dataview](https://github.com/blacksmithgu/obsidian-dataview/blob/master/styles.css), [Advanced Tables](https://github.com/tgrosinger/advanced-tables-obsidian/blob/main/styles.css), [Emoji Toolbar](https://github.com/oliveryh/obsidian-emoji-toolbar/blob/master/styles.css), [Recent Files](https://github.com/tgrosinger/recent-files-obsidian/blob/master/styles.css), [Outliner](https://github.com/vslinko/obsidian-outliner/blob/main/styles.css), [Style Settings](https://github.com/mgmeyers/obsidian-style-settings/blob/main/styles.css), [Omnisearch customization](https://publish.obsidian.md/omnisearch/Customization), and [Excalidraw style variables](https://plus.excalidraw.com/docs/sdk/excalidraw/customizing-styles).
