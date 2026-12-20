# Refren — landing page

Static one-page site (Ukrainian). No build step, no dependencies.

```
index.html        page
css/style.css     styles (brand tokens at the top)
js/main.js        animations & interactions
assets/img/       logos and illustrations
assets/fonts/     KyivType Sans (WOFF)
assets/img/team/  duotone team portraits
REFREN.md         internal product notes — excluded by .gitignore, never publish
```

## Before publishing
- Beta login: follow `../beta-worker/SETUP.md`, then replace the three `https://refren-beta.YOUR-SUBDOMAIN.workers.dev/login` links in `index.html` with the real Worker address, and rebuild the English page (below).
- English version: `en/index.html` is generated from `index.html`. After any edit to the Ukrainian page, run `python tools/build_en.py`. If you added Ukrainian text, it lists what still needs a translation in that script.
- Contact form: paste the Web3Forms access key into `WEB3FORMS_KEY` in `js/main.js` (SETUP.md, step 9).
- Never commit `REFREN.md` (internal) or the `beta-worker` folder to this public repo.

## Deploy to GitHub Pages
1. Push this folder's contents to the root of a repository.
2. Repository → Settings → Pages → Source: *Deploy from a branch* → `main` / `/ (root)`.
3. The site appears at `https://<user>.github.io/<repo>/`.

`.nojekyll` is included so GitHub serves the files as they are.

## Preview locally
```
python -m http.server 8000
```
then open http://localhost:8000
