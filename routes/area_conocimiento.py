from flask import Blueprint, render_template, request, redirect
from services.api_service import ApiService

# Crear el Blueprint
area_conocimiento_bp = Blueprint("area_conocimiento", __name__)

# Instanciar el servicio de la API
api = ApiService()


# =========================
# LISTAR
# =========================
@area_conocimiento_bp.route("/area_conocimiento")
def listar():

    datos = api.listar("area_conocimiento")

    print("DATOS RECIBIDOS:", datos)

    return render_template(
        "pages/area_conocimiento/listas.html",
        datos=datos
    )


# =========================
# CREAR
# =========================
@area_conocimiento_bp.route("/area_conocimiento/crear", methods=["GET","POST"])
def crear():

    if request.method == "POST":

        datos = {
    "id": request.form["id"],
    "gran_area": request.form["gran_area"],
    "area": request.form["area"],
    "disciplina": request.form["disciplina"]
}

        api.crear("area_conocimiento", datos)

        return redirect("/area_conocimiento")

    return render_template("pages/area_conocimiento/form.html")

    # =========================
# EDITAR
# =========================
@area_conocimiento_bp.route("/area_conocimiento/editar/<id>", methods=["GET","POST"])
def editar(id):

    if request.method == "POST":

        datos = {
            "gran_area": request.form["gran_area"],
            "area": request.form["area"],
            "disciplina": request.form["disciplina"]
        }

        api.actualizar(
            "area_conocimiento",
            "id",
            id,
            datos
        )

        return redirect("/area_conocimiento")

    return render_template(
        "pages/area_conocimiento/form.html",
        id=id
    )


# =========================
# ELIMINAR
# =========================
@area_conocimiento_bp.route("/area_conocimiento/eliminar/<id>")
def eliminar(id):

    api.eliminar(
        "area_conocimiento",
        "id",
        id
    )

    return redirect("/area_conocimiento")