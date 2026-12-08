# Development

Edit `src/` and run `python scripts/build.py`; never patch the generated stylesheet independently. `scripts/build.py` defines the cascade order and fails when a CSS module is missing or unordered. Do not sort declarations blindly: fallbacks, custom properties, native states and cross-module overrides rely on source order and specificity.

## Ownership of design tokens

- `10-core.css`: inherited palette (`--cybr-*`), clip paths, legacy UI and settings bindings. Retain the `cybrcore` settings namespace.
- `20-document.css`: Markdown styles and semantic document colors.
- `30-graph.css` / `40-canvas.css`: independent view tokens and native interactions.
- `50-registry.css` / `60-interface.css`: data panels, `--cn-ui-*` semantic UI tokens.
- `70-embedded-fonts.css` / `80-typography.css`: binary font payloads and typography rules. Fonts are separately licensed.
- `90-color-system.css`: named and custom palettes, `--cn-color-*` overrides. Do not globally replace warning/success/folder colors with primary accents.
- `src/plugins/`: plugin-specific selectors and local tokens; keep them scoped.
- `95-mobile.css`, `96-interface-expansion.css`, `97-document-interface.css`: responsive and optional late overrides.
- `98-performance.css`: opt-in visual effect reductions.
- `99-motion.css`: finite CSS motion, independently configurable and gated by reduced-motion preference.

- `100-light-protocol.css`: generated reference for light-mode styling; edit `scripts/build_light.py` and regenerate. `scripts/effective_mode.py` handles effective protocol selectors.
- `101-hover-feedback.css`, `102-validation-feedback.css`: interaction and semantic warning states.

## Commands

```sh
python scripts/build.py
python scripts/build.py --check
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python scripts/release.py
```

Optional browser regression (requires a baseline release ZIP with the Cybernetic directory):

```sh
python -m pip install playwright
python -m playwright install chromium
python scripts/test_regression.py /path/to/Cybernetic-v0.8.3.zip
```

Pass `--chromium /path/to/chromium` to use an installed Chromium. The fixture compares 38 selected computed properties on elements and their before/after pseudo-elements, in 19 desktop/mobile configurations. It is not a native Obsidian test. The regression script does not use external network resources. Optional `build_fonts.py` is network-dependent and may change typography; do not run it during a routine release.
