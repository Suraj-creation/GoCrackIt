from flask import Blueprint

extractor = Blueprint('extractor', __name__)

from . import routes