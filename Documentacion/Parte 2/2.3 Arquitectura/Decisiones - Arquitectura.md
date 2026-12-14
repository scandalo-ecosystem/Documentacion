# Decisiones - Arquitectura

## 1. Resumen de la etapa

Capítulo 14, tercera etapa de la Parte 2 (2026-12-14). Contenido:

- El modelo arquitectónico: monolito en capas, servicio OCR asíncrono y servicios gestionados.
- La seguridad de la arquitectura.
- Tres diagramas de componentes: vista general, Backend Core, y aplicación web con servicio OCR.
- El diagrama de despliegue, con los entornos y la publicación de versiones.
- El plan de pruebas: estrategia por nivel, 12 pruebas funcionales (CP-01 a CP-12), automatización y criterios de aceptación.

El documento tiene 16 páginas y 4 figuras, dibujadas con `diagramas.py` (`componente`, `nodo`, `artefacto`, `uso`).

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Ingreso con correo y contraseña por el Backend Core** (`POST /auth/ingresar`). Cuenta los intentos en la tabla INTENTOS_INGRESO y bloquea 15 minutos al quinto fallido seguido. Google sigue directo con Supabase Auth. | Hook de verificación de contraseña de Supabase; bloqueo solo por IP (límites de Supabase); bajar SG-3.1 a "limitar intentos por IP" | Supabase limita los intentos por IP (150 cada 5 min en el endpoint de token). El hook por usuario (Password Verification Attempt) solo existe en Teams y Enterprise, y Costos usa Pro. | Usuario, 2026-12-14 |
| **RLS activado sin políticas** en todas las tablas. El backend usa un rol propio de PostgreSQL con `bypassrls`. | Sin RLS; RLS con políticas por `negocio_id` como segunda barrera | Una tabla sin RLS se lee y escribe con la clave pública. Sin políticas, nada queda expuesto. El aislamiento sigue en el backend (patrón multicliente de Diseño). | Usuario, 2026-12-14 |
| **Una herramienta de prueba por capa:** JUnit + Mockito (backend), pytest (OCR), Vitest (web), Postman (API) y Playwright (punta a punta). Integración continua con **GitHub Actions** en la organización scandalo-ecosystem (usuario, 2026-12-14; el plan gratuito incluye USD 12/mes de cómputo, ~2.000 min Linux, así que Costos no cambia). | Solo pruebas manuales; un único framework de punta a punta | Cada capa se prueba con su herramienta estándar. Vitest es hoy el runner por defecto de Angular CLI (angular.dev). | Usuario, 2026-12-14 |
| Brevo como **SMTP propio de Supabase Auth** (verificación y recuperación). | Correo integrado de Supabase | El correo integrado admite 2 mensajes por hora, solo a direcciones del equipo, y no es para producción (Supabase Docs). | Usuario (2026-12-14) |
| Modelo: **monolito en capas + servicio OCR separado**. | Sin servidor propio; microservicios | Reglas de negocio y transacciones en el servidor, con un costo acorde al equipo y a 200 locales. Es el mismo modelo que Tecnología. | Usuario (2026-12-14) |
| Backend Core en Render **como imagen Docker**. | Runtime nativo | Render no tiene runtime nativo de Java; Java se despliega con Docker (Render Docs). | Verificado, 2026-12-14 |
| Servicio OCR como **servicio en segundo plano** (background worker) en producción. En desarrollo, servicio web gratuito que el backend despierta. | Servicio web también en producción | No recibe tráfico de Internet, solo consume la cola. Los workers no tienen instancia gratuita (inferido de la página de Free de Render). | Usuario (2026-12-14) |
| Tres entornos: local, desarrollo y pruebas (planes gratuitos), y producción (planes pagos). Los tiempos de RNF-01 y RNF-02 se miden solo con planes pagos. | — | Lo mismo que Costos. Los servicios gratuitos de Render se suspenden a los 15 minutos sin tráfico. | Usuario (2026-12-14) |
| Criterio de aceptación: al menos 80% de líneas cubiertas en el modelo de dominio y los servicios. | Sin umbral | Valor habitual. Se puede ajustar. | Usuario (2026-12-14) |
| API REST por módulo (15 recursos principales, tabla de la sección 3.2). | — | Coincide con los casos de uso de Dominio. | Usuario (2026-12-14) |

## 3. Datos y supuestos clave

- **Nueva tabla INTENTOS_INGRESO** (en Diseño, área Identidad y acceso).
  - Columnas: `id`, `email` (único), `intentos_fallidos`, `bloqueado_hasta`, `ultimo_intento_at`.
  - Tabla técnica, sin clase de dominio.
  - **El modelo pasa a 20 tablas (5 nuevas).**
- **Pruebas funcionales:**
  - CP-01: ingreso y bloqueo.
  - CP-02: Google.
  - CP-03: carga, límites de 10 MB y de 10 archivos.
  - CP-04: procesamiento.
  - CP-05: confirmación con la factura MM-002154 de $32.150.
  - CP-06: anulación.
  - CP-07: validación del escandallo (margen 0–95, merma 0–99).
  - CP-08: cálculo de la milanesa: $3.820, precio sugerido $10.914,29 y margen real 69,44% con precio de carta $12.500.
  - CP-09: umbrales de alerta 5% y 15%, y margen 10 puntos bajo el objetivo.
  - CP-10: pedido de mozzarella (stock 4 kg, mínimo 10, deseado 16), 12 kg a $6.330 = $75.960. Ajustado el 2026-12-14 para coincidir con la pantalla del pedido; también CP-05.4 (un ítem sin vincular se puede dejar afuera).
  - CP-11: permisos por rol y plan.
  - CP-12: aislamiento entre negocios.
- **Fuentes nuevas en `referencias.py`:**
  - supa_rls, supa_limites, supa_hooks, supa_smtp;
  - render_lenguajes, render_deploys, render_free;
  - bass, kruchten;
  - junit, mockito, pytest, angular_testing, playwright, postman.
- **Letras APA:** `Citador(letras=...)` ahora admite letras para el mismo autor sin fecha (s.f.-a, s.f.-b…). Se asignan por orden alfabético del título.

## 4. Relación con otras etapas

- **Toma de etapas anteriores:**
  - Tecnología: stack, componentes y servicios.
  - Costos: instancias y planes por entorno.
  - Responsabilidad legal: São Paulo.
  - Análisis de riesgos: R1 y R2 orientan la prioridad de las pruebas.
  - Dominio: RF, RNF, casos de uso y datos de las pantallas.
  - Diseño: patrones, clases y tablas.
- **Cambios en otras etapas (2026-12-14):**
  - Dominio y requerimientos: CU-02 (flujo principal y excepción E-1), diagramas de secuencia y de comunicación de CU-02 con el ingreso por el backend. Queda en 42 páginas.
  - Diseño: tabla INTENTOS_INGRESO en la Figura 6, en la tabla de cambios y en el diccionario; viñeta de Row Level Security en 4.7. Queda en 16 páginas.
- **Para Manual de usuario:**
  - los mensajes de error de los casos de prueba;
  - el bloqueo de 15 minutos;
  - el ingreso con Google.

## 5. Pendientes y preguntas abiertas

- Confirmar las propuestas de la tabla 2.
- ~~Integración continua sin repositorio definido.~~ Resuelto el 2026-12-14: GitHub Actions en repositorios privados de scandalo-ecosystem. **Lote de comprobantes reales** definido (usuario, 2026-12-14): al menos 50 comprobantes de al menos 5 proveedores, pedidos a locales de la encuesta, facturas A y B y remitos, foto y PDF, datos personales tachados. Es parte del plan de la construcción; como el proyecto es hipotético (usuario, 2026-12-14), no es una tarea real del equipo.
- Armar el lote de comprobantes reales anonimizados para medir la precisión (RNF-03) y los tiempos (RNF-02).
