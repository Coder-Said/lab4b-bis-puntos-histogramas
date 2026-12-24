# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico aplicadas:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# 0. Crea la carpeta figuras/ si no existe
dir.create("figuras", showWarnings = FALSE)

# ---------------------------------------------------------------------------
# 1. Carga data/ventas_express.csv e inspecciona la estructura y faltantes
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_express.csv")

cat("=== VERIFICACIÓN DE DATOS ===\n")
str(ventas)
head(ventas)
cat("Total de registros:", nrow(ventas), "\n")
cat("Valores faltantes totales:", sum(is.na(ventas)), "\n")
print(table(ventas$tienda))
print(table(ventas$tipo_dia))

stopifnot(nrow(ventas) == 120)
stopifnot(sum(is.na(ventas)) == 0)
stopifnot(all(table(ventas$tienda) == 30))

# ---------------------------------------------------------------------------
# 2. Tablas resumen por tienda, por tipo_dia y global
# ---------------------------------------------------------------------------
resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = round(mean(ventas), 1),
    mediana = round(median(ventas), 1),
    desv = round(sd(ventas), 1),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = round(mean(ventas), 1),
    mediana = round(median(ventas), 1),
    desv = round(sd(ventas), 1),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(mediana)

resumen_global <- ventas |>
  summarise(
    n = n(),
    media = round(mean(ventas), 1),
    mediana = round(median(ventas), 1),
    desv = round(sd(ventas), 1),
    minimo = min(ventas),
    maximo = max(ventas)
  )

cat("\n=== RESUMEN POR TIENDA (ordenado por mediana) ===\n")
print(resumen_tienda)
cat("\n=== RESUMEN POR TIPO DE DÍA ===\n")
print(resumen_tipo)
cat("\n=== RESUMEN GLOBAL ===\n")
print(resumen_global)

# ---------------------------------------------------------------------------
# 3. Ordena tiendas por mediana descendente y fija niveles de tipo_dia
# ---------------------------------------------------------------------------
ventas$tienda <- factor(ventas$tienda, levels = resumen_tienda$tienda)
ventas$tipo_dia <- factor(ventas$tipo_dia, levels = c("Laborable", "Fin de semana"))

# ---------------------------------------------------------------------------
# 4. Gráfico de puntos por tienda (jitter reproducible y mediana marcada)
# ---------------------------------------------------------------------------
set.seed(7)
p_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL) +
  stat_summary(fun = median, fun.min = median, fun.max = median,
               geom = "errorbar", width = 0.5, linewidth = 0.9, color = ORO) +
  labs(title = "Ventas diarias por tienda — piloto Express (30 días)",
       subtitle = "Segmento dorado: mediana por tienda (1 punto = 1 día)",
       x = "Tienda", y = "Ventas diarias (USD)") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p_tienda, "puntos_ventas_tienda")

# ---------------------------------------------------------------------------
# 5. Los mismos puntos, coloreados por tipo_dia
# ---------------------------------------------------------------------------
set.seed(7)
p_tipo <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.70) +
  scale_color_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  labs(title = "Ventas diarias por tienda y tipo de día",
       x = "Tienda", y = "Ventas diarias (USD)", color = "Tipo de día") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p_tipo, "puntos_ventas_tipo_dia")

# ---------------------------------------------------------------------------
# 6. Histogramas de 10 y 40 intervalos con los mismos límites
# ---------------------------------------------------------------------------
limites <- range(ventas$ventas)

for (b in c(10, 40)) {
  cortes <- seq(limites[1], limites[2], length.out = b + 1)
  p_hist <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(breaks = cortes, fill = AZUL, color = "white") +
    labs(title = paste("Distribución de ventas diarias con", b, "intervalos"),
         x = "Ventas diarias (USD)", y = "Días") +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()
  guardar(p_hist, paste0("hist_bins", b))
}

# ---------------------------------------------------------------------------
# 7. Histograma elegido (20 intervalos) con media y mediana
# ---------------------------------------------------------------------------
media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)
cortes20 <- seq(limites[1], limites[2], length.out = 21)

p_hist20 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(breaks = cortes20, fill = AZUL, color = "white") +
  geom_vline(xintercept = media, color = ORO, linewidth = 0.9) +
  geom_vline(xintercept = mediana, color = ORO, linetype = "dashed", linewidth = 0.9) +
  labs(title = "Distribución de ventas diarias (20 intervalos)",
       subtitle = sprintf("Línea sólida: media (%.1f USD) | Línea discontinua: mediana (%.1f USD)",
                          media, mediana),
       x = "Ventas diarias (USD)", y = "Días") +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()
guardar(p_hist20, "hist_bins20")

# ---------------------------------------------------------------------------
# 8. Histograma por tipo de día (dos paneles, mismos bins y misma escala)
# ---------------------------------------------------------------------------
medianas_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")

p_hist_tipo <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(breaks = cortes20, color = "white", show.legend = FALSE) +
  geom_vline(data = medianas_tipo, aes(xintercept = mediana),
             color = "black", linetype = "dashed", linewidth = 0.8, inherit.aes = FALSE) +
  scale_fill_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(title = "Distribución de ventas diarias por tipo de día (20 intervalos)",
       subtitle = "Línea discontinua: mediana de cada grupo (Laborable: 1,573.5 USD | Fin de semana: 2,470.5 USD)",
       x = "Ventas diarias (USD)", y = "Días") +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()
guardar(p_hist_tipo, "hist_por_tipo_dia", width = 9.2, height = 4)

# ---------------------------------------------------------------------------
# 9. Verificación final: conteos por bin, extremos y archivos generados
# ---------------------------------------------------------------------------
cat("\n=== CONTEOS POR BIN (rango 320–3,781 USD) ===\n")
for (b in c(10, 20, 40)) {
  cortes <- seq(limites[1], limites[2], length.out = b + 1)
  conteos <- hist(ventas$ventas, breaks = cortes, plot = FALSE)$counts
  cat(sprintf("%2d bins: %s (ceros=%d, máx=%d)\n",
              b, paste(conteos, collapse = ", "), sum(conteos == 0), max(conteos)))
}

cat("\n=== 3 VALORES MÁS BAJOS ===\n")
print(ventas |> arrange(ventas) |> select(fecha, dia_semana, tienda, tipo_dia, ventas, clientes) |> head(3))

cat("\n=== 3 VALORES MÁS ALTOS ===\n")
print(ventas |> arrange(desc(ventas)) |> select(fecha, dia_semana, tienda, tipo_dia, ventas, clientes) |> head(3))

cat("\n=== 3 LABORABLES MÁS ALTOS ===\n")
print(ventas |> filter(tipo_dia == "Laborable") |> arrange(desc(ventas)) |>
        select(fecha, dia_semana, tienda, tipo_dia, ventas, clientes) |> head(3))

cat("\n=== VERIFICACIÓN DE GRÁFICOS EN figuras/ ===\n")
archivos <- sort(list.files("figuras", pattern = "\\.png$"))
cat("Total de gráficos PNG:", length(archivos), "\n")
print(archivos)
stopifnot(length(archivos) == 6)

cat("\nListo: revisa los 6 gráficos en figuras/\n")
