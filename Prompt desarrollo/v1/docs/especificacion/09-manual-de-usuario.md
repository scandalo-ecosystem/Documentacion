# Manual de usuario

## 1. Introducción

Este manual explica cómo usar **Scandalo**, paso a paso, desde la creación de la cuenta hasta el envío de un pedido a un proveedor. Está escrito para quienes trabajan en el local: el dueño, el encargado de compras y el personal de cocina. No hace falta saber de sistemas ni de costos para seguirlo.

Las pantallas son las del diseño en Figma presentado en Dominio y requerimientos. Todas usan el mismo ejemplo: un restaurante, «Donato Resto», con un segundo local, «Donato Delivery». Los nombres, precios y porcentajes son de ejemplo.

El manual sigue el orden del menú lateral. Cada sección indica, cuando corresponde, qué rol puede usar la función y si es del plan avanzado. La sección 12 reúne los mensajes que puede mostrar la aplicación y qué hacer en cada caso.

## 2. Antes de empezar

### 2.1 Qué se necesita

- **Sin instalación:** Scandalo es una aplicación web: no se instala. Se abre desde el navegador, escribiendo la dirección **scandalo.com.ar** o desde un acceso guardado en favoritos.
- **Navegador:** Funciona en las dos últimas versiones de Chrome, Edge, Firefox y Safari, en computadoras y en celulares. En el celular las pantallas se acomodan en una sola columna.
- **Conexión:** Hace falta conexión a Internet. Las fotos de los comprobantes se suben desde la cámara del celular, así que conviene tener datos móviles o wifi en el lugar donde se reciben las compras.
- **Cuenta:** Una dirección de correo electrónico, o una cuenta de Google.

### 2.2 Planes y roles

Lo que cada persona ve depende del plan del negocio y del rol que tiene en él. El **plan básico** incluye la carga de comprobantes, los insumos y sus precios, los platos con su escandallo, las alertas y el dashboard, para un solo usuario. El **plan avanzado** suma los pedidos a proveedores, el control de stock, los reportes en Excel y hasta 5 usuarios con roles. Las funciones del plan avanzado aparecen con la etiqueta «Plan avanzado»; en un negocio con plan básico se ven bloqueadas.

| Rol | Qué puede hacer |
|---|---|
| Dueño | Todo: datos del negocio, plan, usuarios, márgenes objetivo, precios de carta, configuración de alertas y reportes. Quien crea el negocio es su Dueño. |
| Encargado | El trabajo diario: cargar y confirmar comprobantes, proveedores, insumos, recetas, stock y pedidos; consultar alertas y reportes. No cambia precios de carta ni márgenes objetivo, no administra usuarios y no recibe las alertas de margen. |
| Cocinero | Consultar las recetas, sin costos ni precios, y registrar mermas y ajustes de stock. |

## 3. Cuenta y acceso

### 3.1 Crear una cuenta

En la pantalla de ingreso (Figura 3), tocar «Creá una ahora». Se abre el registro (Figura 1), que ofrece dos formas de crear la cuenta:

![Figura 1](figuras/09-manual-de-usuario/figura-01.png)

*Figura 1. Crear una cuenta.*

- **Con correo:** completar el correo y una contraseña de al menos 8 caracteres, con letras y números. Scandalo envía un correo de verificación: hay que abrirlo y tocar el enlace para activar la cuenta.
- **Con Google:** tocar «Continuar con Google» y elegir la cuenta. Scandalo toma solo el nombre, el correo y la foto de perfil.

En los dos casos hay que aceptar los Términos y Condiciones y la Política de Privacidad.

### 3.2 Dar de alta el negocio

La primera vez que se ingresa, Scandalo pide los datos del negocio (Figura 2):

![Figura 2](figuras/09-manual-de-usuario/figura-02.png)

*Figura 2. Dar de alta el negocio.*

- **1.** Escribir el nombre del negocio (obligatorio).
- **2.** Elegir el rubro: restaurante, bar, cafetería, rotisería, food truck, viandas u otro.
- **3.** Cargar el CUIT (opcional; la aplicación controla que sea válido).
- **4.** Confirmar la moneda (pesos argentinos, salvo que se elija otra) y elegir el plan, básico o avanzado.
- **5.** Guardar. Quien da de alta el negocio queda como su Dueño y pasa al dashboard.

### 3.3 Ingresar

![Figura 3](figuras/09-manual-de-usuario/figura-03.png)

*Figura 3. Pantalla de ingreso.*

- **1.** Tocar «Continuar con Google», o escribir el correo electrónico y la contraseña. «Mostrar» deja ver la contraseña escrita.
- **2.** Marcar «Recordarme» para que la sesión siga abierta en ese dispositivo.
- **3.** Tocar «Ingresar».

Si el correo o la contraseña no son correctos, aparece «Correo o contraseña incorrectos.». **Después de 5 intentos fallidos seguidos, el ingreso se bloquea por 15 minutos**, como protección de la cuenta. Si se olvidó la contraseña, conviene recuperarla antes de seguir probando.

### 3.4 Recuperar la contraseña

- **1.** En la pantalla de ingreso, tocar «¿Olvidaste tu contraseña?».
- **2.** Escribir el correo de la cuenta.
- **3.** Abrir el correo que envía Scandalo y tocar el enlace, que vale por una hora.
- **4.** Escribir la contraseña nueva y guardarla.

### 3.5 Elegir el negocio

Quien trabaja en más de un negocio, al ingresar ve la lista para elegir con cuál trabajar. Después puede cambiar en cualquier momento desde el menú lateral, debajo de «Dashboard» (en el ejemplo, «Donato Resto» y «Donato Delivery»), o desde el selector de la parte superior en el celular. Todos los datos que se ven corresponden al negocio elegido.

### 3.6 Cerrar sesión

Tocar el ícono de salida, a la derecha del nombre del usuario, al pie del menú lateral. Conviene hacerlo siempre en computadoras compartidas.

## 4. Navegación

En la computadora, el menú lateral está siempre visible. Arriba muestra el logo y los negocios del usuario; debajo de «Administración», las secciones de trabajo; y al pie, el nombre, el rol y el botón para cerrar sesión. La sección abierta se marca en naranja.

| Opción del menú | Para qué sirve | Plan |
|---|---|---|
| Dashboard | Resumen del negocio: costos, food cost, precios, alertas y recomendaciones. | Todos los planes |
| Negocios (Donato Resto, Donato Delivery) | Cambia el negocio con el que se trabaja. | Todos los planes |
| Insumos | Ingredientes, precios vigentes, historial y stock. | Stock: avanzado |
| Proveedores | Proveedores, insumos de cada uno y pedidos. | Pedidos: avanzado |
| Menú | Platos, escandallos, precio de carta e importación de la carta. | Todos los planes |
| Facturas | Carga, revisión y listado de facturas y remitos. | Todos los planes |
| Reportes y alertas | Avisos, configuración de alertas y reportes en Excel. | Reportes: avanzado |

En el celular, el menú pasa a una barra inferior con las cuatro secciones de uso diario: **Inicio, Facturas, Menú y Alertas** (Figura 5). La campana de la parte superior indica si hay alertas sin leer.

## 5. Dashboard

Es la primera pantalla después de ingresar. Resume el estado del negocio en el período elegido arriba a la derecha (por defecto, los últimos 30 días).

![Figura 4](figuras/09-manual-de-usuario/figura-04.png)

*Figura 4. Dashboard.*

- **Indicadores:** costo promedio por plato, food cost promedio (qué parte del precio se va en insumos), precio promedio de venta y cantidad de platos analizados, cada uno con su variación respecto del mes anterior.
- **Evolución del costo:** gráfico con la evolución del costo de los insumos; «Ver historico insumos» abre la lista de Insumos.
- **Alertas:** las últimas alertas; la flecha de cada una lleva a la pantalla afectada y «Ver todas las alertas» abre Reportes y alertas.
- **Platos con mejor margen:** los platos con mejor margen, con su costo, precio y margen; «Ver menú completo» abre el Menú.
- **Recomendaciones:** sugerencias de precio para mejorar un margen, o avisos de un insumo que subió. «Ver simulación» abre el simulador del plato y «Revisar platos», los platos afectados.

## 6. Facturas y remitos

Cargar los comprobantes de compra es lo que mantiene los costos al día. Scandalo lee la foto o el PDF, propone los datos y el usuario los controla antes de confirmar: ningún precio cambia sin esa confirmación. Pueden hacerlo el Dueño y el Encargado.

### 6.1 Cargar un comprobante desde el celular

![Figura 5](figuras/09-manual-de-usuario/figura-05.png)

*Figura 5. Cargar comprobante en el celular.*

- **1.** Abrir **Facturas** en la barra inferior.
- **2.** Elegir el tipo: **Factura**, **Remito** o **Menú** (la carta del local, ver sección 8.5).
- **3.** Tocar **Sacar foto** y fotografiar el comprobante entero, derecho y sin reflejos. También se puede tocar **Elegir archivo** para subir un JPG, PNG o PDF de hasta 10 MB.
- **4.** Elegir el proveedor solo si se quiere: Scandalo lo detecta al leer el comprobante.

El comprobante aparece en «Últimas cargas» con el estado «En proceso» y se puede seguir usando la aplicación. En general, en menos de un minuto pasa a «Por revisar» y llega un aviso. Se pueden subir hasta 10 archivos por vez.

### 6.2 Lista de facturas

![Figura 6](figuras/09-manual-de-usuario/figura-06.png)

*Figura 6. Facturas.*

En la computadora, la pantalla Facturas permite subir un archivo con «Seleccionar archivo» o con «+ Nueva factura», y muestra el gasto del mes por categoría. La tabla lista cada comprobante con su proveedor, CUIT, fecha, total, estado y origen (PDF o imagen). Las pestañas filtran por estado, el buscador encuentra un comprobante por número o proveedor y «Filtros» acota por fecha y proveedor. El ícono del ojo abre el detalle. Los estados son:

| Estado | Qué significa |
|---|---|
| En proceso | El archivo se está leyendo. Se puede seguir usando la aplicación. |
| Por revisar | La lectura terminó; falta que el usuario controle los datos y confirme. |
| Confirmado | Los precios, el historial y el stock ya se actualizaron. |
| Con error | No se pudo leer el comprobante, o no parece una factura ni un remito. Se puede cargar a mano. |
| Anulado | Se deshizo la confirmación: el stock y los costos volvieron a los valores anteriores. |

### 6.3 Revisar y confirmar

![Figura 7](figuras/09-manual-de-usuario/figura-07.png)

*Figura 7. Revisar factura.*

- **1.** Abrir el comprobante «Por revisar» desde la lista, desde «Últimas cargas» o desde la alerta.
- **2.** Comparar los datos leídos con la imagen de la izquierda: proveedor, CUIT, número, fecha y total. «Ver original» muestra el archivo completo y «Rotar imagen» la endereza. Cualquier dato se puede corregir.
- **3.** Revisar los ítems. Los que dicen «Coincide con tu insumo» ya están vinculados. Los marcados «Sin vincular: revisar» necesitan que se elija el insumo en la lista desplegable, o que se cree uno nuevo. Si un ítem no es un insumo (por ejemplo, artículos de limpieza), se lo deja afuera y no cuenta para los costos.
- **4.** Leer el recuadro naranja, que indica qué precios van a cambiar.
- **5.** Tocar **Confirmar factura**.

Al confirmar, Scandalo actualiza el precio de los insumos, guarda el historial, suma el stock (plan avanzado), recalcula todos los platos que los usan y genera las alertas que correspondan. «Guardar borrador» permite terminar la revisión más tarde y «Descartar» la abandona sin cambiar nada. Si el comprobante ya se había cargado, la aplicación lo avisa y no deja confirmarlo de nuevo.

### 6.4 Cargar un comprobante a mano

Cuando no hay foto, o la lectura falló, se puede cargar el comprobante completando el formulario: proveedor, número, fecha, total e ítems con su cantidad y precio. Después se revisa y confirma igual que uno leído.

### 6.5 Anular un comprobante

Desde el detalle de un comprobante confirmado, en el menú de tres puntos, elegir «Anular». El comprobante queda «Anulado», el stock se descuenta y cada insumo vuelve al precio que tenía antes. No se borra: queda en la lista para consultarlo.

## 7. Insumos

![Figura 8](figuras/09-manual-de-usuario/figura-08.png)

*Figura 8. Insumos.*

La pantalla lista los insumos del negocio con su categoría, unidad, precio actual, variación, un gráfico chico de la evolución y la fecha de la última actualización. Se puede buscar, filtrar por categoría y cambiar entre vista de lista y de cuadrícula. A la derecha se resume cuántos precios subieron, bajaron o siguen igual en los últimos 30 días, y cuáles aumentaron más.

### 7.1 Agregar o editar un insumo

- **1.** Tocar **+ Nuevo insumo** (arriba) o **Nuevo insumo** en «Carga manual» (abajo).
- **2.** Completar el nombre, la categoría (carnes, pescados, lácteos, verduras, huevos, aceites, despensa, bebidas u otros), la unidad (kg, g, L, ml o unidad) y el precio.
- **3.** En el plan avanzado, indicar también el stock mínimo y el stock deseado, que se usan para sugerir pedidos.
- **4.** Guardar.

Para editar o eliminar un insumo se usa el menú de tres puntos de su fila. Un insumo que está en alguna receta no se puede eliminar: la aplicación indica en qué platos está.

### 7.2 Actualizar precios e historial

Los precios se actualizan solos con cada factura confirmada. Si hace falta cambiar uno a mano (por ejemplo, por una compra sin comprobante), se usa **Actualizar**, en «Actualizar precios»; el cambio queda en el historial como ajuste manual. «Importar» lleva a la carga de una factura. Al abrir un insumo se ve su historial: cada precio, la variación y el proveedor de cada compra, en tabla y en gráfico.

### 7.3 Stock, ventas y mermas (plan avanzado)

- **Entradas:** se suma solo al confirmar una factura o un remito.
- **Ventas del día:** al final del día se registra cuántas unidades se vendieron de cada plato; Scandalo descuenta del stock lo que usa la receta de cada uno.
- **Mermas y ajustes:** las pérdidas (vencimiento, rotura u otras) y los recuentos físicos se registran con su motivo. Pueden hacerlo también los cocineros.

Cuando un insumo queda por debajo del stock mínimo, aparece la alerta «Stock bajo», con un acceso directo para armar el pedido.

## 8. Menú y escandallo

![Figura 9](figuras/09-manual-de-usuario/figura-09.png)

*Figura 9. Menú.*

El Menú muestra los platos como tarjetas con su categoría, estado, costo, precio y margen. El margen se pinta en verde cuando es bueno y en naranja o rojo cuando es bajo. Los botones de arriba filtran por categoría y la columna derecha destaca los platos con menor y mayor margen.

### 8.1 Crear un plato

- **1.** Tocar **+ Nuevo plato** o «Nuevo plato» al pie de la lista.
- **2.** Escribir el nombre, elegir la categoría e indicar cuántas porciones rinde la receta. La foto es opcional (JPG o PNG de hasta 10 MB).
- **3.** Indicar el margen objetivo, entre 0% y 95% (el Dueño).
- **4.** Agregar los insumos con **+ Agregar insumo**: para cada uno, la cantidad bruta (la que se compra, antes de limpiar o cocinar) y, si se quiere, el porcentaje de merma.
- **5.** Tocar **Guardar cambios**.

Las cantidades pueden cargarse en otra unidad que la del insumo (por ejemplo, gramos de un insumo que se compra por kilo): Scandalo hace la conversión.

Un plato que sale de la carta se puede marcar como inactivo: conserva su receta y su historial, pero deja de generar alertas y no aparece en las ventas del día.

### 8.2 Leer el escandallo

![Figura 10](figuras/09-manual-de-usuario/figura-10.png)

*Figura 10. Escandallo de un plato.*

Arriba se ven cuatro datos: el **costo por porción**, con su variación de los últimos 30 días; el **precio de carta**; el **margen real**, comparado con el objetivo; y el **precio sugerido**, el que daría exactamente el margen objetivo. La tabla detalla cada insumo con su cantidad, unidad, costo unitario, peso en el costo total y costo. A la derecha, el gráfico muestra qué insumos pesan más.

En el ejemplo, la milanesa napolitana cuesta $ 3.820 por porción. Con un margen objetivo del 65%, el precio sugerido es $ 3.820 ÷ 0,35 = $ 10.914. Como se vende a $ 12.500, el margen real es del 69,4%, dentro del objetivo. Cada vez que se confirma una factura con un insumo de la receta, estos números se recalculan solos.

### 8.3 Cambiar el precio de carta (Dueño)

- **1.** En «Simular precio», escribir el nuevo precio de carta.
- **2.** Ver cómo quedarían el margen y el food cost antes de aplicarlo: en el ejemplo, con $ 13.500 el margen sube al 71,7%.
- **3.** Tocar **Aplicar precio de carta** para guardarlo.

### 8.4 Duplicar un plato

«Duplicar» copia un plato con su receta, para crear una variante (por ejemplo, otro tamaño) sin cargar todo de nuevo.

### 8.5 Importar la carta desde un menú (Dueño)

- **1.** Tocar «Importar desde imagen» en el Menú, o elegir «Menú» al cargar un comprobante.
- **2.** Subir una foto o un PDF de la carta del local.
- **3.** Revisar la lista de platos y precios que leyó Scandalo y corregir lo necesario.
- **4.** Confirmar. Los platos se crean con su precio de carta y sin receta; después hay que completar el escandallo de cada uno.

### 8.6 Recetas para la cocina

Los usuarios con rol Cocinero ven las recetas con sus insumos y cantidades, sin costos ni precios. Sirven como ficha técnica para preparar cada plato siempre igual.

## 9. Proveedores y pedidos

### 9.1 Proveedores

En **Proveedores** se cargan la razón social, el CUIT, el teléfono de WhatsApp y el correo de cada proveedor. También se pueden anotar su rubro y observaciones, como los días de reparto. No hace falta cargarlos de antemano: al confirmar una factura de un proveedor nuevo, se crea con los datos leídos. Scandalo también registra qué insumos compra el negocio a cada uno. Un proveedor con comprobantes no se elimina, se desactiva.

![Figura 11](figuras/09-manual-de-usuario/figura-11.png)

*Figura 11. Proveedores.*

- **1.** Tocar «+ Nuevo proveedor» para cargar uno, o buscarlo por razón social o CUIT.
- **2.** Elegir un proveedor de la lista: a la derecha aparecen sus datos de contacto, los insumos que se le compran y sus últimos comprobantes.
- **3.** Desde ahí se edita, se desactiva o, en el plan avanzado, se le arma un pedido con «Nuevo pedido».

Debajo de la lista, el gráfico compara lo que se le compró a cada proveedor en el último mes.

### 9.2 Armar y enviar un pedido (plan avanzado)

![Figura 12](figuras/09-manual-de-usuario/figura-12.png)

*Figura 12. Nuevo pedido.*

- **1.** Desde Proveedores, o desde la alerta de stock bajo con «Armar pedido», abrir un pedido nuevo.
- **2.** Elegir el proveedor, el día de entrega y la forma de pago.
- **3.** Revisar los insumos sugeridos: son los que están por debajo del mínimo, con la cantidad que falta para llegar al stock deseado. Se puede cambiar cualquier cantidad, destildar un insumo o sumar otro con «+ Agregar insumo».
- **4.** Agregar observaciones si hace falta, como el horario o la puerta de entrega.
- **5.** Controlar el mensaje en la «Vista previa del mensaje».
- **6.** Tocar **Enviar por WhatsApp**, que abre WhatsApp con el mensaje listo para enviar desde la cuenta del usuario, o **Enviar por correo**.

El total es estimado: usa el último precio pagado por cada insumo, y el importe final sale de la factura del proveedor. «Guardar borrador» deja el pedido para enviarlo después. Una vez enviado, queda como «Enviado», con la fecha y el canal.

### 9.3 Recibir el pedido

Cuando llega la mercadería, se carga el remito o la factura como cualquier comprobante (sección 6). Al confirmarlo, Scandalo registra lo recibido, muestra las diferencias con lo pedido y marca el pedido como completado. Los últimos pedidos a cada proveedor se ven a la derecha de la pantalla del pedido.

## 10. Reportes y alertas

![Figura 13](figuras/09-manual-de-usuario/figura-13.png)

*Figura 13. Reportes y alertas.*

### 10.1 Alertas

Scandalo avisa cuando algo necesita atención. Las alertas se ordenan por severidad (**Alta**, **Media** o **Baja**) y cada una tiene un botón que lleva a lo que hay que revisar:

- **Aumento de precio:** cuando el precio de un insumo sube el 5% o más (el umbral se puede cambiar). Lleva a los platos afectados.
- **Margen debajo del objetivo:** cuando un plato queda por debajo de su margen objetivo; es más grave si queda a más de 10 puntos. Lleva al escandallo. Solo la ve el Dueño.
- **Stock bajo:** cuando un insumo baja del mínimo (plan avanzado). Lleva a armar el pedido.
- **Comprobantes:** cuando termina la lectura de un comprobante o hubo un error. Lleva a la revisión.

Las pestañas filtran por estado y severidad. Una alerta se puede marcar como leída o como resuelta; «Marcar todas leídas» limpia la bandeja de una vez. El recuadro «Resumen» cuenta las alertas de cada severidad.

### 10.2 Configurar las alertas (Dueño)

En «Configurar alertas» se activa o desactiva cada tipo de aviso (los de comprobantes están siempre activos), se cambia el porcentaje de aumento que dispara la alerta y se activa el **resumen diario por correo**, que llega todos los días con las alertas más importantes. Cada usuario puede dejar de recibir ese correo desde su perfil.

### 10.3 Reportes (plan avanzado)

La pestaña «Reportes» muestra, para el período elegido, la evolución del costo y del margen de cada plato, la de los precios de los insumos y las compras por proveedor, en gráfico y en tabla. En «Reportes en Excel», la flecha de cada reporte lo descarga como planilla.

## 11. Cuenta y negocio

### 11.1 Perfil

![Figura 14](figuras/09-manual-de-usuario/figura-14.png)

*Figura 14. Perfil.*

Tocando el nombre, al pie del menú lateral, se puede cambiar el nombre y la contraseña, desactivar el resumen diario por correo, descargar los datos personales y eliminar la cuenta. Si el usuario es el único Dueño de un negocio, antes de eliminar su cuenta tiene que asignar otro Dueño o eliminar el negocio.

### 11.2 Usuarios del negocio (Dueño, plan avanzado)

![Figura 15](figuras/09-manual-de-usuario/figura-15.png)

*Figura 15. Usuarios del negocio.*

- **1.** Abrir la configuración del negocio (desde el perfil, tocando el negocio) y elegir la pestaña «Usuarios».
- **2.** Invitar a una persona con su correo y elegir el rol: Encargado o Cocinero.
- **3.** La persona recibe un correo y acepta la invitación desde el enlace, que vence a los 7 días.

Desde la misma lista se cambia el rol de un usuario o se le quita el acceso. El plan avanzado admite hasta 5 usuarios por negocio, y siempre tiene que haber al menos un Dueño.

### 11.3 Plan del negocio

El Dueño ve el plan vigente en la configuración del negocio. Si el negocio pasa del plan avanzado al básico, los datos de stock, pedidos y reportes no se pierden: quedan solo para consulta. El pago de la suscripción se gestiona fuera de la aplicación.

## 12. Mensajes y solución de problemas

La tabla reúne los mensajes que puede mostrar Scandalo, dónde aparecen y qué hacer. Los que están entre comillas aparecen con ese texto.

| Mensaje | Cuándo aparece | Qué hacer |
|---|---|---|
| “Ya existe una cuenta con ese correo. Iniciá sesión o recuperá tu contraseña.” | Al crear la cuenta | Ingresar con ese correo o usar “¿Olvidaste tu contraseña?”. |
| “No pudimos ingresar con Google. Intentá nuevamente.” | Ingreso con Google | Aceptar los permisos que pide Google y revisar la conexión. |
| “Correo o contraseña incorrectos.” | Ingreso con correo | Revisar los datos; con “Mostrar” se ve la contraseña escrita. |
| Cuenta bloqueada por 15 minutos | Después de 5 intentos fallidos seguidos | Esperar 15 minutos o recuperar la contraseña. |
| Cuenta sin verificar | Ingreso con correo | Abrir el correo de verificación o pedir que se reenvíe. |
| “El archivo debe ser JPG, PNG o PDF de hasta 10 MB.” | Carga de comprobantes | Sacar la foto de nuevo o achicar el PDF. |
| “No parece una factura ni un remito” | Lectura del comprobante | Descartarlo, o cargarlo a mano si es correcto. |
| Aviso de error de lectura | Lectura del comprobante (después de 3 intentos) | Cargar el comprobante a mano, o subir una foto más nítida. |
| “Este comprobante ya fue cargado el dd/mm/aaaa” | Al confirmar un comprobante | No hace falta cargarlo de nuevo; buscarlo en Facturas. |
| Aviso de total distinto de la suma de los ítems | Al revisar un comprobante | Controlar cantidades y precios; se puede confirmar igual. |
| Ingrediente usado en platos | Al eliminar un insumo | Quitarlo antes de las recetas indicadas, o dejarlo como está. |
| Pedido de teléfono o correo del proveedor | Al enviar un pedido | Completar el dato en Proveedores y volver a enviar. |
| “No pudimos enviar el correo. Probá de nuevo o usá WhatsApp.” | Al enviar un pedido por correo | Reintentar o enviarlo por WhatsApp; el pedido sigue en Borrador. |
| Función del plan avanzado | Pedidos, stock, reportes y usuarios | El Dueño puede cambiar el plan del negocio. |

Para que la lectura de los comprobantes salga bien, la foto tiene que mostrar el comprobante entero, derecho, con buena luz y sin reflejos. Si un dato se lee mal, se corrige en la revisión: ningún precio cambia hasta que el usuario confirma.

## 13. Conclusión

Con este manual, cualquier persona del local puede usar Scandalo sin capacitación previa: crear la cuenta, cargar los comprobantes con una foto, controlar los costos de cada plato y decidir el precio de carta con datos actualizados. Los pasos siguen los casos de uso de Dominio y requerimientos, los mensajes son los definidos en sus requisitos y las pantallas son las del diseño en Figma.

Es la última etapa de la Parte 2. El manual se actualiza junto con la aplicación: cuando una función o una pantalla cambie, se reemplazan los pasos y sus figuras.
