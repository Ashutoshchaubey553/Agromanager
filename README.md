# 🌾 AgroManager — Flask Farm Management System

A real-world Flask web application for managing a farm's crops, livestock, inventory, expenses, and weather.

## Features

- **Dashboard** — Overview with stats, charts, upcoming harvests, low stock alerts
- **Crops** — Track planting, growth stages, harvest dates; log activities (watering, fertilizing, pesticide, etc.)
- **Livestock** — Manage animals by type/breed, track health records, vaccinations, treatments
- **Inventory** — Track seeds, fertilizers, pesticides, fuel, equipment with low-stock alerts
- **Expenses** — Log and categorize farm expenses with visual breakdown
- **Weather** — Live weather lookup with farm advisory tips

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the App
```bash
python app.py
```

### 3. Open in Browser
```
http://127.0.0.1:5000
```

### 4. Login with Demo Account
- **Username:** `demo`
- **Password:** `demo123`

Or register your own account.

## Project Structure

```
agro_manager/
├── app.py                  # App factory & entry point
├── extensions.py           # SQLAlchemy & LoginManager
├── requirements.txt
├── models/
│   └── __init__.py         # All database models
├── routes/
│   ├── auth.py             # Login / Register / Logout
│   ├── dashboard.py        # Main dashboard
│   ├── crops.py            # Crop CRUD + activity log
│   ├── livestock.py        # Animal CRUD + health records
│   ├── inventory.py        # Inventory CRUD + expenses
│   └── weather.py          # Live weather via wttr.in
├── utils/
│   └── seed.py             # Demo data seeding
└── templates/
    ├── base.html            # Sidebar layout
    ├── dashboard.html
    ├── weather.html
    ├── auth/
    ├── crops/
    ├── livestock/
    └── inventory/
```

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Flask 3.0 |
| Database | SQLite (via SQLAlchemy) |
| Auth | Flask-Login |
| Frontend | Bootstrap 5 + Chart.js |
| Icons | Font Awesome 6 |
| Weather API | wttr.in (free, no key needed) |

## Database Models

- `User` — Farm owner account
- `Crop` — Crop records per field
- `CropActivity` — Watering, fertilizing, etc.
- `Livestock` — Animal groups
- `HealthRecord` — Vet visits, vaccinations
- `InventoryItem` — Supplies with stock levels
- `ExpenseRecord` — Farm cost tracking
