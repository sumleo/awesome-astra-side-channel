# Contributing

[Español](CONTRIBUTING.es.md)

Seen a test that isn't here? You can [open an issue](../../issues/new/choose) or send a pull request.

## What an entry needs

- A link to the original post, video, or repository.
- Who ran it and when.
- What the model was given and what was hidden from it.
- The reported result (plus trial counts if there were multiple runs).
- Whether each new recording has to go through the model. See [Model in the loop](#model-in-the-loop).
- Related links, if any: follow-up posts, corrections from the author, press coverage.

Failed runs, misses, and corrections are as welcome as hits. Tests on other models (Gemini, Claude, Qwen, GLM) are welcome too.

## Three rules

1. Link to the original. Never re-upload other people's clips.
2. Do not submit tests aimed at a person who did not agree to it.
3. No instructions for targeting a specific person or account.

## Model in the loop

Every test answers one question: **does each new recording have to go through the model?** Pick what the source shows. The label does not rate whether the result holds up.

"The model" means the model the test was about (usually GPT-6.3 Astra).

<!-- model-loop:start (written by scripts/build_tables.py, do not edit by hand) -->

| `model_loop` | Shown as | What it means |
|---|---|---|
| `model` | Yes / 是 / Sí | The model looked at or listened to the recording and gave the answer. The source mentions no code or other tools used to reach it. |
| `model-code` | Yes, with code or tools / 是,借助代码或工具 / Sí, con código o herramientas | Code or other software (lip-reading models, simulations, transcription services, web search) was used alongside the model to reach the answer. Nothing reusable was published. |
| `model-app` | Yes, via an app / 是,经由应用 / Sí, mediante una aplicación | Someone turned the test into an app or service, but the app still sends every recording to the model. |
| `standalone` | No / 否 / No | Published code or a method handles a new recording without the model. The model may have helped write it. |

<!-- model-loop:end -->

To choose, ask these in order and stop at the first yes:

1. Does the source itself publish or show code or a method that works on a new recording without the model? Use `standalone`.
2. Is it an app or service that sends each recording to the model? Use `model-app`.
3. Was code or other software (lip-reading models, simulations, transcription services, web search) used alongside the model to get the answer? Use `model-code`.
4. Otherwise, use `model`.

Edge cases:

- If the source mentions no code, tools or app, use `model`.
- Only code that helps get the answer counts. A stroke plot or a 3D animation that just shows the answer does not.
- If the entry links to an app or a tool, label it by the most self-contained thing it links to.
- Not sure? Use `model` and say so in the issue or pull request.
- Every label except `model` needs `model_loop_note`, `model_loop_note_zh` and `model_loop_note_es`: one line on what code, tool or app.

One example of each:

- `model`: ["Hello World" from upper pen barrel](cases/handwriting.md#kai-hello-world). Astra watched the clip and answered.
- `model-code`: [Out-of-frame handwriting via 186-frame tracking code](cases/handwriting.md#floydbishop-186-frames). Astra wrote frame-tracking code for this clip.
- `model-app`: [Car faults from engine audio](cases/sound-alone.md#atareh-car-audio). carnoise.app sends each recording to OpenAI.
- `standalone`: [Dex-Writing: pen motion to MuJoCo hand replay](cases/handwriting.md#studeas-dex-writing). The CLI runs locally with no API key.

## Videos and illustrations

The READMEs and the website show a test's original video where it has one, and an illustration where it does not.

- **Videos stay where they were posted.** The website plays them in the platform's own player (X, YouTube, Bilibili). The READMEs show the cover image, straight from the platform, as a link to the post. Nothing is copied into this repository.
- **A clip of someone who did not agree to be tested is linked, never shown.** Add its case id to `NO_EMBED` in `scripts/fetch_media.py`.
- **Illustrations are for tests with no video.** They are drawn from the setup and result the author reported, and are labelled as illustrations wherever they appear. They live in `demos/` and are rendered into `assets/demos/`.

The tests that open the README and the website are listed under `showcase` in `data/cases.json`.

## Sending a pull request

1. Add the case to `data/cases.json` with Chinese (`_zh`) and Spanish (`_es`) translations. Keep URLs and order identical in `more_links` and `more_links_es`. Update the matching English page under `cases/`. Set `model_loop` (and `model_loop_note` / `model_loop_note_zh` / `model_loop_note_es` unless it is `model`), and put the matching **Model in the loop** line under **Models** on the case page. `scripts/validate.py` prints the exact line.
2. If it belongs in the README tables, set `"featured": true`. The tables are generated, so do not edit them by hand.
3. Regenerate the overview diagram, the tables and the showcase blocks, then run the validator before committing:

```sh
python3 scripts/generate_assets.py
python3 scripts/fetch_media.py      # only if the new case links to a video on X, YouTube or Bilibili
python3 scripts/build_tables.py
python3 scripts/build_showcase.py
python3 scripts/validate.py
```

`fetch_media.py` looks up the video's cover and length and writes `data/media.json`; `build_tables.py` rewrites the At a glance, Model in the loop and Cases blocks of all three READMEs, both contributor label tables and the Spanish pages under `cases/`; `build_showcase.py` rewrites the showcase blocks in the READMEs and the category pages. To change or add an illustration, edit the scene in `demos/` and run `python3 scripts/render_demos.py` (needs Node.js 22+ and FFmpeg).

The [website](https://sumleo.github.io/awesome-astra-side-channel/) is rebuilt from `data/cases.json`, `data/media.json` and the three READMEs whenever a pull request is merged, so there is nothing extra to regenerate. To preview it locally:

```sh
python3 site/build.py && python3 -m http.server -d _site
```
