# Prompt de desarrollo v1 — cómo usarlo

Este paquete prepara a una IA de programación (**Claude Code**) para que empiece a construir Scandalo siguiendo la documentación del Proyecto Final. No es parte de los entregables de la cátedra.

## 1. Qué hay en la carpeta

```
v1/
├── LEEME.md                  # este archivo (para el equipo, no para la IA)
├── PROMPT-INICIAL.md         # primer mensaje para pegarle a la IA
├── CLAUDE.md                 # instrucciones que la IA lee siempre (menos de 100 líneas)
├── .gitignore                # deja afuera los secretos y los repositorios de cada servicio
├── .claude/
│   ├── settings.json         # permisos: qué hace sola, qué pregunta y qué tiene prohibido
│   └── rules/                # reglas que se cargan solo al tocar cada parte del código
│       ├── backend.md, ocr.md, web.md, base-de-datos.md
├── openspec/
│   └── config.yaml           # reglas con las que la IA escribe cada propuesta (OpenSpec)
└── docs/
    ├── METODOLOGIA.md        # forma de trabajo: iteraciones, ciclo, definición de terminado
    ├── OPENSPEC.md           # cómo se propone, revisa, construye y archiva cada cambio
    ├── SERVICIOS.md          # GitHub, Supabase, Render, Vercel, Google, DeepSeek y Brevo: quién hace cada paso
    ├── ESTADO.md             # tablero de avance y matriz de los 42 requisitos (lo mantiene la IA)
    ├── DECISIONES-DESARROLLO.md
    ├── especificacion/       # la documentación del proyecto en Markdown, con sus figuras
    └── pantallas/            # las 15 pantallas de Figma
```

## 2. Por qué la documentación va en la misma carpeta, en Markdown

Lo evaluamos así:

- **Misma carpeta:** la IA solo va a tener acceso a la carpeta `[x]`. Si la documentación quedara afuera, no podría leerla, o habría que darle acceso a todo el proyecto, con los PDF, el material de la cátedra y el resto.
- **Markdown y no PDF o Word:** la IA lee Markdown directo, puede buscar en él (por ejemplo, «CP-08») y gasta mucho menos espacio de memoria que un PDF. Las figuras (casos de uso, secuencia, clases, DER, pantallas) van aparte como imágenes, que la IA también puede ver.
- **Separada del CLAUDE.md:** Claude Code carga el CLAUDE.md completo en cada sesión y recomienda que tenga menos de 200 líneas. Por eso el CLAUDE.md solo tiene lo que no se negocia y una tabla de dónde está cada cosa; la IA abre cada documento cuando lo necesita. Las reglas de cada servicio (backend, OCR, web, base) están en `.claude/rules/` y se cargan solo al tocar esos archivos.
- **Generada, no copiada a mano:** `especificacion/` sale de los mismos `.docx` del Proyecto Final con `python generar.py prompt`. Si cambia una etapa, se regenera y la IA ve lo mismo que la cátedra. El esquema de las 20 tablas sale del código de Diseño, porque en el documento las columnas solo están en las figuras. La excepción es `10-supuestos-tecnicos.md`, que se mantiene a mano.
- **Qué etapas van:** las que sirven para programar: Conceptualizaciones (cronograma), Tecnología, Costos (límites de los planes), Responsabilidad legal (qué datos pueden salir a la IA), Riesgos, las 4 de la Parte 2 y los Supuestos técnicos. Mercado, Localización, Inversión, Financiamiento, Rentabilidad e Impacto ambiental no cambian el código y no se incluyen.

## 3. Puesta en marcha

### 3.1 La carpeta

1. Elegir la carpeta de trabajo y reemplazar **`[x]`** por su ruta en `CLAUDE.md` y en `PROMPT-INICIAL.md`.
2. Copiar ahí **todo** el contenido de `v1/`, incluidos `.claude/` y `.gitignore`, que en Windows están ocultos.
3. Abrir Claude Code **en esa carpeta**. Claude Code trabaja en la carpeta donde se abre y pide permiso para salir de ella.

### 3.2 Cuenta y programas

- Claude Code con una cuenta de claude.ai (plan Pro, Max, Team o Enterprise), con `/login`. Con una clave de API no funcionan Chrome ni los avisos al celular.
- La IA revisa en la iteración 0 si están Git, GitHub CLI, Docker Desktop, Java, Node.js (22.20 o superior), Angular CLI, OpenSpec y Python, y pide permiso antes de instalar.

### 3.3 Chrome (para que configure los servicios)

1. Instalar la extensión **Claude in Chrome** desde la Chrome Web Store e iniciar sesión con la misma cuenta.
2. Abrir Claude Code con `claude --chrome`, o escribir `/chrome` en una sesión abierta y elegir **Enabled by default** para no repetirlo.
3. La IA usa tus sesiones de Chrome. **Los inicios de sesión, el 2FA y los CAPTCHA los hacés vos**: la IA se detiene y te avisa.
4. La extensión pide permiso para cada sitio nuevo. Se puede permitir por sesión.

### 3.4 Avisos al celular

1. Instalar la app **Claude** en el celular, iniciar sesión con la misma cuenta y **permitir las notificaciones**.
2. En Claude Code, escribir `/config` y activar:
   - **Enable Remote Control for all sessions**, o abrir cada sesión con `claude --remote-control "Scandalo"`;
   - **Push when actions required**: te llega un aviso cuando la IA necesita un permiso o te hace una pregunta;
   - **Push when Claude decides**: los avisos que manda la IA cuando termina una iteración o necesita una decisión.
3. Si `/config` dice *No mobile registered*, abrí la app del celular para que se registre.
4. Desde el celular podés responder y aprobar permisos con Remote Control. La computadora tiene que quedar **prendida** y la sesión **abierta**.
5. Los modos de concentración del iPhone y el ahorro de batería de Android pueden demorar o tapar los avisos.

### 3.5 Secretos

Cuando la IA lo pida, vas a crear un archivo `.env` en cada servicio, copiando `.env.example`, y pegar las claves. La IA tiene prohibido leer esos archivos (`.claude/settings.json`). Las mismas claves se cargan en Render y Vercel, en la sección de variables de entorno. La IA te dice cuál va en cada lugar.

### 3.6 Arranque

Pegar el texto de `PROMPT-INICIAL.md`. La IA lee todo, revisa los programas, prueba Chrome y el aviso al celular, y te propone el plan de la iteración 0. No crea nada hasta que lo apruebes.

### 3.7 Revisar las propuestas (OpenSpec)

Antes de programar, la IA escribe cada cambio en `openspec/changes/<cambio>/`. Al empezar cada iteración te pide el OK. Conviene leer en este orden:

1. `proposal.md`: ¿es lo que hay que hacer ahora y del tamaño correcto?
2. `specs/`: ¿darías por terminada la función si cumple esos escenarios? Es lo más importante.
3. `tasks.md`: ¿las tareas cubren los requisitos y nada más?

Para corregir, decíselo a la IA en el chat o editá el archivo.

## 4. Qué hace sola y qué te pide

| Sola | Te pide permiso o ayuda |
|---|---|
| Leer la documentación, programar, correr pruebas, hacer commits y subir ramas | Merge a `main`, borrar ramas o recursos, `git reset --hard` |
| Abrir PR y revisar el CI | Crear repositorios (la primera vez) |
| Navegar consolas en Chrome y configurar servicios en plan gratuito | Inicios de sesión, 2FA, CAPTCHA, aceptar términos, crear cuentas |
| Anotar decisiones menores en `DECISIONES-DESARROLLO.md` | Cambiar algo documentado: stack, tablas, valores o alcance |
| Escribir `.env.example` | Secretos (los pegás vos) y **cualquier pago**, incluido el saldo de DeepSeek |

Los permisos de `.claude/settings.json` los aplica Claude Code, pero no cubren todos los comandos posibles de la terminal. Por eso el CLAUDE.md repite las prohibiciones.

## 5. Riesgos detectados al armar el paquete

El equipo aprobó los 54 supuestos técnicos (2026-12-15). Estos puntos se comprueban durante el desarrollo:

- **Memoria del plan gratuito de Render:** 512 MB y 0,1 CPU. docTR y Spring Boot pueden no entrar. La iteración 0 lo mide antes de seguir.
- **Regiones:** Render no tiene región en Sudamérica y la base está en São Paulo. Cada consulta suma la demora entre continentes.
- **DeepSeek se paga por adelantado.** Sin saldo, la IA programa el adaptador con respuestas de prueba.
- **Vercel Hobby** es para uso no comercial: sirve para desarrollo; en producción el plan es Pro, como dice Costos.
- **Google en modo de prueba:** solo pueden ingresar con Google los correos cargados como usuarios de prueba. Alcanza para el desarrollo.

## 6. Versiones del paquete

- Se trabaja sobre `v1`. Si cambia la metodología o el CLAUDE.md de forma importante, se copia a `v2` y se anota acá qué cambió.
- Para actualizar la especificación después de cambiar una etapa: regenerar la etapa y ejecutar `python generar.py prompt` en `Documentacion/_generador`. Exporta a la versión que indica `PROMPT_VERSION` en `generar.py`.
- Si la IA ya está trabajando, copiar de nuevo `docs/especificacion/` a la carpeta `[x]` y avisarle qué cambió.

- **2026-12-20:** se sumó OpenSpec a `v1`. No se creó `v2` porque la IA todavía no empezó a trabajar.

## 7. Fuentes consultadas (2026-12-14)

- Claude Code, Remote Control y avisos al celular: https://code.claude.com/docs/en/remote-control
- Claude Code con Chrome: https://code.claude.com/docs/en/chrome
- CLAUDE.md, imports y reglas por carpeta: https://code.claude.com/docs/en/memory
- Permisos y modos: https://code.claude.com/docs/en/permissions
- Hooks y notificaciones: https://code.claude.com/docs/en/hooks
- Render, plan gratuito: https://render.com/docs/free y https://render.com/docs/compute-plans
- Render, regiones: https://render.com/docs/regions
- OpenSpec (consultado el 2026-12-20): https://github.com/Fission-AI/OpenSpec, https://openspec.dev/docs/setup y https://openspec.dev/docs/project-config
