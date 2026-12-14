# Decisiones - Proyecto Final (documento integrador)

## 1. Resumen

Documento único con las 15 etapas, generado el 2026-12-14 por `_generador/integrador.py` (`python generar.py integrado`). Tiene 177 páginas:

- portada;
- índice con páginas (3 páginas);
- Parte 1, Formulación del proyecto: caps. 1 a 11;
- Parte 2, Construcción del proyecto: caps. 12 a 15;
- Referencias: una sola lista al final (6 páginas).

Cada capítulo es la etapa tal como se genera sola. No hay contenido duplicado a mano: al cambiar una etapa, se regenera también el integrado.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| Orden de capítulos del proyecto de referencia (1 Conceptualizaciones … 11 Impacto ambiental; 12 Dominio … 15 Manual) | Orden en que se escribieron las etapas | Es el orden que espera la cátedra. | Propuesta, a confirmar |
| Objetivos no va como capítulo aparte | Incluirlo como capítulo 0 o anexo | Conceptualizaciones básicas lo reproduce sin cambios (secciones 1.4 a 1.9). | Propuesta, a confirmar |
| En el integrador, todas las Referencias juntas al final, en una sola lista alfabética sin repetidos. Los documentos de cada etapa siguen con sus Referencias al final de la etapa. Las letras APA de un mismo autor y año (s.f.-a, s.f.-b, 2026-a) se asignan para todo el integrador, así las citas del texto coinciden con la lista (por ejemplo, Supabase va de s.f.-a a s.f.-j). | Referencias al final de cada capítulo (primera versión) | Lo pidió la Revisión 1 del Ing. Gobbe: definir dónde van y que estén. | Usuario (2026-12-14) |
| Secciones y figuras numeradas por capítulo (13.2.4, Figura 13.6). Las referencias del texto se ajustan solas: "sección 2.4" pasa a "13.2.4" y "Diseño, sección 2.2" pasa a "13.2.2". | Numeración global de figuras | Es como se numera en el proyecto de referencia, y las citas entre etapas siguen siendo válidas. | Propuesta, a confirmar |
| Portada: banda SCANDALO, logo del prototipo (`_generador/logo-scandalo.png`, recortado), título, UTN FRD, Ingeniería en Sistemas de Información, Proyecto Final · Ciclo 2026, docentes, integrantes en orden alfabético, "Campana, diciembre de 2026" | Sin logo; incluir legajos | El logo lo pidió el usuario (2026-12-14). Los legajos no se conocen. | Usuario (logo); resto propuesta |
| El Excel anexo de Costos sigue siendo un archivo aparte | Incrustarlo como tabla | Es una planilla con fórmulas; el capítulo 6 ya resume sus cifras. | Propuesta, a confirmar |

## 3. Revisión de coherencia (2026-12-14)

Se buscaron en el texto completo las cifras y los datos compartidos entre etapas. Todo coincide:

- inversión total USD 43.109,23 y a desembolsar USD 9.611,86;
- OPEX USD 725,39 (Rentabilidad usa el OPEX fijo de USD 718,46, sin la IA, que es variable);
- VAN USD 16.654,91 y TIR 17,9% (realista), y TIR 59,0% sobre el aporte de los socios;
- 740 horas y 8.091 sociedades;
- precios USD 20 / 40 y hasta 5 usuarios;
- 42 RF, 12 RNF, 31 casos de uso y 20 tablas;
- FaltaUno y MG Gastronómico no se mencionan.

Tecnología dice que "al iniciar sesión, Supabase Auth valida sus credenciales". Sigue siendo cierto después de Arquitectura: el backend valida contra Supabase Auth.

## 4. Pendientes

- Confirmar las propuestas de la tabla 2.
