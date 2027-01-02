# Awesome Astra Side Channel

> Lo que la cámara no mostró, el modelo lo dedujo.

[English](README.md) | [中文](README.zh-CN.md) | Español · [Sitio web](https://sumleo.github.io/awesome-astra-side-channel/es/) · [Datos (JSON)](data/cases.json) · [Todas las referencias](cases/references.es.md) · [Cómo contribuir](CONTRIBUTING.es.md)

GPT-6.3 Astra se lanzó el 11 de diciembre de 2026 y admite vídeo y audio de forma nativa. En pocos días circularon vídeos en los que intentaba deducir lo escrito por el movimiento de un bolígrafo, las palabras por el sonido de las teclas o el PIN de un móvil visto desde atrás.

## Las pruebas en vídeo

<!-- showcase:start -->

**Vídeos originales.** Cada portada abre la publicación original. En la [web](https://sumleo.github.io/awesome-astra-side-channel/es/#watch) puedes reproducir directamente 56 de las 141 pruebas.

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/hqmank/status/2131982229488492833"><img src="https://pbs.twimg.com/amplify_video_thumb/2131981699231997952/img/FJKZTQfL9HYFKaRy.jpg" width="100%" alt="Portada del vídeo original · «Hello World» a partir de la parte superior del bolígrafo"></a><br>
<b><a href="cases/handwriting.es.md#kai-hello-world">«Hello World» a partir de la parte superior del bolígrafo</a></b><br>
<sub>▶ <a href="https://x.com/hqmank/status/2131982229488492833">Ver en X</a> · 0:08 · Acertó «Hello World», incluidas las mayúsculas</sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Intelligence_ai/status/2132995321836052915"><img src="https://pbs.twimg.com/amplify_video_thumb/2132995235936628736/img/ArmXB97lpdgHe3Q1.jpg" width="100%" alt="Portada del vídeo original · Cinco vídeos con la pantalla completamente tapada"></a><br>
<b><a href="cases/passcode.es.md#intelligence-phone-pin">Cinco vídeos con la pantalla completamente tapada</a></b><br>
<sub>▶ <a href="https://x.com/Intelligence_ai/status/2132995321836052915">Ver en X</a> · 0:30 · Astra 4/5, Neon 1/5 y Opus 0/5 en hasta 10 intentos</sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/weiyux2021/status/2132494564850282712"><img src="https://pbs.twimg.com/amplify_video_thumb/2132494320624336896/img/c9WB8NwAQafFia0e.jpg" width="100%" alt="Portada del vídeo original · Un dado bajo un cubilete (un acierto y cinco fallos)"></a><br>
<b><a href="cases/sound-alone.es.md#dice-under-cup">Un dado bajo un cubilete (un acierto y cinco fallos)</a></b><br>
<sub>▶ <a href="https://x.com/weiyux2021/status/2132494564850282712">Ver en X</a> · 0:50 · Acierto inicial y fallos de TVBS, Phoenix y otros, incluso con 90 000 simulaciones</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/trackoor/status/2132669826766414203"><img src="https://pbs.twimg.com/amplify_video_thumb/2132669175235809280/img/YPoo4bquBa92Vlu-.jpg" width="100%" alt="Portada del vídeo original · Cámara web cubierta con papel blanco"></a><br>
<b><a href="cases/reflections-and-light.es.md#trackoor-paper-webcam">Cámara web cubierta con papel blanco</a></b><br>
<sub>▶ <a href="https://x.com/trackoor/status/2132669826766414203">Ver en X</a> · 0:15 · Cuadrícula de 2 × 2 y vídeo identificado en 78 s</sub>
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=6p_uQrRhAF8"><img src="https://i.ytimg.com/vi/6p_uQrRhAF8/maxresdefault.jpg" width="100%" alt="Portada del vídeo original · Sonido de fichas de mahjong durante una llamada"></a><br>
<b><a href="cases/sound-alone.es.md#raychui-mahjong-call">Sonido de fichas de mahjong durante una llamada</a></b><br>
<sub>▶ <a href="https://www.youtube.com/watch?v=6p_uQrRhAF8">Ver en YouTube</a> · Reconoció el mahjong en 28 s con el audio original</sub>
</td>
<td width="33%" valign="top">
<a href="https://www.bilibili.com/video/BV1ScCyzaEKE/"><img src="https://i1.hdslb.com/bfs/archive/86e9dcd3c0aedc86e982e1c006a90a19c269d2a0.jpg@640w_360h_1c.jpg" width="100%" alt="Portada del vídeo original · A, B, C o D en tres modalidades"></a><br>
<b><a href="cases/handwriting.es.md#nfs360-abcd">A, B, C o D en tres modalidades</a></b><br>
<sub>▶ <a href="https://www.bilibili.com/video/BV1ScCyzaEKE/">Ver en Bilibili</a> · 1:01 · 10/10 en las tres modalidades con cuatro opciones y un solo escritor</sub>
</td>
</tr>
</table>

**Pruebas sin vídeo.** Estas animaciones recrean las condiciones y los resultados descritos en publicaciones o artículos que no incluían grabaciones.

<table>
<tr>
<td width="50%" valign="top">
<a href="cases/typing.es.md#thereal4982-typing"><img src="assets/demos/thereal4982-typing.es.gif" width="100%" alt="Ilustración. Se ven las manos al teclear y se oyen las teclas, pero el teclado queda fuera de plano. El modelo acierta una frase y falla con letras aleatorias."></a><br>
<b><a href="cases/typing.es.md#thereal4982-typing">Vídeo de las manos al teclear con el teclado fuera de plano</a></b><br>
<sub>Ilustración · <a href="https://www.reddit.com/r/OpenAI/comments/1yj4jm9/">publicación original</a> · Acertó palabras gracias al audio y falló con casi todas las cadenas aleatorias</sub>
</td>
<td width="50%" valign="top">
<a href="cases/lip-reading.es.md#volkov-podcast-lip"><img src="assets/demos/volkov-podcast-lip.es.gif" width="100%" alt="Ilustración. En un vídeo sin audio, una persona dice 184 palabras. El modelo reconoce 15 por sí solo (8,2 %) y 132 con cuatro herramientas de lectura de labios (71,7 %)."></a><br>
<b><a href="cases/lip-reading.es.md#volkov-podcast-lip">Prueba a ciegas con 52 s de un pódcast propio</a></b><br>
<sub>Ilustración · <a href="https://www.tokenpost.com/news/technology/76517">publicación original</a> · Del 8,2 % sin ayuda al 71,7 % con cuatro herramientas</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="cases/pixelation.es.md#coolfan-v2ex-mosaic"><img src="assets/demos/coolfan-v2ex-mosaic.es.gif" width="100%" alt="Ilustración. Un número de cuatro cifras pixelado junto a una cifra nítida con la misma tipografía. El modelo pixela todos los números desde 0000 hasta encontrar la coincidencia, 7392."></a><br>
<b><a href="cases/pixelation.es.md#coolfan-v2ex-mosaic">Cuatro cifras pixeladas recuperadas en tres minutos</a></b><br>
<sub>Ilustración · <a href="https://www.v2ex.com/t/1264816">publicación original</a> · Recuperó 4 cifras en unos 3 min entre 10 000 opciones</sub>
</td>
<td width="50%" valign="top">
<a href="cases/cards-and-objects.es.md#zimubang-cut-deck"><img src="assets/demos/zimubang-cut-deck.es.gif" width="100%" alt="Ilustración. Se corta ante la cámara una baraja cuyo orden se conoce. El modelo propone el 8 de corazones, la carta 16. Era el 10 de picas, la carta 11."></a><br>
<b><a href="cases/cards-and-objects.es.md#zimubang-cut-deck">Corte de una baraja</a></b><br>
<sub>Ilustración · <a href="https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958">publicación original</a> · Falló con el 8 de corazones en vez del 10 de picas</sub>
</td>
</tr>
</table>

¿Falta alguna prueba? [Añádela](../../issues/new/choose).

<!-- showcase:end -->

## De un vistazo

![Cómo se extraen las señales y cuántos casos hay por categoría](assets/overview.es.svg)

<!-- glance:start -->

| Categoría | Qué se oculta | Casos | Resumen | Detalles |
|---|---|---:|---|---|
| [Escritura a mano y dibujo](#handwriting) | La punta del bolígrafo y el papel | 39 | Funciona con frases conocidas o escritas despacio o en grande. Falla con ruido, cursiva o letra poco legible. En dos pruebas controladas, Astra leyó 93 de 100 palabras y 15 de 20 mensajes en vídeo mudo. Solo con sonido, una prueba acertó 11 de 20 palabras y otra casi nada. | [handwriting.es.md](cases/handwriting.es.md) |
| [Tecleo](#typing) | El teclado o la pantalla | 21 | Depende del sonido de las teclas y de patrones del idioma. La precisión cae con caracteres aleatorios o teclados desconocidos. En un directo, el texto tecleado a la vista sirvió de datos de entrenamiento para recuperar la parte oculta. | [typing.es.md](cases/typing.es.md) |
| [Código de desbloqueo del móvil](#passcode) | La pantalla del móvil y el PIN | 5 | En una prueba con cinco vídeos acertó en cuatro, con hasta diez intentos por vídeo. El método no se ha publicado. En la repetición de The Verge el modelo primero se negó y después respondió casi al azar. | [passcode.es.md](cases/passcode.es.md) |
| [Lectura de labios](#lip-reading) | La pista de audio de un vídeo silenciado | 22 | El modelo por sí solo acertó entre cerca del 8 % y aproximadamente la mitad. Solo llegó al 72–86 % con herramientas externas de lectura de labios. Muchos vídeos virales no tienen audio con el que comparar. | [lip-reading.es.md](cases/lip-reading.es.md) |
| [Luz, reflejos y cámaras tapadas](#reflections-and-light) | Una pantalla detrás del objetivo o fuera de plano | 6 | La luz de la pantalla a través de un papel permitió identificar una película y un vídeo de YouTube. El texto reflejado en un ojo exigió letra de unos 100 pt. El código leído en el reflejo de unas gafas es una sola prueba sin comprobar. | [reflections-and-light.es.md](cases/reflections-and-light.es.md) |
| [Pixelado y texto oculto](#pixelation) | Texto y cifras pixelados | 7 | Vuelve a pixelar posibles textos y tipografías para comparar números cortos o textos públicos por fuerza bruta. Falla con mensajes poco comunes o bloques pequeños. Un recuadro negro opaco resistió. | [pixelation.es.md](cases/pixelation.es.md) |
| [Solo sonido](#sound-alone) | Toda la escena, sin vídeo o con un cubilete opaco | 12 | Buenos resultados con sonidos distintivos como motores, fichas de mahjong y ecos de al menos 350 ms. La mayoría de las pruebas con dados fallaron. Una prueba que declara 10 aciertos de 15 nunca muestra el dado destapado. | [sound-alone.es.md](cases/sound-alone.es.md) |
| [Cartas y objetos ocultos](#cards-and-objects) | Las caras de las cartas y los objetos dentro de un puño | 7 | Falló al identificar la carta tras un corte. La demostración más difundida con piedras de go advertía de que era una escenificación. La predicción de ruleta fue una sola tirada en un vídeo editado. | [cards-and-objects.es.md](cases/cards-and-objects.es.md) |
| [Pulso, emociones y mentiras](#pulse-and-emotion) | El pulso y el estado de ánimo | 6 | Una lectura del pulso quedó a 5 ppm de la de un reloj inteligente y otra no tenía con qué compararse. Los detectores de mentiras superpuestos a entrevistas no tienen una respuesta correcta que comprobar. | [pulse-and-emotion.es.md](cases/pulse-and-emotion.es.md) |
| [Otros casos virales con indicios directos](#same-wave) | Indicios visibles, como fotos o tiras de papel triturado | 16 | La reconstrucción de documentos requiere extender los fragmentos sobre una superficie plana. Algunos vídeos de geolocalización son recreaciones. Una llave se reconstruyó a partir de fotos. | [same-wave.es.md](cases/same-wave.es.md) |

<!-- glance:end -->

<a id="model-loop"></a>
## ¿Interviene el modelo en cada prueba?

<!-- model-loop:start -->

¿Hay que enviar cada nueva grabación al modelo? La etiqueta refleja lo que describe la fuente. No evalúa la fiabilidad del resultado.

| Etiqueta | Significado | Pruebas | Ejemplos |
|---|---|---:|---|
| Sí | El modelo vio o escuchó la grabación y respondió. La fuente no menciona el uso de código ni de otras herramientas. | 104 | [Escritura a partir del movimiento de la mano y el sonido del bolígrafo](cases/handwriting.es.md#saad-pen-ablation) · [Vídeo de las manos al teclear con el teclado fuera de plano](cases/typing.es.md#thereal4982-typing) · [Cinco vídeos con la pantalla completamente tapada](cases/passcode.es.md#intelligence-phone-pin) |
| Sí, con código o herramientas | Además del modelo se usaron programas de lectura de labios, simulaciones, servicios de transcripción, búsquedas en internet u otras herramientas. No se publicó un método reutilizable. | 25 | [Tecleo en directo en el Bloc de notas, con la pantalla borrada a mitad](cases/typing.es.md#ttolsam-chzzk-notepad) · [Prueba a ciegas con 52 s de un pódcast propio](cases/lip-reading.es.md#volkov-podcast-lip) · [Identificación de una película por la luz sobre papel blanco](cases/reflections-and-light.es.md#paper-flicker-movie) |
| Sí, mediante una aplicación | La prueba se convirtió en una aplicación o servicio que sigue enviando cada grabación al modelo. | 1 | [Averías de coches a partir del sonido del motor](cases/sound-alone.es.md#atareh-car-audio) |
| No | Un programa o método publicado procesa nuevas grabaciones sin recurrir al modelo, aunque este pudo ayudar a crearlo. | 11 | [Decodificador acústico de código abierto derivado de Astra](cases/typing.es.md#rocketeee-decoder) · [Billete de tren casero en 16 tiras](cases/same-wave.es.md#chasheng-16-strips) · [18 vídeos mudos: 66 % de error por palabra solo, 15 % con Auto-AVSR](cases/lip-reading.es.md#lipreadpro-18-clips) |

En 130 de las 141 pruebas, cada grabación nueva requiere el modelo.

<!-- model-loop:end -->

## Casos

<!-- cases:start -->

<a id="handwriting"></a>
### Escritura a mano y dibujo

Funciona con frases conocidas o escritas despacio o en grande. Falla con ruido, cursiva o letra poco legible. En dos pruebas controladas, Astra leyó 93 de 100 palabras y 15 de 20 mensajes en vídeo mudo. Solo con sonido, una prueba acertó 11 de 20 palabras y otra casi nada.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Escritura a partir del movimiento de la mano y el sonido del bolígrafo](https://x.com/saad_im5/status/2131861614479769869) · [detalles](cases/handwriting.es.md#saad-pen-ablation) | Bolígrafo y sonido | Según el autor, 5/5 con sonido y 1/5 al silenciarlo | Sí |
| [«Hello World» a partir de la parte superior del bolígrafo](https://x.com/hqmank/status/2131982229488492833) · [detalles](cases/handwriting.es.md#kai-hello-world) | Bolígrafo y sonido | Acertó «Hello World», incluidas las mayúsculas | Sí |
| [«I'm better than Claude» y reconstrucción de los trazos](https://x.com/techguyver/status/2131599554143510807) · [detalles](cases/handwriting.es.md#techguyver-better-than-claude) | Bolígrafo y sonido | Recuperó la frase y dibujó los trazos | Sí |
| [Letras y dibujos a partir del movimiento del bolígrafo](https://x.com/skalskip92/status/2132156440534270400) · [detalles](cases/handwriting.es.md#skalski-stick-letters) | Mano y bolígrafo en movimiento | Acertó letras y bocetos, sin puntuación | Sí |
| [Vídeo de archivo de Meghan Markle de 2019](https://x.com/skalskip92/status/2132499277264105716) · [detalles](cases/handwriting.es.md#skalski-meghan-markle) | Vídeo de archivo de 2019 | Sin verificar y sin consentimiento | Sí |
| [Dibujo esquemático de una persona (90/100 según el autor)](https://x.com/UniverseIce/status/2132086979034767730) · [detalles](cases/handwriting.es.md#ice-stick-figure) | Cuerpo del lápiz | Recuperó los rasgos principales salvo las cejas y el pelo | Sí |
| [A, B, C o D en tres modalidades](https://www.bilibili.com/video/BV1ScCyzaEKE/) · [detalles](cases/handwriting.es.md#nfs360-abcd) | 3 modalidades, 10 pruebas | 10/10 en las tres modalidades con cuatro opciones y un solo escritor | Sí |
| [Seis aciertos de nueve caracteres chinos](https://zhuanlan.zhihu.com/p/2116216345616504767) · [detalles](cases/handwriting.es.md#maosan-9-chars) | 34 s sin pistas | 6/9 caracteres, sentido incorrecto | Sí |
| [Prueba periodística con «第一财经» en 31 minutos](https://www.yicai.com/news/103484142.html) · [detalles](cases/handwriting.es.md#yicai-31min) | 10 s con sonido | 4/4 en 31 min, con peores resultados en entornos ruidosos | Sí |
| [36Kr prueba un poema de la dinastía Tang y letra cursiva inglesa](https://www.kocpc.com.tw/archives/707409) · [detalles](cases/handwriting.es.md#appso-poem-vs-cursive) | Bolígrafo y sonido | Acertó el verso en unos 10 min y falló media frase en cursiva | Sí |
| [Chino poco legible con Astra, Gemini y Qwen4 35B](https://www.bilibili.com/video/BV1r5CyzXEH4/) · [detalles](cases/handwriting.es.md#dycsrl-cross-model) | Escritura poco legible | Astra tardó 1,5 h en la primera línea. Gemini y Qwen4 lograron resultados similares | Sí |
| [Tres intentos fallidos de 蔡蔡TV, TVBS y 七际_Sun](https://news.tvbs.com.tw/life/4065744) · [detalles](cases/handwriting.es.md#caicai-tvbs-qiji-misses) | Bolígrafo y sonido | 0/4 en 蔡蔡TV y errores en TVBS y 七际_Sun | Sí |
| [Repetición de The Verge: escritura a mano solo con esfuerzo alto](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [detalles](cases/handwriting.es.md#verge-hart-handwriting) | Mano y bolígrafo, cuaderno fuera de plano | Palabra por palabra con esfuerzo alto. Muy lejos con esfuerzo medio | Sí |
| [20 palabras al azar solo por el sonido del bolígrafo: 11 aciertos](https://strangemodels.com/handwriting/) · [detalles](cases/handwriting.es.md#strangemodels-pen-sound) | Audio del bolígrafo + muestras de letras | 11/20 palabras al azar. Frase exacta de otra persona | Sí, con código o herramientas |
| [PEN-EVAL: 100 palabras a partir del bolígrafo con cinco modelos](https://arxiv.org/abs/2612.44715) · [detalles](cases/handwriting.es.md#pen-eval-100-words) | 100 vídeos, solo el cuerpo del bolígrafo | Astra: 93/100 sin sonido, 84/100 con sonido. Los demás, 0 | Sí, con código o herramientas |
| [MotionLeak: 20 mensajes de cinco personas, con la página oculta](https://arxiv.org/abs/2612.35017) · [detalles](cases/handwriting.es.md#motionleak-handwriting) | 20 mensajes, mano + bolígrafo | 15/20 exactos con vídeo mudo. Casi nada solo con sonido | Sí |

+ Otros 23 casos en [cases/handwriting.es.md](cases/handwriting.es.md).

<a id="typing"></a>
### Tecleo

Depende del sonido de las teclas y de patrones del idioma. La precisión cae con caracteres aleatorios o teclados desconocidos. En un directo, el texto tecleado a la vista sirvió de datos de entrenamiento para recuperar la parte oculta.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Vídeo de las manos al teclear con el teclado fuera de plano](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/) · [detalles](cases/typing.es.md#thereal4982-typing) | Manos y audio | Acertó palabras gracias al audio y falló con casi todas las cadenas aleatorias | Sí |
| [Texto chino solo por el sonido de las teclas](https://x.com/op7418/status/2132000510773432730) · [detalles](cases/typing.es.md#op7418-typing-audio) | Solo audio | El autor acertó. Sus amigos necesitaron sus instrucciones | Sí |
| [WAV público de 23 s con Astra y GLM 5.4 Max](https://github.com/menzi11/my-keyboard-snitched) · [detalles](cases/typing.es.md#menzi11-public-wav) | WAV público de 23 s | Acertó el poema. GLM falló tras 47 min y Ultra falló con otro texto | Sí |
| [Astra y Claude ante un poema tecleado](https://linux.do/t/topic/3362295) · [detalles](cases/typing.es.md#andsomer-astra-vs-claude) | Sonido del tecleo | Astra acertó y Claude falló, sin número de intentos | Sí |
| [Sonido de un teclado mecánico y elusión de salvaguardas](https://www.ithome.com/1/043/143.htm) · [detalles](cases/typing.es.md#linan-guardrail-bypass) | Teclado mecánico | Casi exacto. Cedió tras unos 6 min de insistencia | Sí |
| [48 s de teclado de móvil con borrados](https://www.bilibili.com/video/BV1juUGzvEvh/) · [detalles](cases/typing.es.md#ajiang-backspace-audio) | 48 s de audio del móvil | Detectó dos series de borrados y falló en mayúsculas y puntuación | Sí |
| [Frases tecleadas con y sin pistas](https://www.bilibili.com/video/BV19pCQzhE14/) · [detalles](cases/typing.es.md#qimaomao-hinted-sentences) | Audio con algunas pistas | El autor señala que las pistas y el contexto revelaron información | Sí |
| [Decodificador acústico de código abierto derivado de Astra](https://github.com/rocketeee/acoustic-keystroke-decoder) · [detalles](cases/typing.es.md#rocketeee-decoder) | WAV de 106 y 76 pulsaciones | Primera opción correcta en el 84,7 % de 106 pulsaciones y el 86,1 % a ciegas | No |
| [Tecleo en directo en el Bloc de notas, con la pantalla borrada a mitad](https://www.ajunews.com/view/20261218145252090) · [detalles](cases/typing.es.md#ttolsam-chzzk-notepad) | Sonido de las teclas y primera parte visible | 78,0 % con la primera opción en su propia comprobación. El texto oculto casi coincidió | Sí, con código o herramientas |
| [MotionLeak: 20 mensajes tecleados, a 40 cm y desde el otro lado de la sala](https://arxiv.org/abs/2612.35017) · [detalles](cases/typing.es.md#motionleak-typing) | 20 mensajes, manos + sonido de teclas | 10/20 exactos a 2-3 m. 2/20 solo con sonido | Sí |
| [307 caracteres a partir del sonido de un portátil real](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · [detalles](cases/typing.es.md#maxintel-laptop-307) | 5 min etiquetados + 48 s sin etiquetar | 307/307 caracteres con audio de práctica etiquetado | No |

+ Otros 10 casos en [cases/typing.es.md](cases/typing.es.md).

<a id="passcode"></a>
### Código de desbloqueo del móvil

En una prueba con cinco vídeos acertó en cuatro, con hasta diez intentos por vídeo. El método no se ha publicado. En la repetición de The Verge el modelo primero se negó y después respondió casi al azar.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Cinco vídeos con la pantalla completamente tapada](https://x.com/Intelligence_ai/status/2132995321836052915) · [detalles](cases/passcode.es.md#intelligence-phone-pin) | 5 vídeos del dorso del móvil | Astra 4/5, Neon 1/5 y Opus 0/5 en hasta 10 intentos | Sí |
| [Repetición de The Verge: primero se negó y después respondió casi al azar](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [detalles](cases/passcode.es.md#verge-hart-passcode) | Vídeos como los virales | Se negó. Después, al azar o con un 5 % de confianza como máximo | Sí |

+ Otros 3 casos en [cases/passcode.es.md](cases/passcode.es.md).

<a id="lip-reading"></a>
### Lectura de labios

El modelo por sí solo acertó entre cerca del 8 % y aproximadamente la mitad. Solo llegó al 72–86 % con herramientas externas de lectura de labios. Muchos vídeos virales no tienen audio con el que comparar.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Prueba a ciegas con 52 s de un pódcast propio](https://www.tokenpost.com/news/technology/76517) · [detalles](cases/lip-reading.es.md#volkov-podcast-lip) | 52 s sin sonido (184 palabras) | Del 8,2 % sin ayuda al 71,7 % con cuatro herramientas | Sí, con código o herramientas |
| [40 de 90 caracteres chinos con herramientas](https://x.com/op7418/status/2132015279509328183) · [detalles](cases/lip-reading.es.md#op7418-40-of-90) | Vídeo mudo y herramientas | 40/90 (≈44 %) con lectores de labios externos | Sí, con código o herramientas |
| [Pareja junto a la cancha de los Pacers](https://x.com/alexmichael/status/2132910727107080670) · [detalles](cases/lip-reading.es.md#pacers-couple) | Vídeo viral sin sonido | Diálogo ya publicado en prensa | Sí |
| [Vídeo de LeBron junto a la cancha en 2024](https://x.com/thekriskay/status/2132498722500083835) · [detalles](cases/lip-reading.es.md#kriskay-lebron) | Vídeo viral de 2024 | Ya transcrito en 2024. Falló a ciegas | Sí |
| [Retirada de la afirmación de un 100 % de aciertos sin audio](https://x.com/calebfoundry/status/2132211633027961219) · [detalles](cases/lip-reading.es.md#caleb-retraction) | Vídeo supuestamente mudo | Rectificación por uso de otro transcriptor | Sí, con código o herramientas |
| [Escenas de cine en dialectos chinos sin audio](https://www.bilibili.com/video/BV1zjUuzAE9D/) · [detalles](cases/lip-reading.es.md#chinese-dialect-lip) | Escenas sin sonido | Aciertos en escenas famosas, con posible memorización | Sí |
| [Repetición de The Verge: sus propias frases sin sonido](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [detalles](cases/lip-reading.es.md#verge-hart-lip-miss) | Vídeo propio silenciado | Supuso «pasta» con una confianza muy baja | Sí |
| [35 s de sí mismo sin sonido: 88 de 102 palabras con un modelo externo](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · [detalles](cases/lip-reading.es.md#creatormagic-lip-tools) | Vídeo propio silenciado de 35 s | 88/102 palabras (86 %) con un modelo externo de lectura de labios | Sí, con código o herramientas |
| [18 vídeos mudos: 66 % de error por palabra solo, 15 % con Auto-AVSR](https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra) · [detalles](cases/lip-reading.es.md#lipreadpro-18-clips) | 18 vídeos mudos, 564 palabras | Error por palabra: 66 % solo, 15 % con un modelo de labios | No |
| [MotionLeak: 20 mensajes sin sonido, ninguno recuperado](https://arxiv.org/abs/2612.35017) · [detalles](cases/lip-reading.es.md#motionleak-lip-miss) | 20 mensajes, labios sin sonido | 0/20 en los tres modelos | Sí |

+ Otros 12 casos en [cases/lip-reading.es.md](cases/lip-reading.es.md).

<a id="reflections-and-light"></a>
### Luz, reflejos y cámaras tapadas

La luz de la pantalla a través de un papel permitió identificar una película y un vídeo de YouTube. El texto reflejado en un ojo exigió letra de unos 100 pt. El código leído en el reflejo de unas gafas es una sola prueba sin comprobar.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Identificación de una película por la luz sobre papel blanco](https://www.bilibili.com/video/BV1tcUuz5Emt/) · [detalles](cases/reflections-and-light.es.md#paper-flicker-movie) | 36 s de luz y 250 opciones | Identificó la película entre 250 opciones | Sí, con código o herramientas |
| [Texto reflejado en un ojo](https://x.com/DoctorYev/status/2132540568379220366) · [detalles](cases/reflections-and-light.es.md#doctoryev-eye-reflection) | Primer plano del reflejo ocular | Conjeturas simuladas al 3–11 %. Cero caracteres en la réplica | Sí |
| [Cámara web cubierta con papel blanco](https://x.com/trackoor/status/2132669826766414203) · [detalles](cases/reflections-and-light.es.md#trackoor-paper-webcam) | Cámara web cubierta de papel | Cuadrícula de 2 × 2 y vídeo identificado en 78 s | Sí |
| [Código de seis cifras a partir del reflejo en unas gafas](https://www.bilibili.com/video/BV1uJmmzQEJk/) · [detalles](cases/reflections-and-light.es.md#liushu-glasses-passcode) | Reflejo en las lentes, móvil de espaldas | Según quien subió el vídeo, las seis cifras eran correctas | Sí |
| [Seis cifras en un ojo, en tres tamaños](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · [detalles](cases/reflections-and-light.es.md#maxintel-eye-reflection) | 3 primeros planos de ojos | 2/3 exactos. El menor, con 2 cifras erróneas | Sí |

+ Otro caso en [cases/reflections-and-light.es.md](cases/reflections-and-light.es.md).

<a id="pixelation"></a>
### Pixelado y texto oculto

Vuelve a pixelar posibles textos y tipografías para comparar números cortos o textos públicos por fuerza bruta. Falla con mensajes poco comunes o bloques pequeños. Un recuadro negro opaco resistió.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Cuatro cifras pixeladas recuperadas en tres minutos](https://www.v2ex.com/t/1264816) · [detalles](cases/pixelation.es.md#coolfan-v2ex-mosaic) | Mosaico y «4» de referencia | Recuperó 4 cifras en unos 3 min entre 10 000 opciones | Sí, con código o herramientas |
| [WeChat pixelado con 400 000 opciones y mensajes poco comunes](https://www.theblockbeats.info/flash/383098) · [detalles](cases/pixelation.es.md#shougongchuan-wechat-400k) | Interfaz pixelada de WeChat | Acertó con los cinco comunes y falló partes de los otros tres | Sí, con código o herramientas |
| [Anuncio público y pequeños bloques grises](https://www.bilibili.com/video/BV1NTUuzgEcF/) · [detalles](cases/pixelation.es.md#xiaoyu-ad-vs-gray) | Dos imágenes pixeladas | Rechazó la franja y acertó los 24 caracteres del anuncio | Sí |
| [Siete errores en 30 líneas de WeChat pixeladas](https://www.bilibili.com/video/BV1juUGzvEvh/) · [detalles](cases/pixelation.es.md#ajiang-wechat-30-lines) | Chat pixelado de 30 líneas | Acertó VibeBar y falló 7/30 líneas | Sí |
| [Cuatro formas de tapar texto: el recuadro negro opaco resistió](https://ai.codefather.cn/resource/learn/2133537704267296770) · [detalles](cases/pixelation.es.md#yupi-four-redactions) | Mosaico, desenfoque, rotulador y recuadro negro | Leyó con exactitud 3 de las 4 zonas tapadas. El recuadro negro opaco resistió | Sí, con código o herramientas |
| [Captura de chat con mosaico: tres fallos y después 22 minutos](https://news.qq.com/rain/a/20261218A092RR00) · [detalles](cases/pixelation.es.md#yicai-chat-mosaic) | Mosaico completo frente a parcial | El mosaico completo falló. El parcial se restauró en unos 22 min | Sí |

+ Otro caso en [cases/pixelation.es.md](cases/pixelation.es.md).

<a id="sound-alone"></a>
### Solo sonido

Buenos resultados con sonidos distintivos como motores, fichas de mahjong y ecos de al menos 350 ms. La mayoría de las pruebas con dados fallaron. Una prueba que declara 10 aciertos de 15 nunca muestra el dado destapado.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Un dado bajo un cubilete (un acierto y cinco fallos)](https://x.com/weiyux2021/status/2132494564850282712) · [detalles](cases/sound-alone.es.md#dice-under-cup) | Vídeo y sonido del cubilete | Acierto inicial y fallos de TVBS, Phoenix y otros, incluso con 90 000 simulaciones | Sí, con código o herramientas |
| [Volumen de agua a partir del sonido al verterla](https://www.bilibili.com/video/BV1cWUwzLEv5/) · [detalles](cases/sound-alone.es.md#compass-water-volume) | Sonido al verter agua | 200 y 240 ml frente a unos 200 y 250 ml | Sí |
| [Agua caliente por el sonido al verterla](https://www.bilibili.com/video/BV1E7UTzREje/) · [detalles](cases/sound-alone.es.md#quanquan-hot-water) | Sonido al verter agua | Un vídeo afirma detectar agua caliente | Sí |
| [Escena recreada con código a partir de 56 s de sonido](https://x.com/lawery_rolin/status/2131565952256930149) · [detalles](cases/sound-alone.es.md#lawery-56s-scene) | Solo 56 s de audio | Recreación en paralelo sin puntuación | Sí |
| [Averías de coches a partir del sonido del motor](https://x.com/atareh/status/2132229301802295714) · [detalles](cases/sound-alone.es.md#atareh-car-audio) | 6 audios de coches | 5/6 a la primera y 2/6 averías verificadas por desmontaje | Sí, mediante una aplicación |
| [Laberinto a ciegas por ecolocalización](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/) · [detalles](cases/sound-alone.es.md#reddit-echolocation) | WAV con pulsos y ecos | Detectó ecos de 350 ms o más y falló por debajo de 200 ms | Sí |
| [Sonido de fichas de mahjong durante una llamada](https://www.youtube.com/watch?v=6p_uQrRhAF8) · [detalles](cases/sound-alone.es.md#raychui-mahjong-call) | Llamada con sonido tenue de fondo | Reconoció el mahjong en 28 s con el audio original | Sí |
| [Una melodía de «piano» sobre la mesa y una nota falsa](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [detalles](cases/sound-alone.es.md#kazike-desk-piano) | Ritmo sobre la mesa | Identificó la canción y detectó la nota falsa | Sí |
| [Dado en un cubilete: 3 vídeos y 5 agentes para cada uno](https://x.com/osgood001/status/2132872642919358789) · [detalles](cases/sound-alone.es.md#osgood-dice-3x5) | 3 vídeos cortados antes de destapar el dado | Unos 10/15 aciertos según su recuento | Sí, con código o herramientas |

+ Otros 3 casos en [cases/sound-alone.es.md](cases/sound-alone.es.md).

<a id="cards-and-objects"></a>
### Cartas y objetos ocultos

Falló al identificar la carta tras un corte. La demostración más difundida con piedras de go advertía de que era una escenificación. La predicción de ruleta fue una sola tirada en un vídeo editado.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Corte de una baraja](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) · [detalles](cases/cards-and-objects.es.md#zimubang-cut-deck) | Orden inicial y vídeo del corte | Falló con el 8 de corazones en vez del 10 de picas | Sí |
| [Seguimiento de 23 mezclas por hojeo](https://www.bilibili.com/video/BV1i5UAzgExr/) · [detalles](cases/cards-and-objects.es.md#zheryouliao-23-shuffle) | 23 mezclas | Seguimiento completo según el autor, sin verificar | Sí |
| [Nigiri en el go con piedras en el puño](https://www.bilibili.com/video/BV1o6UMzoEea/) · [detalles](cases/cards-and-objects.es.md#yike-go-nigiri) | Vídeo del puño cerrado | La descripción advierte que es una escenificación | Sí |
| [Ruleta anunciada con 4 segundos de antelación](https://x.com/SkadooshGG/status/2133117615078072695) · [detalles](cases/cards-and-objects.es.md#skadoosh-roulette) | Una tirada de ruleta | Anunció el 34 rojo. Una sola tirada en un vídeo editado | Sí |

+ Otros 3 casos en [cases/cards-and-objects.es.md](cases/cards-and-objects.es.md).

<a id="pulse-and-emotion"></a>
### Pulso, emociones y mentiras

Una lectura del pulso quedó a 5 ppm de la de un reloj inteligente y otra no tenía con qué compararse. Los detectores de mentiras superpuestos a entrevistas no tienen una respuesta correcta que comprobar.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Pulso a partir de un vídeo 4K de su cara](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · [detalles](cases/pulse-and-emotion.es.md#creatormagic-heart-rate) | Vídeo 4K de la cara | 77 lpm. 113 de 393 lecturas superaron sus comprobaciones | Sí |
| [Pulso en un vídeo hablando: 73 frente a los 78 del reloj](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186) · [detalles](cases/pulse-and-emotion.es.md#telegraph-pulse-watch) | Vídeo propio hablando | 73 ppm frente a 78 en el reloj | Sí |

+ Otros 4 casos en [cases/pulse-and-emotion.es.md](cases/pulse-and-emotion.es.md).

<a id="same-wave"></a>
### Otros casos virales con indicios directos

La reconstrucción de documentos requiere extender los fragmentos sobre una superficie plana. Algunos vídeos de geolocalización son recreaciones. Una llave se reconstruyó a partir de fotos.

| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |
|---|---|---|---|
| [Documentos triturados con corte cruzado P-4](https://x.com/thijs/status/2132926162313920640) · [detalles](cases/same-wave.es.md#thijs-shredder) | Escaneo cenital en plano | 4 documentos en 20 min en un vídeo editado. La réplica necesitó primeros planos | Sí |
| [Currículum triturado de Sam Altman, 41 min y columnas intercambiadas](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [detalles](cases/same-wave.es.md#kazike-altman-resume) | Tiras extendidas tras 30 min de preparación | En 41 min intercambió las dos columnas inferiores | Sí |
| [Billete de tren casero en 16 tiras](https://www.youtube.com/watch?v=Vxv6zkmdtyc) · [detalles](cases/same-wave.es.md#chasheng-16-strips) | 16 tiras limpias | Explicó la unión de bordes en un escaneo plano | No |
| [Rompecabezas de papel rasgado con Gemini 3](https://www.youtube.com/watch?v=yyZWQ8q6l4M) · [detalles](cases/same-wave.es.md#spacekangaroo-gemini-torn) | 4 y 6 trozos | Acertó con 4 trozos y falló dos veces con 6 | Sí |
| [Geolocalización de un vídeo de dron FPV en Myanmar](https://x.com/Asia_Intel/status/2131853420709793890) · [detalles](cases/same-wave.es.md#asiaintel-myanmar-drone) | 19 s de vídeo y texto | Se afirma un margen de 25 m. El texto daba pistas sobre la región | Sí |
| [Geolocalización de cuatro fotos inéditas](https://www.bilibili.com/video/BV1GTUKzkE3R/) · [detalles](cases/same-wave.es.md#matiks-four-photos) | 4 fotos inéditas | 4/4 ubicaciones según el autor | Sí |
| [Geolocalización de una foto del ferri entre Finlandia y Suecia](https://www.bilibili.com/video/BV1EbmDzGEpE/) · [detalles](cases/same-wave.es.md#chaoyang-ferry-photo) | Foto personal en un ferri | Ruta identificada según el autor | Sí |
| [Vídeos dramatizados de geolocalización e identificación de vuelos](https://www.bilibili.com/video/BV1Z1UgzwERV/) · [detalles](cases/same-wave.es.md#dramatized-geo-disclaimers) | Vídeos virales de ubicaciones y vuelos | Las descripciones advierten de la dramatización | Sí |
| [Llave de casa reconstruida a partir de fotos e impresa en 3D](https://x.com/skalskip92/status/2133621869232160816) · [detalles](cases/same-wave.es.md#skalski-key-blender) | Fotos de su propia llave | Dice que la copia impresa abrió su cerradura | Sí, con código o herramientas |
| [Páginas trituradas de los archivos de Epstein publicados por el FBI](https://x.com/thijs/status/2133393147673882981) · [detalles](cases/same-wave.es.md#thijs-jshred) | 109 páginas de fotos de fragmentos | 9.741 de unos 9.774 fragmentos colocados; 4.276 provisionales | Sí, con código o herramientas |
| [Apuntes rotos «restaurados» al encontrar el original en internet](https://weibo.com/2/detail/5377533760769367) · [detalles](cases/same-wave.es.md#ifeng-torn-notes) | Apuntes rotos y otras pruebas | Apuntes hallados en la web. Otras 3 pruebas fallaron | Sí, con código o herramientas |

+ Otros 5 casos en [cases/same-wave.es.md](cases/same-wave.es.md).

<!-- cases:end -->

## Robots e impresoras 3D

<!-- machines:start -->

¿Qué puede revelar una grabación sobre una máquina? Estos datos públicos permiten hacer comparaciones controladas. Las preguntas de investigación se presentan por separado y quedan fuera del recuento de pruebas con modelos.

<p align="center"><img src="assets/machines/kr3.jpg" width="22%" alt="Brazo KR3 R540 en el experimento de carga"> <img src="assets/machines/printers.png" width="45%" alt="Impresoras 3D A1 mini (a) y P1P (b)"></p>

KR3 R540 en el experimento de carga, según [Bátrla et al. (2026), fig. 3](https://doi.org/10.3390/s26154867). A1 mini y P1P en otro estudio, según [Mahmood et al. (2026), fig. 1](https://doi.org/10.3390/jcs10080390). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| Datos públicos | Señal → estado oculto | Variables que controlar |
|---|---|---|
| [Reachy RENS](https://huggingface.co/datasets/TwinPeaksTownie/Reachy_RENS) (CC BY 4.0) | Sonido del motor → movimiento o velocidad seleccionada | Comparar fragmentos de igual duración y sonoridad. Los fragmentos reordenados proceden de la misma grabación. |
| [KR3](https://doi.org/10.5281/zenodo.21456277) (CC BY 4.0) | Corriente de la articulación → carga más pesada | Comparar elevaciones del mismo brazo y lote. Ocultar las masas en los nombres de archivo. |
| [Audio y vibración de impresoras 3D](https://doi.org/10.5281/zenodo.13329934) (CC BY 4.0) | Duración de la grabación, sonido o vibración → objeto impreso | Evaluar primero solo la duración y después comparar intervalos iguales. Mantener juntos los duplicados. |
| [IMAD-DS](https://doi.org/10.5281/zenodo.12665499) (CC BY-SA 4.0) | Sonido del brazo → ajuste de carga | Comparar ajustes con el mismo ruido de fondo. Reservar días completos de grabación para la prueba. |
| [Manipulación de objetos](https://doi.org/10.5281/zenodo.6372438) (CC BY 4.0) | Sonido de los impactos → contenido de un recipiente | Igualar el movimiento y el día de grabación. El micrófono de la mano se diseñó para detectar el contenido. |
| [Superficies interiores](https://doi.org/10.17632/j73s4z6mnv.1) (CC BY-NC 4.0) | Aceleración del chasis → cuatro o seis ruedas | Reservar materiales de suelo para la prueba y excluir los canales de motores que revelen el número de ruedas. |
| [Dron A](https://doi.org/10.5281/zenodo.7779574) (CC BY 4.0) | Sonido a bordo → hélice dañada | Igualar maniobra y ruido añadido. Comparar espectro y nivel sonoro en el mismo dron sujeto con cuerdas. |
| [Desgaste del KR16](https://doi.org/10.15131/shef.data.27368490.v1) (CC BY 4.0) | Vibración de la articulación 2 → fase de fuga de aceite en la 3 | Comparar la misma rutina en intervalos de temperatura. La fecha también distingue las fases. |
| [ME-AD](https://doi.org/10.5281/zenodo.20817531) (CC BY-SA 4.0) | Muestras por ciclo → fase del ensayo de desgaste | Comparar con la duración habitual por operación. La fase final se define por el orden temporal. Se desconoce el instante de avería. |
| [ASD3DP](https://doi.org/10.5281/zenodo.21313911) (CC BY 4.0) | Micrófono externo → anomalía audible del cabezal | Comparar ventanas iguales antes y después de la marca auditiva. Se desconoce el instante físico del contacto. |
| [Contacto en el LWR4+](https://doi.org/10.5281/zenodo.6461868) (CC BY 4.0) | Par en la articulación 1 → colisión o contacto manual | Desplazar la ventana en torno al contacto. Las etiquetas describen el protocolo. Se desconocen el lugar del contacto y la intención. |

<!-- machines:end -->

[Cinco comparaciones con equipos físicos y una prueba de escucha](cases/machine-events.es.md) cubren daños en hélices, lubricación, duración de los ciclos y contacto. Ejecuta `python3 scripts/machine_events.py /ruta/a/la/cache --only drone --fetch --listen` para escuchar dos grabaciones en orden aleatorio y ver el resultado del análisis espectral.

Ejecuta `python3 scripts/robot_signals.py` para descargar en memoria tres archivos WAV de Reachy y el ZIP del KR3. El programa calcula la frecuencia dominante de las variaciones de volumen en un grupo de grabaciones y compara la corriente de la articulación A2 en pares de elevaciones del mismo lote cuyas cargas difieren en uno u ocho niveles de masa. El ritmo sirve para estimar la velocidad seleccionada. Ambas comparaciones reutilizan las mismas elevaciones.

Para comparar las impresoras, ejecuta `python3 scripts/print_duration.py /ruta/a/los/archivos/[0-9][0-9]_*.zip` con los doce ZIP originales numerados. El programa descarta todas las copias de los MP3 repetidos. Para cada archivo reservado para la prueba, predice el objeto a partir de la grabación de duración más próxima de la misma impresora. Los empates entre objetos distintos cuentan como errores. La grabación puede incluir tiempo anterior o posterior a la impresión.

## Artículos y estudios de referencia

<!-- references:start -->

Consulta [todas las referencias](cases/references.es.md) para ver los 42 artículos y los 24 estudios.

| Artículo o verificación | Conclusión |
|---|---|
| [What the Fact sobre el vídeo de tecleo](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) | Considera engañoso atribuir el resultado solo al vídeo |
| [Android Authority sobre la prueba del PIN](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) | Motivos para dudar de los resultados con cinco vídeos y diez intentos |
| [Tech Times UK sobre reflejos oculares](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) | Incluye la réplica fallida de Alexander Biryukov |
| [Schneier on Security sobre la recuperación de texto a partir del tecleo](https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html) | Bruce Schneier analiza la seguridad de las operaciones ante filtraciones acústicas |
| [Ievgen Kovalevskyi sobre escritura fuera de plano y protección al teclear](https://ikovalevskyi.com/en/blog/gpt-6-3-astra-privacy-keystrokes-pen-eye-protection) | Flujo de trabajo de video_read y medidas de protección |
| [ExplainX contrasta las afirmaciones del vídeo de tecleo de Reddit](https://explainx.ai/blog/gpt-6-3-astra-reads-typing-from-phone-video-reddit-test-audio-claimed-vs-verified-december-2026) | Análisis por separado del audio y el vídeo |
| [Ficha del sistema GPT-6.3 Astra de OpenAI](https://deploymentsafety.openai.com/gpt-6-3-astra/) | Evaluaciones oficiales de seguridad y métricas sobre datos personales |
| [SMZDM sobre el movimiento del bolígrafo y el efecto «gacha»](https://post.m.smzdm.com/p/am9o23gv/) | Recopilación técnica en chino |
| [The Verge repite las pruebas de los vídeos virales](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) | La escritura a mano solo funcionó con esfuerzo alto, y fallaron la lectura de labios y el código de desbloqueo |

| Estudio | Autoría y publicación | Tema |
|---|---|---|
| [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074) | Harrison, Toreini and Mehrnezhad (IEEE EuroS&PW 2023) | Clasificación de pulsaciones a partir de una grabación de móvil |
| [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin) | Yang et al. (USENIX Security 2023) | Inferencia del tecleo mediante vídeos del movimiento de las manos |
| [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://rtcl.eecs.umich.edu/rtclweb/publications/) | Huang and Shin (ACM CCS 2025) | Seguimiento del extremo del bolígrafo con la punta fuera de plano (79,5–84,2 % en mayúsculas) |
| [WritingHacker: Audio-based Eavesdropping of Handwriting via Mobile Devices](https://dl.acm.org/doi/10.1145/2971648.2971681) | Yu, Jin and Nahrstedt (ACM UbiComp 2016) | Inferencia de escritura por el roce del bolígrafo sobre el papel |
| [Beware, Your Hands Reveal Your Secrets!](https://dl.acm.org/doi/10.1145/2660267.2660360) | Shukla et al. (ACM CCS 2014) | Inferencia del PIN del móvil por el movimiento de la mano |
| [iSpy: Automatic Reconstruction of Typed Input from Compromising Reflections](https://dl.acm.org/doi/10.1145/2046707.2046769) | Raguram et al. (ACM CCS 2011) | Reflejos de pantallas en gafas y ojos |
| [Fingerprinting Robot Movements via Acoustic Side Channel](https://arxiv.org/abs/2209.10240) | Shah, Ahmed and Nagaraja (arXiv 2022) | Clasificación de movimientos de robots a partir de audios de móvil |
| [Side-Channel Attacks Survive Noise Cancellation in 3D Printers](https://arxiv.org/abs/2606.13952v2) | Yocam et al. (arXiv 2026) | Identificación de piezas por la duración, el sonido y la vibración de la impresión con distintos controles temporales |
| [MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models](https://arxiv.org/abs/2612.35017) | Wu and Cong (arXiv 2026) | Los mismos 20 mensajes escritos a mano, tecleados y hablados, leídos por tres modelos |
| [PEN-EVAL: A Pen-Trajectory Reasoning Benchmark for Multimodal Agents](https://arxiv.org/abs/2612.44715) | Chen et al. (arXiv 2026) | 100 palabras leídas por el movimiento del bolígrafo, con cinco modelos comparados |
| [Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work](https://arxiv.org/abs/2612.39025) | Xia et al. (arXiv 2026) | BenchImpossible: 60 tareas de canal lateral, desde contadores eléctricos hasta bolsas de aperitivos. GPT-6.3 Astra resolvió 51 al menos una vez en tres intentos |

## Listas relacionadas

- [cyanseek/awesome-ai-in-the-wild](https://github.com/cyanseek/awesome-ai-in-the-wild) — Recopilación más amplia de pruebas multimodales con Astra, Claude y Gemini en situaciones reales, incluidos robots.
- [dpaleka/awesome-side-channels](https://github.com/dpaleka/awesome-side-channels) — El caso inverso, ataques por canales laterales contra las API de los modelos de lenguaje.

<!-- references:end -->

## Cómo contribuir

Consulta la [guía de contribución](CONTRIBUTING.es.md) o [abre una incidencia](../../issues/new/choose). Sigue estas tres reglas.

1. Enlaza la fuente original. Nunca vuelvas a subir vídeos de otras personas.
2. Envía únicamente pruebas en las que las personas evaluadas hayan dado su consentimiento.
3. No incluyas instrucciones dirigidas contra una persona o cuenta concreta.

## Licencia

[CC0 1.0](LICENSE). Las publicaciones y los vídeos enlazados pertenecen a sus autores. Las [imágenes de los equipos](assets/machines/README.es.md) se distribuyen bajo la licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
