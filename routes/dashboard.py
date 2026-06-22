from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Crop, Livestock, InventoryItem, ExpenseRecord, CropActivity, HealthRecord
from datetime import datetime, date, timedelta
from extensions import db
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def index():
    uid = current_user.id

    crop_count = Crop.query.filter_by(user_id=uid, status='Growing').count()
    livestock_count = db.session.query(func.sum(Livestock.count)).filter_by(user_id=uid).scalar() or 0
    low_stock = InventoryItem.query.filter(
        InventoryItem.user_id == uid,
        InventoryItem.quantity <= InventoryItem.low_stock_alert
    ).count()

    month_start = date.today().replace(day=1)
    monthly_expenses = db.session.query(func.sum(ExpenseRecord.amount)).filter(
        ExpenseRecord.user_id == uid,
        ExpenseRecord.date >= month_start
    ).scalar() or 0

    recent_crops = Crop.query.filter_by(user_id=uid).order_by(Crop.created_at.desc()).limit(5).all()
    recent_activities = CropActivity.query.join(Crop).filter(
        Crop.user_id == uid
    ).order_by(CropActivity.date.desc()).limit(6).all()

    upcoming_harvests = Crop.query.filter(
        Crop.user_id == uid,
        Crop.status == 'Growing',
        Crop.expected_harvest != None,
        Crop.expected_harvest <= date.today() + timedelta(days=30)
    ).order_by(Crop.expected_harvest).all()

    low_stock_items = InventoryItem.query.filter(
        InventoryItem.user_id == uid,
        InventoryItem.quantity <= InventoryItem.low_stock_alert
    ).all()

    # Expense breakdown by category for chart
    expense_by_cat = db.session.query(
        ExpenseRecord.category, func.sum(ExpenseRecord.amount)
    ).filter_by(user_id=uid).group_by(ExpenseRecord.category).all()

    return render_template('dashboard.html',
        crop_count=crop_count,
        livestock_count=int(livestock_count),
        low_stock=low_stock,
        monthly_expenses=round(monthly_expenses, 2),
        recent_crops=recent_crops,
        recent_activities=recent_activities,
        upcoming_harvests=upcoming_harvests,
        low_stock_items=low_stock_items,
        expense_by_cat=expense_by_cat
    )
