from django.urls import path
from . import views
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name='catalog'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('contacts/', views.contacts, name='contacts'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/inc/<int:product_id>/', views.cart_inc, name='cart_inc'),
path('cart/dec/<int:product_id>/', views.cart_dec, name='cart_dec'),
path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
path('checkout/', views.checkout, name='checkout'),
path('order/<int:order_id>/', views.order_detail, name='order_detail'),
path('register/', views.register, name='register'),
]

