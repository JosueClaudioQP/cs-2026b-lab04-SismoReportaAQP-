"""Escenarios de HU-12 sobre la función publicada por el servidor MCP."""
from datetime import datetime
from types import SimpleNamespace

import pytest
from servidor_mcp import sismo_mcp as servidor


def fila(identificador, hora=12, **cambios):
    datos = dict(id=identificador, zona="Cayma", estado="RECIBIDO", nivel="SEVERO",
                 recibido=datetime(2026, 11, 2, hora), descripcion="Dato ficticio",
                 latitud=-16.37, longitud=-71.55)
    datos.update(cambios)
    return SimpleNamespace(**datos)


def consultar(monkeypatch, filas, limite=10):
    monkeypatch.setattr(servidor, "REPORTES", filas)
    return [item["id"] for item in servidor.prioridades(limite)["items"]]


def test_gravedad_antiguedad_y_desempate(monkeypatch):
    filas = [fila("L", 8, nivel="LEVE"), fila("B"), fila("A"), fila("C", 10)]
    assert consultar(monkeypatch, filas) == ["C", "A", "B", "L"]


def test_reintentos_antes_del_limite(monkeypatch):
    assert consultar(monkeypatch, [fila("A"), fila("A"), fila("B")], 2) == ["A", "B"]


@pytest.mark.parametrize("cambio", [dict(estado="ATENDIDO"), dict(longitud=-70), dict(descripcion="Otra")])
def test_colision_excluida_en_ambos_ordenes(monkeypatch, cambio):
    filas = [fila("A"), fila("B"), fila("A", **cambio), fila("A")]
    assert consultar(monkeypatch, filas) == ["B"]
    assert consultar(monkeypatch, filas[::-1]) == ["B"]


@pytest.mark.parametrize(("lat", "lon"), [
    (-16.5001, -71.55), (-16.2999, -71.55), (-16.40, -71.6501), (-16.40, -71.4499),
    (None, -71.55), (-16.40, None), (float("nan"), -71.55), (-16.40, float("inf")),
])
def test_exterior_o_sin_ubicacion(monkeypatch, lat, lon):
    filas = [fila("A", latitud=lat, longitud=lon), fila("B")]
    assert consultar(monkeypatch, filas) == ["B"]


def test_limites_inclusivos_y_estados(monkeypatch):
    filas = [fila("A", latitud=-16.5, longitud=-71.65, estado="ENCOLADO"),
             fila("B", latitud=-16.3, longitud=-71.45, estado="VERIFICADO"),
             fila("C", estado="BORRADOR"), fila("D", estado="ATENDIDO")]
    assert consultar(monkeypatch, filas) == ["A", "B"]
