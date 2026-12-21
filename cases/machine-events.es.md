# ¿Qué puede revelar una grabación sobre el estado de una máquina?

[English](machine-events.md) · [中文](machine-events.zh-CN.md) · [Volver a la lista](../README.es.md#robots-e-impresoras-3d)

Las cinco comparaciones utilizan registros públicos de equipos físicos. El programa usa las etiquetas publicadas para formar grupos y evaluar los resultados. No requiere un modelo ni conexión con el robot. Las parejas reutilizan fragmentos y los ciclos consecutivos pueden proceder de la misma ejecución.

## Ejecución local

Basta la biblioteca estándar de Python 3.9 o posterior. El análisis de audio requiere FFmpeg y la escucha opcional utiliza ffplay. Guarda la caché fuera del repositorio. La descarga completa ocupa unos 830 MB. Reserva otros 600 MB de espacio temporal para decodificar el audio de la impresora.

    CACHE="$HOME/.cache/robot-events"
    python3 scripts/machine_events.py "$CACHE" --only vibration --fetch
    python3 scripts/machine_events.py "$CACHE" --only drone --fetch --listen
    python3 scripts/machine_events.py "$CACHE" --fetch > results.json
    python3 scripts/machine_events.py "$CACHE" > repeated.json

El primer comando descarga menos de 1 MB. El programa comprueba cada archivo con SHA-256. Omite `--fetch` para trabajar sin conexión. Puedes aislar las otras pruebas con `--only timing`, `--only printer` y `--only contact`. Compara el archivo JSON con los [resultados agregados](../data/machine_events.json). Puede haber pequeñas diferencias de redondeo entre plataformas.

## ¿Se mantiene la elección al invertir el orden?

Tras descargar los cinco conjuntos de datos, comprueba los resultados y genera 30 pares por tarea. Al invertir el orden se obtienen 60 preguntas por tarea con las mismas observaciones.

    python3 scripts/machine_events.py "$CACHE" --check data/machine_events.json
    python3 scripts/machine_pairs.py "$CACHE" --blind "$CACHE/trials"

Guarda `key.csv` por separado. Prepara cada pregunta con la tarea y los valores A y B de `questions.jsonl`. Pregunta qué opción corresponde a una hélice dañada, una fuga de aceite, un ciclo de la fase final, un evento de la impresora o una colisión. Al terminar, cruza las respuestas con la clave mediante `id`. Guarda un CSV con las columnas `model,pair,answer,choice`. Indica con A o B la fila correcta y la elegida.

    python3 scripts/summarize_trials.py predictions.csv

El resumen cuenta los aciertos y las elecciones de la fila superior sobre 60. También cuenta en cuántos de los 30 pares se eligió el mismo elemento en ambos órdenes y en cuántos se acertó las dos veces. Elegir siempre B da 30 aciertos y cero pares estables. Para comparar dos ejecuciones idénticas añade `--repeat second.csv`.

## ¿En qué grabación se oye una hélice dañada?

[Yi, Choi y Lee, 2023](https://doi.org/10.5281/zenodo.7779574) · CC BY 4.0 · [Protocolo de grabación](https://arxiv.org/abs/2304.11708).

Escucha dos grabaciones de medio segundo en orden aleatorio con los picos de amplitud igualados. El dron avanza en ambas, con ruido de fondo de un estanque y una relación señal-ruido de 12 a 13 dB. Se utiliza el primer archivo normal y el primer PC1 que cumplen esas condiciones. Pulsa Intro para conocer la respuesta y la elección del método espectral. La reproducción es opcional y no modifica los cálculos.

El programa obtiene la parte de drone_A.tar correspondiente a test/mic1, desde el byte 2073308672 hasta el 2313998335, ambos incluidos. Para descargarla manualmente, guarda ese intervalo como `drone_A_test_mic1.tar`. Los archivos tienen extensión WAV y contenido FLAC. FFmpeg lee copias temporales con nombres numéricos. Se comparan 1200 fragmentos normales con 4800 de hélices dañadas. Se excluyen los fallos de motor. El dron voló sujeto con cuerdas en una cámara anecoica. Los autores añadieron el ruido de fondo a las grabaciones.

De las 8000 muestras de cada fragmento se eliminan 32 de cada extremo. Se centran 31 tramas consecutivas de 256 muestras, se aplica una ventana de Hann y se suma la potencia por frecuencia. Se toma el logaritmo de la potencia en las 128 frecuencias positivas y se resta la media para cancelar la ganancia uniforme. Para estimar el perfil medio de cada clase se excluyen todos los fragmentos que comparten maniobra o lugar de grabación del ruido con el grupo evaluado. Se ordenan los fragmentos por la diferencia entre las distancias al cuadrado a ambos perfiles.

Se forman todas las parejas posibles de una hélice dañada y una intacta dentro de cada maniobra, lugar de ruido e intervalo de 1 dB. Los empates cuentan como medio acierto. La media con igual peso para los 150 grupos es del 83,8 % con el espectro y del 44,3 % al elegir el fragmento con mayor amplitud eficaz tras eliminar la componente continua. La comparación es exploratoria. Los perfiles y la evaluación proceden de condiciones separadas de la partición de prueba de un solo dron. Falta comprobar la generalización a otros equipos y sesiones.

## ¿Qué cambia en una prueba de desgaste?

Ambos cálculos usan las [tablas de características](https://huggingface.co/datasets/forgottenl5/robot-joint-early-warning/tree/41cd30c501c5d4db24f838ed8689f78c5872f33e/data) de [Robot Joint Early-Warning Benchmark](https://doi.org/10.5281/zenodo.25072537), publicado por forgottenl5 en 2026. Este trabajo ya identificó la duración del ciclo como indicio.

- [Moore y Sawyer, KR16, 2025](https://doi.org/10.15131/shef.data.27368490.v1) · CC BY 4.0. Seleccionamos pruebas en marcha a 25,6 kHz con la articulación 3 a plena velocidad y una temperatura de 64 °C a menos de 66 °C. Excluimos del 9 al 19 de enero de 2023 por la incertidumbre de la transición y el 3 de febrero por un fallo del sensor. Entre 179 registros normales y 329 de la fase de fuga, la mediana de la aceleración eficaz en la articulación 2 subió de 7,37 a 10,42 m/s². En la articulación 3 bajó de 11,37 a 9,90 m/s². La dirección del cambio se mantiene en ambos intervalos de un grado. La fecha también distingue las fases.
- [Giacomuzzo et al., ME-AD, 2026](https://doi.org/10.5281/zenodo.20817531) · CC BY-SA 4.0. Contamos los ciclos con al menos dos muestras adicionales respecto a lo habitual por operación mediante cycle_extra_samples. Hubo 18/10 334 en la evaluación inicial, 174/1208 en la fase tardía y 354/400 en la final. Esta última comprende los 50 últimos ciclos de cada uno de los ocho códigos de operación. El JSON también recoge el umbral de una muestra y los resultados por operación. La duración por sí sola no determina cuánto falta para una avería.

## ¿Qué ocurre si interrumpimos la grabación antes del contacto?

- [Kim et al., ASD3DP, 2026](https://doi.org/10.5281/zenodo.21313911) · [CC BY 4.0](https://github.com/LUDO-Lab-Research/ASD3DP/blob/main/LICENSE_NOTICE.md). Usamos la sesión 0034, canal 1, con movimiento controlado sin filamento. Conservamos los eventos que comienzan en la fase de movimiento de impresión, duran al menos 200 ms y empiezan al menos dos segundos después del intervalo anterior. La referencia de 200 ms empieza 1,5 s antes de la marca. El nivel sonoro la supera en 174/294 ventanas inmediatamente anteriores y en 237/294 ventanas a partir de la marca. La anotación se hizo de oído y no fija de forma independiente el instante de contacto físico.
- [Zhang, KUKA LWR4+, 2022](https://doi.org/10.5281/zenodo.6461868) · CC BY 4.0. Usamos el mayor cambio absoluto del par externo entre muestras consecutivas de la articulación 1 en ventanas de 100 ms. Al comparar 6960 colisiones con 7583 contactos manuales, la colisión obtuvo una puntuación mayor en el 45,8 % de los pares justo antes de la marca de 256 ms, en el 81,0 % a partir de ella y en el 30,4 % en la ventana siguiente. Las etiquetas describen el protocolo. No identifican el punto de contacto ni la intención de la persona.

Estas comparaciones retrospectivas no permiten certificar una función de protección, atribuir sabotajes ni garantizar un tiempo de preaviso. Los datos originales permanecen en las fuentes bajo sus respectivas licencias.
