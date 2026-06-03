from flask import Flask

from handler.figurinha_handler import (
    figurinha_bp
)

app = Flask(__name__)

app.register_blueprint(
    figurinha_bp
)

if __name__ == "__main__":
    app.run(debug=True)