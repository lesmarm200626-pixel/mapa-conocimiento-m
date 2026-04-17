from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

# Crear el Blueprint
area_aplicacion_bp = Blueprint("area_aplicacion", __name__)

# Instanciar el servicio de la API
api = ApiService()


# =========================
# LISTAR
# =========================
@area_aplicacion_bp.route("/area_aplicacion")
def listar():

    datos = api.listar("area_aplicacion")

    print("DATOS RECIBIDOS:", datos)

    return render_template(
        "pages/area_aplicacion/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@area_aplicacion_bp.route("/area_aplicacion/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
            "id": request.form["id"],
            "nombre": request.form["nombre"]
        }

        api.crear("area_aplicacion", datos)

        return redirect("/area_aplicacion")

    return render_template("pages/area_aplicacion/form.html")

    # =========================
# EDITAR
# =========================
@area_aplicacion_bp.route("/area_aplicacion/editar/<id>", methods=["GET","POST"])
def editar(id):

    if request.method == "POST":

        datos = {
            "nombre": request.form["nombre"]
        }

        api.actualizar(
            "area_aplicacion",
            "id",
            id,
            datos
        )

        return redirect("/area_aplicacion")

    return render_template(
        "pages/area_aplicacion/form.html",
        id=id
    )


# =========================
# ELIMINAR
# =========================
@area_aplicacion_bp.route("/area_aplicacion/eliminar/<id>")
def eliminar(id):

    api.eliminar(
        "area_aplicacion",
        "id",
        id
    )

    return redirect("/area_aplicacion")