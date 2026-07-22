from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func

class Note(db.Model):
    id = db.column(db.Integer, primary_key = True)
    data = db.column(db.string(100000))
    date = db.column(db.DateTime(timeZone= True), default=func.now())
    userID = db.column(db.Integer, db.ForeignKey('user.id'))


class User(db.Model, UserMixin):
    id = db.column(db.Integer, primary_key = True)
    email = db.column(db.string(150), unique=True)
    password = db.column(db.string(150))
    first_name = db.column(db.string(150))
    notes = db.relationship('Note')
