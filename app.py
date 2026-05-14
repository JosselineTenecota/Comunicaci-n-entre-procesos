from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="API REST: Gestión de Tareas")

class Tarea(BaseModel):
    id: Optional[int] = None
    titulo: str
    descripcion: str
    completada: bool = False

db_tareas = {}
id_counter = 1

@app.get("/tareas")
def listar_tareas():
    return list(db_tareas.values())

@app.get("/tareas/{id}")
def obtener_tarea(id: int):
    if id not in db_tareas:
        raise HTTPException(status_code=404, detail=f"Tarea con ID {id} no encontrada.")
    return db_tareas[id]

@app.post("/tareas", status_code=status.HTTP_201_CREATED)
def crear_tarea(tarea: Tarea):
    global id_counter
    tarea.id = id_counter
    db_tareas[id_counter] = tarea
    id_counter += 1
    return {"mensaje": "Tarea creada exitosamente", "tarea": tarea}

@app.put("/tareas/{id}")
def completar_tarea(id: int):
    if id not in db_tareas:
        raise HTTPException(status_code=404, detail="No se pudo actualizar, ID inexistente...")
    db_tareas[id].completada = True
    return {"mensaje": f"Tarea {id} marcada como completada", "tarea": db_tareas[id]}

@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):
    if id not in db_tareas:
        raise HTTPException(status_code=404, detail="No se pudo eliminar, ID inexistente...")
    del db_tareas[id]
    return {"mensaje": f"Tarea {id} eliminada correctamente"}