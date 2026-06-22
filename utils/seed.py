from extensions import db
from models import User, Crop, Livestock, InventoryItem, CropActivity
from datetime import date, timedelta

def seed_data():
    if User.query.filter_by(username='demo').first():
        return

    user = User(username='demo', email='demo@agro.com', farm_name='Green Acres Farm')
    user.set_password('demo123')
    db.session.add(user)
    db.session.flush()

    crops = [
        Crop(user_id=user.id, name='Wheat', variety='HD-2967', field_name='Field A',
             area_acres=12.5, planting_date=date.today() - timedelta(days=60),
             expected_harvest=date.today() + timedelta(days=30), status='Growing'),
        Crop(user_id=user.id, name='Rice', variety='Basmati 1121', field_name='Field B',
             area_acres=8.0, planting_date=date.today() - timedelta(days=90),
             expected_harvest=date.today() + timedelta(days=15), status='Growing'),
        Crop(user_id=user.id, name='Sugarcane', variety='Co-86032', field_name='Field C',
             area_acres=5.5, planting_date=date.today() - timedelta(days=180),
             expected_harvest=date.today() + timedelta(days=120), status='Growing'),
        Crop(user_id=user.id, name='Cotton', variety='Bt Cotton', field_name='Field D',
             area_acres=10.0, planting_date=date.today() - timedelta(days=200),
             expected_harvest=date.today() - timedelta(days=30), status='Harvested'),
    ]
    db.session.add_all(crops)
    db.session.flush()

    activities = [
        CropActivity(crop_id=crops[0].id, activity_type='Fertilizing',
                     date=date.today() - timedelta(days=10), quantity='50 kg', cost=1200),
        CropActivity(crop_id=crops[0].id, activity_type='Watering',
                     date=date.today() - timedelta(days=3), quantity='5000 L', cost=200),
        CropActivity(crop_id=crops[1].id, activity_type='Pesticide',
                     date=date.today() - timedelta(days=7), quantity='2 L', cost=800),
    ]
    db.session.add_all(activities)

    animals = [
        Livestock(user_id=user.id, animal_type='Cow', breed='Holstein Friesian',
                  count=8, tag_number='C-001', health_status='Healthy'),
        Livestock(user_id=user.id, animal_type='Buffalo', breed='Murrah',
                  count=5, tag_number='B-001', health_status='Healthy'),
        Livestock(user_id=user.id, animal_type='Goat', breed='Beetal',
                  count=20, tag_number='G-001', health_status='Healthy'),
    ]
    db.session.add_all(animals)

    inventory = [
        InventoryItem(user_id=user.id, name='Urea Fertilizer', category='Fertilizer',
                      quantity=250, unit='kg', low_stock_alert=50, cost_per_unit=8, supplier='AgroSupply Co.'),
        InventoryItem(user_id=user.id, name='DAP Fertilizer', category='Fertilizer',
                      quantity=80, unit='kg', low_stock_alert=100, cost_per_unit=25, supplier='AgroSupply Co.'),
        InventoryItem(user_id=user.id, name='Wheat Seeds', category='Seeds',
                      quantity=40, unit='kg', low_stock_alert=20, cost_per_unit=35),
        InventoryItem(user_id=user.id, name='Chlorpyrifos Pesticide', category='Pesticide',
                      quantity=5, unit='L', low_stock_alert=10, cost_per_unit=320),
        InventoryItem(user_id=user.id, name='Diesel', category='Fuel',
                      quantity=200, unit='L', low_stock_alert=50, cost_per_unit=92),
        InventoryItem(user_id=user.id, name='Tractor (John Deere)', category='Equipment',
                      quantity=1, unit='unit', low_stock_alert=0, cost_per_unit=750000),
    ]
    db.session.add_all(inventory)
    db.session.commit()
    print("✅ Demo data seeded successfully!")
