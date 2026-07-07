from datetime import datetime
from . import db


class Outfit(db.Model):
    __tablename__ = 'outfits'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    items = db.relationship('OutfitItem', backref='outfit', lazy=True, cascade='all, delete-orphan')
    favorites = db.relationship('Favorite', backref='outfit', lazy=True, cascade='all, delete-orphan')


class OutfitItem(db.Model):
    __tablename__ = 'outfit_items'

    id = db.Column(db.Integer, primary_key=True)
    outfit_id = db.Column(db.Integer, db.ForeignKey('outfits.id'), nullable=False)
    clothing_id = db.Column(db.Integer, db.ForeignKey('clothing.id'), nullable=False)
    slot = db.Column(db.String(20), nullable=False)
