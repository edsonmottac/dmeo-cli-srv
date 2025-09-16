from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Olá, mundo! Cliente-Servidor em Python no Replit 🚀"

@app.route("/soma/<int:a>/<int:b>")
def soma(a, b):
    return {"resultado": a + b}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
