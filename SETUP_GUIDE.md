# 📘 Setup Guide - Inventory Management System

Complete step-by-step guide to set up the Inventory Management System on your local machine.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Database Configuration](#database-configuration)
4. [Environment Variables](#environment-variables)
5. [Running the Application](#running-the-application)
6. [Initial Data Setup](#initial-data-setup)
7. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **PostgreSQL**: 12 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: 500MB for application + database

### Required Software
- Python 3.8+
- PostgreSQL 12+
- pip (comes with Python)
- Git (optional, for version control)

---

## Installation Steps

### Step 1: Install Python

**Windows:**
1. Download Python from [python.org](https://python.org)
2. Run installer with "Add Python to PATH" checked
3. Verify installation:
   ```bash
   python --version
   ```

**macOS:**
```bash
brew install python3
python3 --version
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

### Step 2: Install PostgreSQL

**Windows:**
1. Download PostgreSQL from [postgresql.org](https://postgresql.org)
2. Run installer and remember the password you set
3. Add PostgreSQL bin directory to PATH

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### Step 3: Clone or Download the Project

**Using Git:**
```bash
git clone <repository-url>
cd inventory-management-system
```

**Or download ZIP:**
1. Download the project ZIP file
2. Extract to desired location
3. Open terminal/command prompt in that directory

### Step 4: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal.

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django 4.2.7
- psycopg2-binary (PostgreSQL adapter)
- python-dotenv
- django-crispy-forms
- crispy-bootstrap5
- Pillow (for image handling)
- coverage (for testing)

---

## Database Configuration

### Step 1: Access PostgreSQL

**Windows:**
```bash
psql -U postgres
```

**macOS/Linux:**
```bash
sudo -u postgres psql
```

### Step 2: Create Database and User

```sql
-- Create database
CREATE DATABASE inventory_db;

-- Create user
CREATE USER inventory_user WITH PASSWORD 'secure_password_here';

-- Grant privileges
ALTER ROLE inventory_user SET client_encoding TO 'utf8';
ALTER ROLE inventory_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE inventory_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE inventory_db TO inventory_user;

-- Exit PostgreSQL
\q
```

### Step 3: Verify Database Connection

```bash
psql -U inventory_user -d inventory_db -h localhost
```

If successful, you'll see the PostgreSQL prompt.

---

## Environment Variables

### Step 1: Create .env File

Copy the example file:
```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

### Step 2: Edit .env File

Open `.env` in a text editor and update:

```env
# Django Secret Key (generate a new one for production)
SECRET_KEY=your-very-secret-key-change-this-in-production

# Debug mode (set to False in production)
DEBUG=True

# Database Configuration
DATABASE_NAME=inventory_db
DATABASE_USER=inventory_user
DATABASE_PASSWORD=secure_password_here
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

### Generating a Secret Key

Run this in Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

---

## Running the Application

### Step 1: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates all necessary database tables.

### Step 2: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

You'll be prompted for:
- Username
- Email
- Password (minimum 8 characters)

### Step 3: Create Required Directories

```bash
# Windows
mkdir static staticfiles media

# macOS/Linux
mkdir -p static staticfiles media
```

### Step 4: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 5: Run Development Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

### Step 6: Access the Application

Open your browser and navigate to:
- **Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## Initial Data Setup

### Option 1: Using Admin Panel

1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Add Categories, Suppliers, and Products

### Option 2: Using the Application

1. Go to http://127.0.0.1:8000/
2. Register a new account or login
3. Navigate to each section and add data:
   - **Categories**: Add product categories first
   - **Suppliers**: Add supplier information
   - **Products**: Add products with categories and suppliers
   - **Stock Movements**: Record inventory changes

### Sample Data

**Categories:**
- Electronics
- Furniture
- Stationery
- Clothing

**Sample Supplier:**
- Name: ABC Supplies Inc
- Email: contact@abcsupplies.com
- Phone: +1-234-567-8900
- Address: 123 Business St, City, State 12345
- Contact Person: John Smith

**Sample Product:**
- Name: Wireless Mouse
- SKU: TECH-MOUSE-001
- Category: Electronics
- Supplier: ABC Supplies Inc
- Quantity: 100
- Reorder Level: 20
- Unit Price: $29.99

---

## Troubleshooting

### Common Issues and Solutions

#### Issue 1: ModuleNotFoundError

**Error:** `ModuleNotFoundError: No module named 'django'`

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Install requirements again
pip install -r requirements.txt
```

#### Issue 2: Database Connection Error

**Error:** `django.db.utils.OperationalError: FATAL: password authentication failed`

**Solution:**
1. Verify PostgreSQL is running
2. Check `.env` file credentials
3. Verify database and user exist in PostgreSQL

#### Issue 3: Static Files Not Loading

**Error:** CSS/JavaScript files not loading

**Solution:**
```bash
python manage.py collectstatic --clear --noinput
```

#### Issue 4: Port Already in Use

**Error:** `Error: That port is already in use.`

**Solution:**
```bash
# Use a different port
python manage.py runserver 8080

# Or kill the process using port 8000
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:8000 | xargs kill -9
```

#### Issue 5: Migration Errors

**Error:** Migration conflicts or errors

**Solution:**
```bash
# Reset migrations (CAUTION: This deletes data)
python manage.py migrate inventory zero
python manage.py migrate

# Or delete migration files and recreate
rm inventory/migrations/0*.py
python manage.py makemigrations
python manage.py migrate
```

#### Issue 6: Permission Denied (PostgreSQL)

**Error:** `FATAL: Peer authentication failed`

**Solution:**
Edit PostgreSQL configuration:
```bash
# Find pg_hba.conf
# Change 'peer' to 'md5' for local connections
# Restart PostgreSQL
sudo systemctl restart postgresql
```

---

## Running Tests

### Run All Tests
```bash
python manage.py test
```

### Run with Verbose Output
```bash
python manage.py test --verbosity=2
```

### Run Specific Test
```bash
python manage.py test inventory.tests.ProductModelTest
```

### Generate Coverage Report
```bash
coverage run --source='.' manage.py test
coverage report
coverage html
```

---

## Next Steps

After successful setup:

1. ✅ Explore the dashboard
2. ✅ Add sample categories and suppliers
3. ✅ Create your first products
4. ✅ Record stock movements
5. ✅ Test the alert system
6. ✅ Review the documentation
7. ✅ Customize as needed

---

## Getting Help

- **Documentation**: See README.md
- **Django Docs**: https://docs.djangoproject.com/
- **PostgreSQL Docs**: https://www.postgresql.org/docs/

---

## Production Deployment Notes

For production deployment:

1. Set `DEBUG=False` in `.env`
2. Generate a strong `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Use a production database server
5. Set up proper static file serving
6. Configure HTTPS/SSL
7. Use a production web server (Gunicorn, uWSGI)
8. Set up regular database backups
9. Configure logging
10. Implement monitoring

See DEPLOYMENT.md for detailed production deployment guide.
