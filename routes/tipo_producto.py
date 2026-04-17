from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

tipo_producto_bp = Blueprint("tipo_producto", __name__)

api = ApiService()


# =========================
# LISTAR
# =========================
@tipo_producto_bp.route("/tipo_producto")
def listar():

    datos = api.listar("tipo_producto")

    return render_template(
        "pages/tipo_producto/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@tipo_producto_bp.route("/tipo_producto/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
            "id": request.form["id"],
            "categoria": request.form["categoria"],
            "clase": request.form["clase"],
            "nombre": request.form["nombre"],
            "tipologia": request.form["tipologia"]
        }

        api.crear("tipo_producto", datos)

        return redirect("/tipo_producto")

    return render_template(
        "pages/tipo_producto/form.html"
    )


# =========================
# EDITAR
# =========================
@tipo_producto_bp.route("/tipo_producto/editar/<id>", methods=["GET","POST"])
def editar(id):

    if request.method == "POST":

        datos = {
            "categoria": request.form["categoria"],
            "clase": request.form["clase"],
            "nombre": request.form["nombre"],
            "tipologia": request.form["tipologia"]
        }

        api.actualizar(
            "tipo_producto",
            "id",
            id,
            datos
        )

        return redirect("/tipo_producto")

    return render_template(
        "pages/tipo_producto/form.html",
        id=id
    )


# =========================
# ELIMINAR
# =========================
@tipo_producto_bp.route("/tipo_producto/eliminar/<id>")
def eliminar(id):

    api.eliminar(
        "tipo_producto",
        "id",
        id
    )

    return redirect("/tipo_producto")