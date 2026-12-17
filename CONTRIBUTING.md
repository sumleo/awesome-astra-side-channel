# Contributing

Seen a test that isn't here? You can [open an issue](../../issues/new/choose) or send a pull request.

## What an entry needs

- A link to the original post, video, or repository.
- Who ran it and when.
- What the model was given and what was hidden from it.
- The reported result (plus trial counts if there were multiple runs).
- Related links, if any: follow-up posts, corrections from the author, press coverage.

Failed runs, misses, and corrections are as welcome as hits. Tests on other models (Gemini, Claude, Qwen, GLM) are welcome too.

## Three rules

1. Link to the original. Never re-upload other people's videos, recordings or images.
2. Do not submit tests aimed at a person who did not agree to it.
3. No instructions for targeting a specific person or account.

## Videos and illustrations

The READMEs and the website show a test's original video where it has one, and an illustration where it does not.

- **Videos stay where they were posted.** The website plays them in the platform's own player (X, YouTube, Bilibili). The READMEs show the cover image, straight from the platform, as a link to the post. Nothing is copied into this repository.
- **A clip of someone who did not agree to be tested is linked, never shown.** Add its case id to `NO_EMBED` in `scripts/fetch_media.py`.
- **Illustrations are for tests with no video.** They are drawn from the setup and result the author reported, and are labelled as illustrations wherever they appear. They live in `demos/` and are rendered into `assets/demos/`.

The tests that open the README and the website are listed under `showcase` in `data/cases.json`.

## Sending a pull request

1. Add the case to `data/cases.json` and the matching page under `cases/`.
2. If it belongs in the main overview tables, add the row to both `README.md` and `README.zh-CN.md`.
3. Regenerate the overview diagram and the showcase blocks, then run the validator before committing:

```sh
python3 scripts/generate_assets.py
python3 scripts/fetch_media.py      # only if the new case links to a video on X, YouTube or Bilibili
python3 scripts/build_showcase.py
python3 scripts/validate.py
```

`fetch_media.py` looks up the video's cover and length and writes `data/media.json`; `build_showcase.py` rewrites the generated blocks in the READMEs and the category pages. To change or add an illustration, edit the scene in `demos/` and run `python3 scripts/render_demos.py` (needs Node.js 22+ and FFmpeg).

The [website](https://sumleo.github.io/awesome-astra-side-channel/) is rebuilt from `data/cases.json`, `data/media.json` and the two READMEs whenever a pull request is merged, so there is nothing extra to regenerate. To preview it locally:

```sh
python3 site/build.py && python3 -m http.server -d _site
```
