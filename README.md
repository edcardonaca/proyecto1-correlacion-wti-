# Proyecto 1 — Análisis de Correlación: Commodities Energéticos vs. Cartera de Activos

> **Pregunta de negocio:** ¿En qué medida una caída del 10% en el precio del petróleo WTI impacta el valor de mercado de una cartera diversificada?

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0-lightblue?logo=pandas)
![scipy](https://img.shields.io/badge/scipy-1.11-orange)
![statsmodels](https://img.shields.io/badge/statsmodels-0.14-green)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)

---

## Resultado principal

> Una caída del **10% en el WTI** genera un impacto estimado de **−3.45%** en la cartera analizada, liderado por XOM (−0.99 pp) y CVX (−0.94 pp). El único activo con correlación fuerte es Brent (r = 0.89). Todos los coeficientes son estadísticamente significativos (p < 0.05).

---

## Dashboard Power BI

| Página | Contenido |
|---|---|
| **Resumen Ejecutivo** | KPIs globales · Barras de correlación · Segmentador por fuerza |
| **Análisis Profundo** | Tabla detallada · Heatmap cruzado · Scatter · Regresión OLS |
| **Simulador de Impacto** | Slider WTI · Impacto dinámico por activo · Correlación rolling 90d |

### 📊 Vista del Dashboard

#### Página 1 — Resumen Ejecutivo
![Resumen Ejecutivo](docs/screenshots/screenshot_p1_resumen.png)

#### Página 2 — Análisis Profundo
![Análisis Profundo](docs/screenshots/screenshot_p2_analisis.png)

#### Página 3 — Simulador de Impacto
![Simulador de Impacto](docs/screenshots/screenshot_p3_simulador.png)

---

## Estructura del proyecto

```
proyecto1_correlacion/
│
├── data/                            # Datos crudos (generados por script 01)
│   ├── precios_crudos.csv           # Precios ajustados diarios 2019–2024
│   └── retornos_logaritmicos.csv    # ln(Pt / Pt-1) por activo
│
├── notebooks/
│   └── analisis_completo.ipynb      # Notebook con análisis end-to-end
│
├── scripts/
│   ├── 01_extraccion_datos.py       # Descarga de datos vía yfinance
│   ├── 02_analisis_correlacion.py   # Pearson, rolling, OLS, impacto cartera
│   └── 03_visualizaciones.py        # Gráficos exportados a /outputs
│
├── outputs/                         # CSVs y gráficos generados (git-ignored)
│
├── powerbi/
│   ├── INSTRUCCIONES_POWERBI.md     # Guía completa del dashboard
│   └── tema_proyecto1.json          # Tema de colores para Power BI Desktop
│
├── docs/
│   └── screenshots/                 # Capturas del dashboard Power BI
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Activos analizados

| Activo | Ticker | Sector | Peso en cartera |
|---|---|---|---|
| Crudo WTI (benchmark) | CL=F | Commodity | — |
| Crudo Brent | BZ=F | Commodity | — |
| ExxonMobil | XOM | Energía integrada | 20% |
| Chevron | CVX | Energía integrada | 20% |
| Occidental Petroleum | OXY | E&P | 10% |
| S&P 500 | SPY | Mercado amplio EE.UU. | 25% |
| Vale S.A. | VALE | Minería / Materiales | 10% |
| Delta Air Lines | DAL | Aerolíneas | 15% |

**Ventana histórica:** enero 2019 – diciembre 2024 · Frecuencia diaria · Precios ajustados

---

## Resultados principales

### Correlación de Pearson vs. WTI

| Activo | r Pearson | Fuerza | Significativo | Impacto est. (−10% WTI) |
|---|---|---|---|---|
| Brent | **0.893** | Fuerte | ✅ p < 0.05 | −8.93% |
| XOM | 0.497 | Moderada | ✅ p < 0.05 | −4.97% |
| OXY | 0.493 | Moderada | ✅ p < 0.05 | −4.93% |
| CVX | 0.471 | Moderada | ✅ p < 0.05 | −4.71% |
| VALE | 0.259 | Débil | ✅ p < 0.05 | −2.59% |
| SP500 | 0.228 | Débil | ✅ p < 0.05 | −2.28% |
| DAL | 0.136 | Muy débil | ✅ p < 0.05 | −1.36% |

### Impacto ponderado en cartera ante WTI −10%

| Activo | Peso | Impacto ponderado |
|---|---|---|
| XOM | 20% | **−0.99%** |
| CVX | 20% | **−0.94%** |
| SP500 | 25% | −0.57% |
| OXY | 10% | −0.49% |
| VALE | 10% | −0.26% |
| DAL | 15% | −0.20% |
| **Total cartera** | **100%** | **−3.45%** |

### Regresión OLS (sensibilidad al WTI)

| Activo | β (beta) | R² | p-valor β |
|---|---|---|---|
| OXY | 0.596 | 24.3% | < 0.05 |
| XOM | 0.315 | 24.7% | < 0.05 |
| CVX | 0.311 | 22.2% | < 0.05 |
| VALE | 0.216 | 6.7% | < 0.05 |
| DAL | 0.123 | 1.9% | < 0.05 |
| SP500 | 0.089 | 5.2% | < 0.05 |

---

## Metodología

```
Datos raw (yfinance)
        ↓
Retornos logarítmicos   →   ln(Pt / Pt-1)
        ↓
Correlación de Pearson  →   r, p-valor por activo vs. WTI
        ↓
Correlación rolling     →   Ventana móvil de 90 días
        ↓
Regresión OLS           →   alfa, beta, R² por activo
        ↓
Simulación de impacto   →   Impacto ponderado por peso en cartera
        ↓
Dashboard Power BI      →   Simulador interactivo what-if
```

1. **Extracción** — Yahoo Finance API (`yfinance`), precios ajustados diarios
2. **Retornos logarítmicos** — `ln(Pt / Pt-1)` para estacionalizar las series temporales
3. **Correlación de Pearson** — Mide fuerza y dirección de la relación lineal con el WTI
4. **Correlación rolling (90d)** — Evalúa la estabilidad temporal del coeficiente
5. **Regresión OLS** — Cuantifica el beta (sensibilidad marginal) de cada activo
6. **Simulación what-if** — Dashboard interactivo con slider de variación WTI ±50%

---

## Instalación y ejecución

### Requisitos
- Python 3.9+
- pip

```bash
# 1. Clonar el repositorio
git clone https://github.com/edcardonaca/proyecto1-correlacion-wti-.git
cd proyecto1_correlacion

# 2. Crear entorno virtual
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar en orden
python scripts/01_extraccion_datos.py       # Descarga datos
python scripts/02_analisis_correlacion.py   # Calcula correlaciones y OLS
python scripts/03_visualizaciones.py        # Genera gráficos

# Alternativa: notebook interactivo
jupyter notebook notebooks/analisis_completo.ipynb
```

Los resultados se guardan en `/data/` y `/outputs/`.

---

## Dashboard Power BI

1. Ejecutar los 3 scripts para generar los CSV en `/data/` y `/outputs/`
2. Abrir Power BI Desktop
3. Importar los CSV como fuentes de datos
4. Importar el tema: `powerbi/tema_proyecto1.json`
5. Ver instrucciones completas de medidas DAX en `powerbi/INSTRUCCIONES_POWERBI.md`

---

## Visualizaciones generadas

| Archivo | Descripción |
|---|---|
| `01_barras_correlacion.png` | r de Pearson por activo vs. WTI |
| `02_heatmap_correlacion.png` | Matriz de calor — correlación cruzada entre todos los activos |
| `03_rolling_correlacion.png` | Evolución temporal de la correlación móvil (90 días) |
| `04_impacto_cartera.png` | Impacto ponderado por activo ante −10% WTI |
| `05_scatter_wti_xom.png` | Dispersión WTI vs. XOM con línea de regresión |

---

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10 | Análisis y procesamiento |
| pandas | Manipulación de datos |
| numpy | Cálculos numéricos |
| scipy | Correlación de Pearson y p-valores |
| statsmodels | Regresión OLS |
| matplotlib / seaborn | Visualizaciones estáticas |
| yfinance | Extracción de datos financieros |
| Power BI Desktop | Dashboard interactivo |
| DAX | Medidas calculadas y simulador |

---

## Autor

**Edwin Cardona**  
Data Analyst · Análisis financiero cuantitativo  
[LinkedIn](https://www.linkedin.com/in/edwin-cardona-982386177/) 

---

## Licencia

MIT License — libre para usar y adaptar con atribución.
