from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

termino_clave_bp = Blueprint("termino_clave", __name__)
api = ApiService()


# LISTAR
@termino_clave_bp.route("/termino_clave")
def listar():

    datos = api.listar("termino_clave")

    return render_template(
        "pages/termino_clave/listas.html",
        datos=datos

    )

    

# CREAR
@termino_clave_bp.route("/termino_clave/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
            "termino": request.form["termino"],
            "termino_ingles": request.form["termino_ingles"]
        }

        api.crear("termino_clave", datos)

        return redirect("/termino_clave")

    return render_template("pages/termino_clave/form.html") 

    # =========================
# EDITAR
# =========================
@termino_clave_bp.route("/termino_clave/editar/<termino>", methods=["GET","POST"])
def editar(termino):

    if request.method == "POST":

        datos = {
            "termino_ingles": request.form["termino_ingles"]
        }

        api.actualizar(
            "termino_clave",
            "termino",
            termino,
            datos
        )

        return redirect("/termino_clave")

    return render_template(
        "pages/termino_clave/form.html",
        termino=termino
    )

    # =========================
# ELIMINAR
# =========================
@termino_clave_bp.route("/termino_clave/eliminar/<termino>")
def eliminar(termino):

    api.eliminar(
        "termino_clave",
        "termino",
        termino
    )

    return redirect("/termino_clave")

