import os
import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path
from typing import List

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

DB_PATH = Path("datos.db")
STATIC_DIR = Path("static")

IVA = 0.21  # IVA aplicado al costo de cada plato

# Facturas simuladas: nombre base del archivo -> {ingrediente: nuevo_costo}
# Solo cambia el ingrediente cuyo costo difiere del inicial.
FACTURAS = {
    "factura-ejemplo1": {"tomate": 2500.0},
    "factura-ejemplo2": {"queso mozzarella": 8000.0},
}

# Datos iniciales
PLATOS_INICIALES = [
    (1, "pizza mozzarella"),
    (2, "pizza napolitana"),
]

INGREDIENTES_INICIALES = [
    (1, "harina 000", "kg", 850.0),
    (2, "levadura", "kg", 6500.0),
    (3, "sal", "kg", 900.0),
    (4, "salsa de tomate", "kg", 2200.0),
    (5, "queso mozzarella", "kg", 7800.0),
    (6, "aceite de oliva", "L", 14500.0),
    (7, "aceitunas", "kg", 5600.0),
    (8, "tomate", "kg", 2400.0),
]

PLATO_INGREDIENTES_INICIALES = [
    (1, 1, 1, 0.250),
    (2, 1, 2, 0.010),
    (3, 1, 3, 0.005),
    (4, 1, 4, 0.100),
    (5, 1, 5, 0.250),
    (6, 1, 6, 0.015),
    (7, 1, 7, 0.050),
    (8, 2, 1, 0.250),
    (9, 2, 2, 0.010),
    (10, 2, 3, 0.005),
    (11, 2, 4, 0.100),
    (12, 2, 5, 0.250),
    (13, 2, 6, 0.020),
    (14, 2, 7, 0.050),
    (15, 2, 8, 0.150),
]


# Categoria por ingrediente y variaciones historicas (en %) que terminan en el costo inicial.
# Cada valor es el cambio respecto del precio anterior, de mas antiguo a mas reciente.
CATEGORIAS = {
    "harina 000": "Despensa",
    "levadura": "Despensa",
    "sal": "Despensa",
    "salsa de tomate": "Verduras",
    "queso mozzarella": "Lácteos",
    "aceite de oliva": "Aceites",
    "aceitunas": "Despensa",
    "tomate": "Verduras",
}

VARIACIONES_HISTORICAS = {
    "harina 000": [-1.5, 2.8, -0.9, 3.4, 1.2],
    "levadura": [1.0, 0.5, -0.8, 2.1, 1.5],
    "sal": [0.0, 1.1, 0.0, -0.5, 0.8],
    "salsa de tomate": [2.2, -1.4, 3.0, 1.8, -0.6],
    "queso mozzarella": [4.1, 2.5, -1.8, 3.9, 1.9],
    "aceite de oliva": [-2.0, 3.5, 6.2, -1.1, 4.0],
    "aceitunas": [0.8, -1.2, 1.5, 0.4, -0.3],
    "tomate": [5.5, -3.8, 4.2, -2.1, 3.0],
}

DIAS_ENTRE_PUNTOS = 15


def get_db():
    return sqlite3.connect(DB_PATH)


def init_db():
    with closing(get_db()) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS platos (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ingredientes (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL UNIQUE,
                unidad TEXT NOT NULL,
                costo REAL NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS plato_ingrediente (
                id INTEGER PRIMARY KEY,
                id_plato INTEGER NOT NULL,
                id_ingrediente INTEGER NOT NULL,
                cantidad REAL NOT NULL,
                FOREIGN KEY (id_plato) REFERENCES platos(id),
                FOREIGN KEY (id_ingrediente) REFERENCES ingredientes(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS historial_precios (
                id INTEGER PRIMARY KEY,
                id_ingrediente INTEGER NOT NULL,
                costo REAL NOT NULL,
                fecha TEXT NOT NULL,
                FOREIGN KEY (id_ingrediente) REFERENCES ingredientes(id)
            )
        """)
        conn.commit()


def generar_historial(id_ingrediente: int, nombre: str, costo_actual: float):
    # Reconstruye hacia atras los precios previos a partir del costo actual
    variaciones = VARIACIONES_HISTORICAS.get(nombre, [])
    precios = [costo_actual]
    for variacion in reversed(variaciones):
        precios.insert(0, round(precios[0] / (1 + variacion / 100), 2))
    hoy = date.today()
    total = len(precios)
    return [
        (
            id_ingrediente,
            precio,
            (hoy - timedelta(days=DIAS_ENTRE_PUNTOS * (total - 1 - i))).isoformat(),
        )
        for i, precio in enumerate(precios)
    ]


def seed():
    with closing(get_db()) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM platos")
        if cursor.fetchone()[0] > 0:
            return

        cursor.executemany(
            "INSERT INTO platos (id, nombre) VALUES (?, ?)", PLATOS_INICIALES
        )
        cursor.executemany(
            "INSERT INTO ingredientes (id, nombre, unidad, costo) VALUES (?, ?, ?, ?)",
            INGREDIENTES_INICIALES,
        )
        cursor.executemany(
            "INSERT INTO plato_ingrediente (id, id_plato, id_ingrediente, cantidad) VALUES (?, ?, ?, ?)",
            PLATO_INGREDIENTES_INICIALES,
        )
        for id_ing, nombre, _unidad, costo in INGREDIENTES_INICIALES:
            cursor.executemany(
                "INSERT INTO historial_precios (id_ingrediente, costo, fecha) VALUES (?, ?, ?)",
                generar_historial(id_ing, nombre, costo),
            )
        conn.commit()


def reset_data():
    with closing(get_db()) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM historial_precios")
        cursor.execute("DELETE FROM plato_ingrediente")
        cursor.execute("DELETE FROM ingredientes")
        cursor.execute("DELETE FROM platos")
        conn.commit()
    seed()


def calcular_costo_plato(id_plato: int, conn: sqlite3.Connection) -> float:
    cursor = conn.cursor()
    cursor.execute("""
        SELECT SUM(pi.cantidad * i.costo)
        FROM plato_ingrediente pi
        JOIN ingredientes i ON pi.id_ingrediente = i.id
        WHERE pi.id_plato = ?
    """, (id_plato,))
    row = cursor.fetchone()
    return row[0] if row[0] is not None else 0.0


def aplicar_iva(costo: float) -> float:
    return round(costo * (1 + IVA), 2)


def obtener_platos(conn: sqlite3.Connection) -> List[dict]:
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre FROM platos ORDER BY id")
    platos = []
    for id_plato, nombre in cursor.fetchall():
        cursor.execute("""
            SELECT i.id, i.nombre, i.unidad, i.costo, pi.cantidad
            FROM plato_ingrediente pi
            JOIN ingredientes i ON pi.id_ingrediente = i.id
            WHERE pi.id_plato = ?
            ORDER BY i.nombre
        """, (id_plato,))
        ingredientes = [
            {
                "id": row[0],
                "nombre": row[1],
                "unidad": row[2],
                "costo": row[3],
                "cantidad": row[4],
            }
            for row in cursor.fetchall()
        ]
        costo_sin_iva = calcular_costo_plato(id_plato, conn)
        platos.append({
            "id": id_plato,
            "nombre": nombre,
            "ingredientes": ingredientes,
            "costo_total_sin_iva": round(costo_sin_iva, 2),
            "costo_total": aplicar_iva(costo_sin_iva),
        })
    return platos


def obtener_ingredientes(conn: sqlite3.Connection) -> List[dict]:
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, unidad, costo FROM ingredientes ORDER BY id")
    ingredientes = []
    for id_ing, nombre, unidad, costo in cursor.fetchall():
        cursor.execute(
            "SELECT fecha, costo FROM historial_precios WHERE id_ingrediente = ? ORDER BY fecha, id",
            (id_ing,),
        )
        historial = [{"fecha": f, "costo": c} for f, c in cursor.fetchall()]
        anterior = historial[-2]["costo"] if len(historial) > 1 else costo
        variacion = round((costo - anterior) / anterior * 100, 1) if anterior else 0.0
        ingredientes.append({
            "id": id_ing,
            "nombre": nombre,
            "unidad": unidad,
            "costo": costo,
            "categoria": CATEGORIAS.get(nombre, "Otros"),
            "variacion": variacion,
            "ultima_actualizacion": historial[-1]["fecha"] if historial else None,
            "historial": historial,
        })
    return ingredientes


app = FastAPI(title="Prototipo Pizzería")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()
seed()


@app.get("/api/platos")
def listar_platos():
    with closing(get_db()) as conn:
        return {"platos": obtener_platos(conn)}


@app.get("/api/ingredientes")
def listar_ingredientes():
    with closing(get_db()) as conn:
        return {"ingredientes": obtener_ingredientes(conn)}


@app.post("/api/facturas")
def procesar_factura(archivo: UploadFile = File(...)):
    nombre_base = Path(archivo.filename).stem
    if nombre_base not in FACTURAS:
        raise HTTPException(
            status_code=400,
            detail=f"El archivo '{archivo.filename}' no se reconoce como una factura válida. "
                   f"Nombres aceptados: factura-ejemplo1, factura-ejemplo2",
        )

    cambios = FACTURAS[nombre_base]

    with closing(get_db()) as conn:
        platos_antes = {p["id"]: p["costo_total"] for p in obtener_platos(conn)}
        ingredientes_antes = {
            i["nombre"]: {"id": i["id"], "costo": i["costo"], "unidad": i["unidad"]}
            for i in obtener_ingredientes(conn)
        }

        ingredientes_detectados = []
        for nombre_ing in ["harina 000", "queso mozzarella", "tomate"]:
            info = ingredientes_antes[nombre_ing]
            nuevo_costo = cambios.get(nombre_ing, info["costo"])
            ingredientes_detectados.append({
                "id": info["id"],
                "nombre": nombre_ing,
                "unidad": info["unidad"],
                "costo_anterior": info["costo"],
                "costo_nuevo": nuevo_costo,
                "cambio": nuevo_costo - info["costo"],
            })
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE ingredientes SET costo = ? WHERE id = ?",
                (nuevo_costo, info["id"]),
            )
            if nuevo_costo != info["costo"]:
                cursor.execute(
                    "INSERT INTO historial_precios (id_ingrediente, costo, fecha) VALUES (?, ?, ?)",
                    (info["id"], nuevo_costo, date.today().isoformat()),
                )
        conn.commit()

        platos_despues = obtener_platos(conn)
        platos_comparados = [
            {
                "id": p["id"],
                "nombre": p["nombre"],
                "costo_anterior": platos_antes[p["id"]],
                "costo_nuevo": p["costo_total"],
                "cambio": round(p["costo_total"] - platos_antes[p["id"]], 2),
            }
            for p in platos_despues
        ]

    return {
        "archivo": archivo.filename,
        "ejemplo": nombre_base,
        "ingredientes_detectados": ingredientes_detectados,
        "platos": platos_comparados,
    }


@app.post("/api/reset")
def reset():
    reset_data()
    return {"mensaje": "Datos reiniciados a los valores iniciales"}


if STATIC_DIR.exists():
    app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")
