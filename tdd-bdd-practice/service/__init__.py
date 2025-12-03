"""
Book Service

This microservice handles the CRUD operations for books
"""
import logging
from flask import Flask

# Create Flask application
app = Flask(__name__)
app.config.from_object('service.config')

# Import the routes After the Flask app is created
from service import routes, models  # noqa: F401, E402

# Set up logging for production
if __name__ != '__main__':
    gunicorn_logger = logging.getLogger('gunicorn.error')
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)

app.logger.info(70 * "*")
app.logger.info("  B O O K   S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info(70 * "*")
