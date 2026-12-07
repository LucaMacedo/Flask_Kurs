from flask import Flask
from flask_restful import Api

app = Flask(__name__)
api = Api(app) # Flask Restful für die App

if __name__ == "__main__":
    app.run(port=5000, debug=True)

