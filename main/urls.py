from django.urls import path
from .views import (
    category_list_html,
    products_by_category_html,
    product_detail_html,
)

urlpatterns = [
    path('', category_list_html, name='categories'),
    path('category/<int:category_id>/', products_by_category_html, name='products'),
    path('product/<int:product_id>/', product_detail_html, name='product_detail'),
]
