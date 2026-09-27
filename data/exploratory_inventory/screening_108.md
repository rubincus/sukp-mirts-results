# Análisis final de la exploración NR1-2

**108 corridas auditadas: 108 de exploración inicial y 0 de confirmación.**

Se compararon seis configuraciones en los seis casos que habían mostrado variación, con tres semillas nuevas comunes por configuración. Cada corrida de exploración usó 200 s, incluidas las dos instancias grandes difíciles. La base fue ejecutada de nuevo y todas las comparaciones pareadas usan la misma instancia, semilla y presupuesto.

**La confirmación no se activó:** ninguna alternativa superó la mejora estricta de brecha media frente a la base exigida por la regla predeclarada, con margen numérico de 1e−12. Un balance favorable de éxitos o victorias pareadas no sustituye ese criterio de selección.

Esta exploración no reemplaza la configuración global ni el resultado auditado de las 132 instancias. Los casos fueron elegidos por dificultades observadas; las semillas reservadas tampoco constituyen instancias nuevas. No se afirma superioridad estadística ni una aceleración causal.

## Configuraciones y regla de selección

| Configuración | Trayectorias | Temperatura | Estancamiento | Reinicio |
|---|---:|---:|---:|---|
| base | 128 | 0.03 | 300 | mixto |
| temperature_0015 | 128 | 0.015 | 300 | mixto |
| temperature_006 | 128 | 0.06 | 300 | mixto |
| stagnation_16 | 128 | 0.03 | 16 | mixto |
| fresh_only | 128 | 0.03 | 300 | sólo fresco |
| trajectories_256 | 256 | 0.03 | 300 | mixto |

Menor brecha media relativa es mejor; cada instancia pesa lo mismo. Se selecciona la menor brecha; los empates se resuelven por más éxitos y después por el orden del protocolo. Sólo se confirma una mejora estricta frente a base.

## Exploración inicial

| Configuración | Grupo | Casos | Corridas | BKV final | BKV al límite | Censuradas al límite | Brecha media % | G/E/P vs base | Ganancia relativa pareada % |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|
| base | all | 6 | 18 | 14/18 | 14/18 | 4 | 0.184859 | 0/18/0 | 0.000000 |
| base | I/II | 4 | 12 | 11/12 | 11/12 | 1 | 0.052889 | 0/12/0 | 0.000000 |
| base | III | 2 | 6 | 3/6 | 3/6 | 3 | 0.448799 | 0/6/0 | 0.000000 |
| temperature_0015 | all | 6 | 18 | 3/18 | 3/18 | 15 | 0.276642 | 3/4/11 | -0.091782 |
| temperature_0015 | I/II | 4 | 12 | 1/12 | 1/12 | 11 | 0.193951 | 1/1/10 | -0.141061 |
| temperature_0015 | III | 2 | 6 | 2/6 | 2/6 | 4 | 0.442024 | 2/3/1 | 0.006775 |
| temperature_006 | all | 6 | 18 | 13/18 | 13/18 | 5 | 0.258168 | 1/15/2 | -0.073309 |
| temperature_006 | I/II | 4 | 12 | 12/12 | 12/12 | 0 | 0.000000 | 1/11/0 | 0.052889 |
| temperature_006 | III | 2 | 6 | 1/6 | 1/6 | 5 | 0.774503 | 0/4/2 | -0.325704 |
| stagnation_16 | all | 6 | 18 | 9/18 | 9/18 | 9 | 0.511272 | 1/10/7 | -0.326413 |
| stagnation_16 | I/II | 4 | 12 | 7/12 | 7/12 | 5 | 0.504261 | 0/7/5 | -0.451372 |
| stagnation_16 | III | 2 | 6 | 2/6 | 2/6 | 4 | 0.525294 | 1/3/2 | -0.076495 |
| fresh_only | all | 6 | 18 | 8/18 | 8/18 | 10 | 0.340900 | 1/9/8 | -0.156041 |
| fresh_only | I/II | 4 | 12 | 7/12 | 7/12 | 5 | 0.199829 | 0/7/5 | -0.146939 |
| fresh_only | III | 2 | 6 | 1/6 | 1/6 | 5 | 0.623043 | 1/2/3 | -0.174244 |
| trajectories_256 | all | 6 | 18 | 11/18 | 11/18 | 7 | 0.311248 | 1/13/4 | -0.126389 |
| trajectories_256 | I/II | 4 | 12 | 10/12 | 10/12 | 2 | 0.039863 | 1/9/2 | 0.013027 |
| trajectories_256 | III | 2 | 6 | 1/6 | 1/6 | 5 | 0.854018 | 0/4/2 | -0.405219 |

G/E/P = victorias/empates/derrotas en beneficio frente a la base recién ejecutada. El grupo I/II reúne los casos pequeños y medianos; III conserva separados los casos grandes.

### Calidad y tiempos por configuración e instancia

| Configuración | Grupo: instancia | n×s | Mejor | Media | DE muestral | BKV final | Censuradas al límite | Brecha media % | tBKV media/mediana s, éxitos | G/E/P vs base |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| base | I:300_300_0.10_0.75 | 3×200 | 12817 | 12817.00 | 0.00 | 3/3 | 0 | 0.000000 | 76.7895/40.2031 (3) | 0/3/0 |
| base | II:1000_500_0.10_0.75 | 3×200 | 17789 | 17789.00 | 0.00 | 3/3 | 0 | 0.000000 | 13.6224/16.2578 (3) | 0/3/0 |
| base | II:1000_500_0.10_0.80 | 3×200 | 23004 | 22955.33 | 84.29 | 2/3 | 1 | 0.211557 | 14.2660/14.2660 (2) | 0/3/0 |
| base | II:600_500_0.15_0.80 | 3×200 | 11771 | 11771.00 | 0.00 | 3/3 | 0 | 0.000000 | 118.7764/147.9875 (3) | 0/3/0 |
| base | III:4850_5000_0.15_0.85 | 3×200 | 8226 | 8192.67 | 57.74 | 2/3 | 1 | 0.405219 | 178.5057/178.5057 (2) | 0/3/0 |
| base | III:5000_4850_0.10_0.75 | 3×200 | 9207 | 9161.67 | 39.26 | 1/3 | 2 | 0.492379 | 77.3147/77.3147 (1) | 0/3/0 |
| temperature_0015 | I:300_300_0.10_0.75 | 3×200 | 12817 | 12795.00 | 19.05 | 1/3 | 2 | 0.171647 | 34.7836/34.7836 (1) | 0/1/2 |
| temperature_0015 | II:1000_500_0.10_0.75 | 3×200 | 17760 | 17760.00 | 0.00 | 0/3 | 3 | 0.163022 | —/— (0) | 0/0/3 |
| temperature_0015 | II:1000_500_0.10_0.80 | 3×200 | 23003 | 22953.33 | 86.03 | 0/3 | 3 | 0.220252 | —/— (0) | 1/0/2 |
| temperature_0015 | II:600_500_0.15_0.80 | 3×200 | 11745 | 11745.00 | 0.00 | 0/3 | 3 | 0.220882 | —/— (0) | 0/0/3 |
| temperature_0015 | III:4850_5000_0.15_0.85 | 3×200 | 8226 | 8200.33 | 44.46 | 2/3 | 1 | 0.312019 | 148.2528/148.2528 (2) | 1/2/0 |
| temperature_0015 | III:5000_4850_0.10_0.75 | 3×200 | 9185 | 9154.33 | 26.56 | 0/3 | 3 | 0.572029 | —/— (0) | 1/1/1 |
| temperature_006 | I:300_300_0.10_0.75 | 3×200 | 12817 | 12817.00 | 0.00 | 3/3 | 0 | 0.000000 | 1.1845/1.6963 (3) | 0/3/0 |
| temperature_006 | II:1000_500_0.10_0.75 | 3×200 | 17789 | 17789.00 | 0.00 | 3/3 | 0 | 0.000000 | 0.3804/0.1020 (3) | 0/3/0 |
| temperature_006 | II:1000_500_0.10_0.80 | 3×200 | 23004 | 23004.00 | 0.00 | 3/3 | 0 | 0.000000 | 3.8327/0.7962 (3) | 1/2/0 |
| temperature_006 | II:600_500_0.15_0.80 | 3×200 | 11771 | 11771.00 | 0.00 | 3/3 | 0 | 0.000000 | 0.0828/0.0538 (3) | 0/3/0 |
| temperature_006 | III:4850_5000_0.15_0.85 | 3×200 | 8226 | 8159.33 | 57.74 | 1/3 | 2 | 0.810438 | 186.9948/186.9948 (1) | 0/2/1 |
| temperature_006 | III:5000_4850_0.10_0.75 | 3×200 | 9139 | 9139.00 | 0.00 | 0/3 | 3 | 0.738568 | —/— (0) | 0/2/1 |
| stagnation_16 | I:300_300_0.10_0.75 | 3×200 | 12817 | 12817.00 | 0.00 | 3/3 | 0 | 0.000000 | 0.3619/0.1992 (3) | 0/3/0 |
| stagnation_16 | II:1000_500_0.10_0.75 | 3×200 | 17789 | 17769.67 | 16.74 | 1/3 | 2 | 0.108681 | 0.2680/0.2680 (1) | 0/1/2 |
| stagnation_16 | II:1000_500_0.10_0.80 | 3×200 | 22720 | 22565.00 | 138.85 | 0/3 | 3 | 1.908364 | —/— (0) | 0/0/3 |
| stagnation_16 | II:600_500_0.15_0.80 | 3×200 | 11771 | 11771.00 | 0.00 | 3/3 | 0 | 0.000000 | 0.1437/0.0966 (3) | 0/3/0 |
| stagnation_16 | III:4850_5000_0.15_0.85 | 3×200 | 8226 | 8200.33 | 44.46 | 2/3 | 1 | 0.312019 | 109.8521/109.8521 (2) | 1/1/1 |
| stagnation_16 | III:5000_4850_0.10_0.75 | 3×200 | 9139 | 9139.00 | 0.00 | 0/3 | 3 | 0.738568 | —/— (0) | 0/2/1 |
| fresh_only | I:300_300_0.10_0.75 | 3×200 | 12817 | 12817.00 | 0.00 | 3/3 | 0 | 0.000000 | 62.9923/48.3354 (3) | 0/3/0 |
| fresh_only | II:1000_500_0.10_0.75 | 3×200 | 17789 | 17789.00 | 0.00 | 3/3 | 0 | 0.000000 | 40.3411/52.2082 (3) | 0/3/0 |
| fresh_only | II:1000_500_0.10_0.80 | 3×200 | 22854 | 22854.00 | 0.00 | 0/3 | 3 | 0.652061 | —/— (0) | 0/0/3 |
| fresh_only | II:600_500_0.15_0.80 | 3×200 | 11771 | 11753.67 | 15.01 | 1/3 | 2 | 0.147255 | 155.2124/155.2124 (1) | 0/1/2 |
| fresh_only | III:4850_5000_0.15_0.85 | 3×200 | 8218 | 8164.00 | 48.04 | 0/3 | 3 | 0.753708 | —/— (0) | 0/1/2 |
| fresh_only | III:5000_4850_0.10_0.75 | 3×200 | 9207 | 9161.67 | 39.26 | 1/3 | 2 | 0.492379 | 190.4181/190.4181 (1) | 1/1/1 |
| trajectories_256 | I:300_300_0.10_0.75 | 3×200 | 12817 | 12806.00 | 19.05 | 2/3 | 1 | 0.085824 | 37.2987/37.2987 (2) | 0/2/1 |
| trajectories_256 | II:1000_500_0.10_0.75 | 3×200 | 17789 | 17789.00 | 0.00 | 3/3 | 0 | 0.000000 | 10.6682/0.2221 (3) | 0/3/0 |
| trajectories_256 | II:1000_500_0.10_0.80 | 3×200 | 23004 | 23004.00 | 0.00 | 3/3 | 0 | 0.000000 | 19.2080/14.0809 (3) | 1/2/0 |
| trajectories_256 | II:600_500_0.15_0.80 | 3×200 | 11771 | 11762.33 | 15.01 | 2/3 | 1 | 0.073627 | 46.3372/46.3372 (2) | 0/2/1 |
| trajectories_256 | III:4850_5000_0.15_0.85 | 3×200 | 8126 | 8126.00 | 0.00 | 0/3 | 3 | 1.215658 | —/— (0) | 0/1/2 |
| trajectories_256 | III:5000_4850_0.10_0.75 | 3×200 | 9207 | 9161.67 | 39.26 | 1/3 | 2 | 0.492379 | 149.6704/149.6704 (1) | 0/3/0 |

Los tiempos tBKV se condicionan a éxitos observados; los fallos no son éxitos rápidos. Se distingue el éxito final del éxito observado antes del presupuesto nominal porque el reloj es blando. El JSON conserva tiempos nominales, reales, sobrepasos, éxitos tardíos y observaciones por semilla.

### Diagnósticos de la población

| Configuración | Grupo | Iteraciones/s totales | Iteraciones/s/trayectoria | Reinicios/s | Fracción X únicos | Fracción BX únicos | Hamming BX | Mejora al final | Coste del perfil |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| base | I/II | 3835121.1 | 29961.9 | 227256.31 | 0.9147 | 0.0723 | 17.68 | 0.002376 | 0.0012 |
| base | III | 40764.3 | 318.5 | 2654.94 | 0.9896 | 0.0898 | 14.13 | 0.005404 | 0.0080 |
| temperature_0015 | I/II | 3858432.1 | 30144.0 | 235161.26 | 0.8776 | 0.0566 | 20.55 | 0.002409 | 0.0012 |
| temperature_0015 | III | 40507.4 | 316.5 | 3160.71 | 0.9766 | 0.1120 | 13.35 | 0.005990 | 0.0083 |
| temperature_006 | I/II | 3747579.4 | 29278.0 | 209031.04 | 0.9538 | 0.0853 | 28.93 | 0.004395 | 0.0011 |
| temperature_006 | III | 41140.9 | 321.4 | 2120.08 | 0.9974 | 0.0560 | 14.56 | 0.005534 | 0.0078 |
| stagnation_16 | I/II | 3795746.1 | 29654.3 | 295700.50 | 0.9258 | 0.4147 | 30.52 | 0.001888 | 0.0011 |
| stagnation_16 | III | 40515.2 | 316.5 | 3498.61 | 0.9935 | 0.1185 | 12.60 | 0.003646 | 0.0082 |
| fresh_only | I/II | 3928309.5 | 30689.9 | 131546.48 | 0.8659 | 0.0651 | 16.03 | 0.003255 | 0.0012 |
| fresh_only | III | 39799.5 | 310.9 | 1347.86 | 0.9961 | 0.1523 | 14.84 | 0.010677 | 0.0081 |
| trajectories_256 | I/II | 4048785.3 | 15815.6 | 239743.21 | 0.8887 | 0.0514 | 18.69 | 0.002279 | 0.0021 |
| trajectories_256 | III | 42638.1 | 166.6 | 2715.80 | 0.9850 | 0.0710 | 13.69 | 0.006868 | 0.0169 |

## Confirmación con semillas reservadas

No activada por la regla de selección. No existen corridas de confirmación que puedan interpretarse como evidencia.

## Alcance de los diagnósticos y auditoría

X es la población actual y BX contiene el mejor incumbente de cada trayectoria. Las fracciones de diversidad y Hamming proceden de la última muestra disponible, que puede anteceder al final. La mejora al final promedia fracciones de trayectorias que mejoraron entre muestras en el último 20% del presupuesto; no es una tasa continua de eventos. La configuración de 256 trayectorias cambia el tamaño poblacional: su tasa total no basta para afirmar mayor eficiencia por trayectoria.

Las asociaciones entre diversidad, reinicios, iteraciones y beneficio no identifican causas exactas de reinicio ni rechazos tabú. El reloj incluye el perfil común, excluye preparación, compilación y auditoría independiente; las observaciones siguen lotes sincronizados y acotan por arriba el instante de descubrimiento.

La auditoría independiente reconstruyó las uniones originales. Este análisis sólo verificó su vinculación por hashes y certificados, el protocolo congelado, el prefijo final, los descriptores y el resumen persistido. No repitió búsquedas ni auditorías de uniones.

Campaña completada: `2026-09-15T06:19:30.092364+00:00`. Auditoría independiente: `2026-09-15T06:26:12.515323+00:00`.

[Datos y observaciones por corrida](ANALISIS_FINAL_EXPLORACION_NR12.json). [Auditoría independiente](auditoria_independiente_final.json).

| Archivo auditado | SHA-256 |
|---|---|
| [auditoria_independiente_final.json](auditoria_independiente_final.json) | `5220bc4ee2f5e122e3b4fb975122320f56152f088c19d0f9b9a44bb901427be5` |
| [protocol.json](protocol.json) | `d88a338fd9d7e028886d32fa640d2462786ff341910627dc4a402c139819859f` |
| [protocol_digest.json](protocol_digest.json) | `9167b6021bf389bd9cc261907d81d8c8957b66c4e543acf99e92b0ccf6bf4056` |
| [results.jsonl](results.jsonl) | `1dcccc9c1603a97c8a364e2a0be8d6a915ebe8cd01a9eb8d83191cf0cf616cde` |
| [state.json](state.json) | `8a4101e83138048f4757dcb6e2451040cd4222f855474efb04458e2222b2c899` |
| [summary.json](summary.json) | `a41fc87c87e078848de41ef4a1d5b460802d62d3822d615753ea6f33d5a61c98` |
| [selection.json](selection.json) | `a0d39c218cc1c7231a3a3799219f8697b442925b6ac126975e5822cd419af6d0` |
| [audit_final.json](audit_final.json) | `1cd63959f90c8c661e7be2976c9fcbd4a2483c38db7fbbe8634fd0ef57d5ac0d` |

Script de análisis SHA-256: `5902ee9dba3d50d2d12afcbc085bdc98b8c419a3db4aa8ed731ea2f15129563c`.
