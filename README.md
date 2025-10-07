# UA Energy Study

Proyecto para estudiar y predecir el consumo energético del campus de la
Universidad de Alicante (UA) integrando fuentes de datos públicas y privadas.

## Objetivos

1. **Ingesta y gobierno del dato**: descargar datos de la API abierta de la UA y
   de fuentes privadas (consumo eléctrico, meteorología, ocupación) hacia un data
   lake o base de datos analítica.
2. **Modelado predictivo**: entrenar modelos de forecasting y regresión con
   distintas arquitecturas (ARIMA, Prophet, LSTM, Transformers, modelos de
   gradient boosting, etc.).
3. **Analítica de negocio**: exponer los resultados mediante dashboards en Power
   BI y servicios en la nube (Azure ML, Azure Functions).

## Estructura del repositorio

Consulta `docs/project_structure.md` para un desglose detallado. La estructura
principal es la siguiente:

- `src/`: código Python reutilizable dividido por responsabilidades
  (configuración, ingestión de datos, pipelines y almacenamiento).
- `config/`: plantillas de configuración. Copia `settings.example.yaml` a
  `settings.yaml` y completa las credenciales fuera de control de versiones.
- `notebooks/`: experimentación exploratoria y análisis ad-hoc.
- `docs/`: documentación funcional y técnica.

## Primeros pasos

1. Crear un entorno virtual e instalar las dependencias:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .
   ```

2. Configurar los parámetros del proyecto copiando la plantilla:

   ```bash
   cp config/settings.example.yaml config/settings.yaml
   # Editar con credenciales reales (no subir a git)
   ```

3. Probar la ingesta de un conjunto de datos público:

   ```python
   from src.config.loader import get_settings
   from src.pipelines.ingest import run_ingestion

   settings = get_settings()
   registros = run_ingestion(settings, resource_id="<resource-id>")
   print(f"Registros almacenados: {registros}")
   ```

4. Versionar notebooks y scripts relevantes para que el resto del equipo pueda
   reproducir los experimentos.

## Integraciones futuras

- **Azure**: desplegar pipelines de ingesta en Azure Data Factory, almacenar los
  datos en Azure Data Lake Storage y entrenar modelos en Azure ML o Synapse.
- **Power BI**: publicar informes conectados a las vistas o tablas generadas por
  los pipelines de `src/`.
- **MLOps**: automatizar el entrenamiento y despliegue de modelos usando MLflow,
  DVC o GitHub Actions.

## Contribuciones

1. Crear una rama feature: `git checkout -b feature/nueva-funcionalidad`.
2. Realizar cambios y añadir tests.
3. Ejecutar linters y pruebas antes de abrir un pull request.
