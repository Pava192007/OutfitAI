from datetime import datetime
from . import db


class Clothing(db.Model):
    __tablename__ = 'clothing'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    brand = db.Column(db.String(120), nullable=True)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    color = db.Column(db.String(80), nullable=True)
    season = db.Column(db.String(80), nullable=True)
    occasion = db.Column(db.String(80), nullable=True)
    size = db.Column(db.String(20), nullable=True)
    purchase_date = db.Column(db.Date, nullable=True)
    price = db.Column(db.Float, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    image = db.Column(db.String(255), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    outfits = db.relationship('OutfitItem', backref='clothing', lazy=True, cascade='all, delete-orphan')
