# Decisiones - Conceptualizaciones básicas

## 1. Resumen de la etapa

Capítulo 1 de la Parte 1: presenta el proyecto completo en 14 secciones (introducción, resumen ejecutivo, problema, objetivos, diagnóstico, población objetivo, factibilidad operativa, marco lógico, cronograma, monto, dirección, marco institucional y conclusión). Reutiliza sin cambios el contenido de Objetivos, aprobado por la cátedra, y resume las cifras de las demás etapas. Con esta etapa queda completa la Parte 1.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| **Absorber Objetivos sin cambios**; la carpeta Objetivos se mantiene | Remitir a Objetivos; reemplazarlo y archivarlo | Objetivos ya fue aprobado y entregado. El contenido vive en constantes de `etapas/objetivos.py` (se verificó que Objetivos sale idéntico) | Usuario (2026-12-08) |
| **Cronograma derivado de Costos**, por mes (Mes 1 a Mes 5), sin fechas calendario | Con fechas reales; cronograma propio del equipo | Coherente con las 740 horas y los 5 meses de Costos | Usuario (2026-12-08) |
| Orden y reparto del cronograma: requerimientos, formulación y arquitectura (meses 1–2); facturas (2–3); carga manual (3); escandallos (3–4); motor de cálculo (4); fijación de precios (4–5); registro histórico (5); coordinación (1–5). Horas de cada módulo repartidas en partes iguales entre sus meses | — | Dependencias entre módulos; el mes 5 queda liviano para integración, pruebas y puesta en producción | Usuario (2026-12-09) |
| **Dirección compartida**, sin líder único: decisiones en reuniones de equipo, responsables por módulo, tareas en Trello, coordinación repartida | Un líder (Ancherama Ignacio); roles por perfil de Costos | Coherente con la sociedad de hecho y los aportes iguales | Usuario (2026-12-08). Responsables por módulo: a definir |
| **Población objetivo con el padrón de sociedades** (Indicadores AR, CIIU 561019): CABA 5.823 + Provincia de Buenos Aires 2.268 = 8.091, presentada como referencia mínima | Solo cualitativa; total nacional de FEHGRA (84.000 hoteleros y gastronómicos); ficha sectorial de la Ciudad (los PDF del GCBA dan error 404 y la página de fichas responde "Acceso denegado") | Única cifra verificable por rubro y jurisdicción encontrada | Usuario (2026-12-08) |
| Población: usuarios mayores de edad (dueños, encargados, compras) | — | Servicio pago entre negocios; coherente con Términos y Condiciones | Propuesta, a confirmar |

## 3. Datos y supuestos clave (reutilizar tal cual)

- **Población:** 8.091 sociedades gastronómicas (72,0% CABA, 28,0% Provincia), consultado el 2026-12-08. Es un piso: excluye personas humanas (monotributistas), otros códigos gastronómicos y cuenta sociedades, no locales; la cifra de la Provincia incluye todo su territorio, no solo el conurbano. Los 200 locales del realista al año 5 = **2,5%**.
- **Cronograma (horas por mes):** 116 / 156 / 195 / 173 / 100 = 740 horas.
- **Monto:** USD 43.109,23 (aportes no dinerarios 33.497,37 + a desembolsar 9.611,86); cuota USD 320,40 por socio y por mes; caja al lanzamiento USD 9.578,67 (13,2 meses de OPEX).
- **Resultados citados:** VAN realista USD 16.654,91, TIR 17,9%.
- **Fuentes nuevas:** `padron_caba` y `padron_pba` en `referencias.py` (Indicadores AR, s.f.-a y s.f.-b).
- Código: `etapas/conceptualizaciones.py` (constantes `SOCIEDADES_CABA`, `SOCIEDADES_PBA`, `CRONOGRAMA`).

## 4. Relación con otras etapas

- **Toma de Objetivos:** problema, objetivo general, objetivos específicos y marco lógico (sin cambios).
- **Toma de Estudio de mercado:** segmentos, competencia, necesidades de la encuesta, funciones a futuro.
- **Toma de Costos:** tareas, horas y módulos (cronograma), perfiles del equipo, sociedad de hecho, Trello.
- **Toma de Inversión, Financiamiento y Rentabilidad:** monto, cuotas, caja, VAN y TIR.
- **Toma de Análisis de riesgos, Tecnología, Localización y Responsabilidad legal:** R1 y R5, stack, trabajo remoto con reuniones en Campana, propiedad intelectual de los autores.
- **Impacta en la Parte 2:** el alcance (y lo que queda fuera) y los módulos guían Dominio y requerimientos.

## 5. Pendientes y preguntas abiertas

- Definir **responsables de cada módulo** y si la coordinación rota o la asume alguien.
- Reemplazar el padrón por la **ficha sectorial de gastronomía del GCBA** (u otra fuente oficial) si el equipo la consigue.
- Confirmar el **reparto de horas** del cronograma.
- Push al repositorio: pendiente (regla 7 de CLAUDE.md).
