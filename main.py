from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

USUARIOS = {
    "juan": ("admin", "Bienvenido Administrador juan"),
    "pepe": ("user", "Bienvenido Usuario pepe"),
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad_raw = request.form.get("edad", "").strip()
        cantidad_raw = request.form.get("cantidad", "").strip()

        try:
            edad = int(edad_raw)
            cantidad = int(cantidad_raw)

            if not nombre or edad < 0 or cantidad <= 0:
                error = "Ingresa un nombre válido, una edad igual o mayor a 0 y una cantidad mayor a 0."
            else:
                total_sin_descuento = cantidad * PRECIO_TARRO

                if edad > 30:
                    porcentaje_descuento = 0.25
                elif 18 <= edad <= 30:
                    porcentaje_descuento = 0.15
                else:
                    porcentaje_descuento = 0.0

                descuento = total_sin_descuento * porcentaje_descuento
                total_a_pagar = total_sin_descuento - descuento

                resultado = {
                    "nombre": nombre,
                    "total_sin_descuento": total_sin_descuento,
                    "descuento": float(descuento),
                    "total_a_pagar": float(total_a_pagar),
                }
        except ValueError:
            error = "Debes ingresar números enteros válidos en edad y cantidad de tarros."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        password = request.form.get("password", "")

        credencial = USUARIOS.get(usuario)
        if credencial and credencial[0] == password:
            mensaje = credencial[1]
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
    