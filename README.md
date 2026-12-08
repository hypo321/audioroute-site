# AudioRoute site

The public pages for AudioRoute, served by GitHub Pages from `main`: https://hypo321.github.io/audioroute-site/

- `index.html`, `privacy.html`: the home page and privacy policy (Google's sign-in screen links to both).
- `guide/`: the user guide, opened from AudioRoute's Help menu. **Don't edit `guide/*.html` by hand**: edit the pages in
  `guide-src/`, then run `python3 tools/build_guide.py`, which wraps each in the shared header and contents and
  turns `<shot name="…" alt="…">caption</shot>` into a picture that follows light and dark mode.
- `guide/img/light` and `guide/img/dark`: the pictures, taken by `scripts/guide-pictures/run.sh` in the AudioRoute
  repository (on a made-up library, so no real recording appears). After a change to the app, run that on a Mac,
  copy `build/guide-pictures/{light,dark}/*.png` here, and rebuild.

The page order and titles are in `PAGES` at the top of `tools/build_guide.py`.

GitHub Pages publishes `main` on every push; a deploy stuck in the queue can be replaced by pushing again.
