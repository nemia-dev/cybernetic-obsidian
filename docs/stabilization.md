# 0.9.0 — Stabilization audit

Baseline: Cybernetic 0.8.3. The visual design is frozen for this release. The goal is safer maintenance, not a minification contest.

## Changes

- Removed redundant tag clipping, bullet rotation and landing letter spacing declarations. Merged adjacent callout footer rules while preserving declaration order.
- Retained legacy overrides and `!important` where removing them could alter cascade behavior. No blanket selector rewrite.
- Reorganized Style Settings groups without changing existing IDs/defaults; corrected the duplicate Black option and a misspelled description. Added one default-off performance setting that disables backdrop blur on overlays.
- Deterministic build, stale-build detection, recursive CSS syntax parsing, settings validation, font decoding/glyph checks, release packaging and CI workflow.
- Preserved all embedded font bytes, GPL and separate OFL licenses. No aggressive font subsetting or network font replacement.

## Checks performed

- Static validation: recursive CSS parse, one settings block, unique setting IDs, valid selector defaults, unique options, manifest fields, WOFF2 decoding and Polish characters, license presence, generated CSS equality.
- 19 Chromium fixture comparisons against 0.8.3 using selected computed styles: eight named schemes and Custom, desktop presets and opt-outs, mobile/compact modes, tablet, landscape, alternate gradients. No differences in the tested properties. Reduced effects separately verified. Initial exhaustive property comparison passed for four schemes before the run hit its execution time limit; the bounded comparison completed for all 19.
- Archive integrity and deterministic build.

## Known limits / outstanding before 1.0

- Browser fixture is not Obsidian; test native editor, sidebar drag/drop, Canvas anchors and routing, WebGL graph, Banners Reloaded, Omnisearch, dialogs and real Android/iOS builds.
- Legacy Calendar Svelte selectors remain for classic styling; newer Calendar selectors exist in the registry module. Some selectors are version-dependent.
- The inherited `minAppVersion` is 1.0.0, but that is not a verified compatibility claim: modern CSS syntax and newer Obsidian features need a tested minimum version before public release.
- The prebuilt display face is IBM Plex Sans Condensed, not Oxanium. Font subsetting could remove glyphs, and the optional font-fetch script has not been tested end-to-end online.
- Optional upstream remote wallpapers remain; local gradients and fonts are offline. Verify remote asset permissions and availability before public distribution. Custom palette emblem retains its original colors.
- The inherited attribution remains in the manifest and upstream README. Public maintainer name, repository URL, screenshot assets, and final store submission are not established. CI workflow is provided but not executed on GitHub in this environment.
- No real-app performance benchmark; disabling blur is an optional reduction in rendering work, not a measured speedup.
