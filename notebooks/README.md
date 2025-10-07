# Notebooks

Utiliza este directorio para documentar:

- Análisis exploratorio de datos (EDA).
- Experimentación rápida con nuevas variables exógenas.
- Prototipos de pipelines de machine learning antes de migrarlos a código
  productivo dentro de `src/`.

Procura mantener los notebooks ligeros y con dependencias controladas. Incluye
al inicio una celda que cargue la configuración del proyecto mediante
`src.config.loader.get_settings` para asegurar reproducibilidad.
