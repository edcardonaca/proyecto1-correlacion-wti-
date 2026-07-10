"""
PROYECTO 1: Análisis de Correlación - Commodities Energéticos vs. Mercados de Capitales
========================================================================================
Script 02 - Análisis de correlación de Pearson + regresión OLS
"""

import pandas as pd
import numpy as np
from scipy import stats
import statsmodels.api as sm
import os

DATA_PATH   = os.path.join(os.path.dirname(__file__), "..", "data")
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs")

# ─── Carga de datos ────────────────────────────────────────────────────────────

def cargar_retornos() -> pd.DataFrame:
    ruta = os.path.join(DATA_PATH, "retornos_logaritmicos.csv")
    df = pd.read_csv(ruta, index_col="Fecha", parse_dates=True)
    print(f"✓ Retornos cargados: {df.shape[0]} filas × {df.shape[1]} columnas")
    return df


# ─── Correlación de Pearson ────────────────────────────────────────────────────

def calcular_matriz_correlacion(retornos: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula la matriz de correlación de Pearson entre todos los activos.
    Retorna además p-values para evaluar significancia estadística.
    """
    activos = retornos.columns.tolist()
    n = len(activos)
    corr_matrix = pd.DataFrame(index=activos, columns=activos, dtype=float)
    pval_matrix = pd.DataFrame(index=activos, columns=activos, dtype=float)

    for i, a1 in enumerate(activos):
        for j, a2 in enumerate(activos):
            serie1 = retornos[a1].dropna()
            serie2 = retornos[a2].dropna()
            idx_comun = serie1.index.intersection(serie2.index)
            if len(idx_comun) < 30:
                corr_matrix.loc[a1, a2] = np.nan
                pval_matrix.loc[a1, a2] = np.nan
                continue
            r, p = stats.pearsonr(serie1[idx_comun], serie2[idx_comun])
            corr_matrix.loc[a1, a2] = round(r, 4)
            pval_matrix.loc[a1, a2] = round(p, 6)

    return corr_matrix, pval_matrix


def correlacion_vs_crudo(retornos: pd.DataFrame, benchmark: str = "WTI") -> pd.DataFrame:
    """
    Tabla de correlación de cada activo vs el benchmark (WTI o Brent).
    Incluye: r de Pearson, p-value, interpretación cualitativa.
    """
    activos = [col for col in retornos.columns if col != benchmark]
    resultados = []

    for activo in activos:
        s_wti = retornos[benchmark].dropna()
        s_act = retornos[activo].dropna()
        idx   = s_wti.index.intersection(s_act.index)

        if len(idx) < 30:
            continue

        r, p = stats.pearsonr(s_wti[idx], s_act[idx])

        # Interpretación cualitativa
        if abs(r) >= 0.7:
            fuerza = "Fuerte"
        elif abs(r) >= 0.4:
            fuerza = "Moderada"
        elif abs(r) >= 0.2:
            fuerza = "Débil"
        else:
            fuerza = "Muy débil / nula"

        direccion   = "Positiva" if r > 0 else "Negativa"
        significativo = "Sí (p<0.05)" if p < 0.05 else "No"
        impacto_10  = round(r * 10, 2)  # impacto estimado ante -10% en WTI

        resultados.append({
            "Activo":           activo,
            "r_Pearson":        round(r, 4),
            "p_value":          round(p, 6),
            "Estadísticamente significativo": significativo,
            "Fuerza":           fuerza,
            "Dirección":        direccion,
            "Impacto_est_pct_ante_menos10_WTI": impacto_10,
        })

    df_res = pd.DataFrame(resultados)
    df_res = df_res.sort_values("r_Pearson", ascending=False)
    return df_res


# ─── Correlación Rolling ───────────────────────────────────────────────────────

def correlacion_rolling(retornos: pd.DataFrame, benchmark: str = "WTI",
                         ventana: int = 90) -> pd.DataFrame:
    """
    Calcula la correlación rolling de 90 días entre WTI y cada activo.
    Útil para ver si la correlación es estable en el tiempo.
    """
    activos = [col for col in retornos.columns if col != benchmark]
    rolling_corrs = {}

    for activo in activos:
        df_pair = retornos[[benchmark, activo]].dropna()
        rolling_corrs[activo] = df_pair[activo].rolling(ventana).corr(df_pair[benchmark])

    return pd.DataFrame(rolling_corrs)


# ─── Regresión OLS ─────────────────────────────────────────────────────────────

def regresion_ols(retornos: pd.DataFrame, activo: str,
                  benchmark: str = "WTI") -> dict:
    """
    Regresión lineal simple: retorno_activo ~ beta * retorno_WTI + alfa
    Retorna alfa, beta, R², p-values.
    """
    df = retornos[[benchmark, activo]].dropna()
    X  = sm.add_constant(df[benchmark])
    y  = df[activo]

    modelo = sm.OLS(y, X).fit()

    return {
        "activo":   activo,
        "alfa":     round(modelo.params["const"], 6),
        "beta":     round(modelo.params[benchmark], 4),
        "R2":       round(modelo.rsquared, 4),
        "p_alfa":   round(modelo.pvalues["const"], 6),
        "p_beta":   round(modelo.pvalues[benchmark], 6),
        "resumen":  modelo.summary().as_text(),
    }


def impacto_cartera(correlaciones: pd.DataFrame,
                    pesos: dict, caida_crudo: float = -0.10) -> pd.DataFrame:
    """
    Estima el impacto porcentual en una cartera ponderada
    ante una variación del precio del crudo.

    pesos: dict con {activo: peso_decimal}, deben sumar 1.0
    caida_crudo: variación del benchmark (ej. -0.10 = -10%)
    """
    resultados = []
    impacto_total = 0.0

    for activo, peso in pesos.items():
        fila = correlaciones[correlaciones["Activo"] == activo]
        if fila.empty:
            continue
        r      = fila["r_Pearson"].values[0]
        impacto_activo = r * caida_crudo * 100  # en porcentaje
        impacto_ponderado = impacto_activo * peso
        impacto_total += impacto_ponderado

        resultados.append({
            "Activo":             activo,
            "Peso":               f"{peso*100:.0f}%",
            "r_Pearson":          r,
            "Impacto_activo_pct": round(impacto_activo, 2),
            "Impacto_ponderado":  round(impacto_ponderado, 2),
        })

    df_res = pd.DataFrame(resultados)
    print(f"\n  Impacto total en la cartera: {impacto_total:.2f}%")
    return df_res, round(impacto_total, 2)


# ─── Main ──────────────────────────────────────────────────────────────────────

def main():
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    retornos = cargar_retornos()

    # 1. Matriz de correlación completa
    print("\n1. Calculando matriz de correlación de Pearson...")
    corr_matrix, pval_matrix = calcular_matriz_correlacion(retornos)
    corr_matrix.to_csv(os.path.join(OUTPUT_PATH, "matriz_correlacion.csv"))
    pval_matrix.to_csv(os.path.join(OUTPUT_PATH, "matriz_pvalues.csv"))
    print("✓ Matriz guardada")

    # 2. Correlaciones vs WTI
    print("\n2. Correlaciones individuales vs WTI...")
    corr_wti = correlacion_vs_crudo(retornos, benchmark="WTI")
    corr_wti.to_csv(os.path.join(OUTPUT_PATH, "correlaciones_vs_wti.csv"), index=False)
    print(corr_wti.to_string(index=False))
    print("✓ Guardado")

    # 3. Correlación rolling
    print("\n3. Calculando correlación rolling (90 días)...")
    rolling = correlacion_rolling(retornos, benchmark="WTI", ventana=90)
    rolling.to_csv(os.path.join(OUTPUT_PATH, "correlacion_rolling_90d.csv"))
    print("✓ Guardado")

    # 4. Regresión OLS para cada activo
    print("\n4. Regresiones OLS por activo...")
    ols_resultados = []
    for activo in [c for c in retornos.columns if c not in ("WTI", "Brent")]:
        res = regresion_ols(retornos, activo, benchmark="WTI")
        ols_resultados.append({k: v for k, v in res.items() if k != "resumen"})
        print(f"   {activo}: alfa={res['alfa']}, beta={res['beta']}, R²={res['R2']}")

    pd.DataFrame(ols_resultados).to_csv(
        os.path.join(OUTPUT_PATH, "regresion_ols_resultados.csv"), index=False
    )
    print("✓ Regresiones guardadas")

    # 5. Impacto en cartera diversificada
    print("\n5. Estimando impacto ante -10% en WTI...")
    pesos_cartera = {
        "XOM":    0.20,
        "CVX":    0.20,
        "OXY":    0.10,
        "SP500":  0.25,
        "VALE":   0.10,
        "DAL":    0.15,
    }
    df_impacto, total = impacto_cartera(corr_wti, pesos_cartera, caida_crudo=-0.10)
    df_impacto.to_csv(os.path.join(OUTPUT_PATH, "impacto_cartera_menos10pct.csv"), index=False)
    print(df_impacto.to_string(index=False))
    print(f"\n✓ Impacto total estimado: {total}%")

    print("\n✅ Análisis completo. Continúa con 03_visualizaciones.py")


if __name__ == "__main__":
    main()
