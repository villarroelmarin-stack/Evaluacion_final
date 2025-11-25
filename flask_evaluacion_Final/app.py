from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cambia_esta_clave"

# --- Configuración ejercicio 1 ---
PRECIO_TARRO = 9000  # $9.000 por tarro

@app.route("/")
def index():
    return render_template("index.html")

# ========== EJERCICIO 1 ==========
# Entradas: nombre, edad, cantidad de tarros
# Descuentos:
#  - edad < 18         : 0%
#  - 18 <= edad <= 30  : 15%
#  - edad > 30         : 25%
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "GET":
        return render_template("ejercicio1.html")

    nombre = (request.form.get("nombre") or "").strip()
    try:
        edad = int(request.form.get("edad", ""))
        cantidad = int(request.form.get("cantidad", ""))
    except ValueError:
        flash("Edad y cantidad deben ser números enteros.")
        return redirect(url_for("ejercicio1"))

    if not nombre:
        flash("Ingresa el nombre.")
        return redirect(url_for("ejercicio1"))

    if edad < 0 or cantidad <= 0:
        flash("La edad no puede ser negativa y la cantidad debe ser mayor a cero.")
        return redirect(url_for("ejercicio1"))

    total_sin_descuento = cantidad * PRECIO_TARRO

    if edad < 18:
        desc_por = 0
    elif 18 <= edad <= 30:
        desc_por = 15
    else:
        desc_por = 25

    total_con_descuento = round(total_sin_descuento * (1 - desc_por / 100))

    return render_template(
        "resultado1.html",
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        total_sin_desc=total_sin_descuento,
        desc_por=desc_por,
        total_desc=total_con_descuento
    )

# ========== EJERCICIO 2 ==========
# Usuarios predefinidos:
#   - juan / admin -> "Bienvenido administrador juan"
#   - pepe / user  -> "Bienvenido usuario pepe"
USUARIOS = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"},
}

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "GET":
        return render_template("ejercicio2.html")

    usuario = (request.form.get("usuario") or "").strip()
    password = request.form.get("password") or ""

    data = USUARIOS.get(usuario)
    if data and data["password"] == password:
        mensaje = f"Bienvenido {data['rol']} {usuario}"
        return render_template("resultado2.html", ok=True, mensaje=mensaje)

    return render_template("resultado2.html", ok=False, mensaje="Usuario o contraseña incorrectos")

if __name__ == "__main__":
    app.run(debug=True)

