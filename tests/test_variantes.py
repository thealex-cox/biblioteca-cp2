import pytest

import variantes
from app import crear_app


@pytest.mark.parametrize("nombre", variantes.VARIANTES)
def test_las_variantes_son_validas(nombre):
    assert variantes.validar(variantes.leer(nombre)) == []


def test_detecta_configuracion_invalida():
    errores = variantes.validar(["libros", "exportacion"])
    assert "prestamos es obligatoria" in errores
    assert "exportacion requiere reportes" in errores


def test_basica_no_tiene_opcionales():
    web = crear_app("basica").test_client()
    assert web.get("/reportes").status_code == 404
    assert web.get("/exportar").status_code == 404
    assert "Cien años" in web.get("/?q=quijote").text


def test_premium_tiene_opcionales():
    web = crear_app("premium").test_client()
    web.post("/prestar/0")
    assert "Prestados: 1" in web.get("/reportes").text
    assert '"Don Quijote";Prestado' in web.get("/exportar").text
    assert "Cien años" not in web.get("/?q=quijote").text
