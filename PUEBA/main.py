from flask import Flask, render_template, request

app = Flask(__name__)
PRECIO_TARRO = 9000


def calcular_compra(edad, cantidad):
    """Devuelve subtotal, porcentaje de descuento y total a pagar."""
    subtotal = PRECIO_TARRO * cantidad
    if 18 <= edad <= 30:
        descuento = 15
    elif edad > 30:
        descuento = 25
    else:
        descuento = 0
    total = round(subtotal * (1 - descuento / 100))
    return subtotal, descuento, total


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio-1', methods=['GET', 'POST'])
def ejercicio_uno():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        try:
            edad = int(request.form.get('edad', ''))
            cantidad = int(request.form.get('cantidad', ''))
            if not nombre or edad < 0 or cantidad < 1:
                raise ValueError
        except ValueError:
            return render_template('pintura.html', error='Ingresa un nombre, una edad válida y una cantidad de tarros mayor que cero.', nombre=nombre), 400
        subtotal, descuento, total = calcular_compra(edad, cantidad)
        return render_template('resultado_pintura.html', nombre=nombre, edad=edad,
                               cantidad=cantidad, subtotal=subtotal,
                               descuento=descuento, total=total)
    return render_template('pintura.html')


@app.route('/ejercicio-2', methods=['GET', 'POST'])
def ejercicio_dos():
    resultado = None
    tipo = None
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip().lower()
        contrasena = request.form.get('contrasena', '')
        usuarios = {'juan': ('admin', 'administrador'), 'pepe': ('user', 'usuario')}
        if usuario in usuarios and contrasena == usuarios[usuario][0]:
            resultado = f"Bienvenido {usuarios[usuario][1]} {usuario}"
            tipo = 'exito'
        else:
            resultado = 'Usuario o contraseña incorrectos.'
            tipo = 'error'
    return render_template('login.html', resultado=resultado, tipo=tipo)


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=False)

