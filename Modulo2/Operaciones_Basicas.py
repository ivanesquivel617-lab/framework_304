from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/suma">Suma</a>
    <br>
           <a href="/multiplicacion">Multiplicacion</a>
    <br>
           <a href="/resta">Resta</a>
    <br>
           <a href="/division">Division</a>
    
    """
@app.route("/suma")
def sumar():

    numero1 = 30
    numero2 = 37
    resultado = numero1 + numero2
    return f"""
    <h1>Suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} + {numero2} = {resultado}</h1>
    """
@app.route("/multiplicacion")
def multiplicacion():

    numero1 =  33.5
    numero2 = 2
    resultado = numero1 * numero2
    return f"""
    <h1>Multiplicacion de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} * {numero2} = {resultado}</h1>
    """
@app.route("/resta")
def resta():

    numero1 = 77
    numero2 = 10
    resultado = numero1 - numero2
    return f"""
    <h1>Resta de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} - {numero2} = {resultado}</h1>
    """
@app.route("/division")
def division():

    numero1 = 134
    numero2 = 2
    resultado = numero1 / numero2
    return f"""
    <h1>Division de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} / {numero2} = {resultado}</h1>
    """