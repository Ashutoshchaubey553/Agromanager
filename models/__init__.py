from extensions import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    farm_name = db.Column(db.String(120), default='My Farm')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Crop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    variety = db.Column(db.String(100))
    field_name = db.Column(db.String(100))
    area_acres = db.Column(db.Float)
    planting_date = db.Column(db.Date)
    expected_harvest = db.Column(db.Date)
    status = db.Column(db.String(50), default='Growing')  # Growing, Harvested, Failed
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    activities = db.relationship('CropActivity', backref='crop', lazy=True, cascade='all, delete-orphan')

class CropActivity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    crop_id = db.Column(db.Integer, db.ForeignKey('crop.id'), nullable=False)
    activity_type = db.Column(db.String(50))  # Watering, Fertilizing, Pesticide, Harvesting
    date = db.Column(db.Date, default=datetime.utcnow)
    quantity = db.Column(db.String(50))
    cost = db.Column(db.Float, default=0.0)
    notes = db.Column(db.Text)

class Livestock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    animal_type = db.Column(db.String(100), nullable=False)
    breed = db.Column(db.String(100))
    count = db.Column(db.Integer, default=1)
    tag_number = db.Column(db.String(50))
    dob = db.Column(db.Date)
    health_status = db.Column(db.String(50), default='Healthy')
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    health_records = db.relationship('HealthRecord', backref='livestock', lazy=True, cascade='all, delete-orphan')

class HealthRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    livestock_id = db.Column(db.Integer, db.ForeignKey('livestock.id'), nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow)
    record_type = db.Column(db.String(50))  # Vaccination, Treatment, Checkup
    description = db.Column(db.Text)
    vet_name = db.Column(db.String(100))
    cost = db.Column(db.Float, default=0.0)

class InventoryItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50))  # Seeds, Fertilizer, Pesticide, Equipment, Fuel
    quantity = db.Column(db.Float, default=0.0)
    unit = db.Column(db.String(20))
    low_stock_alert = db.Column(db.Float, default=10.0)
    cost_per_unit = db.Column(db.Float, default=0.0)
    supplier = db.Column(db.String(100))
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)

class ExpenseRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    category = db.Column(db.String(50))
    description = db.Column(db.String(200))
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
