from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Clothing, Outfit, Favorite, Category

analytics_bp = Blueprint('analytics', __name__)


@analytics_bp.route('/analytics')
@login_required
def analytics():
    clothes = Clothing.query.filter_by(user_id=current_user.id).all()
    outfits = Outfit.query.filter_by(user_id=current_user.id).all()
    favorites = Favorite.query.filter_by(user_id=current_user.id).all()
    categories = Category.query.all()
    total_clothes = len(clothes)
    favorite_category = None
    if clothes:
        counts = {}
        for item in clothes:
            counts[item.category.name] = counts.get(item.category.name, 0) + 1
        favorite_category = max(counts.items(), key=lambda x: x[1])[0]
    colors = {}
    for item in clothes:
        colors[item.color or 'Unknown'] = colors.get(item.color or 'Unknown', 0) + 1
    most_used_color = max(colors.items(), key=lambda x: x[1])[0] if colors else 'Unknown'
    return render_template('analytics.html', total_clothes=total_clothes, favorite_category=favorite_category, most_used_color=most_used_color, outfits=outfits, favorites=favorites, categories=categories)
