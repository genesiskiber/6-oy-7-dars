from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def category_list_html(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {
        'categories': categories
    })


def products_by_category_html(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, 'products.html', {
        'category': category,
        'products': products
    })


def product_detail_html(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'product_detail.html', {
        'product': product
    })
