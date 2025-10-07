# Estructura propuesta del proyecto

El objetivo del repositorio es facilitar la ingesta, modelado y despliegue de
modelos de predicción del consumo eléctrico del campus de la Universidad de
Alicante (UA). La estructura propuesta permite crecer hacia escenarios más
complejos (Azure Data Lake, Synapse, Power BI, etc.) sin perder simplicidad en
la fase inicial de prototipado.

## Árbol de directorios

```
UA_Energy_Study/
├── config/                # Ficheros de configuración versionados (sin credenciales)
├── docs/                  # Documentación funcional y técnica
├── notebooks/             # Exploración de datos y experimentos ad-hoc
├── src/                   # Código fuente de librería reutilizable
│   ├── config/            # Carga y validación de configuración
│   ├── data_sources/      # Clientes para APIs, ficheros y otros orígenes
│   ├── pipelines/         # Orquestación de tareas (ingesta, features, scoring)
│   └── storage/           # Abstracciones de almacenamiento (SQL, data lake)
├── tests/                 # Tests automatizados (unitarios e integración)
├── .gitignore             # Exclusiones de control de versiones
├── pyproject.toml         # Dependencias y metadatos del proyecto Python
└── README.md              # Guía rápida del repositorio
```

## Roadmap de implementación

1. **Ingesta de datos**
   - Configurar credenciales de la API pública y privada de la UA.
   - Desarrollar conectores en `src/data_sources/` que permitan descargar datos
     históricos y programar cargas incrementales.
   - Persistir los resultados en una base de datos analítica hospedada en Azure
     (por ejemplo Azure SQL Database o Azure Data Lake + Synapse) usando las
     utilidades de `src/storage/`.

2. **Tratamiento y feature engineering**
   - Crear pipelines en `src/pipelines/` para limpiar, alinear temporales y
     enriquecer las series con variables meteorológicas, académicas y de
     ocupación.
   - Añadir notebooks en `notebooks/` para documentar el análisis exploratorio y
     decisiones de ingeniería de atributos.

3. **Entrenamiento y seguimiento de modelos**
   - Centralizar las configuraciones de experimentos en `config/` y mantener un
     registro de modelos y métricas en Azure ML o MLflow.
   - Implementar tests en `tests/` que validen los pasos críticos del pipeline
     (calidad de datos, integridad de features, drift).

4. **Visualización y reporting**
   - Exportar datasets curados hacia Power BI u otras herramientas de BI.
   - Documentar en `docs/` los dashboards y su relación con los pipelines.

## Buenas prácticas recomendadas

- Mantener las credenciales fuera del repositorio (usar Azure Key Vault o
  variables de entorno). El archivo `config/settings.example.yaml` sirve como
  plantilla.
- Automatizar la ejecución de pipelines mediante Azure Data Factory, Prefect o
  GitHub Actions a medida que el proyecto madure.
- Versionar los datos crudos usando un data lake o herramientas como DVC si la
  volumetría lo requiere.
- Añadir tests y linting desde fases tempranas para garantizar reproducibilidad
  de los experimentos.
