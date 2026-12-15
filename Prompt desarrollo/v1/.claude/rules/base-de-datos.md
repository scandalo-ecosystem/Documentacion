---
paths:
  - "scandalo-backend/src/main/resources/db/**"
  - "**/*.sql"
---
# Reglas de la base de datos (PostgreSQL en Supabase)

- Las **20 tablas**, sus columnas y tipos están en `docs/especificacion/07b-esquema-de-datos.md`; las reglas, en el diccionario y la sección 4.7 de `07-diseno.md`. Nombres, tipos y restricciones tal cual; si falta algo, se pregunta.
- Tipos: `uuid` para identificadores; montos `numeric(14,2)`; cantidades `numeric(12,3)`; porcentajes `numeric(5,2)`; fechas `timestamptz`; valores cerrados como `varchar` con `CHECK` (no tipos enum).
- `negocio_id` en cada tabla principal, con índice. Comprobante repetido: índice único parcial (negocio, proveedor, tipo, número) solo entre los **confirmados**.
- **RLS activado sin políticas** en todas las tablas; el rol del backend tiene `bypassrls`. Esto se hace en la migración, no a mano en la consola.
- Una migración aplicada **nunca se edita**: se agrega otra. Nombres `V<número>__<descripcion>.sql`.
- Nada de datos reales en las migraciones; los datos de ejemplo (pizzería, milanesa napolitana de los CP) van en scripts de semilla aparte, solo para desarrollo.
