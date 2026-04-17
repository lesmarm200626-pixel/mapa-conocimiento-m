from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

# Blueprint
objetivo_desarrollo_sostenible_bp = Blueprint(
    "objetivo_desarrollo_sostenible",
    __name__
)

api = ApiService()


# =========================
# LISTAR
# =========================
@objetivo_desarrollo_sostenible_bp.route("/objetivo_desarrollo_sostenible")
def listar():

    datos = api.listar("objetivo_desarrollo_sostenible")

    return render_template(
        "pages/objetivo_desarrollo_sostenible/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@objetivo_desarrollo_sostenible_bp.route(
    "/objetivo_desarrollo_sostenible/crear",
    methods=["GET", "POST"]
)
def crear():

    if request.method == "POST":

        datos = {
            "id": request.form["id"],
            "nombre": request.form["nombre"],
            "categoria": request.form["categoria"]
        }

        api.crear("objetivo_desarrollo_sostenible", datos)

        return redirect("/objetivo_desarrollo_sostenible")

    return render_template(
        "pages/objetivo_desarrollo_sostenible/form.html"
    )


# =========================
# EDITAR
# =========================
@objetivo_desarrollo_sostenible_bp.route(
    "/objetivo_desarrollo_sostenible/editar/<id>",
    methods=["GET", "POST"]
)
def editar(id):

    if request.method == "POST":

        datos = {
            "nombre": request.form["nombre"],
            "categoria": request.form["categoria"]
        }

        api.actualizar(
            "objetivo_desarrollo_sostenible",
            "id",
            id,
            datos
        )

        return redirect("/objetivo_desarrollo_sostenible")

    return render_template(
        "pages/objetivo_desarrollo_sostenible/form.html",
        id=id
    )


# =========================
# ELIMINAR
# =========================
@objetivo_desarrollo_sostenible_bp.route(
    "/objetivo_desarrollo_sostenible/eliminar/<id>"
)
def eliminar(id):

    api.eliminar(
        "objetivo_desarrollo_sostenible",
        "id",
        id
    )

    return redirect("/objetivo_desarrollo_sostenible")