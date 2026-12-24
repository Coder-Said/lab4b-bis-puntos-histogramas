# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 24/12/2026

## Resumen ejecutivo

Durante los 30 días del piloto Express (120 observaciones en 4 tiendas), las ventas diarias registran una media de **1,868.3 USD** y una mediana de **1,731.5 USD**, con una distribución general aparentemente bimodal que en realidad resulta de mezclar dos regímenes operativos distintos. Los fines de semana concentran ventas sustancialmente más altas (mediana **2,470.5 USD**) que los días laborables (mediana **1,573.5 USD**), una brecha de **+897.0 USD** (+57.0%) que se repite en las cuatro tiendas. Además, se identifican jornadas atípicas relevantes —como la caída a **320 USD** en El Batán y los picos de **3,377 USD** y **3,781 USD** en Samborondón— que distorsionan los promedios. Antes de escalar el formato, gerencia debe planificar metas, personal e inventarios diferenciando laborables de fines de semana (usando la mediana como referencia) y auditar tanto la interrupción en El Batán como los factores detrás de los picos comerciales.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 (período 24/10/2026 – 22/11/2026) |
| Tiendas | 4 (Samborondón, Cumbayá, El Inca, El Batán) |
| Días por tienda | 30 (20 laborables y 10 de fin de semana por tienda) |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

La verificación cierra de forma exacta: **4 tiendas × 30 días = 120 registros**, distribuidos en **80 días laborables + 40 días de fin de semana = 120**, sin valores faltantes en ninguna columna. Que las cuatro tiendas cubran exactamente el mismo período calendario y la misma proporción entre días laborables y fines de semana (20/10) permite realizar comparaciones justas entre locales, sin sesgos por diferencias de cobertura o estacionalidad semanal.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2,115.3 | 1,858.0 | 547.5 | 1,566 | 3,781 |
| Cumbayá | 30 | 1,999.3 | 1,780.0 | 456.5 | 1,445 | 2,738 |
| El Inca | 30 | 1,789.0 | 1,589.5 | 440.4 | 1,274 | 2,558 |
| El Batán | 30 | 1,569.7 | 1,482.0 | 503.4 | 320 | 2,472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1,583.1 | 1,573.5 | 242.7 | 1,025 | 2,534 |
| Fin de semana | 40 | 2,438.8 | 2,470.5 | 473.3 | 320 | 3,781 |
| **Todos** | **120** | **1,868.3** | **1,731.5** | **525.9** | **320** | **3,781** |

**Samborondón** presenta la mediana más alta (**1,858.0 USD**), superando en **376.0 USD** a El Batán (1,482.0 USD), seguida de Cumbayá (1,780.0 USD) y El Inca (1,589.5 USD). Al segmentar por tipo de día, las medianas se separan en **897.0 USD** (2,470.5 USD en fin de semana frente a 1,573.5 USD en laborable, un **+57.0%** adicional). La **mediana** es más estable frente a los días atípicos: en fines de semana el valor extremo de 320 USD arrastra la media (2,438.8 USD) 31.7 USD por debajo de la mediana (2,470.5 USD), mientras que en el total los picos altos desplazan la media (1,868.3 USD) 136.8 USD por encima de la mediana (1,731.5 USD).

## 3. Gráfico de puntos

### Ventas diarias por tienda

![Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

De un vistazo se observa el ordenamiento descendente por mediana —desde Samborondón (**1,858.0 USD**) hasta El Batán (**1,482.0 USD**)— y que ninguna tienda forma una nube única, sino **dos franjas verticales bien diferenciadas**. La mayoría de las observaciones se concentra en una banda inferior más densa (~1,100–1,950 USD) y en una banda superior más elevada (~2,100–2,750 USD). Además, sobresalen tres valores claramente despegados del resto: los dos picos superiores de Samborondón (**3,781 USD** y **3,377 USD**) y la caída aislada de El Batán en **320 USD**.

### Ventas diarias por tienda y tipo de día

![Ventas diarias por tienda y tipo de día](figuras/puntos_ventas_tipo_dia.png)

Al colorear cada observación según `tipo_dia` (azul para laborables y dorado para fines de semana), la separación vertical se explica de inmediato en las cuatro tiendas: los días **laborables** se agrupan con baja dispersión entre **1,025 y 1,965 USD** (mediana 1,573.5 USD), mientras que los **fines de semana** se concentran casi todos entre **2,000 y 2,740 USD** (mediana 2,470.5 USD). Esta vista también delata dos casos que rompen el patrón de su grupo: un día **laborable** de Cumbayá en **2,534 USD** ubicado en medio de la nube de fines de semana, y un día de **fin de semana** de El Batán en **320 USD**, muy por debajo incluso del menor día laborable.

**Reglas aplicadas:** un punto por observación (120 días-tienda) · jitter horizontal pequeño y reproducible (`width = 0.16`, semilla `7`) · transparencia (`alpha = 0.65`) · tiendas ordenadas por mediana descendente · mediana marcada por tienda · títulos descriptivos y ejes con unidades (`USD`).

## 4. Histogramas y elección de intervalos

Los tres histogramas se construyen sobre el mismo rango de datos (`320` a `3,781 USD`, amplitud total `3,461 USD`) y con el mismo límite horizontal (`0–4,000 USD`) para garantizar comparabilidad directa.

![Distribución de ventas diarias con 10 intervalos](figuras/hist_bins10.png)

![Distribución de ventas diarias con 20 intervalos](figuras/hist_bins20.png)

![Distribución de ventas diarias con 40 intervalos](figuras/hist_bins40.png)

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Ancho de **346.1 USD**. Conteos: `[1, 0, 16, 42, 23, 11, 25, 0, 1, 1]`. Deja intuir dos concentraciones principales (42 y 25 días) y los valores extremos en las colas. | Demasiado grueso: concentra 42 días en una sola barra y aplasta el valle intermedio entre laborables y fines de semana, ocultando la transición real entre grupos. |
| 20 | Ancho de **173.1 USD**. Conteos: `[1, 0, 0, 0, 4, 12, 16, 26, 13, 10, 4, 7, 15, 10, 0, 0, 0, 1, 0, 1]`. Muestra con claridad dos modas (**26 días** en ~1,531–1,704 USD y **15 días** en ~2,397–2,570 USD), un valle definido (**4 días** en ~2,051–2,224 USD) y los extremos aislados por intervalos vacíos. | Ninguno relevante para *n* = 120: los 7 intervalos vacíos corresponden a brechas reales hacia los valores atípicos y no a fragmentación artificial. |
| 40 | Ancho de **86.5 USD**. Conteos: `[1, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 9, 1, 15, 13, 13, 9, 4, 8, 2, 2, 2, 3, 4, 9, 6, 5, 5, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]`. Detalla variaciones muy pequeñas y separa por completo los extremos. | Excesivamente fragmentado: genera **17 intervalos vacíos** y dientes de sierra por muestreo en el cuerpo central (p. ej., cae de 9 a **1** y salta a **15**, o baja de 9 a 4 y vuelve a 8), dificultando leer la forma general. |

**Bins elegidos:** **20** · **Justificación con conteos:** con *n* = 120 observaciones, 20 intervalos de ~173.1 USD producen frecuencias suaves en la zona central (`4, 12, 16, 26, 13, 10, 4, 7, 15, 10`) que distinguen sin ruido las dos modas y el valle que las separa, a la vez que aíslan el mínimo extremo (`1, 0, 0, 0`) y los dos máximos (`0, 0, 0, 1, 0, 1`), evitando tanto la sobre-agrupación de 10 bins (barra de 42 días) como la fragmentación errática de 40 bins (17 ceros y saltos 9 → 1 → 15).

En el histograma de 20 intervalos, la **media** se ubica en **1,868.3 USD** (línea sólida) y la **mediana** en **1,731.5 USD** (línea discontinua), con una diferencia de **+136.8 USD**. Se separan porque la distribución global presenta asimetría positiva: dos tercios de los registros son días laborables (80 de 120, centrados en 1,573.5 USD), lo que ancla la mediana en la primera moda, mientras que los fines de semana (~2,470.5 USD) y los picos de 3,377 y 3,781 USD jalan la media hacia la derecha (más de lo que logra bajarla el único mínimo de 320 USD). En consecuencia, la media cae cerca del valle entre ambos grupos y no representa bien a ningún día típico.

## 5. Histograma por tipo de día

![Distribución de ventas diarias por tipo de día](figuras/hist_por_tipo_dia.png)

Al desagregar la distribución en dos paneles con los mismos 20 intervalos y la misma escala (`0–4,000 USD` en X y `0–30 días` en Y), cada grupo se muestra **claramente unimodal y mucho más concentrado**. Los días **laborables** (*n* = 80) forman un bloque compacto alrededor de su mediana de **1,573.5 USD** (desv. est. **242.7 USD**, casi todos entre 1,025 y 1,965 USD, con un solo registro aislado en 2,534 USD), mientras que los **fines de semana** (*n* = 40) se agrupan en torno a **2,470.5 USD** (principalmente entre 2,000 y 2,740 USD, más los valores extremos de 320, 3,377 y 3,781 USD). Esto confirma que la **bimodalidad del histograma general no es una propiedad intrínseca de los días**, sino el resultado de mezclar dos subpoblaciones desplazadas casi 900 USD entre sí.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 2026-11-15 | Dom | El Batán (Cuenca) | Fin de semana | 320 | **Mínimo global y de fin de semana** (solo 8 clientes, pero ticket promedio normal de 40.0 USD). Apunta a un cierre parcial por corte eléctrico, mantenimiento o falla del sistema POS durante casi toda la jornada, más que a un error de precios. |
| 2026-11-21 | Sáb | Samborondón (Guayaquil) | Fin de semana | 3,781 | **Máximo global** (103 clientes; ticket promedio 36.7 USD). Sábado previo a la semana de Black Friday; consistente con una promoción agresiva de fin de mes o un evento comercial de alta afluencia en la zona. |
| 2026-11-01 | Dom | Samborondón (Guayaquil) | Fin de semana | 3,377 | **Segundo máximo global** (94 clientes; ticket promedio 35.9 USD). Coincide con el feriado largo nacional en Ecuador (Día de los Difuntos e Independencia de Cuenca, 1–3 de noviembre), con mayor tráfico familiar y de compras. |
| 2026-11-06 | Vie | Cumbayá (Quito) | Laborable | 2,534 | **Laborable más alto** (62 clientes; ticket promedio 40.9 USD). Viernes posterior al feriado; explicable por una activación promocional, aniversario de la tienda, compra corporativa o registro acumulado de ventas. |

El caso del viernes **06/11/2026 en Cumbayá (2,534 USD)** demuestra por qué un valor puede parecer normal en el conjunto global y ser atípico dentro de su grupo: en la distribución total de 120 días cae en pleno rango habitual de los fines de semana (mediana 2,470.5 USD; límites globales de Tukey: 315–3,517 USD) y pasa inadvertido dentro de la segunda moda. Sin embargo, al aislar los días **laborables** (mediana 1,573.5 USD, segundo valor más alto 1,965 USD y límite superior de Tukey de 2,169.6 USD), ese registro supera en **+960.5 USD** la mediana de su grupo y en **+569 USD** al siguiente mejor día laborable, revelándose como una anomalía clara.

## 7. Interpretación para gerencia

Las ventas diarias del piloto Express siguen un patrón estable de **dos regímenes operativos claramente diferenciados**: días laborables centrados en **1,573.5 USD** (desv. est. 242.7 USD) y fines de semana en **2,470.5 USD** (+57.0%), con un desempeño liderado por Samborondón (mediana 1,858.0 USD) y Cumbayá (1,780.0 USD) por encima de El Inca (1,589.5 USD) y El Batán (1,482.0 USD). Cuatro jornadas se salen del patrón esperado: la caída severa de El Batán el domingo 15/11 (**320 USD**), los picos de Samborondón el domingo 01/11 (**3,377 USD**, feriado) y sábado 21/11 (**3,781 USD**), y el viernes atípico de Cumbayá el 06/11 (**2,534 USD**). Antes de escalar el formato, gerencia debe diseñar presupuestos, dotación de personal y reposición de inventario separando laborables de fines de semana (tomando la mediana como métrica base), auditar el incidente de continuidad operativa en El Batán y documentar los detonantes de los picos en Samborondón y Cumbayá para replicar campañas exitosas y priorizar ubicaciones de perfil similar.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran **una observación por día**, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.
