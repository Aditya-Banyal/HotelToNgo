from . import db

class RescueRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    restaurant = db.Column(db.String(100))
    ngo = db.Column(db.String(100))
    driver = db.Column(db.String(100))
    quantity = db.Column(db.Float)
    status = db.Column(db.String(50))