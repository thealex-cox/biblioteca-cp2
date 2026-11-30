from flask import Flask, abort, redirect, render_template, request


def crear_app():
    app = Flask(__name__)
    # Datos en memoria: se reinician al reiniciar la aplicación.
    libros = [{"titulo": "Don Quijote", "prestado": False},
              {"titulo": "Cien años de soledad", "prestado": False}]

    @app.get("/")
    def inicio():
        return render_template("index.html", libros=list(enumerate(libros)), opciones=[])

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
        # Un libro prestado no se puede prestar otra vez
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

    return app
