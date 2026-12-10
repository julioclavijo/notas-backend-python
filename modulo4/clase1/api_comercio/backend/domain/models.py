from dataclasses import dataclass
from datetime import datetime, time
from enum import StrEnum

MAX_ENTERO = 2_147_483_647

class Rol(StrEnum):
    ADMIN = "admin"
    CLIENTE = "cliente"

@dataclass(frozen=True)
class Usuario:
    id:int
    nombre:str
    email:str
    rol:Rol
    activo:bool
    password_hash:str

@dataclass(frozen=True)
class Espacio:
    id: int
    nombre: str
    cupo: int
    hora_apertura: time
    hora_cierre: time
    activo: bool = True

@dataclass(frozen=True)
class Reserva:
    id: int
    usuario_id: int
    espacio_id: int
    inicio: datetime
    fin: datetime
    personas: int
    creada_en: datetime
    cancelada_en: datetime | None = None