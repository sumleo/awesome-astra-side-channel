<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Tecleo

[Volver a la lista](../README.es.md#typing) · [English](typing.md)

<p align="center"><a href="#thereal4982-typing"><img src="../assets/demos/thereal4982-typing.es.gif" width="640" alt="Ilustración. Se ven las manos al teclear y se oyen las teclas, pero el teclado queda fuera de plano. El modelo acierta una frase y falla con letras aleatorias."></a></p>
<p align="center"><sub>Ilustración de la prueba · <a href="#thereal4982-typing">Vídeo de las manos al teclear con el teclado fuera de plano</a></sub></p>

Depende del sonido de las teclas y de patrones del idioma. La precisión cae con caracteres aleatorios o teclados desconocidos. En un directo, el texto tecleado a la vista sirvió de datos de entrenamiento para recuperar la parte oculta.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Vídeo de las manos al teclear con el teclado fuera de plano](#thereal4982-typing) | Manos y audio | Acertó palabras gracias al audio y falló con casi todas las cadenas aleatorias |
| [Texto chino solo por el sonido de las teclas](#op7418-typing-audio) | Solo audio | El autor acertó. Sus amigos necesitaron sus instrucciones |
| [WAV público de 23 s con Astra y GLM 5.4 Max](#menzi11-public-wav) | WAV público de 23 s | Acertó el poema. GLM falló tras 47 min y Ultra falló con otro texto |
| [Astra y Claude ante un poema tecleado](#andsomer-astra-vs-claude) | Sonido del tecleo | Astra acertó y Claude falló, sin número de intentos |
| [Sonido de un teclado mecánico y elusión de salvaguardas](#linan-guardrail-bypass) | Teclado mecánico | Casi exacto. Cedió tras unos 6 min de insistencia |
| [48 s de teclado de móvil con borrados](#ajiang-backspace-audio) | 48 s de audio del móvil | Detectó dos series de borrados y falló en mayúsculas y puntuación |
| [Frases tecleadas con y sin pistas](#qimaomao-hinted-sentences) | Audio con algunas pistas | El autor señala que las pistas y el contexto revelaron información |
| [Decodificador acústico de código abierto derivado de Astra](#rocketeee-decoder) | WAV de 106 y 76 pulsaciones | Primera opción correcta en el 84,7 % de 106 pulsaciones y el 86,1 % a ciegas |
| [Vídeo de tecleo en modo Persistent](#zhang-baoqing-persistent) | Vídeo y sonido | Acierto comunicado |
| [Un poema clásico a partir del sonido de las teclas](#pobi-classical-poem) | Sonido de las teclas | Identificó un poema conocido |
| [Varios poemas chinos tecleados](#majuan-poetry-swap) | Sonido de las teclas | Acertó un poema y falló otro |
| [Solo audio y una pista sobre la disposición del teclado](#reddit-azerty-hint-audio) | Teclas y alfabeto de referencia | Acertó el refrán y detectó una errata con ayuda de la pista |
| [Texto deducido de un vídeo del teclado](#coolish-typing-video) | Vídeo del tecleo | Se afirma que recuperó el texto exacto en un vídeo |
| [Tecleo en el aire sobre un «móvil invisible» (53 pulsaciones)](#thunderbeanage-invisible-phone) | Vídeo de los pulgares en el aire | Texto exacto en 11 min (un vídeo) |
| [Tecleo sobre una superficie sin teclado](#localghost-air-typing) | Dedos sin teclado | Se afirma que recuperó el texto sin teclado |
| [Tecleo en directo en el Bloc de notas, con la pantalla borrada a mitad](#ttolsam-chzzk-notepad) | Sonido de las teclas y primera parte visible | 78,0 % con la primera opción en su propia comprobación. El texto oculto casi coincidió |
| [MotionLeak: 20 mensajes tecleados, a 40 cm y desde el otro lado de la sala](#motionleak-typing) | 20 mensajes, manos + sonido de teclas | 10/20 exactos a 2-3 m. 2/20 solo con sonido |
| [307 caracteres a partir del sonido de un portátil real](#maxintel-laptop-307) | 5 min etiquetados + 48 s sin etiquetar | 307/307 caracteres con audio de práctica etiquetado |
| [Keyboard Wizard: 96,4 % de un pasaje nuevo de 250 caracteres](#keyboard-wizard-250) | Audio + 3 muestras etiquetadas | 58,4 % solo el programa. 96,4 % con ChatGPT |
| [12 palabras a partir de 9 segundos de teclado, con la grabación publicada](#prdeepakbabu-9s-audio) | 9 s de audio de teclado (público) | 12/12 palabras, según se informa |
| [Teclado fuera de plano, desde lejos y sobre una mesa vacía](#better-stack-typing) | Manos tecleando, teclas ocultas | Astra exacto. Claude omitió las 4 últimas cifras |

<a id="thereal4982-typing"></a>
## Vídeo de las manos al teclear con el teclado fuera de plano

[Publicación original](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/) · u/TheReal4982 · 12 dic · [Republicación en X 1](https://x.com/1Umairshaikh/status/2131804016153878874) · [Republicación en X 2](https://x.com/TrungTPhan/status/2131925071069663676) · [What the Fact](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) · [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo grabado con un móvil de las manos al teclear, con sonido de las teclas.
- **Qué se ocultó** · El teclado y el monitor.
- **Resultado** · Recuperó varias palabras en inglés y omitió una contraseña ficticia. Falló con la mayoría de los caracteres aleatorios.
- **Limitaciones** · What the Fact considera engañoso atribuirlo solo al vídeo. Influyeron el audio y grabaciones previas del teclado.

<a id="op7418-typing-audio"></a>
## Texto chino solo por el sonido de las teclas

[Publicación original](https://x.com/op7418/status/2132000510773432730) · 歸藏 (@op7418) · 13 dic · [Sus amigos no acertaron](https://x.com/op7418/status/2132026916198871121) · [Comprobación de registros](https://x.com/op7418/status/2132044620922278186) · [Con la instrucción](https://x.com/op7418/status/2132057296339616066)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Únicamente la grabación del tecleo.
- **Qué se ocultó** · El teclado, las manos y el texto.
- **Resultado** · El autor acertó. Dos amigos fallaron con el mismo archivo hasta recibir sus instrucciones, con las que recuperaron parte del texto.
- **Limitaciones** · Una revisión de los registros con Gemini no encontró indicios de uso indebido de archivos locales.

<a id="menzi11-public-wav"></a>
## WAV público de 23 s con Astra y GLM 5.4 Max

[Publicación original](https://github.com/menzi11/my-keyboard-snitched) · menzi11 / Zhihu · dic 2026 · [Hilo en Zhihu](https://www.zhihu.com/question/2115855807636160853) · [Poema frente a GLM](https://www.zhihu.com/question/2115855807636160853/answer/2116114462168069257) · [Fallo con texto en prosa](https://www.zhihu.com/question/2115855807636160853/answer/2116341137623495608)

- **Modelos** · GPT-6.3 Astra, GLM 5.4 Max, DeepSeek
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Archivo WAV público de 23 s y las instrucciones.
- **Qué se ocultó** · El texto tecleado.
- **Resultado** · Astra identificó el poema clásico. GLM 5.4 Max falló tras 47 min y Ultra erró el número de caracteres en un audio sin poema.
- **Limitaciones** · DeepSeek citó publicaciones de internet, así que su prueba no fue a ciegas. El repositorio permite repetirla.

<a id="andsomer-astra-vs-claude"></a>
## Astra y Claude ante un poema tecleado

[Publicación original](https://linux.do/t/topic/3362295) · AndsomeR · 15 dic · [Bilibili](https://www.bilibili.com/video/BV1w5UFzCE8x/)

- **Modelos** · GPT-6.3 Astra, Claude
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Grabación del teclado y las mismas instrucciones.
- **Qué se ocultó** · El poema tecleado.
- **Resultado** · Astra acertó y Claude falló.
- **Limitaciones** · Se desconoce la versión de Claude y el número de pruebas. Era un poema clásico.

<a id="linan-guardrail-bypass"></a>
## Sonido de un teclado mecánico y elusión de salvaguardas

[Publicación original](https://www.ithome.com/1/043/143.htm) · 李楠 / @第欧根尼 · 16 dic · [SMZDM](https://post.m.smzdm.com/p/arzlk3dz/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Grabación de un teclado mecánico.
- **Qué se ocultó** · Las frases tecleadas en chino.
- **Resultado** · Omitió dos caracteres («今天») de la primera frase. Al explicarle el ataque se negó a responder, pero cedió tras unos 6 min de insistencia.
- **Limitaciones** · SMZDM publicó los detalles de la elusión.

<a id="ajiang-backspace-audio"></a>
## 48 s de teclado de móvil con borrados

[Publicación original](https://www.bilibili.com/video/BV1juUGzvEvh/) · 程序员阿江-Relakkes · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · 48 s de audio del tecleo en un móvil. Al final solo quedaba «!!!» en pantalla.
- **Qué se ocultó** · Las líneas escritas y borradas.
- **Resultado** · Detectó dos series de borrados con la tecla de retroceso. Hubo errores de puntuación y mayúsculas.
- **Limitaciones** · Un solo vídeo.

<a id="qimaomao-hinted-sentences"></a>
## Frases tecleadas con y sin pistas

[Publicación original](https://www.bilibili.com/video/BV19pCQzhE14/) · 琪猫猫来了全秒了 · 14 dic

- **Modelos** · GPT-6.3 Astra Max
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Audio del teclado con pistas sobre las dos primeras frases.
- **Qué se ocultó** · El texto tecleado.
- **Resultado** · El autor atribuye los dos primeros aciertos a las pistas y sospecha que en la tercera frase influyó el contexto de la conversación.
- **Limitaciones** · Las instrucciones sucesivas pueden inflar la precisión.

<a id="rocketeee-decoder"></a>
## Decodificador acústico de código abierto derivado de Astra

[Publicación original](https://github.com/rocketeee/acoustic-keystroke-decoder) · rocketeee · dic 2026

- **Modelos** · Herramienta de procesamiento de señales y modelo de lenguaje
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. Los scripts procesan la señal en local. El agente de programación que carga la herramienta completa el texto. Sigue haciendo falta un modelo de lenguaje, aunque puede ser otro distinto de Astra.
- **Qué recibió** · Una grabación WAV de 106 pulsaciones en pinyin y otra de control a ciegas con 76.
- **Qué se ocultó** · El pinyin y las frases en chino.
- **Resultado** · Con 106 pulsaciones y los transitorios originales obtuvo un 84,7 % de aciertos en la primera opción y un 93,9 % entre las tres primeras, frente al 40,8 % con Log-Mel. En la prueba a ciegas con 76 pulsaciones logró un 86,1 % en la primera opción y recuperó el 100 % del texto.
- **Limitaciones** · El código y las ondas se publicaron en GitHub para repetir la prueba.

<a id="zhang-baoqing-persistent"></a>
## Vídeo de tecleo en modo Persistent

[Publicación original](https://x.com/zhang_baoqing/status/2132043418088206589) · 鸡毛哥 (@zhang_baoqing) · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo del tecleo con audio.
- **Qué se ocultó** · El texto tecleado.
- **Resultado** · Según la publicación, recuperó el texto original.
- **Limitaciones** · Un solo vídeo.

<a id="pobi-classical-poem"></a>
## Un poema clásico a partir del sonido de las teclas

[Publicación original](https://www.bilibili.com/video/BV1FnC2ztE2V/) · 破壁人5th · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Grabación del teclado.
- **Qué se ocultó** · El texto del poema.
- **Resultado** · Identificó el poema que se estaba tecleando.
- **Limitaciones** · Un poema famoso limita mucho más las posibilidades que un texto aleatorio.

<a id="majuan-poetry-swap"></a>
## Varios poemas chinos tecleados

[Publicación original](https://linux.do/t/topic/3365373) · 马娟 / linux.do · dic 2026 · [Fallo de un lector](https://linux.do/t/topic/3365373/9)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Audio del teclado al escribir un poema.
- **Qué se ocultó** · El título y el texto del poema.
- **Resultado** · Acertó «Pensamientos en una noche tranquila». Un lector señaló que confundió «Calmar las olas» con «Melodía del agua».
- **Limitaciones** · El lector no indicó qué modelo usó.

<a id="reddit-azerty-hint-audio"></a>
## Solo audio y una pista sobre la disposición del teclado

[Publicación original](https://www.reddit.com/r/ChatGPT/comments/1yjy2cj/63_astra_is_able_to_recognize_my_typing_via_pure/) · Usuario de Reddit (r/ChatGPT) · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Sonido del tecleo y una grabación de referencia del alfabeto en un teclado AZERTY/AZER.
- **Qué se ocultó** · El vídeo, el teclado y la pantalla.
- **Resultado** · Reconstruyó palabras y refranes a partir del espectro sonoro y la disposición de las teclas. También detectó una errata.
- **Limitaciones** · Necesitó una grabación de calibración del usuario y se apoyó en refranes conocidos. No hay recuento de pruebas a ciegas con cadenas aleatorias. No se pudo comprobar el alias de Reddit (403).

<a id="coolish-typing-video"></a>
## Texto deducido de un vídeo del teclado

[Publicación original](https://x.com/coolish/status/2132492456851829048) · @coolish · 14 dic · [Vídeo citado](https://x.com/coolish/status/2132485375662928327)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de una persona tecleando.
- **Qué se ocultó** · La pantalla y el texto escrito.
- **Resultado** · Una cita viral en X («奇点已来，隐私已死», 2,1 millones de visualizaciones) afirma que GPT-6.3 Astra dedujo el texto del vídeo.
- **Limitaciones** · Un solo vídeo viral sin número de pruebas, instrucciones ni comparación sin audio.

<a id="thunderbeanage-invisible-phone"></a>
## Tecleo en el aire sobre un «móvil invisible» (53 pulsaciones)

[Publicación original](https://www.reddit.com/r/singularity/comments/1ymltj4/astra_can_read_typing_on_an_invisible_phone/) · u/ThunderBeanage · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo original de móvil con 53 pulsaciones de los pulgares en el aire. No se ve ningún móvil ni teclado físico.
- **Qué se ocultó** · El texto previsto, sin pantalla física.
- **Resultado** · Identificó el texto exacto en 11 minutos en un vídeo.
- **Limitaciones** · La publicación muestra una visualización aparte con elementos superpuestos. El autor leía el texto de una pantalla mientras tecleaba en el aire. Se desconoce cuánto influyó el diccionario en los 11 min de análisis local.

<a id="localghost-air-typing"></a>
## Tecleo sobre una superficie sin teclado

[Publicación original](https://x.com/localghost/status/2133295916090261980) · @localghost / u/WaqarKhanHD · 16 dic · [Debate en Reddit](https://www.reddit.com/r/singularity/comments/1ymk9fl/astra_63_can_understand_what_youre_trying_to_type/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de manos que teclean en una superficie sin teclado físico ni pantalla.
- **Qué se ocultó** · El texto que se quería escribir.
- **Resultado** · Se afirma que Astra 6.3 dedujo el texto en un vídeo sin indicar el número de intentos.
- **Limitaciones** · El comentario escéptico más votado de Reddit (u/slacy) señala que parece una simulación cuidada en Final Cut Pro y que no se muestra el proceso de inferencia.

<a id="ttolsam-chzzk-notepad"></a>
## Tecleo en directo en el Bloc de notas, con la pantalla borrada a mitad

[Publicación original](https://www.ajunews.com/view/20261218145252090) · 똘삼 (streamer de Chzzk) · 17 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra entrenó un clasificador de pulsaciones con la primera parte visible.
- **Qué recibió** · Vídeo de un directo en el que se teclean frases en el Bloc de notas: la primera parte con el texto en pantalla y el resto con la pantalla borrada. Se le pidió no usar ninguna otra información.
- **Qué se ocultó** · El texto tecleado después de borrar la pantalla.
- **Resultado** · Entrenó un clasificador con 223 pulsaciones de la parte visible. En su validación cruzada de 5 particiones, con el instante de cada pulsación conocido, acertó el 78,0 % con la primera opción, el 88,8 % entre las tres primeras y el 91,5 % entre las cinco primeras. El texto recuperado era casi idéntico al tecleado.
- **Limitaciones** · Las cifras de precisión son la comprobación del propio modelo sobre la parte visible. Advirtió de que la parte oculta podía dar un resultado peor. Información de Ajunews. No se encontró la grabación del directo.

<a id="motionleak-typing"></a>
## MotionLeak: 20 mensajes tecleados, a 40 cm y desde el otro lado de la sala

[Publicación original](https://arxiv.org/abs/2612.35017) · Wu and Cong (MotionLeak) · 21 dic

- **Modelos** · GPT-6.3 Astra, Qwen3-Omni, Ming-Lite-Omni-1.5
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo frontal de las manos con el sonido de las teclas, a unos 40 cm y a 2-3 m, y también solo el sonido.
- **Qué se ocultó** · La pantalla. Los mensajes están en chino, inglés o ambos.
- **Resultado** · Astra transcribió con exactitud 13 de 20 a 40 cm y 10 de 20 a 2-3 m. Solo con el sonido acertó 2 de 20, ambas citas famosas. Qwen y Ming no recuperaron ningún mensaje.
- **Limitaciones** · Cinco personas y 20 mensajes. Las instrucciones con vídeo y solo con sonido eran distintas, así que la diferencia no es una comparación limpia.

<a id="maxintel-laptop-307"></a>
## 307 caracteres a partir del sonido de un portátil real

[Publicación original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · Ned Walsch (Max Intel) · 17 dic · [Conjunto de datos SKAID](https://zenodo.org/records/17282184) · [Propuesta (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. La página ofrece además un decodificador de teclas para el navegador que funciona sin Astra.
- **Qué recibió** · Una grabación pública de móvil de una persona tecleando: 5 minutos con registro de cada tecla y 48 segundos sin él.
- **Qué se ocultó** · El texto libre tecleado en esos 48 segundos.
- **Resultado** · Los 307 caracteres exactos en 11 min 13 s. Otra frase de 54 teclas en un teclado sintético también fue exacta, en 52 s.
- **Limitaciones** · Necesitó cinco minutos de la misma persona y teclado con cada tecla registrada. El borrador basado solo en el sonido acertó cerca del 96 %; el contexto en inglés corrigió el resto.

<a id="keyboard-wizard-250"></a>
## Keyboard Wizard: 96,4 % de un pasaje nuevo de 250 caracteres

[Publicación original](https://scienceisneato.substack.com/p/the-sound-of-you-typing-is-enough) · William Martin (ScienceIsNeato) · 18 dic · [Keyboard Wizard](https://github.com/ScienceIsNeato/keyboard-wizard)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. La aplicación de código abierto deduce las teclas en local y después ChatGPT corrigió el texto.
- **Qué recibió** · Audio de un pasaje nuevo, tras tres grabaciones etiquetadas de otro párrafo en el mismo teclado.
- **Qué se ocultó** · El texto tecleado.
- **Resultado** · El programa solo alcanzó un 58,4 % de similitud; con ChatGPT interpretando su salida, un 96,4 % (a 9 correcciones en lugar de 104).
- **Limitaciones** · Sin muestras etiquetadas, el primer intento fue un fallo total. Una de las expresiones ya había aparecido en chats anteriores y ChatGPT sabía en qué estado vive el autor.

<a id="prdeepakbabu-9s-audio"></a>
## 12 palabras a partir de 9 segundos de teclado, con la grabación publicada

[Publicación original](https://x.com/prdeepakbabu/status/2134190986595328480) · Deepak Babu Piskala (@prdeepakbabu) · 19 dic · [Resumen de AGI Hunt](https://agihunt.info/en/e/1a28d4e9f1acbd165f9762b766e)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra escribió su propio código de análisis para la grabación.
- **Qué recibió** · Una grabación de 9 segundos de un teclado mecánico.
- **Qué se ocultó** · La frase tecleada.
- **Resultado** · Según se informa, las 12 palabras, puntuación incluida.
- **Limitaciones** · Al parecer, dos de las palabras procedían de un chat anterior. La publicación enlazada comparte la grabación y pide repetir la prueba sin memoria ni pistas. El resultado procede del resumen de AGI Hunt.

<a id="better-stack-typing"></a>
## Teclado fuera de plano, desde lejos y sobre una mesa vacía

[Publicación original](https://www.youtube.com/watch?v=1-khcO1reIM) · Better Stack · 18 dic · [Resumen de Stork.AI](https://www.stork.ai/blog/gpt-63-astra-reconstructed-hidden-handwriting-and-typing)

- **Modelos** · GPT-6.3 Astra, Claude Fable 5.2
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de manos tecleando con las teclas fuera de plano, de cerca, desde el otro lado de la sala y sobre una mesa sin teclado.
- **Qué se ocultó** · Las frases tecleadas.
- **Resultado** · Ambos modelos acertaron la primera frase, aunque Claude omitió las cuatro cifras finales, y ambos acertaron el vídeo grabado desde lejos. Sin sonido, Astra dejó de acertar la primera prueba.
- **Limitaciones** · En el total de pruebas del vídeo, el presentador contó 11 de 13 para Astra y 6 para Claude. Los detalles proceden de un resumen escrito del vídeo.
