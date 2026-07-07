import os
from datetime import date
from flask import Flask, render_template, flash, redirect, url_for
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv

from config import Config
from models import db, User, Category, Clothing, Outfit, OutfitItem, Favorite
from routes import register_blueprints

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)

csrf = CSRFProtect(app)
db.init_app(app)
migrate = Migrate(app, db)
login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

register_blueprints(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.context_processor
def inject_context():
    return {
        'year': 2026,
        'brand_name': 'OutfitAI',
    }


@app.before_request
def ensure_categories():
    if app.config.get('ENV') == 'production':
        return None


def seed_demo_data():
    if Category.query.count() > 0:
        return

    default_categories = [
        ('Shirts', 'shirt', 'fas fa-tshirt', 'Everyday tops'),
        ('T-Shirts', 'tshirt', 'fas fa-tshirt', 'Casual tees'),
        ('Jeans', 'jeans', 'fas fa-vest', 'Denim staples'),
        ('Pants', 'pants', 'fas fa-socks', 'Tailored bottoms'),
        ('Shoes', 'shoes', 'fas fa-shoe-prints', 'Footwear'),
        ('Accessories', 'accessories', 'fas fa-ring', 'Style extras'),
        ('Watch', 'watch', 'fas fa-clock', 'Timepieces'),
        ('Bag', 'bag', 'fas fa-shopping-bag', 'Carry-ons'),
        ('Jackets', 'jacket', 'fas fa-vest', 'Outerwear'),
        ('Traditional', 'traditional', 'fas fa-hat-wizard', 'Cultural wear'),
        ('Sportswear', 'sportswear', 'fas fa-running', 'Active gear'),
        ('Formal', 'formal', 'fas fa-user-tie', 'Elegant attire'),
    ]

    for name, slug, icon, description in default_categories:
        db.session.add(Category(name=name, slug=slug, icon=icon, description=description, is_custom=False))
    db.session.commit()

    demo_user = User.query.filter_by(email='demo@outfitai.com').first()
    if not demo_user:
        demo_user = User(username='demo', email='demo@outfitai.com')
        demo_user.set_password('demo1234')
        db.session.add(demo_user)
        db.session.commit()

    category_lookup = {category.name: category.id for category in Category.query.all()}
    sample_items = [
        {'name': 'Linen Overshirt', 'brand': 'COS', 'category': 'Shirts', 'color': 'Sand', 'season': 'Summer', 'occasion': 'Casual', 'size': 'M', 'purchase_date': date(2025, 4, 12), 'price': 129.0, 'notes': 'Perfect for smart casual evenings.', 'image': 'uploads/demo1.jpg'},
        {'name': 'Classic White Tee', 'brand': 'Uniqlo', 'category': 'T-Shirts', 'color': 'White', 'season': 'All Year', 'occasion': 'Casual', 'size': 'M', 'purchase_date': date(2024, 10, 3), 'price': 29.0, 'notes': 'A daily essential.', 'image': 'uploads/demo2.jpg'},
        {'name': 'Slim Black Jeans', 'brand': 'Levi\'s', 'category': 'Jeans', 'color': 'Black', 'season': 'All Year', 'occasion': 'Casual', 'size': '32', 'purchase_date': date(2024, 6, 20), 'price': 89.0, 'notes': 'Great for weekend looks.', 'image': 'uploads/demo3.jpg'},
        {'name': 'Leather Loafers', 'brand': 'Gucci', 'category': 'Shoes', 'color': 'Tan', 'season': 'Fall', 'occasion': 'Formal', 'size': '42', 'purchase_date': date(2025, 1, 8), 'price': 240.0, 'notes': 'Elegant and polished.', 'image': 'uploads/demo4.jpg'},
        {'name': 'Minimal Watch', 'brand': 'Daniel Wellington', 'category': 'Watch', 'color': 'Silver', 'season': 'All Year', 'occasion': 'Formal', 'size': 'One Size', 'purchase_date': date(2024, 11, 15), 'price': 149.0, 'notes': 'Clean and understated.', 'image': 'uploads/demo5.jpg'},
    ]

    for payload in sample_items:
        if not Clothing.query.filter_by(user_id=demo_user.id, name=payload['name']).first():
            clothing = Clothing(
                name=payload['name'],
                brand=payload['brand'],
                category_id=category_lookup[payload['category']],
                color=payload['color'],
                season=payload['season'],
                occasion=payload['occasion'],
                size=payload['size'],
                purchase_date=payload['purchase_date'],
                price=payload['price'],
                notes=payload['notes'],
                image=payload['image'],
                user_id=demo_user.id,
            )
            db.session.add(clothing)
    db.session.commit()

    if not Outfit.query.filter_by(user_id=demo_user.id).first():
        top = Clothing.query.filter_by(user_id=demo_user.id, name='Linen Overshirt').first()
        tee = Clothing.query.filter_by(user_id=demo_user.id, name='Classic White Tee').first()
        jeans = Clothing.query.filter_by(user_id=demo_user.id, name='Slim Black Jeans').first()
        shoes = Clothing.query.filter_by(user_id=demo_user.id, name='Leather Loafers').first()
        watch = Clothing.query.filter_by(user_id=demo_user.id, name='Minimal Watch').first()

        outfit = Outfit(name='Weekend Executive', description='Smart polished weekend styling', user_id=demo_user.id)
        db.session.add(outfit)
        db.session.commit()

        for clothing, slot in [(top, 'top'), (jeans, 'bottom'), (shoes, 'shoes'), (watch, 'accessories')]:
            if clothing:
                db.session.add(OutfitItem(outfit_id=outfit.id, clothing_id=clothing.id, slot=slot))
        db.session.commit()

    if not Favorite.query.filter_by(user_id=demo_user.id).first():
        favorite_item = Clothing.query.filter_by(user_id=demo_user.id, name='Classic White Tee').first()
        if favorite_item:
            db.session.add(Favorite(user_id=demo_user.id, clothing_id=favorite_item.id, brand_name=favorite_item.brand))
            db.session.commit()


with app.app_context():
    db.create_all()
    seed_demo_data()


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


@app.cli.command('seed')
def seed_data():
    default_categories = [
        ('Shirts', 'shirt', 'fas fa-tshirt', 'Everyday tops'),
        ('T-Shirts', 'tshirt', 'fas fa-tshirt', 'Casual tees'),
        ('Jeans', 'jeans', 'fas fa-vest', 'Denim staples'),
        ('Pants', 'pants', 'fas fa-socks', 'Tailored bottoms'),
        ('Shoes', 'shoes', 'fas fa-shoe-prints', 'Footwear'),
        ('Accessories', 'accessories', 'fas fa-ring', 'Style extras'),
        ('Watch', 'watch', 'fas fa-clock', 'Timepieces'),
        ('Bag', 'bag', 'fas fa-shopping-bag', 'Carry-ons'),
        ('Jackets', 'jacket', 'fas fa-vest', 'Outerwear'),
        ('Traditional', 'traditional', 'fas fa-hat-wizard', 'Cultural wear'),
        ('Sportswear', 'sportswear', 'fas fa-running', 'Active gear'),
        ('Formal', 'formal', 'fas fa-user-tie', 'Elegant attire'),
    ]
    for name, slug, icon, description in default_categories:
        if not Category.query.filter_by(name=name).first():
            category = Category(name=name, slug=slug, icon=icon, description=description, is_custom=False)
            db.session.add(category)
    db.session.commit()
    print('Seed data loaded.')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
