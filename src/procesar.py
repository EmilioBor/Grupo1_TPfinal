
from pathlib import Path
import pandas as pd

# Rutas del proyecto dentro del contenedor Docker
# Detectar automáticamente la carpeta raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

ARCHIVO_ENTRADA = BASE_DIR / "datos" / "ventas.csv"
CARPETA_RESULTADOS = BASE_DIR / "resultados"

def main():
    print("=== PROCESAMIENTO DE VENTAS ===")

    # Crear carpeta de resultados si no existe
    CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)

    # 1. Leer los datos
    print("\n1. Leyendo archivo CSV...")
    df = pd.read_csv(ARCHIVO_ENTRADA)
    print(f"Registros originales: {len(df)}")

    # 2. Normalizar categorías
    print("\n2. Limpiando datos...")
    df["categoria"] = df["categoria"].replace({
        "Bebida": "Bebidas"
    })

    # 3. Convertir fecha y columnas numéricas
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
    df["precio_unitario"] = pd.to_numeric(
        df["precio_unitario"], errors="coerce"
    )

    # 4. Eliminar registros inválidos
    df_limpio = df.dropna(
        subset=[
            "fecha",
            "producto",
            "categoria",
            "cantidad",
            "precio_unitario"
        ]
    ).copy()

    df_limpio = df_limpio[
        (df_limpio["cantidad"] > 0) &
        (df_limpio["precio_unitario"] >= 0)
    ].copy()

    print(f"Registros después de la limpieza: {len(df_limpio)}")
    print(f"Registros eliminados: {len(df) - len(df_limpio)}")

    # 5. Calcular facturación
    print("\n3. Calculando facturación...")
    df_limpio["facturacion"] = (
        df_limpio["cantidad"] * df_limpio["precio_unitario"]
    )

    # 6. Facturación por sucursal
    resumen = (
        df_limpio.groupby("sucursal")
        .agg(
            facturacion_total=("facturacion", "sum"),
            cantidad_operaciones=("facturacion", "count")
        )
        .reset_index()
    )

    # 7. Exportar resumen CSV
    archivo_resumen = CARPETA_RESULTADOS / "resumen_sucursales.csv"
    resumen.to_csv(archivo_resumen, index=False)

    # 8. Exportar datos procesados en Parquet
    archivo_parquet = CARPETA_RESULTADOS / "datos_procesados.parquet"
    df_limpio.to_parquet(archivo_parquet, index=False)

    # 9. Exportar CSV equivalente para comparar tamaños
    archivo_csv = CARPETA_RESULTADOS / "datos_procesados.csv"
    df_limpio.to_csv(archivo_csv, index=False)

    print("\n4. Archivos generados correctamente:")
    print(f"- {archivo_resumen.name}")
    print(f"- {archivo_parquet.name}")
    print(f"- {archivo_csv.name}")

    print("\n=== PROCESAMIENTO FINALIZADO ===")


if __name__ == "__main__":
    main()
