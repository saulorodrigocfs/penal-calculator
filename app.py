from flask import Flask, render_template, request


app = Flask(__name__)

def calcular_dias_multa(pena_min: int, pena_max: int, pena_aplicada: int, dias_min: int, dias_max: int) -> int:

    if pena_max == pena_min:
        return dias_min

    return (dias_max - dias_min) * (pena_aplicada - pena_min) // (pena_max - pena_min) + dias_min

@app.route("/", methods=["GET", "POST"])
def calculadora():
    resultado = None

    if request.method == "POST":
        pena_min = int(request.form.get("pena_min", 0))
        pena_max = int(request.form.get("pena_max", 0))
        pena_aplicada = int(request.form.get("pena_aplicada", 0))
        dias_min = int(request.form.get("dias_min", 0))
        dias_max = int(request.form.get("dias_max", 0))
        resultado = calcular_dias_multa(
                                pena_min,
                                pena_max,
                                pena_aplicada,
                                dias_min,
                                dias_max
                            )
    return render_template("calculadora.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
