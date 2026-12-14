# Trabajo Práctico Integrador – Infraestructura para Ciencia de Datos

## Grupo 1: Ventas por sucursal

## Integrantes: Bordignon Emilio Javier - Miranda Victoria

**Universidad Tecnológica Nacional – Facultad Regional La Plata**

---

## 1. Introducción

El presente trabajo práctico tiene como objetivo aplicar los conceptos de infraestructura para ciencia de datos mediante el procesamiento y análisis de un conjunto de datos de ventas de diferentes sucursales comerciales.

Se trabaja con un archivo CSV creado con inteligencia artificial, posee 500 registros con 6 columnas las cuales son fecha de venta, sucursales, productos, categorías, cantidades y precios unitarios.

A través de herramientas de Python, Pandas y Docker, se desarrolla un flujo de procesamiento que permite cargar, explorar, limpiar, transformar y analizar los datos, además de generar archivos de salida en formatos CSV y Parquet.

El proyecto también contempla la ejecución del procesamiento dentro de un contenedor Docker, utilizando volúmenes para garantizar la persistencia de los datos.

## 2. Objetivos

- Comprender el flujo de trabajo de un proceso de ciencia de datos.
- Identificar las funciones de CPU, memoria RAM, almacenamiento y red dentro de una infraestructura.
- Utilizar Python y Pandas para explorar, limpiar y procesar información.
- Detectar y tratar valores faltantes e inconsistencias.
- Obtener indicadores de ventas por sucursal, categoría y producto.
- Comparar los formatos de almacenamiento CSV y Parquet.
- Implementar un entorno reproducible mediante Docker.
- Comprobar la persistencia de archivos y el comportamiento ante errores controlados.

## 3. Tecnologías utilizadas

| Tecnología         | Utilización                                               |
| ------------------ | --------------------------------------------------------- |
| Python             | Lenguaje de programación utilizado para el procesamiento. |
| Pandas             | Manipulación, limpieza y análisis de datos.               |
| Matplotlib         | Visualización gráfica de los resultados.                  |
| PyArrow            | Lectura y escritura del formato Parquet.                  |
| Jupyter Notebook   | Desarrollo del análisis exploratorio.                     |
| Visual Studio Code | Entorno de desarrollo.                                    |
| Docker             | Contenerización del procesamiento.                        |
| Docker Compose     | Configuración y ejecución del contenedor.                 |

## 4. Estructura del proyecto

El proyecto se organiza en las siguientes carpetas y archivos:

```text
Grupo1_TPfinal/
│
├── datos/
│   └── ventas.csv
│
├── notebooks/
│   └── analisis.ipynb
│
├── src/
│   └── procesar.py
│
├── resultados/
│   ├── resumen_sucursales.csv
│   ├── datos_procesados.csv
│   └── datos_procesados.parquet
│
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

**Descripción de los componentes:**

- `datos/`: contiene el conjunto de datos original.
- `notebooks/`: contiene el análisis exploratorio y las operaciones de limpieza y transformación.
- `src/`: contiene el script Python encargado de ejecutar el procesamiento de forma automatizada.
- `resultados/`: almacena los archivos generados durante el procesamiento.
- `Dockerfile`: define la construcción de la imagen Docker.
- `compose.yaml`: configura el servicio, su construcción y los volúmenes.
- `requirements.txt`: especifica las dependencias necesarias.


### 5.1. Flujo de procesamiento

El proceso implementado sigue un flujo secuencial que comienza con la lectura del archivo CSV original y finaliza con la generación de los resultados procesados.


flowchart TD
    A(["Inicio del procesamiento"]) --> B["Lectura de datos<br/>ventas.csv"]
    B --> C["Exploración inicial<br/>dimensiones, tipos y estadísticas"]
    C --> D["Limpieza y validación"]
    
    D --> E["Normalización de categorías"]
    E --> F["Conversión de tipos de datos"]
    F --> G["Tratamiento de valores nulos<br/>y registros inconsistentes"]
    G --> H["Filtrado de registros inválidos"]
    
    H --> I["Cálculo de facturación<br/>cantidad × precio_unitario"]
    
    I --> J["Análisis y agrupación"]
    
    J --> K["Facturación total<br/>por sucursal"]
    J --> L["Unidades vendidas<br/>por categoría"]
    
    K --> M["Generación de resultados"]
    L --> M
    
    M --> N["Resumen de sucursales<br/>resumen_sucursales.csv"]
    M --> O["Datos procesados<br/>datos_procesados.csv"]
    M --> P["Datos procesados<br/>datos_procesados.parquet"]
    M --> Q["Gráfico de barras horizontales<br/>facturación por sucursal"]
    M --> R["Gráfico de barras horizontales<br/>unidades por categoría"]
    
    N --> S(["Fin del procesamiento"])
    O --> S
    P --> S
    Q --> S
    R --> S
    
    style A fill:#d9ead3,stroke:#38761d,color:#000
    style S fill:#d9ead3,stroke:#38761d,color:#000
    style D fill:#fff2cc,stroke:#bf9000,color:#000
    style M fill:#cfe2f3,stroke:#3d85c6,color:#000


El flujo se desarrolla en dos etapas complementarias:


El flujo de procesamiento comienza con la lectura del archivo `ventas.csv`, seguido de una etapa de exploración inicial para conocer las dimensiones, los tipos de datos y las principales características del conjunto de datos.

Posteriormente, se realiza la limpieza y validación de la información, que incluye la normalización de categorías, la conversión de tipos de datos, el tratamiento de valores faltantes y la eliminación de registros inconsistentes.

Una vez obtenidos los datos limpios, se calcula la facturación de cada operación multiplicando la cantidad vendida por el precio unitario. Luego, se realizan agrupaciones para obtener la facturación total por sucursal y las unidades vendidas por categoría.

Finalmente, el proceso genera los archivos de resultados en formatos CSV y Parquet, junto con dos gráficos de barras horizontales que permiten visualizar y comparar los resultados obtenidos.


### 5.2. Configuración de hardware propuesta

Para ejecutar el proyecto se propone una computadora con las siguientes características:

| Componente | Configuración propuesta | Justificación |
|---              |---        |---|
| CPU             | 4 núcleos (AMD Ryzen 5 3400G (AM4)) | Permite ejecutar Python, Pandas y Docker junto con otras aplicaciones del entorno de desarrollo. |
| Memoria RAM     | 8 GB como mínimo recomendado (DDR4 8GB 3200MHZ VCCIT)| Proporciona memoria suficiente para el procesamiento del dataset actual y la ejecución simultánea de VS Code y Docker Desktop. |
| Almacenamiento  | SSD con al menos 500 GB libres (Kingston) | Permite almacenar el proyecto, las dependencias, las imágenes Docker y los archivos generados. |

Esta configuración es adecuada para el volumen de datos utilizado en el trabajo, compuesto por 500 registros y 6 columnas.

Para escenarios de desarrollo más exigentes, especialmente cuando se ejecutan simultáneamente notebooks, contenedores y otras aplicaciones, sería conveniente disponer de 16 GB de RAM.

La configuración propuesta busca mantener un equilibrio entre rendimiento, disponibilidad de recursos y costo, sin incorporar hardware innecesario para el alcance actual.

### 5.3. Posibles cuellos de botella y escalabilidad

El procesamiento actual de 500 registros presenta una necesidad de recursos bajos y puede ejecutarse sin inconvenientes en una computadora personal.

Sin embargo, si el volumen de datos aumenta considerablemente, por ejemplo, al pasar de 500 registros a varios millones, pueden aparecer distintos cuellos de botella:

**1. Memoria RAM**

Pandas trabaja principalmente cargando los datos en memoria. A medida que aumenta la cantidad de registros y columnas, también aumenta el consumo de RAM.

Además, durante las operaciones de limpieza, transformación y agrupamiento pueden generarse copias temporales de los DataFrames, incrementando el consumo de memoria.

Si los datos superan la memoria disponible, el procesamiento puede volverse muy lento o incluso finalizar por falta de recursos.

**Posibles soluciones:**
- Procesar los archivos por bloques utilizando `chunksize`.
- Optimizar los tipos de datos de las columnas.
- Evitar copias innecesarias de los DataFrames.
- Incrementar la memoria RAM disponible.

**2. Procesamiento de CPU**

Operaciones como conversiones de tipos, agrupamientos (`groupby`), ordenamientos y cálculos sobre grandes cantidades de registros requieren mayor capacidad de procesamiento.

Con volúmenes elevados, estas operaciones pueden incrementar considerablemente el tiempo de ejecución.

**Posibles soluciones:**
- Optimizar las operaciones de Pandas.
- Reducir transformaciones innecesarias.
- Evaluar herramientas que permitan procesamiento paralelo o distribuido.

**3. Almacenamiento y operaciones de entrada/salida**

La lectura de archivos CSV de gran tamaño puede ser más lenta debido a que se trata de un formato de texto que requiere interpretar y convertir los valores.

Asimismo, la generación de múltiples archivos de salida puede aumentar las operaciones de escritura sobre el disco.

**Posibles soluciones:**
- Utilizar discos SSD.
- Almacenar los datos en formato Parquet.
- Procesar solamente las columnas necesarias.
- Evitar lecturas y escrituras repetitivas.

**4. Limitaciones de una arquitectura local**

Docker permite encapsular el entorno de ejecución, pero no elimina las limitaciones físicas de la computadora donde se ejecuta.

Si el volumen de datos supera la capacidad de una sola máquina, podría ser necesario utilizar herramientas de procesamiento distribuido, como Apache Spark o Dask.

En conclusión, para el escenario actual una infraestructura local resulta suficiente. Sin embargo, a medida que aumenta el volumen de información, resulta necesario optimizar el uso de memoria, CPU y almacenamiento, o evaluar una arquitectura distribuida.

### 5.4. Infraestructura local y nube

La infraestructura local permite desarrollar y probar el procesamiento utilizando los recursos disponibles en una computadora personal.

Una infraestructura en la nube permitiría disponer de recursos escalables de procesamiento y almacenamiento, facilitando el trabajo con volúmenes de datos mayores y el acceso desde diferentes entornos.

Para el alcance de este trabajo se utiliza infraestructura local, complementada con Docker para garantizar la reproducibilidad del entorno.


## 6. Unidad 2 – Procesamiento y análisis de datos

### 6.1. Dataset utilizado

Se utiliza un conjunto de datos sintético de ventas con las siguientes características:

- **Cantidad original:** 500 registros.
- **Formato:** CSV.
- **Cantidad de columnas:** 6.
- **Categorías:** 9 categorías de productos.

El conjunto de datos contiene los siguientes campos:

| Campo             | Descripción                                   |
| ----------------- | --------------------------------------------- |
| `fecha`           | Fecha de la operación, en formato YYYY-MM-DD. |
| `sucursal`        | Sucursal donde se realizó la venta.           |
| `producto`        | Nombre del producto vendido.                  |
| `categoria`       | Categoría a la que pertenece el producto.     |
| `cantidad`        | Unidades vendidas.                            |
| `precio_unitario` | Precio individual del producto.               |

### 6.2. Exploración inicial

Se utilizó Pandas para cargar el archivo y analizar su estructura mediante operaciones como:

- `head()`: visualización de los primeros registros.
- `shape`: dimensiones del conjunto de datos.
- `info()`: tipos de datos y valores no nulos.
- `describe()`: estadísticas descriptivas.
- `value_counts()`: distribución de las categorías.

### 6.3. Limpieza de datos

Se incorporaron inconsistencias deliberadas para practicar la detección y el tratamiento de datos problemáticos.

Las operaciones de limpieza incluyeron:

- Identificación de valores nulos.
- Normalización de categorías inconsistentes.
- Conversión de fechas al tipo de dato correspondiente.
- Conversión de cantidades y precios a valores numéricos.
- Eliminación de registros con fechas inválidas o campos obligatorios faltantes.
- Eliminación de registros con cantidades iguales o inferiores a cero.
- Eliminación de registros con precios negativos.

Una inconsistencia en el nombre de una categoría fue corregida mediante una normalización, evitando eliminar innecesariamente ese registro.

**Resultado de la limpieza:**

| Concepto              | Cantidad |
| --------------------- | -------: |
| Registros originales  |      500 |
| Registros conservados |      493 |
| Registros eliminados  |        7 |

Luego del proceso, los datos quedaron sin valores nulos en los campos requeridos y con cantidades y precios válidos.

### 6.4. Análisis realizado

A partir de los datos limpios se realizaron los siguientes análisis:

**Facturación por sucursal**

Se calculó la facturación total de cada sucursal mediante la suma del producto entre cantidad y precio unitario.

**Unidades vendidas por categoría**

Se agruparon los registros por categoría y se calculó la cantidad total de unidades vendidas.

**Top 5 de productos**

Se calculó la facturación acumulada por producto y se identificaron los cinco productos con mayor facturación.

### 6.5. Visualización

Se utilizaron gráficos de barras para representar:

- La facturación total por sucursal.
- La cantidad de unidades vendidas por categoría.

Estas visualizaciones permiten identificar diferencias de desempeño entre sucursales y observar qué categorías concentran mayores volúmenes de ventas.

### 6.6. Exportación y comparación de formatos

Se generaron los siguientes archivos:

- `resumen_sucursales.csv`: resumen de facturación y operaciones por sucursal.
- `datos_procesados.csv`: conjunto de datos limpio en formato CSV.
- `datos_procesados.parquet`: conjunto de datos limpio en formato Parquet.

Se comparó el tamaño de los archivos CSV y Parquet para observar las diferencias de almacenamiento.

Parquet es un formato columnar que permite almacenar datos de manera eficiente y resulta especialmente útil en procesos analíticos sobre grandes volúmenes de información.

## 7. Unidad 3 – Contenerización con Docker

### 7.1. Construcción de la imagen

Se creó un `Dockerfile` utilizando como imagen base `python:3.12-slim`.

La configuración establece `/app` como directorio de trabajo, instala las dependencias declaradas en `requirements.txt`, copia el código fuente y define el comando que ejecuta el procesamiento.

### 7.2. Dependencias

El archivo `requirements.txt` contiene:

```text
pandas
pyarrow
matplotlib
```

Estas bibliotecas permiten realizar las operaciones de procesamiento y exportación de datos.

### 7.3. Configuración de Docker Compose

Se utilizó Docker Compose para definir el servicio encargado de ejecutar el procesamiento.

El archivo `compose.yaml` contiene:

```yaml
services:
  procesador:
    build: .
    container_name: tp_ventas
    volumes:
      - ./datos:/app/datos
      - ./resultados:/app/resultados
```

Se configuraron dos volúmenes:

- `./datos:/app/datos`: permite que el contenedor acceda al archivo CSV original.
- `./resultados:/app/resultados`: permite que los archivos generados dentro del contenedor queden almacenados en la computadora local.

Esta configuración utiliza bind mounts y permite mantener los datos fuera del ciclo de vida del contenedor.

### 7.4. Construcción y ejecución

Para construir la imagen y ejecutar el procesamiento se utiliza:

```powershell
docker compose up --build
```

Este comando construye la imagen si es necesario, crea el contenedor e inicia automáticamente el script `procesar.py`.

### 7.5. Verificación del contenedor

Se utilizaron los siguientes comandos:

Consultar el estado de los contenedores:

```powershell
docker compose ps -a
```

Consultar los registros de ejecución:

```powershell
docker compose logs procesador
```

Ejecutar nuevamente el procesamiento:

```powershell
docker compose run --build --rm procesador
```

### 7.6. Prueba de persistencia

Se realizó una prueba para comprobar que los archivos generados por el procesamiento permanecen disponibles en el sistema host incluso después de eliminar el contenedor Docker.

Para ello se siguió el siguiente procedimiento:

1. Se ejecutó el procesamiento mediante `docker compose up --build`.
2. Se verificó que el contenedor finalizara correctamente.
3. Se ejecutó `docker compose down` para eliminar el contenedor.
4. Se comprobó que el servicio ya no apareciera mediante `docker compose ps -a`.
5. Se verificó el contenido de la carpeta local `resultados/`.

Los archivos `resumen_sucursales.csv`, `datos_procesados.csv` y `datos_procesados.parquet` continuaron disponibles en el sistema host luego de eliminar el contenedor.

Esta prueba demuestra que los datos generados no dependen del ciclo de vida del contenedor, ya que se almacenan en una carpeta del sistema host conectada mediante un bind mount.

Por lo tanto, la eliminación del contenedor no implica la pérdida de los resultados del procesamiento.

### 7.7. Prueba de fallo controlado

Se realizó una prueba simulando la ausencia del archivo de entrada.

Para ello se renombró temporalmente `ventas.csv` y se ejecutó nuevamente el procesamiento.

El programa generó un error `FileNotFoundError`, ya que no pudo encontrar el archivo esperado.

Posteriormente se restauró el nombre original del archivo y se volvió a ejecutar el contenedor.

El procesamiento finalizó correctamente, demostrando la identificación y corrección del problema.

### 7.8. Evidencias de las pruebas realizadas

A continuación se presentan las evidencias de las pruebas ejecutadas durante la implementación de Docker.

**Ejecución correcta del procesamiento:**

![Ejecución Docker](evidencias/docker_ejecucion.png)

**Comprobación de persistencia después de eliminar el contenedor:**

![Persistencia Docker](evidencias/docker_persistencia.png)

**Prueba de fallo controlado:**

![Error controlado Docker](evidencias/docker_error_controlado.png)

## 8. Conclusiones

A través del desarrollo de este trabajo se logró implementar un flujo completo de procesamiento y análisis de datos utilizando herramientas del ecosistema Python.

Se trabajó con la exploración y limpieza de un conjunto de datos, la detección de inconsistencias y la generación de indicadores que permiten obtener información relevante sobre las ventas por sucursal, categoría y producto.

También se compararon los formatos CSV y Parquet, comprendiendo las ventajas que ofrece el almacenamiento columnar para determinados escenarios de análisis.

Finalmente, la incorporación de Docker permitió encapsular el entorno de ejecución, facilitando la reproducibilidad del procesamiento y reduciendo la dependencia de las configuraciones particulares de cada computadora.

Las pruebas de persistencia y de fallo controlado permitieron verificar el funcionamiento de los volúmenes y el comportamiento del sistema ante situaciones de error.

En conclusión, el trabajo permitió integrar conceptos de infraestructura, programación y análisis de datos en una solución funcional, reproducible y preparada para futuras ampliaciones.
