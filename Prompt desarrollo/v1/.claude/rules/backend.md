---
paths:
  - "scandalo-backend/**"
---
# Reglas del Backend Core (Java + Spring Boot)

- Capas por módulo: `controlador → servicio → dominio → repositorio`. Un paquete por módulo: `sg`, `id`, `pp`, `in`, `pc`, `an`, `rd`, más `comun` (seguridad, errores, negocio activo). Ver Diseño, secciones 2.2 y 3.
- **JDBC sin JPA:** repositorios con `JdbcClient` o `NamedParameterJdbcTemplate` y SQL escrito a mano. **Cada método recibe el `negocioId`** y lo pone en el `WHERE`; no existe una consulta de tabla principal sin ese filtro.
- El negocio activo sale de la membresía del usuario autenticado (JWT de Supabase validado en el backend). Recurso de otro negocio → **404**; negocio activo ajeno → **403** (CP-12).
- Rol y plan se verifican en el servicio, no solo con anotaciones del controlador. El Cocinero recibe DTO **sin costos ni precios** (PC-7, CP-11).
- La API nunca devuelve clases del dominio: DTO por pantalla. Errores con el **texto exacto** del RF.
- Montos y porcentajes con `BigDecimal`; nunca `double`. Si Diseño no fija el redondeo de un cálculo, usar `HALF_UP` a 2 decimales al guardar o mostrar, comprobarlo contra los CP y anotarlo en `docs/DECISIONES-DESARROLLO.md`.
- Confirmar y anular comprobantes: **una sola transacción** (`@Transactional` en el servicio). El cambio de costo publica un evento de Spring (Observador) que escuchan Platos y costeo y Alertas.
- `POST /auth/ingresar` cuenta los intentos en `INTENTOS_INGRESO` y bloquea 15 minutos al 5.º fallido (CP-01).
- Chequeo de salud en `/estado` para Render. Imagen Docker multietapa, pensada para 512 MB (ajustar `-XX:MaxRAMPercentage`).
- Pruebas: JUnit 5 + Mockito para dominio y servicios; integración con PostgreSQL en contenedor; cobertura ≥ 80% en dominio y servicios (JaCoCo en el CI).
