from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

proyecto_bp = Blueprint("proyecto", __name__)

api = ApiService()


# =========================
# LISTAR
# =========================
@proyecto_bp.route("/proyecto")
def listar():

    datos = api.listar("proyecto")

    return render_template(
        "pages/proyecto/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@proyecto_bp.route("/proyecto/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
            "nombre": request.form["nombre"],
            "id_area_conocimiento": request.form["id_area_conocimiento"]
        }

        api.crear("proyecto", datos)

        return redirect("/proyecto")

    # 🔥 ESTA ES LA CLAVE
    areas = api.listar("area_conocimiento")

    return render_template(
        "pages/proyecto/form.html",
        areas=areas
    )


# =========================
# EDITAR
# =========================
@proyecto_bp.route("/proyecto/editar/<id>", methods=["GET","POST"])
def editar(id):

    if request.method == "POST":

        datos = {
            "titulo": request.form["titulo"],
            "resumen": request.form["resumen"],
            "presupuesto": request.form["presupuesto"],
            "tipo_financiacion": request.form["tipo_financiacion"],
            "tipo_fondos": request.form["tipo_fondos"],
            "fecha_inicio": request.form["fecha_inicio"],
            "fecha_fin": request.form["fecha_fin"]
        }

        api.actualizar(
            "proyecto",
            "id",
            id,
            datos
        )

        return redirect("/proyecto")

    return render_template(
        "pages/proyecto/form.html",
        id=id
    )


# =========================
# ELIMINAR
# =========================
@proyecto_bp.route("/proyecto/eliminar/<id>")
def eliminar(id):

    api.eliminar(
        "proyecto",
        "id",
        id
    )

    return redirect("/proyecto")