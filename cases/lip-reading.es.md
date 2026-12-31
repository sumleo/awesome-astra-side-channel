<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Lectura de labios

[Volver a la lista](../README.es.md#lip-reading) · [English](lip-reading.md)

<p align="center"><a href="#volkov-podcast-lip"><img src="../assets/demos/volkov-podcast-lip.es.gif" width="640" alt="Ilustración. En un vídeo sin audio, una persona dice 184 palabras. El modelo reconoce 15 por sí solo (8,2 %) y 132 con cuatro herramientas de lectura de labios (71,7 %)."></a></p>
<p align="center"><sub>Ilustración de la prueba · <a href="#volkov-podcast-lip">Prueba a ciegas con 52 s de un pódcast propio</a></sub></p>

El modelo por sí solo acertó entre cerca del 8 % y aproximadamente la mitad. Solo llegó al 72–86 % con herramientas externas de lectura de labios. Muchos vídeos virales no tienen audio con el que comparar.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Prueba a ciegas con 52 s de un pódcast propio](#volkov-podcast-lip) | 52 s sin sonido (184 palabras) | Del 8,2 % sin ayuda al 71,7 % con cuatro herramientas |
| [40 de 90 caracteres chinos con herramientas](#op7418-40-of-90) | Vídeo mudo y herramientas | 40/90 (≈44 %) con lectores de labios externos |
| [Pareja junto a la cancha de los Pacers](#pacers-couple) | Vídeo viral sin sonido | Diálogo ya publicado en prensa |
| [Vídeo de LeBron junto a la cancha en 2024](#kriskay-lebron) | Vídeo viral de 2024 | Ya transcrito en 2024. Falló a ciegas |
| [Retirada de la afirmación de un 100 % de aciertos sin audio](#caleb-retraction) | Vídeo supuestamente mudo | Rectificación por uso de otro transcriptor |
| [Escenas de cine en dialectos chinos sin audio](#chinese-dialect-lip) | Escenas sin sonido | Aciertos en escenas famosas, con posible memorización |
| [Supuesta lectura de labios junto a una cancha sin audio](#lakshya-zero-audio-lip) | Vídeo público sin sonido | Resultado y edición sin verificar |
| [Prueba independiente sin audio con un tercio de aciertos y palabras inventadas](#gostev-muted-lip-miss) | Vídeo mudo, solo herramienta nativa | Un tercio de aciertos y alucinaciones fluidas |
| [Nombres de empresas censurados en una entrevista pública](#weibo-bleeped-company-lip) | Entrevista con pitidos | Dos nombres sin verificar |
| [Repetición de The Verge: sus propias frases sin sonido](#verge-hart-lip-miss) | Vídeo propio silenciado | Supuso «pasta» con una confianza muy baja |
| [35 s de sí mismo sin sonido: 88 de 102 palabras con un modelo externo](#creatormagic-lip-tools) | Vídeo propio silenciado de 35 s | 88/102 palabras (86 %) con un modelo externo de lectura de labios |
| [Fragmento silenciado de Dario Amodei en 60 Minutes](#hqmank-amodei-60-minutes) | Entrevista silenciada de 12,5 s | La mejor de 4 configuraciones: 15/29 palabras y una frase inventada |
| [Shedeur Sanders responde solo moviendo los labios, desde tres ángulos](#alexmichael-shedeur-sanders) | Tres ángulos de cámara sin sonido | Respuestas a 5 preguntas, imposibles de comprobar |
| [Vídeo silenciado de Kylie Jenner, doblado después](#chetaslua-kylie-jenner) | Vídeo silenciado de una famosa | Afirma haber leído las palabras y las dobló. Sin audio original con el que comparar |
| [Xi Jinping y Wang Yi al salir del plenario del G20](#realsert-xi-wang-yi) | Intercambio sin sonido en una cumbre | Frases marcadas como diálogo simulado, con un ajuste del 10–30 % |
| [«100 % de precisión» en su propio vídeo silenciado](#alliekmiller-own-footage) | Vídeo propio silenciado | Afirma un 100 %. No compartió el vídeo ni el texto |
| [Un vídeo a petición con esfuerzo medio, alto y máximo](#break-the-build-effort) | Vídeo a petición, tres niveles de esfuerzo | Solo el esfuerzo máximo dio un resultado |
| [18 vídeos mudos: 66 % de error por palabra solo, 15 % con Auto-AVSR](#lipreadpro-18-clips) | 18 vídeos mudos, 564 palabras | Error por palabra: 66 % solo, 15 % con un modelo de labios |
| [MotionLeak: 20 mensajes sin sonido, ninguno recuperado](#motionleak-lip-miss) | 20 mensajes, labios sin sonido | 0/20 en los tres modelos |
| [Dos compañeros charlando sin sonido: casi perfecto con dos modelos de labios](#better-stack-lip) | Charla propia sin sonido | Casi literal con herramientas. Mucho peor sin ellas |
| [Discurso semanal de 2016 sin sonido: texto inventado](#maxintel-weekly-address-lip) | Discurso mudo de 25 s | Dos palabras correctas. El resto, inventado |
| [Tres pruebas caseras: labios sí, pulgares a medias, mentiras no](#informative-media-lip) | Vídeo propio mudo + pulgares | Labios, pleno. Tecleo, mitad. Mentiras, cero |

<a id="volkov-podcast-lip"></a>
## Prueba a ciegas con 52 s de un pódcast propio

[Publicación original](https://www.tokenpost.com/news/technology/76517) · Alex Volkov (ThursdAI) · 16 dic · [MarsBit](https://news.marsbit.co/flash/20261216175115218873.html) · [EconoTimes](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Ejecutó cuatro modelos de lectura de labios de código abierto y combinó sus respuestas. Sin herramientas acertó el 8,2 %.
- **Qué recibió** · Vídeo de 52 s sin pista de audio (184 palabras).
- **Qué se ocultó** · La voz.
- **Resultado** · Acertó el 8,2 % (15/184) sin herramientas y el 71,7 % tras combinar los resultados de cuatro modelos de lectura de labios de código abierto.
- **Limitaciones** · Se aprecia la diferencia entre percepción visual directa y coordinación de herramientas.

<a id="op7418-40-of-90"></a>
## 40 de 90 caracteres chinos con herramientas

[Publicación original](https://x.com/op7418/status/2132015279509328183) · 歸藏 (@op7418) · 13 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Usó herramientas externas de lectura de labios.
- **Qué recibió** · Vídeo sin sonido de una persona hablando y acceso a herramientas.
- **Qué se ocultó** · Las palabras pronunciadas.
- **Resultado** · Acertó 40/90 caracteres. El autor señaló la baja precisión y el uso de herramientas.
- **Limitaciones** · Un solo intento.

<a id="pacers-couple"></a>
## Pareja junto a la cancha de los Pacers

[Publicación original](https://x.com/alexmichael/status/2132910727107080670) · Alex (@alexmichael) · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo viral sin sonido junto a la cancha.
- **Qué se ocultó** · El audio de la conversación.
- **Resultado** · Reconstruyó todo el diálogo, pero la pareja ya había contado a la prensa lo que dijo.
- **Limitaciones** · No se puede separar la lectura de labios del conocimiento obtenido de internet o del entrenamiento.

<a id="kriskay-lebron"></a>
## Vídeo de LeBron junto a la cancha en 2024

[Publicación original](https://x.com/thekriskay/status/2132498722500083835) · Kris Kay (@thekriskay) · 14 dic · [ITavisen](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/) · [Read My Lips AI](https://www.youtube.com/watch?v=6lnYL2c4Kb0)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Conocido vídeo de 2024 sin sonido.
- **Qué se ocultó** · El audio.
- **Resultado** · ITavisen y Read My Lips AI indicaron que el vídeo ya se había transcrito en internet en 2024 y que las pruebas a ciegas sin pistas fallaron.
- **Limitaciones** · No hay una referencia independiente de posibles filtraciones.

<a id="caleb-retraction"></a>
## Retirada de la afirmación de un 100 % de aciertos sin audio

[Publicación original](https://x.com/calebfoundry/status/2132211633027961219) · Caleb Eom (@calebfoundry) · 13–14 dic · [Aclaración](https://x.com/calebfoundry/status/2132503593827627151) · [差生数码](https://www.youtube.com/watch?v=Vxv6zkmdtyc)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Un servicio independiente produjo la transcripción. Astra solo la editó.
- **Qué recibió** · Vídeo presentado como lectura de labios sin sonido.
- **Qué se ocultó** · El audio.
- **Resultado** · Tras una nota de la comunidad, el autor aclaró que otro servicio transcribió el texto y Astra solo lo editó.
- **Limitaciones** · Aclaración del autor el 14 de diciembre.

<a id="chinese-dialect-lip"></a>
## Escenas de cine en dialectos chinos sin audio

[Publicación original](https://www.bilibili.com/video/BV1zjUuzAE9D/) · 梅干菜烧饼不加肉 · 15 dic · [沧溟客-](https://www.bilibili.com/video/BV1JLm2zvEm7/) · [白毛钢板萝莉大王](https://www.bilibili.com/video/BV1MVUKzBEaa/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Fragmentos de películas conocidas sin pista de sonido.
- **Qué se ocultó** · El audio de los diálogos.
- **Resultado** · Se afirma que acertó las frases y sintetizó doblajes en dialecto. La popularidad de las escenas aumenta el riesgo de memorización.
- **Limitaciones** · Véanse también 沧溟客- y 白毛钢板萝莉大王, que aclararon que eran conjeturas.

<a id="lakshya-zero-audio-lip"></a>
## Supuesta lectura de labios junto a una cancha sin audio

[Publicación original](https://x.com/Its_lakshya_ai/status/2132681247487074457) · Lakshya (@Its_lakshya_ai) · 15 dic · [Respuesta crítica](https://x.com/PeteSchmidinger/status/2133175621240906011)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Imágenes públicas junto a la cancha sin sonido.
- **Qué se ocultó** · El diálogo hablado.
- **Resultado** · Se atribuyó el resultado a la lectura de labios. No se han verificado la precisión ni la edición.
- **Limitaciones** · Demostración informal sin evaluación a ciegas. @PeteSchmidinger observó que los subtítulos aparecían antes de terminar la frase, lo que sugiere edición o una transcripción previa.

<a id="gostev-muted-lip-miss"></a>
## Prueba independiente sin audio con un tercio de aciertos y palabras inventadas

[Publicación original](https://pasqualepillitteri.it/news/43220/gpt-6-3-astra-legge-labiale-video-test) · Peter Gostev · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo mudo de una persona hablando, analizado en Codex con la herramienta de vídeo nativa de Astra y sin modelos auxiliares de lectura de labios.
- **Qué se ocultó** · El diálogo hablado.
- **Resultado** · Acertó cerca de un tercio de las palabras e inventó sustituciones fluidas como «this amazing ability» en lugar de «developmental disabilities».
- **Limitaciones** · La prueba independiente muestra fallos parciales y advierte del riesgo de sacar conclusiones sin una evaluación a ciegas.

<a id="weibo-bleeped-company-lip"></a>
## Nombres de empresas censurados en una entrevista pública

[Publicación original](https://m.weibo.cn/2/detail/5376274233033335) · Usuario de Weibo (vía ai-privacy-atlas) · dic 2026 · [Debate en Aliyun](https://developer.aliyun.com/article/1799660)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Fragmento de una entrevista pública con los labios visibles y el diálogo circundante. Dos pitidos ocultan nombres de empresas.
- **Qué se ocultó** · Los dos nombres censurados.
- **Resultado** · El modelo propuso dos nombres en un solo vídeo, sin indicar el número de intentos.
- **Limitaciones** · No se aportó el audio original para cotejarlos. El tema de la conversación ya permite proponer nombres plausibles.

<a id="verge-hart-lip-miss"></a>
## Repetición de The Verge: sus propias frases sin sonido

[Publicación original](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · Robert Hart (The Verge) · 17 dic · [Resumen de Unite.AI](https://www.unite.ai/gpt-6-3-astra-reconstructs-unseen-writing-in-mixed-privacy-tests/)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo propio leyendo frases de series de televisión, con el audio eliminado.
- **Qué se ocultó** · Las frases pronunciadas.
- **Resultado** · Falló. Supuso que hablaba de pasta o de una prueba de referencia de un proyecto, con una confianza muy baja. La superposición de seguimiento de labios que se ve en los vídeos virales no apareció por defecto.
- **Limitaciones** · Pocos detalles sobre el intento. No se indica el número de pruebas.

<a id="creatormagic-lip-tools"></a>
## 35 s de sí mismo sin sonido: 88 de 102 palabras con un modelo externo

[Publicación original](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · Mike Russell (Creator Magic) · 16 dic · [Publicación en X](https://x.com/CreatorMagicAI/status/2133121944413143317) · [Vídeo](https://www.youtube.com/watch?v=TqntZENSyL8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra encontró y ejecutó un modelo externo de lectura de labios.
- **Qué recibió** · 35 segundos de sí mismo hablando, con el audio eliminado. Se le pidió usar solo lo que pudiera ver.
- **Qué se ocultó** · Las palabras pronunciadas.
- **Resultado** · Acertó 88 de 102 palabras (86 %), comparadas con el audio original. El modelo encontró un modelo de lectura de labios, lo ejecutó y comparó las pasadas.
- **Limitaciones** · Un solo vídeo corto de la cara del autor. No es el modelo por sí solo.

<a id="hqmank-amodei-60-minutes"></a>
## Fragmento silenciado de Dario Amodei en 60 Minutes

[Publicación original](https://x.com/hqmank/status/2132724874850484735) · Kai (@hqmank) · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · 12,5 s de una entrevista de 60 Minutes con el audio eliminado y esfuerzo de razonamiento alto. Cuatro configuraciones, desde cuadrículas de recortes de la boca hasta el vídeo mudo completo.
- **Qué se ocultó** · Las palabras pronunciadas.
- **Resultado** · El mejor intento acertó 15 de 29 palabras, entre ellas «in the world of AI», e inventó «being one of the pioneers», que Amodei nunca dijo.
- **Limitaciones** · Conclusión del autor: cerca de la mitad, lejos del 100 %. La persona que aparece en el vídeo no participó en la prueba.

<a id="alexmichael-shedeur-sanders"></a>
## Shedeur Sanders responde solo moviendo los labios, desde tres ángulos

[Publicación original](https://x.com/alexmichael/status/2132975458799198260) · Alex (@alexmichael) · 15 dic · [Decrypt](https://decrypt.co/385260/reading-lips-guessing-pins-gpt-6-3-astra-getting-creepy) · [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/43221/chatgpt-lip-reading-gpt-6-3-viral-videos-tests)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Tres ángulos de cámara de la entrevista en la que el quarterback respondió solo moviendo los labios.
- **Qué se ocultó** · Sus respuestas a cinco preguntas.
- **Resultado** · Reconstruyó las respuestas a las cinco preguntas.
- **Limitaciones** · Las respuestas nunca se dijeron en voz alta, así que no hay nada que comprobar. La persona que aparece en el vídeo no participó en la prueba.

<a id="chetaslua-kylie-jenner"></a>
## Vídeo silenciado de Kylie Jenner, doblado después

[Publicación original](https://x.com/chetaslua/status/2133105216136602093) · Chetaslua (@chetaslua) · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Un vídeo de Kylie Jenner sin audio.
- **Qué se ocultó** · Lo que se dijo.
- **Resultado** · Dice que Astra dedujo las palabras. Después generó las voces y el sonido de fondo con Higgsfield.
- **Limitaciones** · No hay cifra de precisión ni audio original con el que comparar. Las personas que aparecen en el vídeo no participaron en la prueba.

<a id="realsert-xi-wang-yi"></a>
## Xi Jinping y Wang Yi al salir del plenario del G20

[Publicación original](https://x.com/realsert8964/status/2132976740696006837) · 真實荒漠 (@realsert8964) · 15 dic · [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/43221/chatgpt-lip-reading-gpt-6-3-viral-videos-tests)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Imágenes de un breve intercambio entre Xi Jinping y Wang Yi antes de que Xi abandonara el plenario.
- **Qué se ocultó** · Lo que dijeron.
- **Resultado** · Subtituló unas pocas frases cortas («All right», «You go ahead»), cada una con un grado de ajuste de entre el 10 % y el 30 %.
- **Limitaciones** · El vídeo se etiqueta como 拟对白 / 非原话 (diálogo simulado, no las palabras originales) y aclara que el grado de ajuste no es la probabilidad de que la frase se dijera. Muchas republicaciones eliminaron esa etiqueta. Wang Yi apenas mueve la boca. Las personas que aparecen en el vídeo no participaron en la prueba.

<a id="alliekmiller-own-footage"></a>
## «100 % de precisión» en su propio vídeo silenciado

[Publicación original](https://x.com/alliekmiller/status/2132613793620664400) · Allie K. Miller (@alliekmiller) · 14 dic · [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/43221/chatgpt-lip-reading-gpt-6-3-viral-videos-tests)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Un vídeo de ella misma hablando, sin audio.
- **Qué se ocultó** · Sus palabras.
- **Resultado** · Dice que dedujo sus palabras exactas, con un 100 % de precisión, y que silenciarse en Zoom ya no protege.
- **Limitaciones** · La publicación adjunta una captura de pantalla, no el vídeo. Sin protocolo a ciegas.

<a id="break-the-build-effort"></a>
## Un vídeo a petición con esfuerzo medio, alto y máximo

[Publicación original](https://x.com/break_the_build/status/2133610143447425460) · Daniel Luedke (@break_the_build) · 17 dic · [Petición](https://x.com/_Zaraquin/status/2133562549086138629)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Un vídeo de 41 s. Otra cuenta había pedido que alguien le hiciera «lip-sync» con GPT-6.3 Astra.
- **Qué se ocultó** · Lo que se dice en el vídeo.
- **Resultado** · Con esfuerzo medio «no funcionó realmente», con alto fue mejor y con el máximo «por fin dio resultados». En conjunto no le impresionó.
- **Limitaciones** · No se comprobó la precisión. El vídeo procedía de otra cuenta y las personas que aparecen en él no participaron en la prueba.

<a id="lipreadpro-18-clips"></a>
## 18 vídeos mudos: 66 % de error por palabra solo, 15 % con Auto-AVSR

[Publicación original](https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra) · Lip Reader Pro · 19 dic · [Auto-AVSR ONNX](https://huggingface.co/eschmechel/auto-avsr-lrs3-vsr-int8-onnx)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. Auto-AVSR, el modelo público con el que se comparó, lee los labios sin Astra.
- **Qué recibió** · 18 vídeos públicos en inglés de 9-15 s sin audio (564 palabras), cada uno en una sesión nueva.
- **Qué se ocultó** · Las palabras pronunciadas.
- **Resultado** · Astra por sí solo tuvo una tasa de error por palabra del 66,49 % y omitió 308 de las 564 palabras. El modelo especializado Auto-AVSR tuvo un 20,74 %, y con Astra revisando su borrador bajó al 15,25 %.
- **Limitaciones** · Lo publica una empresa que vende un servicio de lectura de labios, al que atribuye un 6-9 %. Las tres transcripciones exactas de Astra eran de actores, algunas con frases que reconoció.

<a id="motionleak-lip-miss"></a>
## MotionLeak: 20 mensajes sin sonido, ninguno recuperado

[Publicación original](https://arxiv.org/abs/2612.35017) · Wu and Cong (MotionLeak) · 21 dic

- **Modelos** · GPT-6.3 Astra, Qwen3-Omni, Ming-Lite-Omni-1.5
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo mudo de personas hablando, en primer plano de la parte inferior de la cara (20 cm) y a 2-3 m.
- **Qué se ocultó** · Los mensajes hablados, en chino, inglés o ambos.
- **Resultado** · Ningún modelo recuperó un mensaje completo. Astra tuvo una similitud media del 2,74 % de cerca y del 1,58 % de lejos. Qwen y Ming, cero.
- **Limitaciones** · Astra solo disponía de su herramienta de vídeo, sin un modelo externo de lectura de labios. La escritura a mano de las mismas personas se leyó mucho mejor.

<a id="better-stack-lip"></a>
## Dos compañeros charlando sin sonido: casi perfecto con dos modelos de labios

[Publicación original](https://www.youtube.com/watch?v=1-khcO1reIM) · Better Stack · 18 dic · [Resumen de Stork.AI](https://www.stork.ai/blog/gpt-63-astra-reconstructed-hidden-handwriting-and-typing) · [Auto-AVSR](https://github.com/mpc001/auto_avsr) · [AV-HuBERT](https://github.com/facebookresearch/av_hubert)

- **Modelos** · GPT-6.3 Astra, Claude Fable 5.2
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra descargó y ejecutó Auto-AVSR y AV-HuBERT.
- **Qué recibió** · Un vídeo mudo de una conversación entre miembros del equipo.
- **Qué se ocultó** · La conversación.
- **Resultado** · La transcripción de Astra fue casi literal. Cuando se le pidió usar solo su propia comprensión del vídeo, empeoró mucho. Claude inventó primero una charla sobre libros y después recuperó lo dicho con el mismo modelo de lectura de labios.
- **Limitaciones** · Una sola conversación. El resumen no da un recuento de palabras.

<a id="maxintel-weekly-address-lip"></a>
## Discurso semanal de 2016 sin sonido: texto inventado

[Publicación original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · Ned Walsch (Max Intel) · 17 dic · [Vídeo original](https://commons.wikimedia.org/wiki/File:2016-03-12_President_Obama%27s_Weekly_Address.webm) · [Propuesta (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · 25 segundos de un discurso presidencial de dominio público, sin sonido.
- **Qué se ocultó** · El discurso, sobre un programa de investigación médica.
- **Resultado** · Falló. Acertó «last year», se puntuó con un 15 % y rellenó el resto con frases sobre el seguro de desempleo.
- **Limitaciones** · Un solo vídeo, sin modelo externo de lectura de labios.

<a id="informative-media-lip"></a>
## Tres pruebas caseras: labios sí, pulgares a medias, mentiras no

[Publicación original](https://www.youtube.com/watch?v=AF3yj4qmueM) · Informative Media · 22 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Un vídeo mudo del creador hablando, otro de pulgares tecleando con el teclado oculto y otro de un familiar respondiendo preguntas.
- **Qué se ocultó** · Lo dicho, el texto tecleado y qué respuestas eran mentira.
- **Resultado** · Según la puntuación del creador: pleno en lectura de labios, la mitad en tecleo y cero en detección de mentiras.
- **Limitaciones** · Las puntuaciones proceden de la descripción del vídeo, que no da recuentos ni indica si se usaron herramientas externas.
