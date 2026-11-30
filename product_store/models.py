from django.db import models

from django.db.models.signals import post_delete

# Create your models here.
class Product(models.Model):

    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('clothing', 'Clothing'),
        ('books', 'Books'),
        ('accessories', 'Accessories'),
        ('other', 'Other'),
    ]

    product_name = models.CharField(max_length=200)

    product_code = models.CharField(max_length=200, unique=True)

    category = models.CharField(
        max_length=200,
        choices=CATEGORY_CHOICES
    )

    price = models.DecimalField(max_digits=10, decimal_places=2)

    stock_quantity = models.PositiveIntegerField()

    image = models.ImageField(
        upload_to='products',
        null=True
    )

    def __str__(self):
        return self.product_name


def product_is_deleted(sender,instance,**kwargs):

    print("product is deleted..")

post_delete.connect(product_is_deleted,sender=Product)

