# Análisis de Riesgo

## 1. Introducción

La evaluación y el manejo de riesgos constituyen pilares fundamentales para garantizar el éxito de cualquier desarrollo tecnológico. El propósito de esta fase es anticiparse a los obstáculos que podrían surgir durante la construcción y despliegue de **Scandalo**. Si bien es imposible prever cada eventualidad, establecer un protocolo de acción nos otorga la capacidad de reducir el grado de incertidumbre y mitigar las consecuencias negativas sobre el producto final.

## 2. Identificación de riesgos

Entendemos por riesgo a toda circunstancia o eventualidad latente que, en caso de materializarse, alteraría positiva o negativamente el rumbo y los objetivos del proyecto. Analizando la naturaleza técnica de Scandalo y su modelo de negocio orientado al rubro gastronómico, se han detectado las siguientes amenazas:

- **R1. Deficiencias en el motor de reconocimiento (OCR):** Que la herramienta falle al procesar formatos complejos de facturas o imágenes borrosas, extrayendo datos erróneos de precios e insumos.
- **R2. Vulnerabilidades de seguridad de datos:** Posibles brechas en la infraestructura que deriven en la filtración de datos sensibles, como los márgenes de ganancia o listados de proveedores de los restaurantes clientes.
- **R3. Interrupciones del servicio (Downtime):** Caídas inesperadas del servidor o de la base de datos que dejen a la plataforma inoperativa, impidiendo que los locales gestionen sus recetas.
- **R4. Variación en las políticas de proveedores externos (APIs):** Que los servicios de terceros utilizados (como la nube) modifiquen drásticamente sus precios o impongan límites de consumo restrictivos.
- **R5. Barrera de adopción tecnológica:** Que los dueños o encargados de los locales gastronómicos presenten resistencia a cambiar sus métodos tradicionales (Excel o papel) por una solución digital, afectando la viabilidad comercial.

## 3. Determinación de riesgos

Para clasificar cada amenaza, emplearemos una Matriz de Riesgos que evalúa dos dimensiones: la probabilidad de que el evento suceda y el grado de impacto que tendría sobre Scandalo, según el método del material de cátedra basado en la norma ISO 31000.

Escala de Probabilidad:

- **Baja (1):** Es un escenario muy poco frecuente (menor al 25%).
- **Media (2):** Existen precedentes y es factible que suceda (25% - 75%).
- **Alta (3):** Las condiciones apuntan a que el evento ocurrirá casi con certeza (mayor al 75%).

Escala de Impacto:

- **Grado 1:** Sin consecuencias perceptibles.
- **Grado 2:** Alteraciones menores en cronogramas y presupuesto.
- **Grado 3:** Afectación moderada; algunas funciones del sistema podrían quedar degradadas.
- **Grado 4:** Daño severo; se compromete la entrega de funcionalidades clave del MVP.
- **Grado 5:** Impacto crítico; inviabilidad económica o fallo estructural total de la aplicación.

Cruzando ambas variables, determinamos la criticidad del riesgo (Bajo, Medio, Alto) y la postura a tomar:

| ID | Amenaza Detectada | Probabilidad | Impacto | Nivel de Riesgo | Postura |
|---|---|---|---|---|---|
| R1 | Deficiencias en el motor OCR | 2 | 4 | Alto | Mitigar |
| R2 | Vulnerabilidades de seguridad | 1 | 5 | Medio | Mitigar |
| R3 | Interrupciones del servicio | 2 | 3 | Medio | Mitigar |
| R4 | Variación en políticas de APIs | 2 | 2 | Bajo | Aceptar |
| R5 | Barrera de adopción tecnológica | 2 | 5 | Alto | Mitigar |

## 4. Medidas de control (Mitigación)

A continuación, se describen las acciones preventivas que se incorporarán en la planificación para evitar que los riesgos ocurran o para reducir su fuerza:

- **Para R1 (OCR):** Se integrará un paso de validación humana obligatoria. El sistema mostrará la factura original junto a los datos extraídos para que el usuario apruebe la información antes de guardarla. Además, se desarrollará el código de manera modular para poder cambiar de proveedor de OCR sin reescribir todo el backend.
- **Para R2 (Seguridad):** Se implementará cifrado de extremo a extremo para las credenciales de usuario y aislamiento lógico de los datos de cada negocio dentro de una base compartida (arquitectura multitenant): cada registro lleva el identificador de su negocio y el backend filtra cada consulta según el usuario autenticado y su rol. Se programarán auditorías de código mensuales.
- **Para R3 (Servicio):** Se contratará un servicio de hosting escalable con balanceador de carga y se programarán copias de seguridad (backups) automáticas diarias, con 7 días de retención (incluidas en el plan Pro de Supabase).
- **Para R4 (APIs):** Se configurarán alertas tempranas de facturación en la nube para notificar al equipo si el consumo de recursos se acerca a los límites gratuitos o económicos establecidos.
- **Para R5 (Adopción):** Se priorizará una interfaz de usuario (UX) extremadamente intuitiva, inspirada en aplicaciones de uso diario. Se ofrecerá material de capacitación interactivo (videos cortos) dentro de la misma app para facilitar el onboarding de los gastronómicos.

## 5. Planes de contingencia

Un plan de contingencia es la respuesta definida de antemano para los riesgos que, una vez materializados, no dan tiempo para analizar qué hacer: hay que actuar de inmediato, como ante un incendio. Por eso se elaboran solo para los riesgos de efecto inmediato sobre el servicio o los datos de los clientes (R1, R2 y R3). Los riesgos R4 y R5 se manifiestan de forma gradual y se tratan con seguimiento y replanificación (punto 5.2).

### 5.1 Planes de contingencia para R1, R2 y R3

Si las medidas preventivas fallan y alguno de estos riesgos se vuelve una realidad, se ejecutarán los siguientes protocolos de emergencia:

- **Contingencia R1 (Falla crítica de OCR):** Se desactiva el escaneo automático inmediatamente. El botón de "Escanear Factura" redirigirá a un formulario de carga rápida optimizado (manual). El equipo técnico analizará los errores de lectura para lanzar un parche en menos de 48 horas.
- **Contingencia R2 (Brecha de seguridad):** Cierre inmediato de todas las sesiones activas, bloqueo de la base de datos en modo "solo lectura" y notificación a todos los usuarios afectados para el restablecimiento de contraseñas, seguido de una auditoría externa.
- **Contingencia R3 (Caída del sistema):** El equipo de infraestructura restaurará la base de datos desde el último backup diario de Supabase (con una pérdida máxima de un día de datos) y volverá a desplegar los servicios en Render y Vercel. Mientras tanto, la app frontend mostrará una pantalla de "Servicio temporalmente no disponible" que informe al cliente que el equipo está trabajando en la solución.

### 5.2 Seguimiento y replanificación para R4 y R5

La variación de las políticas o los precios de las APIs externas (R4) y la baja adopción de la herramienta (R5) no se producen de un momento a otro, sino que se advierten con el tiempo. Para ellos no se define un plan de contingencia: se controla periódicamente su evolución y, cuando se detecta que las cosas no funcionan de acuerdo con lo planificado, el equipo se reúne para redefinir y corregir el plan.

- **Seguimiento de R4 (APIs externas):** las alertas de facturación previstas como medida de control avisan si el consumo se acerca a los límites establecidos, y se revisan los cambios de condiciones que publiquen los proveedores. Ante un desvío, el equipo evaluará alternativas como cambiar de proveedor de IA o fijar un límite de escaneos mensuales en la versión gratuita.
- **Seguimiento de R5 (Adopción):** se sigue la cantidad de locales registrados y el uso efectivo de la aplicación frente a lo previsto en el Estudio de mercado. Ante un desvío, el equipo evaluará alternativas como ofrecer una prueba piloto a gestores contables o consultores gastronómicos que manejen varios locales, para que sean el puente de confianza tecnológica con los dueños.

## 6. Conclusión

La gestión proactiva de estas amenazas no solo salvaguarda los recursos de Scandalo, sino que garantiza la entrega de un producto robusto y confiable. Los riesgos de efecto inmediato (fallas del OCR, brechas de seguridad y caídas del servicio) cuentan con planes de contingencia que permiten actuar sin demora, mientras que los de evolución gradual (cambios en las APIs externas y adopción del mercado) se siguen de cerca para corregir el plan a tiempo. Así, el equipo cuenta con una hoja de ruta clara para navegar la adversidad sin poner en jaque la continuidad del proyecto.

## Referencias

Gobbe, J. L. y Tua, D. (2025). Análisis de riesgos [Diapositivas de clase]. Cátedra Proyecto Final, Universidad Tecnológica Nacional, Facultad Regional Delta.
