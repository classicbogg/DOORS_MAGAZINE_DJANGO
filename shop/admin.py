from django.contrib import admin

from django.contrib import admin
from .models import Product
from .models import Order, OrderItem
admin.site.register(Order)
admin.site.register(OrderItem)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title", "slug")
    prepopulated_fields = {"slug": ("title",)}

from .models import Product, ProductImage
admin.site.register(ProductImage)
