# Decisiones - Manual de usuario

## 1. Resumen de la etapa

Capítulo 15, la última etapa de la Parte 2 (2026-12-14). Es un manual paso a paso en 13 secciones:

1. Introducción.
2. Antes de empezar: requisitos, planes y roles.
3. Cuenta y acceso: registro, alta del negocio, ingreso, recuperación de la contraseña, elección del negocio y cierre de sesión.
4. Navegación.
5. Dashboard.
6. Facturas y remitos.
7. Insumos.
8. Menú y escandallo.
9. Proveedores y pedidos.
10. Reportes y alertas.
11. Cuenta y negocio.
12. Mensajes y solución de problemas.
13. Conclusión.

El documento tiene 19 páginas y 15 figuras: las pantallas de Figma de `Documentacion/Pantallas de Figma/`, las mismas de Dominio y requerimientos. No cita fuentes externas, así que no lleva Referencias.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| Orden del manual = orden del menú lateral de las pantallas, después de cuenta y acceso | Orden por módulo de Dominio (SG, ID, PP…) | El usuario del local encuentra cada función donde la ve en pantalla. | Usuario (2026-12-14) |
| Funciones sin pantalla en Figma descriptas primero solo con texto; el 2026-12-14 se diseñaron registro, alta del negocio, proveedores, perfil y usuarios, y se sumaron como figuras (recuperación de contraseña y plan siguen solo con texto, dentro de otras pantallas) | Dibujar bocetos nuevos | Las pantallas se diseñaron en Figma, como las demás. | Usuario (2026-12-14) |
| Mensajes de error textuales, tomados de los RF (SG-1.3, SG-1.4, SG-3.1, ID-1.1, ID-2.1, ID-3.1, PP-4.2) | Redactar mensajes nuevos | Coherencia con Dominio y con las pruebas de Arquitectura. Los mensajes sin texto definido (bloqueo, error de lectura, plan avanzado) se describen sin comillas. | Usuario (2026-12-14) |
| Severidad de las alertas con los rótulos de la pantalla (Alta, Media, Baja) | Crítica, advertencia e informativa (Dominio) | Es lo que ve el usuario. Los umbrales se explican con las reglas de AN-1. | Usuario (2026-12-14) |
| Se suman las categorías, la foto y el plato inactivo, el rubro y las observaciones del proveedor, y que los avisos de comprobantes no se apagan | — | Columnas nuevas de Diseño | Usuario (2026-12-20) |

## 3. Datos y supuestos clave

- **Ejemplo:** Donato Resto y Donato Delivery.
  - Milanesa napolitana: costo $3.820, precio $12.500, margen 69,4%, sugerido $10.914; con precio de $13.500, margen de 71,7%.
  - Factura MM-002154 de Mayorista Central.
  - Pedido a Lácteos del Sur.
- **Barra inferior del celular:** Inicio, Facturas, Menú y Alertas.

## 4. Relación con otras etapas

- **Toma de etapas anteriores:**
  - Dominio: RF, roles, planes, casos de uso y pantallas.
  - Arquitectura: ingreso con bloqueo de 15 minutos por intentos fallidos; Google directo.
  - Responsabilidad legal: aceptación de los Términos y la Política de Privacidad; descarga y supresión de datos.
- **Arquitectura corregida para coincidir con las pantallas (2026-12-14):**
  - CP-05.4: un ítem sin vincular se puede dejar afuera.
  - CP-10.1: stock de la mozzarella 4 kg, mínimo 10 kg y deseado 16 kg, como en la pantalla del pedido.

## 5. Pendientes y preguntas abiertas

- ~~**Dirección web de Scandalo:** sin nombre definido.~~ Resuelto el 2026-12-14: **scandalo.com.ar** (usuario); el manual la nombra en 2.1.
- ~~**Pantalla de Reportes y alertas (Figma):** hay dos ejemplos que no siguen las reglas de AN-1.~~ Resuelto el 2026-12-14: la mozzarella (12,5%) pasó a Media, el salmón queda en Alta con objetivo de 65% (12,3 puntos debajo) y los contadores quedaron en Alta 1, Media 3 y Baja 2. Detalle original:
  - "Queso mozzarella aumentó 12,5%" figura con severidad Alta. Con el umbral de 5%, recién es crítica desde el 15%.
  - "Salmón grillado quedó con margen de 52,7%" (objetivo 55%) también figura como Alta. Está a 2,3 puntos del objetivo: sería advertencia (Media).
  - Hay que corregir la pantalla o los ejemplos.
- ~~**Pantallas faltantes en Figma:** registro, alta del negocio, lista de proveedores, perfil y usuarios del negocio.~~ Resuelto el 2026-12-14.
