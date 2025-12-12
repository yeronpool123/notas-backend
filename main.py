from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI()

class NotaCreate(BaseModel):
    titulo: str
    contenido: str

class Nota(NotaCreate):
    id: str

# "Base de datos" en memoria (por ahora)
notas_db: List[Nota] = []

@app.get("/")
def home():
    return {"mensaje": "API de notas funcionando"}

@app.get("/notas", response_model=List[Nota])
def listar_notas():
    return notas_db

@app.post("/notas", response_model=Nota)
def crear_nota(nota: NotaCreate):
    nueva_nota = Nota(id=str(uuid.uuid4()), **nota.dict())
    notas_db.append(nueva_nota)
    return nueva_nota

@app.delete("/notas/{nota_id}")
def eliminar_nota(nota_id: str):
    global notas_db
    notas_db = [n for n in notas_db if n.id != nota_id]
    return {"mensaje": "Nota eliminada"}
