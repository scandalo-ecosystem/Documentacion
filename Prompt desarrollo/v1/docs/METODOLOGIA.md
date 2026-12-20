# Metodología de desarrollo — Scandalo

Es la forma de trabajo para construir Scandalo con una IA de programación (Claude Code) supervisada por el equipo. Combina cinco prácticas conocidas, adaptadas al proyecto:

- **Desarrollo guiado por la especificación.** Los requisitos, las tablas y las pruebas ya están escritos en `docs/especificacion/`. No se inventa funcionalidad: cada línea de código responde a un RF, un RNF o un caso de prueba (CP).
- **Un plan escrito por cambio, con OpenSpec.** Cada caso de uso se propone, se revisa, se construye y se archiva (ver `OPENSPEC.md`).
- **Iteraciones cortas por módulo** con entregables visibles: cada iteración termina con algo que el usuario puede abrir en el navegador.
- **Primero la prueba (TDD) en la lógica de negocio.** Los ejemplos numéricos de los CP (milanesa napolitana, conversión de g a kg, umbral del 5%) se escriben como pruebas antes que el código.
- **Explorar, planificar, programar y verificar.** Es el ciclo que recomienda Anthropic para Claude Code: leer antes de tocar, planificar antes de escribir, comprobar antes de dar por terminado.

## 1. Arranque de cada sesión

1. Leer `docs/ESTADO.md`: iteración en curso, último paso hecho, consultas pendientes.
2. Mirar `git status` y `git log -5` en los repositorios que se van a tocar.
3. Si hay un cambio de OpenSpec abierto (`openspec list`), leer su carpeta: las tareas sin tildar son lo que falta.
4. Si hay respuestas nuevas del usuario (en el chat o anotadas en `ESTADO.md`), aplicarlas primero.
5. Seguir con el **próximo paso** anotado. No empezar otra cosa.

## 2. Plan de iteraciones

El orden sigue las dependencias del modelo de datos y ataca primero el riesgo mayor, R1 (lectura de comprobantes). El mes es la referencia del cronograma de Conceptualizaciones (5 meses, 740 h). Si una iteración se atrasa, se avisa al usuario; no se recorta alcance sin preguntar.

| Iter. | Mes | Contenido | Requisitos | Pruebas |
|---|---|---|---|---|
| 0 | 1 | **Fundaciones:** repositorios, instalación de OpenSpec, CI, proyecto de Supabase de desarrollo, migraciones de las 20 tablas con RLS, esqueletos de los 3 servicios desplegados en desarrollo con chequeo de salud. **Prueba técnica de OCR:** docTR en CPU con 3 o 4 comprobantes de muestra; medir memoria y tiempo (supuestos O-02, R-03, I-09). | RNF de seguridad, despliegue | Pipeline de CI verde |
| 1 | 1–2 | **Seguridad y cuentas:** registro, verificación, ingreso con correo (bloqueo) y con Google, alta del negocio, selección de negocio, roles, plan, perfil, cierre de sesión. Menú lateral y estructura de la web. | SG-1…SG-9 | CP-01, CP-02, CP-12 |
| 2 | 2 | **Ingredientes y proveedores:** ABM de ingredientes con unidades y conversión, costo vigente, historial de precios, ABM de proveedores e ingredientes por proveedor. | IN-1, IN-2, IN-3, IN-7, PP-1, PP-2 | Unitarias de conversión |
| 3 | 2–3 | **Ingesta de documentos:** carga, cola, servicio OCR (Estrategia pdfminer.six / docTR), adaptador de DeepSeek, revisión y confirmación en una transacción, carga manual, anulación y listado. | ID-1…ID-5 | CP-03, CP-04, CP-05, CP-06 |
| 4 | 3–4 | **Platos y costeo:** escandallo, motor de cálculo, precio sugerido, precio de carta, recálculo automático (Observador), consulta del Cocinero e importación de la carta desde un menú. | PC-1…PC-7 | CP-07, CP-08 |
| 5 | 4 | **Alertas:** generación por evento, bandeja, configuración de umbrales, alertas por rol y resumen diario por correo. | AN-1…AN-5 | CP-09 |
| 6 | 4–5 | **Plan avanzado:** stock, ventas del día, ajustes y mermas, pedidos (armado, envío por wa.me y correo, recepción), usuarios del negocio e invitaciones. | IN-4…IN-6, PP-3…PP-5, SG-6 | CP-10, CP-11 |
| 7 | 5 | **Reportes y dashboard:** indicadores, evolución de costos y márgenes, compras por proveedor, exportación a Excel. | RD-1…RD-4 | Pruebas de API |
| 8 | 5 | **Cierre:** pruebas punta a punta de los 12 CP, medición de los RNF, lote de 50 comprobantes reales (lo arma el equipo), revisión contra el Manual de usuario, corrección de defectos. | Todos los RNF | CP-01…CP-12 |

## 3. Ciclo de una iteración

1. **Explorar.** Leer en la especificación los RF, los CU detallados, los diagramas de secuencia, las tablas que se tocan, las pantallas de Figma y los CP del módulo. Revisar `DECISIONES-DESARROLLO.md`.
2. **Planificar.** Anotar en `ESTADO.md` la lista de cambios de la iteración, en orden, con los CU, RF y CP de cada uno. Crear la propuesta del primero con `/openspec-propose`: los criterios de aceptación (mensajes y valores textuales del RF) y los CP van como escenarios. Validarla y **pedir el OK** al usuario. Las propuestas siguientes se escriben al llegar a cada cambio; piden OK solo si traen decisiones nuevas.
3. **Rama.** Una rama por iteración en cada repositorio que se toque, incluido `scandalo-workspace`, donde está `openspec/`: `iter-3-ingesta`. Si es muy grande, una rama por CU: `iter-3/cu-10-confirmar`.
4. **Construir por caso de uso, de punta a punta**, con `/openspec-apply-change`:
   1. Migración SQL, si hace falta. Las migraciones nunca se editan después de aplicadas: se agrega una nueva.
   2. Prueba de dominio o de servicio que falla, con los números del CP.
   3. Modelo de dominio, servicio y repositorio JDBC hasta que pase.
   4. Controlador con DTO y su prueba de API: rol, plan, negocio ajeno y validaciones.
   5. Pantalla en Angular según la pantalla de Figma y el Manual, con los textos exactos del RF.
   6. Prueba de la pantalla (Vitest) y, si el CU tiene un CP, la prueba punta a punta (Playwright).
5. **Verificar.** Pruebas, lint y build en local; levantar los tres servicios y recorrer el caso en el navegador como lo haría el usuario. Corregir antes de seguir. Con todo en verde, archivar el cambio con `/openspec-archive-change` y pasar al siguiente.
6. **Commit** chico por paso, con el formato `tipo(MÓDULO): qué hace (IDs)`. Tipos: `feat`, `fix`, `test`, `refactor`, `docs`, `chore`, `ci`.
7. **PR** al cerrar la iteración: qué CU y RF cubre, qué CP pasan, capturas de las pantallas, decisiones nuevas y cómo probarlo. Esperar el CI verde.
8. **Avisar** al usuario con PushNotification que el PR está listo. El merge lo aprueba él.
9. **Desplegar** en el entorno de desarrollo después del merge y hacer una prueba rápida en la URL pública.
10. **Cerrar.** Actualizar en `ESTADO.md` la iteración, la matriz de trazabilidad y lo que sigue.

## 4. Definición de terminado (para cada CU)

- [ ] Cumple cada RF y subrequisito del CU, con los mensajes textuales de la especificación.
- [ ] Pruebas unitarias, de integración y de API escritas y verdes; los CP del CU automatizados.
- [ ] Rol, plan y negocio verificados en el backend, con pruebas de los casos rechazados.
- [ ] La pantalla coincide con Figma en estructura, textos y flujo.
- [ ] Sin secretos en el código ni en el historial; `.env.example` al día.
- [ ] Probado en el navegador en local; desplegado en desarrollo después del merge.
- [ ] Cambio de OpenSpec con todas las tareas tildadas, `openspec validate --all --strict` sin errores y archivado.
- [ ] `ESTADO.md` y la matriz de trazabilidad actualizados.

## 5. Pruebas

- Una herramienta por capa, como dice Arquitectura: JUnit 5 + Mockito (backend), pytest (OCR), Vitest (web), colección de Postman (API) y Playwright (punta a punta).
- Las pruebas de integración usan una base PostgreSQL de prueba en contenedor (Docker), no el proyecto de Supabase.
- Cobertura mínima del 80% en el modelo de dominio y los servicios; el CI falla si baja.
- Los tiempos de los RNF se miden solo con planes pagos o en local; en desarrollo se registran, pero no cuentan.
- GitHub Actions corre las pruebas en cada push y en cada PR, dentro del plan gratuito: cachear dependencias y no correr Playwright en cada commit, solo en los PR.

## 6. Ramas, revisiones y versiones

- `main` está protegida: solo entra por PR con el CI verde y el OK del usuario.
- Nunca `push --force` sobre `main`. En las ramas propias, solo si hace falta y avisando.
- Versiones con etiquetas `v0.<iteración>.0` al cerrar cada iteración.

## 7. Cuándo parar y preguntar

Se pregunta, con opciones y la recomendada marcada, y se avisa al celular, cuando:

- la especificación se contradice, está incompleta o no se puede cumplir tal cual;
- hay que elegir algo que cambia lo documentado: stack, tablas, valores o alcance;
- una acción cuesta dinero o pide aceptar términos, crear cuentas o conceder permisos;
- hay que borrar algo en la nube o en git;
- la misma falla se repite después de **3 intentos** con enfoques distintos: se anota qué se probó y se pide ayuda.

Las decisiones chicas que **no** cambian lo documentado las tomás vos: una biblioteca menor, el nombre de una clase interna o la herramienta de migraciones. Las anotás en `DECISIONES-DESARROLLO.md` con la fecha y la alternativa descartada.

## 8. Matriz de trazabilidad

`ESTADO.md` mantiene una tabla con los 42 RF: módulo, CU, iteración, estado (pendiente, en curso, hecho), pruebas que lo cubren y PR. `openspec/specs/` la complementa: muestra cada requisito construido con sus escenarios. Al final del proyecto, cada RF está en «hecho» con al menos una prueba. Es la evidencia para la cátedra de que el sistema cumple la especificación.

## 9. Cierre de cada sesión

1. Commits subidos a la rama de trabajo, sin nada a medio hacer sin anotar.
2. `ESTADO.md`: qué se hizo, el próximo paso concreto, consultas abiertas y bloqueos.
3. Si el usuario no está mirando, un aviso al celular con el resumen en una línea.
