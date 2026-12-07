from flask import Flask, request

app = Flask(__name__) # Name des Packages

# @app.route("/hello") # Link zu der Funktion hello. Nur name der Route zählt.
# def hello():
#     return "Hello World"

@app.route("/hello",methods=["GET"])
def abc():
    return "Startseite"

@app.route("/tweet",methods=["POST"])
def tweet():
    data = request.get_json()
    return data

if __name__ == "__main__":
    app.run()

