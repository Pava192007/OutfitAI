from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Outfit, OutfitItem, Clothing, Category

planner_bp = Blueprint('planner', __name__)


@planner_bp.route('/planner', methods=['GET', 'POST'])
def planner():
    if not current_user.is_authenticated:
        return redirect(url_for('auth.login'))
    if request.method == 'POST':
        name = request.form.get('name')
        outfit = Outfit(name=name, user_id=current_user.id)
        db.session.add(outfit)
        db.session.commit()
        for slot in ['top', 'bottom', 'shoes', 'accessories']:
            clothing_id = request.form.get(f'{slot}_id')
            if clothing_id:
                item = OutfitItem(outfit_id=outfit.id, clothing_id=clothing_id, slot=slot)
                db.session.add(item)
        db.session.commit()
        flash('Outfit created successfully.', 'success')
        return redirect(url_for('planner.planner'))
    clothes = Clothing.query.filter_by(user_id=current_user.id).all()
    outfits = Outfit.query.filter_by(user_id=current_user.id).all()
    return render_template('planner.html', clothes=clothes, outfits=outfits)


@planner_bp.route('/planner/delete/<int:outfit_id>', methods=['POST'])
@login_required
def delete_outfit(outfit_id):
    outfit = Outfit.query.filter_by(id=outfit_id, user_id=current_user.id).first_or_404()
    db.session.delete(outfit)
    db.session.commit()
    flash('Outfit deleted.', 'success')
    return redirect(url_for('planner.planner'))
