from flask import Flask
from flask_cors import CORS
from routes.api import api

app = Flask(__name__)
CORS(app)

# Register API routes
app.register_blueprint(api)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
