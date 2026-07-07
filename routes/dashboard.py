from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from models import db, Clothing, Outfit, Favorite, Category


dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@login_required
def index():
    clothes = Clothing.query.filter_by(user_id=current_user.id).all()
    outfits = Outfit.query.filter_by(user_id=current_user.id).all()
    favorites = Favorite.query.filter_by(user_id=current_user.id).all()
    categories = Category.query.all()
    return render_template('dashboard.html', clothes=clothes, outfits=outfits, favorites=favorites, categories=categories)


@dashboard_bp.route('/upload')
@login_required
def upload():
    categories = Category.query.all()
    return render_template('upload.html', categories=categories)


@dashboard_bp.route('/calendar')
@login_required
def calendar():
    outfits = Outfit.query.filter_by(user_id=current_user.id).all()
    return render_template('calendar.html', outfits=outfits)


@dashboard_bp.route('/favorites')
@login_required
def favorites():
    favorites = Favorite.query.filter_by(user_id=current_user.id).all()
    return render_template('favorites.html', favorites=favorites)
