from dataclasses import replace
from datetime import datetime, time
from zoneinfo import ZoneInfo

from backend.domain.errors import Conflicto, NoEncontrado
from backend.domain.models import Espacio, Reserva
from backend.domain.ports import UnidadTrabajo


ZONA = ZoneInfo("America/Bogota")

def listar(uow: UnidadTrabajo, activos: bool, offset: int, limite: int) -> list[Espacio]:
    with uow() as datos:
        return datos.espacios(activos, offset, limite)

def consultar(uow: UnidadTrabajo, id_: int, activos: bool) -> Espacio:
    with uow() as datos:
        espacio = datos.espacio(id_)
        if espacio is None or (activos and not espacio.activo):
            raise NoEncontrado("Espacio no disponible")
        return espacio

def registrar(uow: UnidadTrabajo, nombre: str, cupo: int, hora_apertura: time, hora_cierre: time, activo: bool) -> Espacio:
    with uow() as datos:
        return datos.guardar_espacio(Espacio(0, nombre, cupo, hora_apertura, hora_cierre, activo))

def _ocupacion_maxima(reservas: list[Reserva]) -> int:
    # Calcula la ocupación máxima de personas en un espacio basado en reservas solapadas en el tiempo
    eventos = []
    for reserva in reservas:
        eventos.append((reserva.inicio, reserva.personas))
        eventos.append((reserva.fin, -reserva.personas))

    eventos.sort(key=lambda evento: (evento[0], evento[1]))

    actual = maximo = 0
    for _, delta in eventos:
        actual += delta
        maximo = max(maximo, actual)

    return maximo

def _cabe_en_horario(inicio: datetime, fin: datetime, apertura: time, cierre: time) -> bool:
    local_inicio = inicio.astimezone(ZONA)
    local_fin = fin.astimezone(ZONA)
    if local_inicio.date() != local_fin.date():
        return False
    return apertura <= local_inicio.time() and local_fin.time() <= cierre

def actualizar(uow: UnidadTrabajo, id_: int, cambios: dict) -> Espacio:
    with uow() as datos:
        espacio = datos.espacio(id_, bloquear=True)
        if espacio is None:
            raise NoEncontrado("Espacio no disponible")
        if not espacio.activo:
            raise Conflicto("Espacio inactivo")

        nuevo = replace(espacio, **cambios)

        if nuevo.hora_apertura >= nuevo.hora_cierre:
            raise Conflicto("La hora de apertura debe ser anterior a la de cierre")

        activas = datos.reservas_activas(espacio.id)

        if _ocupacion_maxima(activas) > nuevo.cupo:
            raise Conflicto("El cupo queda por debajo de las reservas activas")

        fuera_de_horario = any(
            not _cabe_en_horario(reserva.inicio, reserva.fin, nuevo.hora_apertura, nuevo.hora_cierre)
            for reserva in activas
        )

        if fuera_de_horario:
            raise Conflicto("Hay reservas activas fuera del nuevo horario")

        return datos.guardar_espacio(nuevo)


def desactivar(uow: UnidadTrabajo, id_: int) -> None:
    with uow() as datos:
        espacio = datos.espacio(id_, bloquear=True)
        if espacio is None:
            raise NoEncontrado("Espacio no disponible")
        if espacio.activo:
            datos.guardar_espacio(replace(espacio, activo=False))