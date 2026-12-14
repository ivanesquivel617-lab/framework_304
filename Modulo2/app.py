from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/acerca"> Acerca </a>
    <br>
           <a href="/nosotros"> Nosotros </a>
    
    
    """
    
@app.route("/acerca")
def acerca():
    return "<h1>Este es el apartado de acerca</h1>"
@app.route("/nosotros")
def nosotros():
    return "<h1>Este es el apartado de nosotros</h1>"