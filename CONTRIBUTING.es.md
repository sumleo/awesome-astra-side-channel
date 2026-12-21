# Cómo contribuir

[English](CONTRIBUTING.md) | [Volver a la lista](README.es.md)

¿Conoces una prueba que falta? Puedes [abrir una incidencia](../../issues/new/choose) o enviar una solicitud de incorporación de cambios (PR).

## Qué incluir en cada caso

- Un enlace a la publicación, el vídeo o el repositorio original.
- Quién hizo la prueba y cuándo.
- Qué recibió el modelo y qué se le ocultó.
- El resultado comunicado y el número de intentos si hubo más de uno.
- Si cada nueva grabación requiere el modelo. Consulta [Intervención del modelo](#intervención-del-modelo).
- Enlaces a publicaciones posteriores, correcciones o artículos relacionados.

También nos interesan los fallos, las correcciones y las pruebas con otros modelos como Gemini, Claude, Qwen o GLM.

## Tres reglas

1. Enlaza la fuente original. Nunca vuelvas a subir vídeos de otras personas.
2. Envía únicamente pruebas en las que las personas evaluadas hayan dado su consentimiento.
3. No incluyas instrucciones dirigidas contra una persona o cuenta concreta.

## Intervención del modelo

¿Hay que enviar cada nueva grabación al modelo que se evalúa, normalmente GPT-6.3 Astra? Elige la etiqueta según lo que documente la fuente. La etiqueta no evalúa la fiabilidad del resultado.

<!-- model-loop:start -->

| `model_loop` | Etiqueta | Significado |
|---|---|---|
| `model` | Yes / 是 / Sí | El modelo vio o escuchó la grabación y respondió. La fuente no menciona el uso de código ni de otras herramientas. |
| `model-code` | Yes, with code or tools / 是,借助代码或工具 / Sí, con código o herramientas | Además del modelo se usaron programas de lectura de labios, simulaciones, servicios de transcripción, búsquedas en internet u otras herramientas. No se publicó un método reutilizable. |
| `model-app` | Yes, via an app / 是,经由应用 / Sí, mediante una aplicación | La prueba se convirtió en una aplicación o servicio que sigue enviando cada grabación al modelo. |
| `standalone` | No / 否 / No | Un programa o método publicado procesa nuevas grabaciones sin recurrir al modelo, aunque este pudo ayudar a crearlo. |

<!-- model-loop:end -->

Aplica la primera opción que corresponda.

1. Si la fuente publica o muestra un programa o método que procesa grabaciones nuevas sin el modelo, usa `standalone`.
2. Si una aplicación o servicio envía cada grabación al modelo, usa `model-app`.
3. Si el modelo se apoya en código u otras herramientas para obtener la respuesta, usa `model-code`.
4. En los demás casos, incluso si la fuente no menciona herramientas, usa `model`. Si tienes dudas, indícalo en la incidencia o en la PR.

Un gráfico de trazos o una animación que solo muestra la respuesta no cuenta como herramienta para obtenerla. Si hay enlaces a varias herramientas, clasifica la que pueda funcionar con mayor autonomía. Para cualquier etiqueta distinta de `model`, describe el código, la herramienta o la aplicación en una línea en `model_loop_note`, `model_loop_note_zh` y `model_loop_note_es`.

### Ejemplos

- `model` · [«Hello World»](cases/handwriting.es.md#kai-hello-world). Astra vio el vídeo y respondió.
- `model-code` · [Seguimiento en 186 fotogramas](cases/handwriting.es.md#floydbishop-186-frames). Astra escribió código para seguir el bolígrafo en ese vídeo.
- `model-app` · [Averías por el sonido del motor](cases/sound-alone.es.md#atareh-car-audio). carnoise.app envía cada grabación a OpenAI.
- `standalone` · [Dex-Writing](cases/handwriting.es.md#studeas-dex-writing). La herramienta se ejecuta en local sin clave de API.

## Vídeos e ilustraciones

Los vídeos permanecen en la plataforma original. La web utiliza el reproductor de X, YouTube o Bilibili. Los README enlazan a la publicación mediante su portada. Si una persona no consintió la prueba, conserva solo el enlace y añade el identificador a `NO_EMBED` en `scripts/fetch_media.py`.

Cuando falta el vídeo, las ilustraciones recrean la prueba y el resultado que describe la fuente. Identifícalas como ilustraciones. Edita las escenas en `demos/` y ejecuta `python3 scripts/render_demos.py` con Node.js 22 o posterior y FFmpeg para generar `assets/demos/`. Usa `--lang es` para generar solo la versión en español. La selección inicial de pruebas se define en `showcase` en `data/cases.json`.

## Enviar una PR

1. Añade el caso a `data/cases.json` con los campos en inglés, chino (`_zh`) y español (`_es`). Conserva los nombres propios, las citas originales de las pruebas y los enlaces. Incluye `model_loop` y las notas que correspondan. Si hay enlaces adicionales, traduce sus etiquetas en `more_links_es` sin cambiar el orden ni las URL.
2. Actualiza la página en inglés de `cases/` y añade la línea **Model in the loop** debajo de **Models**. El validador indica el texto exacto. Usa `"featured": true` para destacar la prueba en las tablas.
3. Regenera los archivos y comprueba los cambios antes de confirmarlos. Las páginas `cases/*.es.md` y las tablas se generan automáticamente.

```sh
python3 scripts/generate_assets.py
python3 scripts/fetch_media.py      # solo si se añade un vídeo de X, YouTube o Bilibili
python3 scripts/build_tables.py
python3 scripts/build_showcase.py
python3 scripts/validate.py
```

La [web](https://sumleo.github.io/awesome-astra-side-channel/es/) se actualiza al integrar los cambios. Para verla en local, ejecuta el siguiente comando y abre [la versión en español](http://localhost:8000/es/).

```sh
python3 site/build.py && python3 -m http.server -d _site
```
