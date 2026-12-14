from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Backend sin interfaz gráfica, compatible con Docker
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd

# Rutas del proyecto: funcionan tanto localmente como dentro de Docker.
BASE_DIR = Path(__file__).resolve().parent.parent
ARCHIVO_ENTRADA = BASE_DIR / "datos" / "ventas.csv"
CARPETA_RESULTADOS = BASE_DIR / "resultados"


def generar_grafico_facturacion_sucursales(resumen: pd.DataFrame) -> Path:
    """Genera el gráfico horizontal de facturación por sucursal."""
    df_suc = resumen.sort_values("facturacion_total", ascending=True).copy()
    max_val = df_suc["facturacion_total"].max()
    colores = [
        "#1D4ED8" if valor == max_val else "#CBD5E1"
        for valor in df_suc["facturacion_total"]
    ]

    fig, ax = plt.subplots(figsize=(10, 5), dpi=120)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    barras = ax.barh(
        df_suc["sucursal"],
        df_suc["facturacion_total"],
        color=colores,
        height=0.58,
        edgecolor="none",
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#94A3B8")
    ax.spines["bottom"].set_color("#94A3B8")
    ax.xaxis.grid(True, linestyle="--", alpha=0.35, color="#94A3B8")
    ax.set_axisbelow(True)
    ax.xaxis.set_major_formatter(
        mticker.FuncFormatter(lambda x, _: f"${x:,.0f}".replace(",", "."))
    )
    ax.tick_params(axis="y", labelsize=10.5, colors="#0F172A", length=0)
    ax.tick_params(axis="x", labelsize=9.5, colors="#475569")
    ax.set_xlim(0, max_val * 1.18 if max_val > 0 else 1)

    for barra, (_, fila) in zip(barras, df_suc.iterrows()):
        es_lider = fila["facturacion_total"] == max_val
        etiqueta = f"${fila['facturacion_total']:,.0f}".replace(",", ".")
        ax.text(
            barra.get_width() + (max_val * 0.015 if max_val > 0 else 0.01),
            barra.get_y() + barra.get_height() / 2,
            etiqueta,
            va="center",
            ha="left",
            fontsize=9.5,
            fontweight="bold" if es_lider else "normal",
            color="#0F172A" if es_lider else "#475569",
        )

    ax.set_title(
        "Facturación total por sucursal",
        loc="left",
        fontsize=13,
        fontweight="bold",
        color="#0F172A",
        pad=12,
    )
    ax.set_xlabel("Facturación acumulada ($)", fontsize=10, color="#475569", labelpad=8)
    fig.tight_layout()

    destino = CARPETA_RESULTADOS / "facturacion_sucursales.png"
    fig.savefig(destino, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return destino


def generar_grafico_unidades_categoria(unidades_categoria: pd.DataFrame) -> Path:
    """Genera el gráfico horizontal de unidades vendidas por categoría."""
    df_cat = unidades_categoria.sort_values("unidades_vendidas", ascending=True).copy()
    max_unid = df_cat["unidades_vendidas"].max()
    colores = [
        "#0F766E" if unidades == max_unid else "#CBD5E1"
        for unidades in df_cat["unidades_vendidas"]
    ]

    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=120)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    barras = ax.barh(
        df_cat["categoria"],
        df_cat["unidades_vendidas"],
        color=colores, height=0.62,
        edgecolor="none",
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#94A3B8")
    ax.spines["bottom"].set_color("#94A3B8")
    ax.xaxis.grid(True, linestyle="--", alpha=0.35, color="#94A3B8")
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", labelsize=10.5, colors="#0F172A", length=0)
    ax.tick_params(axis="x", labelsize=9.5, colors="#475569")
    ax.set_xlim(0, max_unid * 1.15 if max_unid > 0 else 1)

    for barra, (_, fila) in zip(barras, df_cat.iterrows()):
        es_lider = fila["unidades_vendidas"] == max_unid
        ax.text(
            barra.get_width() + (max_unid * 0.015 if max_unid > 0 else 0.01),
            barra.get_y() + barra.get_height() / 2,
            f"{int(fila['unidades_vendidas']):,}".replace(",", "."),
            va="center",
            ha="left",
            fontsize=9.5,
            fontweight="bold" if es_lider else "normal",
            color="#0F172A" if es_lider else "#475569",
        )

    ax.set_title(
        "Unidades vendidas por categoría",
        loc="left",
        fontsize=13,
        fontweight="bold",
        color="#0F172A",
        pad=12,
    )
    ax.set_xlabel("Unidades vendidas", fontsize=10, color="#475569", labelpad=8)
    fig.tight_layout()

    destino = CARPETA_RESULTADOS / "unidades_categoria.png"
    fig.savefig(destino, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return destino


def main():
    print("=== PROCESAMIENTO DE VENTAS ===")

    CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)

    # 1. Leer los datos originales.
    print("\n1. Leyendo archivo CSV...")
    df = pd.read_csv(ARCHIVO_ENTRADA)
    print(f"Registros originales: {len(df)}")

    # 2. Normalizar categorías y convertir los tipos de datos.
    print("\n2. Limpiando datos...")
    df["categoria"] = df["categoria"].replace({"Bebida": "Bebidas"})
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
    df["precio_unitario"] = pd.to_numeric(df["precio_unitario"], errors="coerce")

    # 3. Eliminar filas con campos obligatorios inválidos o valores no permitidos.
    df_limpio = df.dropna(
        subset=["fecha", "sucursal", "producto", "categoria", "cantidad", "precio_unitario"]
    ).copy()
    df_limpio = df_limpio[
        (df_limpio["cantidad"] > 0) & (df_limpio["precio_unitario"] >= 0)
    ].copy()

    print(f"Registros después de la limpieza: {len(df_limpio)}")
    print(f"Registros eliminados: {len(df) - len(df_limpio)}")

    # 4. Calcular la facturación de cada registro.
    print("\n3. Calculando facturación...")
    df_limpio["facturacion"] = df_limpio["cantidad"] * df_limpio["precio_unitario"]

    # 5. Resumir facturación y cantidad de operaciones por sucursal.
    resumen = (
        df_limpio.groupby("sucursal")
        .agg(
            facturacion_total=("facturacion", "sum"),
            cantidad_operaciones=("facturacion", "count"),
        )
        .reset_index()
    )
    archivo_resumen = CARPETA_RESULTADOS / "resumen_sucursales.csv"
    resumen.to_csv(archivo_resumen, index=False)

    # 6. Calcular las unidades vendidas por categoría.
    unidades_categoria = (
        df_limpio.groupby("categoria")["cantidad"]
        .sum()
        .reset_index(name="unidades_vendidas")
    )

    # 7. Generar los dos gráficos horizontales de la notebook y guardarlos.
    print("\n4. Generando gráficos...")
    grafico_sucursales = generar_grafico_facturacion_sucursales(resumen)
    grafico_categorias = generar_grafico_unidades_categoria(unidades_categoria)

    # 8. Exportar los datos limpios en CSV y Parquet.
    archivo_parquet = CARPETA_RESULTADOS / "datos_procesados.parquet"
    archivo_csv = CARPETA_RESULTADOS / "datos_procesados.csv"
    df_limpio.to_parquet(archivo_parquet, index=False)
    df_limpio.to_csv(archivo_csv, index=False)

    print("\n5. Archivos generados correctamente:")
    for archivo in [archivo_resumen, archivo_csv, archivo_parquet, grafico_sucursales, grafico_categorias]:
        print(f"- {archivo.name}")

    print("\n=== PROCESAMIENTO FINALIZADO ===")


if __name__ == "__main__":
    main()
