from django.db import models


from django.db import models


class Product(models.Model):
    CATEGORY_TELEFON = 'Telefon'
    CATEGORY_ACCESSORY = 'Aksesuar'
    CATEGORY_UMUMIY = 'Umumiy'

    CATEGORY_CHOICES = [
        (CATEGORY_TELEFON, 'Telefon'),
        (CATEGORY_ACCESSORY, 'Aksesuar'),
        (CATEGORY_UMUMIY, 'Umumiy'),
    ]

    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES, default=CATEGORY_TELEFON)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class CartItem(models.Model):
    session_key = models.CharField(max_length=40, blank=True, null=True, db_index=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.name} x{self.quantity}"


class SellRequest(models.Model):
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        if self.product:
            return f"{self.name} wants to sell {self.product.name}"
        return f"{self.name} wants to sell a phone"
