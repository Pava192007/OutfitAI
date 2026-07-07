from . import db


class Category(db.Model):
    __tablename__ = 'categories'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False, unique=True)
    slug = db.Column(db.String(80), nullable=False, unique=True)
    icon = db.Column(db.String(100), nullable=True)
    description = db.Column(db.Text, nullable=True)
    is_custom = db.Column(db.Boolean, default=False)

    clothes = db.relationship('Clothing', backref='category', lazy=True)

    def __repr__(self):
        return f'<Category {self.name}>'
