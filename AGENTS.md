# AGENTS.md

This file tells coding agents (Claude Code, Codex and others) and collaborators how this repository is put together and how to change it without breaking it.

## What this repository is

A curated list, in English, Chinese and Spanish, of tests where GPT-6.3 Astra and other multimodal models infer something hidden from video or audio. There is no application. The content is one JSON dataset, Markdown pages that present it, a few Python scripts that generate parts of those pages, and a static website built from all of it.

## Commands

Python 3.9 or later, standard library only. CI uses 3.12.

```sh
python3 scripts/validate.py                  # the repo's test suite; CI runs it on every push and pull request
python3 scripts/build_tables.py              # update tables and Spanish case and reference pages
python3 scripts/build_showcase.py            # rewrite the generated blocks in the READMEs and category pages
python3 scripts/build_showcase.py --check    # exit 1 if those blocks are out of date
python3 scripts/generate_assets.py           # redraw assets/overview.svg (cases per category)
python3 scripts/fetch_media.py [--only x|youtube|bilibili]   # look up video covers and lengths, write data/media.json (network)
python3 scripts/render_demos.py [scene ...]  # render illustrations into assets/demos/ (Node.js 22+ and FFmpeg)
python3 site/build.py && python3 -m http.server -d _site    # build the website and preview it locally
```

There is no test framework and no linter. `validate.py` runs every check in a fraction of a second and prints every error it finds, so run the whole thing.

## How the pieces fit

`data/cases.json` is the source of truth. It holds the categories, every case, the coverage articles, the papers, the related lists, `showcase` (the tests that open the READMEs and the website) and `demos` (the tests drawn as illustrations). Every piece of prose (titles, what the model was given, results, caveats, notes) has `_zh` and `_es` translations.

The Markdown presents that data in several places.

- `README.md`, `README.zh-CN.md` and `README.es.md`: the At a glance table with case counts, one table per category with a row for every case marked `featured`, and the coverage and paper tables with the `featured` entries.
- `cases/<category>.md`: an index table, then one section per case opened by `<a id="<case id>"></a>`. The Spanish equivalents are generated as `cases/<category>.es.md`.
- `cases/references.md`: every coverage article and paper.

Some files are generated. Rerun the script instead of editing them:

| Output | Written by |
|---|---|
| Between `<!-- showcase:start -->` and `<!-- showcase:end -->` in all three READMEs, and between `<!-- watch:start -->` and `<!-- watch:end -->` on the category pages | `scripts/build_showcase.py` |
| Marked tables in the READMEs and contribution guides, plus all of `cases/*.es.md` | `scripts/build_tables.py` |
| `assets/overview.svg` and `assets/overview.es.svg` | `scripts/generate_assets.py` |
| `data/media.json` | `scripts/fetch_media.py` |
| `assets/demos/<case>.{gif,mp4,jpg}`, `<case>.zh.{gif,mp4,jpg}` and `<case>.es.{gif,mp4,jpg}` | `scripts/render_demos.py`, from the project in `demos/` |
| `_site/` (gitignored) | `site/build.py`; GitHub Actions builds and deploys it on every push to `main` |

The website takes the cases, coverage and papers from the JSON, the videos from `data/media.json`, and only four things from each README: the `# ` title, the `>` headline, the first paragraph, and the last two `## ` sections, which it shows as Contributing and License. Keep those two sections last in all three READMEs. Labels the site adds on its own live in `TEXT` in `site/build.py`.

## What `validate.py` checks

- Case ids are unique, each case has a known category, and every category page exists.
- Every relative link and `#anchor` in the READMEs, `CONTRIBUTING.md` and `cases/*.md` resolves. Anchors come from headings (GitHub's slug) or from `<a id="...">`.
- `README.md`, `README.zh-CN.md` and `README.es.md` contain the same set of URLs and the same number of table rows. The Spanish project URL includes `/es/`.
- Every URL in `data/cases.json` also appears in `README.md` or a `cases/*.md` page. A new case's `source_url` and every `more_links` address must be on its case page.
- No `vertexaisearch.cloud.google.com` redirect links. Replace them with the real address.
- `showcase` and `demos` name real cases, each illustration exists as all nine files, and the generated blocks are up to date.

## Adding or changing a case

`CONTRIBUTING.md` has the steps. The parts that are easy to get wrong:

- Edit `data/cases.json` as text. Loading and re-dumping it with `json.dump` reformats the one-line `"models": [...]` arrays and turns a small change into hundreds of changed lines.
- The case `id` is kebab-case. It is the anchor on the category page (`cases/typing.md#<id>`) and the key in `data/media.json`.
- On the category page, add a row to the index table and a section that copies the bullets of its neighbours (Author, Models, Original link, Given, Hidden, Reported result, Caveats, Links & follow-ups).
- Set `featured` to include a case in the three README tables. Keep URL order identical in `more_links` and `more_links_es`. Regenerate the tables and Spanish pages from the JSON.
- The website prints `updated` from `data/cases.json` as "Data last updated". Set it when you change the data.
- Then run `generate_assets.py`, `fetch_media.py` (only for a new X, YouTube or Bilibili video), `build_tables.py`, `build_showcase.py` and `validate.py`, in that order.
- What an entry needs is stated in three places: "What an entry needs" in both contributor guides, the fields of both `.github/ISSUE_TEMPLATE/add-a-test*.yml` forms, and the rules in the Contributing section of all three READMEs. Change them together.

## Content rules

- Every change follows the three rules in `CONTRIBUTING.md`: link to the original and never re-upload a clip; no tests aimed at a person who did not agree; no instructions for targeting a specific person or account.
- A clip of someone who did not agree to be tested is linked but never shown or embedded. Add its case id to `NO_EMBED` in `scripts/fetch_media.py`.
- The list collects; it does not judge. Record what the source reported (the result, trial counts, the author's own caveats and corrections), not whether it holds up. The replication marks were removed on purpose in #5.
- Video covers load from the platform's own servers. Nothing from a post is copied into the repository.
- Illustrations are only for tests with no video, are drawn from what the author reported, and are always labelled as illustrations.

## Three languages

- Every change a reader can see goes in all three languages: `_zh` and `_es` fields alongside the English text, all three READMEs, and each `TEXT` dictionary in `scripts/build_showcase.py`, `scripts/build_tables.py` and `site/build.py`.
- Chinese text is typed with half-width `, : ; ( ) ?`, as in the rest of the repo. `site/build.py` turns them into full-width marks on the website.

## Illustrations (`demos/`)

`demos/` is a HyperFrames project with its own `demos/AGENTS.md` for editing scenes. It is one reel of 10-second scenes (`demos/index.html`, one file per scene in `demos/compositions/`). `render_demos.py` cuts the scene at position N of the `demos` list in `data/cases.json` out of the reel at N × 10 seconds, so keep that list in the same order as the reel. Each scene renders in English, Chinese and Spanish through the `lang` variable. Render through `render_demos.py` rather than `npm run render`: the repo needs the GIF, MP4 and poster frame in all three languages.

## Code

- Keep the scripts on the standard library and runnable on Python 3.9. Each one imports `from __future__ import annotations` so that `X | None` hints work. Playwright is the one optional extra, used by `fetch_media.py` for Bilibili covers.
- Scripts locate the repo root from their own path, so they run from any directory. `validate.py` imports `build_showcase` to reuse its `stale()` check.
- A new generated block should follow `build_showcase.py`: named start and end comment markers, a `--check` flag, and a `stale()` function that the validator calls.

## CI and commits

- `.github/workflows/validate.yml` runs `python3 scripts/validate.py` on every push to `main` and every pull request. `.github/workflows/pages.yml` builds the site on pull requests that touch `data/`, `assets/demos/`, the READMEs or `site/`, and deploys it on push to `main`.
- Commit subjects on `main` are plain imperative sentences with no `feat:` or `docs:` prefix, for example "Keep the way-out link off the title while a clip plays on the wall". The body says what changed and why.
