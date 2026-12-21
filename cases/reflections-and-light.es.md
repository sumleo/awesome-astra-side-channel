<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Luz, reflejos y cámaras tapadas

[Volver a la lista](../README.es.md#reflections-and-light) · [English](reflections-and-light.md)

<p align="center"><a href="https://x.com/trackoor/status/2132669826766414203"><img src="https://pbs.twimg.com/amplify_video_thumb/2132669175235809280/img/YPoo4bquBa92Vlu-.jpg" width="640" alt="Portada del vídeo original · Cámara web cubierta con papel blanco"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/trackoor/status/2132669826766414203">Ver el original en X</a> · 0:15 · <a href="#trackoor-paper-webcam">Cámara web cubierta con papel blanco</a></sub></p>

La luz de la pantalla a través de un papel permitió identificar una película y un vídeo de YouTube. Las lecturas de reflejos en los ojos eran conjeturas simuladas.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Identificación de una película por la luz sobre papel blanco](#paper-flicker-movie) | 36 s de luz y 250 opciones | Identificó la película entre 250 opciones |
| [Texto reflejado en un ojo](#doctoryev-eye-reflection) | Primer plano del reflejo ocular | Conjeturas simuladas al 3–11 %. Cero caracteres en la réplica |
| [Cámara web cubierta con papel blanco](#trackoor-paper-webcam) | Cámara web cubierta de papel | Cuadrícula de 2 × 2 y vídeo identificado en 78 s |

<a id="paper-flicker-movie"></a>
## Identificación de una película por la luz sobre papel blanco

[Publicación original](https://www.bilibili.com/video/BV1tcUuz5Emt/) · 子时以后 · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Usó código, búsqueda web y la lista de 250 películas de Douban para cotejar los parpadeos.
- **Qué recibió** · 36 s de parpadeos sobre papel sin audio, búsqueda web, código y la lista de las 250 mejores películas de Douban.
- **Qué se ocultó** · La pantalla y el audio.
- **Resultado** · Identificó «A Chinese Odyssey Part One».
- **Limitaciones** · Lista cerrada de 250 películas y acceso a internet y a código.

<a id="doctoryev-eye-reflection"></a>
## Texto reflejado en un ojo

[Publicación original](https://x.com/DoctorYev/status/2132540568379220366) · Yev Marusenko (@DoctorYev) · 14 dic · [Preparación](https://x.com/DoctorYev/status/2132564544778305811) · [Seguimiento](https://x.com/DoctorYev/status/2132884162206220649) · [Prueba de Biryukov](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) · [Biryukov (runet.news)](https://runet.news/news/94892) · [Biryukov (vibecoding.ru)](https://vibecoding.ru/news/2026/12/15/gpt-6-3-astra-password-eye-reflection) · [Biryukov (vc.ru)](https://vc.ru/id553757/3315839-astra-6-3-novyj-uroven-v-videomontazhe)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo macro de iPhone de la cara y los ojos frente a un portátil.
- **Qué se ocultó** · La pantalla del portátil.
- **Resultado** · La demostración mostró «SIMULATED GUESSES» con un 3–11 % de confianza. Alexander Biryukov no logró reproducirlo y leyó cero caracteres en un vídeo de alta resolución con texto enorme.
- **Limitaciones** · El autor publicó después la configuración y otra prueba con letra más pequeña sin cifras de precisión.

<a id="trackoor-paper-webcam"></a>
## Cámara web cubierta con papel blanco

[Publicación original](https://x.com/trackoor/status/2132669826766414203) · Hanzhi Liu (@trackoor) · 15 dic · [RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Una cámara web tapada con una hoja de papel blanco.
- **Qué se ocultó** · El monitor y el vídeo en reproducción.
- **Resultado** · Reconstruyó una cuadrícula de luminancia de 2 × 2 e identificó el vídeo de YouTube en 78 segundos.
- **Limitaciones** · Un solo vídeo, todavía sin réplica independiente.
