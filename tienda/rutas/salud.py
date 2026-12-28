from fastapi import APIRouter, Depends, HTTPException
from tienda.dependencias import obtener_sesion
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

router = APIRouter()

@router.get("/salud")
def verificar_salud(session = Depends(obtener_sesion)):

    try:
        session.execute(text("SELECT now()"))
    except OperationalError:
        raise HTTPException(status_code=503, detail="No fue posible conectarse con la base")

    return  {"estado": "ok"}
