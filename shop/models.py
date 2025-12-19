from django.db import models
from django.conf import settings
class Product(models.Model):
    title = models.CharField("Название", max_length=200)
    slug = models.SlugField("Slug", max_length=220, unique=True)
    price = models.PositiveIntegerField("Цена (₽)")
    description = models.TextField("Описание", blank=True)
    image = models.ImageField("Главное фото", upload_to="products/", blank=True, null=True)
    is_active = models.BooleanField("Активен", default=True)

    created_at = models.DateTimeField("Создан", auto_now_add=True)

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return self.title


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField("Фото", upload_to="products/gallery/")
    sort_order = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Фото товара"
        verbose_name_plural = "Фото товаров"
        ordering = ("sort_order", "id")

    def __str__(self):
        return f"{self.product.title} #{self.id}"


class Order(models.Model):
    name = models.CharField("Имя", max_length=120)
    phone = models.CharField("Телефон", max_length=40)
    address = models.CharField("Адрес", max_length=255, blank=True)
    comment = models.TextField("Комментарий", blank=True)

    total_sum = models.PositiveIntegerField("Сумма (₽)", default=0)
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='orders',
        verbose_name='Пользователь'
)


    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self):
        return f"Заказ #{self.id} — {self.name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    price = models.PositiveIntegerField("Цена (₽)")
    qty = models.PositiveIntegerField("Количество")

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"

    def __str__(self):
        return f"{self.product.title} x{self.qty}"
