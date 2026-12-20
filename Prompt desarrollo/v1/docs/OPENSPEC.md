# OpenSpec — cómo se planifica cada cambio

[OpenSpec](https://github.com/Fission-AI/OpenSpec) guarda en Markdown el plan de cada cambio **antes** de programarlo y deja registrada la especificación de lo que ya está construido. Se usa dentro del ciclo de `METODOLOGIA.md`; no lo reemplaza.

## 1. Qué va en cada lugar

| Lugar | Qué tiene | Quién manda |
|---|---|---|
| `docs/especificacion/` | Lo que el sistema **tiene que hacer**, según la documentación del Proyecto Final | Es la fuente de verdad. No se edita |
| `openspec/changes/<cambio>/` | El plan de lo que se está construyendo: propuesta, requisitos con escenarios, diseño y tareas | Deriva de la especificación |
| `openspec/specs/` | Los requisitos **ya construidos**. Crece sola al archivar | Si contradice a la especificación, gana la especificación y se consulta |
| `openspec/changes/archive/` | El historial de cambios terminados | — |
| `docs/ESTADO.md` | Iteración en curso, lista de cambios, consultas y matriz de los 42 RF | Sin repetir las tareas, que están en `tasks.md` |

No se cargan los 42 RF de entrada en `openspec/specs/`: cada uno entra cuando se construye.

## 2. Instalación (iteración 0)

Pide Node.js 22.20 o superior, que también usa Angular. Pedir el OK del usuario antes de instalar.

1. `npm install -g @fission-ai/openspec@2.4.1`
2. En la raíz de la carpeta de trabajo: `openspec init --scope project --tools claude`. Las skills quedan en `.agents/skills/` y `.claude/skills/`, y se suben a git.
3. Revisar con `git diff` que `openspec/config.yaml` siga igual. Si cambió, recuperarlo.
4. Reiniciar Claude Code y comprobar que aparece `/openspec-propose`.

La versión queda **fija**: la herramienta cambia seguido. Para actualizarla, preguntar al usuario y anotarlo en `DECISIONES-DESARROLLO.md`. Las estadísticas de uso y el aviso de versión nueva están desactivados en `.claude/settings.json`.

## 3. Ciclo de un cambio

| Paso | Skill | Resultado |
|---|---|---|
| Explorar (si hay dudas) | `/openspec-explore` | Idea aclarada, sin código |
| Proponer | `/openspec-propose <nombre>` | Carpeta del cambio. Validar con `openspec validate <nombre> --strict` |
| Revisar | — | Ver la sección 4 |
| Construir | `/openspec-apply-change` | Código y pruebas, tarea por tarea. Si se corta la sesión, sigue desde la primera sin tildar |
| Corregir el plan | `/openspec-update-change` | Primero se corrige el plan y después el código |
| Archivar | `/openspec-archive-change` | Los requisitos pasan a `openspec/specs/` |

- **Tamaño:** un caso de uso o un grupo chico. Una iteración tiene varios cambios.
- **Nombre:** en minúsculas, sin acentos y con guiones: `ingreso-con-correo`, `confirmar-comprobante`.
- **Rama:** `openspec/` vive en `scandalo-workspace`, en una rama con el mismo nombre que la de la iteración. Se archiva ahí al terminar cada cambio, y llega a `main` con el PR de la iteración.
- **Sin cambio de OpenSpec:** errores chicos que no modifican un requisito, textos, dependencias y configuración. Van directo, con su prueba si corresponde.
- **Iteración 0:** no agrega funciones para el usuario. Sus cambios llevan `skip_specs: true` en `.openspec.yaml`.

## 4. Cuándo se pide el OK

- Al empezar la iteración: la lista de cambios y la propuesta completa del primero.
- En los siguientes, solo si traen una decisión nueva o algo que la especificación no define. Si no, se sigue y se cuenta en el PR.

## 5. Formato de los requisitos

Los títulos van en inglés porque los lee la herramienta; el texto, en español. Ejemplo con SG-3.1:

```markdown
## ADDED Requirements

### Requirement: SG-3 Inicio de sesión con correo
El sistema DEBERÁ (SHALL) permitir ingresar con correo y contraseña, y bloquear el ingreso por 15 minutos después de 5 intentos fallidos seguidos.

#### Scenario: SG-3.1 Datos incorrectos
- **WHEN** el usuario ingresa una contraseña que no corresponde
- **THEN** el sistema muestra “Correo o contraseña incorrectos.”
- **AND** suma un intento fallido
```

Cuando un cambio modifica un requisito que ya está en `openspec/specs/`, va en `## MODIFIED Requirements` con **todos** sus escenarios, también los que no cambian.
