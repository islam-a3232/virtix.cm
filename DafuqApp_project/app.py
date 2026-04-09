import os 
from flask import Flask, render_template


app = Flask(__name__)

# Página principal
@app.route("/")
def home():
    return render_template("index.html")

# Juego 1
@app.route("/juego1")
def juego1():
    return render_template("juego1.html")

# Juego 2
@app.route("/juego2")
def juego2():
    return render_template("juego2.html")

# Juego 3
@app.route("/juego3")
def juego3():
    return render_template("juego3.html")

# Página de descarga
@app.route("/download")
def download():
    return render_template("download.html")

@app.route("/download")
def login():
    return render_template("login.css")

# Ejecutar la app
if __name__ == "__main__":
    # Tomar el puerto de Render o usar 5000 por defecto
    port = int(os.environ.get("PORT", 5000))
    # Escuchar en todas las interfaces
    app.run(host="0.0.0.0", port=port)