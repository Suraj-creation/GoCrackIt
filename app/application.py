from flask import Flask
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    from main import main as main_blueprint
    app.register_blueprint(main_blueprint)

    from extractor import extractor as extractor_blueprint
    app.register_blueprint(extractor_blueprint, url_prefix='/extract')

    from services_blueprint import services_blueprint
    app.register_blueprint(services_blueprint, url_prefix='/services')

    return app
