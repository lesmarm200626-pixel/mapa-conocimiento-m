from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

linea_investigacion_bp = Blueprint("linea_investigacion", __name__)
api = ApiService()


# =========================
# LISTAR
# =========================
@linea_investigacion_bp.route("/linea_investigacion")
def listar():

    datos = api.listar("linea_investigacion")

    return render_template(
        "pages/linea_investigacion/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@linea_investigacion_bp.route("/linea_investigacion/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
            "nombre": request.form["nombre"],
            "id_area_conocimiento": request.form["id_area_conocimiento"]
        }

        api.crear("linea_investigacion", datos)

        return redirect("/linea_investigacion")

    # 🔥 TRAER AREAS
    areas = api.listar("area_conocimiento")

    return render_template(
        "pages/linea_investigacion/form.html",
        areas=areas
    )


# =========================
# EDITAR
# =========================
@linea_investigacion_bp.route("/linea_investigacion/editar/<id>", methods=["GET","POST"])
def editar(id):

    if request.method == "POST":

        datos = {
            "nombre": request.form["nombre"],
            "descripcion": request.form["descripcion"]
        }

        api.actualizar(
            "linea_investigacion",
            "id",
            id,
            datos
        )

        return redirect("/linea_investigacion")

    return render_template(
        "pages/linea_investigacion/form.html",
        id=id
    )


# =========================
# ELIMINAR
# =========================
@linea_investigacion_bp.route("/linea_investigacion/eliminar/<id>")
def eliminar(id):

    api.eliminar(
        "linea_investigacion",
        "id",
        id
    )

    return redirect("/linea_investigacion")