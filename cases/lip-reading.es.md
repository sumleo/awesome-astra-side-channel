<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Lectura de labios

[Volver a la lista](../README.es.md#lip-reading) · [English](lip-reading.md)

<p align="center"><a href="#volkov-podcast-lip"><img src="../assets/demos/volkov-podcast-lip.es.gif" width="640" alt="Ilustración. En un vídeo sin audio, una persona dice 184 palabras. El modelo reconoce 15 por sí solo (8,2 %) y 132 con cuatro herramientas de lectura de labios (71,7 %)."></a></p>
<p align="center"><sub>Ilustración de la prueba · <a href="#volkov-podcast-lip">Prueba a ciegas con 52 s de un pódcast propio</a></sub></p>

En una prueba a ciegas, el modelo por sí solo acertó cerca del 8 %. Alcanzó el 72 % con herramientas de lectura de labios de código abierto.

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
