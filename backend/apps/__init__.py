# -*- encoding: utf-8 -*-

from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from importlib import import_module
from flask_migrate import Migrate

db = SQLAlchemy()
login_manager = LoginManager()


def register_extensions(app):
    db.init_app(app)
    login_manager.init_app(app)


def register_blueprints(app):
    for module_name in ('authentication', 'base'):
        module = import_module('apps.{}.routes'.format(module_name))
        # Register blueprints with '/api' prefix in normal mode.
        # In test mode, register without prefix so tests using '/' endpoints work.
        if app.config.get('TESTING'):
            app.register_blueprint(module.blueprint)
        else:
            app.register_blueprint(module.blueprint, url_prefix='/api')


def configure_database(app):
    with app.app_context():
        try:
            migrate = Migrate()
            migrate.init_app(app, db)
        except Exception as e:
            print()
            print()
            print()
            print('> Error: DBMS Exception: ' + str(e))
            print()
            print()
            print()
    @app.teardown_request
    def shutdown_session(exception=None):
        db.session.remove()


def create_app(config):
    app = Flask(__name__)
    app.url_map.strict_slashes = False
    app.config.from_object(config)
    register_extensions(app)
    register_blueprints(app)
    configure_database(app)
    return app
