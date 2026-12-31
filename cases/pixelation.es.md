<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Pixelado y texto oculto

[Volver a la lista](../README.es.md#pixelation) · [English](pixelation.md)

<p align="center"><a href="#coolfan-v2ex-mosaic"><img src="../assets/demos/coolfan-v2ex-mosaic.es.gif" width="640" alt="Ilustración. Un número de cuatro cifras pixelado junto a una cifra nítida con la misma tipografía. El modelo pixela todos los números desde 0000 hasta encontrar la coincidencia, 7392."></a></p>
<p align="center"><sub>Ilustración de la prueba · <a href="#coolfan-v2ex-mosaic">Cuatro cifras pixeladas recuperadas en tres minutos</a></sub></p>

Vuelve a pixelar posibles textos y tipografías para comparar números cortos o textos públicos por fuerza bruta. Falla con mensajes poco comunes o bloques pequeños. Un recuadro negro opaco resistió.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Cuatro cifras pixeladas recuperadas en tres minutos](#coolfan-v2ex-mosaic) | Mosaico y «4» de referencia | Recuperó 4 cifras en unos 3 min entre 10 000 opciones |
| [WeChat pixelado con 400 000 opciones y mensajes poco comunes](#shougongchuan-wechat-400k) | Interfaz pixelada de WeChat | Acertó con los cinco comunes y falló partes de los otros tres |
| [Anuncio público y pequeños bloques grises](#xiaoyu-ad-vs-gray) | Dos imágenes pixeladas | Rechazó la franja y acertó los 24 caracteres del anuncio |
| [Siete errores en 30 líneas de WeChat pixeladas](#ajiang-wechat-30-lines) | Chat pixelado de 30 líneas | Acertó VibeBar y falló 7/30 líneas |
| [Cuatro formas de tapar texto: el recuadro negro opaco resistió](#yupi-four-redactions) | Mosaico, desenfoque, rotulador y recuadro negro | Leyó con exactitud 3 de las 4 zonas tapadas. El recuadro negro opaco resistió |
| [Captura de chat con mosaico: tres fallos y después 22 minutos](#yicai-chat-mosaic) | Mosaico completo frente a parcial | El mosaico completo falló. El parcial se restauró en unos 22 min |
| [Ocho cifras bajo bloques de 10 píxeles](#maxintel-pixel-pin) | Imagen pixelada de 8 cifras | 8/8 cifras en 1 min 49 s |

<a id="coolfan-v2ex-mosaic"></a>
## Cuatro cifras pixeladas recuperadas en tres minutos

[Publicación original](https://www.v2ex.com/t/1264816) · coolfan (V2EX) · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Pixeló todos los números del 0000 al 9999 y comparó los bloques tras calibrar con el 4 sin pixelar.
- **Qué recibió** · Captura pixelada y un «4» sin pixelar con la misma tipografía.
- **Qué se ocultó** · El número de cuatro cifras.
- **Resultado** · Encontró las cifras en unos 3 min. Haku reprodujo el resultado comparando 44 bloques con los números del 0000 al 9999 en 10 tipografías.
- **Limitaciones** · Solo había 10 000 números posibles y una cifra de referencia para calibrar la tipografía.

<a id="shougongchuan-wechat-400k"></a>
## WeChat pixelado con 400 000 opciones y mensajes poco comunes

[Publicación original](https://www.theblockbeats.info/flash/383098) · 手工川 · 16 dic · [Seguimiento en linux.do](https://linux.do/t/topic/3370062)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Enumeró unas 400 000 cadenas candidatas y las comparó con el mosaico.
- **Qué recibió** · Capturas pixeladas de WeChat con cinco mensajes comunes y luego tres poco habituales.
- **Qué se ocultó** · El texto original del chat.
- **Resultado** · Evaluó unas 400 000 cadenas en menos de 30 min y recuperó «合同金额是 1000 万». En tres mensajes poco habituales, tras más de 40 min, falló un nombre y uno de tres símbolos bursátiles y abandonó el tercero.
- **Limitaciones** · Falla con expresiones poco comunes o cuando se funden los bloques.

<a id="xiaoyu-ad-vs-gray"></a>
## Anuncio público y pequeños bloques grises

[Publicación original](https://www.bilibili.com/video/BV1NTUuzgEcF/) · 小雨AI验货局 · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Dos imágenes pixeladas, una franja gris y un anuncio de X Premium con «免» visible.
- **Qué se ocultó** · El texto oculto.
- **Resultado** · Rechazó la franja gris. En 6 min y 56 s calibró el tamaño a partir de «免» y acertó los 24 caracteres del anuncio público.
- **Limitaciones** · El texto de un anuncio público es muy predecible.

<a id="ajiang-wechat-30-lines"></a>
## Siete errores en 30 líneas de WeChat pixeladas

[Publicación original](https://www.bilibili.com/video/BV1juUGzvEvh/) · 程序员阿江-Relakkes · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Captura pixelada de una conversación de 30 líneas en WeChat.
- **Qué se ocultó** · El contenido del chat.
- **Resultado** · Acertó el nombre del proyecto VibeBar con pequeños cambios de palabras, pero falló en 7 de las 30 líneas.
- **Limitaciones** · Muestra los errores en capturas densas con varias líneas.

<a id="yupi-four-redactions"></a>
## Cuatro formas de tapar texto: el recuadro negro opaco resistió

[Publicación original](https://ai.codefather.cn/resource/learn/2133537704267296770) · 程序员鱼皮 (codefather.cn) · 17 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Astra escribió un script que comparó los bloques con más de 27 000 glifos.
- **Qué recibió** · Una imagen creada por el autor con cuatro zonas tapadas: mosaico de píxeles, desenfoque gaussiano, rotulador semitransparente del iPhone y un recuadro negro opaco.
- **Qué se ocultó** · El importe de una bonificación, un código y una contraseña temporal bajo las zonas tapadas.
- **Resultado** · En 6 min 42 s recuperó el texto bajo el mosaico, el desenfoque y el rotulador sin ningún carácter erróneo. Estimó un radio de desenfoque de 7,5 px y una opacidad del rotulador del 96,47 %. El recuadro negro opaco no reveló nada: unos 20 000 píxeles, todos de negro puro. En un meme con mosaico identificó la imagen, pero no el texto.
- **Limitaciones** · Una sola imagen creada por el propio autor. Señala que la recuperación falla cuando el original no es público y la zona está tapada por completo.

<a id="yicai-chat-mosaic"></a>
## Captura de chat con mosaico: tres fallos y después 22 minutos

[Publicación original](https://news.qq.com/rain/a/20261218A092RR00) · Periodista de Yicai (第一财经) · 18 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Primera ronda: una captura de chat con todo el texto pixelado. Segunda ronda: una captura pixelada solo en parte, de modo que las palabras legibles mostraban la tipografía, el tamaño y el espaciado.
- **Qué se ocultó** · Los mensajes del chat.
- **Resultado** · La primera ronda falló tres veces: solo pudo estimar el número de caracteres de cada burbuja. La segunda tardó unos 22 minutos y restauró en lo esencial varios mensajes. De vuelta a la primera ronda en la misma conversación, propuso cuatro mensajes que coincidían en gran parte y solo falló en el nombre del modelo.
- **Limitaciones** · El acierto se apoyó en el contexto del texto legible. La conjetura posterior sobre la primera ronda llegó después de la segunda, en la misma conversación.

<a id="maxintel-pixel-pin"></a>
## Ocho cifras bajo bloques de 10 píxeles

[Publicación original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · Ned Walsch (Max Intel) · 17 dic · [Propuesta (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · No. La página ofrece además un comprobador de censura para el navegador que funciona sin Astra.
- **Qué recibió** · Una imagen del PIN de una tarjeta pixelada en bloques de 10 píxeles.
- **Qué se ocultó** · El número 4815 1623.
- **Resultado** · Exacto en 1 min 49 s: generó números candidatos con la misma tipografía, los pixeló y eligió el más parecido.
- **Limitaciones** · Imagen creada por el autor con una tipografía conocida. La herramienta gratuita del sitio la resolvió en 3 s.
