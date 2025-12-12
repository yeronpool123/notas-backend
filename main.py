from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import uuid
import json
import os

app = FastAPI()

# Habilitar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Archivo donde guardaremos las notas
DB_FILE = "notas.json"

# Funciones para manejar el archivo JSON
def cargar_notas():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def guardar_notas(notas):
    with open(DB_FILE, "w") as f:
        json.dump(notas, f, indent=4)

# Modelos
class NotaCreate(BaseModel):
    titulo: str
    contenido: str

class Nota(NotaCreate):
    id: str

@app.get("/")
def home():
    return {"mensaje": "API de notas funcionando con JSON persistente"}

@app.get("/notas", response_model=List[Nota])
def listar_notas():
    return cargar_notas()

@app.post("/notas", response_model=Nota)
def crear_nota(nota: NotaCreate):
    notas = cargar_notas()
    nueva_nota = {
        "id": str(uuid.uuid4()),
        "titulo": nota.titulo,
        "contenido": nota.contenido
    }
    notas.append(nueva_nota)
    guardar_notas(notas)
    return nueva_nota

@app.delete("/notas/{nota_id}")
def eliminar_nota(nota_id: str):
    notas = cargar_notas()
    notas = [n for n in notas if n["id"] != nota_id]
    guardar_notas(notas)
    return {"mensaje": "Nota eliminada"}
