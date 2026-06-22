from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models import Crop, CropActivity
from datetime import datetime

crops_bp = Blueprint('crops', __name__)

@crops_bp.route('/crops')
@login_required
def index():
    status_filter = request.args.get('status', 'all')
    query = Crop.query.filter_by(user_id=current_user.id)
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    crops = query.order_by(Crop.created_at.desc()).all()
    return render_template('crops/index.html', crops=crops, status_filter=status_filter)

@crops_bp.route('/crops/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        planting = request.form.get('planting_date')
        harvest = request.form.get('expected_harvest')
        crop = Crop(
            user_id=current_user.id,
            name=request.form.get('name'),
            variety=request.form.get('variety'),
            field_name=request.form.get('field_name'),
            area_acres=float(request.form.get('area_acres') or 0),
            planting_date=datetime.strptime(planting, '%Y-%m-%d').date() if planting else None,
            expected_harvest=datetime.strptime(harvest, '%Y-%m-%d').date() if harvest else None,
            status=request.form.get('status', 'Growing'),
            notes=request.form.get('notes')
        )
        db.session.add(crop)
        db.session.commit()
        flash('Crop added successfully!', 'success')
        return redirect(url_for('crops.index'))
    return render_template('crops/form.html', crop=None)

@crops_bp.route('/crops/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    crop = Crop.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        crop.name = request.form.get('name')
        crop.variety = request.form.get('variety')
        crop.field_name = request.form.get('field_name')
        crop.area_acres = float(request.form.get('area_acres') or 0)
        p = request.form.get('planting_date')
        h = request.form.get('expected_harvest')
        crop.planting_date = datetime.strptime(p, '%Y-%m-%d').date() if p else None
        crop.expected_harvest = datetime.strptime(h, '%Y-%m-%d').date() if h else None
        crop.status = request.form.get('status', 'Growing')
        crop.notes = request.form.get('notes')
        db.session.commit()
        flash('Crop updated!', 'success')
        return redirect(url_for('crops.index'))
    return render_template('crops/form.html', crop=crop)

@crops_bp.route('/crops/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    crop = Crop.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    db.session.delete(crop)
    db.session.commit()
    flash('Crop deleted.', 'info')
    return redirect(url_for('crops.index'))

@crops_bp.route('/crops/<int:id>/activities', methods=['GET', 'POST'])
@login_required
def activities(id):
    crop = Crop.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        d = request.form.get('date')
        act = CropActivity(
            crop_id=crop.id,
            activity_type=request.form.get('activity_type'),
            date=datetime.strptime(d, '%Y-%m-%d').date() if d else datetime.utcnow().date(),
            quantity=request.form.get('quantity'),
            cost=float(request.form.get('cost') or 0),
            notes=request.form.get('notes')
        )
        db.session.add(act)
        db.session.commit()
        flash('Activity logged!', 'success')
    return render_template('crops/activities.html', crop=crop)
