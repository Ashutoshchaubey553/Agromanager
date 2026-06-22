from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models import Livestock, HealthRecord
from datetime import datetime

livestock_bp = Blueprint('livestock', __name__)

@livestock_bp.route('/livestock')
@login_required
def index():
    animals = Livestock.query.filter_by(user_id=current_user.id).order_by(Livestock.created_at.desc()).all()
    return render_template('livestock/index.html', animals=animals)

@livestock_bp.route('/livestock/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        dob = request.form.get('dob')
        animal = Livestock(
            user_id=current_user.id,
            animal_type=request.form.get('animal_type'),
            breed=request.form.get('breed'),
            count=int(request.form.get('count') or 1),
            tag_number=request.form.get('tag_number'),
            dob=datetime.strptime(dob, '%Y-%m-%d').date() if dob else None,
            health_status=request.form.get('health_status', 'Healthy'),
            notes=request.form.get('notes')
        )
        db.session.add(animal)
        db.session.commit()
        flash('Livestock added!', 'success')
        return redirect(url_for('livestock.index'))
    return render_template('livestock/form.html', animal=None)

@livestock_bp.route('/livestock/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    animal = Livestock.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        dob = request.form.get('dob')
        animal.animal_type = request.form.get('animal_type')
        animal.breed = request.form.get('breed')
        animal.count = int(request.form.get('count') or 1)
        animal.tag_number = request.form.get('tag_number')
        animal.dob = datetime.strptime(dob, '%Y-%m-%d').date() if dob else None
        animal.health_status = request.form.get('health_status', 'Healthy')
        animal.notes = request.form.get('notes')
        db.session.commit()
        flash('Livestock updated!', 'success')
        return redirect(url_for('livestock.index'))
    return render_template('livestock/form.html', animal=animal)

@livestock_bp.route('/livestock/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    animal = Livestock.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    db.session.delete(animal)
    db.session.commit()
    flash('Livestock record deleted.', 'info')
    return redirect(url_for('livestock.index'))

@livestock_bp.route('/livestock/<int:id>/health', methods=['GET', 'POST'])
@login_required
def health(id):
    animal = Livestock.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        d = request.form.get('date')
        record = HealthRecord(
            livestock_id=animal.id,
            date=datetime.strptime(d, '%Y-%m-%d').date() if d else datetime.utcnow().date(),
            record_type=request.form.get('record_type'),
            description=request.form.get('description'),
            vet_name=request.form.get('vet_name'),
            cost=float(request.form.get('cost') or 0)
        )
        db.session.add(record)
        db.session.commit()
        flash('Health record added!', 'success')
    return render_template('livestock/health.html', animal=animal)
