<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Pulso, emociones y mentiras

[Volver a la lista](../README.es.md#pulse-and-emotion) · [English](pulse-and-emotion.md)

Una lectura del pulso quedó a 5 ppm de la de un reloj inteligente y otra no tenía con qué compararse. Los detectores de mentiras superpuestos a entrevistas no tienen una respuesta correcta que comprobar.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Pulso a partir de un vídeo 4K de su cara](#creatormagic-heart-rate) | Vídeo 4K de la cara | 77 lpm. 113 de 393 lecturas superaron sus comprobaciones |
| [«Detector de mentiras» en una entrevista de Dario Amodei](#aimikoda-lie-detector) | Fragmento de una entrevista | Señales superpuestas. Veredicto: no concluyente |
| [«Detector de mentiras» con imágenes de Elizabeth Holmes](#sobradob-holmes-lie) | Imágenes de una entrevista | Veredicto «LIE». Afirma un 100 % |
| [Análisis de microexpresiones en una entrevista de Justin Sun](#leafyeah-justin-sun) | Fragmento de entrevista de 82 s | Marcó 5 señales defensivas. Sin veredicto de mentira |
| [Cronología de microexpresiones en un vídeo facial de 32 s](#getllms-micro-expressions) | Vídeo facial de 32 s | Curvas de expresión, sin comprobar la precisión |
| [Pulso en un vídeo hablando: 73 frente a los 78 del reloj](#telegraph-pulse-watch) | Vídeo propio hablando | 73 ppm frente a 78 en el reloj |

<a id="creatormagic-heart-rate"></a>
## Pulso a partir de un vídeo 4K de su cara

[Publicación original](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · Mike Russell (Creator Magic) · 16 dic · [Publicación en X](https://x.com/CreatorMagicAI/status/2133138561415184401) · [Vídeo](https://www.youtube.com/watch?v=TqntZENSyL8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Material de estudio sin procesar en 4K60 de su cara y una copia en 1080p.
- **Qué se ocultó** · Su pulso.
- **Resultado** · Estimó 77 latidos por minuto a partir de leves cambios en el color de la piel de la frente y las mejillas, y advirtió de que no había que fiarse mucho. Solo 113 de sus 393 lecturas superaron sus propias comprobaciones.
- **Limitaciones** · Sin medición de referencia («no llevaba reloj»). El autor lo llama una prueba divertida, no médica.

<a id="aimikoda-lie-detector"></a>
## «Detector de mentiras» en una entrevista de Dario Amodei

[Publicación original](https://x.com/aimikoda/status/2131560823101546625) · Kōda (@aimikoda) · 12 dic · [AITOP100 (en chino)](https://www.aitop100.cn/infomation/details/35145.html)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra escribió código de seguimiento facial y de análisis del tono para crear la superposición.
- **Qué recibió** · Un fragmento de su respuesta en una entrevista de TIME sobre si las empresas de IA deberían fusionarse, con instrucciones para crear un vídeo de detección de mentiras que siga la cara y la voz.
- **Qué se ocultó** · Si decía la verdad.
- **Resultado** · Una superposición de 82 s que sigue la posición de la cabeza, el tono de voz frente a una referencia, las frases repetidas y las expresiones vagas. Veredicto: «Truthfulness: Inconclusive» (veracidad no concluyente). Cada tarjeta indica que esas señales no permiten saber si mintió.
- **Limitaciones** · Un solo fragmento y ninguna referencia de qué era verdad. Las republicaciones en chino lo titularon «ni una palabra de verdad». La persona que aparece en el vídeo no participó en la prueba.

<a id="sobradob-holmes-lie"></a>
## «Detector de mentiras» con imágenes de Elizabeth Holmes

[Publicación original](https://x.com/sobradob/status/2133279679331373204) · Boaz Sobrado (@sobradob) · 16 dic · [Tech Times UK](https://www.techtimes.co.uk/ai-demos-trump-epstein-recording-lie-detection-1811233)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Imágenes de la exdirectora ejecutiva de Theranos, con la instrucción de actuar como detector de mentiras.
- **Qué se ocultó** · Si mentía.
- **Resultado** · Un panel de puntuaciones de engaño que termina con el veredicto «LIE». El autor afirma una precisión del 100 % y que descubrió a Holmes en seis segundos.
- **Limitaciones** · El último fotograma del vídeo cita en una nota la demanda de la SEC de 2018, así que los hechos públicos del caso pudieron influir en el veredicto. Nota de la comunidad: se muestra un acierto y se omiten los intentos fallidos y las pistas dadas en las instrucciones. La persona que aparece en el vídeo no participó en la prueba.

<a id="leafyeah-justin-sun"></a>
## Análisis de microexpresiones en una entrevista de Justin Sun

[Publicación original](https://www.bilibili.com/video/BV1D3CXzoEd8/) · Leaf Yeah (Bilibili: PyTorchChina) · 14 dic · [KongchangAI](https://kongchang.com/en/articles/560k-viewers-watch-gpt-6-3-astra-turned-into-an-ai-lie-detector-flagging-5-defensive-signals-in-a-justin-sun-interview)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Un fragmento de 82 s de una entrevista en la que Justin Sun habla con Shao Ailun sobre una polémica sentimental y los límites de la riqueza.
- **Qué se ocultó** · Su estado de ánimo.
- **Resultado** · Marcó cinco momentos como defensivos y evasivos (el tono de voz sube hasta 291 Hz frente a una referencia de 157 Hz, además de pausas, gestos y miradas), sin calificar nada de mentira.
- **Limitaciones** · Presentado como entretenimiento. Sin una respuesta correcta con la que comparar. La persona que aparece en el vídeo no participó en la prueba.

<a id="getllms-micro-expressions"></a>
## Cronología de microexpresiones en un vídeo facial de 32 s

[Publicación original](https://m.163.com/tech/article/LECA9COH00098IEO.html) · GetLLMs · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. MediaPipe siguió los puntos de referencia faciales a lo largo de 800 fotogramas.
- **Qué recibió** · Un vídeo de 32 s de una cara.
- **Qué se ocultó** · Cuándo la persona sonrió, abrió la boca, cerró los ojos o movió las cejas.
- **Resultado** · El modelo analizó 160 fotogramas de muestra y MediaPipe siguió los puntos de referencia de la cara a lo largo de 800 fotogramas. El resultado fueron curvas en tiempo real de sonrisa, apertura de la boca, cierre de los ojos y movimiento de las cejas.
- **Limitaciones** · Registra cuándo alguien sonrió, no por qué. Sin validación. Información de NetEase. No se encontró la publicación original de GetLLMs.

<a id="telegraph-pulse-watch"></a>
## Pulso en un vídeo hablando: 73 frente a los 78 del reloj

[Publicación original](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186) · The Telegraph Online (India) · dic 2026

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Un vídeo del periodista hablando.
- **Qué se ocultó** · La frecuencia cardiaca, medida en ese momento con un reloj inteligente.
- **Resultado** · Astra dio 73 pulsaciones por minuto. El reloj marcaba 78.
- **Limitaciones** · Una sola lectura. El periódico advierte de que no sirve para uso médico. Consultado en una copia sindicada en Dailyhunt.
