"""
PROYECTO 1: Análisis de Correlación - Commodities Energéticos vs. Mercados de Capitales
========================================================================================
Script 01 - Extracción y descarga de datos históricos vía yfinance
"""

import yfinance as yf
import pandas as pd
import os

# ─── Configuración ─────────────────────────────────────────────────────────────

TICKERS = {
    "WTI":    "CL=F",       # Crudo WTI (Futures)
    "Brent":  "BZ=F",       # Crudo Brent (Futures)
    "XOM":    "XOM",        # ExxonMobil
    "CVX":    "CVX",        # Chevron
    "OXY":    "OXY",        # Occidental Petroleum
    "SP500":  "SPY",        # S&P 500 ETF
    "VALE":   "VALE",       # Vale S.A. (minería/materiales)
    "DAL":    "DAL",        # Delta Air Lines
}

FECHA_INICIO = "2019-01-01"
FECHA_FIN    = "2024-12-31"
OUTPUT_PATH  = os.path.join(os.path.dirname(__file__), "..", "data")

# ─── Descarga ──────────────────────────────────────────────────────────────────

def descargar_datos(tickers: dict, inicio: str, fin: str) -> pd.DataFrame:
    """
    Descarga precios de cierre ajustados. 
    Versión compatible con MultiIndex de yfinance.
    """
    print(f"Descargando {len(tickers)} activos desde {inicio} hasta {fin}...")
    
    df_final = pd.DataFrame()

    for nombre, ticker in tickers.items():
        print(f"  → {nombre} ({ticker})")
        # Descargamos los datos
        raw = yf.download(ticker, start=inicio, end=fin, auto_adjust=True, progress=False)
        
        if raw.empty:
            print(f"     ⚠ Sin datos para {ticker}")
            continue

        # TRUCO: Extraemos solo la columna 'Close' sin importar el nivel
        if isinstance(raw.columns, pd.MultiIndex):
            # Si hay MultiIndex, tomamos el primer nivel que sea 'Close'
            serie = raw.xs('Close', axis=1, level=0)
        else:
            serie = raw['Close']
            
        # Limpiamos la serie para que sea solo una columna de números
        serie = serie.squeeze() 
        df_final[nombre] = serie

    if df_final.empty:
        raise ValueError("No se pudo descargar ningún dato. Revisa tu conexión a internet.")

    df_final.index.name = "Fecha"
    df_final = df_final.dropna(how="all")

    print(f"\n✓ Datos descargados: {df_final.shape[0]} filas × {df_final.shape[1]} columnas")
    return df_final

    print(f"\n✓ Datos descargados: {df.shape[0]} filas × {df.shape[1]} columnas")
    return df


def calcular_retornos(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula retornos logarítmicos diarios: ln(P_t / P_{t-1})
    """
    retornos = df.apply(lambda x: (x / x.shift(1)).apply(lambda v: __import__('math').log(v) if v and v > 0 else None))
    retornos = retornos.dropna(how="all")
    return retornos


def main():
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    # 1. Precios de cierre
    precios = descargar_datos(TICKERS, FECHA_INICIO, FECHA_FIN)
    ruta_precios = os.path.join(OUTPUT_PATH, "precios_crudos.csv")
    precios.to_csv(ruta_precios)
    print(f"\n✓ Precios guardados en: {ruta_precios}")

    # 2. Retornos logarítmicos
    retornos = calcular_retornos(precios)
    ruta_retornos = os.path.join(OUTPUT_PATH, "retornos_logaritmicos.csv")
    retornos.to_csv(ruta_retornos)
    print(f"✓ Retornos guardados en: {ruta_retornos}")

    print("\n¡Extracción completa! Continúa con 02_analisis_correlacion.py")


if __name__ == "__main__":
    main()
