# Power BI — Guía de configuración del dashboard
## Proyecto 1: Correlación Commodities vs. Mercados de Capitales

---

## Archivos CSV requeridos (generados por los scripts Python)

Importar en Power BI Desktop desde **Inicio → Obtener datos → CSV**:

| Archivo | Descripción |
|---|---|
| `outputs/correlaciones_vs_wti.csv` | Tabla principal de correlaciones |
| `outputs/matriz_correlacion.csv` | Matriz completa de correlaciones |
| `outputs/regresion_ols_resultados.csv` | Resultados de regresión (alfa, beta, R²) |
| `outputs/impacto_cartera_menos10pct.csv` | Impacto estimado por activo |
| `outputs/correlacion_rolling_90d.csv` | Correlación en el tiempo |
| `data/precios_crudos.csv` | Serie histórica de precios |
| `data/retornos_logaritmicos.csv` | Retornos diarios |

---

## Modelo de datos (relaciones)

En Power BI, ve a **Vista de modelo** y crea estas relaciones:

```
correlaciones_vs_wti [Activo]  →  impacto_cartera [Activo]   (1:1)
correlaciones_vs_wti [Activo]  →  regresion_ols   [activo]   (1:1)
```

---

## Medidas DAX (crear en tabla "Medidas")

### KPI: Impacto total en cartera
```dax
Impacto Total Cartera =
SUM(impacto_cartera_menos10pct[Impacto_ponderado])
```

### Correlación promedio (activos energéticos)
```dax
Corr Promedio Energéticas =
AVERAGEX(
    FILTER(correlaciones_vs_wti, correlaciones_vs_wti[r_Pearson] >= 0.7),
    correlaciones_vs_wti[r_Pearson]
)
```

### Número de activos con correlación fuerte (r ≥ 0.7)
```dax
Activos Correlacion Fuerte =
COUNTROWS(
    FILTER(correlaciones_vs_wti, correlaciones_vs_wti[r_Pearson] >= 0.7)
)
```

### Activo con mayor correlación
```dax
Activo Max Correlacion =
FIRSTNONBLANK(
    TOPN(1, correlaciones_vs_wti, correlaciones_vs_wti[r_Pearson], DESC)[Activo],
    1
)
```

### Color condicional para barras (columna calculada)
```dax
Color Correlacion =
IF(correlaciones_vs_wti[r_Pearson] >= 0.7, "#534AB7",
   IF(correlaciones_vs_wti[r_Pearson] >= 0.35, "#AFA9EC", "#B4B2A9"))
```

### Impacto estimado personalizado (parámetro dinámico)
```dax
Impacto con Variacion =
-- Usar con un parámetro "What-if" llamado [Variacion WTI %] (rango: -50% a +50%)
SUMX(
    impacto_cartera_menos10pct,
    impacto_cartera_menos10pct[r_Pearson] * 'Variacion WTI'[Variacion WTI Value] / 100
)
```

---

## Estructura del dashboard (3 páginas)

### Página 1: Resumen Ejecutivo
- **4 tarjetas KPI** (arriba): Activos analizados | Ventana histórica | Impacto -10% WTI | Correlación máxima
- **Gráfico de barras horizontales**: r de Pearson por activo (campo: Activo / r_Pearson)
- **Segmentador**: Filtrar por "Fuerza" (Fuerte / Moderada / Débil)

### Página 2: Análisis Profundo
- **Tabla detallada**: Todos los campos de `correlaciones_vs_wti`
  - Formato condicional en columna r_Pearson (escala de color azul)
- **Gráfico de dispersión**: r_Pearson vs. Impacto_est_pct_ante_menos10_WTI
- **Matriz de calor (mapa de árbol)**: usar `matriz_correlacion.csv`

### Página 3: Simulador de Impacto
- **Parámetro What-if** ("Variacion WTI %", entero, -50 a +50, paso 5)
- **Gráfico de barras**: Impacto ponderado por activo con el parámetro dinámico
- **Tarjeta grande**: Impacto Total con formato condicional (rojo si < 0)
- **Gráfico de líneas**: Correlación rolling desde `correlacion_rolling_90d.csv`
  - Eje X: Fecha, Eje Y: valores de correlación, Leyenda: nombre del activo

---

## Cómo crear el parámetro What-if en Power BI

1. Ir a **Modelado → Nuevo parámetro → Numérico**
2. Nombre: `Variacion WTI`
3. Tipo de dato: Número decimal
4. Mínimo: -50 | Máximo: 50 | Incremento: 5 | Valor predeterminado: -10
5. Marcar **"Agregar segmentador a esta página"**

Power BI crea automáticamente la tabla y la medida `[Variacion WTI Value]`.

---

## Formato visual recomendado

- **Fuente**: Segoe UI
- **Colores del tema**: Importar `powerbi/tema_proyecto1.json`
- **Fondo de páginas**: Blanco (#FFFFFF)
- **Bordes de tarjetas**: Gris claro (#E8E8E8), radio 8px
- **Títulos de visualizaciones**: 13px, bold, color #1A1A1A

---

## Exportar a PDF desde Power BI

1. **Archivo → Exportar → PDF**
2. Seleccionar todas las páginas
3. Guardar como `outputs/dashboard_proyecto1.pdf`
