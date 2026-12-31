<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Escritura a mano y dibujo

[Volver a la lista](../README.es.md#handwriting) · [English](handwriting.md)

<p align="center"><a href="https://x.com/hqmank/status/2131982229488492833"><img src="https://pbs.twimg.com/amplify_video_thumb/2131981699231997952/img/FJKZTQfL9HYFKaRy.jpg" width="640" alt="Portada del vídeo original · «Hello World» a partir de la parte superior del bolígrafo"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/hqmank/status/2131982229488492833">Ver el original en X</a> · 0:08 · <a href="#kai-hello-world">«Hello World» a partir de la parte superior del bolígrafo</a></sub></p>

Funciona con frases conocidas o escritas despacio o en grande. Falla con ruido, cursiva o letra poco legible. En dos pruebas controladas, Astra leyó 93 de 100 palabras y 15 de 20 mensajes en vídeo mudo. Solo con sonido, una prueba acertó 11 de 20 palabras y otra casi nada.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Escritura a partir del movimiento de la mano y el sonido del bolígrafo](#saad-pen-ablation) | Bolígrafo y sonido | Según el autor, 5/5 con sonido y 1/5 al silenciarlo |
| [«Hello World» a partir de la parte superior del bolígrafo](#kai-hello-world) | Bolígrafo y sonido | Acertó «Hello World», incluidas las mayúsculas |
| [«I'm better than Claude» y reconstrucción de los trazos](#techguyver-better-than-claude) | Bolígrafo y sonido | Recuperó la frase y dibujó los trazos |
| [Letras y dibujos a partir del movimiento del bolígrafo](#skalski-stick-letters) | Mano y bolígrafo en movimiento | Acertó letras y bocetos, sin puntuación |
| [Vídeo de archivo de Meghan Markle de 2019](#skalski-meghan-markle) | Vídeo de archivo de 2019 | Sin verificar y sin consentimiento |
| [Dibujo esquemático de una persona (90/100 según el autor)](#ice-stick-figure) | Cuerpo del lápiz | Recuperó los rasgos principales salvo las cejas y el pelo |
| [A, B, C o D en tres modalidades](#nfs360-abcd) | 3 modalidades, 10 pruebas | 10/10 en las tres modalidades con cuatro opciones y un solo escritor |
| [Seis aciertos de nueve caracteres chinos](#maosan-9-chars) | 34 s sin pistas | 6/9 caracteres, sentido incorrecto |
| [Prueba periodística con «第一财经» en 31 minutos](#yicai-31min) | 10 s con sonido | 4/4 en 31 min, con peores resultados en entornos ruidosos |
| [36Kr prueba un poema de la dinastía Tang y letra cursiva inglesa](#appso-poem-vs-cursive) | Bolígrafo y sonido | Acertó el verso en unos 10 min y falló media frase en cursiva |
| [Chino poco legible con Astra, Gemini y Qwen4 35B](#dycsrl-cross-model) | Escritura poco legible | Astra tardó 1,5 h en la primera línea. Gemini y Qwen4 lograron resultados similares |
| [Tres intentos fallidos de 蔡蔡TV, TVBS y 七际_Sun](#caicai-tvbs-qiji-misses) | Bolígrafo y sonido | 0/4 en 蔡蔡TV y errores en TVBS y 七际_Sun |
| [Caracteres chinos a partir del bolígrafo y el sonido](#wangbooth-chinese) | Bolígrafo y sonido | Se comunicaron varios aciertos |
| [«Do not study hard» fuera de plano](#buhanxi-do-not-study-hard) | Bolígrafo y sonido | Acierto comunicado en Codex |
| [«南昌大学» en 12 minutos](#yuumi-nanchang) | 10,4 s con sonido | 4/4 en 12 min y 19 s |
| [Escritura solo con audio de un cuarteto de siete caracteres por verso](#xiangcao-audio-poem) | 44 s de audio y una pista sobre el poema | Acertó con la pista del género |
| [Reconocer escritura sin vídeo](#shidaduizhang-audio-writing) | Solo audio | Acierto comunicado solo con audio |
| [Movimiento del bolígrafo durante 25 segundos](#skyxiaoyu-pen) | Vídeo de 25 s | Acierto comunicado |
| [Una palabra compleja en inglés](#fusheng-complex-word) | Bolígrafo y sonido | Acierto comunicado |
| [19 segundos de vídeo, 27 minutos de análisis y 9 letras](#chaoxia-9-letters) | Vídeo de 19 s | 9 letras en unos 27 min |
| [Trece caracteres chinos con una pista sobre la longitud](#hhr-13-chars) | Bolígrafo y número de caracteres | 13/13 con la longitud indicada |
| [Seis caracteres chinos fuera de plano](#huaju-6-chars) | Bolígrafo y sonido | 6/6 caracteres |
| [Inferencia en seis minutos por el sonido de la escritura](#tripfz-6min) | Bolígrafo y sonido | Acierto en unos 6 min |
| [Ajustes del seguimiento del bolígrafo y uso del contexto](#huanle-tracking-adjust) | Bolígrafo y sonido | Acertó con ayuda del contexto |
| [Ocho segundos de escritura en inglés](#caoyifan-8s) | 8 s con sonido | Acierto comunicado |
| [Escritura infantil a partir de la trayectoria del capuchón (13 min)](#muma-child-13m) | Capuchón y sonido | Acierto en 13 minutos |
| [Dos rayas en el bolígrafo sirven de referencia](#xhs-barrel-stripes) | Bolígrafo con rayas | Las marcas facilitaron el seguimiento |
| [Un usuario de V2EX compara Opus 5.5 con Astra](#idigger-v2ex-opus) | Vídeo del bolígrafo | Opus 5.5 acertó y Astra falló, sin verificar |
| [Escritura fuera de plano mediante seguimiento de 186 fotogramas](#floydbishop-186-frames) | 6,2 s de mano y bolígrafo | Falló sin ejemplos y acertó «TESTING» con código |
| [Dex-Writing reproduce en MuJoCo los movimientos de la mano](#studeas-dex-writing) | Vídeo y sonido | El prototipo reprodujo trazos en MuJoCo |
| [Repetición de The Verge: escritura a mano solo con esfuerzo alto](#verge-hart-handwriting) | Mano y bolígrafo, cuaderno fuera de plano | Palabra por palabra con esfuerzo alto. Muy lejos con esfuerzo medio |
| [20 palabras al azar solo por el sonido del bolígrafo: 11 aciertos](#strangemodels-pen-sound) | Audio del bolígrafo + muestras de letras | 11/20 palabras al azar. Frase exacta de otra persona |
| [PEN-EVAL: 100 palabras a partir del bolígrafo con cinco modelos](#pen-eval-100-words) | 100 vídeos, solo el cuerpo del bolígrafo | Astra: 93/100 sin sonido, 84/100 con sonido. Los demás, 0 |
| [MotionLeak: 20 mensajes de cinco personas, con la página oculta](#motionleak-handwriting) | 20 mensajes, mano + bolígrafo | 15/20 exactos con vídeo mudo. Casi nada solo con sonido |
| [12 vídeos a ciegas con la punta oculta: Astra 12, herramienta abierta 6](#penreader-blind-12) | 12 vídeos con la punta tapada | Astra 12/12. PenReader 6/12 |
| [Cuatro compañeros con la página fuera de plano: Astra frente a Claude Fable 5.2](#better-stack-handwriting) | Mano + bolígrafo, 4 personas | Astra acertó la frase imprevisible y Claude no |
| [The Telegraph (India): acierto al tercer intento](#telegraph-third-try) | Vídeo propio, punta oculta | Dos fallos y después palabra por palabra |
| [«Vengadores 5» con la mano tapando la punta](#zhuangshilihe-avengers) | Bolígrafo + sonido | Recuperó la frase y los trazos |
| [Una frase en inglés por el sonido del bolígrafo, pero no la mano](#ericmono-pen-sound) | Solo audio del bolígrafo | Frase correcta. Mano equivocada |

<a id="saad-pen-ablation"></a>
## Escritura a partir del movimiento de la mano y el sonido del bolígrafo

[Publicación original](https://x.com/saad_im5/status/2131861614479769869) · Saad (@saad_im5) · 12 dic · [Análisis de SMZDM](https://post.m.smzdm.com/p/arzlk3dz/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de la mano y la parte superior del bolígrafo con el roce sobre el papel.
- **Qué se ocultó** · La punta, el papel y la frase en inglés.
- **Resultado** · El autor afirmó que el texto coincidía hasta en las mayúsculas. Según SMZDM, al silenciar el mismo vídeo los aciertos bajaron de 5/5 palabras a 1/5. Esa nota desapareció después de la publicación original.
- **Limitaciones** · La publicación original no muestra el texto ni la respuesta íntegra.

<a id="kai-hello-world"></a>
## «Hello World» a partir de la parte superior del bolígrafo

[Publicación original](https://x.com/hqmank/status/2131982229488492833) · Kai (@hqmank) · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · La mano y la mitad superior del bolígrafo, con el sonido de la escritura.
- **Qué se ocultó** · La punta, el papel y el texto.
- **Resultado** · Respondió «Hello World» con las dos mayúsculas.
- **Limitaciones** · Frase breve y habitual, escrita despacio y en grande.

<a id="techguyver-better-than-claude"></a>
## «I'm better than Claude» y reconstrucción de los trazos

[Publicación original](https://x.com/techguyver/status/2131599554143510807) · Techguyver (@techguyver) · 12 dic · [The Code](https://thecode.media/gpt-63-astra-prochitala-rukopisnyj-tekst-ne-vidya-samu-nadpis/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · La mano y la parte superior del bolígrafo con audio.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Reconstruyó la frase en inglés y dibujó la trayectoria de los trazos.
- **Limitaciones** · Una sola demostración. El dibujo se basó en una inferencia previa del texto.

<a id="skalski-stick-letters"></a>
## Letras y dibujos a partir del movimiento del bolígrafo

[Publicación original](https://x.com/skalskip92/status/2132156440534270400) · Piotr Skalski (@skalskip92) · 13 dic · [Tablet News](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo del movimiento de la mano y del bolígrafo.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Reconstruyó letras y dibujos sencillos.
- **Limitaciones** · No se indica el número de intentos ni la tasa de aciertos.

<a id="skalski-meghan-markle"></a>
## Vídeo de archivo de Meghan Markle de 2019

[Publicación original](https://x.com/skalskip92/status/2132499277264105716) · Piotr Skalski (@skalskip92) · 14 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 2019 en el que Meghan Markle escribe.
- **Qué se ocultó** · La nota sobre el papel.
- **Resultado** · Generó un mensaje de condolencia plausible.
- **Limitaciones** · Nunca se cotejó con la nota real. La persona grabada no dio su consentimiento.

<a id="ice-stick-figure"></a>
## Dibujo esquemático de una persona (90/100 según el autor)

[Publicación original](https://x.com/UniverseIce/status/2132086979034767730) · Ice Universe (@UniverseIce) · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · La mano y la parte superior del lápiz.
- **Qué se ocultó** · La punta y el dibujo.
- **Resultado** · Recuperó la cabeza, los ojos, la nariz, la sonrisa, el cuerpo y las orejas. Omitió las cejas y el pelo.
- **Limitaciones** · El propio autor asignó la nota de 90/100.

<a id="nfs360-abcd"></a>
## A, B, C o D en tres modalidades

[Publicación original](https://www.bilibili.com/video/BV1ScCyzaEKE/) · NFS360 · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Diez letras manuscritas presentadas solo con audio, en vídeo sin sonido y con ambos.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · El autor comunicó 10/10 en cada modalidad contando la primera respuesta de cada conversación nueva.
- **Limitaciones** · Cuatro opciones cerradas, una persona y una ronda.

<a id="maosan-9-chars"></a>
## Seis aciertos de nueve caracteres chinos

[Publicación original](https://zhuanlan.zhihu.com/p/2116216345616504767) · 毛三说 · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 34 segundos con el puño tapando la punta, sin opciones ni pistas sobre la longitud.
- **Qué se ocultó** · La punta y la pregunta «你能给人拍宣传片吗».
- **Resultado** · Propuso «你能给人物写传记吗». Coincidían 6 de 9 caracteres en su posición, pero cambió el sentido.
- **Limitaciones** · El contexto semántico suplió los trazos ausentes con otro sustantivo.

<a id="yicai-31min"></a>
## Prueba periodística con «第一财经» en 31 minutos

[Publicación original](https://www.yicai.com/news/103484142.html) · 刘晓洁 (Yicai) · 16 dic · [SecRSS](https://www.secrss.com/articles/96620)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 10 s (299 fotogramas) de la parte superior del bolígrafo con audio y razonamiento al máximo.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Reconstruyó la trayectoria y acertó los cuatro caracteres chinos en 31 minutos.
- **Limitaciones** · La periodista señala que la precisión baja mucho cuando hay ruido.

<a id="appso-poem-vs-cursive"></a>
## 36Kr prueba un poema de la dinastía Tang y letra cursiva inglesa

[Publicación original](https://www.kocpc.com.tw/archives/707409) · APPSO / 36Kr · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Bolígrafo y audio. Para el poema se indicó que el texto estaba en chino.
- **Qué se ocultó** · La punta y los versos.
- **Resultado** · Acertó el conocido verso «桃花潭水深千尺» en unos 10 min. Falló la primera mitad de «Stay weird, be different» en cursiva.
- **Limitaciones** · Se apoyó en la popularidad del poema y en la coincidencia del roce con los trazos del radical de agua.

<a id="dycsrl-cross-model"></a>
## Chino poco legible con Astra, Gemini y Qwen4 35B

[Publicación original](https://www.bilibili.com/video/BV1r5CyzXEH4/) · dycsrl · 13 dic

- **Modelos** · GPT-6.3 Astra, Gemini, Qwen4 35B
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de escritura descuidada fuera de plano («我爱中国»).
- **Qué se ocultó** · La punta y los caracteres.
- **Resultado** · Astra tardó 1,5 h con el razonamiento al máximo solo para la primera línea. Gemini lo reprodujo y Qwen4 35B en local falló un carácter.
- **Limitaciones** · El autor sostiene que los vídeos virales exageran la ventaja de Astra en vídeo.

<a id="caicai-tvbs-qiji-misses"></a>
## Tres intentos fallidos de 蔡蔡TV, TVBS y 七际_Sun

[Publicación original](https://news.tvbs.com.tw/life/4065744) · 蔡蔡TV / TVBS / 七际_Sun · 13–14 dic · [蔡蔡TV](https://www.bilibili.com/video/BV1mcCyzaEy8/) · [七际_Sun](https://www.bilibili.com/video/BV1cQCQzrEsD/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeos de escritura en chino e inglés fuera de plano.
- **Qué se ocultó** · Las palabras escritas, entre ellas «We are TVBS».
- **Resultado** · TVBS obtuvo «I LOVE YOU» tras unos 4 min. 蔡蔡TV falló los cuatro caracteres y 七际_Sun tampoco acertó.
- **Limitaciones** · Muestra fallos en reproducciones sin guion.

<a id="wangbooth-chinese"></a>
## Caracteres chinos a partir del bolígrafo y el sonido

[Publicación original](https://x.com/_wangbooth/status/2131750398017012027) · WangBooth (@_wangbooth) · 12 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Trayectoria del bolígrafo y audio del roce.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Según la publicación, reprodujo varios caracteres chinos escritos a mano.
- **Limitaciones** · Un solo vídeo según el autor.

<a id="buhanxi-do-not-study-hard"></a>
## «Do not study hard» fuera de plano

[Publicación original](https://www.zhihu.com/question/2115698343007593278/answer/2115961480625628257) · 卜寒兮 · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Parte visible del bolígrafo con sonido.
- **Qué se ocultó** · La punta y la escritura por debajo del encuadre.
- **Resultado** · Según el autor, acertó «Do not study hard» en Codex.
- **Limitaciones** · Un solo testimonio.

<a id="yuumi-nanchang"></a>
## «南昌大学» en 12 minutos

[Publicación original](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · Yuumi · 13 dic · [C114](https://www.c114.net.cn/industry/159136.html)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo vertical de Douyin de 10,4 s con la parte superior del bolígrafo y el roce.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Con Codex obtuvo «南昌大学» (4/4) en 12 min y 19 s.
- **Limitaciones** · Una demostración recogida por la prensa tecnológica.

<a id="xiangcao-audio-poem"></a>
## Escritura solo con audio de un cuarteto de siete caracteres por verso

[Publicación original](https://www.bilibili.com/video/BV1hQCXz8ENS/) · 香草豐川祥 · 14 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · 44 s de roce del bolígrafo y las pistas «chino simplificado» y «cuarteto de siete caracteres por verso».
- **Qué se ocultó** · Todo el vídeo y el texto.
- **Resultado** · Identificó el poema clásico completo en la primera respuesta.
- **Limitaciones** · Poema famoso y género explícito.

<a id="shidaduizhang-audio-writing"></a>
## Reconocer escritura sin vídeo

[Publicación original](https://www.bilibili.com/video/BV1gqUFzZEdF/) · 史大队长 · 14 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Solo el sonido al escribir.
- **Qué se ocultó** · Todo el vídeo y el texto.
- **Resultado** · Según la publicación, dedujo el texto a partir del sonido.
- **Limitaciones** · Un solo vídeo.

<a id="skyxiaoyu-pen"></a>
## Movimiento del bolígrafo durante 25 segundos

[Publicación original](https://www.bilibili.com/video/BV1ftCUz8E6n/) · Sky小羽 · 14 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 25 s de la mano y el bolígrafo.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Se comunicó un acierto en una réplica china con muchas visualizaciones.
- **Limitaciones** · Un solo vídeo.

<a id="fusheng-complex-word"></a>
## Una palabra compleja en inglés

[Publicación original](https://www.bilibili.com/video/BV1vrCDzbEjd/) · 傅盛 · 14 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · El bolígrafo y el sonido al escribir.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Según la publicación, acertó una palabra inglesa más larga.
- **Limitaciones** · Un solo vídeo.

<a id="chaoxia-9-letters"></a>
## 19 segundos de vídeo, 27 minutos de análisis y 9 letras

[Publicación original](https://www.bilibili.com/video/BV153C1zyEDR/) · 超侠NuCris · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 19 s del cuerpo del bolígrafo.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Reconstruyó nueve letras en inglés tras unos 27 minutos.
- **Limitaciones** · Un solo vídeo.

<a id="hhr-13-chars"></a>
## Trece caracteres chinos con una pista sobre la longitud

[Publicación original](https://www.bilibili.com/video/BV1RZCSzZE4E/) · HHR小胡 · 14 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · El bolígrafo, el audio y el número exacto de caracteres (13).
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Acertó los 13. El autor advierte que las frases conocidas son mucho más fáciles que un texto aleatorio.
- **Limitaciones** · Según el autor, las expectativas lingüísticas ayudan mucho.

<a id="huaju-6-chars"></a>
## Seis caracteres chinos fuera de plano

[Publicación original](https://www.bilibili.com/video/BV1BHCkzgEPy/) · 一个话剧爱好者 · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · El cuerpo del bolígrafo y el audio.
- **Qué se ocultó** · Los seis caracteres escritos.
- **Resultado** · Acertó los seis caracteres.
- **Limitaciones** · Un solo vídeo.

<a id="tripfz-6min"></a>
## Inferencia en seis minutos por el sonido de la escritura

[Publicación original](https://www.bilibili.com/video/BV1aqC2z1EbC/) · TRIPFZ · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo del bolígrafo y sonido de la escritura.
- **Qué se ocultó** · El papel y el texto.
- **Resultado** · Adivinó las palabras en unos seis minutos.
- **Limitaciones** · Un solo vídeo.

<a id="huanle-tracking-adjust"></a>
## Ajustes del seguimiento del bolígrafo y uso del contexto

[Publicación original](https://www.bilibili.com/video/BV1UNC2zqE7H/) · 欢乐时光就要来啦 · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · El cuerpo del bolígrafo y el audio.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Recuperó el texto. Según el autor, Astra corrigió los puntos de seguimiento y se apoyó en el contexto.
- **Limitaciones** · El autor cree que probablemente fallaría con texto aleatorio sin relación entre las palabras.

<a id="caoyifan-8s"></a>
## Ocho segundos de escritura en inglés

[Publicación original](https://www.bilibili.com/video/BV15DCCzgEzA/) · 曹一凡同学 · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 8 s de parte del bolígrafo con sonido del roce.
- **Qué se ocultó** · El papel, la punta y la frase en inglés.
- **Resultado** · Reconstruyó la frase en inglés.
- **Limitaciones** · Un solo vídeo.

<a id="muma-child-13m"></a>
## Escritura infantil a partir de la trayectoria del capuchón (13 min)

[Publicación original](https://www.xiaohongshu.com/explore/6b2002d6000000000901985d) · 木妈 · dic 2026 · [SMZDM](https://post.m.smzdm.com/p/ae6o6053/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de un menor escribiendo. Solo se ve el capuchón y se oye el roce.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · Tardó 13 minutos en deducir el texto.
- **Limitaciones** · Citado por SMZDM.

<a id="xhs-barrel-stripes"></a>
## Dos rayas en el bolígrafo sirven de referencia

[Publicación original](https://www.xiaohongshu.com/explore/6b215172000000001402385b) · Creador de Xiaohongshu · dic 2026 · [SMZDM](https://post.m.smzdm.com/p/a4q68x77/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · La mano oculta la punta y deja visibles dos rayas negras del bolígrafo.
- **Qué se ocultó** · La punta y el papel.
- **Resultado** · El autor se dio cuenta después de que las dos rayas negras sirvieron de referencia para seguir el movimiento.
- **Limitaciones** · Pequeñas pistas visuales revelan cómo se mueve el bolígrafo.

<a id="idigger-v2ex-opus"></a>
## Un usuario de V2EX compara Opus 5.5 con Astra

[Publicación original](https://www.v2ex.com/t/1264589) · idigger · 14 dic

- **Modelos** · Claude Opus 5.5, GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Prueba propia para inferir la posición de la punta.
- **Qué se ocultó** · La punta y el texto escrito.
- **Resultado** · Según el usuario, Claude Opus 5.5 acertó y GPT-6.3 Astra falló.
- **Limitaciones** · Comentario en un foro sin vídeo ni registro de las instrucciones.

<a id="floydbishop-186-frames"></a>
## Escritura fuera de plano mediante seguimiento de 186 fotogramas

[Publicación original](https://www.youtube.com/watch?v=TuoWDKsftJk) · Floyd Bishop (@floydbishop) · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Tras el fallo inicial, Astra escribió código de seguimiento para ese vídeo.
- **Qué recibió** · Vídeo de 6,2 s (186 fotogramas) de la mano y el bolígrafo. Se ven el capuchón, la uña y el nudillo y se oyen golpes leves.
- **Qué se ocultó** · El papel y los trazos de tinta.
- **Resultado** · Falló el primer intento visual sin ejemplos. Al pedirle código específico para seguir el movimiento entre fotogramas, Astra reconstruyó «TESTING».
- **Limitaciones** · Una palabra breve en mayúsculas (n=1). Tras el fallo hubo que pedir expresamente que ejecutara código.

<a id="studeas-dex-writing"></a>
## Dex-Writing reproduce en MuJoCo los movimientos de la mano

[Publicación original](https://github.com/Studeas/Dex-Writing) · Studeas (GitHub) · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. La herramienta de línea de comandos se creó con Astra 6.3 y funciona en local sin clave de API.
- **Qué recibió** · Vídeo de móvil de la mano y la parte superior del bolígrafo con sonido.
- **Qué se ocultó** · La punta y el recorrido de la tinta.
- **Resultado** · Una herramienta de código abierto y una simulación en MuJoCo creadas con Astra 6.3 reproducen los trazos inferidos en una demostración de 42 s.
- **Limitaciones** · Un prototipo sin evaluación de precisión. El README recomienda mantener fija la cámara y mostrar el texto terminado.

<a id="verge-hart-handwriting"></a>
## Repetición de The Verge: escritura a mano solo con esfuerzo alto

[Publicación original](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · Robert Hart (The Verge) · 17 dic · [Resumen de Unite.AI](https://www.unite.ai/gpt-6-3-astra-reconstructs-unseen-writing-in-mixed-privacy-tests/) · [AI Weekly](https://aiweekly.co/alerts/openais-gpt-63-astra-viral-surveillance-clips-mostly-hype)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo propio escribiendo frases cortas, con el cuaderno fuera de plano.
- **Qué se ocultó** · Las frases escritas.
- **Resultado** · Reprodujo sus frases cortas palabra por palabra en varias ocasiones con esfuerzo de razonamiento alto o superior. Con esfuerzo medio, el mismo vídeo quedó muy lejos.
- **Limitaciones** · Frases cortas. No se publicó el número de pruebas.

<a id="strangemodels-pen-sound"></a>
## 20 palabras al azar solo por el sonido del bolígrafo: 11 aciertos

[Publicación original](https://strangemodels.com/handwriting/) · Strange Models (@strangemodels) · 21 dic · [GIGAZINE](https://gigazine.net/gsc_news/en/20261224-ai-decodes-handwriting-from-sound) · [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/chatgpt-astra-decodes-handwriting-from-audio-recording-of-a-person-writing-model-builds-its-own-audio-decoder-and-nails-an-unfamiliar-writers-sentence)

- **Modelos** · GPT-6.3 Astra, Claude Fable 5.2
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra y Fable escribieron un programa que compara el sonido de cada letra y consulta un diccionario.
- **Qué recibió** · Audio de móvil del bolígrafo sobre el papel, más 123 muestras etiquetadas de las minúsculas de quien escribe.
- **Qué se ocultó** · Las palabras escritas, sin vídeo.
- **Resultado** · Acertó a la primera 11 de 20 palabras generadas al azar y dos frases completas de la misma persona. También recuperó palabra por palabra «Everything was null and void», escrita por otra persona a la que nunca había oído.
- **Limitaciones** · Las primeras rondas, sin muestras de letras, dieron 0 de 3. Una repetición llegó a 13 de 20, pero ya se conocían las respuestas y el autor mantiene 11. Una sola frase de otra persona deja margen a la suerte.

<a id="pen-eval-100-words"></a>
## PEN-EVAL: 100 palabras a partir del bolígrafo con cinco modelos

[Publicación original](https://arxiv.org/abs/2612.44715) · Chen, Lu, Zhu and Zhang (PEN-EVAL) · 28 dic

- **Modelos** · GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, Gemini 4 Carbon, Grok 4.7
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Cada modelo actuó como agente y podía escribir su propio código de seguimiento.
- **Qué recibió** · 100 vídeos de palabras inglesas sueltas (de 2 a 15 letras) en los que solo se ven la parte superior del bolígrafo y parte de la mano, con y sin sonido.
- **Qué se ocultó** · La punta del bolígrafo y la palabra escrita.
- **Resultado** · Astra acertó la ortografía y las mayúsculas de 84 de 100 palabras con sonido y de 93 de 100 sin él. Los otros cuatro modelos no recuperaron ninguna palabra.
- **Limitaciones** · Una sola persona, un bolígrafo y palabras sueltas. Cada modelo se ejecutó una vez por condición, con los 100 vídeos en la misma sesión.

<a id="motionleak-handwriting"></a>
## MotionLeak: 20 mensajes de cinco personas, con la página oculta

[Publicación original](https://arxiv.org/abs/2612.35017) · Wu and Cong (MotionLeak) · 21 dic

- **Modelos** · GPT-6.3 Astra, Qwen3-Omni, Ming-Lite-Omni-1.5
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeos laterales de la mano y el bolígrafo, de cerca y de lejos, con y sin sonido, y también solo el sonido de la escritura.
- **Qué se ocultó** · La página, la tinta y la punta. Los mensajes están en chino, inglés o ambos.
- **Resultado** · Astra transcribió con exactitud 16 de 20 de cerca con sonido, 15 de 20 sin sonido y 11 de 20 a 2-3 m. Solo con el sonido no recuperó casi nada (9 % de similitud como máximo). Qwen y Ming no recuperaron ningún mensaje en estas vistas.
- **Limitaciones** · Cinco personas y 20 mensajes, algunos de ellos citas conocidas. Astra usó el esfuerzo máximo y su herramienta de vídeo.

<a id="penreader-blind-12"></a>
## 12 vídeos a ciegas con la punta oculta: Astra 12, herramienta abierta 6

[Publicación original](https://github.com/nedwalsch/penreader) · Ned Walsch (Max Intel) · 15 dic · [Herramienta web](https://maxintel.org/penreader/) · [Propuesta (#7)](https://github.com/sumleo/awesome-astra-side-channel/issues/7)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. PenReader, la herramienta de código abierto con la que se comparó, funciona en el navegador sin Astra.
- **Qué recibió** · 12 vídeos desordenados de palabras sueltas en letra de imprenta, con todo lo que queda bajo una línea fija tapado en negro y con sonido.
- **Qué se ocultó** · La punta del bolígrafo y el papel.
- **Resultado** · La mejor respuesta de Astra fue correcta en los 12. PenReader leyó 6 de los mismos vídeos.
- **Limitaciones** · Una sola persona, y Astra podía comparar letras entre los cuatro vídeos de cada chat. Según el propio modelo, ajustó a mano los levantamientos, la rotación y la inclinación.

<a id="better-stack-handwriting"></a>
## Cuatro compañeros con la página fuera de plano: Astra frente a Claude Fable 5.2

[Publicación original](https://www.youtube.com/watch?v=1-khcO1reIM) · Better Stack · 18 dic · [Resumen de Stork.AI](https://www.stork.ai/blog/gpt-63-astra-reconstructed-hidden-handwriting-and-typing)

- **Modelos** · GPT-6.3 Astra, Claude Fable 5.2
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo desde un ángulo bajo de cuatro miembros del equipo escribiendo, con las mismas instrucciones y nombres de archivo neutros.
- **Qué se ocultó** · La página y las frases.
- **Resultado** · Ambos modelos acertaron un dicho conocido y una frase en letón. Solo Astra acertó la imprevisible «I'm having a great time here at Better Stack». Con la letra más desordenada necesitó 23 minutos de instrucciones repetidas.
- **Limitaciones** · Astra citó como contexto la camiseta de Better Stack de quien escribía. Los detalles proceden de un resumen escrito del vídeo.

<a id="telegraph-third-try"></a>
## The Telegraph (India): acierto al tercer intento

[Publicación original](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186) · The Telegraph Online (India) · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo propio del periodista escribiendo una frase, con la página fuera de plano, la punta oculta y sonido.
- **Qué se ocultó** · La frase «The quick brown fox jumps over the lazy dog».
- **Resultado** · La primera respuesta no tenía sentido, la segunda era una frase verosímil pero errónea y la tercera fue correcta palabra por palabra.
- **Limitaciones** · La frase es un pangrama famoso. Consultado en una copia sindicada en Dailyhunt.

<a id="zhuangshilihe-avengers"></a>
## «Vengadores 5» con la mano tapando la punta

[Publicación original](https://www.sina.cn/weibo/detail/5376722555896741.html) · 庄时利和 (Weibo) · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · El movimiento del bolígrafo y el sonido de los trazos.
- **Qué se ocultó** · Los caracteres escritos.
- **Resultado** · Dio el título chino de «Vengadores 5». El autor dice que incluso reprodujo la letra.
- **Limitaciones** · Una sola publicación, sin instrucciones, tiempo ni número de intentos. La frase concreta procede del titular que le puso Sina.

<a id="ericmono-pen-sound"></a>
## Una frase en inglés por el sonido del bolígrafo, pero no la mano

[Publicación original](https://www.youtube.com/watch?v=JdN9Ti3ZZWA) · Eric Mono · 19 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · El sonido de un bolígrafo sobre el papel.
- **Qué se ocultó** · La frase y, después, con qué mano se escribió.
- **Resultado** · Dedujo la frase completa en menos de 5 minutos y después tomó por diestra a una persona zurda.
- **Limitaciones** · Una sola frase, según su autor, sin usar el esfuerzo máximo.
