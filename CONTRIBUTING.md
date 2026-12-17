# Contributing

Seen a test that isn't here? You can [open an issue](../../issues/new/choose) or send a pull request.

## What an entry needs

- A link to the original post, video, or repository.
- Who ran it and when.
- What the model was given and what was hidden from it.
- The reported result (plus trial counts if there were multiple runs).
- Any known follow-ups: replications, misses, or corrections from the author.

Failed runs, misses, and corrections are as welcome as hits. Tests on other models (Gemini, Claude, Qwen, GLM) are welcome too.

## Three rules

1. Link to the original. Never re-upload other people's clips.
2. Do not submit tests aimed at a person who did not agree to it.
3. No instructions for targeting a specific person or account.

## Sending a pull request

1. Add the case to `data/cases.json` and the matching page under `cases/`.
2. If it belongs in the main overview tables, add the row to both `README.md` and `README.zh-CN.md`.
3. Regenerate the overview diagram and run the validator before committing:

```sh
python3 scripts/generate_assets.py
python3 scripts/validate.py
```

The [website](https://sumleo.github.io/awesome-astra-side-channel/) is rebuilt from `data/cases.json` and the two READMEs whenever a pull request is merged, so there is nothing extra to regenerate. To preview it locally:

```sh
python3 site/build.py && python3 -m http.server -d _site
```
