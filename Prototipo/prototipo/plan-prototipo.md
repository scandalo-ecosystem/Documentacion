# Plan de desarrollo del prototipo: platos, ingredientes y facturas

Stack: SQLite + back en Python con FastAPI + front en HTML y JavaScript plano.
Tiempo total estimado: 3 a 4 horas. Cada fase termina con algo que se puede probar.

## Estructura de carpetas

```
proto/
├── main.py        # API + creación de tablas + seed de datos
├── static/
│   └── index.html # platos, ingredientes y facturas
└── datos.db       # se genera solo
```

## Fase 0: Preparación (10 min)

- Crear la carpeta `proto/` con `main.py` y `static/index.html`.
- Instalar dependencias: `pip install fastapi uvicorn python-multipart` (`python-multipart` es necesario para recibir el archivo de la factura).
- Levantar con `uvicorn main:app --reload` y confirmar que `/docs` abre.

## Fase 1: Base de datos y datos de ejemplo (20 min)

- En `main.py`, una función `init_db()` que crea las 3 tablas con `CREATE TABLE IF NOT EXISTS`, con claves foráneas en `plato_ingrediente`.
- Una función `seed()` que carga datos solo si la base está vacía:
  - 3 a 5 platos (por ejemplo: pizza muzzarella, milanesa con puré, ensalada).
  - 8 a 10 ingredientes con unidad y costo inicial.
  - Las recetas en `plato_ingrediente`, con cantidades en la misma unidad que el costo (kg, litro, unidad).
- Ejecutar `init_db()` y `seed()` al arrancar la app.
- **Listo cuando**: abrís `datos.db` con DB Browser for SQLite y ves las 3 tablas con datos.

## Fase 2: API en FastAPI (40 min)

| Método | Ruta | Qué hace |
|---|---|---|
| GET | `/api/platos` | Platos con su lista de ingredientes y el costo total calculado (`SUM(cantidad × costo)`) |
| GET | `/api/ingredientes` | Lista de ingredientes con unidad y costo actual |
| POST | `/api/facturas` | Recibe el archivo, lo ignora y aplica la factura hardcodeada. Devuelve qué ingredientes cambiaron (costo anterior y nuevo) |
| POST | `/api/reset` | Vuelve a los datos iniciales, para repetir la demo cuantas veces quieras |

Detalles:

- La factura simulada es una constante al inicio de `main.py`: lista de `{ingrediente, precio}`.
- Conviene que `POST /api/facturas` devuelva también el costo de cada plato antes y después, así el front puede mostrar el impacto sin hacer cálculos.
- Al final, montar `static/` con `StaticFiles` para que `/` sirva el `index.html`.
- **Listo cuando**: desde `/docs` podés subir cualquier archivo y ver cambiar los costos.

## Fase 3: Front en HTML y JS plano (60 a 90 min)

Una sola página con tres bloques:

1. **Platos**: tarjetas o tabla con nombre, ingredientes y costo total.
2. **Ingredientes**: tabla con nombre, unidad y costo.
3. **Subir factura**: `<input type="file">` y botón "Procesar". Al enviar, `fetch` con `FormData` a `/api/facturas`.

Comportamiento clave para la demo:

- Mostrar un mensaje tipo "Escaneando factura..." durante 1 o 2 segundos antes de mostrar el resultado (puede ser un simple `setTimeout`).
- Después de procesar, mostrar una tabla de "ingredientes detectados" con precio anterior y nuevo, y recargar las listas de platos e ingredientes.
- Resaltar los costos que cambiaron (por ejemplo, con color verde o rojo según suba o baje).
- Botón "Reiniciar demo" que llama a `/api/reset`.

Para el estilo, Pico.css por CDN alcanza para que se vea prolijo con una sola línea.

## Fase 4: Prueba y ensayo de la demo (20 min)

- Probar el flujo completo: reset, mirar costos, subir factura, ver el antes y después.
- Elegir una factura de ejemplo (un PDF o foto cualquiera) para tener lista en la demo.
- Verificar que funciona arrancando desde cero (borrar `datos.db` y relanzar).
- Ensayar el guion de la presentación en 2 o 3 minutos.

## Guion sugerido para la demo

1. Mostrar los platos con sus costos actuales.
2. Subir la factura.
3. Mostrar los ingredientes "detectados" y sus nuevos precios.
4. Volver a los platos y señalar cómo cambió el costo de cada uno.
5. Aclarar que la lectura de la factura es simulada y que en el producto real sería OCR o IA.

## Qué dejar afuera

Autenticación, edición manual de platos e ingredientes desde la interfaz, validaciones complejas, tests automáticos, manejo de unidades distintas, historial de precios. Todo eso es del producto real, no de la prueba de concepto.
