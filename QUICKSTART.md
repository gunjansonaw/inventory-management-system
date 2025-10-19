# ⚡ Quick Start Guide

Get the Inventory Management System up and running in 10 minutes!

## Prerequisites Check

Ensure you have installed:
- ✅ Python 3.8+
- ✅ PostgreSQL 12+
- ✅ pip

## 5-Step Setup

### Step 1: Setup PostgreSQL (2 minutes)

```bash
# Access PostgreSQL
psql -U postgres

# Create database and user
CREATE DATABASE inventory_db;
CREATE USER inventory_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE inventory_db TO inventory_user;
\q
```

### Step 2: Install Dependencies (2 minutes)

```bash
# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 3: Configure Environment (1 minute)

```bash
# Copy environment file
cp .env.example .env

# Edit .env with your database credentials
# Update DATABASE_PASSWORD with your PostgreSQL password
```

### Step 4: Initialize Database (2 minutes)

```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
# Follow prompts: enter username, email, password

# Create directories
mkdir static staticfiles media

# Collect static files
python manage.py collectstatic --noinput
```

### Step 5: Run Server (1 minute)

```bash
# Start development server
python manage.py runserver

# Open browser to http://127.0.0.1:8000/
```

## First Login

1. Go to http://127.0.0.1:8000/
2. Click "Register here" or use superuser credentials
3. You'll be redirected to the dashboard

## Add Sample Data

### Quick Setup via Admin Panel
1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Add 2-3 categories (e.g., Electronics, Furniture)
4. Add 1-2 suppliers
5. Add several products

### Quick Setup via Application
1. **Categories**: Dashboard → Categories → Add Category
   - Electronics
   - Office Supplies
   
2. **Suppliers**: Dashboard → Suppliers → Add Supplier
   - Name: ABC Supplies
   - Email: contact@abc.com
   - Phone: +1234567890
   - Address: 123 Business St
   - Contact: John Doe

3. **Products**: Dashboard → Products → Add Product
   - Name: Wireless Mouse
   - SKU: TECH-001
   - Category: Electronics
   - Supplier: ABC Supplies
   - Quantity: 100
   - Reorder Level: 20
   - Unit Price: 29.99

4. **Stock Movement**: Dashboard → Record Stock Movement
   - Product: Wireless Mouse
   - Type: Stock Out
   - Quantity: 25
   - Reference: ORDER-001

## Verify Setup

Check if everything works:
- ✅ Dashboard shows metrics
- ✅ Can create/view products
- ✅ Stock movements update quantities
- ✅ Alerts appear when stock is low
- ✅ Search and filters work

## Common Commands

```bash
# Run development server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Open Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic
```

## Troubleshooting Quick Fixes

**Can't connect to database?**
```bash
# Check PostgreSQL is running
# Windows: Services → PostgreSQL
# Linux: sudo systemctl status postgresql
# macOS: brew services list
```

**Module not found?**
```bash
# Ensure venv is activated
# Reinstall requirements
pip install -r requirements.txt
```

**Port already in use?**
```bash
# Use different port
python manage.py runserver 8080
```

**Static files not loading?**
```bash
# Recollect static files
python manage.py collectstatic --clear --noinput
```

## Next Steps

1. ✅ Explore the dashboard
2. ✅ Read FEATURES.md for detailed functionality
3. ✅ Check SETUP_GUIDE.md for advanced configuration
4. ✅ Review TESTING.md for running tests
5. ✅ Customize for your needs

## Need More Help?

- **Detailed Setup**: See SETUP_GUIDE.md
- **Features**: See FEATURES.md
- **Testing**: See TESTING.md
- **Main Docs**: See README.md

---

**You're all set! Start managing your inventory efficiently! 🚀**
