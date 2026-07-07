import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from models import db, Clothing, Category
from datetime import datetime

wardrobe_bp = Blueprint('wardrobe', __name__)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


@wardrobe_bp.route('/wardrobe', methods=['GET', 'POST'])
@login_required
def wardrobe():
    if request.method == 'POST':
        name = request.form.get('name')
        brand = request.form.get('brand')
        category_id = request.form.get('category_id')
        color = request.form.get('color')
        season = request.form.get('season')
        occasion = request.form.get('occasion')
        size = request.form.get('size')
        purchase_date = request.form.get('purchase_date') or None
        price = request.form.get('price') or None
        notes = request.form.get('notes')
        image = None
        if 'image' in request.files:
            file = request.files['image']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                upload_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                file.save(upload_path)
                image = f"uploads/{filename}"
        clothing = Clothing(
            name=name,
            brand=brand,
            category_id=category_id,
            color=color,
            season=season,
            occasion=occasion,
            size=size,
            purchase_date=datetime.strptime(purchase_date, '%Y-%m-%d').date() if purchase_date else None,
            price=float(price) if price else None,
            notes=notes,
            image=image,
            user_id=current_user.id,
        )
        db.session.add(clothing)
        db.session.commit()
        flash('Clothing item added to your wardrobe.', 'success')
        return redirect(url_for('wardrobe.wardrobe'))

    categories = Category.query.all()
    items = Clothing.query.filter_by(user_id=current_user.id).order_by(Clothing.created_at.desc()).all()
    return render_template('wardrobe.html', items=items, categories=categories)


@wardrobe_bp.route('/wardrobe/delete/<int:item_id>', methods=['POST'])
@login_required
def delete_item(item_id):
    item = Clothing.query.filter_by(id=item_id, user_id=current_user.id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash('Clothing item removed.', 'success')
    return redirect(url_for('wardrobe.wardrobe'))


@wardrobe_bp.route('/wardrobe/edit/<int:item_id>', methods=['GET', 'POST'])
@login_required
def edit_item(item_id):
    item = Clothing.query.filter_by(id=item_id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        item.name = request.form.get('name')
        item.brand = request.form.get('brand')
        item.category_id = request.form.get('category_id')
        item.color = request.form.get('color')
        item.season = request.form.get('season')
        item.occasion = request.form.get('occasion')
        item.size = request.form.get('size')
        item.purchase_date = datetime.strptime(request.form.get('purchase_date'), '%Y-%m-%d').date() if request.form.get('purchase_date') else None
        item.price = float(request.form.get('price')) if request.form.get('price') else None
        item.notes = request.form.get('notes')
        db.session.commit()
        flash('Item updated.', 'success')
        return redirect(url_for('wardrobe.wardrobe'))
    categories = Category.query.all()
    return render_template('wardrobe.html', item=item, categories=categories, edit_mode=True)
