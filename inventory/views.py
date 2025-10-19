from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count, F
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Product, Supplier, Category, StockMovement, Alert
from .forms import (
    UserRegistrationForm, UserLoginForm, ProductForm, 
    SupplierForm, CategoryForm, StockMovementForm, ProductFilterForm
)


# Authentication Views
def user_login(request):
    """Handle user login."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'inventory/login.html', {'form': form})


def user_register(request):
    """Handle user registration."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Inventory Management System.')
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'inventory/register.html', {'form': form})


@login_required
def user_logout(request):
    """Handle user logout."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


# Dashboard
@login_required
def dashboard(request):
    """Main dashboard view with key metrics and alerts."""
    # Get statistics
    total_products = Product.objects.count()
    total_suppliers = Supplier.objects.filter(is_active=True).count()
    low_stock_products = Product.objects.filter(quantity__lte=F('reorder_level')).count()
    out_of_stock_products = Product.objects.filter(quantity=0).count()
    
    # Total inventory value
    total_value = Product.objects.aggregate(
        total=Sum(F('quantity') * F('unit_price'))
    )['total'] or 0
    
    # Recent stock movements
    recent_movements = StockMovement.objects.select_related('product', 'created_by')[:10]
    
    # Active alerts
    active_alerts = Alert.objects.filter(is_resolved=False).select_related('product')[:10]
    
    # Low stock products
    low_stock_list = Product.objects.filter(
        quantity__lte=F('reorder_level'),
        quantity__gt=0
    ).select_related('category', 'supplier')[:10]
    
    context = {
        'total_products': total_products,
        'total_suppliers': total_suppliers,
        'low_stock_products': low_stock_products,
        'out_of_stock_products': out_of_stock_products,
        'total_value': total_value,
        'recent_movements': recent_movements,
        'active_alerts': active_alerts,
        'low_stock_list': low_stock_list,
    }
    
    return render(request, 'inventory/dashboard.html', context)


# Product Views
@login_required
def product_list(request):
    """List all products with filtering and search."""
    products = Product.objects.select_related('category', 'supplier', 'created_by').all()
    
    # Apply filters
    form = ProductFilterForm(request.GET)
    if form.is_valid():
        search = form.cleaned_data.get('search')
        category = form.cleaned_data.get('category')
        supplier = form.cleaned_data.get('supplier')
        stock_status = form.cleaned_data.get('stock_status')
        
        if search:
            products = products.filter(
                Q(name__icontains=search) | Q(sku__icontains=search)
            )
        
        if category:
            products = products.filter(category=category)
        
        if supplier:
            products = products.filter(supplier=supplier)
        
        if stock_status == 'low':
            products = products.filter(quantity__lte=F('reorder_level'), quantity__gt=0)
        elif stock_status == 'out':
            products = products.filter(quantity=0)
        elif stock_status == 'in':
            products = products.filter(quantity__gt=F('reorder_level'))
    
    # Pagination
    paginator = Paginator(products, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'filter_form': form,
    }
    
    return render(request, 'inventory/product_list.html', context)


@login_required
def product_detail(request, pk):
    """View details of a specific product."""
    product = get_object_or_404(Product, pk=pk)
    stock_movements = product.movements.select_related('created_by')[:20]
    
    context = {
        'product': product,
        'stock_movements': stock_movements,
    }
    
    return render(request, 'inventory/product_detail.html', context)


@login_required
def product_create(request):
    """Create a new product."""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user
            product.save()
            messages.success(request, f'Product "{product.name}" created successfully!')
            
            # Check for low stock and create alert
            check_and_create_alert(product)
            
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    
    return render(request, 'inventory/product_form.html', {'form': form, 'action': 'Create'})


@login_required
def product_update(request, pk):
    """Update an existing product."""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" updated successfully!')
            
            # Check for low stock and create alert
            check_and_create_alert(product)
            
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'inventory/product_form.html', {
        'form': form, 
        'action': 'Update',
        'product': product
    })


@login_required
def product_delete(request, pk):
    """Delete a product."""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Product "{product_name}" deleted successfully!')
        return redirect('product_list')
    
    return render(request, 'inventory/product_confirm_delete.html', {'product': product})


# Supplier Views
@login_required
def supplier_list(request):
    """List all suppliers."""
    suppliers = Supplier.objects.annotate(
        product_count=Count('products')
    ).all()
    
    # Search functionality
    search = request.GET.get('search', '')
    if search:
        suppliers = suppliers.filter(
            Q(name__icontains=search) | 
            Q(email__icontains=search) |
            Q(contact_person__icontains=search)
        )
    
    paginator = Paginator(suppliers, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search': search,
    }
    
    return render(request, 'inventory/supplier_list.html', context)


@login_required
def supplier_detail(request, pk):
    """View details of a specific supplier."""
    supplier = get_object_or_404(Supplier, pk=pk)
    products = supplier.products.all()
    
    context = {
        'supplier': supplier,
        'products': products,
    }
    
    return render(request, 'inventory/supplier_detail.html', context)


@login_required
def supplier_create(request):
    """Create a new supplier."""
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            supplier = form.save()
            messages.success(request, f'Supplier "{supplier.name}" created successfully!')
            return redirect('supplier_detail', pk=supplier.pk)
    else:
        form = SupplierForm()
    
    return render(request, 'inventory/supplier_form.html', {'form': form, 'action': 'Create'})


@login_required
def supplier_update(request, pk):
    """Update an existing supplier."""
    supplier = get_object_or_404(Supplier, pk=pk)
    
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            supplier = form.save()
            messages.success(request, f'Supplier "{supplier.name}" updated successfully!')
            return redirect('supplier_detail', pk=supplier.pk)
    else:
        form = SupplierForm(instance=supplier)
    
    return render(request, 'inventory/supplier_form.html', {
        'form': form, 
        'action': 'Update',
        'supplier': supplier
    })


@login_required
def supplier_delete(request, pk):
    """Delete a supplier."""
    supplier = get_object_or_404(Supplier, pk=pk)
    
    if request.method == 'POST':
        supplier_name = supplier.name
        supplier.delete()
        messages.success(request, f'Supplier "{supplier_name}" deleted successfully!')
        return redirect('supplier_list')
    
    return render(request, 'inventory/supplier_confirm_delete.html', {'supplier': supplier})


# Category Views
@login_required
def category_list(request):
    """List all categories."""
    categories = Category.objects.annotate(
        product_count=Count('products')
    ).all()
    
    context = {'categories': categories}
    return render(request, 'inventory/category_list.html', context)


@login_required
def category_create(request):
    """Create a new category."""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'inventory/category_form.html', {'form': form, 'action': 'Create'})


@login_required
def category_update(request, pk):
    """Update an existing category."""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" updated successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'inventory/category_form.html', {
        'form': form, 
        'action': 'Update',
        'category': category
    })


@login_required
def category_delete(request, pk):
    """Delete a category."""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('category_list')
    
    return render(request, 'inventory/category_confirm_delete.html', {'category': category})


# Stock Movement Views
@login_required
def stock_movement_create(request):
    """Record a new stock movement."""
    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            movement = form.save(commit=False)
            movement.created_by = request.user
            movement.save()
            messages.success(request, 'Stock movement recorded successfully!')
            
            # Check for low stock and create alert
            check_and_create_alert(movement.product)
            
            return redirect('product_detail', pk=movement.product.pk)
    else:
        # Pre-fill product if provided in URL
        product_id = request.GET.get('product')
        initial = {}
        if product_id:
            initial['product'] = product_id
        form = StockMovementForm(initial=initial)
    
    return render(request, 'inventory/stock_movement_form.html', {'form': form})


@login_required
def stock_movement_list(request):
    """List all stock movements."""
    movements = StockMovement.objects.select_related(
        'product', 'created_by'
    ).all()
    
    # Filter by product if specified
    product_id = request.GET.get('product')
    if product_id:
        movements = movements.filter(product_id=product_id)
    
    paginator = Paginator(movements, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {'page_obj': page_obj}
    return render(request, 'inventory/stock_movement_list.html', context)


# Alert Views
@login_required
def alert_list(request):
    """List all alerts."""
    alerts = Alert.objects.select_related('product', 'resolved_by').all()
    
    # Filter by status
    status = request.GET.get('status', 'active')
    if status == 'active':
        alerts = alerts.filter(is_resolved=False)
    elif status == 'resolved':
        alerts = alerts.filter(is_resolved=True)
    
    paginator = Paginator(alerts, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'status': status,
    }
    
    return render(request, 'inventory/alert_list.html', context)


@login_required
def alert_resolve(request, pk):
    """Resolve an alert."""
    alert = get_object_or_404(Alert, pk=pk)
    
    if request.method == 'POST':
        alert.resolve(request.user)
        messages.success(request, 'Alert resolved successfully!')
        return redirect('alert_list')
    
    return render(request, 'inventory/alert_confirm_resolve.html', {'alert': alert})


# Utility Functions
def check_and_create_alert(product):
    """Check product stock level and create alert if necessary."""
    # Check if there's already an unresolved alert for this product
    existing_alert = Alert.objects.filter(
        product=product,
        is_resolved=False
    ).first()
    
    if product.quantity == 0:
        if not existing_alert or existing_alert.alert_type != 'OUT_OF_STOCK':
            # Resolve any existing low stock alert
            if existing_alert:
                existing_alert.is_resolved = True
                existing_alert.save()
            
            # Create out of stock alert
            Alert.objects.create(
                product=product,
                alert_type='OUT_OF_STOCK',
                message=f'Product "{product.name}" is out of stock!'
            )
    elif product.is_low_stock():
        if not existing_alert:
            # Create low stock alert
            Alert.objects.create(
                product=product,
                alert_type='LOW_STOCK',
                message=f'Product "{product.name}" is running low. Current stock: {product.quantity}'
            )
    else:
        # Resolve any existing alert if stock is now sufficient
        if existing_alert:
            existing_alert.is_resolved = True
            existing_alert.save()
