# Cybernetic

**Minimal tactical cyberpunk for Obsidian.**

Cybernetic brings a cohesive, angular system interface to your personal knowledge workspace. Designed for everyday notes, technical documentation and visual organization, with dark and muted light protocols, restrained motion and offline typography.

![Cybernetic start screen detail](screenshot.png)

## Features

- Eight color identities, each with a dark and light counterpart: Cybernetic (Titanium in Light), Netrunner, Arasaka, Militech, Cyber Goth, Ghost, Amber Terminal and White Protocol. Separate custom colors and Follow Appearance mode.
- Tactical file explorer with Sector and Diamond markers, independent folder spectra and Iconize-compatible spacing.
- Document styling, semantic callouts, code blocks, Properties, Bases, Canvas and Graph View.
- Responsive mobile interface, touch feedback, angular menus and navigation.
- Embedded Rajdhani typography, JetBrains Mono code, optional alternative typography profiles and Polish character support.
- Optional CSS boot sequence, interaction transitions and intermittent title glitch, with reduced-motion support.
- Scoped styling for supported community plugins including Calendar, Dataview, Advanced Tables, Omnisearch, Recent Files, Outliner, Emoji Toolbar, Style Settings and Excalidraw.

## Installation

1. Download the release ZIP and extract the `Cybernetic` directory into your vault's `.obsidian/themes/`. Alternatively, create that directory and copy `theme.css` and `manifest.json` into it. On desktop you can open the themes folder from Settings → Appearance.
2. Select Cybernetic in Settings → Appearance → Themes.
3. For customization, install the optional [Style Settings](https://github.com/obsidian-community/obsidian-style-settings) plugin. The theme works without it.

## Customization

In Style Settings, expand **Cybernetic**. Use **Cybernetic Color System** to choose Color scheme and Protocol independently. Follow Appearance (default) uses Obsidian's native light/dark setting; explicit Dark/Light overrides the visual CSS only. Use Folders to choose a spectrum, Cybernetic typography to switch fonts and Cybernetic Motion System to configure or disable motion. Existing settings IDs are retained for upgrades. If a previous font profile was explicitly selected, choose Rajdhani manually.

All runtime artwork and fonts are local or embedded. The ten legacy network wallpaper choices are retired; saved legacy wallpaper classes fall back to the local ambient background. Local ambient, Samurai, None and Solid Background remain available. No JavaScript, runtime network requests or required extra plugins.

## Compatibility

The manifest targets Obsidian 1.15.1 as a conservative starting point based on the version observed during desktop development, not as a verified minimum-version boundary. Desktop and Android have received iterative user testing; the exact 1.0.0 build and iOS still require native verification. Browser fixtures do not replace native Obsidian tests. Plugin integrations can depend on plugin versions. Explicit protocol overrides do not change native Appearance; plugins using native mode detection may differ. Custom Light uses Titanium emblem colors; the glitch is a deterministic CSS effect rather than a literal randomized text slice. Returning to a cached empty tab may not replay the boot animation.

## Development

The generated `theme.css` is built from ordered modules in `src/`. See [development documentation](docs/development.md), [release checklist](docs/release.md) and [changelog](CHANGELOG.md). Run `python -m pip install -r requirements-dev.txt`, then `python scripts/build.py --check` and `python scripts/validate.py`.

## Credits and licensing

Cybernetic is a substantially modified fork of [cybrcore/cybr-obsidian](https://github.com/cybrcore/cybr-obsidian), originally authored by **scherrer-txt**, based on version 1.1.0, revision `df139e1bccc77c1aee47b519e7c066d873042cce`. Modifications dated 2026-12-08. Original credits and instructions are preserved in [UPSTREAM-README.md](UPSTREAM-README.md) (historical, not installation instructions for Cybernetic).

Theme code is distributed under [GNU GPL v3](LICENSE). Embedded fonts are separately licensed under SIL OFL 1.1: [IBM Plex](licenses/ibmplexsans-OFL.txt), [JetBrains Mono](licenses/jetbrainsmono-OFL.txt), [Rajdhani](licenses/rajdhani-OFL.txt); the optional Oxanium build license is also retained in [licenses](licenses/oxanium-OFL.txt). The prebuilt legacy display face is IBM Plex Sans Condensed, not Oxanium. Source and generated CSS are provided together; license notices are also in the generated stylesheet.
