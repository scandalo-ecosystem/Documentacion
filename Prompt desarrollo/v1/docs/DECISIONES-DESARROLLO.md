# Decisiones de desarrollo — Scandalo

Decisiones que la IA toma durante la construcción y que **no cambian** lo documentado: bibliotecas menores, herramientas, convenciones o nombres internos. Las decisiones que cambian la especificación (stack, tablas, valores, alcance) no van acá sin el OK del usuario: primero se consultan (ver `METODOLOGIA.md`, sección 7).

| Fecha | Decisión | Alternativas descartadas | Por qué | Confirmó |
|---|---|---|---|---|
| | | | | |

## Propuestas iniciales (a confirmar en la iteración 0)

Las dejó el paquete v1 y la IA las confirma con el usuario antes de aplicarlas, salvo las que ya dicen confirmado:

- **Repositorios:** `scandalo-workspace` (esta carpeta: CLAUDE.md, docs y estado), `scandalo-backend`, `scandalo-ocr` y `scandalo-web`, todos privados en scandalo-ecosystem. La documentación dice «cada servicio se publica desde su repositorio».
- **Migraciones de la base:** Flyway dentro de `scandalo-backend`, con scripts SQL versionados (Arquitectura 4.2 pide «scripts de migración versionados junto al código», sin nombrar la herramienta).
- **Versiones:** las últimas estables con soporte largo de Java, Spring Boot, Angular, Node.js y Python al momento de empezar; se anotan acá.
- **OpenSpec:** ya confirmado por el usuario (2026-12-20), versión 2.4.1 fija, con `openspec/` en `scandalo-workspace`. Se descartó su modo para varios repositorios (*stores*) porque está en beta y acá las tres carpetas de código están dentro de la de trabajo.
- **Pruebas de integración:** PostgreSQL en contenedor (Testcontainers) en lugar del proyecto de Supabase.
- **Región de Render:** la más cercana a São Paulo (hoy, este de Estados Unidos). Ver supuesto I-10.
