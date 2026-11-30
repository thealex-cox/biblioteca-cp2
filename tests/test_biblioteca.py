import pytest

from app import crear_app


@pytest.fixture
def web():
    return crear_app().test_client()


def test_muestra_los_libros(web):
    assert "Don Quijote" in web.get("/").text


def test_agrega_un_libro(web):
    assert "El Principito" in web.post("/libros", data={"titulo": "El Principito"},
                                       follow_redirects=True).text


def test_rechaza_titulo_vacio(web):
    assert web.post("/libros", data={"titulo": " "}).status_code == 400


def test_presta_un_libro(web):
    assert "Prestado" in web.post("/prestar/0", follow_redirects=True).text


def test_no_presta_dos_veces_el_mismo_libro(web):
    web.post("/prestar/0")
    assert web.post("/prestar/0").status_code == 409


def test_devuelve_un_libro(web):
    web.post("/prestar/0")
    assert "Prestado" not in web.post("/devolver/0", follow_redirects=True).text
