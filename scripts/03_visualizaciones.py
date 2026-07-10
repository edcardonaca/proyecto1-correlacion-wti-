"""
PROYECTO 1: Análisis de Correlación - Commodities Energéticos vs. Mercados de Capitales
========================================================================================
Script 03 - Visualizaciones con matplotlib y seaborn
Genera 4 gráficos exportados en /outputs/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

DATA_PATH   = os.path.join(os.path.dirname(__file__), "..", "data")
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs")

# ─── Estilo global ─────────────────────────────────────────────────────────────

plt.rcParams.update({
    "font.family":      "sans-serif",
    "font.size":        11,
    "axes.spines.top":  False,
    "axes.spines.right":False,
    "axes.grid":        True,
    "grid.alpha":       0.3,
    "figure.dpi":       150,
})

PURPLE = "#534AB7"
LIGHT_PURPLE = "#AFA9EC"
GRAY   = "#B4B2A9"


# ─── Gráfico 1: Barras de correlación vs WTI ──────────────────────────────────

def plot_barras_correlacion():
    df = pd.read_csv(os.path.join(OUTPUT_PATH, "correlaciones_vs_wti.csv"))
    df = df.sort_values("r_Pearson", ascending=True)

    colores = [PURPLE if r >= 0.7 else LIGHT_PURPLE if r >= 0.35 else GRAY
               for r in df["r_Pearson"]]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh(df["Activo"], df["r_Pearson"], color=colores, height=0.55)

    ax.axvline(0, color="#888", linewidth=0.8, linestyle="--")
    ax.axvline(0.7, color=PURPLE, linewidth=0.6, linestyle=":", alpha=0.5)
    ax.axvline(-0.7, color=PURPLE, linewidth=0.6, linestyle=":", alpha=0.5)

    for bar, val in zip(bars, df["r_Pearson"]):
        offset = 0.02 if val >= 0 else -0.02
        ax.text(val + offset, bar.get_y() + bar.get_height()/2,
                f"r = {val:.2f}", va="center", ha="left" if val >= 0 else "right",
                fontsize=10, color="#333")

    ax.set_xlabel("Coeficiente de Pearson (r)", fontsize=11)
    ax.set_title("Correlación de Pearson: activo vs. precio WTI", fontsize=13, fontweight="bold", pad=14)
    ax.set_xlim(-0.4, 1.05)

    plt.tight_layout()
    ruta = os.path.join(OUTPUT_PATH, "01_barras_correlacion.png")
    plt.savefig(ruta, bbox_inches="tight")
    plt.close()
    print(f"✓ Guardado: {ruta}")


# ─── Gráfico 2: Heatmap de matriz de correlación ──────────────────────────────

def plot_heatmap_correlacion():
    corr = pd.read_csv(os.path.join(OUTPUT_PATH, "matriz_correlacion.csv"), index_col=0)
    corr = corr.astype(float)

    fig, ax = plt.subplots(figsize=(8, 6))

    palette = sns.diverging_palette(230, 20, as_cmap=True)
    sns.heatmap(corr, annot=True, fmt=".2f", cmap=palette,
                center=0, vmin=-1, vmax=1,
                linewidths=0.5, linecolor="white",
                annot_kws={"size": 10}, ax=ax)

    ax.set_title("Matriz de correlación de Pearson — todos los activos",
                 fontsize=13, fontweight="bold", pad=14)
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
    ax.set_yticklabels(ax.get_yticklabels(), rotation=0)

    plt.tight_layout()
    ruta = os.path.join(OUTPUT_PATH, "02_heatmap_correlacion.png")
    plt.savefig(ruta, bbox_inches="tight")
    plt.close()
    print(f"✓ Guardado: {ruta}")


# ─── Gráfico 3: Correlación rolling en el tiempo ──────────────────────────────

def plot_rolling_correlacion():
    rolling = pd.read_csv(os.path.join(OUTPUT_PATH, "correlacion_rolling_90d.csv"),
                          index_col=0, parse_dates=True)

    activos_plot = [c for c in rolling.columns if c in ("XOM", "CVX", "SP500", "DAL")]
    colores_map = {"XOM": PURPLE, "CVX": "#7F77DD", "SP500": "#5DCAA5", "DAL": "#D85A30"}

    fig, ax = plt.subplots(figsize=(11, 5))

    for activo in activos_plot:
        if activo not in rolling.columns:
            continue
        ax.plot(rolling.index, rolling[activo],
                label=activo, color=colores_map.get(activo, GRAY),
                linewidth=1.5, alpha=0.85)

    ax.axhline(0, color="#888", linewidth=0.8, linestyle="--")
    ax.axhline(0.7, color=PURPLE, linewidth=0.6, linestyle=":", alpha=0.4, label="Umbral fuerte (0.7)")
    ax.fill_between(rolling.index, -1, 1, alpha=0)

    ax.set_title("Correlación rolling 90 días vs. WTI", fontsize=13, fontweight="bold", pad=14)
    ax.set_ylabel("r de Pearson (90 días)")
    ax.set_xlabel("")
    ax.set_ylim(-0.6, 1.0)
    ax.legend(fontsize=10, framealpha=0.8)

    plt.tight_layout()
    ruta = os.path.join(OUTPUT_PATH, "03_rolling_correlacion.png")
    plt.savefig(ruta, bbox_inches="tight")
    plt.close()
    print(f"✓ Guardado: {ruta}")


# ─── Gráfico 4: Impacto en cartera ────────────────────────────────────────────

def plot_impacto_cartera():
    df = pd.read_csv(os.path.join(OUTPUT_PATH, "impacto_cartera_menos10pct.csv"))
    df = df.sort_values("Impacto_ponderado")

    colores = ["#D85A30" if v < 0 else PURPLE for v in df["Impacto_ponderado"]]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh(df["Activo"], df["Impacto_ponderado"], color=colores, height=0.55)

    for bar, val in zip(bars, df["Impacto_ponderado"]):
        offset = 0.05 if val >= 0 else -0.05
        ax.text(val + offset, bar.get_y() + bar.get_height()/2,
                f"{val:+.2f}%", va="center",
                ha="left" if val >= 0 else "right", fontsize=10)

    total = df["Impacto_ponderado"].sum()
    ax.axvline(0, color="#888", linewidth=0.8, linestyle="--")

    ax.set_title(f"Impacto estimado por activo ante −10% en WTI\n(Total cartera: {total:+.2f}%)",
                 fontsize=13, fontweight="bold", pad=14)
    ax.set_xlabel("Impacto ponderado (%)")

    plt.tight_layout()
    ruta = os.path.join(OUTPUT_PATH, "04_impacto_cartera.png")
    plt.savefig(ruta, bbox_inches="tight")
    plt.close()
    print(f"✓ Guardado: {ruta}")


# ─── Gráfico 5: Scatter WTI vs activo ─────────────────────────────────────────

def plot_scatter_wti_vs_activo(activo: str = "XOM"):
    retornos = pd.read_csv(os.path.join(DATA_PATH, "retornos_logaritmicos.csv"),
                           index_col="Fecha", parse_dates=True)
    df = retornos[["WTI", activo]].dropna()

    # Línea de regresión
    m, b, r, p, se = __import__("scipy.stats", fromlist=["linregress"]).linregress(df["WTI"], df[activo])

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(df["WTI"], df[activo], alpha=0.25, s=15, color=LIGHT_PURPLE)

    x_line = np.linspace(df["WTI"].min(), df["WTI"].max(), 100)
    ax.plot(x_line, m * x_line + b, color=PURPLE, linewidth=2,
            label=f"Regresión: β={m:.2f}, r={r:.2f}, R²={r**2:.2f}")

    ax.set_xlabel("Retorno diario WTI")
    ax.set_ylabel(f"Retorno diario {activo}")
    ax.set_title(f"Dispersión retornos: WTI vs. {activo}", fontsize=13, fontweight="bold", pad=14)
    ax.legend(fontsize=10)

    plt.tight_layout()
    ruta = os.path.join(OUTPUT_PATH, f"05_scatter_wti_{activo.lower()}.png")
    plt.savefig(ruta, bbox_inches="tight")
    plt.close()
    print(f"✓ Guardado: {ruta}")


# ─── Main ──────────────────────────────────────────────────────────────────────

def main():
    print("Generando visualizaciones...\n")
    plot_barras_correlacion()
    plot_heatmap_correlacion()
    plot_rolling_correlacion()
    plot_impacto_cartera()
    plot_scatter_wti_vs_activo("XOM")
    print("\n✅ Todas las visualizaciones generadas en /outputs/")


if __name__ == "__main__":
    main()
