from flask import Flask

app = Flask(__name__) # Name des Packages

# @app.route("/hello") # Link zu der Funktion hello. Nur name der Route zählt.
# def hello():
#     return "Hello World"

@app.route("/")
def hello():
    return "Startseite"

if __name__ == "__main__":
    app.run()

