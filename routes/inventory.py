from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models import InventoryItem, ExpenseRecord
from datetime import datetime

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.route('/inventory')
@login_required
def index():
    category = request.args.get('category', 'all')
    query = InventoryItem.query.filter_by(user_id=current_user.id)
    if category != 'all':
        query = query.filter_by(category=category)
    items = query.order_by(InventoryItem.name).all()
    low_items = [i for i in items if i.quantity <= i.low_stock_alert]
    expenses = ExpenseRecord.query.filter_by(user_id=current_user.id).order_by(ExpenseRecord.date.desc()).limit(10).all()
    return render_template('inventory/index.html', items=items, low_items=low_items, expenses=expenses, category=category)

@inventory_bp.route('/inventory/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        item = InventoryItem(
            user_id=current_user.id,
            name=request.form.get('name'),
            category=request.form.get('category'),
            quantity=float(request.form.get('quantity') or 0),
            unit=request.form.get('unit'),
            low_stock_alert=float(request.form.get('low_stock_alert') or 10),
            cost_per_unit=float(request.form.get('cost_per_unit') or 0),
            supplier=request.form.get('supplier')
        )
        db.session.add(item)
        db.session.commit()
        flash('Item added to inventory!', 'success')
        return redirect(url_for('inventory.index'))
    return render_template('inventory/form.html', item=None)

@inventory_bp.route('/inventory/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    item = InventoryItem.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    if request.method == 'POST':
        item.name = request.form.get('name')
        item.category = request.form.get('category')
        item.quantity = float(request.form.get('quantity') or 0)
        item.unit = request.form.get('unit')
        item.low_stock_alert = float(request.form.get('low_stock_alert') or 10)
        item.cost_per_unit = float(request.form.get('cost_per_unit') or 0)
        item.supplier = request.form.get('supplier')
        item.last_updated = datetime.utcnow()
        db.session.commit()
        flash('Item updated!', 'success')
        return redirect(url_for('inventory.index'))
    return render_template('inventory/form.html', item=item)

@inventory_bp.route('/inventory/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    item = InventoryItem.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash('Item deleted.', 'info')
    return redirect(url_for('inventory.index'))

@inventory_bp.route('/expenses/add', methods=['POST'])
@login_required
def add_expense():
    d = request.form.get('date')
    exp = ExpenseRecord(
        user_id=current_user.id,
        category=request.form.get('category'),
        description=request.form.get('description'),
        amount=float(request.form.get('amount') or 0),
        date=datetime.strptime(d, '%Y-%m-%d').date() if d else datetime.utcnow().date()
    )
    db.session.add(exp)
    db.session.commit()
    flash('Expense recorded!', 'success')
    return redirect(url_for('inventory.index'))
