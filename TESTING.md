# 🧪 Testing Documentation

Comprehensive testing guide for the Inventory Management System.

## Table of Contents
1. [Test Coverage](#test-coverage)
2. [Running Tests](#running-tests)
3. [Test Structure](#test-structure)
4. [Writing Tests](#writing-tests)
5. [Best Practices](#best-practices)

---

## Test Coverage

The application includes comprehensive test coverage for:

- ✅ **Model Tests**: Database models and their methods
- ✅ **View Tests**: All view functions and redirects
- ✅ **Form Tests**: Form validation and cleaning
- ✅ **Authentication Tests**: Login, logout, and permissions
- ✅ **Integration Tests**: End-to-end workflows

### Coverage Goals
- **Models**: 100% coverage
- **Views**: 95%+ coverage
- **Forms**: 100% validation coverage
- **Overall**: 90%+ code coverage

---

## Running Tests

### Basic Test Execution

Run all tests:
```bash
python manage.py test
```

Run specific app tests:
```bash
python manage.py test inventory
```

Run specific test class:
```bash
python manage.py test inventory.tests.ProductModelTest
```

Run specific test method:
```bash
python manage.py test inventory.tests.ProductModelTest.test_product_creation
```

### Verbose Output

```bash
python manage.py test --verbosity=2
```

### Keep Test Database

```bash
python manage.py test --keepdb
```

---

## Coverage Reports

### Install Coverage
```bash
pip install coverage
```

### Generate Coverage Report

```bash
# Run tests with coverage
coverage run --source='.' manage.py test

# View report in terminal
coverage report

# Generate HTML report
coverage html

# Open HTML report (creates htmlcov/index.html)
# Windows
start htmlcov\index.html

# macOS
open htmlcov/index.html

# Linux
xdg-open htmlcov/index.html
```

### Coverage Configuration

Create `.coveragerc` file:
```ini
[run]
source = .
omit =
    */migrations/*
    */tests.py
    */venv/*
    manage.py
    */settings.py

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
```

---

## Test Structure

### Test Files Organization

```
inventory/
├── tests/
│   ├── __init__.py
│   ├── test_models.py      # Model tests
│   ├── test_views.py       # View tests
│   ├── test_forms.py       # Form tests
│   └── test_integration.py # Integration tests
└── tests.py                # All tests in one file (current)
```

### Current Test Classes

1. **CategoryModelTest**
   - Category creation
   - String representation
   - Unique constraints

2. **SupplierModelTest**
   - Supplier creation
   - Email uniqueness
   - Default values

3. **ProductModelTest**
   - Product creation
   - Stock status methods
   - Value calculations

4. **StockMovementModelTest**
   - Movement creation
   - Quantity updates
   - Movement types

5. **AlertModelTest**
   - Alert creation
   - Alert resolution
   - Alert triggers

6. **ViewsTestCase**
   - Authentication
   - CRUD operations
   - Redirects
   - Permissions

7. **FormValidationTest**
   - Field validation
   - Unique constraints
   - Data cleaning

---

## Writing Tests

### Model Test Example

```python
from django.test import TestCase
from inventory.models import Product
from decimal import Decimal

class ProductTest(TestCase):
    def setUp(self):
        """Set up test data."""
        self.product = Product.objects.create(
            name="Test Product",
            sku="TEST-001",
            quantity=50,
            reorder_level=10,
            unit_price=Decimal('99.99')
        )
    
    def test_product_creation(self):
        """Test product is created correctly."""
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.quantity, 50)
    
    def test_is_low_stock(self):
        """Test low stock detection."""
        self.assertFalse(self.product.is_low_stock())
        self.product.quantity = 5
        self.assertTrue(self.product.is_low_stock())
    
    def tearDown(self):
        """Clean up after tests."""
        self.product.delete()
```

### View Test Example

```python
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User

class ProductViewTest(TestCase):
    def setUp(self):
        """Set up test client and user."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_product_list_requires_login(self):
        """Test product list requires authentication."""
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, '/login/?next=/products/')
    
    def test_product_list_authenticated(self):
        """Test authenticated user can view products."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'inventory/product_list.html')
```

### Form Test Example

```python
from django.test import TestCase
from inventory.forms import ProductForm

class ProductFormTest(TestCase):
    def test_valid_form(self):
        """Test form with valid data."""
        data = {
            'name': 'Test Product',
            'sku': 'TEST-001',
            'quantity': 10,
            'reorder_level': 5,
            'unit_price': '99.99'
        }
        form = ProductForm(data=data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_negative_quantity(self):
        """Test form rejects negative quantity."""
        data = {
            'name': 'Test Product',
            'sku': 'TEST-001',
            'quantity': -5,
            'reorder_level': 5,
            'unit_price': '99.99'
        }
        form = ProductForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('quantity', form.errors)
```

---

## Best Practices

### 1. Test Naming Convention
- Use descriptive names: `test_<what_you_are_testing>`
- Be specific: `test_product_low_stock_alert_triggers`
- Use action verbs: `test_user_can_create_product`

### 2. Test Organization
- Group related tests in classes
- Use `setUp()` for common test data
- Use `tearDown()` for cleanup (if needed)

### 3. Test Independence
- Each test should be independent
- Don't rely on test execution order
- Clean up test data properly

### 4. Assertions
Use appropriate assertions:
```python
self.assertEqual(a, b)          # Check equality
self.assertNotEqual(a, b)       # Check inequality
self.assertTrue(x)              # Check boolean
self.assertFalse(x)             # Check boolean
self.assertIn(a, b)             # Check membership
self.assertIsNone(x)            # Check None
self.assertRaises(Exception)    # Check exceptions
self.assertRedirects()          # Check redirects
self.assertContains()           # Check response content
```

### 5. Test Data
- Use factories for complex objects
- Keep test data minimal
- Use realistic but simple data

### 6. Coverage Goals
- Aim for high coverage but focus on quality
- Test edge cases and error conditions
- Don't test framework code

---

## Test Scenarios by Feature

### Product Management
- ✅ Create product with valid data
- ✅ Reject product with duplicate SKU
- ✅ Update product information
- ✅ Delete product
- ✅ Calculate total product value
- ✅ Detect low stock conditions
- ✅ Filter products by category/supplier

### Stock Movements
- ✅ Record stock IN movement
- ✅ Record stock OUT movement
- ✅ Record adjustment
- ✅ Prevent negative stock
- ✅ Update product quantity automatically
- ✅ Track movement history

### Alerts
- ✅ Generate low stock alerts
- ✅ Generate out of stock alerts
- ✅ Resolve alerts
- ✅ Auto-resolve when restocked
- ✅ Alert persistence

### Authentication
- ✅ User registration
- ✅ User login
- ✅ User logout
- ✅ Password validation
- ✅ Protected views
- ✅ Redirect after login

### Forms
- ✅ Valid form submission
- ✅ Invalid data rejection
- ✅ Field validation
- ✅ Unique constraint validation
- ✅ Custom cleaning methods

---

## Continuous Integration

### GitHub Actions Example

Create `.github/workflows/django-tests.yml`:

```yaml
name: Django Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:12
        env:
          POSTGRES_DB: test_db
          POSTGRES_USER: postgres
          POSTGRES_PASSWORD: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      env:
        DATABASE_NAME: test_db
        DATABASE_USER: postgres
        DATABASE_PASSWORD: postgres
        DATABASE_HOST: localhost
        DATABASE_PORT: 5432
      run: |
        python manage.py test
    
    - name: Generate coverage report
      run: |
        coverage run --source='.' manage.py test
        coverage report
```

---

## Performance Testing

### Load Testing with Locust

Install Locust:
```bash
pip install locust
```

Create `locustfile.py`:
```python
from locust import HttpUser, task, between

class InventoryUser(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """Login before tests."""
        self.client.post("/login/", {
            "username": "testuser",
            "password": "testpass123"
        })
    
    @task(3)
    def view_dashboard(self):
        self.client.get("/dashboard/")
    
    @task(2)
    def view_products(self):
        self.client.get("/products/")
    
    @task(1)
    def view_product_detail(self):
        self.client.get("/products/1/")
```

Run load tests:
```bash
locust -f locustfile.py
```

---

## Troubleshooting Tests

### Common Issues

**Issue**: Tests fail with database errors
```bash
# Solution: Use test database
python manage.py test --settings=inventory_project.test_settings
```

**Issue**: Slow test execution
```bash
# Solution: Keep database between runs
python manage.py test --keepdb
```

**Issue**: Import errors
```bash
# Solution: Ensure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

---

## Next Steps

- Write tests before implementing features (TDD)
- Maintain high test coverage
- Run tests before committing code
- Set up CI/CD pipeline
- Regular code reviews with test focus

---

**Remember**: Good tests are your safety net for refactoring and adding new features!
