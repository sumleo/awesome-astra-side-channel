<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Luz, reflejos y cámaras tapadas

[Volver a la lista](../README.es.md#reflections-and-light) · [English](reflections-and-light.md)

<p align="center"><a href="https://x.com/trackoor/status/2132669826766414203"><img src="https://pbs.twimg.com/amplify_video_thumb/2132669175235809280/img/YPoo4bquBa92Vlu-.jpg" width="640" alt="Portada del vídeo original · Cámara web cubierta con papel blanco"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/trackoor/status/2132669826766414203">Ver el original en X</a> · 0:15 · <a href="#trackoor-paper-webcam">Cámara web cubierta con papel blanco</a></sub></p>

La luz de la pantalla a través de un papel permitió identificar una película y un vídeo de YouTube. El texto reflejado en un ojo exigió letra de unos 100 pt. El código leído en el reflejo de unas gafas es una sola prueba sin comprobar.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Identificación de una película por la luz sobre papel blanco](#paper-flicker-movie) | 36 s de luz y 250 opciones | Identificó la película entre 250 opciones |
| [Texto reflejado en un ojo](#doctoryev-eye-reflection) | Primer plano del reflejo ocular | Conjeturas simuladas al 3–11 %. Cero caracteres en la réplica |
| [Cámara web cubierta con papel blanco](#trackoor-paper-webcam) | Cámara web cubierta de papel | Cuadrícula de 2 × 2 y vídeo identificado en 78 s |
| [Código de seis cifras a partir del reflejo en unas gafas](#liushu-glasses-passcode) | Reflejo en las lentes, móvil de espaldas | Según quien subió el vídeo, las seis cifras eran correctas |
| [Seis cifras en un ojo, en tres tamaños](#maxintel-eye-reflection) | 3 primeros planos de ojos | 2/3 exactos. El menor, con 2 cifras erróneas |
| [Cuál de seis vídeos se reproducía, por su resplandor](#maxintel-screen-glow) | 20 s de resplandor + 6 candidatos | Vídeo y segundo correctos entre seis candidatos |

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

[Publicación original](https://x.com/DoctorYev/status/2132540568379220366) · Yev Marusenko (@DoctorYev) · 14 dic · [Preparación](https://x.com/DoctorYev/status/2132564544778305811) · [Seguimiento](https://x.com/DoctorYev/status/2132884162206220649) · [Prueba de Biryukov](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) · [Biryukov (runet.news)](https://runet.news/news/94892) · [Biryukov (vibecoding.ru)](https://vibecoding.ru/news/2026/12/15/gpt-6-3-astra-password-eye-reflection) · [Biryukov (vc.ru)](https://vc.ru/id553757/3315839-astra-6-3-novyj-uroven-v-videomontazhe) · [Tamaños de letra](https://x.com/DoctorYev/status/2132604576306286746) · [Instrucciones](https://x.com/DoctorYev/status/2132615733180084447)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo macro de iPhone de la cara y los ojos frente a un portátil.
- **Qué se ocultó** · La pantalla del portátil.
- **Resultado** · La demostración mostró «SIMULATED GUESSES» con un 3–11 % de confianza. Alexander Biryukov no logró reproducirlo y leyó cero caracteres en un vídeo de alta resolución con texto enorme.
- **Limitaciones** · Nota de la comunidad: el texto en pantalla medía unos 100 pt. El autor dice que las letras empezaron a leerse hacia los 100 pt (las líneas iban de 240 pt a 12 pt) y que el texto habitual de 12 o 24 pt probablemente sería demasiado pequeño. Sus instrucciones nunca mencionaron contraseñas.

<a id="trackoor-paper-webcam"></a>
## Cámara web cubierta con papel blanco

[Publicación original](https://x.com/trackoor/status/2132669826766414203) · Hanzhi Liu (@trackoor) · 15 dic · [RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Una cámara web tapada con una hoja de papel blanco.
- **Qué se ocultó** · El monitor y el vídeo en reproducción.
- **Resultado** · Reconstruyó una cuadrícula de luminancia de 2 × 2 e identificó el vídeo de YouTube en 78 segundos.
- **Limitaciones** · Un solo vídeo, todavía sin réplica independiente.

<a id="liushu-glasses-passcode"></a>
## Código de seis cifras a partir del reflejo en unas gafas

[Publicación original](https://www.bilibili.com/video/BV1uJmmzQEJk/) · 六叔读书 (Bilibili) · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de una persona con gafas que desbloquea un móvil sujetado de espaldas a la cámara.
- **Qué se ocultó** · Un código de seis cifras, visible solo como un reflejo tenue en las lentes.
- **Resultado** · Quien subió el vídeo dice que las seis cifras eran correctas. El vídeo muestra al modelo ampliando las lentes, estabilizando la imagen y siguiendo la mancha oscura del dedo y el resplandor blanco residual de la pantalla.
- **Limitaciones** · Un solo intento. Sin número de pruebas ni detalles de la preparación más allá del vídeo de 58 s.

<a id="maxintel-eye-reflection"></a>
## Seis cifras en un ojo, en tres tamaños

[Publicación original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · Ned Walsch (Max Intel) · 17 dic · [Propuesta (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Tres primeros planos de ojos creados para la prueba, con un número reflejado de 200, 130 y 80 píxeles de ancho.
- **Qué se ocultó** · Tres números de seis cifras.
- **Resultado** · Los dos mayores fueron exactos. El de 80 píxeles lo leyó como 785368 en lugar de 705268, con un 11 % de confianza.
- **Limitaciones** · Imágenes creadas por el autor. Las dos mayores también se leían al voltearlas y ampliarlas a mano.

<a id="maxintel-screen-glow"></a>
## Cuál de seis vídeos se reproducía, por su resplandor

[Publicación original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · Ned Walsch (Max Intel) · 17 dic · [Propuesta (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. La página ofrece además un comparador de luz para el navegador que funciona sin Astra.
- **Qué recibió** · Una grabación de 20 segundos del resplandor de una pantalla y seis vídeos candidatos.
- **Qué se ocultó** · Qué vídeo se reproducía y desde qué segundo.
- **Resultado** · Identificó el vídeo y el segundo inicial correctos (13,0 s) en 2 min 4 s, y calculó el retardo de la cámara.
- **Limitaciones** · Requiere una lista corta: el brillo por sí solo no basta para encontrar un vídeo entre todos los existentes. La herramienta gratuita también acertó.
