from flask import Flask
from sqlalchemy import SQLALchemy
from os import path


db = SQLALchemy()
DB_NAME = 'database.db'


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'kaskdasnhiv jsdfnn'
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'

    db.init_app(app)


    from .view import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .model import User, Note 
    Create_database(app)

    return app

def Create_database():
    if not path.exists('App/' + DB_NAME):
        db.create_all(app=app)
        print("🔧 Database Create")