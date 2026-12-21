<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Solo sonido

[Volver a la lista](../README.es.md#sound-alone) · [English](sound-alone.md)

<p align="center"><a href="https://x.com/weiyux2021/status/2132494564850282712"><img src="https://pbs.twimg.com/amplify_video_thumb/2132494320624336896/img/c9WB8NwAQafFia0e.jpg" width="640" alt="Portada del vídeo original · Un dado bajo un cubilete (un acierto y cinco fallos)"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/weiyux2021/status/2132494564850282712">Ver el original en X</a> · 0:50 · <a href="#dice-under-cup">Un dado bajo un cubilete (un acierto y cinco fallos)</a></sub></p>

Buenos resultados con sonidos distintivos como motores, fichas de mahjong y ecos de al menos 350 ms. La mayoría de las pruebas con dados fallaron. Una prueba que declara 10 aciertos de 15 nunca muestra el dado destapado.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Un dado bajo un cubilete (un acierto y cinco fallos)](#dice-under-cup) | Vídeo y sonido del cubilete | Acierto inicial y fallos de TVBS, Phoenix y otros, incluso con 90 000 simulaciones |
| [Volumen de agua a partir del sonido al verterla](#compass-water-volume) | Sonido al verter agua | 200 y 240 ml frente a unos 200 y 250 ml |
| [Agua caliente por el sonido al verterla](#quanquan-hot-water) | Sonido al verter agua | Un vídeo afirma detectar agua caliente |
| [Escena recreada con código a partir de 56 s de sonido](#lawery-56s-scene) | Solo 56 s de audio | Recreación en paralelo sin puntuación |
| [Averías de coches a partir del sonido del motor](#atareh-car-audio) | 6 audios de coches | 5/6 a la primera y 2/6 averías verificadas por desmontaje |
| [Laberinto a ciegas por ecolocalización](#reddit-echolocation) | WAV con pulsos y ecos | Detectó ecos de 350 ms o más y falló por debajo de 200 ms |
| [Sonido de fichas de mahjong durante una llamada](#raychui-mahjong-call) | Llamada con sonido tenue de fondo | Reconoció el mahjong en 28 s con el audio original |
| [Una melodía de «piano» sobre la mesa y una nota falsa](#kazike-desk-piano) | Ritmo sobre la mesa | Identificó la canción y detectó la nota falsa |
| [Avería de una junta homocinética y animación 3D sincronizada con el audio](#reddit-cv-joint-3d) | Solo audio del coche | Diagnosticó la avería y sincronizó la animación 3D |
| [Localización por el sonido de un avión y la hora exacta](#amjustadam-aircraft-audio) | 50 s de audio y hora exacta | Estimación a 202 m, con otra posibilidad a 3070 km |
| [Fichas de mahjong en una llamada simulada](#miaainow-mahjong-call) | Llamada simulada | Identificó las fichas en una demostración |
| [Dado en un cubilete: 3 vídeos y 5 agentes para cada uno](#osgood-dice-3x5) | 3 vídeos cortados antes de destapar el dado | Unos 10/15 aciertos según su recuento |

<a id="dice-under-cup"></a>
## Un dado bajo un cubilete (un acierto y cinco fallos)

[Publicación original](https://x.com/weiyux2021/status/2132494564850282712) · @weiyux2021 y otros · 14–16 dic · [Fallo en TVBS](https://news.tvbs.com.tw/life/4065744) · [Fallo en Phoenix Tech](https://pingce.ifeng.com/c/8yu5mxaD3tH) · [翼枫 Zhihu](https://www.zhihu.com/question/2115698343007593278/answer/2116109643785180154#comment-11636807334) · [Fallo de 超侠 con 90k](https://www.bilibili.com/video/BV167UuzaEER/) · [Fallo en Bilibili](https://www.bilibili.com/video/BV1L8U3zAEkQ/) · [北荒孤鳩](https://www.bilibili.com/video/BV1eEUAzqEMJ/) · [Whoops SEO](https://seo.whoops.com.tw/gpt-6-3-astra-multimodal-physics-verification/) · [李莫游](https://www.bilibili.com/video/BV1WVUFz5Ey7/) · [Crítica de dotey](https://x.com/dotey/status/2132919690213441783) · [Reddit r/singularity](https://www.reddit.com/r/singularity/comments/1ylu620/chatgpt_63_astra_successfully_tracks_a_die_roll/) · [凉风Kaze con 2 tiradas](https://www.bilibili.com/video/BV15emUzcETs/) · [凉风Kaze con 10 tiradas](https://www.bilibili.com/video/BV1EjmdzdELb/) · [如梦如幻sora](https://www.bilibili.com/video/BV1ApUPz9Epm/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Varias pruebas usaron simulaciones físicas del dado, entre 1800 y 90 000.
- **Qué recibió** · Vídeo con sonido de un dado agitado dentro de un cubilete opaco.
- **Qué se ocultó** · La cara superior del dado al final.
- **Resultado** · El vídeo viral acertó el 3 (probabilidad de 1/6). Fallaron TVBS, Phoenix Tech, 翼枫, 超侠NuCris (90 000 simulaciones) y 15460690963_bili. Whoops SEO acertó con 1800 simulaciones.
- **Limitaciones** · 宝玉 (@dotey) cuestionó si las simulaciones superpuestas al vídeo viral se añadieron después.

<a id="compass-water-volume"></a>
## Volumen de agua a partir del sonido al verterla

[Publicación original](https://www.bilibili.com/video/BV1cWUwzLEv5/) · 北斗导航Compass · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Audio de agua vertida en un vaso.
- **Qué se ocultó** · Las marcas del vaso medidor.
- **Resultado** · Estimó 200 y 240 ml frente a unos 200 y 250 ml en el vaso.
- **Limitaciones** · Un solo vídeo.

<a id="quanquan-hot-water"></a>
## Agua caliente por el sonido al verterla

[Publicación original](https://www.bilibili.com/video/BV1E7UTzREje/) · --圈圈-- · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Audio de agua al verterla.
- **Qué se ocultó** · La temperatura del agua.
- **Resultado** · La prueba distinguía el agua caliente por el tono del sonido.
- **Limitaciones** · Un solo vídeo.

<a id="lawery-56s-scene"></a>
## Escena recreada con código a partir de 56 s de sonido

[Publicación original](https://x.com/lawery_rolin/status/2131565952256930149) · 金子 (@lawery_rolin) · 12 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · 56 segundos de audio sin descripción escrita.
- **Qué se ocultó** · El vídeo original.
- **Resultado** · Recreó la escena con código. Se publicó una comparación en paralelo sin puntuación.
- **Limitaciones** · Sin evaluación cuantitativa.

<a id="atareh-car-audio"></a>
## Averías de coches a partir del sonido del motor

[Publicación original](https://x.com/atareh/status/2132229301802295714) · @atareh · 13 dic · [Descripción](https://www.makenomistakes.com/guides/astra-car-mechanic-test) · [Clash Report](https://clashreport.com/world/articles/gpt-6-3-astra-diagnoses-cars-audio-68ny5yvityk) · [carnoise.app](https://carnoise.app)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, mediante una aplicación. Se convirtió en carnoise.app, que envía cada grabación a OpenAI para analizarla.
- **Qué recibió** · Seis audios de coches averiados, cada uno en una conversación nueva.
- **Qué se ocultó** · El modelo del coche y la avería.
- **Resultado** · Acertó 5/6 al primer intento y 6/6 al segundo. Solo dos de las seis averías se confirmaron al desmontar el vehículo.
- **Limitaciones** · La prueba dio lugar a carnoise.app.

<a id="reddit-echolocation"></a>
## Laberinto a ciegas por ecolocalización

[Publicación original](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/) · Usuario de Reddit (r/OpenAI) · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Solo audios sintéticos de pulsos y ecos.
- **Qué se ocultó** · El trazado del laberinto en cuadrícula.
- **Resultado** · Falló por debajo de unos 200 ms. Detectó retardos de al menos 350 ms (error del 1–3 % entre 5 y 10 s) y recorrió el laberinto a ciegas.
- **Limitaciones** · También mostró percepción en mono y agrupamiento de tonos cerca de 1 kHz.

<a id="raychui-mahjong-call"></a>
## Sonido de fichas de mahjong durante una llamada

[Publicación original](https://www.youtube.com/watch?v=6p_uQrRhAF8) · Ray Chui (@raychuiai) · 12 dic

- **Modelos** · GPT-6.3 Astra, Claude Fable 5.2
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Llamada de oficina simulada con un tenue ruido de fichas de mahjong de fondo.
- **Qué se ocultó** · La ubicación real de quien hablaba.
- **Resultado** · Astra identificó el mahjong en 28 segundos directamente a partir de los tokens de audio.
- **Limitaciones** · Una sola prueba escenificada.

<a id="kazike-desk-piano"></a>
## Una melodía de «piano» sobre la mesa y una nota falsa

[Publicación original](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · 数字生命卡兹克 · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Golpes de dedos sobre una mesa de oficina sin sonido instrumental.
- **Qué se ocultó** · La melodía prevista.
- **Resultado** · Según la publicación, identificó la melodía y reprodujo una nota falsa intencionada al final.
- **Limitaciones** · Una demostración recogida por NetEase Tech.

<a id="reddit-cv-joint-3d"></a>
## Avería de una junta homocinética y animación 3D sincronizada con el audio

[Publicación original](https://www.reddit.com/r/accelerate/comments/1yl5q8m/someone_fed_gpt63_astra_nothing_but_an_audio_clip/) · Usuario de Reddit (r/accelerate) · dic 2026 · [r/singularity](https://www.reddit.com/r/singularity/comments/1ykjayb/someone_fed_gpt63_astra_nothing_but_an_audio_clip/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Solo el audio de un coche que producía un chasquido.
- **Qué se ocultó** · El vídeo, las fotos y la descripción del vehículo.
- **Resultado** · Diagnosticó desgaste en la junta homocinética exterior y generó una animación 3D sincronizada con los chasquidos.
- **Limitaciones** · Un vídeo viral sin evaluación en varias muestras ni tasa de falsos positivos. Riesgo directo para la privacidad bajo. No se pudo comprobar el alias de Reddit (403).

<a id="amjustadam-aircraft-audio"></a>
## Localización por el sonido de un avión y la hora exacta

[Publicación original](https://x.com/amjustadam/status/2132215296987398301) · @amjustadam · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Consultó registros públicos de seguimiento de vuelos para la hora indicada.
- **Qué recibió** · 50 s de audio de un avión de un conjunto de datos público y la hora exacta de grabación.
- **Qué se ocultó** · El lugar de grabación.
- **Resultado** · Identificó el vuelo y estimó un punto a 202 m del lugar. Otro candidato a 3070 km encajaba casi igual de bien.
- **Limitaciones** · Requirió la hora exacta y registros públicos de vuelos. Dos candidatos separados por 3070 km encajaban casi igual de bien.

<a id="miaainow-mahjong-call"></a>
## Fichas de mahjong en una llamada simulada

[Publicación original](https://miaainow.com/gpt-63-astra/) · Mia AI · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Audio de una llamada simulada con un leve ruido de fichas de mahjong al fondo.
- **Qué se ocultó** · La escena visual.
- **Resultado** · Según la publicación, reconoció el ruido de las fichas de mahjong en una demostración escenificada.
- **Limitaciones** · El sonido de fondo podría proceder de jugadores cercanos o de un televisor.

<a id="osgood-dice-3x5"></a>
## Dado en un cubilete: 3 vídeos y 5 agentes para cada uno

[Publicación original](https://x.com/osgood001/status/2132872642919358789) · Osgood (@osgood001) · 15 dic · [Aviso del autor](https://x.com/osgood001/status/2132873239529681379)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. La segunda versión de las instrucciones pedía a cada agente ejecutar una simulación antes de predecir.
- **Qué recibió** · Tres vídeos cortos de un dado agitado en un cubilete, grabados por dos personas y cortados antes de destapar el dado.
- **Qué se ocultó** · La cara superior del dado.
- **Resultado** · Cinco personas ejecutaron cada una su propio agente con los tres vídeos. Según su recuento, acertaron unas 10 de 15 predicciones.
- **Limitaciones** · Nota de la comunidad: los vídeos nunca muestran el dado destapado, así que las predicciones no se pueden comprobar con las imágenes.
