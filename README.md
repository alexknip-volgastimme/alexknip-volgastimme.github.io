# VOLGASTIMME site

A static, dependency-free website for GitHub Pages. Edit `build.py` and `editorial.py`, run `python3 build.py` and `python3 -m unittest`, then commit the generated HTML. Styles and the LLFX filter live in `assets/`.

Pages runs on main pushes, manual dispatch and daily at 04:17 UTC. Run `python3 distribution.py` to refresh `assets/catalog.json` from the public installer and library before an offline build. The snapshot holds the Recommended version, build, ABI, compatible library total and Basic Pack IDs. Promotion exclusions apply to displayed modules. An invalid refresh retains the last deployed snapshot. If both endpoints fail, local builds use the checked-in snapshot and Actions leaves the live site intact.

To publish, configure GitHub Pages to use GitHub Actions as its source and push to `main`.

The STIMMVERK wordmark is adapted from the vector paths in the STIMMVERK editor (GPL-3.0-only). Iosevka Aile is licensed under the SIL Open Font License; see assets/fonts/Iosevka-OFL.txt.

Share Tech Mono is licensed under the SIL Open Font License; see assets/fonts/ShareTechMono-OFL.txt.

Workbench notes are maintained in editorial.py as entries in NOTES; run python3 build.py to generate the index and individual pages.

**Support VOLGASTIMME** · <a href="https://t.me/tribute/app?startapp=dVJH">Tribute <img src="https://raw.githubusercontent.com/alexknip-volgastimme/alexknip-volgastimme.github.io/main/assets/telegram.svg" width="16" height="16" alt=""></a> · <a href="https://boosty.to/volgastimme/donate">Boosty <img src="https://raw.githubusercontent.com/alexknip-volgastimme/alexknip-volgastimme.github.io/main/assets/web.svg" width="16" height="16" alt=""></a>
