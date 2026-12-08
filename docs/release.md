# Release and community submission

## Before publishing 1.0.0

- Confirm the maintainer name in `manifest.json` (currently Cybernetic contributors, with upstream author attribution); add your own `authorUrl` if desired.
- Verify the exact release in desktop Obsidian 1.15.1 or later and Android; test iOS if available. The minimum app version is provisional, not verified across versions.
- Replace `screenshot.png` with a full native 16:9 screenshot from a clean demo vault if desired. The bundled image is a real start-screen detail from the development series and contains no note content or vault names.
- Check availability of the theme name during submission.

## GitHub

Create a public repository (e.g. `cybernetic-obsidian`). Commit the *contents* of the Cybernetic folder at the repository root, including the source modules and GPL/OFL license files. Do not initialize a conflicting README/license if you already have this directory.

```sh
python -m pip install -r requirements-dev.txt
python scripts/build.py --check
python scripts/validate.py
python scripts/release.py
git add .
git commit -m "Release Cybernetic 1.0.0"
git push -u origin main
git tag 1.0.0
git push origin 1.0.0
```

The optional tag workflow creates a **draft** GitHub release containing `manifest.json`, `theme.css` and the complete source ZIP. Review it and publish it manually. Alternatively, create a release tagged `1.0.0` and attach those files yourself. The version and tag must match exactly.

## Community directory

Sign in at https://community.obsidian.md, link your GitHub account, and submit the repository as a theme with both Dark and Light modes and screenshot path `screenshot.png`. Review automated findings, correct issues with a new version if needed, then publish.

Official documentation: https://docs.obsidian.md/themes/app-themes/submit-theme and https://docs.obsidian.md/community-directory/developer-policies.

## Release scope

Keep the accepted appearance from 0.10.8. The only intentional runtime difference is removal of external wallpaper URLs; old classes retain the local ambient fallback. No network resources may be loaded by the theme. Font files remain embedded and separately licensed. Do not relicense upstream GPL code as MIT.
