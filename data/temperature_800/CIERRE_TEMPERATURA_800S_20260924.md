# Cierre de la comparación de temperatura SUKP

24 de septiembre de 2026. Campaña completa: 60 corridas, 30 pares y diez semillas por política e instancia. Presupuesto: 800 s por corrida. Los 60 certificados de solución final fueron verificados mediante reconstrucción independiente de la unión de elementos. La auditoría comprobó factibilidad, beneficio, peso, cobertura de celdas, semillas y coherencia de las estadísticas. No hubo diferencias entre el beneficio al presupuesto nominal y el beneficio final.

## Pregunta y protocolo

¿La política dinámica completa mejora la calidad y el tiempo de llegada a la referencia respecto de T=0.03 fijo en tres casos grandes seleccionados? Ambas políticas usan el mismo kernel instrumentado, 128 trayectorias y umbral de 300 movimientos aceptados sin mejora. La dinámica comienza en 0.03 y solicita cambios entre 0.03 y 0.06 mediante ventanas de 10 s; se aplican al reconstruir. Se usan las mismas diez semillas por instancia y orden de ejecución balanceado, cinco pares comenzando por cada política. Cada corrida consume los 800 s aunque alcance el BKV.

Las tres instancias fueron seleccionadas después de la exploración: dos casos con resultados variables y un caso estable relativamente lento. Este experimento evalúa la política compuesta bajo este protocolo; no es una ablación individual de cada regla del controlador ni representa toda la colección SUKP.

## Calidad y tiempos

| Instancia | Política | n | Best | Media | std | BKV | t mejor final (s) | t BKV entre aciertos (s) | t restringido (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4850_5000_0.15_0.85 | T=0.03 | 10 | 8226 | 8202.90 | 37.19 | 7/10 | 400.70 | 429.77 | 540.84 |
| 4850_5000_0.15_0.85 | Dinámica completa | 10 | 8226 | 8188.00 | 41.31 | 5/10 | 398.93 | 506.28 | 653.14 |
| 5000_4850_0.10_0.75 | T=0.03 | 10 | 9207 | 9191.40 | 21.41 | 5/10 | 385.12 | 515.74 | 657.87 |
| 5000_4850_0.10_0.75 | Dinámica completa | 10 | 9207 | 9180.00 | 29.88 | 4/10 | 247.90 | 444.18 | 657.67 |
| 3000_3000_0.15_0.85 | T=0.03 | 10 | 8064 | 8064.00 | 0.00 | 10/10 | 80.40 | 80.40 | 80.40 |
| 3000_3000_0.15_0.85 | Dinámica completa | 10 | 8064 | 8064.00 | 0.00 | 10/10 | 64.49 | 64.49 | 64.49 |

std es la desviación estándar muestral del beneficio entre diez corridas. t mejor final es el promedio del primer instante observado del mejor resultado final de cada corrida, incluyendo las que fallan el BKV. Un valor bajo puede deberse a una solución inferior encontrada pronto. t BKV entre aciertos excluye fallos; siempre debe leerse junto con su numerador de éxito. t restringido promedia min(t BKV, 800 s) y asigna 800 s a cada fallo: esos 800 s no son un acierto. Los tiempos se observan en sincronizaciones del anfitrión; incluyen el control y perfilado durante la búsqueda y excluyen preparación, compilación y auditoría.

## Comparación pareada

Las diferencias son dinámica menos fijo. Un valor positivo de beneficio favorece a la dinámica; un valor negativo de tiempo restringido favorece a la dinámica.

| Instancia | Gana / empata / pierde en beneficio | Diferencia media de beneficio | Diferencia media t restringido (s) | Más rápida / igual / más lenta en t restringido |
|---|---:|---:|---:|---:|
| 4850_5000_0.15_0.85 | 1 / 5 / 4 | -14.90 | 112.30 | 3 / 2 / 5 |
| 5000_4850_0.10_0.75 | 3 / 3 / 4 | -11.40 | -0.20 | 4 / 2 / 4 |
| 3000_3000_0.15_0.85 | 0 / 10 / 0 | 0.00 | -15.92 | 7 / 0 / 3 |

Estos conteos describen los diez pares observados y no establecen significancia estadística ni dominancia universal.

## Efecto del reinicio entre sesiones

Las semillas 1-6 se ejecutaron antes de la pausa; las semillas 7-10 corresponden a la reanudación del 24 de septiembre. El hash del prefijo con las primeras 36 corridas coincide exactamente con el registro de reanudación. Los bloques usan semillas distintas; sus diferencias temporales no identifican un efecto causal de la sesión. La comparación de políticas dentro de cada bloque conserva las mismas semillas.

| Instancia | Política | Semillas | n | Best | Media | std | BKV | t mejor final (s) | t BKV entre aciertos (s) | t restringido (s) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4850_5000_0.15_0.85 | T=0.03 | 1-6 | 6 | 8226 | 8200.33 | 39.76 | 4/6 | 420.04 | 529.44 | 619.63 |
| 4850_5000_0.15_0.85 | T=0.03 | 7-10 | 4 | 8226 | 8206.75 | 38.50 | 3/4 | 371.68 | 296.87 | 422.65 |
| 4850_5000_0.15_0.85 | Dinámica completa | 1-6 | 6 | 8226 | 8162.67 | 33.85 | 1/6 | 376.32 | 799.98 | 800.00 |
| 4850_5000_0.15_0.85 | Dinámica completa | 7-10 | 4 | 8226 | 8226.00 | 0.00 | 4/4 | 432.86 | 432.86 | 432.86 |
| 5000_4850_0.10_0.75 | T=0.03 | 1-6 | 6 | 9207 | 9196.00 | 12.05 | 3/6 | 463.54 | 683.49 | 741.75 |
| 5000_4850_0.10_0.75 | T=0.03 | 7-10 | 4 | 9207 | 9184.50 | 32.06 | 2/4 | 267.50 | 264.12 | 532.06 |
| 5000_4850_0.10_0.75 | Dinámica completa | 1-6 | 6 | 9207 | 9192.00 | 27.42 | 4/6 | 329.99 | 444.18 | 562.78 |
| 5000_4850_0.10_0.75 | Dinámica completa | 7-10 | 4 | 9185 | 9162.00 | 26.56 | 0/4 | 124.76 | — | 800.00 |
| 3000_3000_0.15_0.85 | T=0.03 | 1-6 | 6 | 8064 | 8064.00 | 0.00 | 6/6 | 80.03 | 80.03 | 80.03 |
| 3000_3000_0.15_0.85 | T=0.03 | 7-10 | 4 | 8064 | 8064.00 | 0.00 | 4/4 | 80.97 | 80.97 | 80.97 |
| 3000_3000_0.15_0.85 | Dinámica completa | 1-6 | 6 | 8064 | 8064.00 | 0.00 | 6/6 | 59.15 | 59.15 | 59.15 |
| 3000_3000_0.15_0.85 | Dinámica completa | 7-10 | 4 | 8064 | 8064.00 | 0.00 | 4/4 | 72.50 | 72.50 | 72.50 |

## Observaciones del controlador

| Instancia | Política | Cambios aplicados por corrida, media | Construcciones a T=0.06, % medio por corrida | Iteraciones/s, media | Control y perfilado, % medio del tiempo |
|---|---|---:|---:|---:|---:|
| 4850_5000_0.15_0.85 | T=0.03 | 0.00 | 0.00 | 38528.56 | 0.12 |
| 4850_5000_0.15_0.85 | Dinámica completa | 7611.00 | 43.70 | 38828.12 | 0.11 |
| 5000_4850_0.10_0.75 | T=0.03 | 0.00 | 0.00 | 41950.56 | 0.10 |
| 5000_4850_0.10_0.75 | Dinámica completa | 7629.50 | 43.79 | 42464.35 | 0.12 |
| 3000_3000_0.15_0.85 | T=0.03 | 0.00 | 0.00 | 115714.15 | 0.09 |
| 3000_3000_0.15_0.85 | Dinámica completa | 7850.30 | 43.96 | 116736.06 | 0.09 |

El porcentaje de construcciones no es una fracción de tiempo. Los contadores confirman que los cambios se aplicaron; no asignan causalmente cada mejora a una temperatura. La tasa de iteraciones refleja tanto el costo del controlador como las diferentes trayectorias visitadas; no se interpreta como un efecto puro del sobrecosto.

## Conclusión de esta confirmación

La evidencia favorece conservar T=0.03 como configuración de referencia en este conjunto seleccionado: iguala los Best de la dinámica, obtiene mayor media en los dos casos difíciles y mantiene más aciertos de referencia. La política dinámica completa ensayada no ofrece una mejora general de calidad. Esta conclusión es descriptiva para tres instancias y diez semillas por política, sin afirmar superioridad estadística universal.

En `4850_5000_0.15_0.85`, la media del fijo es 8202.90 frente a 8188.00 de la dinámica; los aciertos son 7/10 y 5/10. El tiempo restringido es 540.84 s frente a 653.14 s, respectivamente.
En `5000_4850_0.10_0.75`, la media del fijo es 9191.40 frente a 9180.00 de la dinámica; los aciertos son 5/10 y 4/10. El tiempo restringido es 657.87 s frente a 657.67 s, respectivamente.
En `3000_3000_0.15_0.85`, la media del fijo es 8064.00 frente a 8064.00 de la dinámica; los aciertos son 10/10 y 10/10. El tiempo restringido es 80.40 s frente a 64.49 s, respectivamente.

En el caso estable 3000_3000, ambas políticas tienen diez aciertos y la dinámica reduce el tiempo medio de llegada a la referencia. En 5000_4850, los tiempos restringidos son casi iguales pese a la diferencia marcada del tiempo al mejor final; esa discrepancia muestra por qué una solución inferior encontrada pronto no equivale a resolver antes la instancia. En 4850_5000, el fijo también mejora el tiempo restringido.

La separación de sesiones matiza la lectura: en 4850_5000, los aciertos de la dinámica pasan de 1/6 en las semillas iniciales a 4/4 en las restantes, mientras el fijo pasa de 4/6 a 3/4. En 5000_4850, la dinámica cambia en sentido contrario, de 4/6 a 0/4, mientras el fijo pasa de 3/6 a 2/4. La variación entre bloques depende de la instancia. Puesto que las semillas y el día cambian simultáneamente, no permite atribuir la variación al reinicio del proceso ni a una adaptación entre corridas. Cada corrida es independiente.

## Lectura para el artículo

La sección de sensibilidad puede incorporar este protocolo de 800 s, su tabla completa de calidad y tiempos, y los contrastes pareados. Debe conservar los resultados negativos por instancia, informar la selección previa de los casos y mantener separadas las dos sesiones. La conclusión pertinente es sobre la política dinámica completa ensayada frente a T=0.03; no demuestra que toda adaptación de temperatura sea ineficaz ni que 0.03 sea óptimo para cualquier instancia.

Las 60 observaciones no sustituyen ni se agregan a las 1320 corridas principales de 200/500 s. Las ablaciones de componentes siguen siendo un experimento distinto. No se inició otra campaña ni se modificaron parámetros o fuentes congeladas.

## Integridad y archivos

- `audit_final.json`: auditoría del controlador para 60 celdas únicas.
- `auditoria_independiente_final.json`: recomputación independiente de las 60 uniones y verificación de los archivos.
- `ANALISIS_FINAL_DINAMICA.json` y `.md`: análisis final generado por el controlador congelado.
- `CIERRE_TEMPERATURA_800S_20260924.json`: estadísticas derivadas, sesiones y diagnóstico usados en este informe.
- `REANUDACION_USUARIO_20260924.json`: límite preservado entre las sesiones.

La decisión automática del protocolo es descriptiva, con restricciones de no empeoramiento por instancia; se conserva en los datos y no reemplaza la lectura de todas las mejoras y regresiones. No se cambia automáticamente la configuración del algoritmo.
