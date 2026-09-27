# Análisis final de la confirmación de temperatura

**120/120 corridas completadas y auditadas de forma independiente.** La comparación no satisface la mejora focal conjunta exigida por la regla predeclarada.

Se ejecutaron de nuevo BASE (temperatura 0,03) y T006 (0,06), con diez semillas comunes nuevas en cuatro casos focales de I/II y dos controles estables. Cada corrida partió desde vacío y usó el presupuesto completo de 200 s: 24.000 s nominales en total. Se conservaron 128 trayectorias, estancamiento 300, reinicio mixto y perfil cada 2 s.

Este estudio fue elegido después de la exploración anterior; no activa retrospectivamente su fase de confirmación. Los casos son deliberadamente seleccionados, no una muestra aleatoria de las 132 instancias. No se infiere superioridad estadística, aceleración causal ni generalización al conjunto III. No se declara un nuevo récord ni se modifica la configuración de producción.

## Criterio y alcance de los certificados

La calidad nominal toma el último beneficio observado a tiempo ≤ 200 s, o cero si no hubo observación. El beneficio final puede incluir una mejora observada tras el límite blando y se presenta aparte. En 0/120 corridas ambos beneficios difieren.

**T200 incluye las diez corridas:** primer tiempo observado al BKV, limitado a 200 s; cada fallo o acierto tardío aporta 200 s. Los tiempos condicionales son un dato secundario: media/mediana sólo entre éxitos, con su denominador visible. Un tiempo condicional menor con menos éxitos no basta para concluir mayor rapidez.

El certificado independiente reconstruye la unión de elementos de la selección final. Los beneficios nominales se vinculan a la traza monotónica validada por el host; una selección intermedia reemplazada no se conserva por separado. Este informe comprueba los hashes y testigos de la auditoría aprobada, sin reconstruir de nuevo las uniones.

El reloj corresponde a observaciones después de lotes GPU sincronizados, que acotan por arriba el descubrimiento. Incluye el perfil común y excluye preparación, compilación y auditoría independiente. El perfil de 2 s no es la resolución de la traza.

Regla predeclarada: mejora de calidad si baja la brecha media focal más de 1e−12 puntos porcentuales sin perder media ni aciertos en ninguna focal. Mejora de tiempo si se mantienen esas guardas de calidad, baja el T200 medio focal y no sube en ninguna focal. La confirmación local requiere alguna de esas mejoras y ninguna pérdida de media o aciertos en cada control.

| Indicador final | Resultado |
|---|---|
| Guarda de calidad focal | No |
| Brecha focal estrictamente menor | Sí |
| Mejora de calidad focal | No |
| Mejora de tiempo focal | No |
| Guarda de controles | Sí |
| Confirmación descriptiva local | No |

## Resumen por grupo

Cada instancia tiene el mismo peso dentro de su grupo; focales y controles se conservan separados. G/E/P compara el beneficio nominal de T006 contra BASE en la misma instancia y semilla.

| Configuración | Grupo | Corridas | BKV nominal | BKV final | Censuradas | Brecha nominal % | Brecha final % | T200 medio s | G/E/P nominal vs BASE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| BASE (0,03) | 4 focales | 40 | 26/40 | 26/40 | 14 | 0.080266 | 0.080266 | 103.942 | 0/40/0 |
| BASE (0,03) | 2 controles | 20 | 20/20 | 20/20 | 0 | 0.000000 | 0.000000 | 0.082 | 0/20/0 |
| T006 (0,06) | 4 focales | 40 | 36/40 | 36/40 | 4 | 0.031951 | 0.031951 | 21.955 | 14/23/3 |
| T006 (0,06) | 2 controles | 20 | 20/20 | 20/20 | 0 | 0.000000 | 0.000000 | 0.113 | 0/20/0 |

## Cuatro casos focales

| Instancia | Configuración | BKV | Mejor nominal | Media nominal | DE nominal | BKV nominal | Mejor final | Media final | DE final | BKV final | T200, todas 10, s | tBKV nominal media/mediana s (éxitos/10) | tBKV final media/mediana s (éxitos/10) | G/E/P nominal |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| I:300_300_0.10_0.75 | BASE (0,03) | 12817 | 12817 | 12813.70 | 10.44 | 9/10 | 12817 | 12813.70 | 10.44 | 9/10 | 57.183 | 41.314/4.498 (9/10) | 41.314/4.498 (9/10) | 0/10/0 |
| I:300_300_0.10_0.75 | T006 (0,06) | 12817 | 12817 | 12817.00 | 0.00 | 10/10 | 12817 | 12817.00 | 0.00 | 10/10 | 0.880 | 0.880/0.356 (10/10) | 0.880/0.356 (10/10) | 1/9/0 |
| II:1000_500_0.10_0.75 | BASE (0,03) | 17789 | 17789 | 17779.50 | 12.43 | 6/10 | 17789 | 17779.50 | 12.43 | 6/10 | 106.016 | 43.360/20.023 (6/10) | 43.360/20.023 (6/10) | 0/10/0 |
| II:1000_500_0.10_0.75 | T006 (0,06) | 17789 | 17789 | 17789.00 | 0.00 | 10/10 | 17789 | 17789.00 | 0.00 | 10/10 | 3.525 | 3.525/1.195 (10/10) | 3.525/1.195 (10/10) | 4/6/0 |
| II:1000_500_0.10_0.80 | BASE (0,03) | 23004 | 23004 | 22989.00 | 47.43 | 9/10 | 23004 | 22989.00 | 47.43 | 9/10 | 87.763 | 75.292/90.462 (9/10) | 75.292/90.462 (9/10) | 0/10/0 |
| II:1000_500_0.10_0.80 | T006 (0,06) | 23004 | 23004 | 22974.60 | 61.45 | 6/10 | 23004 | 22974.60 | 61.45 | 6/10 | 82.306 | 3.843/0.808 (6/10) | 3.843/0.808 (6/10) | 1/6/3 |
| II:600_500_0.15_0.80 | BASE (0,03) | 11771 | 11771 | 11750.20 | 10.96 | 2/10 | 11771 | 11750.20 | 10.96 | 2/10 | 164.806 | 24.030/24.030 (2/10) | 24.030/24.030 (2/10) | 0/10/0 |
| II:600_500_0.15_0.80 | T006 (0,06) | 11771 | 11771 | 11771.00 | 0.00 | 10/10 | 11771 | 11771.00 | 0.00 | 10/10 | 1.109 | 1.109/0.088 (10/10) | 1.109/0.088 (10/10) | 8/2/0 |

## Dos controles

| Instancia | Configuración | BKV | Mejor nominal | Media nominal | DE nominal | BKV nominal | Mejor final | Media final | DE final | BKV final | T200, todas 10, s | tBKV nominal media/mediana s (éxitos/10) | tBKV final media/mediana s (éxitos/10) | G/E/P nominal |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| I:1000_1000_0.10_0.75 | BASE (0,03) | 9551 | 9551 | 9551.00 | 0.00 | 10/10 | 9551 | 9551.00 | 0.00 | 10/10 | 0.039 | 0.039/0.045 (10/10) | 0.039/0.045 (10/10) | 0/10/0 |
| I:1000_1000_0.10_0.75 | T006 (0,06) | 9551 | 9551 | 9551.00 | 0.00 | 10/10 | 9551 | 9551.00 | 0.00 | 10/10 | 0.052 | 0.052/0.046 (10/10) | 0.052/0.046 (10/10) | 0/10/0 |
| II:1000_1000_0.10_0.70 | BASE (0,03) | 11308 | 11308 | 11308.00 | 0.00 | 10/10 | 11308 | 11308.00 | 0.00 | 10/10 | 0.124 | 0.124/0.106 (10/10) | 0.124/0.106 (10/10) | 0/10/0 |
| II:1000_1000_0.10_0.70 | T006 (0,06) | 11308 | 11308 | 11308.00 | 0.00 | 10/10 | 11308 | 11308.00 | 0.00 | 10/10 | 0.175 | 0.175/0.122 (10/10) | 0.175/0.122 (10/10) | 0/10/0 |

DE es la desviación estándar muestral (divisor 9). Los tiempos y diferencias exactos, sin redondeo de presentación, están en el JSON. En las filas de BASE el balance consigo misma es 0/10/0.

## Resultado individual aunque falle la guarda conjunta

| Instancia | Grupo | Δ media nominal | Δ aciertos | Δ T200 s | Calidad no peor | Mejora calidad | Mejora tiempo |
|---|---|---:|---:|---:|---|---|---|
| I:300_300_0.10_0.75 | focal | 3.30 | 1 | -56.302 | Sí | Sí | Sí |
| II:1000_500_0.10_0.75 | focal | 9.50 | 4 | -102.491 | Sí | Sí | Sí |
| II:1000_500_0.10_0.80 | focal | -14.40 | -3 | -5.457 | No | No | No |
| II:600_500_0.15_0.80 | focal | 20.80 | 8 | -163.697 | Sí | Sí | Sí |
| I:1000_1000_0.10_0.75 | control | 0.00 | 0 | 0.013 | Sí | No | No |
| II:1000_1000_0.10_0.70 | control | 0.00 | 0 | 0.051 | Sí | No | No |

Δ = T006 − BASE: un beneficio positivo y un tiempo negativo favorecen a T006. La mejora individual de tiempo también exige conservar media y aciertos en esa instancia.

## Diagnósticos de población

| Instancia | Configuración | Iteraciones/s totales | Reinicios/s | Iteraciones/reinicio | X únicos | BX únicos | Hamming BX | Mejora tardía | Coste perfil | Fracción trayectorias finales BKV |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| I:300_300_0.10_0.75 | BASE (0,03) | 7729426.5 | 433277.19 | 17.84 | 0.8562 | 0.0234 | 2.74 | 0.000391 | 0.000715 | 0.0164 |
| II:1000_500_0.10_0.75 | BASE (0,03) | 2214738.2 | 119726.13 | 18.50 | 0.9563 | 0.0414 | 12.06 | 0.002070 | 0.001461 | 0.0086 |
| II:1000_500_0.10_0.80 | BASE (0,03) | 2293927.9 | 97455.21 | 23.54 | 0.9852 | 0.1992 | 54.79 | 0.005977 | 0.001315 | 0.0125 |
| II:600_500_0.15_0.80 | BASE (0,03) | 2987980.6 | 251085.20 | 11.90 | 0.8609 | 0.0094 | 0.07 | 0.000000 | 0.001086 | 0.0016 |
| I:1000_1000_0.10_0.75 | BASE (0,03) | 1091127.4 | 76535.28 | 14.26 | 0.8906 | 0.0078 | 0.00 | 0.000000 | 0.001532 | 1.0000 |
| II:1000_1000_0.10_0.70 | BASE (0,03) | 1042821.6 | 83976.03 | 12.42 | 0.8891 | 0.0094 | 0.06 | 0.000234 | 0.001544 | 0.9984 |
| I:300_300_0.10_0.75 | T006 (0,06) | 7434046.0 | 403298.23 | 18.43 | 0.9156 | 0.0234 | 20.99 | 0.003398 | 0.000709 | 0.4844 |
| II:1000_500_0.10_0.75 | T006 (0,06) | 2193721.1 | 111788.14 | 19.62 | 0.9547 | 0.0555 | 32.17 | 0.004766 | 0.001409 | 0.1102 |
| II:1000_500_0.10_0.80 | T006 (0,06) | 2288121.4 | 93798.88 | 24.40 | 0.9875 | 0.2422 | 57.36 | 0.006562 | 0.001291 | 0.0094 |
| II:600_500_0.15_0.80 | T006 (0,06) | 2943254.0 | 219478.34 | 13.41 | 0.9102 | 0.0180 | 6.19 | 0.001641 | 0.001058 | 0.1750 |
| I:1000_1000_0.10_0.75 | T006 (0,06) | 1083177.6 | 68658.50 | 15.78 | 0.9266 | 0.0078 | 0.00 | 0.000000 | 0.001513 | 1.0000 |
| II:1000_1000_0.10_0.70 | T006 (0,06) | 1031834.4 | 69995.58 | 14.74 | 0.9344 | 0.0078 | 0.00 | 0.000000 | 0.001523 | 1.0000 |

X es la población actual; BX almacena los mejores incumbentes de cada trayectoria. Diversidad y Hamming describen la última muestra disponible, que puede preceder al final. La fracción BKV usa los contadores finales de las 128 trayectorias. La mejora tardía promedia cambios entre muestras del último 20% del presupuesto. Las tasas y las cotas de reinicios son descriptores, no causas observadas de éxito ni conteos exactos de motivos de reinicio.

## Observaciones por semilla

Cada fila conserva nominal/final y la censura; T200 siempre contribuye al promedio de diez. El JSON añade tasas, diversidad, contadores, peso final y el índice de certificados por corrida. Las selecciones completas permanecen en results.jsonl.

| Grupo | Instancia | Configuración | Semilla | Beneficio nominal/final | BKV nominal/final | T200 s | Primer BKV s | Censurada | Trayectorias BKV/128 |
|---|---|---|---:|---|---|---:|---:|---|---|
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091601 | 12817/12817 | 1/1 | 0.009 | 0.009 | No | 64/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091601 | 12817/12817 | 1/1 | 194.240 | 194.240 | No | 1/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091601 | 9551/9551 | 1/1 | 0.014 | 0.014 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091601 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091601 | 11308/11308 | 1/1 | 0.107 | 0.107 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091601 | 11308/11308 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091601 | 17789/17789 | 1/1 | 2.113 | 2.113 | No | 20/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091601 | 17760/17760 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091601 | 23004/23004 | 1/1 | 37.725 | 37.725 | No | 1/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091601 | 22858/22858 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091601 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091601 | 11771/11771 | 1/1 | 0.432 | 0.432 | No | 23/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091602 | 17789/17789 | 1/1 | 0.159 | 0.159 | No | 1/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091602 | 17789/17789 | 1/1 | 0.814 | 0.814 | No | 16/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091602 | 11771/11771 | 1/1 | 0.132 | 0.132 | No | 22/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091602 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091602 | 12817/12817 | 1/1 | 22.087 | 22.087 | No | 5/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091602 | 12817/12817 | 1/1 | 0.032 | 0.032 | No | 61/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091602 | 11308/11308 | 1/1 | 0.105 | 0.105 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091602 | 11308/11308 | 1/1 | 0.256 | 0.256 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091602 | 9551/9551 | 1/1 | 0.105 | 0.105 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091602 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091602 | 23004/23004 | 1/1 | 0.708 | 0.708 | No | 2/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091602 | 23004/23004 | 1/1 | 0.097 | 0.097 | No | 1/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091603 | 12817/12817 | 1/1 | 1.582 | 1.582 | No | 59/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091603 | 12817/12817 | 1/1 | 0.014 | 0.014 | No | 2/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091603 | 11308/11308 | 1/1 | 0.106 | 0.106 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091603 | 11308/11308 | 1/1 | 0.076 | 0.076 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091603 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091603 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091603 | 22858/22858 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091603 | 23004/23004 | 1/1 | 44.566 | 44.566 | No | 2/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091603 | 17767/17767 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091603 | 17789/17789 | 1/1 | 0.429 | 0.429 | No | 13/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091603 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091603 | 11771/11771 | 1/1 | 10.044 | 10.044 | No | 20/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091604 | 11771/11771 | 1/1 | 0.120 | 0.120 | No | 27/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091604 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091604 | 12817/12817 | 1/1 | 2.887 | 2.887 | No | 60/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091604 | 12817/12817 | 1/1 | 0.009 | 0.009 | No | 2/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091604 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091604 | 9551/9551 | 1/1 | 0.016 | 0.016 | No | 128/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091604 | 23004/23004 | 1/1 | 117.542 | 117.542 | No | 1/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091604 | 23004/23004 | 1/1 | 0.888 | 0.888 | No | 4/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091604 | 11308/11308 | 1/1 | 0.047 | 0.047 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091604 | 11308/11308 | 1/1 | 0.046 | 0.046 | No | 127/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091604 | 17767/17767 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091604 | 17789/17789 | 1/1 | 1.539 | 1.539 | No | 13/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091605 | 11771/11771 | 1/1 | 0.042 | 0.042 | No | 20/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091605 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091605 | 17789/17789 | 1/1 | 23.721 | 23.721 | No | 2/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091605 | 17789/17789 | 1/1 | 0.850 | 0.850 | No | 14/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091605 | 23004/23004 | 1/1 | 0.728 | 0.728 | No | 1/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091605 | 23004/23004 | 1/1 | 0.366 | 0.366 | No | 5/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091605 | 11308/11308 | 1/1 | 0.287 | 0.287 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091605 | 11308/11308 | 1/1 | 0.107 | 0.107 | No | 128/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091605 | 12817/12817 | 1/1 | 0.014 | 0.014 | No | 66/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091605 | 12817/12817 | 1/1 | 40.078 | 40.078 | No | 2/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091605 | 9551/9551 | 1/1 | 0.041 | 0.041 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091605 | 9551/9551 | 1/1 | 0.074 | 0.074 | No | 128/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091606 | 11771/11771 | 1/1 | 0.154 | 0.154 | No | 19/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091606 | 11771/11771 | 1/1 | 48.050 | 48.050 | No | 1/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091606 | 17789/17789 | 1/1 | 16.325 | 16.325 | No | 3/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091606 | 17789/17789 | 1/1 | 0.387 | 0.387 | No | 10/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091606 | 12817/12817 | 1/1 | 4.498 | 4.498 | No | 2/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091606 | 12817/12817 | 1/1 | 1.405 | 1.405 | No | 67/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091606 | 23004/23004 | 1/1 | 94.478 | 94.478 | No | 1/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091606 | 23004/23004 | 1/1 | 14.710 | 14.710 | No | 2/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091606 | 9551/9551 | 1/1 | 0.076 | 0.076 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091606 | 9551/9551 | 1/1 | 0.075 | 0.075 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091606 | 11308/11308 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091606 | 11308/11308 | 1/1 | 0.313 | 0.313 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091607 | 9551/9551 | 1/1 | 0.047 | 0.047 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091607 | 9551/9551 | 1/1 | 0.044 | 0.044 | No | 128/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091607 | 12817/12817 | 1/1 | 0.023 | 0.023 | No | 3/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091607 | 12817/12817 | 1/1 | 2.153 | 2.153 | No | 62/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091607 | 17767/17767 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091607 | 17789/17789 | 1/1 | 0.328 | 0.328 | No | 16/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091607 | 11308/11308 | 1/1 | 0.195 | 0.195 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091607 | 11308/11308 | 1/1 | 0.256 | 0.256 | No | 128/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091607 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091607 | 11771/11771 | 1/1 | 0.042 | 0.042 | No | 26/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091607 | 23004/23004 | 1/1 | 5.442 | 5.442 | No | 2/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091607 | 23004/23004 | 1/1 | 90.462 | 90.462 | No | 2/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091608 | 11771/11771 | 1/1 | 0.009 | 0.009 | No | 1/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091608 | 11771/11771 | 1/1 | 0.055 | 0.055 | No | 17/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091608 | 11308/11308 | 1/1 | 0.406 | 0.406 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091608 | 11308/11308 | 1/1 | 0.017 | 0.017 | No | 128/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091608 | 23004/23004 | 1/1 | 0.584 | 0.584 | No | 1/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091608 | 23004/23004 | 1/1 | 105.681 | 105.681 | No | 2/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091608 | 12817/12817 | 1/1 | 0.010 | 0.010 | No | 57/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091608 | 12784/12784 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091608 | 17789/17789 | 1/1 | 0.369 | 0.369 | No | 3/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091608 | 17789/17789 | 1/1 | 1.824 | 1.824 | No | 14/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091608 | 9551/9551 | 1/1 | 0.016 | 0.016 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091608 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091609 | 17789/17789 | 1/1 | 13.263 | 13.263 | No | 12/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091609 | 17789/17789 | 1/1 | 190.228 | 190.228 | No | 1/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091609 | 9551/9551 | 1/1 | 0.045 | 0.045 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091609 | 9551/9551 | 1/1 | 0.016 | 0.016 | No | 128/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091609 | 12817/12817 | 1/1 | 110.849 | 110.849 | No | 2/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091609 | 12817/12817 | 1/1 | 0.672 | 0.672 | No | 68/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091609 | 11308/11308 | 1/1 | 0.137 | 0.137 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091609 | 11308/11308 | 1/1 | 0.196 | 0.196 | No | 127/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091609 | 11771/11771 | 1/1 | 0.032 | 0.032 | No | 27/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091609 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091609 | 23003/23003 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091609 | 22854/22854 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.75 | T006 (0,06) | 2026091610 | 17789/17789 | 1/1 | 13.708 | 13.708 | No | 13/128 |
| focal | II:1000_500_0.10_0.75 | BASE (0,03) | 2026091610 | 17789/17789 | 1/1 | 29.358 | 29.358 | No | 1/128 |
| focal | II:600_500_0.15_0.80 | BASE (0,03) | 2026091610 | 11745/11745 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:600_500_0.15_0.80 | T006 (0,06) | 2026091610 | 11771/11771 | 1/1 | 0.032 | 0.032 | No | 23/128 |
| control | II:1000_1000_0.10_0.70 | T006 (0,06) | 2026091610 | 11308/11308 | 1/1 | 0.047 | 0.047 | No | 128/128 |
| control | II:1000_1000_0.10_0.70 | BASE (0,03) | 2026091610 | 11308/11308 | 1/1 | 0.196 | 0.196 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | BASE (0,03) | 2026091610 | 9551/9551 | 1/1 | 0.046 | 0.046 | No | 128/128 |
| control | I:1000_1000_0.10_0.75 | T006 (0,06) | 2026091610 | 9551/9551 | 1/1 | 0.017 | 0.017 | No | 128/128 |
| focal | I:300_300_0.10_0.75 | BASE (0,03) | 2026091610 | 12817/12817 | 1/1 | 0.028 | 0.028 | No | 2/128 |
| focal | I:300_300_0.10_0.75 | T006 (0,06) | 2026091610 | 12817/12817 | 1/1 | 0.040 | 0.040 | No | 56/128 |
| focal | II:1000_500_0.10_0.80 | T006 (0,06) | 2026091610 | 23003/23003 | 0/0 | 200.000 | — | Sí | 0/128 |
| focal | II:1000_500_0.10_0.80 | BASE (0,03) | 2026091610 | 23004/23004 | 1/1 | 186.709 | 186.709 | No | 1/128 |

## Procedencia y verificación

Cierre de campaña: `2026-09-15T18:19:59.884459+00:00`. Auditoría aprobada: `2026-09-15T18:20:36.950394+00:00`.

[Datos completos de este análisis](ANALISIS_FINAL_CONFIRMACION_TEMPERATURA.json) · [Auditoría independiente](auditoria_independiente_final.json) · [Protocolo congelado](protocol.json).

Se verificaron las fuentes y artefactos padres a través de load_protocol, los seis SHA de entradas originales, el orden de las 120 celdas, el prefijo completo, el índice de certificados y la igualdad exacta de métricas, diagnósticos y decisión con summary.json y selection.json. La cadena vincula la auditoría independiente con los bytes de los resultados. Este análisis no ejecutó GPU, no repitió auditorías de uniones y no modificó campañas anteriores.

| Archivo | SHA-256 |
|---|---|
| [protocol.json](protocol.json) | `18616d4ca9f2d61ac06db8a39e932632bb8fb778ca3a5aa4748d1db5ec88e050` |
| [protocol_digest.json](protocol_digest.json) | `2b80f0365ca0d4c5fd9d37e80003faf60296d459f14be2224a33156689cea0ff` |
| [results.jsonl](results.jsonl) | `228808bc132821eba548cbfc2046f9323f33c9e24f01ae57c6e2a1c4902f8d4f` |
| [state.json](state.json) | `ee8b286000a0c598712ba6417c22b9ae4e96dacf9903ce2499f0d0e90f78a9cb` |
| [summary.json](summary.json) | `ad5979126ae9e8caecb73f506e4c87e574bf2368f43bb71f90eb1752344e5193` |
| [selection.json](selection.json) | `b593cb593a186b6a77a671e33ae03d5677a63c62d4107db6ee434ac5159fc091` |
| [audit_final.json](audit_final.json) | `672c290312811aad51b470d7e9a1aeaffddc708eff7448f1535bcdb3d4eb3d61` |
| [auditoria_independiente_final.json](auditoria_independiente_final.json) | `aed45376997d5fdb84fbd2df1f6c1c612c3e5438cf102a65c6f524c16d6bec96` |

Analizador SHA-256: `e91de864a86ab8f3bffc7e54a44f055d696cda281a52406751bec025f0ff1b13`.

Auditor SHA-256: `607dc966cc386f50f6f34802702458988cf4e77eb38a055431051df8176d6e36`.

Los hashes de fuentes, entradas originales y artefactos históricos completos están en el JSON.
