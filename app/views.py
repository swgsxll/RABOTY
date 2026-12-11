from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Product, Customer, Order, OrderItem


def index(request):
    categories = Category.objects.all()
    return render(request, 'app/index.html', {'categories': categories})


def product_list(request):
    products = Product.objects.select_related('category').all()
    categories = Category.objects.all()

    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    return render(
        request,
        'app/product_list.html',
        {'products': products, 'categories': categories},
    )


def product_detail(request, pk):
    product = get_object_or_404(Product.objects.select_related('category'), pk=pk)
    return render(request, 'app/product_detail.html', {'product': product})


def order_create(request):
    products = Product.objects.all()

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 1) or 1)

        if full_name and email and product_id:
            customer, _ = Customer.objects.get_or_create(
                email=email,
                defaults={
                    'full_name': full_name,
                    'phone': phone or '-',
                    'address': address or '-',
                },
            )
            product = get_object_or_404(Product, pk=product_id)
            total = product.price * Decimal(quantity)

            order = Order.objects.create(
                customer=customer,
                status='Новый',
                total_amount=total,
            )
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price,
            )
            return redirect('product_list')

    return render(request, 'app/order_create.html', {'products': products})