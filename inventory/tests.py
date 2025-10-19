from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from decimal import Decimal
from .models import Product, Supplier, Category, StockMovement, Alert


class CategoryModelTest(TestCase):
    """Test cases for Category model."""
    
    def setUp(self):
        self.category = Category.objects.create(
            name="Electronics",
            description="Electronic items"
        )
    
    def test_category_creation(self):
        """Test category is created correctly."""
        self.assertEqual(self.category.name, "Electronics")
        self.assertEqual(str(self.category), "Electronics")
    
    def test_category_unique_name(self):
        """Test category name must be unique."""
        with self.assertRaises(Exception):
            Category.objects.create(name="Electronics")


class SupplierModelTest(TestCase):
    """Test cases for Supplier model."""
    
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Tech Supplies Inc",
            email="contact@techsupplies.com",
            phone="+1234567890",
            address="123 Tech Street",
            contact_person="John Doe"
        )
    
    def test_supplier_creation(self):
        """Test supplier is created correctly."""
        self.assertEqual(self.supplier.name, "Tech Supplies Inc")
        self.assertTrue(self.supplier.is_active)
        self.assertEqual(str(self.supplier), "Tech Supplies Inc")
    
    def test_supplier_unique_email(self):
        """Test supplier email must be unique."""
        with self.assertRaises(Exception):
            Supplier.objects.create(
                name="Another Supplier",
                email="contact@techsupplies.com",
                phone="+9876543210",
                address="456 Another St",
                contact_person="Jane Doe"
            )


class ProductModelTest(TestCase):
    """Test cases for Product model."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(name="Electronics")
        self.supplier = Supplier.objects.create(
            name="Tech Supplies Inc",
            email="contact@techsupplies.com",
            phone="+1234567890",
            address="123 Tech Street",
            contact_person="John Doe"
        )
        self.product = Product.objects.create(
            name="Laptop",
            sku="TECH-001",
            category=self.category,
            supplier=self.supplier,
            quantity=50,
            reorder_level=10,
            unit_price=Decimal('999.99'),
            created_by=self.user
        )
    
    def test_product_creation(self):
        """Test product is created correctly."""
        self.assertEqual(self.product.name, "Laptop")
        self.assertEqual(self.product.sku, "TECH-001")
        self.assertEqual(self.product.quantity, 50)
    
    def test_product_str(self):
        """Test product string representation."""
        self.assertEqual(str(self.product), "Laptop (TECH-001)")
    
    def test_is_low_stock(self):
        """Test low stock detection."""
        self.assertFalse(self.product.is_low_stock())
        self.product.quantity = 5
        self.assertTrue(self.product.is_low_stock())
    
    def test_stock_status(self):
        """Test stock status method."""
        self.assertEqual(self.product.stock_status(), "In Stock")
        self.product.quantity = 5
        self.assertEqual(self.product.stock_status(), "Low Stock")
        self.product.quantity = 0
        self.assertEqual(self.product.stock_status(), "Out of Stock")
    
    def test_total_value(self):
        """Test total value calculation."""
        expected_value = Decimal('49999.50')  # 50 * 999.99
        self.assertEqual(self.product.total_value(), expected_value)


class StockMovementModelTest(TestCase):
    """Test cases for StockMovement model."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.product = Product.objects.create(
            name="Laptop",
            sku="TECH-001",
            quantity=50,
            reorder_level=10,
            unit_price=Decimal('999.99'),
            created_by=self.user
        )
    
    def test_stock_in_movement(self):
        """Test stock in movement updates quantity."""
        initial_quantity = self.product.quantity
        movement = StockMovement.objects.create(
            product=self.product,
            movement_type='IN',
            quantity=20,
            created_by=self.user
        )
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, initial_quantity + 20)
    
    def test_stock_out_movement(self):
        """Test stock out movement updates quantity."""
        initial_quantity = self.product.quantity
        movement = StockMovement.objects.create(
            product=self.product,
            movement_type='OUT',
            quantity=10,
            created_by=self.user
        )
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, initial_quantity - 10)
    
    def test_stock_movement_str(self):
        """Test stock movement string representation."""
        movement = StockMovement.objects.create(
            product=self.product,
            movement_type='IN',
            quantity=20,
            created_by=self.user
        )
        expected = f"{self.product.name} - IN - 20"
        self.assertEqual(str(movement), expected)


class AlertModelTest(TestCase):
    """Test cases for Alert model."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.product = Product.objects.create(
            name="Laptop",
            sku="TECH-001",
            quantity=5,
            reorder_level=10,
            unit_price=Decimal('999.99'),
            created_by=self.user
        )
        self.alert = Alert.objects.create(
            product=self.product,
            alert_type='LOW_STOCK',
            message=f'Product "{self.product.name}" is running low'
        )
    
    def test_alert_creation(self):
        """Test alert is created correctly."""
        self.assertEqual(self.alert.product, self.product)
        self.assertEqual(self.alert.alert_type, 'LOW_STOCK')
        self.assertFalse(self.alert.is_resolved)
    
    def test_alert_resolve(self):
        """Test alert can be resolved."""
        self.assertFalse(self.alert.is_resolved)
        self.alert.resolve(self.user)
        self.assertTrue(self.alert.is_resolved)
        self.assertEqual(self.alert.resolved_by, self.user)
        self.assertIsNotNone(self.alert.resolved_at)


class ViewsTestCase(TestCase):
    """Test cases for views."""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(name="Electronics")
        self.supplier = Supplier.objects.create(
            name="Tech Supplies Inc",
            email="contact@techsupplies.com",
            phone="+1234567890",
            address="123 Tech Street",
            contact_person="John Doe"
        )
        self.product = Product.objects.create(
            name="Laptop",
            sku="TECH-001",
            category=self.category,
            supplier=self.supplier,
            quantity=50,
            reorder_level=10,
            unit_price=Decimal('999.99'),
            created_by=self.user
        )
    
    def test_login_view(self):
        """Test login view."""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'inventory/login.html')
    
    def test_login_redirect_when_authenticated(self):
        """Test authenticated user redirected from login."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 302)
    
    def test_dashboard_requires_login(self):
        """Test dashboard requires authentication."""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_dashboard_view(self):
        """Test dashboard view for authenticated user."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'inventory/dashboard.html')
    
    def test_product_list_view(self):
        """Test product list view."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Laptop')
    
    def test_product_detail_view(self):
        """Test product detail view."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(
            reverse('product_detail', kwargs={'pk': self.product.pk})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Laptop')
    
    def test_product_create_view(self):
        """Test product creation."""
        self.client.login(username='testuser', password='testpass123')
        data = {
            'name': 'Mouse',
            'sku': 'TECH-002',
            'category': self.category.pk,
            'supplier': self.supplier.pk,
            'quantity': 100,
            'reorder_level': 20,
            'unit_price': '29.99'
        }
        response = self.client.post(reverse('product_create'), data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertTrue(Product.objects.filter(sku='TECH-002').exists())
    
    def test_supplier_list_view(self):
        """Test supplier list view."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('supplier_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Tech Supplies Inc')
    
    def test_category_list_view(self):
        """Test category list view."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('category_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Electronics')
    
    def test_stock_movement_create(self):
        """Test stock movement creation."""
        self.client.login(username='testuser', password='testpass123')
        initial_quantity = self.product.quantity
        data = {
            'product': self.product.pk,
            'movement_type': 'IN',
            'quantity': 10,
            'reference': 'PO-001',
            'notes': 'Test stock in'
        }
        response = self.client.post(reverse('stock_movement_create'), data)
        self.assertEqual(response.status_code, 302)
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, initial_quantity + 10)


class FormValidationTest(TestCase):
    """Test cases for form validation."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(name="Electronics")
        self.supplier = Supplier.objects.create(
            name="Tech Supplies Inc",
            email="contact@techsupplies.com",
            phone="+1234567890",
            address="123 Tech Street",
            contact_person="John Doe"
        )
    
    def test_product_form_sku_uppercase(self):
        """Test SKU is converted to uppercase."""
        from .forms import ProductForm
        data = {
            'name': 'Test Product',
            'sku': 'test-001',
            'quantity': 10,
            'reorder_level': 5,
            'unit_price': '99.99'
        }
        form = ProductForm(data=data)
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['sku'], 'TEST-001')
    
    def test_product_form_negative_quantity(self):
        """Test negative quantity is rejected."""
        from .forms import ProductForm
        data = {
            'name': 'Test Product',
            'sku': 'TEST-001',
            'quantity': -5,
            'reorder_level': 5,
            'unit_price': '99.99'
        }
        form = ProductForm(data=data)
        self.assertFalse(form.is_valid())
    
    def test_supplier_form_email_validation(self):
        """Test supplier email must be unique."""
        from .forms import SupplierForm
        data = {
            'name': 'Another Supplier',
            'email': 'contact@techsupplies.com',  # Already exists
            'phone': '+9876543210',
            'address': '456 Another St',
            'contact_person': 'Jane Doe',
            'is_active': True
        }
        form = SupplierForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)
