# Decisiones - Dominio y requerimientos

## 1. Resumen de la etapa

Primera etapa de la Parte 2 (cap. 12). Delimita el alcance del sistema, sus públicos, y especifica los requisitos con la estructura de ISO/IEC/IEEE 29148:2018. Los casos de uso, la secuencia, la comunicación y los objetos se modelan en UML 2.5.1. Resultado:
- 7 módulos;
- 42 requisitos funcionales y 12 no funcionales;
- 31 casos de uso, de los que 11 tienen especificación detallada;
- 8 diagramas de secuencia y 8 de comunicación;
- mapa de navegación y 15 pantallas de Figma;
- 1 diagrama de objetos.

El documento tiene 45 páginas. El 2026-12-14, por la decisión de Arquitectura, CU-02 pasó a ingresar con correo por el Backend Core (bloqueo por intentos fallidos). Los diagramas se dibujan con código (`_generador/diagramas.py`, matplotlib) en los colores de Scandalo.

## 2. Decisiones tomadas

| Decisión | Alternativas consideradas | Justificación | Quién la confirmó |
|---|---|---|---|
| Roles por negocio: **Dueño, Encargado, Cocinero** (cada uno hereda los permisos del anterior) | Un solo rol; Dueño/Empleado | Refleja cómo se reparte el trabajo en un local | Usuario (2026-12-09) |
| Los planes se diferencian **por funciones**. Básico (USD 20): OCR de comprobantes, ingredientes, platos y costeo, alertas, dashboard. Avanzado (USD 40): suma pedidos, stock, reportes históricos con exportación y varios usuarios | Por cantidad de comprobantes o de platos | Coherente con los precios de Rentabilidad | Usuario (2026-12-09) |
| Ingreso con **correo y contraseña o con cuenta de Google** (Supabase Auth) | Solo correo | Menos fricción; Supabase lo trae resuelto | Usuario (2026-12-09) |
| Alcance de los diagramas **"Completo, casos clave"**: casos de uso de todo el sistema; especificación, secuencia y comunicación de unos 10 casos clave; mock-ups como bocetos; diagrama de objetos | Solo casos de uso; todo para todos los casos | Profundidad similar a la del proyecto de referencia sin multiplicar páginas | Usuario (2026-12-09) |
| Módulos: los 6 de Tecnología más **Seguridad y cuentas (SG)**. Códigos SG, ID, PP, IN, PC, AN, RD | Seguridad dentro de cada módulo | Los requisitos de cuentas y roles necesitan un lugar propio | Usuario (2026-12-14) |
| **Hasta 5 usuarios** por local en el plan avanzado; en el básico, solo el Dueño | Usuarios ilimitados | Límite simple y comunicable | Usuario (2026-12-14) |
| Archivos de comprobantes: JPG, PNG o PDF, **10 MB** cada uno y hasta **10 archivos** por carga | Otros límites | Una foto de celular pesa menos de 10 MB | Usuario (2026-12-14) |
| Alerta de aumento de precio: advertencia desde **5%**, crítica desde el triple (**15%**); margen en riesgo: advertencia bajo el objetivo, crítica a **más de 10 puntos** por debajo | Umbrales fijos sin configurar | El Dueño puede cambiar el umbral (AN-4) | Usuario (2026-12-14) |
| Fórmulas: precio sugerido = costo por porción ÷ (1 − margen objetivo); margen real = (precio de carta − costo por porción) ÷ precio de carta | Margen sobre el costo (markup) | El margen sobre el precio de venta es el que usa el sector | Usuario (2026-12-14) |
| Bloqueo del ingreso por **15 minutos** tras **5 intentos fallidos** seguidos | Captcha; sin bloqueo | Medida de control de R2 | Usuario (2026-12-14) |
| Valores de los no funcionales: pantallas en menos de 2 s (95%); recálculo de 200 platos en menos de 5 s; 90% de comprobantes listos en 60 s; 90% de campos bien leídos; disponibilidad del 99% | — | Verificables en el plan de pruebas de Arquitectura | Usuario (2026-12-14) |
| Nuevo atributo **`precio_carta`** del plato, que no está en el DER de la propuesta técnica | Calcular el margen solo con el precio sugerido | Sin él no hay margen real ni alerta de margen en riesgo. Se incorpora en Diseño | Usuario (2026-12-14) |
| El cobro de la suscripción queda **fuera de la aplicación** | Pasarela de pago integrada | Simplifica el alcance; queda como requisito futuro | Usuario (2026-12-14) |
| Exportación de reportes a **Excel** (plan avanzado) | PDF; CSV | Es la herramienta que hoy usan los locales | Usuario (2026-12-14) |
| PP-1, PP-3, PP-4, IN-1, PC-1 y AN-4 (y CU-14, CU-15, CU-21) suman categoría, foto, plato inactivo, rubro y observaciones del proveedor, entrega, pago y observaciones del pedido, y avisos por tipo | Sacarlos de las pantallas | Coherencia con Figma y el Manual; ver Diseño | Usuario (2026-12-20) |
| Un plato inactivo conserva receta e historial, no genera alertas ni se ofrece en las ventas del día | — | La pantalla muestra «Activo» y faltaba definir qué implica | Usuario (2026-12-20) |

## 3. Datos y supuestos clave

- **Módulos:**
  - SG: Seguridad y cuentas;
  - ID: Ingesta de documentos;
  - PP: Proveedores y Pedidos;
  - IN: Ingredientes;
  - PC: Platos y costeo;
  - AN: Alertas y Notificaciones;
  - RD: Reportes y Dashboard.
  - La aplicación web es la interfaz de todos.
- **Actores externos:** Google, Servicio OCR, DeepSeek, Servicio de correo (Brevo), WhatsApp, Proveedor. El actor Sistema representa los procesos automáticos.
- **Casos con especificación detallada:** CU-01, 02, 05, 08, 09, 10, 14, 15, 21, 27 y 29.
- **Diagramas de secuencia y comunicación:**
  - CU-02;
  - CU-08;
  - CU-09;
  - CU-10;
  - CU-21;
  - CU-14 y CU-15;
  - CU-26 y CU-27;
  - CU-29.
- **Ejemplo del diagrama de objetos:** pizzería del prototipo, después de una factura de 5 kg de queso mozzarella a $ 8.000/kg (antes $ 7.800).
  - Stock: de 7 a 12 kg.
  - Pizza mozzarella: costo de $ 2.949,50 a $ 2.999,50; precio sugerido $ 8.570 (margen 65%).
  - Con un precio de carta de $ 8.450, el margen real es 64,5% y se genera una alerta MARGEN_EN_RIESGO (WARNING). El 2,6% de aumento no supera el umbral del 5%.
- **Normas citadas:** ISO/IEC/IEEE 29148:2018 y OMG UML 2.5.1; Supabase "Sign in with Google".

## 4. Relación con otras etapas

**Toma de etapas anteriores:**
- **Conceptualizaciones básicas y Objetivos:** el problema y los objetivos específicos.
- **Estudio de mercado:** los segmentos y las necesidades de la encuesta.
- **Tecnología:** los módulos, el stack y el flujo de lectura de comprobantes.
- **Análisis de riesgos:** R1 a R4 pasan a requisitos verificables (revisión obligatoria, copias diarias, aislamiento por negocio, servicios reemplazables).
- **Responsabilidad legal:** consentimiento, baja de la cuenta y a la IA solo texto.
- **Rentabilidad:** los planes de USD 20 y 40.
- **Costos:** 200 locales como escala.

**Impacta en etapas siguientes:**
- **Responsabilidad legal:** actualizada el 2026-12-09 con el ingreso con Google (nombre, correo y foto de perfil; Google como proveedor).
- **Diseño:** el diagrama de clases y el modelo de datos parten del diagrama de objetos y suman `precio_carta`.
- **Arquitectura:** el plan de pruebas verifica los RF y los RNF.
- **Manual de usuario:** se apoya en los casos de uso y en las pantallas.

## 5. Pendientes y preguntas abiertas

- Confirmar las propuestas de la tabla de decisiones: límites de archivos y de usuarios, umbrales de alertas, fórmulas, bloqueo del ingreso, valores de los no funcionales, `precio_carta`, cobro fuera de la app y exportación a Excel.
- **Mock-ups de Figma (resuelto 2026-12-14):** se exportaron a PNG 2x las pantallas del archivo «Scandalo - Prototipo» y se guardaron en `Documentacion/Pantallas de Figma/` (1800 px de ancho). La sección 11 usa Figma como diseño principal (11.2) y deja como bocetos (11.3) las pantallas que no están en Figma: ingreso y carga, revisar comprobante, escandallo y pedido/alertas. El dashboard «Donato Delivery» no se incluye porque repite el del otro negocio. Usuario: «Figma + bocetos».
- **Pantallas faltantes diseñadas en Figma (2026-12-14, pedido del usuario):** Claude agregó al archivo «Scandalo - Prototipo», debajo de las del equipo y con su mismo estilo (Inter, #FC6E20, #023341, menú lateral clonado), las pantallas `ingresar-screen`, `cargar-comprobante-mobile` (390 × 844), `revisar-comprobante-screen`, `plato-escandallo-screen`, `pedido-screen` y `alertas-screen`. Los datos de ejemplo salen de las pantallas del equipo: precios de Insumos, facturas de Facturas y la milanesa napolitana del Menú (costo $3.820 = 9 ingredientes; precio $12.500; margen 69,4%; margen objetivo 65% → precio sugerido $10.914). La sección 11 quedó solo con Figma (11.3 Pantallas) y se borró el código de los bocetos; el mapa de navegación usa los nombres de Figma (Facturas, Insumos, Menú). Después (mismo día, pedido del usuario): Salmón grillado corregido a 52,7% en Dashboard, Menú y alertas; entrada **Proveedores** en el menú lateral (módulo PP; la etiqueta larga no entraba); prototipo conectado (menú lateral, botones principales y salir → Ingresar; puntos de inicio "Flow 1" en el dashboard e "Ingreso"). Se volvieron a exportar las 8 pantallas que usa el documento. Más tarde (mismo día, pedido del usuario) Claude diseñó las 5 que faltaban: `registro-screen`, `alta-negocio-screen`, `proveedores-screen`, `perfil-screen` y `usuarios-screen` (configuración del negocio, pestaña Usuarios), con datos de ejemplo coherentes (Lácteos del Sur con los insumos y precios del pedido; 4 de 5 usuarios; invitación que vence a los 7 días). Prototipo: Ingresar ↔ Registro → Alta → Dashboard; Proveedores del menú lateral → `proveedores-screen` → Nuevo pedido; el nombre al pie del menú → Perfil → Usuarios; Cerrar sesión → Ingresar. Se suman a 11.3 Pantallas (CU-01, CU-04, CU-13, CU-06 y CU-05).
- **Push al repositorio:** pendiente hasta que el usuario indique la URL.
- **RD-1 según la pantalla del Dashboard (2026-12-21, usuario):** la pantalla del equipo mostraba indicadores promedio, platos con mejor margen y recomendaciones que RD-1 no tenía. Se reescribió RD-1 para que describa la pantalla, en lugar de cambiar la pantalla. Lo que antes listaba (margen en riesgo, comprobantes por revisar, aumentos) llega por las últimas alertas y las recomendaciones.
