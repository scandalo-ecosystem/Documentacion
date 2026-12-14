# Prototipo: gestión de costos de pizzería

Prototipo de demostración para mostrar el cálculo automático de costos de platos a partir de ingredientes y la simulación de lectura de facturas.

## Stack

- **Backend**: Python + FastAPI
- **Base de datos**: SQLite
- **Frontend**: HTML + JavaScript plano + Pico.css
- **Contenedorización**: Docker + Docker Compose

## Funcionalidad

- Muestra platos con sus ingredientes y costo total calculado (`cantidad × costo`).
- Muestra el listado de ingredientes con categoría, costo actual, variación, mini gráfico de tendencia y última actualización.
- Permite ver el historial de precios de cada ingrediente (gráfico y tabla de cambios). Cada factura procesada agrega un nuevo punto al historial.
- Permite subir una factura simulada. El sistema detecta los ingredientes y aplica los nuevos precios.
- Calcula el impacto de la factura en el costo de cada plato.
- Permite reiniciar los datos a los valores iniciales.

## Facturas simuladas

El archivo que se sube es decorativo. La acción depende del nombre del archivo:

| Archivo | Ingredientes detectados | Ingrediente que sube | Impacto |
|---|---|---|---|
| `factura-ejemplo1.*` | harina 000, queso mozzarella, tomate | tomate: $2.400 → $2.500/kg | Sube solo la pizza napolitana |
| `factura-ejemplo2.*` | harina 000, queso mozzarella, tomate | queso mozzarella: $7.800 → $8.000/kg | Suben ambas pizzas |

Cualquier otro nombre devuelve un error indicando que no es una factura válida.

## Estructura

```
.
├── main.py              # API + base de datos + seed
├── static/
│   └── index.html       # Interfaz web
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Cómo levantar el proyecto

### Requisitos

- Docker Desktop instalado y corriendo.
- Docker Compose disponible.

### Pasos

1. Clonar o ubicarse en la carpeta raíz del proyecto.

2. Ejecutar:

```bash
docker compose up -d --build
```

3. Abrir en el navegador:

```
http://localhost:8000/
```

La base de datos se genera automáticamente al iniciar y se carga con los datos iniciales.

## Cómo usar la demo

1. Abrir `http://localhost:8000/`.
2. Por defecto se muestra la sección **Platos** con los costos iniciales.
3. Ir a **Cargar documento**.
4. Subir un archivo llamado `factura-ejemplo1.jpg` o `factura-ejemplo2.jpg`.
5. Esperar 2 segundos mientras se simula el escaneo.
6. Revisar el resultado con los ingredientes detectados y el impacto en cada plato.
7. Volver a **Platos** para ver los costos actualizados.
8. Usar **Reiniciar demo** para volver a los valores iniciales.

## Cómo detener el proyecto

Para detener y eliminar el contenedor:

```bash
docker compose down
```

Para detenerlo sin eliminarlo (sigue visible en Docker Desktop):

```bash
docker compose stop
```

Para volver a levantarlo:

```bash
docker compose start
```

## Endpoints de la API

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/platos` | Lista de platos con ingredientes y costo total |
| GET | `/api/ingredientes` | Lista de ingredientes con unidad, costo, categoría, variación e historial de precios |
| POST | `/api/facturas` | Procesa un archivo de factura simulada |
| POST | `/api/reset` | Vuelve a los datos iniciales |

## Notas

- La base de datos no persiste entre ejecuciones del contenedor. Cada vez que se levanta, arranca desde cero con los datos iniciales.
- La lectura de la factura es simulada. En un producto real se reemplazaría por OCR o IA.
- El frontend está pensado para uso en escritorio.
