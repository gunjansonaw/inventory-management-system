# 🧾 Inventory Management System

A full-stack web application built with Django and PostgreSQL for managing product inventory, supplier data, and low-stock alerts.

## 🚀 Features

### Core Functionality
- ✅ **Product Management**: Complete CRUD operations for products
- ✅ **Supplier Management**: Track and manage supplier information
- ✅ **Category Management**: Organize products into categories
- ✅ **Stock Movement Tracking**: Record and monitor inventory movements (IN/OUT/Adjustments)
- ✅ **Low-Stock Alerts**: Automatic alerts when products reach reorder levels
- ✅ **User Authentication**: Secure login and registration system
- ✅ **Search & Filtering**: Advanced filtering and search capabilities
- ✅ **Dashboard Analytics**: Real-time inventory statistics and insights

### Technical Features
- 🔒 **Security**: Form validation, CSRF protection, authentication required
- 📊 **Data Management**: PostgreSQL database with optimized queries
- 🎨 **Modern UI**: Responsive design with Bootstrap 5
- 📝 **Form Validation**: Client and server-side validation
- 🧪 **Test Coverage**: Comprehensive unit and integration tests
- 📱 **Responsive Design**: Mobile-friendly interface

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Database**: PostgreSQL
- **Frontend**: HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Forms**: Django Crispy Forms with Bootstrap 5
- **Testing**: Django TestCase, Coverage.py
- **Dependencies Management**: pip, requirements.txt

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)
- Git

## 🔧 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd inventory-management-system
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL Database

Create a new PostgreSQL database:
```sql
CREATE DATABASE inventory_db;
CREATE USER inventory_user WITH PASSWORD 'your_password';
ALTER ROLE inventory_user SET client_encoding TO 'utf8';
ALTER ROLE inventory_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE inventory_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE inventory_db TO inventory_user;
```

### 5. Environment Configuration

Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Edit `.env` with your configuration:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=inventory_db
DATABASE_USER=inventory_user
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

### 6. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser
```bash
python manage.py createsuperuser
```

### 8. Create Static and Media Directories
```bash
mkdir static staticfiles media
```

### 9. Collect Static Files
```bash
python manage.py collectstatic
```

### 10. Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

## 📊 Database Models

### Product
- Name, SKU (unique), Description
- Category (ForeignKey)
- Supplier (ForeignKey)
- Quantity, Reorder Level
- Unit Price, Image
- Timestamps, Created By

### Supplier
- Name (unique), Email (unique)
- Phone, Address, Contact Person
- Active Status, Timestamps

### Category
- Name (unique), Description
- Created At

### StockMovement
- Product (ForeignKey)
- Movement Type (IN/OUT/ADJUSTMENT)
- Quantity, Reference, Notes
- Created At, Created By

### Alert
- Product (ForeignKey)
- Alert Type (LOW_STOCK/OUT_OF_STOCK)
- Message, Resolution Status
- Timestamps, Resolved By

## 🎯 Usage Guide

### Adding Products
1. Navigate to **Products** → **Add Product**
2. Fill in product details (name, SKU, category, supplier, etc.)
3. Set quantity and reorder level
4. Upload product image (optional)
5. Click **Create Product**

### Recording Stock Movements
1. Go to **Stock Movements** → **Record Movement**
2. Select product and movement type:
   - **Stock In**: Adding inventory (purchases, returns)
   - **Stock Out**: Removing inventory (sales, damages)
   - **Adjustment**: Correcting counts
3. Enter quantity and reference
4. Add notes if needed
5. Click **Record Movement**

### Managing Alerts
- View active alerts on the **Dashboard**
- Navigate to **Alerts** to see all alerts
- Click **Resolve** to mark alerts as resolved
- Alerts auto-generate when stock falls below reorder level

### Filtering & Search
- **Products**: Filter by category, supplier, stock status
- **Suppliers**: Search by name, email, contact person
- Use search bars for quick lookups

## 🧪 Running Tests

### Run All Tests
```bash
python manage.py test
```

### Run Specific Test Module
```bash
python manage.py test inventory.tests.ProductModelTest
```

### Run with Coverage
```bash
coverage run --source='.' manage.py test
coverage report
coverage html  # Generate HTML report
```

## 📁 Project Structure

```
inventory-management-system/
├── inventory_project/          # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── inventory/                  # Main app
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── forms.py               # Form definitions
│   ├── urls.py                # URL routing
│   ├── admin.py               # Admin configuration
│   └── tests.py               # Test cases
├── templates/                  # HTML templates
│   ├── base.html
│   └── inventory/
│       ├── dashboard.html
│       ├── product_*.html
│       ├── supplier_*.html
│       └── ...
├── static/                     # Static files
├── media/                      # User uploads
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## 🔐 Security Features

- ✅ CSRF Protection on all forms
- ✅ Login required decorators on all views
- ✅ Password validation (Django validators)
- ✅ SQL injection protection (Django ORM)
- ✅ XSS protection (Django templating)
- ✅ Secure password hashing (PBKDF2)

## 📈 Key Metrics & Analytics

The dashboard provides:
- Total products count
- Active suppliers count
- Low stock items count
- Out of stock items count
- Total inventory value
- Recent stock movements
- Active alerts

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Team
- PostgreSQL Community
- Bootstrap Icons

## 📞 Support

For support, email your-email@example.com or open an issue in the repository.

## 🔄 Future Enhancements

- [ ] Export data to CSV/PDF
- [ ] Email notifications for alerts
- [ ] Barcode scanning support
- [ ] Multi-location inventory
- [ ] Purchase order management
- [ ] Sales tracking
- [ ] Reporting and analytics dashboard
- [ ] API endpoints (REST API)
- [ ] Mobile application

## 📸 Screenshots

### Dashboard
The main dashboard shows key inventory metrics and alerts.

### Products List
Browse and filter all products with advanced search.

### Stock Movements
Track all inventory movements with detailed history.

### Alerts
Monitor low-stock and out-of-stock alerts in real-time.

---

**Note**: This is a production-ready application. For deployment, ensure you:
- Set `DEBUG=False` in production
- Use environment variables for sensitive data
- Configure proper database backups
- Set up SSL/HTTPS
- Configure allowed hosts properly
- Use a production-grade web server (Gunicorn, uWSGI)
- Set up static files serving (WhiteNoise, CDN)
