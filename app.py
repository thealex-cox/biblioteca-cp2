from flask import Flask, Response, abort, redirect, render_template, request

import variantes


def crear_app(variante=None):
    app = Flask(__name__)
    variante = variante or variantes.variante_activa()
    opciones = variantes.cargar(variante)
    # Datos en memoria: se reinician al reiniciar la aplicación.
    libros = [{"titulo": "Don Quijote", "prestado": False},
              {"titulo": "Cien años de soledad", "prestado": False}]

    @app.get("/")
    def inicio():
        q = request.args.get("q", "") if "busqueda" in opciones else ""
        lista = [(n, l) for n, l in enumerate(libros) if q.lower() in l["titulo"].lower()]
        return render_template("index.html", libros=lista, opciones=opciones, q=q,
                               variante="Premium" if variante == "premium" else "Básica")

    @app.post("/libros")
    def agregar_libro():
        titulo = request.form.get("titulo", "").strip()
        if not titulo:
            abort(400, "El título es obligatorio")
        libros.append({"titulo": titulo, "prestado": False})
        return redirect("/")

    @app.post("/prestar/<int:n>")
    def prestar(n):
        if n >= len(libros):
            abort(404)
        if libros[n]["prestado"]:
            abort(409, "El libro ya está prestado")
        libros[n]["prestado"] = True
        return redirect("/")

    @app.post("/devolver/<int:n>")
    def devolver(n):
        if n >= len(libros):
            abort(404)
        libros[n]["prestado"] = False
        return redirect("/")

    # Las rutas opcionales solo existen si la variante las activa.
    if "reportes" in opciones:
        @app.get("/reportes")
        def reportes():
            prestados = sum(l["prestado"] for l in libros)
            return render_template("reportes.html", total=len(libros), prestados=prestados,
                                   opciones=opciones)

    if "exportacion" in opciones:
        @app.get("/exportar")
        def exportar():
            lineas = ["titulo;estado"]
            for l in libros:
                titulo = l["titulo"].replace('"', '""')
                if titulo[0] in "=+-@":  # evita fórmulas en Excel
                    titulo = "'" + titulo
                lineas.append(f'"{titulo}";{"Prestado" if l["prestado"] else "Disponible"}')
            return Response("﻿" + "\n".join(lineas), mimetype="text/csv",
                            headers={"Content-Disposition": "attachment; filename=libros.csv"})

    return app
