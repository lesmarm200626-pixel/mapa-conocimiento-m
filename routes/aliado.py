from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

aliado_bp = Blueprint("aliado", __name__)

api = ApiService()


# =========================
# LISTAR
# =========================
@aliado_bp.route("/aliado")
def listar():

    datos = api.listar("aliado")

    return render_template(
        "pages/aliado/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@aliado_bp.route("/aliado/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
            "nombre": request.form["nombre"],
            "id_tipo_producto": request.form["id_tipo_producto"]
        }

        api.crear("aliado", datos)

        return redirect("/aliado")

    # 🔥 TRAER TIPOS
    tipos = api.listar("tipo_producto")

    return render_template(
        "pages/aliado/form.html",
        tipos=tipos
    )


# =========================
# EDITAR
# =========================
@aliado_bp.route("/aliado/editar/<nit>", methods=["GET","POST"])
def editar(nit):

    if request.method == "POST":

        datos = {
            "razon_social": request.form["razon_social"],
            "nombre_contacto": request.form["nombre_contacto"],
            "correo": request.form["correo"],
            "telefono": request.form["telefono"],
            "ciudad": request.form["ciudad"]
        }

        api.actualizar(
            "aliado",
            "nit",
            nit,
            datos
        )

        return redirect("/aliado")

    return render_template(
        "pages/aliado/form.html",
        nit=nit
    )


# =========================
# ELIMINAR
# =========================
@aliado_bp.route("/aliado/eliminar/<nit>")
def eliminar(nit):

    api.eliminar(
        "aliado",
        "nit",
        nit
    )

    return redirect("/aliado")