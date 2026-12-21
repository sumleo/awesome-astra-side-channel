<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->
# Cartas y objetos ocultos

[Volver a la lista](../README.es.md#cards-and-objects) · [English](cards-and-objects.md)

<p align="center"><a href="#zimubang-cut-deck"><img src="../assets/demos/zimubang-cut-deck.es.gif" width="640" alt="Ilustración. Se corta ante la cámara una baraja cuyo orden se conoce. El modelo propone el 8 de corazones, la carta 16. Era el 10 de picas, la carta 11."></a></p>
<p align="center"><sub>Ilustración de la prueba · <a href="#zimubang-cut-deck">Corte de una baraja</a></sub></p>

Falló al identificar la carta tras un corte. La demostración más difundida con piedras de go advertía de que era una escenificación.

| Prueba | Entrada | Resultado y limitaciones |
|---|---|---|
| [Corte de una baraja](#zimubang-cut-deck) | Orden inicial y vídeo del corte | Falló con el 8 de corazones en vez del 10 de picas |
| [Seguimiento de 23 mezclas por hojeo](#zheryouliao-23-shuffle) | 23 mezclas | Seguimiento completo según el autor, sin verificar |
| [Nigiri en el go con piedras en el puño](#yike-go-nigiri) | Vídeo del puño cerrado | La descripción advierte que es una escenificación |
| [Mezcla y seguimiento de una baraja](#paradigma-card-shuffle) | Orden inicial y vídeo con sonido | Se afirma que siguió la secuencia en un vídeo |
| [Posición de una carta tras barajar con ayuda de Codex y la onda de audio](#alannnnc-codex-shuffle) | 25 s de vídeo y sonido | Acierto exacto a la primera en unos 11 min (una prueba) |

<a id="zimubang-cut-deck"></a>
## Corte de una baraja

[Publicación original](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) · 字母榜 · dic 2026 · [36Kr](https://eu.36kr.com/zh/p/4113471639799298)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Orden inicial de las cartas y vídeo del corte.
- **Qué se ocultó** · La primera carta después del corte.
- **Resultado** · Propuso el 8 de corazones (carta 16) en lugar del 10 de picas (carta 11).
- **Limitaciones** · Fallo inequívoco.

<a id="zheryouliao-23-shuffle"></a>
## Seguimiento de 23 mezclas por hojeo

[Publicación original](https://www.bilibili.com/video/BV1i5UAzgExr/) · 这儿有料 · 15 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de 23 mezclas sin mostrar las caras de las cartas.
- **Qué se ocultó** · Las posiciones de las cartas.
- **Resultado** · Se afirma que Astra siguió cómo se intercalaban las cartas en las 23 rondas.
- **Limitaciones** · Un vídeo sin verificar.

<a id="yike-go-nigiri"></a>
## Nigiri en el go con piedras en el puño

[Publicación original](https://www.bilibili.com/video/BV1o6UMzoEea/) · 弈客万里行 · 16 dic

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vídeo de un puño cerrado con piedras de go.
- **Qué se ocultó** · Si había un número par o impar de piedras.
- **Resultado** · La descripción indica expresamente que es una escena de entretenimiento y no una prueba real («本片为趣味演绎,非产品实测»).
- **Limitaciones** · Se incluye para evitar que se cite como evidencia real.

<a id="paradigma-card-shuffle"></a>
## Mezcla y seguimiento de una baraja

[Publicación original](https://x.com/ParadigmaEdu/status/2132805792831299735) · Paradigma Education (@ParadigmaEdu) · 15 dic · [Reto](https://x.com/megagarra/status/2132575633012297998) · [Nota del autor](https://x.com/ParadigmaEdu/status/2133221725663887837) · [Límites del método](https://x.com/ParadigmaEdu/status/2133177629201375251)

- **Modelos** · GPT-6.3 Astra
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí
- **Qué recibió** · Vista inicial de todas las cartas y vídeo con sonido de los movimientos y la caída de las cartas al barajar.
- **Qué se ocultó** · El orden y la identidad de las cartas tras la mezcla.
- **Resultado** · Una demostración viral afirma que la IA siguió una baraja de truco contando por el sonido cuántas cartas caían de cada mitad.
- **Limitaciones** · El autor aclaró que había que ver todas las cartas antes porque suenan igual. No hay recuento de intentos ni verificación a ciegas.

<a id="alannnnc-codex-shuffle"></a>
## Posición de una carta tras barajar con ayuda de Codex y la onda de audio

[Publicación original](https://www.reddit.com/r/ChatGPT/comments/1ymkkq1/i_gave_codex_a_25second_video_of_me_shuffling/) · u/alannnnC · 16 dic

- **Modelos** · GPT-6.3 Astra / Codex
- [¿Interviene el modelo?](../README.es.md#model-loop) · Sí, con código o herramientas. Codex escribió y ejecutó scripts de FFmpeg y Python para analizar la onda del vídeo.
- **Qué recibió** · Vídeo con sonido de 25 s en el que se inserta la dama de tréboles y se baraja por hojeo. Se analizaron los paquetes y la onda con FFmpeg y Python.
- **Qué se ocultó** · La posición final de la dama de tréboles.
- **Resultado** · En unos 11 min estimó la posición 45 desde arriba u 8 desde abajo (±2 cartas). Acertó exactamente en el único intento.
- **Limitaciones** · El autor reconoció que pudo ser suerte y que falta repetirlo. La comprobación se grabó aparte y se recreó la sesión de Codex por claridad.
